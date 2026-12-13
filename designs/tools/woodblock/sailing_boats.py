"""sailing-boats: Sailing Boats, a spare print of Artists I: The Floating World.

After Yoshida Hiroshi, Sailing Boats: Morning (1921), drawn by us from the print's idea, its
composition and its light: never copied, traced or downsampled from a scan or a photograph.

The picture. A tall Japanese sailing boat lies on a still sea at first light, seen from a
little behind. Her one great square sail is sewn from narrow upright lengths of cloth. The
sun, low and out of the picture at the right, comes through it: apricot and rose, with a soft
blue-grey shade down the left side, and in every length a dark seam, a rounded light and a few
hanging creases. The cloth hides her mast and yard. Two boatmen in straw hats are at the stern,
one standing at the steering oar. A second, smaller boat lies beyond, paler with the air. The
far coast is two low washes of violet in the mist. The sky is graded (bokashi) from rose at the
horizon through pale yellow to a soft blue; the sea is a pale green-gold, and both boats'
reflections reach down it in broken bands.

The loop, 48 frames at 200 ms, one breath of wind. All is slack and still at first, in full
morning light. The air comes: the lengths of the sail fill one after another from the right,
their creases shift, the foot of the sail lifts, the sail leans a pixel, the rope from its
yard's end to the stern draws straight, and the boat slides three pixels on. A warm swell of light goes from the far
boat to the near one and crosses her cloth from right to left. The boatman shifts the oar and
looks back at the sun. Then the wind drops, the sail falls slack length by length, and the boat
eases back with the swell. The reflection sways in pairs of rows, on even frames only.
The sails' outlines and the rope change only on the beat the boats slide on, every fourth frame
(beat()); light and creases move between.

The face. The clock and date stand on the pale sky itself in a dark ink (INK), because this
print has no dark band at its top. The boats are drawn smaller, below row 28. The art version
has the print's own proportions: the great sail is more than half the picture's height.

How a sail is drawn. sail() gives a pixel its place on the cloth (u across, v down) from four
corners and the curves between them; cloth() gives that place a step of light from the side it
is on, its length of cloth and its creases; the step is looked up in two ramps, the cool cloth
(COOL) and the same cloth with the sun through it (WARM), mixed by how much light is there.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import woodblock_kit as wk  # noqa: E402
from night_kit import fit_palette  # noqa: E402
from paint_kit import finish  # noqa: E402
from woodblock_kit import N, C, hexc, make_ramp, mix, near_calm, noise, rgb, smoothstep, stops_colour  # noqa: E402

SLUG = 'sailing-boats'
FRAMES, SPEED = 48, 200
META = {"title": "Sailing Boats", "category": "creative",
        "description": "After Yoshida Hiroshi, Sailing Boats: Morning (1921). A breath of wind fills a tall "
                       "square sail at first light, and the boat slides on over its own reflection. "
                       "#shinhanga #sailing #pixelart"}

INK = ('#14233F', '#7A2430')          # the clock in Prussian ink, the date in a deep madder
SKY = [(0, '#A5C3CF'), (9, '#B9D0D2'), (18, '#D3DDCC'), (27, '#EDE6C2'), (34, '#F8DFB4'), (40, '#F6C6A4'), (46, '#EFAD9A')]
SEA = [(0, '#F0C3A0'), (2, '#EBD3A4'), (5, '#D6D6A8'), (9, '#B9CBA6'), (14, '#A7C2A0'), (20, '#8DB098')]
HAZE = '#F3CDB0'
COAST = ('#C5A9B4', '#A998B0')        # the far and the nearer wash of the coast
KEY = '#6A4456'                       # the sail's keyline, a dark tone of its own rose
COOL = make_ramp(['#5C6C8C', '#7C86A2', '#A693A6', '#CF9F9C', '#E8B79F', '#F4D3B0', '#FAE6C6'], 16)
WARM = make_ramp(['#7E6A86', '#A87386', '#D67F70', '#F0964F', '#FBB55C', '#FFD483', '#FFEDB8'], 16)
LIGHTS = 6                            # the steps between the two

WOOD = {'k': '#2C1E28', 'd': '#4A2F30', 'm': '#75483A', 'l': '#A86C48', 'h': '#D79A62',
        'b': '#25385C', 'B': '#3E5A82', 's': '#9A583C', 'f': '#C47C52', 'y': '#E2AE52', 'Y': '#8A5A34',
        'r': '#8E3B34', 'R': '#B9574A'}

# ---- the boatmen, hats and all. The standing one: at rest, leaning on the oar, and looking
# back at the sun with the light on his face.
MAN = {
    'rest': ["..y..",
             ".yyY.",
             "yyyYY",
             ".fs..",
             ".Bbb.",
             ".Bbbf",
             ".Bbb.",
             ".bbb.",
             ".k.k."],
    'lean': ["...y.",
             "..yyY",
             ".yyyY",
             "..fs.",
             ".Bbb.",
             ".Bbbf",
             ".Bbb.",
             ".bbb.",
             ".k.k."],
    'look': ["..y..",
             ".Yyy.",
             "Yyyyy",
             "..sf.",
             ".bbB.",
             ".bbBf",
             ".bbB.",
             ".bbb.",
             ".k.k."],
}
MATE = [".y..",
        "yyYY",
        ".fs.",
        "RRrr",
        "Rrrr"]
SMALL_MAN = {'rest': [".y.", "yyY", ".s.", ".bb", ".bb"]}
SMALL_MAN['lean'] = SMALL_MAN['look'] = SMALL_MAN['rest']

HULL = [
    "k.................................",
    "kl...............................h",
    ".klh.......................hhhhhhl",
    ".dkllhhhhhh.........hhhhhhhlllmlmm",
    "..dkmlllllllhhhhhhhhllllllmmmmlmmm",
    "...dkmmmmmmmlllllllmmmmmmmmmddlmmd",
    "....dkddmmmmmmmmmmmmmmddddddddmmdd",
    "......kkkkdddddddddddddddkkkkkddk.",
]
HULL_FACE = [
    "k.....................",
    "kl...................h",
    ".klh..............hhhl",
    ".dkllhhhhhhhhhhhhhlmlm",
    "..dkmlllllllllmmmmmlmm",
    "...kkddmmmmmmmddddddmd",
    ".....kkkkkkkkkkkkkkkk.",
]
HULL_FAR = [
    "k..............h",
    ".kh.........hhhl",
    ".dkllllllllllmlm",
    "..kkddddddddddk.",
]
HULL_FAR_FACE = [
    "k..........h",
    ".kl.....lhhl",
    "..kkddddddk.",
]


# ---- the story

def hold(k, a, b, c, d):
    """0 before frame a, easing to 1 at b, held to c, easing back to 0 at d."""
    return smoothstep((k - a) / (b - a)) if k < c else 1 - smoothstep((k - c) / (d - c))


def swell(k, peak, half=12):
    """A warm swell of light: one smooth hump, `half` frames each way."""
    d = abs(k - peak)
    return 0.5 * (1 + math.cos(math.pi * d / half)) if d < half else 0.0


def steps(k, at):
    """Whole pixels moved by frame k: one at each frame in the first list, back at the second."""
    on, back = at
    return sum(k >= a for a in on) - sum(k >= a for a in back)


def beat(k):
    """The last frame at or before k on the beat the boats slide on (2, 6, 10, 14, ...): outlines
    and the rope change only there, so no edge is crossed twice in a moment."""
    return k - (k - 2) % 4 if k >= 2 else 0


def story(k, boat):
    """What a boat does at frame k: how full each place across its sail is, its light, its lean
    and how far it has slid."""
    if boat == 'near':
        return dict(fill=lambda u: hold(k, 8 + 5 * (1 - u), 15 + 5 * (1 - u), 28 + 4 * (1 - u), 37 + 5 * (1 - u)),
                    light=lambda u: swell(k, 24 + 5 * (1 - u)),
                    lean=hold(k, 14, 21, 29, 38), slide=steps(k, ((14, 18, 22), (34, 38, 42))),
                    rope=hold(k, 10, 17, 30, 40))
    return dict(fill=lambda u: hold(k, 3 + 3 * (1 - u), 10 + 3 * (1 - u), 22 + 3 * (1 - u), 32 + 3 * (1 - u)),
                light=lambda u: swell(k, 13 + 2 * (1 - u)),
                lean=0.0, slide=steps(k, ((10, 18), (30, 38))), rope=0.0)


# ---- the sail

def sail(S, st):
    """{(x, y): (u, v)}: the pixels a sail covers and where each is on the cloth."""
    (tlx, tly), (trx, tr_y), (brx, bry), (blx, bly) = S['corners']
    whole = sum(st['fill'](u) for u in (0.1, 0.5, 0.9)) / 3
    big = (trx - tlx) / 22.0
    lean = -st['lean']
    out = {}
    for y in range(int(min(tly, tr_y)) - 2, int(max(bly, bry)) + 3):
        for x in range(int(min(tlx, blx)) - 5, int(max(trx, brx)) + 4):
            u, v = 0.5, 0.5
            for _ in range(6):
                bow = math.sin(math.pi * max(0.0, min(1.0, v)) ** 0.8)
                left = tlx + (blx - tlx) * v - big * (0.7 + 1.6 * whole) * bow + lean * (1 - v)
                right = trx + (brx - trx) * v + big * (0.5 - 1.2 * whole) * bow + lean * (1 - v)
                u = (x + 0.5 - left) / (right - left)
                cu = max(0.0, min(1.0, u))
                arch = math.sin(math.pi * cu)
                top = tly + (tr_y - tly) * cu + 0.35 * arch
                foot = bly + (bry - bly) * cu - big * (0.5 + 1.7 * st['fill'](cu)) * arch
                v = (y + 0.5 - top) / (foot - top)
            if 0 <= u < 1 and 0 <= v < 1:
                out[(x, y)] = (u, v)
    return out


def cloth(S, st, area):
    """{(x, y): colour} of the cloth: seams, rounded lengths, creases and the light through it."""
    P = S['lengths']
    out = {}
    for (x, y), (u, v) in area.items():
        i = int(u * P)
        f = u * P - i
        left = area.get((x - 1, y))
        fill, light = st['fill'](u), 0.36 + 0.64 * st['light'](u)
        side = 10.2 - 7.4 * (1 - smoothstep(u / 0.62)) - 1.0 * smoothstep((u - 0.8) / 0.2)
        step = side + 0.9 * (1 - v) - 1.3 * smoothstep((v - 0.7) / 0.3)
        step += (1.1 + 0.9 * fill) * math.sin(math.pi * (f - 0.12)) - 0.5      # a length's rounded light
        step += 0.7 * (noise(i, 3, 17) - 0.5) * 2                              # every length its own cloth
        # creases: sagging curves across a length, each length's at its own height
        slant = (0.34 if i % 2 else -0.26) * (f - 0.5)
        sag = v * S['creases'] * (0.8 + 0.5 * noise(i, 4, 8)) + 2.3 * noise(i, 9, 5) + slant - 0.42 * fill
        c = math.sin(2 * math.pi * sag)
        deep = 1.15 - 0.5 * fill
        step += -1.5 * deep * smoothstep((c - 0.45) / 0.45) + 0.8 * deep * smoothstep((-c - 0.5) / 0.4)
        if left and int(left[0] * P) != i:
            step -= 2.7
        j = max(0, min(15, int(math.floor(step + 0.5))))
        q = round(light * (LIGHTS - 1)) / (LIGHTS - 1)
        out[(x, y)] = mix(COOL[j], WARM[j], q)
    # the keyline: the rolled head of the sail, the shaded side and the foot
    for (x, y) in area:
        u, v = area[(x, y)]
        if ((x, y - 1) not in area and v < 0.1) or ((x - 1, y) not in area and u < 0.2):
            out[(x, y)] = KEY
        elif (x, y + 1) not in area:
            out[(x, y)] = mix(KEY, out[(x, y)], 0.35)
    return out


def rope(p0, p1, tight, sag):
    """A rope down from p0 to p1, a pixel a row: a hanging curve when slack, straight when the
    sail pulls."""
    out = []
    for y in range(int(p0[1]), int(p1[1]) + 1):
        t = (y + 0.5 - p0[1]) / (p1[1] - p0[1])
        out.append((int(math.floor(p0[0] + (p1[0] - p0[0]) * t + sag * (1 - tight) * 4 * t * (1 - t) * (0.7 + 0.6 * t))), y))
    return out


def grid(x0, y0, rows):
    return {(x0 + i, y0 + j): WOOD[ch] for j, row in enumerate(rows) for i, ch in enumerate(row) if ch in WOOD}


def boat(B, k, name, mirror=False):
    """A boat with its sail and its men at frame k, whole, moved by its slide. mirror: without
    the rope and the oar, which are too thin to show in the water ('cloth': the sail alone)."""
    st = story(k, name)
    still = story(beat(k), name)
    area = sail(B, still)
    out = {}
    cl = cloth(B, st, area)
    warm = st['light'](0.0)
    head = 'brace' in B and not mirror and max((p for p in area if area[p][1] < 0.12), key=lambda p: p[0] - 0.5 * p[1])
    if head:
        for p in rope((head[0] + 1.5, head[1] + 1), B['brace'], still['rope'], B['sag']):
            out[p] = '#8C7470'
    out.update(cl)
    pose = 'rest' if k < 16 or k >= 40 else 'lean' if k < 23 or k >= 35 else 'look'
    if 'oar' in B and not mirror:
        a, b = B['oar'][0 if pose == 'rest' else 1]
        for p in wk.line(*a, *b):
            out[p] = WOOD['m']
    for (x, y, art) in B['men']:
        out.update(grid(x, y, art[pose] if isinstance(art, dict) else art))
    x, y, rows = B['hull']
    hull = grid(x, y, rows)
    if warm > 0:      # the sun on her planks
        hull = {p: mix(c, '#F0A060', 0.16 * round(warm * 4) / 4) if c != WOOD['k'] else c for p, c in hull.items()}
    out.update(hull)
    if mirror == 'cloth':
        out = cl
    if B.get('air'):
        out = {p: mix(c, HAZE, B['air']) for p, c in out.items()}
    return {(x - st['slide'], y): c for (x, y), c in out.items()}


# ---- the sky, the coast and the sea

def coast_rows(x, which, L):
    """How many rows the far coast stands over the horizon at column x."""
    if which == 0:
        return 3.4 + 2.2 * math.sin(x * 0.095 + 4.2) + 0.9 * math.sin(x * 0.23 + 1.0)
    return 3.6 * smoothstep((x - L['cape']) / 24.0) * (0.8 + 0.3 * math.sin(x * 0.19)) + 0.3


def ground(L):
    """The still picture behind the boats: sky, coast, mist and sea."""
    h = L['horizon']
    out = {}
    for y in range(N):
        for x in range(N):
            if y < h:
                out[(x, y)] = stops_colour(SKY, y * 46.0 / h)
                if y > L['grain']:      # the block's own grain, faint and still
                    g = noise((x + 7 * y) // 13, y, 31)
                    out[(x, y)] = mix(out[(x, y)], '#FFF6DE' if g > 0.5 else '#B88C9C', 0.10 * abs(g - 0.5) * 2 * (abs(g - 0.5) > 0.2))
            else:
                d = (y - h) * 20.0 / (N - 1 - h)
                base = stops_colour(SEA, d)
                # the still water's own long strokes, in pairs of rows
                row = (y - h) // 2
                s = noise((x + 9 * row) // 9, row, 23)
                t = 0.10 * min(1, d / 4)
                out[(x, y)] = mix(base, '#F6E6B8', t) if s > 0.68 else mix(base, '#6E9C98', t) if s < 0.24 else base
    for which in (0, 1):
        for x in range(N):
            top = coast_rows(x, which, L)
            for j in range(int(math.floor(top + 0.5))):
                y = h - 1 - j
                mist = (0.62, 0.36, 0.14, 0.0)[min(j, 3)]
                out[(x, y)] = mix(COAST[which], stops_colour(SKY, 40), mist)
    for (x0, x1, y, a) in L['clouds']:
        for x in range(x0, x1 + 1):
            e = min(x - x0, x1 - x)
            out[(x, y)] = mix(out[(x, y)], '#F5B9A6', a * (0.5 if e < 3 else 1.0))
    return out


def reflect(L, B, above, high, under, k):
    """A boat's reflection: the boat upside down below its waterline, in pairs of rows that sway
    and are cut by bars of open water, paler the deeper they are. above: the whole boat; high: her sail."""
    w = B['water']
    hull, hull_squash, sail_squash = B['mirror']
    turn = int(round(hull / hull_squash / 2)) * 2            # the row where the sail begins
    out = {}
    for pair in range((N - w + 1) // 2):
        deep = 2.0 * pair / (N - w)
        reach = 0.5 + 1.5 * smoothstep(2 * pair / 9.0)
        dx = int(math.floor(reach * math.sin(2 * math.pi * (2 * k / FRAMES + 0.27 * pair + w * 0.1)) + 0.5))
        for y in (w + 2 * pair, w + 2 * pair + 1):
            if y >= N:
                continue
            if y - w < turn:
                src = [int(w - 1 - (y - w) * hull_squash)]
            else:      # the cloth: one colour for the pair of rows, its seams run together
                top = w - 1 - hull - (2 * pair - turn) * sail_squash
                src = [int(top), int(top - sail_squash)]
            for x in range(N):
                if (x - dx, src[0]) not in (above if len(src) == 1 else high):
                    continue
                if len(src) == 1:
                    c = above[(x - dx, src[0])]
                else:
                    near = [rgb(high[q]) for q in ((x - dx + i, j) for i in (-2, -1, 0, 1, 2) for j in src) if q in high]
                    c = hexc([sum(q[i] for q in near) / len(near) for i in range(3)])
                a = 0.82 - 0.30 * deep
                # a bar of open water, long and level, where the print's water block shows through
                if pair > 2 and noise((x - dx + 5 * pair) // 8, pair, 41 + w) < 0.08 + 0.22 * deep:
                    a = 0.2
                out[(x, y)] = mix(under[(x, y)], c, round(a, 1))
    return out


def wake(B, k, under):
    """Two thin pale lines at the bow and the stern while she slides."""
    st = story(k, 'near')
    a = round(5 * hold(k, 14, 22, 32, 42)) / 5
    out = {}
    if a:
        for (x0, x1, y) in B['wake']:
            for x in range(x0, x1 + 1):
                out[(x - st['slide'], y)] = mix(under.get((x - st['slide'], y), '#FFFFFF'), '#FFF3D2', 0.62 * a)
    return out


ART = dict(horizon=40, cape=30, grain=-1,
           clouds=[(40, 63, 27, 0.35), (46, 63, 28, 0.5), (0, 8, 32, 0.4), (36, 54, 33, 0.4)],
           near=dict(corners=((9.0, 6.0), (31.0, 2.6), (33.4, 42.0), (8.4, 42.2)), lengths=6, creases=3.0,
                     hull=(5, 38, HULL), water=46, mirror=(8, 1.35, 2.9), brace=(39.0, 39.5), sag=3.0,
                     men=[(31, 31, MAN), (25, 36, MATE)],
                     oar=(((35, 36), (44, 47)), ((36, 35), (42, 47))),
                     wake=[(1, 8, 46), (39, 47, 48)]),
           far=dict(corners=((47.0, 20.6), (57.0, 19.2), (58.0, 39.8), (46.6, 39.8)), lengths=4, creases=2.3,
                    hull=(45, 37, HULL_FAR), water=41, mirror=(4, 1.0, 1.3),
                    men=[], air=0.24))
FACE = dict(horizon=47, cape=26, grain=27,
            clouds=[(0, 7, 38, 0.4), (33, 43, 41, 0.4), (56, 63, 35, 0.4)],
            near=dict(corners=((13.0, 29.8), (27.0, 28.0), (28.6, 50.6), (12.6, 50.8)), lengths=5, creases=2.2,
                      hull=(9, 47, HULL_FACE), water=54, mirror=(7, 1.8, 2.9), brace=(31.5, 48.5), sag=1.6,
                      men=[(28, 42, SMALL_MAN)],
                      oar=(((30, 45), (36, 55)), ((30, 45), (35, 55))),
                      wake=[(5, 11, 54), (33, 39, 56)]),
            far=dict(corners=((45.0, 33.6), (53.0, 32.4), (53.8, 48.0), (44.8, 48.0)), lengths=3, creases=1.6,
                     hull=(43, 46, HULL_FAR_FACE), water=49, mirror=(3, 1.0, 1.4),
                     men=[], air=0.24))


def frame(L, k, under):
    """The whole print at frame k, as {(x, y): colour}."""
    out = dict(under)
    even = k - k % 2
    for name in ('far', 'near'):
        B = L[name]
        out.update(reflect(L, B, boat(B, even, name, True), boat(B, even, name, 'cloth'), under, even))
    out.update(wake(L['near'], even, out))
    for name in ('far', 'near'):
        for p, c in boat(L[name], k, name).items():
            if p[1] < L[name]['water'] + (2 if name == 'near' else 0):
                out[p] = c
    return {(x, y): c for (x, y), c in out.items() if 0 <= x < N and 0 <= y < N}


# ---- holding fast pixels (after stage_kit.calm and the spares' steady())

def calm(frames, step=9):
    """No pixel turns lighter, darker and lighter again (or the other way) in three frames
    running by `step` luma or more each time: the middle frame takes its neighbour's colour.
    Run after the palette fit. Returns how many pixels it changed."""
    n, held = len(frames), 0

    def luma(c):
        r, g, b = rgb(c)
        return 0.299 * r + 0.587 * g + 0.114 * b
    for p in frames[0]:
        for _ in range(30):
            seq = [luma(f[p]) for f in frames]
            turn = [seq[(k + 1) % n] - seq[k] for k in range(n)]
            bad = [k for k in range(n) if abs(turn[k]) >= step and any(
                abs(turn[(k + j) % n]) >= step and turn[k] * turn[(k + j) % n] < 0 for j in (1,))]
            if not bad:
                break
            k = (bad[0] + 1) % n
            frames[k][p] = frames[(k - 1) % n][p]
            held += 1
    return held


_READY = {}


def prepare():
    """Both versions' frames, fitted to one palette with the sky's rows kept, then held calm."""
    if not _READY:
        keep = set()
        for art, L in ((False, FACE), (True, ART)):
            under = ground(L)
            keep |= {under[(x, y)] for y in range(L['horizon'] - 4) for x in (20, 62)}
            _READY[art] = [frame(L, k, under) for k in range(FRAMES)]
        fit_palette([f for fs in _READY.values() for f in fs], 238, keep=keep)
        for art, fs in _READY.items():
            print('art' if art else 'face', 'pixels held back:', calm(fs))
    return _READY


def paint(v):
    frames = prepare()[v.art]
    moving = [dict() for _ in frames]
    for p in frames[0]:
        cs = [f[p] for f in frames]
        v.back.put(*p, C(cs[0]))
        if len(set(cs)) > 1:
            if not v.art and near_calm(*p):
                raise ValueError(f'{p} changes beside the clock on the face')
            for k, c in enumerate(cs):
                moving[k][p] = c
    v.anim('print', moving, role='light', lit=False)


def moments(version, keys, scale=8):
    """Eight moments of a version at 8x (zoom-moments-*.png) and at 1x and 2x (panel-moments-*.png)."""
    fr = [Image.fromarray(np.asarray(f).astype('uint8')) for f in wk._frames(SLUG, version)]
    for name, scales, gap in ((f'zoom-moments-{version}.png', (scale,), 4), (f'panel-moments-{version}.png', (1, 2), 8)):
        cols = 4 if len(scales) == 1 else len(keys)
        rows = [keys[i:i + cols] for i in range(0, len(keys), cols)]
        w = cols * (N * max(scales) + gap) + gap
        sheet = Image.new('RGB', (w, sum(len(rows) * (N * s + gap) for s in scales) + gap), (24, 24, 24))
        y = gap
        for s in scales:
            for row in rows:
                for i, k in enumerate(row):
                    sheet.paste(fr[k].resize((N * s, N * s), Image.NEAREST), (gap + i * (N * s + gap), y))
                y += N * s + gap
        out = os.path.join(wk.DESIGNS, SLUG, name)
        sheet.save(out)
        print('moments:', out)


if __name__ == '__main__':
    _, problems, code = wk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=INK,
                                 background={"gradient": [SKY[0][1], SKY[-1][1]]})
    keys = (0, 8, 13, 18, 24, 29, 35, 41)
    wk.review(SLUG, face_keys=(0, 13, 24, 35), art_keys=(0, 13, 24, 35))
    for version in ('face', 'art'):
        moments(version, keys)
    finish(problems, code)
