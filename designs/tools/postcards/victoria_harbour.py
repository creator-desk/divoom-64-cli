"""victoria-harbour: Victoria Harbour, the sixth design of the British Columbia series.

The picture. The inner harbour of Victoria on a clear May night, seen from the quay. Across the water stands the parliament: a
long low stone front, a tall dome with a lantern in the middle, two slim turrets beside it and a small domed tower at each end.
Every edge, cornice and rib of it is drawn in warm white bulbs, one lit pixel and one dark, and between them the stone is a soft
dark violet. Its light lies on the harbour in long broken gold dashes. Near us, at the left, stands an ornate lamp post with
three round globes at unlike heights, and from one arm hangs a big basket of pink, coral and violet flowers with trailing green.
Three little boats lie along a floating dock. There is no lettering, no flag and no statue.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: everything lit and still. The three
boats rock one after another, each as a whole. One cabin light goes off and comes on again. The flower basket sways by a
pixel. Two moths (one on the face) circle the globes, the gold dashes slip a pixel and come back, and now and then one bulb dims softly.

The face. The same view with the building lower and two boats, one on each side of the gold. The highest bulb is below row 28,
the lamp post stands in the left side column, and the clock and the date sit on plain deep night sky.

New here are the bc_victoria_* ramps and the functions `palace` (a building outlined in bulbs, from a few hand-set numbers),
`bulbs`, `globe`, `basket`, `gold` (its light on the water) and `boat`. The rest follows the opener, stanley_park_seawall.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'victoria-harbour'
FRAMES, SPEED = 48, 200
META = {"title": "Victoria Harbour", "category": "creative",
        "description": "Victoria's inner harbour at night: the parliament outlined in white bulbs, a lamp post with a basket of "
                       "flowers, and little boats rocking at the dock. #victoria #harbour #pixelart"}
# the series' dusk and night pair, light on dark: a moonlit-blue clock and a blossom-pink date
TEXT = ('#DCEEFF', '#FFB9B4')

pk.register_ramps({
    # clear night sky, still blue: deep blue (0-3), royal blue (4-6), violet-blue haze over the roofs (7-10)
    'bc_victoria_sky': pk.make_ramp(['#16205C', '#1E2E74', '#2A4088', '#365098', '#5462AA', '#7C74B8']),
    # stone by night: deep violet (0-2), soft violet (3-5), mauve and rose where the bulbs light it (6-10)
    'bc_victoria_stone': pk.make_ramp(['#221E52', '#382E70', '#54448A', '#7A5C9C', '#AC7CA0', '#E4B09C']),
    # the copper of the domes by night: blue (0-2), blue-green (3-6), pale verdigris (7-10)
    'bc_victoria_copper': pk.make_ramp(['#1A2658', '#264472', '#346486', '#4C8894', '#7CB0A4', '#BCDCC0']),
    # bulbs and their light: mauve (0-1), rose-brown (2-3), amber (4-5), gold (6-7), warm white (8-10)
    'bc_victoria_bulb': pk.make_ramp(['#6A4A88', '#A8687E', '#E0965E', '#FFC870', '#FFE6A8', '#FFF8E2']),
    # the harbour by night: deep blue (0-3), lit blue (4-7), silver (8-10)
    'bc_victoria_water': pk.make_ramp(['#121C54', '#1A2E6C', '#264680', '#3A6296', '#5E84B0', '#98ACCC']),
    # painted iron: dark blue-green (0-3), sea green (4-7), lit edge (8-10)
    'bc_victoria_iron': pk.make_ramp(['#10203E', '#1C3A58', '#2C5C70', '#4C8A8C', '#94BCA4', '#F0E4B8']),
    # lawn, hedges and trees by night
    'bc_victoria_green': pk.make_ramp(['#122A4C', '#184450', '#22625A', '#3C8A5C', '#7CB464', '#C8DC84']),
})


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


def put(im, on, name, step, a=1.0):
    """Paint the mask `on` with a ramp at a step (a number or an array), `a` thick."""
    c = colours(name, np.broadcast_to(np.asarray(step, float), (N, N)))
    im[on] = im[on] * (1 - a) + c[on] * a


def dot(im, x, y, name, step, a=1.0):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * (1 - a) + colours(name, np.array(float(step))) * a


def person(im, rows, x, foot, ink, a=1.0):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = im[q[1], q[0]] * (1 - a) + np.array(rgb(ink[ch]), float) * a


# ---- the building and its bulbs

def rib(cx, half, foot, high, share):
    """One side of a dome's outline, from its foot up: every second pixel along the curve. half: the dome's half width; share:
    1 for the outline, less for a rib nearer the middle."""
    out = []
    for i in range(400):
        t = i / 399 * 0.97
        x, y = round(share * half * math.cos(t * math.pi / 2) ** 0.76), round(foot - high * math.sin(t * math.pi / 2))
        if not out or max(abs(x - out[-1][0]), abs(y - out[-1][1])) >= 2:
            out.append((x, y))
    return [(cx + x, y) for x, y in out] + [(cx - x, y) for x, y in out]


def palace(im, B):
    """The parliament at night, stone and copper without its bulbs; returns the bulbs as a list of (column, row, step), no two of
    them touching. B: cx, its middle column; base, its last row; wings: (half length, roof row, rows of slate over it); block:
    (half width, roof row) of the middle part; ends: (distance from the middle, half width, foot row of the cap, tip row);
    turrets: the same for the pair beside the dome; dome: (half width, foot row, height, its ribs' share of that width); tip: the
    lantern's ball; windows: (row, rows deep) in the wings; halls: the same in the middle part; door: (half width, rows)."""
    cx, base = B['cx'], B['base']
    edges, lines, ribs = [], [], []

    def wall(x0, x1, top, step):
        on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= base)
        put(im, on, 'bc_victoria_stone', whole(step + 1.1 * np.clip(1 - (YY - top) / 3, 0, 1) + 0.9 * np.clip(1 - (base - YY) / 2, 0, 1), 2))

    def row(half, y, step=9.2):
        lines.extend((cx + s * x, y, step) for x in range(0, half + 1, 2) for s in (1, -1))

    def windows(x0, x1, rows):
        for y, deep in rows:
            for x in range(x0, x1 + 1, 2):
                for s in (-1, 1):
                    for j in range(deep):
                        dot(im, cx + s * x, y + j, 'bc_victoria_bulb', 1.9 if j == 0 else 3.0, 0.8)

    half, roof, slate = B['wings']
    wide, top = B['block']
    put(im, (np.abs(XX - cx) < half) & (YY >= roof - slate) & (YY < roof), 'bc_victoria_copper', 1.8)
    wall(cx - half, cx + half, roof, 3.0)
    windows(wide + 2 | 1, B['ends'][0] - B['ends'][1] - 2, B['windows'])
    row(half, roof)
    # the dome, its drum and its lantern stand behind the middle block
    r, foot, high, share = B['dome']
    d = np.clip((foot - YY) / high, 0, 1)
    span = r * np.sqrt(np.clip(1 - d ** 2.6, 0, 1)) + 0.35
    on = (np.abs(XX - cx) <= span) & (YY <= foot) & (YY > foot - high - 0.5)
    put(im, on, 'bc_victoria_copper', whole(3.0 + 1.6 * np.clip(0.5 - (XX - cx) / r * 0.7, 0, 1) + 0.6 * d, 2))
    put(im, (np.abs(XX - cx) <= r) & (YY > foot) & (YY <= top), 'bc_victoria_stone', 4.4)
    crown, tip = foot - high, B['tip']
    put(im, (np.abs(XX - cx) <= 1) & (YY > tip + 1) & (YY <= crown + 1), 'bc_victoria_copper', 4.6)
    put(im, (XX == cx) & (YY > tip) & (YY <= tip + 1), 'bc_victoria_copper', 6.0)
    edges.append((cx, tip, 9.8))
    edges.extend((cx, y, 9.0) for y in range(tip + 2, crown + 1, 2))
    edges.extend((x, y, 9.2) for x, y in rib(cx, r, foot, high, 1.0))
    ribs.extend((x, y, 6.8) for x, y in rib(cx, r, foot, high, share))
    # the middle block
    wall(cx - wide, cx + wide, top, 3.8)
    windows(1, B['turrets'][0] - B['turrets'][1] - 1, B['halls'])
    edges.extend((cx + s * wide, y, 8.8) for s in (-1, 1) for y in range(top, base + 1, 2))
    row(wide, top)
    row(r, foot, 8.4)
    # the great arch of the door, full of light
    a, rows = B['door']
    for j in range(rows):
        h = a - (j == 0)
        for x in range(-h, h + 1):
            dot(im, cx + x, base - rows + 1 + j, 'bc_victoria_bulb', 7.8 if j == 0 or abs(x) == h else 5.4)
    # turrets beside the dome and the towers at the ends
    towers = []
    for (off, h, cap, peak), step in ((B['turrets'], 4.4), (B['ends'], 3.8)):
        for s in (-1, 1):
            x = cx + s * off
            wall(x - h, x + h, cap, step)
            for y in range(peak, cap):
                t = (cap - y) / max(1, cap - peak - 1)
                w = 0 if y <= peak + 1 else min(h, round(h * math.sqrt(1 - t ** 2) + 0.2))
                for i in range(-w, w + 1):
                    dot(im, x + i, y, 'bc_victoria_copper', 4.6 - 0.8 * (i > 0))
            towers.append((x, peak, 9.4))
            # on a slim turret the two strings are a row out of step, or the stone between them makes crosses
            towers.extend((x + q, y, 9.0) for q in (-h, h) for y in range(cap - 2 * (h > 1) + (h == 1 and q == -s), base + 1, 2))
            if h > 1:
                towers.extend([(x + q, peak + 2, 8.6) for q in (-1, 1)] + [(x, cap, 9.0)] + [(x, y, 3.2) for y in B['slits']])
    lit = []
    for q in dict.fromkeys(towers + edges + lines + ribs):
        if all(max(abs(q[0] - x), abs(q[1] - y)) > 1 for x, y, _ in lit):
            lit.append(q)
    return lit


