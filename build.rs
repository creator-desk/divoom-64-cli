use std::fmt::Write as _;
use std::io::Write as _;

use flate2::{write::DeflateEncoder, Compression};

fn main() {
    // Bake in the target triple for self-update asset selection.
    println!(
        "cargo:rustc-env=BUILD_TARGET={}",
        std::env::var("TARGET").unwrap()
    );
    scenes();
}

/// Packs every built-in design in src/render/scenes/ into one file, each
/// scene deflated on its own, and lists them as SCENES, (name, where its
/// packed JSON lies in PACKED) sorted by name. A design is built in by adding
/// its file. Written out in full, the scenes would pass 1 GB in every program
/// that links them, tests included.
fn scenes() {
    let dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("src/render/scenes");
    println!("cargo:rerun-if-changed={}", dir.display());
    let mut files: Vec<_> = std::fs::read_dir(&dir)
        .expect("src/render/scenes")
        .map(|e| e.expect("scene entry").path())
        .filter(|p| p.extension().is_some_and(|x| x == "json"))
        .collect();
    files.sort();

    let threads = std::thread::available_parallelism().map_or(4, |n| n.get());
    let packed: Vec<Vec<u8>> = std::thread::scope(|scope| {
        let parts: Vec<_> = files
            .chunks(files.len().div_ceil(threads).max(1))
            .map(|part| scope.spawn(move || part.iter().map(|p| deflated(p)).collect::<Vec<_>>()))
            .collect();
        parts
            .into_iter()
            .flat_map(|part| part.join().expect("packing scenes"))
            .collect()
    });

    let out_dir = std::path::PathBuf::from(std::env::var("OUT_DIR").unwrap());
    let blob = out_dir.join("scenes.bin");
    std::fs::write(&blob, packed.concat()).expect("writing scenes.bin");

    // Statics, not consts: every use of a const may store its own copy.
    let mut out = format!(
        "/// The scenes of the built-in designs, each deflated on its own.\nstatic PACKED: &[u8] = include_bytes!({:?});\n/// The built-in designs: (name, its place in PACKED), from src/render/scenes/.\nstatic SCENES: &[(&str, std::ops::Range<usize>)] = &[\n",
        blob.display().to_string()
    );
    let mut start = 0;
    for (p, scene) in files.iter().zip(&packed) {
        let name = p
            .file_stem()
            .and_then(|s| s.to_str())
            .expect("scene file name");
        assert!(
            name.chars()
                .all(|c| c.is_ascii_lowercase() || c.is_ascii_digit() || c == '-'),
            "scene file name `{name}` must be lowercase letters, digits and hyphens"
        );
        let end = start + scene.len();
        writeln!(out, "    ({name:?}, {start}..{end}),").unwrap();
        start = end;
    }
    out.push_str("];\n");
    std::fs::write(out_dir.join("scenes.rs"), out).expect("writing scenes.rs");
}

fn deflated(path: &std::path::Path) -> Vec<u8> {
    let text = std::fs::read(path).expect("scene file");
    let mut to = DeflateEncoder::new(Vec::new(), Compression::default());
    to.write_all(&text)
        .and_then(|()| to.finish())
        .expect("packing a scene")
}
