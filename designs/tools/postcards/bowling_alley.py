"""Bowling Night: a retro bowling alley with neon over the lanes; a strike sends the pins flying.
Games IV: Game Night, 2027-09-13 18:00.

The picture: a dim hall of polished maple lanes running away in one-point perspective, symmetrical about the vanishing point,
which sits on the line between the two lanes of the middle pair. Over the far end hang the masking units, a dark panel across
every lane with two neon tubes along it (pink above, turquoise below) and a pale strip of pin lights under its lower edge; high
on the back wall, clear of the clock, two neon signs of plain shapes: a turquoise ball with three speed lines, and two pink
pins, one tipping. The neon is steady and lamplit, and its tubes show again as soft reflections in the lanes' finish.

The lanes are laid out as the rules give them: a lane 41.5 in wide (1.054 m) of 39 maple boards, a gutter of 9.25 in each
side, 60 ft (18.29 m) from the foul line to the head pin, an approach of 15 ft behind the foul line, the seven targeting
arrows in a V between 12 and 16 ft past the foul line (shown as plain dark marks), and the pins on 12 in centres in a
triangle of 4-3-2-1 with the head pin nearest the bowler; each pin is the regulation profile, 15 in tall and 4.766 in at its
belly, white with one red band at the neck. Lanes come in pairs with a ball return between them; behind each pin deck is the
pit with a dark curtain, kickbacks stand either side, and the sweep bar and the setting table live inside the masking.

People: one bowler, a woman with deep brown skin and her black hair in a high ponytail, in a violet long-sleeved top, dark
jeans and red bowling shoes, right-handed, on the right lane of the middle pair. She is seen from behind on the approach.

Scale: the face is a long lens from the back of the hall, 5 m up and 36.6 m behind the foul line, level with its picture
shifted so that the vanishing point sits 4 rows above the panel: 12 px a metre at the foul line (the bowler 20 px tall),
8 px a metre at the pins (a pin 3 px, the rack 9 px across). Everything that moves stays below row 28. The art comes down
over the hero lane's pin deck, 2.4 m up and 4.2 m in front of the head pin: 40 px a metre at the head pin (a pin 15 px
tall, a ball 9 px); the bowler stays on the face, the masking and its neon across the top. Lanes, gutters, kickbacks, the pit and the masking are traced
as planes and boxes in metres; pins are the profile turned and splatted as points; the ball is a sphere; the bowler is
tapering rods on a 4 x 4 grid a pixel with a hand-drawn head.

The story, 48 frames at 200 ms: the ball meets the pocket (between the 1 and 3 pins) at frame 0, the moment shown first.
The strike runs in slow motion: the head pin drives the 2, 4 and 7, the ball the 3, 5 and 9, the 3 the 6 and 10, the 5 the 8;
pins fly, bounce off the kickbacks and lie on the deck by frame 6, and the ones flung back drop into the pit by frame 15. Each
pin moves every second frame, half of them on odd frames. The bowler holds her follow-through, then raises a fist. The sweep
bar (a smoked guard board under a lit rail) comes down to guard (frames 10 to 14), sweeps the dead wood back into the pit
(16 to 19) and returns to guard; the setting table lowers a fresh rack of ten onto the spots (frames 18 to 28) and the sweep
goes up (31 to 36). Meanwhile her ball comes back up the ball return and rolls to rest (frames 18 and 20); she walks back to
it, lifts it (22, 24), takes her stance (26) and makes a four-step approach (28 to 34): push-away, downswing, backswing,
slide and release at the foul line. The ball rolls down the lane, slowing into the slow motion as it nears the pins, and
meets the fresh rack at frame 0 again: the loop closes on the same rack and the same ball with nothing moved by hand or by a
cut.

Sources: USBC Equipment Specifications and Certifications Manual (lane width, length and approach, gutters, pin spots, the
pin's profile and weight, the targeting arrows); USBC Playing Rules (a strike: all ten pins knocked down by the first ball);
the published operating cycle of a common automatic pinsetter (sweep to guard, sweep back, table sets ten, table up, sweep
up) and of a lane's ball return.

Helpers: Tones and vote (the pixel is the group with most weight among its 16 samples); CAM, rays and static for the still
hall; PROFILE and pin_points for pins; simulate for the strike; POSES, SCHEDULE and bowler for the person; NEON for the signs.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bowling-alley'
FRAMES, SPEED = 48, 200
META = {"title": "Bowling Night", "category": "creative",
        "description": "Bowling night under the neon: the ball meets the pocket and all ten pins fly, the sweep clears the "
                       "deck, a fresh rack comes down and the ball rolls back for the next frame. #bowling #neon #pixelart"}
TEXT = ('#FFF0F4', '#C4F4EC')

pk.register_ramps({
    # polished maple lanes, approach and pin deck
    'gn_bowling_maple': pk.make_ramp(['#140A06', '#341C0E', '#603818', '#8E5A2C', '#BC864C', '#E6BC80']),
    # the hall: a deep violet-navy wall and masking
    'gn_bowling_night': pk.make_ramp(['#05040A', '#0C0A18', '#171428', '#24203C', '#363052', '#504870']),
    # the neon tubes and the dark boards they light
    'gn_bowling_pink': pk.make_ramp(['#12040C', '#3A0A26', '#6E1448', '#A8226E', '#E0489E', '#FFB6DE']),
    'gn_bowling_teal': pk.make_ramp(['#021014', '#063038', '#0C5862', '#148890', '#40C6C2', '#BAFFF4']),
    # steel gutters, the sweep bar, the rack; black capping, kickbacks and the ball return
    'gn_bowling_steel': pk.make_ramp(['#060708', '#121418', '#22262C', '#383E46', '#5A626C', '#9098A2']),
    'gn_bowling_cap': pk.make_ramp(['#070608', '#121016', '#1E1A22', '#2E2A34', '#48424E', '#706A78']),
    # the pit and its curtain
    'gn_bowling_pit': pk.make_ramp(['#020203', '#060608', '#0C0C10', '#16161C', '#24242C', '#3A3A44']),
    # pins: white, with the red neck band
    'gn_bowling_pin': pk.make_ramp(['#1A1820', '#423E48', '#76727C', '#ACA8AE', '#DCD8D6', '#FFFDF6']),
    'gn_bowling_red': pk.make_ramp(['#1E0406', '#480A0E', '#7C1218', '#B01E24', '#DA3A3A', '#FF8A80']),
    # the bowler's ball: cobalt
    'gn_bowling_ball': pk.make_ramp(['#04061A', '#0A1244', '#142476', '#2040AE', '#3E6AD8', '#A0C2FF']),
    # the bowler
    'gn_bowling_skin': pk.make_ramp(['#1A0C0A', '#36180F', '#55291A', '#764028', '#985A3A', '#BC7E58']),
    'gn_bowling_hair': pk.make_ramp(['#060508', '#120E12', '#22191E', '#36282C', '#523E40', '#786058']),
    'gn_bowling_violet': pk.make_ramp(['#10061A', '#26103A', '#401C5E', '#602C86', '#8646AE', '#B884D8']),
    'gn_bowling_denim': pk.make_ramp(['#080C16', '#121A2C', '#1E2A44', '#2E3E60', '#465A82', '#7086A8']),
})
MAPLE, NIGHT, PINK, TEAL, STEEL, CAP, PIT, PIN, RED, BALL, SKIN, HAIR, VIOLET, DENIM = (
    'gn_bowling_' + w for w in ('maple', 'night', 'pink', 'teal', 'steel', 'cap', 'pit', 'pin', 'red', 'ball', 'skin',
                                'hair', 'violet', 'denim'))
RAMPS = [MAPLE, NIGHT, PINK, TEAL, STEEL, CAP, PIT, PIN, RED, BALL, SKIN, HAIR, VIOLET, DENIM]
FINE = (MAPLE, NIGHT)                     # laid in quarter steps; the others in half steps
SS = 4                                    # samples a pixel, each way
NS = N * SS


def colours(name, step):
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    return np.floor(np.asarray(step) * per + 0.5) / per


class Tones:
    """A painting kept as ramp and step for each pixel. -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)

    def dot(self, x, y, name, step):
        x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), RAMPS.index(name)

    def sprite(self, rows, x0, y0, legend, flip=False):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def lay(self):
        im = np.zeros((N, N, 3))
        for i, name in enumerate(RAMPS):
            on = (self.name == i) & (self.step >= 0)
            if on.any():
                im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]
        return im