def bulbs(im, lit, twinkle):
    """Light every bulb: warm white, with a trace of its glow on the stone beside it. twinkle: {number in the list: how far it is
    dimmed, 0..1}."""
    cells = {(x, y) for x, y, _ in lit}
    for x, y, _ in lit:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = x + dx, y + dy
            if q not in cells and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = im[q[1], q[0]] * 0.86 + colours('bc_victoria_bulb', np.array(1.6)) * 0.14
    for i, (x, y, step) in enumerate(lit):
        dot(im, x, y, 'bc_victoria_bulb', step - 3.4 * twinkle.get(i, 0.0))


# ---- the near lamp post and its basket

def globe(im, x, y, r):
    """A round globe of milk glass, its middle between pixels: cream, honey at its lower edge, a soft wide glow round it."""
    d = np.hypot(XX + 0.5 - x, YY + 0.5 - y)
    a = np.clip(r + 0.5 - d, 0, 1)
    step = whole(9.8 - 2.6 * np.clip(d / r - 0.45, 0, 1) - 1.2 * np.clip((YY + 0.5 - y) / r, 0, 1), 2)
    c = colours('bc_victoria_bulb', step)
    im[:] = im * (1 - a[..., None]) + c * a[..., None]


def halo(im, globes, reach):
    """The globes' glow on the night air: the sky's own blue turned a little violet and rose, in soft steps."""
    g = np.zeros((N, N))
    for x, y, r in globes:
        g = np.maximum(g, np.clip(1 - (np.hypot(XX + 0.5 - x, YY + 0.5 - y) - r) / reach, 0, 1) ** 1.8)
    g = whole(0.42 * g, 30)[..., None]
    im[:] = im * (1 - g) + np.array(rgb('#B07CA8'), float) * g


