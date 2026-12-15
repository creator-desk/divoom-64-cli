"""hoh-rainforest: Hoh Rainforest, in the Washington series.

The picture. A clearing in the Hoh Rainforest after rain. Huge bigleaf maples stand on both sides, their thick limbs
bending in over the clearing until they make an arch, and every limb is coated in moss that hangs in deep uneven
curtains, gold-green where the light comes through and dark where it does not. Between the trees the mist glows pale
green-gold, with paler maples fading into it and slanting shafts of soft light. Sword ferns arch in fans along the
bottom. In the clearing walks one Roosevelt elk, small: tan, with a dark mane, a pale rump and a modest pair of antlers.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the elk stands in the light with its head lifted. It lowers
its head, walks on behind the right-hand maple and is gone; the clearing lies empty for a moment; it steps out from
behind the left-hand maple, crosses into the light, stops and lifts its head. The shafts of light swell and fade once, and
a few bright drops form on the tips of the ferns and the moss, hang, and fall.

The face. The same clearing from a little further back: the trunks keep to the side columns and the arch closes above the
clock, so that the clock and the date stand on the pale mist alone. Nothing at x 10-54 above row 28 moves.

Ramps and helpers: the series' wa_* ramps live in skagit_tulips.py. This file adds wa_hoh_light (mist and light, deep
green to pale gold; safe behind the series' text from step 4.4), wa_hoh_moss (blue-green shade through moss green and
lime to gold), wa_hoh_bark and wa_hoh_fern. limb() draws a mossy trunk or limb along a spline, drape() hangs a curtain of
moss from one, fern() is a sword fern, and walk() gives the elk's legs, whose hooves hold the ground they stand on.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hoh-rainforest'
FRAMES, SPEED = 48, 200
META = {"title": "Hoh Rainforest", "category": "nature",
        "description": "Giant maples draped in moss arch over a clearing in the Hoh Rainforest, ferns dripping, as a "
                       "Roosevelt elk steps through the green light. #washington #rainforest #pixelart"}
TEXT = ('#0A2440', '#520832')         # the Washington series' pair, set in skagit_tulips.py
SAFE = 4.4                            # the lowest step of wa_hoh_light that keeps the text at 4.5:1

pk.register_ramps({
    # mist and light: deep fir green (0-1), wet green (2-3), pale green (4-6), green-gold (7-8), cream (9-10)
    'wa_hoh_light': pk.make_ramp(['#1C5A50', '#3C8A68', '#72B480', '#A6D292', '#D0E8A4', '#EEF6C0', '#FFFBE0']),
    # moss: blue-green shade (0-2), moss green (3-4), lime (5-7), gold (8-10)
    'wa_hoh_moss': pk.make_ramp(['#0B2A2C', '#164430', '#2F642C', '#5C8A2A', '#94B232', '#CCD44C', '#F4EC8C']),
    # wet bark: green-black to grey-brown
    'wa_hoh_bark': pk.make_ramp(['#14221F', '#223026', '#38402C', '#565438', '#7E7450', '#AC9C70']),
    # sword fern: blue-green shade (0-2), clear green (4-6), fresh light green (8-10)
    'wa_hoh_fern': pk.make_ramp(['#06282E', '#0B4038', '#15603F', '#2F8A44', '#6CBC50', '#B4E474', '#E8FAB4']),
})
ELK = {'t': '#B07844', 'd': '#42261F', 'p': '#F2CE98', 'b': '#6A4029'}   # tan, mane, rump, antlers and legs
DROP = '#F6FFF0'


# ---- helpers (from the opener)

def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def spline(pts, per=14):
    """A smooth curve (Catmull-Rom) through points of any number of values."""
    q = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for t in np.linspace(0, 1, per, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [q[-1]])


# ---- maples

def limb(im, pts, seed=0, lift=0.0, haze=None):
    """A trunk or limb: a tapering tube through pts (x, y, width). Wet bark shows along its shaded underside; the rest is
    a thick coat of moss in soft lengths, brightest toward the light. haze: (step, share), how it fades into the mist.
    Returns its mask."""
    q = spline(pts)
    d = np.gradient(q[:, :2], axis=0)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q[:, :2], axis=0).T))])
    best, tone = np.full((N, N), 9.0), np.zeros((N, N))
    along, across = np.zeros((N, N)), np.zeros((N, N))
    for (x, y, w), (dx, dy), r in zip(q, d, run):
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        if nx * LIGHT[0] + ny * LIGHT[1] < 0:
            nx, ny = -nx, -ny
        ux, uy = XX - x, YY - y
        side = (ux * nx + uy * ny) / (w / 2)
        half = w / 2 * (0.86 + 0.34 * vn(r + 40 * (side > 0), seed, 3.4, 5))      # lumps of moss along both edges
        far = np.hypot(ux, uy) / half
        on = far < best
        best = np.where(on, far, best)
        tone, along = np.where(on, side, tone), np.where(on, r, along)
        across = np.where(on, side * w / 2, across)
    mask = best < 1.0
    length = vn(along * 0.30, across, 1.5, seed + 8)
    s = 3.5 + 2.3 * tone + 3.0 * (length - 0.5) + lift
    moss = colours('wa_hoh_moss', whole(np.clip(s, 0.6, 8.4)))
    bark = colours('wa_hoh_bark', whole(np.clip(2.4 + 1.2 * tone + 3.0 * (length - 0.5) + lift, 0.6, 6)))
    bare = (tone < -0.2) & (vn(along * 0.45, across, 3.0, seed + 17) > 0.5)
    col = np.where(bare[..., None], bark, moss)
    if haze:
        col = col + (arr(ramp('wa_hoh_light', haze[0])) - col) * haze[1]
    im[mask] = col[mask]
    return mask


def drape(im, on, x0, x1, long, seed=0, lift=0.0, haze=None):
    """A curtain of moss hung under a limb (its mask `on`) from column x0 to x1: soft folds, each with its own length and
    tone, the longest a little off the middle, the ends ragged and golden where light comes through them."""
    wide = x1 - x0 + 1
    off = 0.5 + 0.36 * (float(_hash(seed, 3, 1)) - 0.5)
    for i in range(wide):
        px = x0 + i
        if not 0 <= px < N or not on[:, px].any():
            continue
        top = int(np.where(on[:, px])[0].max())
        u = (i + 0.5) / wide
        bell = max(0.0, 1 - (abs(u - off) / max(off, 1 - off)) ** 1.6)
        fold = float(vn(i, seed, 2.3, seed + 2))
        rag = float(_hash(i, seed, 6))
        n = max(2, int(round(long * (0.22 + 0.78 * bell) * (0.46 + 0.50 * fold + 0.40 * rag))))
        for j in range(n):
            py = top + 1 + j
            if py >= N:
                break
            v = j / n
            s = 2.9 + 2.6 * (fold - 0.45) + 2.6 * (rag - 0.5) + 3.8 * ease((v - 0.30) / 0.65) - 1.2 * (j < 1) + lift
            s += 0.9 * (float(vn(i * 1.4, j * 0.5, 2.2, seed + 9)) - 0.5)
            c = colours('wa_hoh_moss', np.array(whole(min(8.4, max(0.9, s)))))
            if haze:
                c = c + (arr(ramp('wa_hoh_light', haze[0])) - c) * haze[1]
            im[py, px] = c


def leaves(im, blobs, seed=0, lift=0.0, haze=None):
    """Maple leaves against the light: overlapping ragged rounds (x, y, radius, brighter by), back to front."""
    for i, (cx, cy, r, more) in enumerate(blobs):
        ux, uy = XX - cx, (YY - cy) * 1.25
        g = vn(XX, YY, 1.9, seed + 13 * i)
        on = np.hypot(ux, uy) < r * (0.74 + 0.50 * g)
        s = 4.0 + more + lift + 2.2 * (ux * LIGHT[0] + uy * LIGHT[1]) / r + 1.4 * (g - 0.5)
        col = colours('wa_hoh_moss', whole(np.clip(s, 1.0, 8.6)))
        if haze:
            col = col + (arr(ramp('wa_hoh_light', haze[0])) - col) * haze[1]
        im[on] = col[on]


def pinholes(im):
    """Fill single see-through pixels in the trees (they twinkle like eyes) with the colour beside them."""
    for _ in range(2):
        gap = im[..., 0] < 0
        for y, x in zip(*np.where(gap)):
            beside = [(y + b, x + a) for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1)) if 0 <= x + a < N and 0 <= y + b < N]
            solid = [q for q in beside if not gap[q]]
            if len(solid) >= len(beside) - 1 and len(solid) > 1:
                im[y, x] = im[solid[0]]


LIGHT = (-0.45, -0.89)                # toward the light: high, a little to the left


# ---- ferns

def frond(im, x, y, angle, long, step):
    """One frond of a sword fern from its root at (x, y): it climbs at `angle` (degrees from upright, right positive),
    bows over and droops. A light rib, toothed leaflets above it and a solid shade below."""
    a = math.radians(angle)
    dx, dy = math.sin(a), -math.cos(a)
    n, path = int(long * 3), []
    for i in range(n + 1):
        u = i / n
        bow = math.copysign(0.26, a) * (1 - abs(dx)) * u * u
        q = (int(round(x + (dx * u + bow) * long)), int(round(y + (dy * u + (0.16 + 0.62 * abs(dx)) * u * u) * long)))
        if not path or q != path[-1][0]:
            path.append((q, u))
    for k, (q, u) in enumerate(path):
        if 0.10 < u < 0.97:
            b = path[min(k + 1, len(path) - 1)][0]
            a0 = path[max(k - 1, 0)][0]
            flat = abs(b[0] - a0[0]) >= abs(b[1] - a0[1])
            over, under = ((0, -1), (0, 1)) if flat else ((-1 if dx >= 0 else 1, 0), (1 if dx >= 0 else -1, 0))
            dab(im, (q[0] + under[0], q[1] + under[1]), 'wa_hoh_fern', step - (3.6 if k % 2 else 1.6))
            if k % 2 and u < 0.9:
                dab(im, (q[0] + over[0], q[1] + over[1]), 'wa_hoh_fern', step - 0.5)
    for q, u in path:
        dab(im, q, 'wa_hoh_fern', step + 1.4 * u)


def dab(im, p, name, step):
    x, y = p
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = colours(name, np.array(whole(min(10, max(0, step)))))


def fern(im, x, y, size, fronds, lift=0.0):
    """A sword fern: fronds (angle, length as a share of size) in a fan from one crown, back to front."""
    for n, (a, share) in enumerate(fronds):
        frond(im, x, y, a, size * share, 3.6 + lift + 2.6 * n / len(fronds))


FAN = [(-5, 1.0), (20, 1.06), (-28, 1.08), (41, 1.12), (-48, 1.12), (60, 1.06), (-66, 1.04), (80, 0.94), (-84, 0.92), (6, 0.56)]


# ---- the elk

# Hand-drawn, facing right, without its legs: t tan, d dark mane and head, p pale rump, b antlers
BODY = {
    'up': ['.....b...b..b.',
           '.....b..b..b..',
           '......b.b.b...',
           '.......bbb....',
           '........ddd...',
           '........ddddd.',
           '.......dddd...',
           '..tttttddd....',
           'ptttttttddd...',
           'ptttttttddd...',
           '.ttttttttd....',
           '.tt...ttt.....'],
    'walk': ['..............',
             '..............',
             '....b...b.....',
             '....b..b..b...',
             '.....b.b.b....',
             '......bbb.....',
             '.......ddddd..',
             '..ttttddddddd.',
             'pttttttdddd...',
             'ptttttttddd...',
             '.ttttttttd....',
             '.tt...ttt.....'],
}
LEG = 4                               # rows of leg under the body
HIPS = ((2, 0), (2, 2), (7, 3), (7, 1))      # where each leg hangs (column) and its phase in a quarter-cycle walk
STAND = (1, 2, 7, 8)


def walk(x, phase):
    """The four legs while walking: [(pixels, far leg)]. Each hoof stays on its ground for three poses out of four while
    the body goes on 2 px a pose, then swings forward."""
    out = []
    for n, (hip, ph) in enumerate(HIPS):
        q = (phase + ph) % 4
        foot = (2, 0, -2, 1)[q]
        lift = 1 if q == 3 else 0
        pix = []
        for j in range(LEG - lift):
            pix.append((x + hip + int(round(foot * (j + 1) / LEG)), j))
        out.append((pix, n in (1, 2)))
    return out


def elk(im, P, p):
    at = P['route'](p)
    if at is None:
        return
    x, pose, phase = at
    foot = P['foot']
    rows = BODY[pose]
    top = foot - LEG - len(rows) + 1
    seen = {x + i for row in rows for i, ch in enumerate(row) if ch != '.'} & set(range(*P['open']))
    if len(seen) < 5:                                     # no lone muzzle or rump beside a trunk
        return
    if phase is None:
        legs = [([(x + c, j) for j in range(LEG)], n in (1, 2)) for n, c in enumerate(STAND)]
    else:
        legs = walk(x, phase)
    for pix, far in sorted(legs, key=lambda g: not g[1]):
        for px, j in pix:
            if 0 <= px < N:
                im[foot - LEG + 1 + j, px] = arr(ELK['b'] if not far else ELK['d'])
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 'b' and x + 9 >= P['open'][1]:       # the antlers go out of sight with the head
                continue
            if ch != '.' and 0 <= x + i < N:
                im[top + j, x + i] = arr(ELK[ch])


def route(rest, hold_to, hold_from):
    """The elk's walk: standing at column `rest` from pose hold_from (of the last lap) to hold_to, 2 px a pose between."""
    def at(p):
        if p <= hold_to or p >= hold_from:
            near = p in (hold_to, hold_from)
            return rest, 'walk' if near else 'up', None
        if p < 17:
            return rest + 2 * (p - hold_to), 'walk', (p - hold_to) % 4
        return rest - 2 * (hold_from - p), 'walk', (p - hold_from) % 4
    return at


