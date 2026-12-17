//! Keeping the daemon running: a launchd agent on macOS, a systemd user
//! unit on Linux.

use std::path::PathBuf;
use std::process::Command;

use std::time::Duration;

use pk_cli_core::{lock_file, CliError};
use serde::Serialize;

pub const LABEL: &str = "io.github.piekstra.pixoo";

#[derive(Debug, Serialize)]
pub struct ServiceResult {
    pub schema: &'static str,
    pub action: &'static str,
    pub manager: &'static str,
    pub unit: String,
    pub log: String,
}

fn home() -> Result<PathBuf, CliError> {
    std::env::var_os("HOME")
        .map(PathBuf::from)
        .ok_or_else(|| CliError::Other("HOME is not set".into()))
}

fn exe() -> Result<PathBuf, CliError> {
    std::env::current_exe().map_err(|e| CliError::Other(format!("locating this program: {e}")))
}

fn log_path() -> Result<PathBuf, CliError> {
    Ok(if cfg!(target_os = "macos") {
        home()?.join("Library/Logs/pixoo-daemon.log")
    } else {
        home()?.join(".local/state/pixoo/daemon.log")
    })
}

fn xml_escape(s: &str) -> String {
    s.replace('&', "&amp;")
        .replace('<', "&lt;")
        .replace('>', "&gt;")
}

/// The launchd property list. PATH includes Homebrew so ffmpeg and yt-dlp are found.
pub fn plist(exe: &str, log: &str, config: Option<&str>) -> String {
    let mut args = vec![exe.to_string()];
    if let Some(c) = config {
        args.push("--config".into());
        args.push(c.to_string());
    }
    args.extend(["daemon".to_string(), "run".to_string()]);
    let args: String = args
        .iter()
        .map(|a| format!("    <string>{}</string>\n", xml_escape(a)))
        .collect();
    format!(
        r#"<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>{LABEL}</string>
  <key>ProgramArguments</key>
  <array>
{args}  </array>
  <key>RunAtLoad</key>
  <true/>
  <key>KeepAlive</key>
  <true/>
  <key>ThrottleInterval</key>
  <integer>30</integer>
  <key>EnvironmentVariables</key>
  <dict>
    <key>PATH</key>
    <string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string>
  </dict>
  <key>StandardOutPath</key>
  <string>{log}</string>
  <key>StandardErrorPath</key>
  <string>{log}</string>
</dict>
</plist>
"#,
        log = xml_escape(log)
    )
}

pub fn systemd_unit(exe: &str, config: Option<&str>) -> String {
    let cfg = config
        .map(|c| format!(" --config '{c}'"))
        .unwrap_or_default();
    format!(
        "[Unit]\nDescription=pixoo daemon (Divoom Pixoo 64 feeds and notifications)\nAfter=network-online.target\n\n\
         [Service]\nExecStart='{exe}'{cfg} daemon run\nRestart=always\nRestartSec=30\n\n\
         [Install]\nWantedBy=default.target\n"
    )
}

fn run(cmd: &mut Command) -> Result<(), CliError> {
    run_with_retries(cmd, 0)
}

// Bootout returns before launchd releases the label. Bootstrap reports
// EIO during that interval. Keep the last diagnostic for persistent errors.
fn run_with_retries(cmd: &mut Command, retries: usize) -> Result<(), CliError> {
    let mut out = cmd
        .output()
        .map_err(|e| CliError::Other(format!("running {:?}: {e}", cmd.get_program())))?;
    for _ in 0..retries {
        if out.status.code() != Some(5) {
            break;
        }
        std::thread::sleep(std::time::Duration::from_millis(200));
        out = cmd
            .output()
            .map_err(|e| CliError::Other(format!("running {:?}: {e}", cmd.get_program())))?;
    }
    if out.status.success() {
        Ok(())
    } else if retries > 0 && out.status.code() == Some(5) {
        Err(CliError::Other(format!(
            "launchctl bootstrap still returned exit code 5 after {retries} retries: {}",
            String::from_utf8_lossy(&out.stderr).trim()
        ))
        .with_remedy(
            "Check the launchd diagnostic above before running `pixoo daemon install` again.",
        ))
    } else {
        Err(CliError::Other(format!(
            "{:?} failed: {}",
            cmd.get_program(),
            String::from_utf8_lossy(&out.stderr).trim()
        )))
    }
}

