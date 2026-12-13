"""three-moons: Three Moons, a spare design of Film III: Out There (undated).

The picture. Dusk on another world. Three moons stand over a desert of violet and wine-red dunes: a
huge pale peach one with soft bands, half below the horizon; a middle-sized mint one with craters;
and a tiny coral one. Slender plants with bell and spiral heads shine turquoise and lime on the sand.
A small rover of our own with six balloon wheels, a round white and orange body and a head with one
large lens and one small one comes by, and meets the one who lives there: a round, fluffy thing with
long glowing ears. The sky runs from indigo through magenta to a band of teal.

Face and art. In the art version a tall arch of worn rock frames the great moon. On the face the sky
behind the clock is empty; the great moon rises below the date, the other two keep to the right-hand
column, and a smaller arch stands under them.

The loop, 48 frames at 200 ms. A warm light comes over the left-hand dune, and the rover after it. It
stops at a closed plant, tilts its head and dims its lamp. The plant opens and shines, and spores of
light drift up. The native peeps out from behind the stalks, ducks, comes out, and touches an ear to
the rover's nose; both glow. It hops off behind the dune, the rover lights its lamp and rolls away over
the crest, and the plant closes.

How it is kept calm. The rover rolls at most 3 px a frame. Its wheels are 6 px apart, so a dark gap
between them would blink: on the move the gaps turn to red sand as bright as the tyres, which the eye
still sees. Its body bends with the ground, a column at a time. Every light is one slow swell.
"""
import functools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outthere_kit as ok  # noqa: E402
from outthere_kit import N, ease, glaze, held, mix, noise, ot, shine, swell  # noqa: E402

SLUG = 'three-moons'
FRAMES, SPEED = 48, 200
META = {"title": "Three Moons", "category": "creative",
        "description": "Under three moons, a little rover stops at a glowing plant in an alien desert and meets "
                       "a shy creature with shining ears. #scifi #alien #pixelart"}

ok.register_ramps({name: ok.make_ramp(keys) for name, keys in {
    'ot_three_sand':  ['#1C0E3A', '#43194F', '#7A2556', '#B5485F', '#E88E7C', '#FFE6C0'],   # facing the great moon
    'ot_three_shade': ['#140C34', '#241650', '#3A2270', '#5A3A92', '#8A68B8'],              # turned from it
    'ot_three_rock':  ['#170A30', '#331446', '#5E2352', '#A04A5C', '#F2A88C', '#FFEACC'],
    'ot_three_plant': ['#0C2C4C', '#10606C', '#18A89C', '#5CE8C4', '#D8FFE4'],
    'ot_three_lime':  ['#1C4C48', '#4C9450', '#A4DC50', '#E4FC88', '#FCFFDC'],
}.items()})


def along(points, t):
    """A smooth curve through (t, value) points, level past its ends."""
    if t <= points[0][0]:
        return points[0][1]
    for i, ((t0, a), (t1, b)) in enumerate(zip(points, points[1:])):
        if t <= t1:
            u, w = (t - t0) / (t1 - t0), t1 - t0
            p = points[i - 1] if i else (t0 - w, a)
            q = points[i + 2] if i + 2 < len(points) else (t1 + w, b)
            ma, mb = (b - p[1]) / (t1 - p[0]) * w, (q[1] - a) / (q[0] - t0) * w
            return (2 * u**3 - 3 * u**2 + 1) * a + (u**3 - 2 * u**2 + u) * ma + (3 * u**2 - 2 * u**3) * b + (u**3 - u**2) * mb
    return points[-1][1]