# ---- the two versions

PLAN = {
    True: dict(
        glow=(34, 27, 28, 27), floor=45, foot=49, open=(19, 50), route=route(27, 4, 29),
        far=[([(21, 48, 3), (22, 36, 2.6), (24, 28, 2.2)], []),
             ([(45, 48, 3.4), (43, 34, 2.8), (46, 20, 2.2)], [])],
        crown=[(6, -1, 11, -1.2), (20, -3, 9, -.6), (34, -4, 8, .2), (47, -3, 9, -.6), (60, 0, 11, -1.2)],
        limbs=[([(10, 15, 8), (18, 9, 6.6), (28, 10, 5), (37, 6, 3.6), (45, 9, 2)], [(17, 23, 17), (24, 31, 12), (34, 38, 6)]),
               ([(58, 23, 7), (51, 15, 6), (44, 15, 4.6), (37, 20, 2.4)], [(44, 53, 18), (37, 42, 9)]),
               ([(12, 33, 6), (18, 26, 5), (24, 27, 3.4), (28, 31, 1.8)], [(19, 25, 11)])],
        trunks=[([(14, 62, 12), (14, 48, 9), (14, 36, 8), (18, 22, 6.4), (15, 6, 6), (18, -4, 6)], -1.0),
                ([(5, 62, 18), (6, 48, 15), (6, 36, 12), (2, 22, 9), (4, 8, 8), (0, -4, 8)], -0.5),
                ([(60, 62, 21), (58, 48, 17), (58, 36, 17), (58, 20, 13), (61, 8, 10), (58, -4, 8)], -0.6)],
        ferns=[(33, 68, 15, 1.0), (8, 65, 21, 1.6), (56, 65, 21, 1.4)],
        drops=[(19, 54, 8, 2), (43, 57, 6, 11), (2, 50, 10, 19), (50, 50, 8, 25)]),
    False: dict(
        glow=(33, 24, 34, 30), floor=47, foot=51, open=(18, 50), route=route(27, 4, 29),
        far=[([(23, 50, 3), (24, 42, 2.4), (22, 34, 2)], []), ([(43, 50, 3), (42, 40, 2.4), (44, 33, 1.8), (43, 28, 1.4)], [])],
        crown=[(2, -2, 9, -1.2), (14, -4, 7, -.6), (50, -4, 7, -.6), (62, -2, 9, -1.2)],
        limbs=[([(5, 14, 6), (8, 5, 5), (16, 0, 4), (28, 1, 3), (40, -1, 2.4), (52, 0, 4), (59, 6, 6)], [(9, 16, 15), (46, 51, 9), (51, 57, 19)]),
               ([(3, 40, 9), (10, 34, 7), (16, 30, 5.6), (22, 31, 4.2), (27, 29, 3), (32, 27, 1.8)], [(13, 20, 11), (21, 26, 6)]),
               ([(60, 33, 7), (54, 28, 5.6), (49, 27, 4)], [(47, 56, 15)])],
        trunks=[([(14, 64, 12), (14, 50, 9), (12, 40, 8), (7, 28, 6), (9, 14, 5), (5, -4, 5)], -1.0),
                ([(5, 64, 18), (5, 50, 15), (4, 38, 11), (0, 26, 8), (1, 8, 7), (0, -4, 7)], -0.5),
                ([(59, 64, 20), (58, 50, 17), (58, 39, 16), (59, 24, 9), (62, 10, 8), (61, -4, 8)], -0.6)],
        ferns=[(33, 69, 14, 1.0), (8, 66, 19, 1.6), (56, 66, 19, 1.4)],
        drops=[(18, 56, 6, 2), (44, 59, 4, 11), (2, 53, 8, 19), (50, 53, 8, 25)]),
}


