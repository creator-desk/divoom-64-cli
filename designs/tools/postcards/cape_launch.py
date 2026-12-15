"""cape-launch: Launch at Dawn, a morning of the Florida series.

The picture. Dawn on a Florida beach, seen from far down the coast. The sky runs from deep morning blue through
violet and rose to a band of peach and pale gold on the sea's horizon; the sun is not up yet. Across the calm water
lies the Cape, a low dark line of scrub with one slim pad tower on it. A rocket climbs from it on a column of fire, and
its trail rises behind it in one long, gentle curve, leaning out over the sea: lilac where the Cape is still in shadow,
peach and cream higher up, where the sun already reaches it. The calm water under the pad carries the fire's light in
broken bars. In front, the surf runs up a pale beach, where a few tiny people stand and sit with their backs to us,
watching, and three brown pelicans skim the water in a line. The rocket is a plain shape of its own: a slim white body
with a short coral nose and small fins. Nothing carries a mark, a name, a flag or a letter.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0 shows the rocket well up the sky on its trail; the story
itself starts 17 poses earlier (START). The Cape lies still, the rocket beside its tower; a light grows slowly at its
foot (IGNITE) and steam spreads low over the scrub; the rocket lifts, slowly at first, and climbs out of the picture,
getting smaller (LIFT to OUT); its trail widens, bends a little with the wind and thins away from its foot up (THIN); and
as the last steam on the Cape clears, the next rocket rolls out to the tower (ROLL). The light on the water grows and fades with the fire and
moves toward us as the rocket climbs. The watchers look up and point, the surf runs in and back, and the grass on the
dune stirs.

Nothing flashes: the fire is a small bright shape that moves two or three pixels at a time along the trail, its light comes
up over many poses, and every pixel it leaves turns into the pale trail, not back into sky.

The face. The clock and the date sit on the still blue of the upper sky. The Cape runs farther to the right, so the
rocket climbs through the column x 55-63 beside the clock, and its trail widens away from the clock there. The art
version sweeps the trail across the panel from the lower left.

The ramps it adds: fl_cape_sky (dawn over the sea), fl_cape_sea (the water, blue to the fire's gold), fl_cape_smoke (the
trail, dusk lilac to sunlit cream), fl_cape_fire (the engine's light), fl_cape_sand (the beach before sunrise) and
fl_cape_land (the far scrub).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cape-launch'
FRAMES, SPEED = 48, 200
META = {"title": "Launch at Dawn", "category": "nature",
        "description": "A rocket climbs from the Cape at dawn on a column of fire, people tiny on the beach watching, "
                       "pelicans skimming the surf. #florida #rocket #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

pk.register_ramps({
    # dawn over the sea: deep morning blue, a violet blue, lilac, rose, peach, pale gold
    'fl_cape_sky': pk.make_ramp(['#0E2E78', '#1C4496', '#3A54A6', '#7466B4', '#BC7CB0', '#F29A9C', '#FFC492',
                                 '#FFE6B0']),
    # the calm sea: deep blue, clear blue, lilac where it mirrors the low sky, peach, the fire's gold and cream
    'fl_cape_sea': pk.make_ramp(['#123478', '#1C569A', '#3480B6', '#7496C8', '#BC9CC2', '#F4AE9E', '#FFD294',
                                 '#FFF2C4']),
    # the trail: lilac in the Cape's shadow, mauve, rose, peach, cream in the sun
    'fl_cape_smoke': pk.make_ramp(['#6C68A8', '#9484BC', '#C29CC0', '#EAB4B4', '#FFD2AE', '#FFEACA', '#FFFAEC']),
    # the engine's light: ember, orange, gold, white-hot
    'fl_cape_fire': pk.make_ramp(['#E8643C', '#FF8A3C', '#FFB648', '#FFE07C', '#FFF8D4', '#FFFEF4']),
    # the beach before sunrise: wet violet-brown, mauve tan, buff, warm cream
    'fl_cape_sand': pk.make_ramp(['#5A4A72', '#86688A', '#B48C98', '#D8AE9E', '#F0CCAA', '#FFE6C4']),
    # the far scrub: blue-green dark to a dim dawn-lit green
    'fl_cape_land': pk.make_ramp(['#14203C', '#1C2E44', '#28424C', '#3E5A54', '#647460']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- noise and arrays

def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` pixels across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def sstep(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * np.asarray(t)[..., None]


def ramp_img(name, steps):
    """A ramp sampled at an array of fractional steps."""
    r = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(steps, 0, len(r) - 1.0001)
    i = np.floor(s).astype(int)
    return lerp(r[i], r[i + 1], s - i)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def stamp(im, x0, y0, rows, legend, flip=False):
    """A hand-drawn sprite, its top-left at (x0, y0)."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in legend:
                put(im, x0 + i, y0 + j, legend[ch])