class Place:
    """Where things are. moons: (x, y, radius); far, hill, near: the dunes' top rows as (x, row) points;
    knife: (row, x) of the hill's edge between its moonlit and its shaded side; outer, inner: the
    arch's outline and its opening; main: the plant that
    opens, its foot and the base of its head."""

    def __init__(self, art):
        self.art = art
        self.near = [(-2, 54.4), (5, 55), (12, 57), (20, 59.4), (29, 61), (38, 60.6), (45, 58), (52, 54), (58, 51), (66, 50)]
        if art:
            self.main = (50, 55, 48, 38)
            self.sky = [(0, '#12124A'), (9, '#221A62'), (18, '#54207A'), (26, '#96308A'), (31, '#A8508E'), (35, '#4C7C98'), (39, '#3CB4AC'), (43, '#8CDCC0')]
            self.great, self.mint, self.coral = (24, 39, 20.0), (54, 11, 5.4), (60.5, 25.5, 2.0)
            self.far = [(0, 43), (10, 41), (22, 42.5), (36, 40.4), (48, 42), (64, 40)]
            self.hill = [(-2, 46), (10, 46.6), (22, 45.4), (33, 42.6), (42, 38.6), (50, 34.4), (55, 34), (66, 38)]
            self.knife = [(34, 51), (37, 47.6), (41, 43.6), (46, 41.6), (51, 43.4), (60, 50)]
            self.outer = [(-3, 52), (-3, 9), (3, 7.6), (8, 9.6), (14, 6), (21, 5), (27, 7.4), (33, 8.6), (39, 8), (44, 11.6), (46.4, 17), (45.4, 24),
                          (47.4, 30), (46, 36), (50, 43), (52, 52)]
            self.inner = [(11, 52), (8, 43), (9.4, 36), (6.4, 29), (8.6, 22), (13, 18.6), (16.5, 14), (24, 12.6), (30, 14.6), (36, 14.8), (39.6, 20),
                          (38.6, 26), (41, 31), (39.4, 37), (42, 52)]
        else:
            self.main = (50, 55, 48, 40)
            self.sky = [(0, '#12124A'), (24, '#1E185C'), (30, '#54207A'), (35, '#96308A'), (38, '#A8508E'), (41, '#4C7C98'), (44, '#3CB4AC'), (47, '#8CDCC0')]
            self.great, self.mint, self.coral = (20, 45, 17.0), (58.5, 9.5, 4.2), (59.5, 21, 1.6)
            self.far = [(0, 46), (10, 44.6), (22, 45.6), (36, 44), (48, 44), (64, 43)]
            self.hill = [(-2, 49), (12, 48.6), (24, 47.6), (34, 45.6), (44, 42.4), (52, 39.4), (57, 39), (66, 41)]
            self.knife = [(38, 53), (41, 48.4), (44, 44.4), (48, 42), (52, 43.4), (60, 50)]
            self.outer = [(34, 52), (36.4, 45), (35.4, 39), (37, 33), (41, 29.6), (47, 28.4), (52, 29.6), (57, 29), (61, 32), (62, 38), (63, 44), (66, 52)]
            self.inner = [(42.6, 52), (41, 45), (42, 40), (41.6, 37), (45, 34), (50, 33.6), (55, 35), (57, 39), (56.4, 45), (58, 52)]


PLACES = {art: Place(art) for art in (False, True)}
TRACK = [(-20, 61), (-8, 58), (2, 55.6), (9, 54.6), (16, 55.4), (23, 58), (32, 58), (41, 58), (47, 59), (55, 61.6), (64, 64), (84, 66)]
REST = 23                  # the rover's left column when it stands at the plant


# ---- the story

STOP, OPEN, TOUCH, GO = 16, 17, 26, 34
ROLL = [(2, -17), (3, -14), (4, -11), (5, -8), (6, -5), (7, -2), (8, 1), (9, 4), (10, 7), (11, 10), (12, 13), (13, 16), (14, 19), (15, 21), (STOP, REST),
        (GO, 24), (35, 26), (36, 29), (37, 32), (38, 35), (39, 38), (40, 41), (41, 44), (42, 47), (43, 50), (44, 53), (45, 56), (46, 59), (47, None)]


def rover_x(k):
    return held(k, [(0, None)] + ROLL)


def lamp(k):
    """The rover's lamp: full on the road, low while it looks at the plant."""
    return 1 - 0.8 * swell(k, 13, 21, 30, 38)


def bloom(k):
    """How far open the plant is, 0 to 1."""
    return swell(k, OPEN, 25, 35, 45)


def warmth(k):
    """The glow of the two who meet."""
    return swell(k, TOUCH - 3, TOUCH + 3, 31, 39)


# ---- what stands still: the sky and its moons, the arch, the dunes

# the great moon's bands: rows below its top, half their width, and how deep
BANDS = [(5.2, 0.4, 0.25), (8.4, 1.2, 0.5), (12.4, 0.5, 0.34), (16.4, 1.6, 0.5), (20.6, 0.4, 0.4)]