# P Q pink and its shade, C D coral, V W violet, w a pale heart, g G leaf and its shade, t a lit leaf
BASKET = {
    'big': ['.....PPt.....',
            '..tVVPQgCC...',
            '.gVVWgPPCDPg.',
            'PPgWgCCPQgPPt',
            'PQCCgCDgVVgQP',
            'gVCDPPgVVWCCg',
            'gVWgPQtgWgCDV',
            '.gPPgVVgPPgW.',
            '.GgQGgWGgQgG.',
            '..GgGgGgGgG..',
            '.g.GgG.gG.g..',
            '.G..g..G..G..',
            '....G..g.....',
            '.......G.....'],
    'small': ['...PPtC...',
              '.gVPQgCCg.',
              'PPgVVPDgVV',
              'PQCCWgPPVW',
              'gVCDgVPQgP',
              'gWgPPgWCCg',
              '.GgPQGgCD.',
              '..GgGgGg..',
              '.g..g.G...',
              '.G..G.....'],
}
FLOWERS = dict(P='#FF9EC0', Q='#D4588E', C='#FF8C74', D='#D65058', V='#B48CF0', W='#7A58C0', g='#3C8C5C', G='#1E5858', t='#8CC46C')


def post(im, L):
    """The lamp post: a slim fluted iron column with collars, an arm for the basket and short arms for the globes. Light on it
    comes from the globes above."""
    x, top = L['x'], L['top']
    for y in range(top, N):
        fade = 1.8 * (y - top) / (N - top)
        for i in range(L['wide']):
            dot(im, x + i, y, 'bc_victoria_iron', (6.6 if i == L['wide'] - 1 else 3.6) - fade)
    for y, out, step in L['collars']:
        for i in range(-out, L['wide'] + out):
            dot(im, x + i, y, 'bc_victoria_iron', step)
    for pts in L['arms']:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            for q in pk.line(x0, y0, x1, y1):
                dot(im, *q, 'bc_victoria_iron', 6.0)