def ground(im, P):
    """The forest floor: a pool of light in the clearing, moss and oxalis going into shade at the sides and toward us."""
    cx = P['glow'][0]
    edge = P['floor'] + 1.4 * (vn(XX, 0 * XX, 5, 60) - 0.5) + 0.004 * (XX - cx) ** 2 * -1
    on = YY >= np.round(edge)
    s = 7.4 - np.abs(XX - cx) / 9 - 0.42 * np.clip(YY - P['foot'], 0, 99) + 1.6 * (vn(XX, 2.6 * YY, 4, 61) - 0.5)
    im[on] = colours('wa_hoh_moss', whole(np.clip(s, 1.4, 8)))[on]


def mist(P):
    cx, cy, rx, ry = P['glow']
    d = np.hypot((XX - cx) / rx, (YY - cy) / ry)
    return 8.2 - 3.6 * ease(d / 1.5)


def beams(P):
    """The slanting shafts of light, 0..1 per pixel: three of unlike width and strength, soft at both edges."""
    u = XX - 0.42 * (YY - 30)
    out = np.zeros((N, N))
    for c, w, a in P.get('beams', ((24, 4.0, 1.0), (34, 5.5, 0.8), (45, 3.4, 0.7))):
        out = np.maximum(out, a * ease(1 - np.abs(u - c) / w))
    return out * ease((YY - 6) / 14) * ease((P['foot'] + 3 - YY) / 8)