// The CLI and MCP share one launch agent, even with different configs.
// Lock a stable sibling because uninstall removes the plist itself.
fn lock_agent(dir: &std::path::Path, wait: Duration) -> Result<lock_file::Held, CliError> {
    std::fs::create_dir_all(dir).map_err(|e| CliError::Other(e.to_string()))?;
    let path = dir.join(format!(".{LABEL}.lock"));
    lock_file::acquire(&path, wait, Duration::from_millis(100), || {}).map_err(|why| match why {
        lock_file::Refused::Held => CliError::Upstream(
            "another daemon install or uninstall holds the launch agent lock".into(),
        )
        .with_remedy("Wait for that command to finish and try again."),
        lock_file::Refused::Broken { step, error } => {
            CliError::Other(format!("{step} {}: {error}", path.display()))
        }
    })
}

fn uid() -> String {
    Command::new("id")
        .arg("-u")
        .output()
        .ok()
        .map(|o| String::from_utf8_lossy(&o.stdout).trim().to_string())
        .unwrap_or_else(|| "501".into())
}

pub fn install(config: Option<&str>) -> Result<ServiceResult, CliError> {
    let exe = exe()?.display().to_string();
    let log = log_path()?;
    if let Some(d) = log.parent() {
        std::fs::create_dir_all(d).map_err(|e| CliError::Other(e.to_string()))?;
    }
    if cfg!(target_os = "macos") {
        let dir = home()?.join("Library/LaunchAgents");
        let _lock = lock_agent(&dir, Duration::from_secs(10))?;
        let path = dir.join(format!("{LABEL}.plist"));
        std::fs::write(&path, plist(&exe, &log.display().to_string(), config))
            .map_err(|e| CliError::Other(e.to_string()))?;
        let domain = format!("gui/{}", uid());
        let _ = run(Command::new("launchctl").args(["bootout", &format!("{domain}/{LABEL}")]));
        run_with_retries(
            Command::new("launchctl")
                .arg("bootstrap")
                .arg(&domain)
                .arg(&path),
            15,
        )?;
        Ok(ServiceResult {
            schema: "pixoo-service/v1",
            action: "installed",
            manager: "launchd",
            unit: path.display().to_string(),
            log: log.display().to_string(),
        })
    } else if cfg!(target_os = "linux") {
        let dir = home()?.join(".config/systemd/user");
        std::fs::create_dir_all(&dir).map_err(|e| CliError::Other(e.to_string()))?;
        let path = dir.join("pixoo.service");
        std::fs::write(&path, systemd_unit(&exe, config))
            .map_err(|e| CliError::Other(e.to_string()))?;
        run(Command::new("systemctl").args(["--user", "daemon-reload"]))?;
        run(Command::new("systemctl").args(["--user", "enable", "--now", "pixoo.service"]))?;
        Ok(ServiceResult {
            schema: "pixoo-service/v1",
            action: "installed",
            manager: "systemd",
            unit: path.display().to_string(),
            log: "journalctl --user -u pixoo".into(),
        })
    } else {
        Err(CliError::Usage("daemon install supports macOS (launchd) and Linux (systemd); run `pixoo daemon run` under your own supervisor".into()))
    }
}