# ---- the layout of each version

# H: the sea's first row; pad: the pad's column; cape: the land's right-hand end; top: how far the path leans by the
# panel's top row, and how it bends; people, grass and pelicans below
LAY = {
    True: dict(H=41, pad=13, cape=33, lean=25.0, bend=1.42, birds=48, shore=(51.2, 53.2)),
    False: dict(H=45, pad=54, cape=64, lean=7.6, bend=0.86, birds=51, shore=(53.2, 54.8)),
}

# ---- the story, in poses from its own start

START = 17                            # the story's pose that the loop opens on
IGNITE = (3.0, 8.5)                   # the light grows at the pad
LIFT = 6.5                            # the rocket leaves the pad
OUT = 21.0                            # and the picture
THIN = 7.0                            # a piece of trail takes this long to thin away
ROLL = (21.0, 30.0)                   # the next rocket rolls out to the pad


def story(p):
    return (p + START) % BEATS


def climbed(s):
    """How far up its path the rocket's foot is at story pose s: 0 on the pad, 1 at the panel's top row."""
    if s <= LIFT:
        return 0.0
    u = (s - LIFT) / (OUT - LIFT)
    return 1.12 * (0.42 * u + 0.58 * u * u)


def passed(h):
    """The story pose at which the rocket's foot passes height h."""
    h = h / 1.12
    return LIFT + (OUT - LIFT) * (-0.42 + math.sqrt(0.42 ** 2 + 4 * 0.58 * h)) / (2 * 0.58)


def cleared(h):
    """The story pose by which the trail at height h has gone: the foot first, the top last."""
    return 25.0 + 5.2 * min(1.0, h)


def path(art, h):
    """The point of the path at height h, and its direction (a unit vector, upward)."""
    L = LAY[art]
    foot = L['H'] - 2.0
    x = L['pad'] + 0.5 + L['lean'] * h ** L['bend']
    e = 0.01
    dx = L['lean'] * ((h + e) ** L['bend'] - h ** L['bend']) / e
    if h < 0.10:
        dx *= h / 0.10                # it leaves the pad straight up
    d = math.hypot(dx, foot)
    return x, foot * (1 - h), dx / d, -foot / d


def fire_level(s):
    """The engine's light as the pad, the water and the beach see it, 0..1: it grows over many poses, then fades as the
    rocket climbs away."""
    up = float(sstep((s - IGNITE[0]) / (IGNITE[1] - IGNITE[0])))
    return up * float(1 - sstep((s - 11.0) / 13.0))


# ---- the sky, the sea and the Cape

def sky_stops(art):
    """Deep morning blue behind the clock and date, then violet, rose, peach and a pale gold band on the sea."""
    if art:
        t = [(0, 0.2), (10, 0.9), (20, 2.1), (27, 3.2), (33, 4.6), (37, 6.3), (40, 8.2)]
    else:
        t = [(0, 0.3), (10, 1.0), (19, 2.0), (26, 2.9), (33, 4.0), (38, 5.6), (42, 7.4), (44, 8.4)]
    return [(y, ramp('fl_cape_sky', s)) for y, s in t] + [(63, ramp('fl_cape_sky', t[-1][1]))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# a few long level clouds, low over the sea: (centre x, row, half length, rows deep)
CLOUDS = {True: [(54, 29, 9, 2), (45, 34, 7, 1), (60, 36, 6, 1)],
          False: [(12, 33, 9, 2), (25, 38, 7, 1), (3, 39, 5, 1)]}


def sky_image(art):
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y] = arr(sky_colour(art, y))
    for cx, y0, half, deep in CLOUDS[art]:
        for j in range(deep + 1):
            w = half * (1 - 0.35 * j) if j else half * 0.55
            for x in range(N):
                off = cx + (1.5 if j == 0 else 0)
                a = float(sstep((w - abs(x - off)) / 3.0))
                c = ramp('fl_cape_smoke', 5.2 if j == deep else 3.4)
                put(im, x, y0 + j, c, 0.7 * a)
    return im