def drip(im, x, y, fall, t):
    """One drop of water, t poses after it starts: it swells on its tip at (x, y), hangs, then falls `fall` rows, 2 a
    pose, and is lost among the leaves."""
    if t < 5:
        im[y, x] += (arr(DROP) - im[y, x]) * (0.45, 0.75, 1, 1, 1)[t]
    elif 2 * (t - 4) <= fall:
        j = y + 2 * (t - 4)
        for r, a in ((j, 1.0), (j - 1, 0.45)):
            if r < N:
                im[r, x] += (arr(DROP) - im[r, x]) * a


_STILL = {}


def layers(art):
    """The still parts: (the mist's steps, what stands in the mist, what stands in front of the elk) with masks."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    none = np.full((N, N, 3), -1.0)
    back = none.copy()
    hz = (7.4, 0.62)
    for i, (pts, hung) in enumerate(P['far']):
        on = limb(back, pts, 70 + i, 0, hz)
        for j, (x0, x1, n) in enumerate(hung):
            drape(back, on, x0, x1, n, 80 + 3 * i + j, 0, hz)
    ground(back, P)
    front = none.copy()
    leaves(front, P['crown'], 20)
    for i, (pts, hung) in enumerate(P['limbs']):
        on = limb(front, pts, 30 + i)
        for j, (x0, x1, n) in enumerate(hung):
            drape(front, on, x0, x1, n, 50 + 4 * i + j)
    for i, (pts, lift) in enumerate(P['trunks']):
        limb(front, pts, 40 + i, lift)
    pinholes(front)
    dark = YY >= 57 + 2.0 * np.sin(XX * 0.35) - 0.006 * (XX - 33) ** 2           # shade under the ferns
    front[dark] = colours('wa_hoh_fern', whole(0.6 + 1.6 * vn(XX, YY, 2.4, 88)))[dark]
    for x, y, size, lift in P['ferns']:
        fern(front, x, y, size, FAN, lift)
    _STILL[art] = mist(P), back, front
    return _STILL[art]


def frame_at(p, art, beast=True):
    P = PLAN[art]
    haze, back, front = layers(art)
    breath = 0.5 - 0.5 * math.cos(2 * math.pi * (p / BEATS))
    swell = 1.3 * breath * (1 if art else ease((YY - 27.5) / 7))      # on the face nothing changes beside the text
    s = haze + (0.9 + swell) * beams(P)
    im = colours('wa_hoh_light', whole(s, 2))
    on = back[..., 0] >= 0
    im[on] = back[on]
    if beast:
        elk(im, P, p)
    on = front[..., 0] >= 0
    im[on] = front[on]
    for x, y, fall, start in P['drops']:
        drip(im, x, y, fall, (p - start) % BEATS)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'clearing')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp('wa_hoh_light', i / 10))) for t in TEXT for i in range(round(SAFE * 10), 101)) >= 4.5
    skies = {'mist': [(y, hexc(colours('wa_hoh_light', mist(PLAN[False]))[y, 32])) for y in (0, 12, 24)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