# ---- the harbour

def gold(im, S, hor, p, last, clear=()):
    """The bulbs' light on the water: broken level dashes on every second row under each lit part, longest under the dome. S: its
    strands: (middle column, half width, first row below the shore, how many dashes, step of the first one). Each pair of
    dashes slips one pixel and comes back once a loop, at a time of its own. last: their last row; clear:
    (first column, last, row): dark water from that row down, round each mast and cabin and beside the basket."""
    for cx, half, first, many, step in S:
        for n in range(many):
            r = hor + first + 2 * n
            h = float(_hash(cx, n, 5))
            slip = int(round(1.0 * math.sin(2 * math.pi * p / BEATS + 1.7 * n) * 0.8))
            t = n / max(1, many - 1)
            c = cx + round(1.6 * (h - 0.5)) + slip
            w = half * (1.0 - 0.45 * t) * (0.75 + 0.5 * float(_hash(cx, n, 9)))
            x0, x1 = int(round(c - w)), int(round(c + w))
            hole = int(round(c + (0.15 + 0.4 * float(_hash(cx, n, 11))) * w * (-1) ** n)) if w > 2.2 else None
            for x in range(x0, x1 + 1):
                if x == hole or any(a <= x <= b and r >= y for a, b, y in clear):
                    continue
                edge = x in (x0, x1)
                if 0 <= x < N and r <= last:
                    dot(im, x, r, 'bc_victoria_bulb', step - 2.8 * t - 1.2 * edge, 0.94 - 0.2 * t)