def cape_top(art, x):
    """How many rows the Cape's scrub stands above the water at column x."""
    L = LAY[art]
    end = float(sstep((L['cape'] - x) / 5.0))
    h = 1.2 + 3.0 * float(vn(x, 3, 6.5, 24)) ** 1.2
    if abs(x - L['pad']) < 5:
        h = 1.0                                               # cleared ground at the pad
    return h * end


def cape(im, art, lit):
    """The Cape: low scrub, darkest at its foot, warmed a little by the fire near the pad; and the pad's slim tower."""
    L = LAY[art]
    for x in range(N):
        top = cape_top(art, x)
        h = int(round(top))
        for j in range(h):
            s = 1.0 + 1.8 * (j == h - 1) + 1.2 * float(vn(x, j, 4.0, 23))
            c = arr(ramp('fl_cape_land', s))
            near = math.exp(-((x - L['pad']) / 7.0) ** 2) * lit
            put(im, x, L['H'] - 1 - j, c + (arr('#C86A50') - c) * 0.5 * near * (j == h - 1))
    for y in range(L['H'] - 11, L['H'] - 1):                    # the tower: a plain dark upright, two wide at its foot
        put(im, L['pad'] - 3, y, ramp('fl_cape_land', 2.0))
        if y > L['H'] - 7:
            put(im, L['pad'] - 4, y, ramp('fl_cape_land', 1.0))


def shore(art, x, p):
    """The row where the water ends and the sand starts, at column x: a long curve, with the swash running up it
    and back twice a loop."""
    a, b = LAY[art]['shore']
    t = x / 63.0
    run = 0.9 * math.sin(2 * math.pi * (2 * p / BEATS) - 2.2 * t)
    return a + (b - a) * t + 1.1 * math.sin(3.0 * t + 0.4) + 0.9 * (float(vn(x, 0, 7.0, 31)) - 0.5) + run


def sea_image(art):
    H = LAY[art]['H']
    v = np.clip((YY - H) / 12.0, 0, 1)
    s = 6.1 - 5.6 * v ** 0.46
    s = s + 1.5 * (vn(XX * 0.35, YY * 1.5, 2.6, 41) - 0.5)
    return np.clip(s, 0.6, 7.0)


# the fire's broken reflection, hand-placed: for each row below the Cape, (first column from the pad's, length)
BARS = [[(-1, 3)], [(3, 2)], [(-3, 3), (1, 1)], [(2, 3)], [(-4, 2), (0, 1)], [(-1, 2), (4, 2)], [(-5, 3), (2, 1)],
        [(5, 3), (-1, 1)], [(-3, 2), (2, 2)], [(-7, 2), (6, 1)], [(-1, 3), (4, 1)], [(-5, 1), (7, 2)]]


def glitter(art, s):
    """How brightly each bar of water shows the fire at story pose s: strongest by the Cape at lift-off, then moving
    toward us and fading as the rocket climbs."""
    g = np.zeros((N, N))
    lv = fire_level(s)
    if lv <= 0:
        return g
    reach = 5.0 + 10.0 * climbed(s)
    for j, row in enumerate(BARS):
        a = lv * float(1 - sstep((j - reach) / 5.0))
        for first, ln in row:
            for x in range(LAY[art]['pad'] + first, LAY[art]['pad'] + first + ln):
                if 0 <= x < N:
                    g[LAY[art]['H'] + j, x] = a * (1.0 if ln > 1 else 0.7)
    return np.round(g * 6) / 6


# ---- the trail