pub fn uninstall() -> Result<ServiceResult, CliError> {
    if cfg!(target_os = "macos") {
        let dir = home()?.join("Library/LaunchAgents");
        let _lock = lock_agent(&dir, Duration::from_secs(10))?;
        let path = dir.join(format!("{LABEL}.plist"));
        let _ = run(Command::new("launchctl").args(["bootout", &format!("gui/{}/{LABEL}", uid())]));
        let existed = path.exists();
        let _ = std::fs::remove_file(&path);
        if !existed {
            return Err(CliError::NotFound("the daemon is not installed".into()));
        }
        Ok(ServiceResult {
            schema: "pixoo-service/v1",
            action: "uninstalled",
            manager: "launchd",
            unit: path.display().to_string(),
            log: log_path()?.display().to_string(),
        })
    } else if cfg!(target_os = "linux") {
        let path = home()?.join(".config/systemd/user/pixoo.service");
        let _ =
            run(Command::new("systemctl").args(["--user", "disable", "--now", "pixoo.service"]));
        if !path.exists() {
            return Err(CliError::NotFound("the daemon is not installed".into()));
        }
        let _ = std::fs::remove_file(&path);
        Ok(ServiceResult {
            schema: "pixoo-service/v1",
            action: "uninstalled",
            manager: "systemd",
            unit: path.display().to_string(),
            log: "journalctl --user -u pixoo".into(),
        })
    } else {
        Err(CliError::Usage(
            "nothing to uninstall on this platform".into(),
        ))
    }
}

pub fn installed() -> bool {
    let Ok(h) = home() else { return false };
    if cfg!(target_os = "macos") {
        h.join(format!("Library/LaunchAgents/{LABEL}.plist"))
            .exists()
    } else {
        h.join(".config/systemd/user/pixoo.service").exists()
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn plist_runs_the_daemon_with_homebrew_on_path() {
        let p = plist("/usr/local/bin/pixoo", "/tmp/p.log", Some("/tmp/c&d.json"));
        assert!(p.contains("<string>daemon</string>"));
        assert!(p.contains("/opt/homebrew/bin"));
        assert!(p.contains("c&amp;d.json"));
        assert!(p.contains(LABEL));
    }

    #[test]
    fn unit_runs_the_daemon() {
        assert!(
            systemd_unit("/usr/bin/pixoo", None).contains("ExecStart='/usr/bin/pixoo' daemon run")
        );
    }
}

#[cfg(all(test, unix))]
#[test]
fn bootstrap_retries_only_eio_and_stops_at_the_limit() {
    let temp = tempfile::tempdir().unwrap();
    let mut cmd = Command::new("sh");
    cmd.current_dir(temp.path()).args([
        "-c",
        r#"echo x >> attempts
        echo "attempt $(wc -l < attempts | tr -d ' ')" >&2
        exit 5"#,
    ]);
    let error = run_with_retries(&mut cmd, 1).unwrap_err();
    assert_eq!(
        std::fs::read_to_string(temp.path().join("attempts")).unwrap(),
        "x\nx\n"
    );
    assert!(error.to_string().contains("attempt 2"));
    assert_eq!(error.exit_code(), 1);
    for code in [5, 1] {
        let dir = temp.path().join(code.to_string());
        let mut cmd = Command::new("sh");
        cmd.args(["-c", "if mkdir \"$1\"; then exit \"$2\"; fi", "test"])
            .arg(&dir)
            .arg(code.to_string());
        let result = run_with_retries(&mut cmd, 1);
        std::fs::remove_dir(dir).unwrap();
        assert_eq!(result.is_ok(), code == 5);
    }
}

#[test]
fn agent_lock_excludes_another_writer_until_dropped() {
    let dir = tempfile::tempdir().unwrap();
    let take = || lock_agent(dir.path(), Duration::ZERO);
    let held = take().unwrap();
    assert_eq!(take().unwrap_err().exit_code(), 5);
    drop(held);
    drop(take().unwrap());
    let path = dir.path().join(format!(".{LABEL}.lock"));
    std::fs::remove_file(&path).unwrap();
    std::fs::create_dir(&path).unwrap();
    let err = take().unwrap_err();
    assert_eq!(err.exit_code(), 1);
    assert!(err.to_string().contains("opening"));
}