# ---- the hall in metres: x across (0 between the middle pair), y up, z down the lanes from the foul line

LANE_W = 1.0541
HALF = LANE_W / 2
OUT = HALF + 0.2350                       # the gutter's outer edge
BOARD = LANE_W / 39
HEAD_Z = 18.288                           # foul line to the head pin's spot
DECK_Z = HEAD_Z - 0.40                    # where the brighter pin deck begins
DECK_END = HEAD_Z + 0.95                  # the deck's tail plank; the pit lies behind
PIT_END, PIT_Y = DECK_END + 0.85, -0.45
APPROACH = 4.57
MASK_Z, MASK_Y0, MASK_Y1, LIP = HEAD_Z - 0.25, 0.89, 2.40, 0.07
MASK_Y0_ART = MASK_Y0
KICK_Z, KICK_Y = HEAD_Z - 0.30, 1.30
PAIR = 3.548                              # two lanes with their gutters, the ball return's capping and a division
LANES = sorted(p * PAIR + s * 0.937 for p in range(-3, 4) for s in (-1, 1))
GAPS = [(a + OUT, b - OUT) for a, b in zip(LANES, LANES[1:])]
HERO = 0.937                              # her lane, the right one of the middle pair
SPOTS = {1: (0.0, 0.0), 2: (-0.152, 0.264), 3: (0.152, 0.264), 4: (-0.305, 0.528), 5: (0.0, 0.528), 6: (0.305, 0.528),
         7: (-0.457, 0.792), 8: (-0.152, 0.792), 9: (0.152, 0.792), 10: (0.457, 0.792)}
BALL_R = 0.1085
RETURN = dict(hood=(-0.25, 0.25, 0.0, 0.58, -2.25, -1.60), rack=(-0.17, 0.17, 0.36, 0.42, -3.30, -2.25),
              post=(-0.07, 0.07, 0.0, 0.36, -3.05, -2.80))
RACK_Y = 0.42 + BALL_R
REST_BALLS = [(-3.12, RED, 1.6), (-2.885, TEAL, 1.4)]      # two other bowlers' balls waiting on the return

CAM = {False: dict(cx=0.0, h=5.0, cz=-36.6, f=439.0, H=-4.0),
       True: dict(cx=HERO, h=2.4, cz=HEAD_Z - 4.2, f=168.0, H=-46.0)}


def project(art, P):
    c = CAM[art]
    P = np.asarray(P, float)
    d = P[..., 2] - c['cz']
    return 32 + c['f'] * (P[..., 0] - c['cx']) / d, c['H'] + c['f'] * (c['h'] - P[..., 1]) / d, d


def rays(art):
    """Each sample's ray: the camera, and a direction whose z is 1, so that a hit's t is its depth."""
    c = CAM[art]
    u = (np.arange(NS) + 0.5) / SS
    U, V = np.meshgrid(u, u)
    d = np.stack([(U - 32) / c['f'], -(V - c['H']) / c['f'], np.ones_like(U)], -1)
    return np.array([c['cx'], c['h'], c['cz']]), d


def hit_box(o, d, b):
    lo, hi = np.array([b[0], b[2], b[4]]), np.array([b[1], b[3], b[5]])
    with np.errstate(divide='ignore', invalid='ignore'):
        t0, t1 = (lo - o) / d, (hi - o) / d
    tmin = np.nanmax(np.minimum(t0, t1), axis=-1)
    tmax = np.nanmin(np.maximum(t0, t1), axis=-1)
    t = np.where((tmax >= tmin) & (tmax > 1e-6), np.maximum(tmin, 1e-6), np.inf)
    return t


def hit_ball(o, d, c, r):
    oc = o - np.asarray(c)
    a = (d * d).sum(-1)
    b = (oc * d).sum(-1)
    cc = (oc * oc).sum(-1) - r * r
    h = b * b - a * cc
    t = np.where(h >= 0, (-b - np.sqrt(np.maximum(h, 0))) / a, np.inf)
    t = np.where(t > 1e-6, t, np.inf)
    p = o + d * np.where(np.isfinite(t), t, 0)[..., None]
    return t, (p - np.asarray(c)) / r


def nearest_lane(X):
    L = np.array(LANES)
    k = np.argmin(np.abs(X[..., None] - L), axis=-1)
    return k, X - L[k]


def board_var(k, b):
    """A fixed small difference of tone for each board of each lane."""
    h = np.sin((k * 41 + b) * 12.9898) * 43758.5453
    return (h - np.floor(h)) - 0.5


def arrow_z(b):
    return 4.877 - 0.4064 * np.abs(b - 20) / 5.0


# ---- sample groups: what a sample shows, with its vote weight

GROUPS = ['wall', 'mask', 'lip', 'lane', 'deck', 'approach', 'gutter', 'cap', 'kick', 'pit', 'curtain', 'carpet', 'hood',
          'rack', 'foul', 'arrow', 'pin', 'ball', 'sweep', 'skin', 'hair', 'top', 'legs', 'shoes', 'other']
G = {g: i for i, g in enumerate(GROUPS)}
WEIGHT = np.ones(len(GROUPS))
PIN_WEIGHT = {False: 2.5, True: 5.0}
for _g, _w in (('lip', 2.0), ('foul', 3.0), ('arrow', 2.0), ('pin', 5.0), ('ball', 5.0), ('sweep', 1.5),
               ('skin', 2.6), ('hair', 2.0), ('top', 1.6), ('legs', 1.6), ('shoes', 2.4), ('other', 5.0), ('hood', 1.4),
               ('rack', 1.6)):
    WEIGHT[G[_g]] = _w
R_ = {r: i for i, r in enumerate(RAMPS)}

STATIC = {}


