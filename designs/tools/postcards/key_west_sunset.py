"""key-west-sunset: Key West Sunset, a sunset of the Florida series.

The picture. Looking out over the Gulf from a wooden waterfront pier in Key West at full sunset. The sky runs from
deep blue overhead through violet and rose to coral and a blazing band of gold, with drifts of small cloud lit
from below. A big low sun sits just above a flat sea horizon, left of centre, and lays a
broken path of gold glitter on the water; the rest of the sea mirrors the sky, coral far out and blue-violet near the
pier. A two-masted schooner with glowing red-gold sails crosses the sun's path, a sloop follows it farther out,
and a third sail stands tiny on the horizon. Along the bottom lies the pier's deck, its planks running out to a
low timber kerb. A small crowd seen from behind watches from it: some sit on the kerb, some stand, a child beside a
grown-up, one with an arm raised, in quiet dusk colours with the sun's light along one edge. On the open deck under
the sun a rooster struts, with a red comb, a gold body and an arched dark green tail.

Something alive. The schooner sails from right to left across the sun's path and leaves, and comes in again from the
right; the sloop follows at a slower pace, so the two never overlap. The sun sinks until it touches the sea while the gold
low in the sky deepens, then eases back. The glitter's bars stay where they are and their light moves. As the schooner
crosses the sun the crowd cheers, arms going up one after another and down again. When it is quiet the rooster struts
a few steps along the deck, stops, pecks, turns and struts back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the schooner just coming up to the sun's path, the rooster
standing. Then the crossing and the cheer (timed in CROWD), the quiet, the rooster's strut (STRUT), and everything as in frame
0. The boats, the people and the rooster are fixed hand-drawn sprites, never rotated, placed by whole pixels. The
sails fill the space beside their masts and the kerb's posts end under its timber, so no line crosses another; the
sails carry no mark, letter or number. The glitter is broken bars and not a mirrored disc, which would read as a lit
doorway.

The face. The clock and the date sit on the still blue-to-violet sky, no box; the sky behind them (rows 4-25) stays at
or below step 3.2 of fl_sunset, so the series' pair reads at 4.5:1 or better. The masts reach row 28 at most, and the
sun and its deepening glow lie below it. The art version raises the horizon, with the taller sky full of cloud.

The Florida series' ramps fl_sky and fl_sunset are copied from manatee_spring.py. This picture adds:

    fl_keywest_gold   the blazing band round the sun: crimson, orange, amber, gold, pale gold
    fl_keywest_sea    the Gulf at sunset: deep blue, violet, rose, coral, gold
    fl_keywest_sail   sails with the sun behind them: wine in the folds, red, ember orange, gold, pale gold
    fl_keywest_deck   the pier's planks at sunset: plum-brown shade, warm brown, rose-tan, gold sheen
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc  # noqa: E402

SLUG = 'key-west-sunset'
FRAMES, SPEED = 48, 200
META = {"title": "Key West Sunset", "category": "nature",
        "description": "Sailboats cross a blazing sunset off the Key West waterfront while a small crowd watches from "
                       "the pier and a rooster struts along the deck. #florida #sunset #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

pk.register_ramps({
    # the Florida series' clear blue and its dusk, as in manatee_spring.py
    'fl_sky': pk.make_ramp(['#0A2C7C', '#1240A0', '#1A58BA', '#2E78CE', '#5A9EDE', '#96C6EC', '#D2EAF6']),
    'fl_sunset': pk.make_ramp(['#2A1048', '#561A62', '#8E2A70', '#C84474', '#EE6E78', '#FF9C84', '#FFC890',
                               '#FFE8BC']),
    # ---- this picture's materials
    # the blazing band round the sun: crimson, orange, amber, gold, pale gold
    'fl_keywest_gold': pk.make_ramp(['#C43C5C', '#E85C50', '#FC8244', '#FFA646', '#FFC658', '#FFE084', '#FFF4CC']),
    # the Gulf at sunset: deep blue, violet, rose, coral, gold
    'fl_keywest_sea': pk.make_ramp(['#141C56', '#25307A', '#43408E', '#6E4C96', '#A45A92', '#D87084', '#F8926E',
                                    '#FFBE70', '#FFE6A4']),
    # sails with the sun behind them: wine in the folds, red, ember orange, gold, pale gold
    'fl_keywest_sail': pk.make_ramp(['#3E1034', '#6E1A3C', '#A42C3E', '#D84C3A', '#F87C3C', '#FFB04E', '#FFDC8C',
                                     '#FFF4D0']),
    # the pier's planks at sunset: plum-brown shade, warm brown, rose-tan, gold sheen
    'fl_keywest_deck': pk.make_ramp(['#24142C', '#42243A', '#663A44', '#8E5650', '#B87A5C', '#E0A66C', '#FFD694']),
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
    """A hand-drawn sprite with its top left pixel at (x0, y0): each letter a colour, or (colour, opacity)."""
    w = max(len(r) for r in rows)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in legend:
                c, a = legend[ch] if isinstance(legend[ch], tuple) else (legend[ch], 1.0)
                put(im, x0 + (w - 1 - i if flip else i), y0 + j, c, a)


# ---- the layout of each version

# H: the first row of the sea; sun: its centre and radius in frame 0 (x, row, r); hero, sloop, far: the row of each
# boat's waterline (its hull's last row)
LAY = {
    True: dict(H=37, sun=(20.0, 31.4, 4.6), hero=43, sloop=40, far=37),
    False: dict(H=39, sun=(20.0, 34.0, 4.3), hero=44, sloop=41, far=39),
}
KERB = 51                      # the top row of the pier's kerb
DECK = 55                      # the first row of its deck


# ---- the story, by pose (32 a loop)

STRUT = 14                     # the rooster sets off


def deepening(p):
    """How far the sun has sunk and the glow deepened, 0..1: down by the crossing's end, held, eased back."""
    return pk.hold(p, BEATS, (2, 12), (17, 30))