# H the lit rail, h its shade, C hull, c its shade, k waterline, R roof, w cabin wall, v its shade, G the cabin's window, m mast
BOATS = {
    'left': (['...m.........',
              '...m.........',
              '...m.........',
              '...m.RRRRRR..',
              '...m.wGGGwv..',
              '...m.wGGGwv..',
              'HH.m.wwwwwv..',
              'CHHHHHHHHHHHH',
              '.CCCCCCCCCCCc',
              '..cccccccccc.',
              '..kkkkkkkkkk.'], dict(R='#4C8CB4', C='#E4604C', c='#A83C58')),
    'right': (['.......m....',
               '.......m....',
               '.......m....',
               '.RRRRR.m....',
               '.vwGGw.m....',
               '.vwGGw.m....',
               '.vwwww.m.HHH',
               'HHHHHHHHHHHC',
               'cCCCCCCCCCC.',
               '.ccccccccc..',
               '.kkkkkkkkk..'], dict(R='#E8946C', C='#3C98A0', c='#286488')),
    'small': (['......m...',
               '......m...',
               '..RRR.m...',
               '..wGG.m...',
               'H.www.m..H',
               'HHHHHHHHHH',
               '.CCCCCCCc.',
               '..cccccc..',
               '..kkkkkk..'], dict(R='#D87088', C='#F0D8C4', c='#A890B8')),
}
BOAT_INK = dict(H='#FFE8CC', h='#B098B8', k='#14184A', w='#F4DCCC', v='#A48CB4', m='#CDB8C4')
# how a boat rocks, as (rows down, pixels its mast tip leans) over eleven poses: always as a whole
ROCK = [(0, 0), (1, -1), (1, -1), (0, 0), (0, 0), (-1, 1), (-1, 1), (0, 0), (0, 0), (1, 0), (1, 0)]