def trail(art, s):
    """(colour, cover) of the trail at story pose s. It is one unbroken column of round billows along the path, each
    left by the rocket as it passed, which widen, lean with the wind and thin away; its sun side is bright, its upper
    part in sunlight and its foot still in the Cape's shadow. At the pad a low bank of steam spreads along the
    ground."""
    L = LAY[art]
    foot = L['H'] - 2.0
    best = np.full((N, N), -9.0)
    side = np.zeros((N, N))
    age = np.zeros((N, N))
    hot = np.zeros((N, N))
    high = np.zeros((N, N))

    def billow(cx, cy, r, thin, h, flat=1.0, shade=1.0, heat=0.0):
        d = 1 - np.hypot(XX + 0.5 - cx, (YY + 0.5 - cy) * flat) / r
        d = d * min(1.0, r / 2.0)
        m = d > best
        best[m] = d[m]
        side[m] = (((XX + 0.5 - cx) * 0.8 - (YY + 0.5 - cy) * 0.6) / r)[m] * shade
        age[m] = thin
        high[m] = h
        hot[m] = heat

    top = climbed(s)
    n = 64
    for i in range(n):
        h = 1.2 * i / n
        if h > top:
            break
        a = s - passed(h)
        thin = float(sstep((s - cleared(h) + THIN) / THIN))
        if a < 0 or thin >= 1:
            continue
        x, y, dx, dy = path(art, h)
        wob = float(vn(i, 1, 3.2, 51)) - 0.5
        grow = math.sqrt(a)
        if art:
            r = 1.0 + 0.95 * grow * (1 + 0.45 * wob)
            x += a * a / (a + 5) * (0.12 + 0.30 * math.sin(5.0 * h + 0.6)) + 1.4 * wob * min(1.0, a / 4)
        else:
            r = 0.9 + 0.58 * grow * (1 + 0.6 * wob)
            x += a * 0.10 * float(sstep((h - 0.2) / 0.2)) + 0.6 * wob * min(1.0, a / 4)
        billow(x, y, r, thin, h, heat=math.exp(-a / 1.6))
    # the steam at the pad: low, long and uneven, more of it to one side
    g = s - IGNITE[0] - 1.0
    way = 1 if art else -1
    if g > 0:
        for dx, size, late in ((0, 2.6, 0), (-2.8, 2.4, 1.2), (3.0, 2.8, 0.8), (6.0, 2.4, 2.4), (-5.6, 1.8, 3.2),
                               (8.6, 1.7, 4.6), (11.0, 1.0, 6.4)):
            a = g - late
            if a <= 0:
                continue
            grow = float(sstep(a / 5.0))
            thin = float(sstep((s - 18.0 - 0.2 * (12 - abs(dx))) / 6.5))
            if thin < 1 and size * grow > 0.3:
                billow(L['pad'] + 0.5 + way * dx * (0.6 + 0.4 * grow), foot + 1.2, size * grow, thin, 0, 1.15, 0.25,
                       0.6 * fire_level(s))
    on = (best > -1).astype(float)    # what the billows carry runs smoothly from one to the next
    for _ in range(6):
        near = sum(np.roll(np.roll(on, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1)) + 1e-9
        age, high, hot = (sum(np.roll(np.roll(on * a, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1)) / near
                          for a in (age, high, hot))
    thin = age
    body = best - 0.55 * thin * vn(XX, YY, 2.6, 52) + 0.0
    cover = np.where(body > 0.10, 1.0, np.where(body > -0.04, 0.5, 0.0)) * (best > -1)
    cover = cover * (1 - sstep((thin - 0.25) / 0.75))
    cover = np.round(cover * 16) / 16
    sun = sstep((high - 0.12) / 0.45)
    step = 2.6 + 4.2 * sun + 2.4 * np.clip(side, -1, 1) + 1.0 * (vn(XX, YY, 2.4, 53) - 0.5)
    # near the fire the trail is lit by it
    step = step + 2.4 * hot - 5.5 * np.minimum(1.0, 1.5 * thin)
    if not art:                       # beside the clock the trail keeps to its own column
        cover = np.where((YY <= 27) & (XX < 55), 0.0, cover)
    return np.round(np.clip(step, 0, 10) * 4) / 4, cover


# ---- the rocket and its fire

def rocket(im, art, s, at=None):
    """The rocket at story pose s, and its fire. A slim white body, shaded on its landward side, with a short coral
    nose and small fins; it turns with the path and gets smaller as it climbs."""
    h = climbed(s)
    if h > 1.25:
        return
    x, y, dx, dy = path(art, h)
    size = 1.0 - 0.22 * min(1.0, h)
    ln, half = 10.0 * size, 1.45 * (1.0 - 0.16 * min(1.0, h))
    if s <= LIFT:
        x, y = (LAY[art]['pad'] if at is None else at) + 0.5, LAY[art]['H'] - 2.0
    level = float(sstep((s - IGNITE[0] - 0.5) / 5.0))
    # the fire: it grows out of the engine over several poses, white-hot at the nozzle to orange at its tip
    if level > 0:
        fl = (2.0 + 10.0 * float(sstep(h / 0.16))) * level
        glow_r = 3.0 + 3.0 * level
        gx, gy = x - dx * 1.5, y - dy * 1.5
        d = np.hypot(XX + 0.5 - gx, YY + 0.5 - gy) / glow_r
        g = np.round(0.42 * level * np.clip(1 - d, 0, 1) * 8) / 8
        g = np.where(YY >= LAY[art]['H'], 0, g)
        if not art:
            g = np.where((YY <= 27) & (XX < 55), 0, g)
        tint = lerp(np.zeros((N, N, 3)) + arr('#9A5CB4'), arr('#FFB070'), np.clip(g * 2.6, 0, 1))
        im += (tint - im) * g[..., None]
        for q in range(N):
            for i in range(N):
                px, py = i + 0.5 - x, q + 0.5 - y
                u = -(px * dx + py * dy)
                v = abs(-px * dy + py * dx)
                if -0.4 <= u <= fl and q < LAY[art]['H'] - 1:
                    f = max(0.0, u) / fl
                    w = half * (0.80 + 0.35 * math.sin(math.pi * min(1.0, f * 1.6))) * (1 - 0.55 * f ** 2)
                    cov = min(1.0, max(0.0, w + 0.35 - v))
                    if cov > 0.3:
                        put(im, i, q, ramp('fl_cape_fire', 9.6 - 6.4 * f - 2.6 * v / half),
                            (1.0 if cov > 0.6 else 0.6) * (0.4 + 0.6 * level) * (1 - 0.35 * f ** 3))
    ss = 5
    for q in range(N):
        for i in range(N):
            if abs(i + 0.5 - x) > 12 or abs(q + 0.5 - y) > 12:
                continue
            hit, uu, vv = 0, 0.0, 0.0
            for a in range(ss):
                for b in range(ss):
                    px, py = i + (a + 0.5) / ss - x, q + (b + 0.5) / ss - y
                    u = px * dx + py * dy
                    v = -px * dy + py * dx
                    if not 0 <= u <= ln:
                        continue
                    f = u / ln
                    w = half if f < 0.70 else half * (1 - (f - 0.70) / 0.30) ** 0.5
                    if f < 0.24:                              # three short fins, seen as a flare at the foot
                        w += 1.15 * (1 - f / 0.30)
                    if abs(v) <= w:
                        hit += 1
                        uu += f
                        vv += v / half
            cov = hit / ss / ss
            if cov < 0.44:
                continue
            f, v = uu / hit, vv / hit
            if f > 0.78:
                c = '#FF8E78' if v > -0.25 else '#D85C64'
            elif f < 0.10 or abs(v) > 1.05:
                c = '#7A74A4'
            else:
                c = '#FFFAF0' if v > 0.30 else '#F0EAEE' if v > -0.35 else '#A8A4CC'
            put(im, i, q, c, 1.0 if cov > 0.55 else 0.5)


# ---- the surf, the beach and the watchers

def beach(im, art, p):
    """The surf and the sand: a broken line of foam coming in, the thin lip of the swash, a strip of wet sand that holds
    the sky, and the dry beach."""
    wet = np.array([max(shore(art, x, q) for q in range(BEATS)) for x in range(N)])
    for x in range(N):
        e = shore(art, x, p)
        row = int(round(e))
        for y in range(row, N):
            dry = float(sstep((y - wet[x]) / 2.0))
            s = 0.8 + 1.9 * dry + 0.9 * (float(vn(x, y * 2.0, 6.0, 61)) - 0.5) + 0.05 * (y - 52)
            c = arr(ramp('fl_cape_sand', s))
            c = c + (arr(ramp('fl_cape_sky', 5.6)) - c) * 0.35 * (1 - dry)
            put(im, x, y, c)
        put(im, x, row, '#EED6D6', 0.95)
        put(im, x, row - 1, '#E6CCD8', 0.55 if float(vn(x, 5, 3.0, 62)) > 0.42 else 0.2)
        # the next wave: a low broken line that comes in and melts into the shore, twice a loop
        for shift in (0.0, 0.5):
            u = (p / BEATS * 2 + shift * 2) / 2 % 1.0
            off = 6.0 * (1 - u)
            a = math.sin(math.pi * u) ** 1.5
            brk = float(vn(x, 40 + 7 * shift, 5.0, 63))
            yy = int(round(e - off - 0.8))
            if brk > 0.40 and yy > LAY[art]['H'] + 3 and yy < row:
                put(im, x, yy, '#E8D2DC', 0.55 * a * min(1.0, (brk - 0.40) / 0.12))
                put(im, x, yy + 1, ramp('fl_cape_sea', 1.0), 0.45 * a)


# Watchers from behind, 8-9 rows: dark round hair, a plain top with the arms along it, legs or a skirt.
STAND = ['.HH.', '.HH.', 'TTTT', 'TTTT', 'TTTT', '.PP.', '.PP.', '.PP.']
POINT = ['.HH..A', '.HH.A.', 'TTTT..', 'TTTT..', 'TTTT..', '.PP...', '.PP...', '.PP...']
CHILD = ['.HH', '.HH', 'TTT', 'TTT', '.PP', '.PP']
CHILD_UP = ['.HHA', '.HHA', 'TTT.', 'TTT.', '.PP.', '.PP.']
SIT = ['.HH.', '.HH.', 'TTTT', 'TTTT', 'PPPP']


def person(hair, top, legs, skin):
    return {'H': hair, 'T': top, 'P': legs, 'A': skin}


# (column, foot row, who, colours): the same little party in both versions, placed for each
PARTY = {
    True: [(36, 62, 'stand', ('#2A1C2E', '#E8D8D4', '#34406E', '#C88A6C')),
           (41, 62, 'point', ('#4A2A28', '#3C6C8C', '#2E2C50', '#E0A484')),
           (47, 62, 'child', ('#2A1C2E', '#E87C74', '#34406E', '#A06A50')),
           (54, 62, 'sit', ('#5A3A30', '#6C5A94', '#3A3560', '#E0A484'))],
    False: [(16, 62, 'stand', ('#2A1C2E', '#E8D8D4', '#34406E', '#C88A6C')),
            (21, 62, 'point', ('#4A2A28', '#3C6C8C', '#2E2C50', '#E0A484')),
            (27, 62, 'child', ('#2A1C2E', '#E87C74', '#34406E', '#A06A50')),
            (35, 62, 'sit', ('#5A3A30', '#6C5A94', '#3A3560', '#E0A484'))],
}


def people(im, art, s):
    """The watchers: one lifts an arm to point as the rocket climbs, then the child does."""
    for x, foot, who, cols in PARTY[art]:
        rows = {'stand': STAND, 'sit': SIT}.get(who)
        if who == 'point':
            rows = POINT if 10 <= s < 21 else STAND
        if who == 'child':
            rows = CHILD_UP if 13 <= s < 23 else CHILD
        stamp(im, x, foot + 1 - len(rows), rows, person(*cols))


# dune grass in the near corner: (root x, length, lean, phase)
GRASS = {True: [(0, 7, 2.0, 0.0), (2, 10, 3.2, 0.1), (4, 8, 4.4, 0.25), (6, 6, 4.6, 0.3), (9, 4, 3.4, 0.4)],
         False: [(0, 6, 1.6, 0.0), (2, 8, 2.8, 0.1), (4, 6, 3.6, 0.25), (6, 4, 3.4, 0.3)]}


def grass(im, art, p):
    """A tuft of dune grass on a low hump of sand: a fan of bowed blades that lean with the wind and stir, slowly."""
    for x in range(0, 14):
        for y in range(int(round(60.4 + 0.02 * x * x)), N):
            put(im, x, y, ramp('fl_cape_sand', 4.6 - 0.2 * (y - 60)))
    for k, (x0, ln, lean, ph) in enumerate(GRASS[art]):
        sway = 0.8 * math.sin(2 * math.pi * (2 * p / BEATS + ph))
        for i in range(ln * 2 + 1):
            u = i / (ln * 2)
            x = int(round(x0 + (lean + sway) * u * u))
            y = int(round(62 - ln * u * (1 - 0.15 * u)))
            put(im, x, y, ['#2A4650', '#3E6056', '#5E7C60'][(k + (u > 0.6)) % 3])


# ---- the pelicans: hand-drawn, side on, long bill forward, skimming in a line

PEL_GLIDE = ['W.......W.',
             '.WW...WW..',
             '...WBW....',
             '..bBBBnkk.',
             '..........',
             '..........']
PEL_LEVEL = ['..........',
             'WWW...WWW.',
             '...WBW....',
             '..bBBBnkk.',
             '..........',
             '..........']
PEL_DOWN = ['..........',
            '..........',
            '...WBW....',
            '..bBBBnkk.',
            '.WW..WW...',
            'W......W..']
PEL = {'W': '#2E2848', 'B': '#483C5C', 'b': '#3E3454', 'n': '#F4E4CC', 'k': '#D8A884'}


def pelicans(im, art, s):
    """Three brown pelicans skim the water in a line, toward the side the fire's light is not on: long glides, then a
    few slow wingbeats passed down the line, a faint shadow on the water under each."""
    base = LAY[art]['birds']
    for i in range(3):
        if art:
            x = int(round(66 - 3.2 * ((s - 8) % BEATS) + 14 * i))
        else:
            x = int(round(-12 + 3.2 * ((s - 3) % BEATS) - 14 * i))
        if not -10 <= x < N:
            continue
        q = (s + 2 * i) % 16
        rows = {10: PEL_LEVEL, 11: PEL_DOWN, 12: PEL_LEVEL, 13: PEL_GLIDE, 14: PEL_LEVEL, 15: PEL_DOWN,
                0: PEL_LEVEL}.get(q, PEL_GLIDE)
        y = base - 5 + (i == 1)
        for j in range(2, 7):
            put(im, x + j, y + 6, ramp('fl_cape_sea', 0.5), 0.4)
        stamp(im, x, y, rows, PEL, flip=art)


# ---- the picture

_STILL = {}


def frame_at(p, art):
    """The picture at pose p."""
    s = story(p)
    H = LAY[art]['H']
    if art not in _STILL:
        _STILL[art] = (sky_image(art), sea_image(art))
    sky, sea = _STILL[art]
    im = sky.copy()
    lit = fire_level(s)
    step, cover = trail(art, s)
    rocket_first = s <= LIFT + 1.5
    cape(im, art, lit)
    if rocket_first:                  # on the pad the steam rises in front of the rocket
        rocket(im, art, s)
    im = lerp(im, ramp_img('fl_cape_smoke', step), np.where(YY < H, cover, 0))
    if not rocket_first:
        if s < 24:
            rocket(im, art, s)
    if s >= ROLL[0]:                  # the next rocket rolls out to the pad, from the panel's nearer edge
        u = min(1.0, (s - ROLL[0]) / (ROLL[1] - ROLL[0]))
        away = -5 if art else N + 4
        x = int(round(away + (LAY[art]['pad'] - away) * u))
        rocket(im, art, 0, at=x)
        for i in range(-2, 3):
            put(im, x + i, H - 2, ramp('fl_cape_land', 2.0))
    g = glitter(art, s)
    water = ramp_img('fl_cape_sea', sea)
    water = np.where((g > 0)[..., None], ramp_img('fl_cape_sea', np.maximum(sea, sea + (9.2 - sea) * g)), water)
    im[H:] = water[H:]
    beach(im, art, p)
    pelicans(im, art, s)
    people(im, art, s)
    grass(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'launch')


if __name__ == '__main__':
    keep = {sky_colour(art, y) for art in (False, True) for y in range(0, 45, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dawn': [q for q in sky_stops(False) if q[0] <= 31]}, keep=keep)
    pk.finish(problems, code)