def great_moon(f, pl):
    """Pale peach, with soft level bands and a little shade at its right edge."""
    cx, cy, r = pl.great
    ok.air(f, cx, cy, r, '#FFC0A0', 0.42, 5.0)
    for y in range(N):
        for x in range(N):
            u, v = (x - cx) / r, (y - cy) / r
            part = r + 0.5 - math.hypot(x - cx, y - cy)
            if part <= 0:
                continue
            row = y - cy + r + 2.0 * u * u + 0.7 * math.sin(u * 4 + 1)      # the bands bend a little round the ball
            c = ok.stops_colour([(0, '#FFF2D8'), (6, '#FFE2C0'), (14, '#FFCCA8'), (24, '#F8AC94')], y - cy + r)
            for at, half, deep in BANDS:
                c = mix(c, '#E88484', round(deep * max(0.0, min(1.0, half + 0.5 - abs(row - at))) * 12) / 12)
            for a, b, w, h in ((-8, 8, 3.4, 2.0), (-3.2, 10.6, 1.5, 1.0), (8, 17, 2.6, 1.7)):     # craters, flat as the ball turns away
                e = math.hypot((x - cx - a * r / 20) / w, (y - cy + r - b) / h)
                if e < 1.35:
                    c = mix(c, '#D0747C' if e < 1 else '#FFF6E0', 0.5 if e < 1 else 0.6 * (y - cy + r > b))
            c = mix(c, '#8C4484', 0.8 * ease((u * 0.95 - v * 0.12 - 0.22) / 0.85))
            glaze(f, (x, y), c, min(1.0, part))


def small_moons(f, pl):
    mx, my, r = pl.mint
    ok.air(f, mx, my, r, '#70D8C0', 0.4, 3.0)
    for q, (lon, lat, day, part) in ok.ball(mx, my, r, sun=(-0.7, 0.35, 0.55)).items():
        glaze(f, q, mix('#2C7C8C', '#C8FFE0', 0.15 + 0.85 * day), part)
    for a, b, s in ((-2, -2, 2), (1, 1, 2), (-1, 3, 1), (2, -3, 1)) if r > 5 else ((-2, -1, 2), (1, 2, 1), (1, -2, 1)):
        for x, y in ok.disc(math.floor(mx) + a, math.floor(my) + b, s):
            glaze(f, (x, y), '#3C9C98', 0.6)
    cx, cy, r = pl.coral
    ok.air(f, cx, cy, r, '#FF6C60', 0.55, 3.0)
    ok.soft_disc(f, cx, cy, r, '#FF7460', 1.0, 1.0)
    ok.soft_disc(f, cx - 0.5, cy + 0.2, r - 1.0, '#FFD0B0', 1.0, 1.0)