# ---- the sky


def sky_stops(art):
    """Top to bottom: deep blue overhead, violet, rose, coral, and the gold band low. On the face, rows 4-25 stay at
    or below step 3.2 of fl_sunset."""
    if art:
        return [(0, ramp('fl_sky', 0.7)), (7, ramp('fl_sky', 1.6)),
                (13, mix(ramp('fl_sky', 1.9), ramp('fl_sunset', 1.5), 0.55)), (20, ramp('fl_sunset', 2.5)),
                (25, ramp('fl_sunset', 4.0)), (29, ramp('fl_sunset', 5.4)), (32, ramp('fl_keywest_gold', 3.4)),
                (36, ramp('fl_keywest_gold', 6.0)), (63, ramp('fl_keywest_gold', 6.0))]
    return [(0, ramp('fl_sky', 0.7)), (8, ramp('fl_sky', 1.7)),
            (15, mix(ramp('fl_sky', 2.0), ramp('fl_sunset', 1.4), 0.6)), (25, ramp('fl_sunset', 2.8)),
            (29, ramp('fl_sunset', 4.4)), (32, ramp('fl_sunset', 5.8)), (35, ramp('fl_keywest_gold', 3.6)),
            (38, ramp('fl_keywest_gold', 6.0)), (63, ramp('fl_keywest_gold', 6.0))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# drifts of small evening cloud, each a bank of rounded puffs: (centre x, the row of its flat foot, half length,
# height, seed). Those lower in the sky are farther off, longer and thinner.
CLOUDS = {
    True: [(51.0, 12.0, 17.0, 6.0, 3), (10.0, 17.0, 14.0, 4.4, 8), (44.0, 21.5, 11.0, 2.8, 5), (60.0, 26.5, 9.0, 2.2, 6),
           (3.0, 26.0, 7.0, 1.8, 2)],
    False: [],                            # the band below the date is too narrow for them
}


def cloud(im, art, cx, foot, half, high, seed):
    """One drift: overlapping puffs of unlike size on a ragged foot, violet-rose on top, its underside lit coral and
    gold by the low sun, brightest on the side toward it."""
    sx, sy, _ = LAY[art]['sun']
    rnd = np.random.RandomState(seed)
    n = max(4, int(half / 2.2))
    top = np.zeros(N)
    for k in range(n):
        u = -0.9 + 1.8 * (k + rnd.uniform(0.1, 0.9)) / n
        w = half / n * rnd.uniform(1.3, 2.3)
        h = high * (1 - 0.7 * u * u) * rnd.uniform(0.55, 1.0)
        q = np.clip(1 - ((np.arange(N) + 0.5 - cx - u * half) / w) ** 2, 0, 1)
        top = np.maximum(top, h * np.sqrt(q))
    sag = 1.1 * (vn(np.arange(N), 0 * np.arange(N), 3.0, seed + 20) - 0.3)
    for x in range(N):
        if top[x] < 0.4:
            continue
        for y in range(max(0, int(foot - top[x]) - 1), min(LAY[art]['H'] - 1, int(foot + 2) + 1)):
            a = min(1.0, max(0.0, y + 1 - (foot - top[x]))) * min(1.0, max(0.0, foot + sag[x] - y))
            if a <= 0:
                continue
            v = np.clip((foot + sag[x] - y) / (top[x] + 0.5), 0, 1)           # 0 at the foot .. 1 at the top
            base = 1.9 + 4.2 * (y / LAY[art]['H']) ** 1.5
            toward = math.exp(-abs(x - sx) / 40.0)
            step = base + (2.9 * toward + 1.0) * (1 - v) ** 1.3 + 0.5 * toward
            put(im, x, y, ramp('fl_sunset', min(9.0, step) - 2.0 * (1 - a)), 0.9 * a)


def sky_image(art):
    """The sky without its sun: the bands, the glow, the drifts of cloud lit from below."""
    L = LAY[art]
    sx, sy, sr = L['sun']
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    d = np.hypot((XX + 0.5 - sx) / 1.9, (YY + 0.5 - sy))
    g = np.exp(-np.maximum(d - sr * 0.7, 0) / (6.5 if art else 4.2))
    if not art:
        g *= sstep((YY - 25) / 5.0)
    im = lerp(im, arr(ramp('fl_keywest_gold', 7.6)), 0.85 * g)
    for c in CLOUDS[art]:
        cloud(im, art, *c)
    return im


def lay_sun(im, art, sink):
    """The sun's disc, its foot cut by the sea's horizon as it sinks by whole pixels."""
    sx, sy, sr = LAY[art]['sun']
    sy = sy + sink
    for y in range(int(sy - sr) - 1, LAY[art]['H']):
        for x in range(int(sx - sr) - 1, int(sx + sr) + 2):
            r = math.hypot(x + 0.5 - sx, y + 0.5 - sy)
            a = min(1.0, max(0.0, sr + 0.5 - r))
            put(im, x, y, mix('#FFFBE4', '#FFE488', min(1.0, r / sr) ** 2), a)


# ---- the sea


def sea_steps(art):
    """The sea's still colour as steps of its ramp: gold at the horizon, coral, rose, then blue-violet near the
    pier, warmer under the sun, with long low swells."""
    L = LAY[art]
    k = YY - L['H']
    t = np.clip(k / (KERB + 1 - L['H']), 0, 1)
    s = 7.6 - 5.4 * t ** 0.75
    s += (1.5 - 0.6 * t) * np.exp(-((XX + 0.5 - L['sun'][0]) / (9 + 10 * t)) ** 2)
    s += (0.5 + 0.7 * t) * (vn(XX * 0.35, YY * 1.6, 2.0, 31) - 0.5) * 2
    return s


def path_bars(art):
    """The sun's path as thin level bars that never move, (row, first column, length, phase): close and centred under
    the sun at the horizon, broken and wider apart toward us."""
    L = LAY[art]
    sx, H = L['sun'][0], L['H']
    rnd = np.random.RandomState(14)
    out = []
    for k in range(KERB + 3 - H):
        half = 3.4 + 0.40 * k
        n = 1 if k < 3 or k % 3 == 0 else 2
        for i in range(n):
            ln = int(round(rnd.uniform(4, 7) if n == 1 else rnd.uniform(1.6, 4.2)))
            c = sx + (0 if n == 1 else (2 * i - 1) * half * rnd.uniform(0.35, 0.95)) + rnd.uniform(-1.4, 1.4)
            out.append((H + k, int(round(c - ln / 2)), ln, rnd.uniform(0, 1)))
    return out


def glitter(art, p):
    """The light on those bars: slow light moves through them, so that each brightens and dims twice a loop."""
    out = np.zeros((N, N))
    for y, x0, ln, ph in path_bars(art):
        b = round((0.5 + 0.5 * math.cos(2 * math.pi * (2 * p / BEATS + ph))) * 3) / 3
        for x in range(max(0, x0), min(N, x0 + ln)):
            out[y, x] = max(out[y, x], (0.45 + 0.55 * b) * (0.75 if x in (x0, x0 + ln - 1) else 1.0))
    return out


def swell_light(art, p):
    """Short level glints on the swells away from the sun's path, each coming and going once a loop."""
    rnd = np.random.RandomState(9)
    out = np.zeros((N, N))
    for y in range(LAY[art]['H'] + 2, KERB + 3):
        for _ in range(3):
            x0, ln, ph = rnd.randint(0, 62), rnd.randint(2, 6), rnd.uniform(0, 1)
            b = 0.5 + 0.5 * math.cos(2 * math.pi * (p / BEATS + ph))
            for x in range(x0, min(N, x0 + ln)):
                out[y, x] = max(out[y, x], b * (0.5 if x in (x0, x0 + ln - 1) else 1.0))
    return out


# ---- the boats: fixed sprites, their hulls' last row on the waterline

# The schooner, bow to the left: M the masts and spars, H the hull and h its lit rail; the sails' letters run from
# a (the glowing edge) to d (the fold by the mast).
SCHOONER = ['..............M.........',
            '..............M..a......',
            '........M.....M.ba......',
            '........M.....Mcba......',
            '........M.a...Mcbba.....',
            '......a.Mba...Mcbba.....',
            '.....ab.Mcba..Mccbba....',
            '.....ab.Mcba..Mccbba....',
            '....abc.Mcbba.Mccbbba...',
            '....abc.Mccba.Mdccbba...',
            '...abbc.Mccba.Mdccbbba..',
            '...abbc.Mccbb.Mddccbba..',
            '..abbcc.Mdccb.Mddccbbba.',
            'MM......M.....M.........',
            '..Mhhhhhhhhhhhhhhhhhhhhh',
            '...HHHHHHHHHHHHHHHHHHHH.',
            '....HHHHHHHHHHHHHHHHHH..']
TALL = SCHOONER[:4] + SCHOONER[3:8] + SCHOONER[7:11] + SCHOONER[10:]       # the art version's, three rows taller
# The sloop, bow to the left too.
SLOOP = ['.....M.....',
         '.....Ma....',
         '....aMb....',
         '....aMba...',
         '...abMba...',
         '...abMcba..',
         '..abbMcba..',
         '..abcMcbba.',
         '.abbcMccba.',
         'hhhhhhhhhhh',
         '.HHHHHHHHH.']
FAR = ['..b.',
       '.bb.',
       '.bba',
       'bbba',
       '.HH.']
BOAT = {'M': '#2A1230', 'H': '#24143A', 'h': '#7A3440', 'a': (ramp('fl_keywest_sail', 7.8), 0.94),
        'b': (ramp('fl_keywest_sail', 5.1), 0.94), 'c': (ramp('fl_keywest_sail', 4.1), 0.95),
        'd': (ramp('fl_keywest_sail', 3.0), 0.95)}
# the same boats farther off, warmed and paled by the sea air
HAZED = {ch: (mix(c, '#E8785C', 0.26), a) for ch, (c, a) in
         ((ch, v if isinstance(v, tuple) else (v, 1.0)) for ch, v in BOAT.items())}
HERO_LAP, SLOOP_LAP = 88, 75          # how far each sails in a loop
SLOOP_IN = 6                          # the pose the sloop comes in at the right


def hero_x(p):
    """The schooner's left column: from right to left, 88 px a loop in whole pixels."""
    return (31 - round(HERO_LAP * p / BEATS) + 24) % HERO_LAP - 24


def sloop_x(p):
    """The sloop's left column: the same way, a little slower, always well clear of the schooner."""
    return 64 - round(SLOOP_LAP * ((p - SLOOP_IN) % BEATS) / BEATS)


def boats(im, art, p):
    L = LAY[art]
    stamp(im, 58, L['far'] - len(FAR) + 1, FAR, HAZED)
    x = sloop_x(p)
    mirror(im, x, L['sloop'], SLOOP, 2)
    stamp(im, x, L['sloop'] - len(SLOOP) + 1, SLOOP, HAZED)
    x, rows = hero_x(p), TALL if art else SCHOONER
    mirror(im, x, L['hero'], rows, 4)
    stamp(im, x, L['hero'] - len(rows) + 1, rows, BOAT)
    for i, a in ((24, 0.5), (25, 0.5), (26, 0.4), (28, 0.3), (29, 0.2)):       # its wake, short and low
        if x + i < N:
            put(im, x + i, L['hero'], '#FFE6C0', a)


def mirror(im, x0, row, rows, deep):
    """A boat's broken reflection: its hull and the foot of its sails, darkening the water under it."""
    w = max(len(r) for r in rows)
    for j in range(deep):
        for i in range(w):
            if rows[-1 - j // 2][i] == '.' or (j > 0 and (i + 2 * j) % 5 == 0):
                continue
            put(im, x0 + i, row + 1 + j, '#3A1E50', 0.62 - 0.13 * j)


# ---- the pier


def pier(im, art):
    """The kerb, a thick timber on short blocks with the sea showing between them, its top edge lit; the deck's
    planks running out to it, with the sun's sheen on the boards under the sun."""
    sx = LAY[art]['sun'][0]
    sheen = np.exp(-((XX + 0.5 - sx) / 13.0) ** 2)
    for y in range(KERB, N):
        for x in range(N):
            s = None
            g = sheen[y, x]
            if y == KERB:
                s = 6.6 + 2.4 * g
            elif y == KERB + 1:
                s = 2.6 + 0.8 * g
            elif y < DECK:
                if x % 13 in (4, 5, 6):
                    s = 1.4
            else:
                u = (x + 0.5 - 32) / (y - 33.0) * 26 + 0.5      # the planks meet far out under the horizon
                plank = math.floor(u / 5.2)
                edge = (u / 5.2 - plank) * 5.2 * (y - 33.0) / 26
                s = 4.0 + 0.5 * (float(_hash(plank, 3, 5)) - 0.5) + 2.6 * g * (1 - 0.05 * (y - DECK))
                s += 0.6 * (float(vn(u * 3, y * 0.4, 1.0, 71)) - 0.5)
                if edge < 1.0:
                    s -= 0.9
                if y == DECK:
                    s -= 1.0
            if s is not None:
                im[y, x] = arr(ramp('fl_keywest_deck', s))


# ---- the crowd: fixed sprites seen from behind, no faces

# k hair, K its lit edge, n the neck, c a coat or shirt and C its edge lit by the sun, t trousers or skirt, f bare
# legs, s the skin of an arm
PEOPLE = {
    'tall': {'rest': ['...Kk..', '..Kkkk.', '..Kkkk.', '...nn..', '.Cccccc', '.Cccccc', '.Cccccc', '.sccccs', '.stttts',
                      '..tttt.', '..t..t.', '..t..t.', '..t..t.'],
             'up': ['s.....s', 's..Kk.s', 'CcKkkkc', '.CKkkcc', '..Cnnc.', '..Cccc.', '..Cccc.', '..Cccc.', '..Cccc.',
                    '..tttt.', '..tttt.', '..t..t.', '..t..t.', '..t..t.']},
    'dress': {'rest': ['s......', 's..Kk..', 'cCKkkk.', '.CKkkk.', '..Ckkc.', '..Cccc.', '..Ccccs', '..Ccccs', '..Ccccc',
                       '.Cccccc', '.Cccccc', '...f.f.', '...f.f.'],
              'up': ['.s.....', '.s.Kk..', '.CKkkk.', '.CKkkk.', '..Ckkc.', '..Cccc.', '..Ccccs', '..Ccccs', '..Ccccc',
                     '.Cccccc', '.Cccccc', '...f.f.', '...f.f.']},
    'child': {'rest': ['..Kk..', '.Kkkk.', '..nn..', '.Cccc.', '.Ccccs', '.Cccc.', '..tt..', '..f.f.', '..f.f.'],
              'up': ['.....s', '..Kk.s', '.Kkkks', '..nncc', '.Cccc.', '.Cccc.', '.Cccc.', '..tt..', '..f.f.',
                     '..f.f.']},
    # sitting on the kerb, feet over the water
    'sit': {'rest': ['..Kk..', '.Kkkk.', '.Kkkk.', '..nn..', '.Cccc.', 'Cccccc', 'Cccccc', 'Cccccc', '.tttt.'],
            'up': ['s.Kk..s', 'sKkkk.s', 'CKkkk.c', '.Cnn.cc', '.Ccccc.', '.Cccc..', '.Cccc..', '.Cccc..', '.tttt..']},
    'lean': {'rest': ['...Kk..', '..Kkkk.', '..Kkkk.', '..kkk..', '.Ckkcc.', 'Cccccc.', 'Cccccc.', '.ttttt.'],
             'up': ['...Kk..s', '..Kkkk.s', '..Kkkk.c', '..kkk.cc', '.Ckkccc.', 'Cccccc..', 'Cccccc..', '.ttttt..']},
}
HAIR = {'dark': ('#22142A', '#54304A'), 'brown': ('#4A2430', '#84464A'), 'grey': ('#6E5C74', '#B490A0')}
CLOTH = {'teal': ('#1F4E6C', '#5C9498'), 'plum': ('#62244E', '#C85C64'), 'navy': ('#232858', '#8C5C88'),
         'cream': ('#C8A8AC', '#FFE4BC'), 'rust': ('#8E3038', '#F08850'), 'aqua': ('#3C8C94', '#A8D4B4'),
         'coral': ('#E0605C', '#FFB080')}
# (sprite, left column, the row of the feet or of the seat, hair, clothes, trousers, the poses when the arm is up)
CROWD = [
    ('sit', 1, KERB + 1, 'grey', 'plum', 'navy', (9, 11)),
    ('sit', 29, KERB + 1, 'dark', 'rust', 'navy', (8, 11)),
    ('lean', 34, KERB + 1, 'brown', 'teal', 'navy', (6, 10)),
    ('tall', 42, 59, 'dark', 'cream', 'navy', (7, 16)),
    ('child', 49, 60, 'brown', 'coral', 'teal', (5, 14)),
    ('dress', 56, 60, 'brown', 'aqua', 'navy', (4, 18)),
]
SKIN, SKIN_LEG = '#C87850', '#AC6A52'


def crowd(im, p):
    for kind, x, foot, hair, cloth, legs, (a, b) in CROWD:
        rows = PEOPLE[kind]['up' if a <= p < b else 'rest']
        if foot > DECK:                                  # the shadow it throws toward us across the deck
            for j in range(1, 5):
                for i in range(3):
                    put(im, x + 1 + i + (j * (x - 18)) // 50, foot + j, '#241430', 0.42 - 0.07 * j)
        legend = {'k': HAIR[hair][0], 'K': HAIR[hair][1], 'n': SKIN_LEG, 's': SKIN, 'f': SKIN_LEG,
                  'c': CLOTH[cloth][0], 'C': CLOTH[cloth][1], 't': CLOTH[legs][0]}
        stamp(im, x, foot - len(rows) + 1, rows, legend)


# ---- the rooster, facing right

# R comb and wattle, G gold body, Y its lit neck, B beak, D the darker wing, T the glossy tail and g its sheen, L legs
ROOSTER = {
    'stand': ['.......RR.', '.gT...RR..', 'gTTT..YYB.', 'TT.TT.YYR.', 'T..TTYYG..', '...TGGGG..', '....DDGG..',
              '.....GG...', '.....L.L..', '.....L.L..'],
    'step': ['.......RR.', '.gT...RR..', 'gTTT..YYB.', 'TT.TT.YYR.', 'T..TTYYG..', '...TGGGG..', '....DDGG..',
             '.....GG...', '....L..L..', '...L....L.'],
    'peck': ['..........', '.gT.......', 'gTTT......', 'TT.TT.....', 'T..TGGG...', '...TGGGYRR', '....DDGYYR',
             '.....GG.B.', '.....L.L..', '.....L.L..'],
}
ROOSTER_LEGEND = {'R': '#E8203A', 'G': '#E8902C', 'Y': '#FFCC58', 'B': '#FFEAB0', 'D': '#9A4420', 'T': '#10343C',
                  'g': '#2E8478', 'L': '#E0A850'}
ROOSTER_AT, ROOSTER_ROW = 8, 62


def rooster_state(p):
    """(left column, pose, flipped): standing; from STRUT it struts to the right, stops, pecks, turns, struts back
    and turns again to where it began."""
    q = p - STRUT
    if q < 0 or q >= 13:
        return 0, 'stand', False
    if q < 4:
        return 2 * (q + 1), 'step' if q % 2 == 0 else 'stand', False
    if q < 7:
        return 8, 'peck' if q == 5 else 'stand', False
    if q < 8:
        return 8, 'stand', True
    if q < 12:
        return 8 - 2 * (q - 7), 'step' if q % 2 == 0 else 'stand', True
    return 0, 'stand', True


def rooster(im, p):
    dx, pose, flip = rooster_state(p)
    x = ROOSTER_AT + dx
    for i in range(2, 8):
        put(im, x + i, ROOSTER_ROW + 1, '#301830', 0.4)
    stamp(im, x, ROOSTER_ROW - 9, ROOSTER[pose], ROOSTER_LEGEND, flip)


# ---- one pose

_STILL = {}


def still(art):
    if art not in _STILL:
        _STILL[art] = (sky_image(art), sea_steps(art))
    return _STILL[art]


def frame_at(p, art):
    """The picture at pose p."""
    H = LAY[art]['H']
    sky, sea = still(art)
    deep = round(deepening(p) * 6) / 6
    im = sky.copy()
    # the glow deepens low in the sky: gold toward ember, rose toward crimson, nothing above row 28
    low = sstep((YY - 27) / 6.0)
    im = lerp(im, arr(ramp('fl_keywest_gold', 2.6)), 0.34 * deep * low)
    lay_sun(im, art, round(3 * deep))
    im[H:] = ramp_img('fl_keywest_sea', sea - 0.7 * deep)[H:]
    g = glitter(art, p)                      # along the sea's own ramp, coral to gold, so that no bar turns khaki
    path = ramp_img('fl_keywest_sea', 5.6 + 4.2 * g)
    im = np.where((g > 0)[..., None], path, im)
    im = lerp(im, arr(ramp('fl_keywest_sea', 7.0)), 0.42 * swell_light(art, p))
    boats(im, art, p)
    pier(im, art)
    crowd(im, p)
    rooster(im, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'boats')


if __name__ == '__main__':
    keep = {sky_colour(art, y) for art in (False, True) for y in range(0, 37, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'sunset': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