def boat(im, kind, x, foot, p, start, light, low=0):
    """One little boat at pose p. start: the pose it begins to rock; light: how bright its cabin is, 0..1; low:
    rows left off a tall mast."""
    rows, own = BOATS[kind]
    rows = rows[low if len(rows) > 9 else 0:]
    n = p - start
    dy, lean = ROCK[n] if 0 <= n < len(ROCK) else (0, 0)
    dark, lit = np.array(rgb('#4A4284'), float), np.array(rgb('#FFD070'), float)
    rose = np.array(rgb('#C46C78'), float)
    win = dark + (rose - dark) * 2 * light if light < 0.5 else rose + (lit - rose) * (2 * light - 1)
    ink = dict(BOAT_INK, **own, G=hexc(win))
    wide = len(rows[0])
    for r, name, a in ((1, 'c', 0.75), (2, 'C', 0.45), (3, 'c', 0.35)):      # its broken reflection
        for q in range(1 + r, wide - 1 - r):
            if (q * 3 + r * 5) % 7 > r - 1 and 0 <= x + q < N and foot + r < N:
                im[foot + r, x + q] = im[foot + r, x + q] * (1 - a) + np.array(rgb(ink[name]), float) * a
    tip = [(' ' + s)[:wide] if lean > 0 else s[1:] + ' ' if lean < 0 else s for s in rows[:2]]
    person(im, tip + rows[2:], x, foot + dy, ink)


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 2.2), (10, 3.4), (20, 5.0), (30, 6.6), (38, 7.6)], stars=[(21, 5), (55, 4), (49, 10), (24, 12), (56, 15), (28, 2), (10, 4)],
        palace=dict(cx=39, base=37, wings=(22, 28, 2), block=(11, 24), ends=(22, 2, 25, 19), turrets=(9, 1, 20, 17),
                    dome=(7, 20, 9, 0.42), tip=5, windows=[(30, 2), (34, 2)], halls=[(26, 2), (31, 2)], slits=(29, 33), door=(2, 5)),
        hor=42, water=[(0, 5.4), (6, 4.2), (22, 2.2)],
        strands=[(39, 7.0, 1, 10, 8.2), (29, 2.0, 1, 5, 6.6), (49, 2.0, 1, 5, 6.6), (18, 2.2, 1, 3, 7.0), (61, 2.4, 1, 4, 7.0), (23, 1.4, 2, 2, 5.4), (55, 1.6, 2, 3, 5.4)],
        post=dict(x=5, wide=2, top=21, collars=[(22, 1, 6.4), (23, 1, 5.0), (34, 1, 5.6), (35, 1, 3.0), (60, 1, 5.0), (61, 2, 4.0), (62, 2, 3.0), (63, 2, 2.0)],
                  arms=[[(5, 28), (3, 28), (2, 27), (2, 25)], [(7, 31), (9, 31), (10, 30), (10, 28)], [(7, 38), (11, 38), (13, 39)]]),
        globes=[(6, 17, 3.0), (2.5, 22.5, 2.2), (10.5, 25.5, 2.2)], reach=11,
        basket=('big', 7, 56, (13, 39)),
        beside=21, lamp_off=0, gold_to=56, dock=(57, (21, 63)), boats=[('left', 21, 60, 2, 0), ('small', 38, 60, 7, 1), ('right', 51, 61, 12, 2)],
        moths=[(6, 20, 8, 7, 0.1, 1), (5, 21, 7, 10, 0.6, -1)]),
    False: dict(
        sky=[(0, 2.6), (12, 4.0), (24, 5.4), (30, 6.2), (40, 7.2), (50, 7.8)], stars=[],
        palace=dict(cx=40, base=48, wings=(21, 43, 1), block=(10, 40), ends=(21, 2, 41, 36), turrets=(8, 1, 37, 34),
                    dome=(6, 37, 6, 0.36), tip=29, windows=[(45, 2)], halls=[(41, 2)], slits=(45,), door=(2, 4)),
        hor=51, water=[(0, 5.0), (4, 4.2), (12, 2.6)],
        strands=[(40, 6.4, 1, 6, 8.2), (31, 1.8, 1, 3, 6.4), (49, 1.8, 1, 3, 6.4)],
        post=dict(x=3, wide=2, top=12, collars=[(13, 1, 6.4), (14, 1, 5.0), (26, 1, 5.6), (27, 1, 3.0), (60, 1, 5.0), (61, 2, 4.0), (62, 2, 3.0), (63, 2, 2.0)],
                  arms=[[(3, 19), (1, 19), (1, 17)], [(5, 22), (7, 22), (8, 21), (8, 19)], [(5, 29), (9, 29), (10, 30)]]),
        globes=[(4, 8, 2.5), (1.5, 14, 2.0), (8.5, 17, 2.0)], reach=7,
        basket=('small', 5, 42, (10, 30)),
        beside=12, lamp_off=1, gold_to=62, dock=(58, (12, 28), (49, 63)), boats=[('left', 14, 61, 2, 0), ('right', 51, 61, 9, 2)], low=1,
        moths=[(4, 11, 4, 8, 0.1, 1)]),
}
TWINKLES = [(17, 2), (41, 7), (63, 12), (88, 17), (30, 21), (101, 25)]          # (which bulb, the pose it starts to dim)
_STILL = {}