def arch(f, pl):
    """Worn rock in level beds. The great moon behind it lights the inside of the opening."""
    outer = set(ok.polygon([p for p in ok.curve(pl.outer, 8)]))
    hole = set(ok.polygon([p for p in ok.curve(pl.inner, 8)]))
    rock = outer - hole
    for x, y in rock:
        bed = noise(0, math.floor(y + 0.12 * x + 1.4 * noise(x // 5, 1, 4)) // 2, 11)
        s = 2.3 + 1.7 * bed
        near = min((math.hypot(x - a, y - b) for a in range(x - 4, x + 5) for b in range(y - 4, y + 5) if (a, b) in hole), default=9)
        lip = 0.45 + 0.55 * ease((y - min(b for _, b in hole)) / 14) + 0.5 * (noise(x // 2, y // 3, 9) - 0.5)
        s += 5.0 * lip if near <= 1 else 2.2 * lip if near <= 2.3 else 0
        if (x, y - 1) not in outer:
            s += 2.2
        elif (x + 1, y) not in outer or (x + 2, y) not in outer:
            s -= 1.2
        f[(x, y)] = ot('ot_three_rock', round(max(0.6, min(9.4, s)) * 2) / 2)


def dunes(f, pl):
    far, hill = pl.far, pl.hill
    for x in range(N):
        a, b = along(far, x), along(hill, x)
        for y in range(N):
            if y >= a - 0.5:
                t = (y - a) / 8
                f[(x, y)] = mix('#E8A49C' if y - a < 0.5 else '#A85C88', '#6A3478', ease(t))
    arch(f, pl)
    for x in range(N):
        b = along(hill, x)
        for y in range(N):
            d = y - b
            if d < -0.5:
                continue
            side = along(pl.knife, y) - x           # over 0: the side that faces the great moon
            if side > 0:
                s = 6.1 - 0.17 * d - 0.035 * side
                if side < 1:
                    s = 9.2 - 0.2 * d
                elif d < 0.5:
                    s = 8.6
                elif noise((x + 2 * y) // 7, y, 5) > 0.7:
                    s += 0.5
                c = ot('ot_three_sand', round(s * 2) / 2)
            else:
                s = 4.6 - 0.12 * d + 0.03 * side
                c = ot('ot_three_shade', round((7.4 if d < 0.5 else s) * 2) / 2)
            f[(x, y)] = c


def track_dune(f):
    """The low rise the rover rolls over."""
    for x in range(N):
        a = along(TRACK, x + 0.0)
        for y in range(N):
            d = y - a + 1
            if d >= -0.5:
                f[(x, y)] = ot('ot_three_sand', (6.0 + 1.8 * noise(x // 4, 3, 2)) if d < 0.5 else 4.7 - 0.3 * d)


def near_dune(f, pl):
    """The dune in front, with its crest in the light and long ripples down its side."""
    for x in range(N):
        a = along(pl.near, x)
        slope = along(pl.near, x + 1) - a
        for y in range(N):
            d = y - a
            if d < -0.5:
                continue
            if d < 0.5:
                s = 9.2 if slope > 0.1 else 7.6
            elif d < 1.5:
                s = 6.2 if slope > 0.1 else 4.8
            else:
                s = 4.2 - 0.2 * d
                if math.sin((d + 0.16 * x) * 1.55) > 0.72:
                    s += 0.9
            f[(x, y)] = ot('ot_three_sand' if d < 5 or slope > 0 else 'ot_three_sand', round(max(1.0, s) * 2) / 2)


@functools.lru_cache(maxsize=None)
def backdrop(art):
    pl = PLACES[art]
    f = ok.ground(pl.sky)
    for x, y in f:            # dusk hangs a little lower on the left, without lines behind the clock
        if y > 26:
            f[(x, y)] = ok.stops_colour(pl.sky, y + 1.2 * math.sin(x / 11))
    moons = (pl.great, pl.mint, pl.coral)
    ok.stars(f, 13 if art else 8, seed=8, box=(0, 0, 63, 28), apart=6, colours=('#FFF4E4', '#D8D0FF', '#B8F0E8'),
             avoid=lambda x, y: any(math.hypot(x - a, y - b) < r + 4 for a, b, r in moons) or (8 <= x <= 55 if not art else y > 5 and x < 50))
    great_moon(f, pl)
    small_moons(f, pl)
    dunes(f, pl)
    track_dune(f)
    return f


# ---- the plants: (style, its foot, the column its stem reaches its head at and the head's top row, the
# frame its breath starts at, which way it curls)

PLANTS = [('spiral', 63, 52, 63, 33, 8, 1), ('bell', 55, 53, 55, 42, 30, 1),
          ('spiral', 3, 56, 4, 44, 26, 1), ('bell', 8, 57, 8, 48, 14, 1)]
SPROUTS = [(58, 53, 2, 30), (53, 55, 2, 8), (12, 58, 2, 26), (5, 56, 3, 14), (0, 55, 2, 14)]     # foot, how tall, breath's start


def breath(k, start):
    return 0.5 - 0.5 * math.cos(2 * math.pi * (k - start) / FRAMES)


def stalk(f, x0, y0, x1, y1, light):
    """A slender stem that leans in a soft bend."""
    for y in range(math.floor(y1), math.floor(y0) + 1):
        t = (y0 - y) / max(1, y0 - y1)
        x = x0 + (x1 - x0) * t * t
        c = ot('ot_three_plant', 3.2 + 2.0 * t + 1.2 * light)
        ok.lay(f, {(math.floor(x + 0.5), y): c})


SPIRAL = ['..bbbb.', '.b....b', 'a..ll.b', 'a.l.a.b', 'a...a.b', '.aaa..b', '......b']      # a stem that rolls itself up
BELL = ['.bbbb..', 'b...b..', 'b..aab.', 'b..aab.', 'b.aaaab', 'b.alllb']       # one that bows, with a bell on it

def small_plant(f, plant, k):
    style, x0, y0, x1, y1, start, way = plant
    v = round(breath(k, start) * 12) / 12
    ramp = 'ot_three_lime' if style == 'spiral' else 'ot_three_plant'
    rows = SPIRAL if style == 'spiral' else BELL
    stem = 6 if style == 'spiral' else 0            # the column of the sprite the stem runs into
    if way < 0:
        rows, stem = [row[::-1] for row in rows], len(rows[0]) - 1 - stem
    stalk(f, x0, y0, x1, y1 + 6, v)
    tones = {'a': ot(ramp, 5.8 + 2.6 * v), 'b': ot(ramp, 4.4 + 2.2 * v), 'l': ot('ot_three_lime', 6.8 + 2.6 * v)}
    ok.lay(f, ok.sprite(rows, tones, x1 - stem, y1))


# the great bud's five held poses, its foot in the middle of the last row
BUDS = [
    ['...b...', '..bab..', '..bab..', '..bab..', '..bbc..', '...c...'],
    ['..b.b..', '..bab..', '.bbabb.', '.bbabb.', '..bbc..', '...c...'],
    ['.b.l.b.', '.bblbb.', '.abbbb.', '.abbbc.', '..bbc..', '...c...'],
    ['b..l..b', 'ablllbb', '.abLbb.', '.abbbc.', '..abc..', '...c...'],
    ['a.lLl.a', 'ablLLba', 'aablbba', '.aabbb.', '..abc..', '...c...'],
]


def main_plant(f, pl, k):
    v = round(bloom(k) * 12) / 12
    x0, y0, x1, y1 = pl.main
    stalk(f, x0, y0, x1, y1, v)
    for i in range(1, 4):         # a leaf low on the stem
        ok.lay(f, {(x0 + i, 48 + (3 - i) // 2): ot('ot_three_plant', 3.4 + 1.2 * v + 0.5 * i)})
    pose = min(4, int(v * 4.6))
    tones = {'a': ot('ot_three_plant', 4.6 + 4.6 * v), 'b': ot('ot_three_plant', 3.6 + 3.2 * v), 'c': ot('ot_three_plant', 2.8 + 1.6 * v),
             'l': ot('ot_three_lime', 5.0 + 3.2 * v), 'L': ot('ot_three_lime', 5.6 + 4.2 * v)}
    ok.lay(f, ok.sprite(BUDS[pose], tones, x1 - 3, y1 - 5))


def pool(f, cx, cy, rx, ry, colour, share, haze=0.0, where=None):
    """A soft round pool of light."""
    for y in range(max(0, math.floor(cy - ry)), min(N, math.ceil(cy + ry) + 1)):
        for x in range(max(0, math.floor(cx - rx)), min(N, math.ceil(cx + rx) + 1)):
            d = math.hypot((x - cx) / rx, (y - cy) / ry)
            if d < 1 and (where is None or where(x, y)):
                shine(f, (x, y), colour, share * (1 - d) ** 1.2, haze)


def plant_light(f, pl, k):
    """What the plants lend the sand round their feet: it takes their colour, as dim red sand has none to give."""
    rows = near_rows(pl.art)
    lights = [(p[1], p[2] + 1, 8.0, 6.0, 0.16 + 0.34 * breath(k, p[5])) for p in PLANTS]
    lights.append((pl.main[0] - 1, pl.main[1] + 1, 15.0, 8.0, 0.14 + 0.66 * bloom(k)))
    for x in range(N):
        for y in range(math.floor(rows[x]), N):
            if y < rows[x] - 0.5:
                continue
            v = sum(s * max(0.0, 1 - math.hypot((x - a) / w, (y - b) / h)) for a, b, w, h, s in lights)
            if v > 0.02:
                light = sum(w * c for w, c in zip((0.3, 0.59, 0.11), ok.rgb(f[(x, y)])))
                glaze(f, (x, y), ot('ot_three_plant', min(9.5, 1.6 + light / 23)), min(0.85, v * 1.3))


@functools.lru_cache(maxsize=None)
def near_rows(art):
    return [along(PLACES[art].near, x) for x in range(N)]


# the spores: (column's start, first frame, how far each drifts sideways); each climbs a row a frame. They fan
# out from columns side by side, so that no two ever light the same pixel.
SPORES = [(45, 28, -5), (46, 24, -3), (47, 33, -2), (48, 26, -1), (49, 36, 1), (50, 29, 2), (51, 25, 4), (52, 31, 6)]


def spores(f, pl, k):
    for x, first, lean in SPORES:
        u = k - first
        if 0 <= u < 11:
            t = u / 10
            y = pl.main[3] - 5 - u
            if not pl.art and y < 29:
                continue
            q = (math.floor(x + lean * t + 0.5), y)
            glaze(f, q, '#E8FFA0', 0.95 * (1 - t) ** 0.6 if pl.art else 0.95 * max(0.0, 1 - u / 8) ** 0.6)


# ---- the rover. Its left column is x 0 and the ground under its wheels row 0.

BODY = {
    -11: '...hhhhhhhh.......',
    -10: '..hwwwwwwwwwh.....',
    -9:  '.hwwgGwwwwwwwh....',
    -8:  '.wwwggwwwwwwwwh...',
    -7:  'oOOOOOOOOOOOOOOo..',
    -6:  'oooooooooooooooo..',
    -5:  '.ssssssssssssss...',
}
WHEEL = ['.tTT.', 'tTTTt', 'tTTtt', 'ttttd', '.ddd.']
HEADS = {       # its left column is x 10 and its lowest row -13
    'ahead': ['..oooo..', '.hhhhhh.', 'hkkhkkkh', 'wkgwkGgk', 'wwwwkggk', '.ww.kkk.'],
    'up':    ['....ooo.', '..ohhkkk', '.hhhkGgk', 'hkkwkggk', 'wkgwwkkk', '.wwwww..'],
    'down':  ['.ooo....', '.hhhoo..', 'hkkhhhh.', 'wkgwkkkh', 'wwwkGggk', '.wwkgggk', '....kkk.'],
    'back':  ['..oooo..', '.hhhhhh.', 'hkkkhkkh', 'kGgkwkgw', 'kggkwwww', '.kkk.ww.'],
}
COL = {'h': '#FFF8EC', 'w': '#E0D0E4', 's': '#6C4C84', 'o': '#E8622C', 'O': '#FF9A4C', 'k': '#1C1440', 'g': '#2C9CB4', 'G': '#D0FFF4',
       't': '#46356E', 'T': '#5E4A88', 'd': '#2C1E50', 'n': '#A08CB8'}
# on the move a dark gap every 6 px would blink: the gaps turn to wine-red sand, as bright as the tyres and only redder
ROLLING = {'t': '#50407A', 'T': '#5A4782', 'd': '#46366E'}


def head_pose(k):
    return held(k, [(0, 'ahead'), (STOP + 1, 'up'), (22, 'down'), (GO, 'ahead')])


def rover(f, k):
    x0 = rover_x(k)
    if x0 is None:
        return
    moving = k < STOP or k > GO
    px = {}

    def put(i, j, c):
        if c != '.':
            px[(i, j)] = COL.get(c, c)
    for i in (3, 9, 15):                        # the far wheels, dark, behind the gaps
        for j in range(-5, 0):
            for a in range(3):
                put(i + a, j, '#281C4A' if not moving else '#8A3058' if j > -5 else '#50407A')
    for j, row in BODY.items():
        for i, c in enumerate(row):
            put(i, j, c)
    roll = (x0 // 3) % 2
    for n, i in enumerate((0, 6, 12)):
        for j, row in enumerate(WHEEL):
            for a, c in enumerate(row):
                put(i + a, j - 4, ROLLING.get(c, c) if moving else c)
        if not moving:
            put(i + 2, -2, 'n')
        else:
            put(i + 1 + 2 * roll, -2, '#46366E')
    for j in (-13, -12, -11):                   # the neck
        put(12, j, '#B8A4CC')
        put(13, j, '#7C649C')
    for i, j in ((2, -11), (2, -12), (1, -13), (1, -14)):     # the antenna leans back; its tip is a bead
        put(i, j, '#B8A4CC')
    put(0, -15, '#FFB060')
    put(1, -15, '#FFB060')
    rows = HEADS[head_pose(k)]
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            put(10 + i, j - 13 - len(HEADS['ahead']) + 1, c)
    v = lamp(k)
    for i, j in ((16, -7), (17, -7), (16, -6), (17, -6)):
        put(i, j, mix('#C86C3C', '#FFF4B8' if i == 17 else '#FFD070', v))
    for (i, j), c in sorted(px.items()):
        x = x0 + i
        if 0 <= x < N:
            lift = along(TRACK, x0 + 2) + (along(TRACK, x0 + 15) - along(TRACK, x0 + 2)) * (i - 2) / 13
            y = math.floor(lift + 0.5) + j
            if 0 <= y < N:
                f[(x, y)] = c


def lamplight(f, pl, k):
    """A low, warm, soft pool on the sand before the rover, which sweeps as it comes."""
    if k < 2 or k > 45:
        return
    x0 = rover_x(k)
    x0 = -12 if x0 is None else x0
    v = lamp(k) * ease((k - 1) / 4) * (1 - ease((k - 38) / 8))
    cx = x0 + 25
    cy = along(TRACK, min(63, max(0, cx))) + 0.5
    for x in range(max(0, cx - 13), min(N, cx + 14)):
        for y in range(math.floor(along(TRACK, x)) - 1, N):
            d = math.hypot((x - cx) / 13, (y - cy) / 7)
            if d < 1:
                glaze(f, (x, y), '#FFB868', 0.75 * v * (1 - d) ** 1.1)


# ---- the native: round and fluffy, with long ears that shine. Its left column is x 0, its feet row 0.

NATIVE = {
    'sit':   ['.Ee...eE.', 'Ee.e.e.eE', 'e..hhh..e', 'e.hhfff.e', '.hkffkff.', '.hkffkff.', '.ffffffv.', '..fvvvv..'],
    'touch': ['......eE.', '.....e.eE', 'eeeehhf.e', 'E.hhfff.e', '.hhkffkf.', '.hfkffkf.', '.ffffffv.', '..fvvvv..'],
    'hop':   ['......ee.', '...EEEe..', '..Ehhh...', '..hhfff..', '.hfffffv.', '.ffffffv.', '..fvvvv..'],
}
# (from frame, pose, left column, feet row): it hides behind the stalks, whose dune covers its lower half
PLACE = [(0, None, 0, 0), (18, 'sit', 49, 56), (19, 'sit', 49, 53), (22, 'sit', 49, 56), (23, None, 0, 0),
         (24, 'sit', 46, 57), (25, 'sit', 43, 58), (TOUCH, 'touch', 41, 59),
         (32, 'sit', 42, 59), (33, 'hop', 46, 54), (34, 'hop', 49, 52), (35, 'hop', 54, 51), (36, 'hop', 57, 55), (37, None, 0, 0)]


def native(f, k, before):
    """Paint it behind the near dune (before False) or in front of it."""
    pose, x0, y0 = held(k, [(p[0], p[1:]) for p in PLACE])
    out = 24 <= k < 35
    if pose is None or out != before:
        return
    v = warmth(k)
    tones = {'f': mix('#A884EC', '#C4A0FF', v), 'h': mix('#CDB4FF', '#E8D0FF', v), 'v': '#7450B8', 'k': '#1C1040',
             'e': ot('ot_three_lime', 6.4 + 2.8 * v), 'E': ot('ot_three_lime', 5.0 + 2.6 * v)}
    rows = NATIVE[pose]
    ok.lay(f, ok.sprite(rows, tones, x0, y0 - len(rows) + 1))


def frame(k, art):
    pl = PLACES[art]
    f = dict(backdrop(art))
    lamplight(f, pl, k)
    native(f, k, False)
    for p in PLANTS[:2]:             # the rover comes in behind the left-hand plants and leaves in front of the others
        small_plant(f, p, k)
    main_plant(f, pl, k)
    rover(f, k)
    near_dune(f, pl)
    plant_light(f, pl, k)
    for p in PLANTS[2:]:
        small_plant(f, p, k)
    for x, y, tall, start in SPROUTS:
        for i in range(tall):
            f[(x, y - 1 - i)] = ot('ot_three_plant', 3.6) if i < tall - 1 else ot('ot_three_lime', 5.0 + 3.0 * round(breath(k, start) * 12) / 12)
    native(f, k, True)
    v = warmth(k)
    if v > 0:
        pool(f, 43, 52, 11, 10, '#FFE0A0', 0.45 * v, 0.35)
    spores(f, pl, k)
    return f


if __name__ == '__main__':
    problems, code = ok.build(SLUG, frame, META, ground='dark', n=FRAMES, speed_ms=SPEED)
    for version in ('face', 'art'):
        ok.key_frames(SLUG, (0, 8, 16, 21, 25, 30, 36, 42), version)
        ok.every_frame(SLUG, version)
    ok.panel_view(SLUG, (0, 8, 16, 21, 25, 30, 36, 42))
    ok.finish(problems, code)