def static(art):
    """The still hall, traced once per version: per sample its depth, group, ramp, step and floor point."""
    if art in STATIC:
        return STATIC[art]
    o, d = rays(art)
    sh = d.shape[:2]
    best = np.full(sh, np.inf)
    kind = np.full(sh, -1)
    with np.errstate(divide='ignore', invalid='ignore'):
        tf = np.where(d[..., 1] < 0, o[1] / -d[..., 1], np.inf)
        tp = np.where(d[..., 1] < 0, (o[1] - PIT_Y) / -d[..., 1], np.inf)
    Xf, Zf = o[0] + tf * d[..., 0], o[2] + tf
    _, dxf = nearest_lane(Xf)
    opening = (Zf > DECK_END) & (np.abs(dxf) <= OUT)
    tf = np.where(opening, np.inf, tf)
    Xp, Zp = o[0] + tp * d[..., 0], o[2] + tp
    _, dxp = nearest_lane(Xp)
    tp = np.where((Zp > DECK_END) & (Zp < PIT_END) & (np.abs(dxp) <= OUT), tp, np.inf)
    tc = np.full(sh, PIT_END - o[2])
    tm = np.full(sh, MASK_Z - o[2])
    Ym = o[1] + tm * d[..., 1]
    y0 = MASK_Y0_ART if art else MASK_Y0
    tm = np.where(Ym >= y0, tm, np.inf)
    cands = [(tf, 0), (tp, 1), (tc, 2), (tm, 3)]
    for a, b in GAPS:
        cands.append((hit_box(o, d, (a, b, 0.0, KICK_Y, KICK_Z, PIT_END + 0.3)), 4))
    if not art:
        for name in ('hood', 'rack', 'post'):
            cands.append((hit_box(o, d, RETURN[name]), {'hood': 5, 'rack': 6, 'post': 6}[name]))
    for t, kd in cands:
        better = t < best
        best = np.where(better, t, best)
        kind = np.where(better, kd, kind)
    P = o + d * np.where(np.isfinite(best), best, 0)[..., None]
    X, Y, Z = P[..., 0], P[..., 1], P[..., 2]
    k, dx = nearest_lane(X)
    grp = np.full(sh, G['wall'])
    ramp = np.full(sh, R_[NIGHT])
    step = np.zeros(sh)

    def put(on, g, r, s):
        grp[on] = G[g]
        ramp[on] = R_[r]
        step[on] = np.broadcast_to(s, sh)[on]

    # the back wall and the masking with its lip of pin lights
    up = np.clip((Y - MASK_Y1) / 2.0, 0, 1)
    put(kind == 3, 'wall', NIGHT, 1.3 - 0.6 * up)
    put((kind == 3) & (Y < MASK_Y1), 'mask', NIGHT, 2.2 + 0.5 * np.clip((MASK_Y1 - Y) / 1.4, 0, 1))
    put((kind == 3) & (Y < MASK_Y1) & (Y > MASK_Y1 - 0.05), 'mask', NIGHT, 3.4)
    put((kind == 3) & (Y < y0 + LIP), 'lip', NIGHT, 4.6)
    put(kind == 2, 'curtain', PIT, 1.0 + 0.8 * np.clip((Y + 0.2) / 1.0, 0, 1))
    put(kind == 1, 'pit', PIT, 0.7)
    put(kind == 4, 'kick', CAP, 2.0 + 1.6 * np.clip((Y - 0.0) / 0.9, 0, 1) * np.clip(1 - (Z - HEAD_Z) / 1.6, 0, 1))
    put(kind == 5, 'hood', STEEL, 2.6 + 3.0 * np.clip(Y / 0.58, 0, 1) ** 2)
    put(kind == 6, 'rack', STEEL, 4.4)
    fl = kind == 0
    b = np.clip(np.floor((dx + HALF) / BOARD), 0, 38)
    var = board_var(k, b)
    lane = fl & (np.abs(dx) <= HALF) & (Z >= 0)
    near = np.clip((Z - 6.0) / 12.0, 0, 1)
    put(lane, 'lane', MAPLE, 5.0 + 0.55 * var + 0.7 * near)
    put(lane & (Z >= DECK_Z), 'deck', MAPLE, 6.5 + 0.35 * var)
    gut = fl & (np.abs(dx) > HALF) & (np.abs(dx) <= OUT) & (Z >= 0)
    g = (np.abs(dx) - HALF) / (OUT - HALF)
    put(gut, 'gutter', STEEL, 2.4 + 1.8 * np.abs(2 * g - 1) ** 2 + 0.6 * near)
    put(fl & (np.abs(dx) > OUT) & (Z >= 0), 'cap', CAP, 1.1 + 0.5 * near)
    appr = fl & (Z < 0) & (Z >= -APPROACH)
    bz = np.floor(X / BOARD)
    put(appr, 'approach', MAPLE, 4.3 + 0.5 * board_var(7, bz) + 0.4 * np.clip((Z + APPROACH) / APPROACH, 0, 1))
    put(fl & (Z < -APPROACH), 'carpet', NIGHT, 2.2)
    fw = (0.06, 0.06) if art else (0.30, 0.06)      # 3/8 in, drawn a pixel row wide on the face's long lens
    put(fl & (Z > -fw[0]) & (Z < fw[1]), 'foul', MAPLE, 1.4)
    # the targeting arrows: a dark wedge on each fifth board, pointing to the pins
    bb = 39 - b                               # boards are counted from the right
    za = arrow_z(bb)
    alen = 0.16 if art else 0.70                     # stretched on the face, where a metre is under 2 rows
    frac = (Z - (za - alen)) / alen
    arrow = lane & (bb % 5 == 0) & (bb >= 5) & (bb <= 35) & (frac >= 0) & (frac <= 1)
    xin = np.abs((dx + HALF) / BOARD - (b + 0.5))
    arrow &= xin <= (0.75 * (1 - frac) + 0.15) * (1.0 if art else 2.6)
    put(arrow, 'arrow', MAPLE, 1.6)
    STATIC[art] = dict(t=best, grp=grp, ramp=ramp, step=step, X=X, Z=Z, o=o, d=d, floor=fl & (Z >= -APPROACH))
    return STATIC[art]


# ---- pins: the regulation profile (inches up, radius in inches), turned and sampled as points

PROFILE = np.array([(0.0, 1.015), (0.75, 1.414), (2.25, 1.953), (3.375, 2.255), (4.5, 2.383), (5.875, 2.282), (7.25, 1.852),
                    (8.625, 1.236), (10.0, 0.899), (11.75, 1.001), (12.75, 1.21), (13.5, 1.273), (14.25, 1.10),
                    (14.7, 0.75), (15.0, 0.0)]) * 0.0254
PIN_H, CG = PROFILE[-1, 0], 0.145