def still(art):
    """Everything behind the water's light that never changes, and the bulbs."""
    if art not in _STILL:
        P = PLAN[art]
        im = np.zeros((N, N, 3))
        put(im, YY < N, 'bc_victoria_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
        halo(im, P['globes'], P['reach'])
        for i, (x, y) in enumerate(P['stars']):
            dot(im, x, y, 'bc_victoria_water', 9.5, 0.75 if i % 2 else 0.5)
        B, hor = P['palace'], P['hor']
        trees = np.round(B['base'] - 1.5 - 4.5 * vn(XX, 0 * XX, 3.0, 14) * (np.abs(XX - B['cx']) > B['wings'][0] - 1))
        put(im, (YY >= trees) & (YY < hor), 'bc_victoria_green', whole(1.2 + 1.6 * vn(XX, YY, 1.8, 3), 2))
        lit = palace(im, B)
        lawn = (YY > B['base']) & (YY < hor - 1)
        put(im, lawn, 'bc_victoria_green', whole(3.0 + 1.8 * vn(XX, YY, 2.4, 8) + 1.6 * np.exp(-((XX - B['cx']) / 5) ** 2), 2))
        put(im, YY == hor - 1, 'bc_victoria_stone', whole(5.6 + 1.6 * np.exp(-((XX - B['cx']) / 14) ** 2), 2))
        d = YY - hor
        s = np.interp(d, *zip(*P['water'])) + 1.5 * (vn(XX * 0.22, YY, 1.15, 21) - 0.5)
        put(im, d >= 0, 'bc_victoria_water', whole(np.clip(s, 0, 8), 2))
        _STILL[art] = im, lit
    return _STILL[art]


def dim(p, start):
    """How far a bulb is dimmed at pose p: down and up again over eight poses, more than two seconds."""
    return max(0.0, 1 - abs((p - start) % BEATS - 4) / 4) if (p - start) % BEATS <= 8 else 0.0


def cabin(p):
    """The cabin light that goes off and comes on again, each over five poses."""
    return round(5 * float(np.clip(max((20 - p) / 5, (p - 23) / 5), 0, 1))) / 5


def frame_at(p, art):
    P = PLAN[art]
    base, lit = still(art)
    im = base.copy()
    bulbs(im, lit, {i % len(lit): dim(p, a) for i, a in TWINKLES})
    clear = [(0, P['beside'], 0)]
    for k, x, foot, *_ in P['boats']:
        rows = BOATS[k][0]
        top, mast = foot - len(rows) + (P.get('low', 0) if len(rows) > 9 else 0), x + rows[0].index('m')
        roof = foot - len(rows) + next(j for j, row in enumerate(rows) if 'R' in row)
        clear += [(mast - 2, mast + 2, top - 1), (x - 1, x + len(rows[0]), roof)]
    gold(im, P['strands'], P['hor'], p, P['gold_to'], clear)
    y = P['dock'][0]                                     # the floating dock, left out right beside a mast (a crossbar)
    masts = [x + BOATS[k][0][0].index('m') for k, x, *_ in P['boats']]
    for x0, x1 in P['dock'][1:]:
        for x in range(x0, x1 + 1):
            if all(abs(x - q) > 1 for q in masts):
                dot(im, x, y, 'bc_victoria_stone', 7.6 if (x - x0) % 5 else 6.4)
            dot(im, x, y + 1, 'bc_victoria_stone', 1.4)
    for i, (kind, x, foot, start, seat) in enumerate(P['boats']):
        boat(im, kind, x, foot, p, start, cabin(p) if seat == P['lamp_off'] else 1.0, P.get('low', 0))
    post(im, P['post'])
    kind, x, foot, hook = P['basket']
    sway = 1 if 17 <= p <= 20 else 0
    rows = BASKET[kind]
    wide = len(rows[0])
    for side in (2, wide - 3):                           # its two chains
        for q in pk.line(hook[0], hook[1], x + side + sway, foot - len(rows) + 2):
            dot(im, *q, 'bc_victoria_iron', 6.6)
    person(im, rows, x + sway, foot, FLOWERS)
    for cx, cy, rx, ry, at, way in P['moths']:
        u = 2 * math.pi * (at + way * p / BEATS * 1.0)
        x, y = cx + rx * math.cos(u), cy + ry * math.sin(u) + 0.8 * math.sin(3 * u)
        dot(im, x, y, 'bc_victoria_bulb', 8.4, 0.9)
        dot(im, x + (1 if p % 2 else -1), y - 1, 'bc_victoria_bulb', 5.0, 0.6)
    for q in P['globes']:
        globe(im, *q)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'harbour')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('bc_victoria_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = set(FLOWERS.values()) | {c for c in BOAT_INK.values()} | {c for _, own in BOATS.values() for c in own.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