def pin_template(ny, na):
    ys = np.linspace(0.002, PIN_H - 0.001, ny)
    r = np.interp(ys, PROFILE[:, 0], PROFILE[:, 1])
    dr = np.gradient(r, ys)
    a = np.linspace(0, 2 * np.pi, na, endpoint=False)
    Y, A = np.meshgrid(ys, a, indexing='ij')
    Rr, D = np.meshgrid(r, a, indexing='ij')[0], np.meshgrid(dr, a, indexing='ij')[0]
    P = np.stack([Rr * np.cos(A), Y - CG, Rr * np.sin(A)], -1).reshape(-1, 3)
    n = np.stack([np.cos(A), -D, np.sin(A)], -1).reshape(-1, 3)
    n /= np.linalg.norm(n, axis=-1)[:, None]
    band = ((Y > 0.236) & (Y < 0.268)).reshape(-1)
    # the base: a disc
    rb = np.linspace(0, PROFILE[0, 1], max(3, ny // 20))
    Bp = np.stack([np.outer(rb, np.cos(a)), np.full((len(rb), na), -CG), np.outer(rb, np.sin(a))], -1).reshape(-1, 3)
    P = np.concatenate([P, Bp])
    n = np.concatenate([n, np.tile([0.0, -1.0, 0.0], (len(Bp), 1))])
    band = np.concatenate([band, np.zeros(len(Bp), bool)])
    return P, n, band


TEMPLATE = {False: pin_template(40, 40), True: pin_template(150, 150)}


def rot_to(axis_dir, phi):
    """The rotation that tips the pin's up axis by phi toward the level direction axis_dir."""
    u = np.array([axis_dir[0], 0.0, axis_dir[1]])
    nrm = np.linalg.norm(u)
    if nrm < 1e-9 or abs(phi) < 1e-9:
        return np.eye(3)
    u /= nrm
    a = np.cross([0.0, 1.0, 0.0], u)
    a /= np.linalg.norm(a)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + math.sin(phi) * K + (1 - math.cos(phi)) * K @ K


# ---- the strike: each pin is struck at its own moment and flies, bounces off a kickback, falls and lies or drops into the pit.
# (lane-local x across, z past the head pin's spot; sim seconds; velocities in m/s; spin in rad/s)

LAUNCH = {1: (0.00, (-0.75, 0.9, 2.4), 11.0), 3: (0.02, (1.25, 1.1, 2.0), 12.0), 2: (0.05, (-1.45, 0.6, 1.5), 10.0),
          5: (0.06, (-0.20, 2.0, 2.6), 13.0), 6: (0.08, (1.05, 0.7, 1.6), 10.0), 4: (0.09, (-1.05, 0.5, 1.5), 9.0),
          9: (0.10, (0.30, 1.5, 2.4), 17.0), 8: (0.11, (-0.35, 0.9, 2.0), 11.0), 10: (0.12, (0.45, 0.6, 1.8), 9.0),
          7: (0.14, (-0.35, 0.5, 1.5), 8.0)}
DT = 0.040                                 # sim seconds a frame through the strike: slow motion


def simulate(i):
    """States (x, y, z of the centre of mass, heading, tilt, where) every DT from the strike, for one pin."""
    t0, v0, w = LAUNCH[i]
    sx, sz = SPOTS[i]
    p = np.array([sx, CG, sz])
    v = np.array(v0, float)
    head = math.atan2(v[2], v[0])
    phi, where = 0.0, 'stand'
    out = []
    dt = 0.002
    t = 0.0
    while len(out) < 40:
        if abs(t - len(out) * DT) < dt / 2:
            out.append((p.copy(), (math.cos(head), math.sin(head)), phi, where))
        t += dt
        if t < t0 or where in ('lie', 'pitlie'):
            if where == 'lie':
                sp = math.hypot(v[0], v[2])
                if sp > 0:
                    dec = min(sp, 3.5 * dt)
                    v[0] -= v[0] / sp * dec
                    v[2] -= v[2] / sp * dec
                p[0] += v[0] * dt
                p[2] += v[2] * dt
                if abs(p[0]) > OUT - 0.22:
                    p[0] = math.copysign(OUT - 0.22, p[0])
                    v[0] = -0.3 * v[0]
            continue
        where = 'fly'
        v[1] -= 9.8 * dt
        p += v * dt
        phi += w * dt
        if abs(p[0]) > OUT - 0.10 and p[0] * v[0] > 0:
            v[0] *= -0.45
            head = math.atan2(v[2], v[0])
        if p[2] > PIT_END - HEAD_Z - 0.15 and v[2] > 0:
            v[2] = -0.1 * v[2]
        over_deck = p[2] < DECK_END - HEAD_Z
        floor = 0.0 if over_deck else PIT_Y
        low = p[1] - (CG * abs(math.cos(phi)) + 0.06 * abs(math.sin(phi)))
        if low <= floor and v[1] < 0:
            p[1] = floor + 0.06
            phi = math.pi / 2
            v[1] = 0.0
            v[0] *= 0.5
            v[2] *= 0.5
            head = math.atan2(v[2], v[0]) if math.hypot(v[0], v[2]) > 1e-6 else head
            where = 'lie' if over_deck else 'pitlie'
    return out


SIM = {i: simulate(i) for i in SPOTS}

F_SWEEP, F_BACK = 16, 18                              # the sweep starts back, and reaches the pit
F_SET0, F_SET1 = 18, 29                              # the setting table lowers the fresh rack


def sweep_at(k):
    """The sweep bar: (bottom y, z) in lane-local metres past the head pin; it hangs inside the masking when up. It comes
    down to guard, sweeps back to the pit, returns to guard while the table sets the new rack, and goes up."""
    z_guard, z_back = -0.24, DECK_END - HEAD_Z + 0.04
    y_up, y_guard = 1.05, 0.05
    pairs = {10: (0.40, z_guard), 12: (0.18, z_guard), 16: (y_guard, 0.45), 18: (y_guard, z_back), 20: (y_guard, 0.40),
             31: (0.18, z_guard), 33: (0.40, z_guard), 35: (0.66, z_guard)}
    table = {q + j: v for q, v in pairs.items() for j in (0, 1)}
    if k in table:
        return table[k]
    if 14 <= k <= 30:
        return (y_guard, z_guard)       # back at guard from 18, while the rack is set behind it
    return (y_up, z_guard)


def sweep_z(k):
    return sweep_at(k)[1]


def old_pin(i, k):
    """Pin i of the rack that is struck: (centre, rotation, where) at frame k, or None once it is gone."""
    kk = k - ((k + i) % 2)                    # each pin moves every second frame, half of them on odd frames
    if kk < 0:
        return np.array([SPOTS[i][0], CG, SPOTS[i][1]]), np.eye(3), 'stand'
    p, hd, phi, where = SIM[i][min(kk, len(SIM[i]) - 1)]
    p = p.copy()
    if where == 'pitlie' and kk > 12 and k < F_SWEEP:
        return None                           # lifted out of the pit by the pinsetter
    if k >= F_SWEEP and where == 'lie':       # the sweep pushes the dead wood back into the pit
        zs = sweep_z(min(k - (k % 2), F_BACK))
        if p[2] < zs + 0.10:
            p[2] = zs + 0.10
        if p[2] > DECK_END - HEAD_Z:          # over the tail plank: it drops into the dark pit
            p[1] = -0.12 - 0.12 * (k - F_BACK)
            where = 'pitlie'
    if where == 'pitlie' or (where == 'fly' and p[2] > DECK_END - HEAD_Z and p[1] < -0.1):
        where = 'pit'
    return p, rot_to(hd, phi), where


def new_base(k, i):
    """Pin i of the fresh rack: its base height as the setting table lowers it, a step every second frame, half the rack on
    odd frames; None before it shows."""
    kk = k - ((k + i) % 2)
    if k < F_SET0:
        return None
    return 0.89 * float(np.clip((F_SET1 - kk) / (F_SET1 - F_SET0), 0, 1))


def pins_at(k):
    """Every pin of the hero lane at frame k: (centre world, rotation, where). The struck rack until the setter takes it,
    then the fresh one."""
    out = []
    if k < F_SET0:
        for i in SPOTS:
            st = old_pin(i, k)
            if st is not None:
                p, R, where = st
                out.append((np.array([HERO + p[0], p[1], HEAD_Z + p[2]]), R, where))
        return out
    for i in SPOTS:
        sx, sz = SPOTS[i]
        out.append((np.array([HERO + sx, new_base(k, i) + CG, HEAD_Z + sz]), np.eye(3), 'stand'))
    return out


# ---- the ball: rolled down the lane, slowing into the slow motion, through the pocket and into the pit; up the return

BALL_Z = {36: 3.9, 38: 7.5, 40: 11.0, 42: 14.2, 44: 16.6, 46: 17.6, 0: HEAD_Z - 0.16, 2: HEAD_Z + 0.40}
BALL_X = {36: HERO + 0.20, 38: HERO + 0.24, 40: HERO + 0.25, 42: HERO + 0.22, 44: HERO + 0.15, 46: HERO + 0.10,
          0: HERO + 0.075, 2: HERO + 0.02}


def hero_ball(k, pose_ball):
    """The bowler's ball at frame k: centre in world metres, or None while it is in the pit or the return."""
    kk = k - (k % 2)
    if kk in BALL_Z:
        return np.array([BALL_X[kk], BALL_R, BALL_Z[kk]])
    if 18 <= k < 22:
        return np.array([0.0, RACK_Y, -2.36 if k < 20 else -2.65])
    if pose_ball is not None:
        return pose_ball
    return None


# ---- the bowler: joints in her own frame (x her right, y up, z ahead), metres; each pose drawn as tapering rods

POSES = {
    'stand': dict(lhip=(-0.10, 0.86, 0), rhip=(0.10, 0.86, 0), lknee=(-0.10, 0.47, 0.02), rknee=(0.10, 0.47, 0.02),
                  lank=(-0.10, 0.08, 0), rank=(0.10, 0.08, 0), ltoe=(-0.10, 0.04, 0.17), rtoe=(0.10, 0.04, 0.17),
                  neck=(0, 1.42, 0), head=(0, 1.56, 0.01), lsh=(-0.19, 1.37, 0), rsh=(0.19, 1.37, 0),
                  lel=(-0.23, 1.10, 0), rel=(0.23, 1.10, 0), lhand=(-0.24, 0.84, 0.03), rhand=(0.24, 0.84, 0.03)),
    'follow': dict(lhip=(-0.10, 0.74, -0.10), rhip=(0.10, 0.76, -0.12), lknee=(-0.06, 0.45, 0.24), rknee=(0.02, 0.40, -0.48),
                   lank=(-0.06, 0.08, 0.0), rank=(-0.12, 0.13, -0.84), ltoe=(-0.06, 0.04, 0.17), rtoe=(-0.20, 0.03, -0.92),
                   neck=(0.0, 1.22, 0.30), head=(0.0, 1.35, 0.40), lsh=(-0.19, 1.18, 0.25), rsh=(0.19, 1.20, 0.28),
                   lel=(-0.45, 1.08, 0.20), rel=(0.23, 1.38, 0.55), lhand=(-0.68, 1.00, 0.15), rhand=(0.16, 1.62, 0.62)),
    'fist': dict(lhip=(-0.10, 0.86, 0), rhip=(0.10, 0.86, 0), lknee=(-0.11, 0.47, 0.03), rknee=(0.11, 0.47, 0.02),
                 lank=(-0.13, 0.08, 0), rank=(0.13, 0.08, 0), ltoe=(-0.13, 0.04, 0.17), rtoe=(0.13, 0.04, 0.17),
                 neck=(0, 1.42, 0), head=(0, 1.56, 0.01), lsh=(-0.19, 1.37, 0), rsh=(0.19, 1.38, 0),
                 lel=(-0.25, 1.10, 0.02), rel=(0.33, 1.60, 0.02), lhand=(-0.25, 0.85, 0.05), rhand=(0.31, 1.86, 0.04)),
    'walk_a': dict(lhip=(-0.10, 0.85, 0), rhip=(0.10, 0.85, 0), lknee=(-0.10, 0.48, 0.13), rknee=(0.10, 0.46, -0.08),
                   lank=(-0.10, 0.08, 0.24), rank=(0.10, 0.12, -0.24), ltoe=(-0.10, 0.04, 0.40), rtoe=(0.10, 0.03, -0.12),
                   neck=(0, 1.41, 0.02), head=(0, 1.55, 0.03), lsh=(-0.19, 1.36, 0), rsh=(0.19, 1.36, 0),
                   lel=(-0.23, 1.10, -0.08), rel=(0.23, 1.10, 0.08), lhand=(-0.24, 0.86, -0.16), rhand=(0.24, 0.86, 0.17)),
    'pick': dict(lhip=(-0.10, 0.78, -0.12), rhip=(0.10, 0.78, -0.12), lknee=(-0.10, 0.44, 0.10), rknee=(0.10, 0.44, 0.10),
                 lank=(-0.10, 0.08, -0.02), rank=(0.10, 0.08, -0.02), ltoe=(-0.10, 0.04, 0.15), rtoe=(0.10, 0.04, 0.15),
                 neck=(0, 1.22, 0.28), head=(0, 1.31, 0.40), lsh=(-0.18, 1.18, 0.24), rsh=(0.18, 1.18, 0.24),
                 lel=(-0.16, 0.98, 0.40), rel=(0.16, 0.98, 0.40), lhand=(-0.09, 0.62, 0.46), rhand=(0.09, 0.56, 0.46)),
    'carry': dict(lhip=(-0.10, 0.86, 0), rhip=(0.10, 0.86, 0), lknee=(-0.10, 0.47, 0.03), rknee=(0.10, 0.47, 0.03),
                  lank=(-0.10, 0.08, 0), rank=(0.10, 0.08, 0), ltoe=(-0.10, 0.04, 0.17), rtoe=(0.10, 0.04, 0.17),
                  neck=(0, 1.42, 0), head=(0, 1.56, 0.02), lsh=(-0.19, 1.37, 0.02), rsh=(0.19, 1.37, 0.02),
                  lel=(-0.22, 1.06, 0.10), rel=(0.21, 1.02, 0.10), lhand=(-0.08, 1.12, 0.24), rhand=(0.10, 1.00, 0.24)),
    'push': dict(lhip=(-0.10, 0.84, 0), rhip=(0.10, 0.84, 0), lknee=(-0.10, 0.46, -0.06), rknee=(0.10, 0.47, 0.14),
                 lank=(-0.10, 0.12, -0.24), rank=(0.10, 0.08, 0.22), ltoe=(-0.10, 0.03, -0.12), rtoe=(0.10, 0.04, 0.38),
                 neck=(0, 1.40, 0.06), head=(0, 1.53, 0.09), lsh=(-0.19, 1.35, 0.04), rsh=(0.19, 1.35, 0.05),
                 lel=(-0.20, 1.12, 0.24), rel=(0.20, 1.10, 0.26), lhand=(-0.04, 1.10, 0.46), rhand=(0.14, 1.00, 0.46)),
    'down': dict(lhip=(-0.10, 0.83, 0), rhip=(0.10, 0.83, 0), lknee=(-0.10, 0.46, 0.15), rknee=(0.10, 0.45, -0.08),
                 lank=(-0.10, 0.08, 0.24), rank=(0.10, 0.12, -0.25), ltoe=(-0.10, 0.04, 0.40), rtoe=(0.10, 0.03, -0.12),
                 neck=(0, 1.38, 0.10), head=(0, 1.51, 0.13), lsh=(-0.19, 1.33, 0.08), rsh=(0.19, 1.33, 0.08),
                 lel=(-0.42, 1.12, 0.14), rel=(0.25, 1.06, 0.06), lhand=(-0.58, 1.02, 0.18), rhand=(0.27, 0.78, 0.04)),
    'back': dict(lhip=(-0.10, 0.80, 0), rhip=(0.10, 0.80, 0), lknee=(-0.10, 0.45, -0.10), rknee=(0.10, 0.44, 0.18),
                 lank=(-0.10, 0.13, -0.30), rank=(0.10, 0.08, 0.24), ltoe=(-0.10, 0.03, -0.20), rtoe=(0.10, 0.04, 0.40),
                 neck=(0, 1.32, 0.20), head=(0, 1.45, 0.27), lsh=(-0.19, 1.28, 0.16), rsh=(0.19, 1.29, 0.14),
                 lel=(-0.46, 1.08, 0.24), rel=(0.24, 1.10, -0.18), lhand=(-0.66, 0.98, 0.22), rhand=(0.25, 1.18, -0.46)),
    'release': dict(lhip=(-0.10, 0.70, -0.08), rhip=(0.10, 0.71, -0.10), lknee=(-0.07, 0.42, 0.25), rknee=(0.04, 0.36, -0.42),
                    lank=(-0.07, 0.08, 0.02), rank=(-0.06, 0.13, -0.78), ltoe=(-0.07, 0.04, 0.19), rtoe=(-0.12, 0.03, -0.86),
                    neck=(0.0, 1.16, 0.34), head=(0.0, 1.28, 0.45), lsh=(-0.19, 1.12, 0.28), rsh=(0.19, 1.13, 0.30),
                    lel=(-0.46, 1.02, 0.22), rel=(0.22, 0.70, 0.36), lhand=(-0.68, 0.96, 0.18), rhand=(0.18, 0.28, 0.40)),
}
POSES['walk_b'] = dict(POSES['walk_a'])
for _a, _b in (('lknee', 'rknee'), ('lank', 'rank'), ('ltoe', 'rtoe'), ('lhand', 'rhand'), ('lel', 'rel')):
    _l, _r = POSES['walk_a'][_a], POSES['walk_a'][_b]
    POSES['walk_b'][_a] = (_l[0], _r[1], _r[2])
    POSES['walk_b'][_b] = (_r[0], _l[1], _l[2])
POSES['rise'] = {n: tuple(0.5 * (a + b) for a, b in zip(POSES['follow'][n], POSES['stand'][n])) for n in POSES['stand']}
BALL_IN = {'carry': (0.01, 1.08, 0.34), 'push': (0.05, 1.05, 0.56), 'down': (0.27, 0.66, 0.04), 'back': (0.25, 1.24, -0.56),
           'release': (0.17, BALL_R, 0.46)}

# frame: (pose, x, z of her root, yaw in degrees: 0 faces the pins, 90 faces left, 180 faces us); each held until the next
SCHEDULE = {34: ('release', HERO, 0.0, 0), 36: ('follow', HERO, 0.03, 0), 2: ('rise', HERO, 0.03, 0),
            4: ('fist', HERO, 0.0, 0), 8: ('stand', HERO, 0.0, 0), 10: ('stand', 0.90, -0.12, 90),
            12: ('walk_a', 0.80, -0.62, 165), 14: ('walk_b', 0.67, -1.32, 165), 16: ('walk_a', 0.55, -2.0, 165),
            18: ('stand', 0.47, -2.62, 90), 22: ('pick', 0.47, -2.62, 90), 24: ('carry', 0.47, -2.66, 90),
            26: ('carry', HERO - 0.02, -3.05, 0), 28: ('push', HERO - 0.01, -2.35, 0), 30: ('down', HERO, -1.55, 0),
            32: ('back', HERO, -0.80, 0)}


def schedule(k):
    keys = sorted(SCHEDULE)
    prev = [q for q in keys if q <= k]
    return SCHEDULE[prev[-1] if prev else keys[-1]]


def bowler(k):
    """Her joints in world metres, the facing, and the ball's place if she holds it."""
    pose, x0, z0, yaw = schedule(k)
    a = math.radians(yaw)
    fwd = np.array([-math.sin(a), 0.0, math.cos(a)])
    right = np.array([math.cos(a), 0.0, math.sin(a)])
    root = np.array([x0, 0.0, z0])

    def w(p):
        return root + p[0] * right + np.array([0.0, p[1], 0.0]) + p[2] * fwd
    J = {n: w(p) for n, p in POSES[pose].items()}
    ball = None
    if pose == 'pick':
        ball = np.array([0.0, RACK_Y, -2.65])
    elif pose in BALL_IN:
        ball = w(BALL_IN[pose])
    return J, yaw, ball


def bowler_rods(J):
    """(from, to, radius, group, ramp, step base) in drawing order."""
    pel = 0.5 * (J['lhip'] + J['rhip']) + [0, 0.06, 0]
    rods = []
    for s in ('l', 'r'):
        rods += [(J[s + 'hip'], J[s + 'knee'], 0.080, 'legs', DENIM, 3.4), (J[s + 'knee'], J[s + 'ank'], 0.072, 'legs', DENIM, 3.2),
                 (J[s + 'ank'] + [0, -0.03, 0], J[s + 'toe'], 0.045, 'shoes', RED, 4.0)]
    rods += [(J['lhip'], J['rhip'], 0.10, 'legs', DENIM, 3.4), (pel, J['neck'] - [0, 0.04, 0], 0.135, 'top', VIOLET, 3.6),
             (J['lsh'], J['rsh'], 0.072, 'top', VIOLET, 3.6), (J['neck'], J['head'], 0.05, 'skin', SKIN, 4.0)]
    for s in ('l', 'r'):
        d = J[s + 'hand'] - J[s + 'el']
        d = d / max(np.linalg.norm(d), 1e-6)
        rods += [(J[s + 'sh'], J[s + 'el'], 0.050, 'top', VIOLET, 3.4), (J[s + 'el'], J[s + 'hand'] - d * 0.03, 0.044, 'top', VIOLET, 3.4),
                 (J[s + 'hand'] - d * 0.03, J[s + 'hand'] + d * 0.05, 0.042, 'skin', SKIN, 4.4)]
    return rods


HEADS = {   # h hair, H lit hair, S lit skin, s skin, d skin in shade, e eye
    'back': ['.Hh.', 'Hhhh', 'hhhh', '.hh.'],
    'side': ['.HHh', 'SShh', 'Sehh', '.dd.'],
    'front': ['.HH.', 'hSSh', 'hSsh', '.dd.'],
}
HEAD_INK = dict(h=(HAIR, 1.2), H=(HAIR, 3.2), S=(SKIN, 5.6), s=(SKIN, 4.4), d=(SKIN, 3.4), e=(HAIR, 0.0))


# ---- neon: shapes in panel pixels on the wall and the masking, a tube and a dark board inside it

def sign_pin(X, Y, cx, base, height, tilt, hr, bw):
    """A neon sign's pin, in panel pixels, standing at (cx, base) and tipped by tilt radians: a round head, a narrow neck and
    a full belly on a flat foot. Returns (inside, neck stripe) as booleans over the sample arrays."""
    c, si = math.cos(tilt), math.sin(tilt)
    dx, dv = X - cx, Y - base
    x = dx * c + dv * si
    h = -(-dx * si + dv * c)
    H = height
    head = np.hypot(x, h - (1 - hr) * H) <= hr * H
    t = np.clip((h - 0.55 * H) / (0.23 * H), 0, 1)
    neck = (h >= 0.55 * H) & (h <= 0.80 * H) & (np.abs(x) <= 0.075 * H + 0.10 * H * (1 - t) ** 2)
    belly = ((x / (bw * H)) ** 2 + ((h - 0.30 * H) / (0.28 * H)) ** 2 <= 1) & (h >= 0)
    foot = (h >= 0) & (h <= 0.12 * H) & (np.abs(x) <= 0.10 * H)
    inside = head | neck | belly | foot
    mid = 0.5 * (0.58 * H + (1 - 2 * hr) * H)          # halfway between the belly's top and the head's foot
    stripe = inside & (np.abs(h - mid) <= 0.45)
    return inside, stripe


def neon_shapes(art):
    """(sdf function over panel pixel arrays, ramp, filled)"""
    if art:
        ring = (14.5, 8.5, 5.4)
        lines = [(1.0, 5.5, 7.0), (0.5, 8.5, 7.2), (1.0, 11.5, 7.0)]
        pins = [(44.5, 15.0, 14.0, 0.0), (54.0, 15.0, 14.0, 0.40)]
        stripes = []
    else:
        ring = (10.5, 8.5, 4.4)
        lines = [(1.0, 6.5, 4.2), (0.5, 8.5, 4.4), (1.0, 10.5, 4.2)]
        pins = [(50.0, 15.5, 13.5, 0.0), (57.5, 15.5, 13.5, 0.40)]
        stripes = [(PINK, 25.5), (TEAL, 27.5)]
    out = []
    cx, cy, r = ring
    out.append((lambda X, Y: np.hypot(X - cx, Y - cy) - r, TEAL, True))
    for x0, y0, x1 in lines:
        out.append((lambda X, Y, x0=x0, y0=y0, x1=x1: np.hypot(np.maximum(np.maximum(x0 - X, X - x1), 0), Y - y0), TEAL, False))
    return out, stripes, pins


NEON = {}
TUBE_STEP, STRIPE_STEP = 6.4, 4.2          # the sign pins' flat fill and their neck stripe


def neon(art):
    """Each neon pixel: ramp and step (tube, board or glow), from shapes sampled 4 x 4 a pixel."""
    if art in NEON:
        return NEON[art]
    u = (np.arange(NS) + 0.5) / SS
    X, Y = np.meshgrid(u, u)
    tube = {PINK: np.zeros((N, N)), TEAL: np.zeros((N, N))}
    board = {PINK: np.zeros((N, N)), TEAL: np.zeros((N, N))}
    shapes, stripes, pins = neon_shapes(art)
    for f, ramp, filled in shapes:
        d = f(X, Y)
        tb = (np.abs(d) <= 0.55).reshape(N, SS, N, SS).mean(axis=(1, 3))
        tube[ramp] = np.maximum(tube[ramp], tb)
        if filled:
            bd = (d < -0.55).reshape(N, SS, N, SS).mean(axis=(1, 3))
            board[ramp] = np.maximum(board[ramp], bd)
    out = {}
    for ramp in (PINK, TEAL):
        on = tube[ramp] >= 0.35
        for y, x in zip(*np.nonzero(board[ramp] >= 0.5)):
            out[(x, y)] = (ramp, 5.4 if ramp == PINK else 2.0)
        for y, x in zip(*np.nonzero(on)):
            out[(x, y)] = (ramp, 6.8)
    # the pink pins: one flat tone, with a darker stripe across the neck
    for px_, base, hgt, tilt in pins:
        inside, stripe = sign_pin(X, Y, px_, base, hgt, tilt, *((0.16, 0.27) if art else (0.145, 0.22)))
        cov = inside.reshape(N, SS, N, SS).mean(axis=(1, 3))
        st = stripe.reshape(N, SS, N, SS).mean(axis=(1, 3))
        for y, x in zip(*np.nonzero(cov >= 0.55)):
            band = st[y, x] >= 0.4
            out[(x, y)] = (PINK, STRIPE_STEP if band else TUBE_STEP)
    if not art:
        # the masking's two tubes, broken where one pair's masking meets the next
        mx = [32 + CAM[False]['f'] * g / (MASK_Z - CAM[False]['cz']) for g in (-PAIR / 2, PAIR / 2)]
        for ramp, y in stripes:
            for x in range(N):
                if any(abs(x + 0.5 - m) < 0.9 for m in mx):
                    continue
                out[(x, int(y))] = (ramp, 6.4)
    # a soft glow one pixel round each tube, on the wall only
    glow = {}
    for (x, y), (ramp, st) in out.items():
        if st < 6:
            continue
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                q = (x + dx, y + dy)
                if q not in out and 0 <= q[0] < N and 0 <= q[1] < N:
                    glow[q] = (ramp, 1.5)
    out.update({q: v for q, v in glow.items() if q not in out})
    NEON[art] = out
    return out


# ---- one frame

def vote(grp, ramp, step):
    """Each pixel: the group with most weight among its samples, then that group's commonest ramp, at its samples' mean step."""
    g = grp.reshape(N, SS, N, SS).transpose(0, 2, 1, 3).reshape(N * N, SS * SS)
    r = ramp.reshape(N, SS, N, SS).transpose(0, 2, 1, 3).reshape(N * N, SS * SS)
    s = step.reshape(N, SS, N, SS).transpose(0, 2, 1, 3).reshape(N * N, SS * SS)
    pix = np.repeat(np.arange(N * N), SS * SS)
    acc = np.zeros((N * N, len(GROUPS)))
    np.add.at(acc, (pix, g.reshape(-1)), WEIGHT[g.reshape(-1)])
    win = np.argmax(acc, axis=1)
    sel = g == win[:, None]
    cnt = np.zeros((N * N, len(RAMPS)))
    np.add.at(cnt, (pix, r.reshape(-1)), sel.reshape(-1).astype(float))
    rw = np.argmax(cnt, axis=1)
    m = sel & (r == rw[:, None])
    st = (s * m).sum(1) / np.maximum(m.sum(1), 1)
    T = Tones()
    T.name = rw.reshape(N, N)
    T.step = st.reshape(N, N)
    return T, win.reshape(N, N)


def splat(art, pts, nrm, ramps, steps, group, zb, grp, ramp, step):
    """Points in world metres drawn into the sample buffers where they are nearer than what is there."""
    u, v, d = project(art, pts)
    iu, iv = np.floor(u * SS).astype(int), np.floor(v * SS).astype(int)
    ok = (iu >= 0) & (iu < NS) & (iv >= 0) & (iv < NS) & (d > 0)
    iu, iv, d, ramps, steps = iu[ok], iv[ok], d[ok], ramps[ok], steps[ok]
    order = np.argsort(-d, kind='stable')
    iu, iv, d, ramps, steps = iu[order], iv[order], d[order], ramps[order], steps[order]
    nearer = d < zb[iv, iu]
    iu, iv, d, ramps, steps = iu[nearer], iv[nearer], d[nearer], ramps[nearer], steps[nearer]
    zb[iv, iu] = d
    grp[iv, iu] = G[group]
    ramp[iv, iu] = ramps
    step[iv, iu] = steps


LIGHT = np.array([0.0, 0.62, -0.78])
LIGHT /= np.linalg.norm(LIGHT)


def draw_pins(art, k, S, zb, grp, ramp, step):
    P0, n0, band = TEMPLATE[art]
    view = CAM[art]
    racks = [(np.array([c + sx, CG, HEAD_Z + sz]), np.eye(3), 'stand') for c in LANES if abs(c - HERO) > 0.1
             and abs(c) < 5.5 for sx, sz in SPOTS.values()] if not art else []
    for C, R, where in pins_at(k) + racks:
        pts = P0 @ R.T + C
        n = n0 @ R.T
        cam = np.array([view['cx'], view['h'], view['cz']])
        facing = ((cam - pts) * n).sum(-1) > -0.02
        lam = np.clip(n @ LIGHT, 0, 1)
        top = np.clip(n[:, 1], 0, 1)
        lit = 0.30 + 0.55 * lam + 0.15 * top
        if where == 'pit':
            lit = lit * np.clip(1 + C[1] / 0.35, 0.12, 1)
        if C[1] > MASK_Y0 - 0.2:                   # high in the setter, out of the pin lights
            lit = lit * np.clip(1 - (C[1] - MASK_Y0 + 0.2) / 0.6, 0.3, 1)
        rp = np.where(band, R_[RED], R_[PIN])
        st = np.where(band, 2.0 + 6.0 * lit, 1.4 + 8.2 * lit)
        f = facing
        splat(art, pts[f], n[f], rp[f], st[f], 'pin', zb, grp, ramp, step)


def contact_shadows(art, k, S, grp, step, extra):
    """Darken the floor under pins, balls and her feet."""
    fl = S['floor'] & np.isin(S['grp'], [G['deck'], G['lane'], G['gutter'], G['approach'], G['arrow']])
    X, Z = S['X'], S['Z']
    dark = np.zeros(X.shape)
    for C, R, where in pins_at(k):
        if where == 'pit':
            continue
        up = R[:, 1]
        if up[1] > 0.8 and C[1] < CG + 0.02:
            q = ((X - C[0]) / 0.065) ** 2 + ((Z - C[2] - 0.07) / 0.13) ** 2
            dark = np.maximum(dark, np.where(q < 1, 1.6 * (1 - 0.5 * q), 0))
        elif C[1] < 0.2:
            ax = np.array([up[0], up[2]])
            ax = ax / max(np.linalg.norm(ax), 1e-6)
            ex, ez = X - (C[0] + ax[0] * 0.03), Z - (C[2] + ax[1] * 0.03)
            along = ex * ax[0] + ez * ax[1]
            across = -ex * ax[1] + ez * ax[0]
            q = (along / 0.21) ** 2 + (across / 0.075) ** 2
            dark = np.maximum(dark, np.where(q < 1, 1.3, 0))
    for c, rx, rz, s in extra:
        q = ((X - c[0]) / rx) ** 2 + ((Z - c[2]) / rz) ** 2
        dark = np.maximum(dark, np.where(q < 1, s * (1 - 0.4 * q), 0))
    on = fl & (grp == S['grp'])
    step[on] = np.maximum(0, step[on] - dark[on])


def draw_rods(art, rods, zb, grp, ramp, step):
    for A, B, r, group, rp, base in rods:
        (ua, va, da), (ub, vb, db) = [project(art, p) for p in (A, B)]
        ra, rb = CAM[art]['f'] * r / da, CAM[art]['f'] * r / db
        ua, va, ub, vb, ra, rb = (float(q) * SS for q in (ua, va, ub, vb, ra, rb))
        x0, x1 = int(max(0, math.floor(min(ua, ub) - max(ra, rb) - 1))), int(min(NS, math.ceil(max(ua, ub) + max(ra, rb) + 1)))
        y0, y1 = int(max(0, math.floor(min(va, vb) - max(ra, rb) - 1))), int(min(NS, math.ceil(max(va, vb) + max(ra, rb) + 1)))
        if x1 <= x0 or y1 <= y0:
            continue
        yy, xx = np.mgrid[y0:y1, x0:x1] + 0.5
        ex, ey = ub - ua, vb - va
        L = ex * ex + ey * ey
        t = np.clip(((xx - ua) * ex + (yy - va) * ey) / max(L, 1e-9), 0, 1)
        cx, cy = ua + t * ex, va + t * ey
        rr = ra + t * (rb - ra)
        dist = np.hypot(xx - cx, yy - cy)
        cover = dist <= rr
        dep = float(da) + t * (float(db) - float(da)) - r
        sub = zb[y0:y1, x0:x1]
        on = cover & (dep < sub)
        # light from above and a little to the left: the lit edge on top
        ox, oy = (xx - cx) / np.maximum(rr, 1e-6), (yy - cy) / np.maximum(rr, 1e-6)
        lit = np.clip(0.5 - 0.42 * oy - 0.25 * ox, 0, 1)
        sub[on] = dep[on]
        grp[y0:y1, x0:x1][on] = G[group]
        ramp[y0:y1, x0:x1][on] = R_[rp]
        step[y0:y1, x0:x1][on] = (base - 1.2 + 2.6 * lit)[on]


def sweep(S, box, zb, grp, ramp, step):
    """The sweep bar: a smoked guard board that dims what is behind it, under a lit steel top rail. Drawn so, its moves change
    little of the panel by much."""
    t = hit_box(S['o'], S['d'], box)
    on = t < zb
    P = S['o'] + S['d'] * np.where(np.isfinite(t), t, 0)[..., None]
    rail = on & (P[..., 1] > box[3] - 0.045)
    board = on & ~rail
    step[board] = np.maximum(0, step[board] - 0.5)
    step[rail] = np.minimum(10, step[rail] + 1.0)      # its rail, a lit edge over whatever it crosses


def draw_ball(art, S, c, rp, base, zb, grp, ramp, step, group='ball'):
    t, n = hit_ball(S['o'], S['d'], c, BALL_R)
    on = t < zb
    if not on.any():
        return
    lam = np.clip(n @ LIGHT, 0, 1)
    h = LIGHT + np.array([0.0, 0.0, -1.0])
    h /= np.linalg.norm(h)
    spec = np.clip(n @ h, 0, 1) ** 24
    zb[on] = t[on]
    grp[on] = G[group]
    ramp[on] = R_[rp]
    step[on] = (base + 4.4 * lam + 3.0 * spec)[on]


def picture(art, k=0):
    S = static(art)
    zb = S['t'].copy()
    grp, ramp, step = S['grp'].copy(), S['ramp'].copy(), S['step'].copy()
    J = yaw = held = None
    if not art:
        J, yaw, held = bowler(k)
    ball = hero_ball(k, held)
    extra = []
    if ball is not None and ball[1] < 0.2:
        extra.append((ball, 0.12, 0.16, 1.4))
    if J is not None:
        for s in ('lank', 'rank'):
            if J[s][1] < 0.1:
                extra.append((J[s] + [0, 0, 0.06], 0.13, 0.16, 1.0))
    contact_shadows(art, k, S, grp, step, extra)
    draw_pins(art, k, S, zb, grp, ramp, step)
    # the sweep bar and the setting table, in the hero lane's own metres
    ys, zs = sweep_at(k)
    sweep(S, (HERO - OUT + 0.02, HERO + OUT - 0.02, ys, ys + 0.26, HEAD_Z + zs, HEAD_Z + zs + 0.04), zb, grp, ramp, step)
    if ball is not None:
        draw_ball(art, S, ball, BALL, 1.4, zb, grp, ramp, step)
    if not art:
        for z, rp, base in REST_BALLS:
            draw_ball(art, S, (0.0, RACK_Y, z), rp, base, zb, grp, ramp, step, group='other')
        draw_rods(art, bowler_rods(J), zb, grp, ramp, step)
    WEIGHT[G['pin']] = PIN_WEIGHT[art]
    WEIGHT[G['ball']] = WEIGHT[G['other']] = 5.0 if art else 1.3      # a 3 px ball by majority is a square, not a plus
    T, win = vote(grp, ramp, step)
    for (x, y), (rp, st) in neon(art).items():
        if win[y, x] in (G['wall'], G['mask']):
            T.name[y, x], T.step[y, x] = R_[rp], st
    if not art:
        view = 'back' if abs(yaw) < 45 else ('side' if abs(yaw) < 135 else 'front')
        u, v, _ = project(False, J['head'])
        T.sprite(HEADS[view], int(math.floor(u - 2.0)), int(math.floor(v - 1.5)), HEAD_INK, flip=(view == 'side' and yaw < 0))
    im = T.lay()
    return reflect(art, im, win)


REFL = {}


def reflect(art, im, win):
    """The lanes' finish: the still hall above, mirrored in the floor, softened, mixed in faintly."""
    if art:
        return im
    if 'map' not in REFL:
        c = CAM[False]
        dM = MASK_Z - c['cz']
        r_floor = c['H'] + c['f'] * c['h'] / dM
        base = REFL['base'] = picture_still()
        out = np.zeros_like(base)
        wgt = np.zeros((N, N))
        for y in range(N):
            ry = 2 * r_floor - (y + 0.5)
            acc, n = np.zeros((N, 3)), 0
            for o in (-1.5, -0.5, 0.5, 1.5):
                yy = int(math.floor(ry + o))
                if 0 <= yy < N:
                    acc += base[yy]
                    n += 1
            if n:
                out[y] = acc / n
                wgt[y] = 0.22 * np.clip((ry - 0) / 30, 0.3, 1)
        REFL['map'] = (out, wgt)
    out, wgt = REFL['map']
    on = np.isin(win, [G['lane'], G['deck'], G['approach']])
    a = (wgt * on)[..., None]
    lum = out @ [0.299, 0.587, 0.114]
    a = a * np.clip((lum[..., None] - 25) / 60, 0, 1)    # only light things show in the finish
    return im * (1 - a) + np.maximum(im, out) * a


def picture_still():
    """The face's still hall with its neon, for the reflection."""
    S = static(False)
    T, win = vote(S['grp'].copy(), S['ramp'].copy(), S['step'].copy())
    for (x, y), (rp, st) in neon(False).items():
        if win[y, x] in (G['wall'], G['mask']):
            T.name[y, x], T.step[y, x] = R_[rp], st
    return T.lay()


def calm(ims):
    """Drop one-frame visits: where a pixel is lighter or darker than both its neighbouring frames (two crossing pins, a pin
    passing a band), it keeps the frame before's colour, so that nothing blinks faster than twice a second."""
    fr = np.clip(np.round(np.stack(ims)), 0, 255).astype(np.uint8)
    for _ in range(3):
        L = pk.lightness(fr)
        a, b = np.roll(L, 1, axis=0), np.roll(L, -1, axis=0)
        odd = ((L - a > 8) & (L - b > 8)) | ((a - L > 8) & (b - L > 8))
        if not odd.any():
            break
        prev = np.roll(fr, 1, axis=0)
        fr = np.where(odd[..., None], prev, fr)
    return fr


def paint_version(v):
    ims = calm([picture(v.art, k) for k in range(FRAMES)])
    frames = [{(x, y): hexc(tuple(int(c) for c in im[y, x])) for y in range(N) for x in range(N)} for im in ims]
    pk.press(v, frames, 'game')


def ground():
    im = picture(False)
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 31]))) for y in range(4, 26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'hall': ground()})
    pk.finish(problems, code)
