"""french-quarter-rain: French Quarter Rain, the first design of the Louisiana series.

The picture. A morning shower in a street of the French Quarter of our own, seen from across it at head height. A row
of Creole townhouses in warm pastel stucco runs across the panel, lilac, peach, ochre, mint and rose, two and three
storeys of unlike height, each with tall French doors behind louvred shutters (green or blue, most closed, some half
open, two with warm light inside, never side by side at one height). Deep cast-iron balconies run along the upper
storeys: a dark rail over a band of lace, the floor's edge and small curly brackets, with Boston ferns hanging in
baskets under them and bougainvillea spilling over one rail. A gas lantern glows on a wall. Under a plain striped
awning on the mint house a trumpeter stands on the wet pavement. The street is wet and dark and holds the fronts, the
doors and the lantern as soft vertical streaks. Above the roofs, grey-lilac rain clouds break over a pale gold
morning sky. No signs, names, lettering, emblems or flags.

Something alive. The trumpeter, a small modern figure in a plum shirt and jeans, raises his horn and plays a phrase,
bell level and bell up by turns, then rests it upright against his shoulder. A passer-by in a gold raincoat, blue
trousers and pale rubber boots walks across the near side of the street, holding a purple umbrella. A grey tabby cat
sits on a doorstep, watching, and flicks its tail as the walker passes. Drops gather and fall from the balconies'
edges, the fern baskets, the gutters and the awning; rings spread on the street; a few soft streaks of rain.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): every mover changes on two
frames of three and holds on the third. Frame 0: the shower easing, the trumpeter lifting his horn. He plays; the rain
thins to drips only; the walker comes in on the left; the sun breaks through the clouds and warms the wet street and
the fronts to gold, then softens; the cat flicks its tail as the walker passes; the trumpeter takes his horn from his
lips and rests while the walker leaves on the right; a soft shower comes back, and frame 0 finds it easing again.

How it is drawn. The fronts are flat, painted in ramp steps (stucco, shutters, iron, glass) with a warmth field from
the lantern and the lit doors added to each surface's step, as in `old_montreal_snow.py`; the iron lace is laid over
them part-transparent, so the doors show through it. The sun is one envelope (`sun_level`) that tints every sunlit
surface toward gold and lays a gold sheen in streaks on the street, on the beat. The street mirrors what stands above
the kerb, smeared down each column into streaks and mixed 60% toward deep blue, with a pale line along the kerb.
Figures are hand-drawn sprites at whole pixels. Drops, streaks and rings are laid last, each only where the street
itself does not change within three frames (`film`), so nothing relights within 0.6 s.

The face. The clock and the date sit on the still sky. Between x 10 and 54 the houses are two storeys, their
cornices at row 29; the three- and four-storey houses stand in the side columns. Nothing changes at x 10-54 above
row 28: no rain falls there and the sun's warmth fades out beside it.

The la_ ramps begin the Louisiana series' light and are meant for its next designs: la_sky (rain-grey lilac to pale
morning gold), la_gold (sunlight on wet things), la_dusk, la_cypress, la_river, la_carnival_purple,
la_carnival_green, la_carnival_gold, la_iron, la_wet, la_window and la_lamp. The la_fq_ ramps are this picture's own
(stucco colours, shutters, fern, bougainvillea, flagstones, dark glass).
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'french-quarter-rain'
FRAMES, SPEED = 48, 200
META = {"title": "French Quarter Rain", "category": "creative",
        "description": "A morning shower drips from iron-lace balconies and hanging ferns on pastel townhouses in the "
                       "French Quarter while a trumpeter plays under an awning. #neworleans #rain #pixelart"}
TEXT = pk.TEXT

# ---- the Louisiana series' light (shared), and this picture's own materials (la_fq_)

pk.register_ramps({
    # the sky: rain-grey lilac overhead, through rose-cream, to pale morning gold at the horizon
    'la_sky': pk.make_ramp(['#6E6890', '#948CB0', '#BCAEC4', '#E4C8BC', '#F8DCA8', '#FFF0CC']),
    # sunlight on wet things: amber shade to a pale gold glare
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    # the evening: deep violet, plum, rose, apricot
    'la_dusk': pk.make_ramp(['#160F36', '#2E1C5A', '#58307A', '#8E4A88', '#C86C88', '#F09A80', '#FFC88C']),
    # cypress and live-oak green, from the deep shade to sunlit moss
    'la_cypress': pk.make_ramp(['#0C1A1A', '#183226', '#2C4C30', '#4E6C38', '#869A4C', '#C4C47C']),
    # the river and bayou water, brown: deep shade, silt, the sunlit surface
    'la_river': pk.make_ramp(['#1E1418', '#3A2620', '#5E4030', '#8A6444', '#B8905E', '#E2C48C']),
    # carnival's colours: purple, green and gold
    'la_carnival_purple': pk.make_ramp(['#1E0C34', '#3C1460', '#62228E', '#8A44B4', '#B880D8', '#E4C4F0']),
    'la_carnival_green': pk.make_ramp(['#082418', '#0E4426', '#1A6A34', '#3A9444', '#7CC064', '#C8E8A0']),
    'la_carnival_gold': pk.make_ramp(['#3C2010', '#7A4818', '#BC7E1E', '#E8B430', '#FFDC6A', '#FFF4C0']),
    # wrought and cast iron: near black with a blue-green cast, its edge catching the light
    'la_iron': pk.make_ramp(['#08080E', '#10141C', '#1A2028', '#283038', '#3E4648', '#5C6260']),
    # a wet street: deep blue-violet, slate, the sheen
    'la_wet': pk.make_ramp(['#0E0C24', '#1A1838', '#2A2850', '#3E3C66', '#5E5A84', '#8E88A8']),
    # a lit window or door: deep rose when dim, amber, a pale gold core
    'la_window': pk.make_ramp(['#4A1E3E', '#93364A', '#D8683E', '#FFA848', '#FFD478', '#FFF4C4']),
    # a gas lamp: what its warmth tints toward, and its flame
    'la_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
    # this picture's stucco: violet shade to the lit face of each colour
    'la_fq_lilac': pk.make_ramp(['#2E2448', '#5A4878', '#8C78A8', '#B8A4CC', '#DCCCE4', '#F6ECF2']),
    'la_fq_peach': pk.make_ramp(['#3E2238', '#7A4450', '#C07A6C', '#EAA88A', '#FFCCAA', '#FFEAD4']),
    'la_fq_ochre': pk.make_ramp(['#3C2430', '#7A4A3A', '#B8823E', '#E0AE56', '#F6D088', '#FFF0C4']),
    'la_fq_mint': pk.make_ramp(['#1C2C40', '#30585E', '#58927E', '#88BEA0', '#B8DEC0', '#E6F6E2']),
    'la_fq_rose': pk.make_ramp(['#3A1C38', '#743654', '#B45E74', '#DC8C94', '#F6B8B4', '#FFE2D8']),
    # louvred shutters: bottle green and deep blue
    'la_fq_green': pk.make_ramp(['#0A1C1C', '#123628', '#1E5236', '#2E6E44', '#4C8C56', '#80B078']),
    'la_fq_blue': pk.make_ramp(['#0C1430', '#16264E', '#223C70', '#33568E', '#5476AA', '#8AA2C8']),
    # a fern: deep shade to a bright frond tip
    'la_fq_fern': pk.make_ramp(['#0C2018', '#164020', '#286428', '#468C30', '#7CB444', '#BEDC7C']),
    # bougainvillea
    'la_fq_bloom': pk.make_ramp(['#3C0C2C', '#741840', '#B02A64', '#E04C8C', '#FF86B4', '#FFC4DA']),
    # wet flagstones and the kerb: violet shade to a pale sheen
    'la_fq_flag': pk.make_ramp(['#1A1630', '#2E2A48', '#48425E', '#6A6278', '#948A9A', '#C4B8BC']),
    # dark glass and the room behind an open door
    'la_fq_glass': pk.make_ramp(['#0A0C1E', '#121834', '#1C2648', '#2C3A60', '#46567C', '#70809C']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


STEPS = beat(FRAMES - 1) + 1    # 32 beat steps a loop

# ---- layout, per version (True: the art version, False: the face)

FOOTS = {True: 50, False: 53}   # each front's last row; two rows of pavement, the kerb, then the street
FOOT, KERB = FOOTS[True], FOOTS[True] + 3


def use(art):
    """Set the rows of the version being drawn."""
    global FOOT, KERB
    FOOT = FOOTS[art]
    KERB = FOOT + 3


# Each front: x0, x1 inclusive, its stucco ramp and base step, its shutters' ramp, and its storeys from the ground up:
# (height, doors, balcony). Doors: 'C' closed shutters, 'H' half open (one leaf back, dark glass), 'L' lit (shutters
# open, warm light inside), 'O' an open dark doorway. Lit doors never stand behind a balcony's rail.
FRONTS = {
    True: [
        dict(x0=-2, x1=11, wall='la_fq_lilac', tone=5.3, sh='la_fq_blue', roof='right',
             storeys=[(13, 'CL', False), (12, 'HC', True), (11, 'CC', True)]),
        dict(x0=12, x1=27, wall='la_fq_peach', tone=5.5, sh='la_fq_green', parapet=True,
             storeys=[(14, 'COC', False), (13, 'CHC', True)], ferns=[15, 24]),
        dict(x0=28, x1=36, wall='la_fq_ochre', tone=5.5, sh='la_fq_green',
             storeys=[(13, 'C', False), (12, 'H', True), (10, 'L', False)]),
        dict(x0=37, x1=52, wall='la_fq_mint', tone=5.6, sh='la_fq_blue', awning=True, bloom=(37, 47),
             storeys=[(13, 'CC', False), (13, 'CHC', True)]),
        dict(x0=53, x1=65, wall='la_fq_rose', tone=5.4, sh='la_fq_green', roof='left',
             storeys=[(13, 'HC', False), (12, 'CC', True), (10, 'HC', True)], ferns=[57]),
    ],
    False: [
        dict(x0=-2, x1=9, wall='la_fq_lilac', tone=5.3, sh='la_fq_blue', roof='right',
             storeys=[(13, 'C', False), (10, 'C', True), (9, 'L', False), (8, 'C', False)]),
        dict(x0=10, x1=25, wall='la_fq_peach', tone=5.5, sh='la_fq_green',
             storeys=[(13, 'COC', False), (10, 'CHC', True)], ferns=[13, 22]),
        dict(x0=26, x1=33, wall='la_fq_ochre', tone=5.5, sh='la_fq_green',
             storeys=[(13, 'C', False), (10, 'L', False)]),
        dict(x0=34, x1=54, wall='la_fq_mint', tone=5.6, sh='la_fq_blue', awning=True, bloom=(45, 54),
             storeys=[(13, 'CC', False), (10, 'CHCC', True)]),
        dict(x0=55, x1=66, wall='la_fq_rose', tone=5.4, sh='la_fq_green', roof='left',
             storeys=[(13, 'HC', False), (10, 'CC', True), (9, 'HC', False), (8, 'C', True)], ferns=[60]),
    ],
}
LAMP = {True: (25, 40), False: (24, 44)}          # the gas lantern's glass: left column, top row
TRUMPETER_X = {True: 43, False: 42}


def storey_rows(f):
    """Each storey's (top, bottom) rows, from the ground up, and the front's top row (its cornice's lip)."""
    out = []
    b = FOOT
    for h, _, _ in f['storeys']:
        out.append((b - h + 1, b))
        b -= h
    return out, b - 1


def doors_of(f, j):
    """The openings of storey j: [(x, w, kind)], spaced evenly across the front."""
    doors = f['storeys'][j][1]
    w_all = f['x1'] - f['x0'] + 1
    gap = (w_all - 4 * len(doors)) / len(doors)
    x = f['x0'] + gap / 2
    out = []
    for c in doors:
        out.append((int(round(x)), 4, c))
        x += 4 + gap
    return out


# ---- the canvas: ramp steps (so warmth can be added later), fixed colours, and part-transparent overlays

class Canvas:
    def __init__(self):
        self.ramp = np.full((N, N), '', dtype=object)
        self.step = np.zeros((N, N))
        self.fixed = {}
        self.over = {}                    # {(x, y): (ramp, step, alpha)}: iron lace over what is behind it
        self.warm_k = np.ones((N, N))     # how strongly the lamps' warmth lifts each pixel
        self.sun_k = np.zeros((N, N))     # how strongly the sun tints each pixel
        self.emit = {}                    # light sources, for the street's reflection: {(x, y): strength}

    def put(self, x, y, r, s, warm=1.0, sun=1.0):
        if 0 <= x < N and 0 <= y < N:
            self.ramp[y, x] = r
            self.step[y, x] = s
            self.warm_k[y, x] = warm
            self.sun_k[y, x] = sun
            self.fixed.pop((x, y), None)
            self.over.pop((x, y), None)

    def lay(self, x, y, r, s, a):
        if 0 <= x < N and 0 <= y < N:
            self.over[(x, y)] = (r, s, a)

    def fix(self, x, y, c, sun=0.0):
        if 0 <= x < N and 0 <= y < N:
            self.fixed[(x, y)] = col(c) if isinstance(c, str) else np.array(c, float)
            self.sun_k[y, x] = sun


def paint_door(cv, f, x, top, w, h, kind, lit_spots):
    """A tall French door: an arched fanlight over a level frame bar, then its louvred shutters (or the open door),
    a lit moulding round it and the reveal's shade on the right."""
    sh, wall, t = f['sh'], f['wall'], f['tone']
    for y in range(top, top + h):
        row = y - top
        for i in range(w):
            xx = x + i
            if row == 0 and h >= 8:
                # the fanlight: glass in an arch holding the pale sky, its corners stucco
                if i in (0, w - 1):
                    cv.put(xx, y, wall, t + 0.2)
                elif kind == 'L':
                    cv.put(xx, y, 'la_window', 8.6, warm=0, sun=0)
                    cv.emit[(xx, y)] = 0.8
                else:
                    cv.put(xx, y, 'la_sky', 4.4 + (0.6 if i == 1 else 0), warm=0.4, sun=0.8)
                continue
            if row == 1 and h >= 8:
                cv.put(xx, y, wall, t + 0.9)             # the level frame bar under the fanlight
                continue
            r = row - 2 if h >= 8 else row
            if kind == 'C':
                # closed louvred shutters: level slats in two tones, two leaves told apart by tone, no upright bar
                s = 3.0 + (0.9 if r % 2 == 0 else 0) + (0.3 if i < w // 2 else -0.3)
                if r == 0:
                    s += 0.6
                cv.put(xx, y, sh, s, warm=0.6)
            elif kind == 'H':
                # one leaf folded back (left), dark glass behind
                if i == 0:
                    cv.put(xx, y, sh, 3.4 + (0.8 if r % 2 == 0 else 0), warm=0.6)
                else:
                    g = 1.3 + (1.0 if r < 2 else 0) + (0.5 if i == 1 else 0)
                    cv.put(xx, y, 'la_fq_glass', g, warm=0.3, sun=0.3)
            elif kind == 'L':
                # shutters open, warm room light
                v = 7.0 + 1.0 * pk.vnoise(xx, y, 1.6, x) + (0.8 if r < 2 else 0) - 0.2 * r - (0.8 if i == w - 1 else 0)
                cv.put(xx, y, 'la_window', v, warm=0, sun=0)
                cv.emit[(xx, y)] = 1.0
            elif kind == 'O':
                # an open doorway: the dark hall
                d = 0.6 + 0.8 * (r / h) + (0.5 if i == w - 1 else 0)
                cv.put(xx, y, 'la_fq_glass', d, warm=0.15, sun=0.15)
    if kind == 'L':
        for y in range(top + (2 if h >= 8 else 0), top + h):     # the open leaves folded back either side
            cv.put(x - 1, y, sh, 3.4 + (0.7 if (y - top) % 2 == 0 else 0), warm=0.6)
            cv.put(x + w, y, sh, 3.2 + (0.7 if (y - top) % 2 == 0 else 0), warm=0.6)
        lit_spots.append((x + w / 2, top + h / 2))
    for xx in range(x - 1, x + w + 1):               # the lintel: a lighter moulding, its shadow over it
        cv.put(xx, top - 1, wall, t + 0.8)
        cv.put(xx, top - 2, wall, t - 0.5)
    for y in range(top, top + h):
        if kind != 'L' or y < top + 2:
            cv.put(x - 1, y, wall, t + 0.5)            # the moulding's lit side
            cv.put(x + w, y, wall, t - 1.4)            # the reveal's shade on the right


def paint_balcony(cv, f, b, x0, x1):
    """A cast-iron balcony along the foot of an upper storey whose bottom row is b: a dark top rail at b - 3, two rows
    of lace laid part-transparent over the doors (scallops offset row by row, never a bar across a bar), the floor's
    edge at b, the shadow under it and small curly brackets below. Rail and floor run a pixel past the front."""
    for x in range(x0 - 1, x1 + 2):
        cv.put(x, b - 3, 'la_iron', 2.6 + (0.7 if x % 3 == 0 else 0), warm=0.6, sun=0.5)
        p = (x - x0) % 4
        if p in (1, 2):
            cv.lay(x, b - 2, 'la_iron', 1.8, 0.6)
        if p in (0, 3):
            cv.lay(x, b - 1, 'la_iron', 1.8, 0.6)
        cv.put(x, b, 'la_iron', 5.0, warm=0.6, sun=0.8)                               # the floor's lit edge
        if 0 <= x < N and cv.ramp[b + 1, x] == f['wall']:
            cv.put(x, b + 1, f['wall'], f['tone'] - 2.0, sun=0.4)                     # its shadow on the wall
    n = max(2, round((x1 - x0) / 7))
    for i in range(n + 1):                         # brackets: a short curl in the shadow's own darker tone
        bx = int(round(x0 + 1 + i * (x1 - x0 - 3) / n))
        if 0 <= bx < N - 1 and cv.ramp[b + 1, bx] == f['wall']:
            cv.put(bx, b + 1, f['wall'], f['tone'] - 3.2, sun=0.3)
        if 0 <= bx < N - 1 and cv.ramp[b + 2, bx + 1] == f['wall']:
            cv.put(bx + 1, b + 2, f['wall'], f['tone'] - 2.4, sun=0.3)


# a Boston fern in its basket, hung close under a balcony: a rounded mass of fronds, lighter on top, ragged below
FERN = ['..dd..',
        '.abba.',
        'abbbba',
        'bcbbcb',
        'c.cb.c',
        '...c..']


def paint_fern(cv, cx, y0, seed):
    for j, row in enumerate(FERN):
        for i, ch in enumerate(row):
            x, y = cx - 2 + i, y0 + j
            if ch == 'a':
                cv.put(x, y, 'la_fq_fern', 4.4 + 0.6 * pk.noise(x, y, seed), sun=1.0)
            elif ch == 'b':
                cv.put(x, y, 'la_fq_fern', 3.0 + 0.8 * pk.noise(x, y, seed + 1), sun=0.9)
            elif ch == 'c':
                cv.put(x, y, 'la_fq_fern', 1.8 + 0.5 * pk.noise(x, y, seed + 2), sun=0.7)
            elif ch == 'd':
                cv.put(x, y, 'la_river', 2.4 + (0.8 if i == 2 else 0), sun=0.6)


def paint_bloom(cv, x0, x1, b):
    """Bougainvillea along a rail (the balcony's bottom row b): uneven mounds over the top rail, sprays of unlike length
    hanging over the lace and below the floor, green leaves among them, gaps between."""
    for x in range(x0, x1 + 1):
        n = pk.vnoise(x, 0, 2.6, 41)
        if n < 0.25:
            continue
        h = 1 + int(2.4 * n)
        for j in range(h):
            leaf = pk.noise(x, j, 44) < 0.3
            cv.put(x, b - 4 - j, 'la_fq_fern' if leaf else 'la_fq_bloom',
                   (2.8 + n) if leaf else (3.2 + 1.6 * n - 0.5 * j), sun=1.0)
        drop = int(5.5 * pk.vnoise(x, 9, 1.4, 47) * n)
        for j in range(drop):
            y = b - 3 + j
            if y == b:
                continue
            leaf = pk.noise(x, y, 45) < 0.25
            cv.put(x, y, 'la_fq_fern' if leaf else 'la_fq_bloom',
                   2.4 if leaf else 2.8 + 1.4 * pk.vnoise(x, y, 1.5, 49), sun=0.9)


def paint_awning(cv, f, top):
    """A plain striped awning over the ground floor: four rows sloping out to a scalloped edge, cream and carnival-
    green stripes 2 px wide, its shadow on the wall below."""
    x0, x1 = f['x0'] + 1, f['x1'] - 1
    for j in range(4):
        y = top + j
        for x in range(x0 - (1 if j >= 2 else 0), x1 + 1 + (1 if j >= 2 else 0)):
            if j == 3 and (x - x0) % 2 == 1:
                continue                                     # the scalloped edge
            if ((x - x0) // 2) % 2:
                cv.put(x, y, 'la_carnival_green', 2.4 + 0.5 * j, sun=0.9)
            else:
                cv.put(x, y, 'la_fq_ochre', 7.4 + 0.5 * j, sun=0.9)
    for x in range(x0, x1 + 1):
        if cv.ramp[top + 4, x] == f['wall']:
            cv.put(x, top + 4, f['wall'], f['tone'] - 2.0, sun=0.3)


def paint_front(cv, f, art, lit_spots, drips):
    rows, top = storey_rows(f)
    x0, x1, wall, t = f['x0'], f['x1'], f['wall'], f['tone']
    for y in range(top, FOOT + 1):
        for x in range(x0, x1 + 1):
            s = t + 0.45 * (pk.vnoise(x, y, 3.0, x0 + 11) - 0.5)
            s -= 0.7 * smoothstep((y - (FOOT - 3)) / 3)        # the wet splash zone at the foot
            if x == x1:
                s -= 1.2                                          # the shaded return where one front meets the next
            elif x == x0:
                s += 0.4
            cv.put(x, y, wall, s)
    # the cornice: a lit lip over a shadowed band of dentils
    for x in range(x0 - 1, x1 + 2):
        cv.put(x, top, wall, t + 1.3)
        cv.put(x, top + 1, wall, t - 1.0 - (0.8 if x % 2 else 0))
    if f.get('parapet'):
        mid = (x0 + x1) // 2
        for x in range(mid - 4, mid + 5):
            cv.put(x, top - 1, wall, t + 0.6 - (1.0 if x == mid + 4 else 0))
            cv.put(x, top - 2, wall, t + 1.3)
    if f.get('roof'):
        # a low hipped roof of wet slate behind the cornice, a brick chimney at one end
        for j in range(1, 4):
            for x in range(x0 + j, x1 - j + 1):
                cv.put(x, top - j, 'la_wet', 3.4 + 0.5 * j + (0.5 if (x + j) % 3 == 0 else 0), warm=0.3, sun=0.9)
        cx = x1 - 4 if f['roof'] == 'right' else x0 + 3
        for y in range(top - 6, top - 1):
            cv.put(cx, y, 'la_fq_peach', 2.6, sun=0.9)
            cv.put(cx + 1, y, 'la_fq_peach', 1.9, sun=0.7)
        cv.put(cx, top - 6, 'la_fq_flag', 4.0, sun=0.9)
        cv.put(cx + 1, top - 6, 'la_fq_flag', 3.4, sun=0.8)
    drips.append(('gutter', x0 + 3, top + 2))
    for j, (h, doors, balcony) in enumerate(f['storeys']):
        st, sb = rows[j]
        if j > 0:
            for x in range(x0, x1 + 1):
                cv.put(x, sb, wall, t + 0.9)               # a string course at each floor line
        for (dx, w, kind) in doors_of(f, j):
            dh = h - 4 if j == 0 else h - 3
            dtop = sb - dh + 1 if j == 0 else sb - dh
            paint_door(cv, f, dx, dtop, w, dh, kind, lit_spots)
            if kind == 'O':
                f['_door'] = (dx, dtop, w, dh)
        if balcony:
            paint_balcony(cv, f, sb, x0, x1)
            for x in range(x0 + 2 + 3 * j, x1, 7):
                drips.append(('rail', x, sb + 1))
    for x in range(x0, x1 + 1):
        cv.put(x, FOOT, wall, t - 1.8)                     # the base course
    if len(f['storeys']) > 1 and f['storeys'][1][2]:
        b1 = rows[1][1]
        if f.get('bloom'):
            paint_bloom(cv, f['bloom'][0], f['bloom'][1], b1)
        for fx in f.get('ferns', []):
            paint_fern(cv, fx, b1 + 1, fx)
            drips.append(('fern', fx + 1, b1 + 6))
    if f.get('awning'):
        paint_awning(cv, f, rows[0][0] - 1)
        for x in range(f['x0'] + 2, f['x1'] - 1, 5):
            drips.append(('awning', x, rows[0][0] + 3))


def paint_lamp(cv, art):
    """A gas lantern on a short bracket from the wall: a dark cap, two rows of bright glass and a dark foot, the
    bracket on its left at the cap's height."""
    lx, ly = LAMP[art]
    for dx in (0, 1):
        cv.put(lx + dx, ly - 1, 'la_iron', 2.6, warm=0.4, sun=0.3)
        cv.put(lx + dx, ly + 2, 'la_iron', 2.0, warm=0.4, sun=0.2)
    cv.put(lx - 1, ly - 1, 'la_iron', 2.0, warm=0.4, sun=0.2)
    cv.put(lx + 1, ly - 2, 'la_iron', 2.2, warm=0.4, sun=0.2)
    for dy, (a, b) in enumerate((('#FFF2C8', '#FFD27A'), ('#FFD07A', '#F8A850'))):
        cv.fix(lx, ly + dy, a)
        cv.fix(lx + 1, ly + dy, b)
        cv.emit[(lx, ly + dy)] = 1.4
        cv.emit[(lx + 1, ly + dy)] = 1.4


def paint_pavement(cv):
    for y in range(FOOT + 1, KERB):
        course = y - FOOT
        off = int(5 * pk.noise(course, 2, 61))
        for x in range(N):
            joint = (x + off) % 7 == 0
            s = 2.8 + 0.5 * pk.vnoise(x, y * 2, 4.0, 62) - (0.6 if joint else 0) + 0.4 * course
            cv.put(x, y, 'la_fq_flag', s, warm=1.0, sun=0.8)
    for x in range(N):
        cv.put(x, KERB, 'la_fq_flag', 4.7 + 0.3 * pk.vnoise(x, 0, 3.0, 63), warm=0.8, sun=1.0)   # the kerb's lit edge
    for y in range(KERB + 1, N):
        for x in range(N):
            cv.put(x, y, 'la_wet', 1.7 + 0.4 * pk.vnoise(x, y * 3, 5.0, 64), warm=0.4, sun=0.0)


def warmth(art, lit_spots):
    """How many ramp steps each pixel is lifted by the lantern and the lit doors."""
    W = np.zeros((N, N))
    yy, xx = np.mgrid[0:N, 0:N] + 0.5
    lx, ly = LAMP[art]
    d = np.hypot(xx - lx - 1, (yy - ly - 1.5) * 1.1)
    W += 2.0 / (1 + (d / 3.0) ** 2)
    d2 = np.hypot((xx - lx - 1) / 2.6, (yy - FOOT - 1.5))
    W += 1.6 * np.exp(-(d2 / 2.2) ** 2) * (yy > FOOT)
    for (cx, cy) in lit_spots:
        d = np.hypot(xx - cx, (yy - cy) * 0.9)
        W += 1.0 / (1 + (d / 2.6) ** 2)
        d2 = np.hypot((xx - cx) / 2.0, yy - FOOT - 1.5)
        W += 1.1 * np.exp(-(d2 / 2.0) ** 2) * (yy > FOOT)
    return W


def compose(cv, W):
    im = np.zeros((N, N, 3))
    for r in set(cv.ramp.flat) - {''}:
        m = cv.ramp == r
        table = np.array([rgb(c) for c in pk.paint_kit.RAMPS[r]], float)
        st = np.clip(cv.step + W * cv.warm_k, 0, len(table) - 1.0)[m]
        i = np.minimum(len(table) - 2, np.floor(st).astype(int))
        t = (st - i)[:, None]
        im[m] = table[i] * (1 - t) + table[i + 1] * t
    for (x, y), (r, s, a) in cv.over.items():
        im[y, x] = im[y, x] + (ramp(r, s + 0.6 * W[y, x]) - im[y, x]) * a
    for (x, y), c in cv.fixed.items():
        im[y, x] = c
    return im


# ---- the sky: rain clouds breaking over pale gold

CLOUDS = {
    # banks of rain cloud: (centre x, centre y, half-width, half-height) of the billows that make each
    True: [(-2, 3, 12, 5), (10, 1, 10, 4), (30, 2, 12, 4), (44, 6, 11, 4), (56, 3, 12, 5), (66, 8, 9, 4),
           (36, -2, 14, 4), (4, 9, 7, 3)],
    False: [(-2, 2, 12, 6), (8, -1, 10, 3), (58, -1, 10, 3), (66, 4, 10, 6), (32, -4, 16, 4)],
}
SUN_AT = {True: (24, 11), False: (3, 16)}       # the break in the clouds where the sun shows through


def cloud_at(art, x, y):
    """How much of a cloud bank covers (x, y): a smooth maximum of its billows, its edge broken by soft noise."""
    v = 0.0
    for (cx, cy, rx, ry) in CLOUDS[art]:
        d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
        v = max(v, math.exp(-d))
    v += 0.25 * (pk.vnoise(x, y * 1.8, 3.0, 5) - 0.5)
    return smoothstep((v - 0.32) / 0.22)


def sky_image(art, sun):
    im = np.zeros((N, N, 3))
    gx, gy = SUN_AT[art]
    for y in range(N):
        for x in range(N):
            base = 2.4 + 5.0 * smoothstep((y - 2) / 26.0)
            c = cloud_at(art, x, y)
            rim = max(0.0, c - 0.5 * cloud_at(art, x, y + 1.2) - 0.5 * cloud_at(art, x, y + 2.4))   # its lit lower edge
            step = base - 2.0 * c
            if not art and 14 <= x <= 49 and 2 <= y <= 26:
                step = max(step, 2.6)                             # light enough behind the clock and the date
            v = ramp('la_sky', step)
            d = math.hypot(x - gx, (y - gy) * 1.3)
            near = max(0.0, 1 - d / 22)
            v = v + (ramp('la_gold', 7.0) - v) * min(1.0, rim * (0.35 + 0.6 * near))
            g = (0.25 + 0.6 * sun) * max(0.0, 1 - d / 14) ** 1.6 * (1 - 0.5 * c)
            v = v + (ramp('la_gold', 7.8) - v) * g
            im[y, x] = v
    return im


# ---- the story's timing (in beat steps s = 0..31)

def sun_level(s):
    """The sun's break: up from step 9, full 14-18, eased off by 25."""
    return pk.hold(s, STEPS, (9, 14), (18, 25))


def rain_level(s):
    """The shower: easing at step 0, drips only by 8, back softly from 22."""
    return 1.0 - pk.hold(s, STEPS, (0, 8), (22, 31))


_STATIC = {}


def static(art):
    use(art)
    if art in _STATIC:
        return _STATIC[art]
    cv = Canvas()
    lit, drips = [], []
    for f in FRONTS[art]:
        paint_front(cv, f, art, lit, drips)
    paint_lamp(cv, art)
    paint_pavement(cv)
    _STATIC[art] = (cv, lit, drips, warmth(art, lit), sky_image(art, 0.0), sky_image(art, 1.0))
    return _STATIC[art]


# ---- figures

# the trumpeter, facing right: a body 2 px wide, the arms (s, a lighter maroon than the shirt) before it. The near arm is
# five pixels from shoulder to hand in every pose, with its elbow low; the far one lies behind it on the horn, or hangs
# to mid-thigh at rest. The horn is at his mouth or, between phrases, held upright against the shoulder: never level
# or pointing out below the chest.
TRUMP_POSES = {
    'rest': ['...WW.',
             'HH.G..',
             'HF.G..',
             'SS.g..',
             'sS.F..',
             'sSss..',
             'sJ....',
             'FJ....',
             'JJ....',
             'KK....'],
    'lift': ['....WW',
             'HH..GW',
             'HF.G..',
             'SSg...',
             'SS.F..',
             'SSss..',
             'JJ....',
             'JJ....',
             'JJ....',
             'KK....'],
    'level': ['HH...W',
              'HFGgGW',
              'SSsF.W',
              'SS.s..',
              'SSs...',
              'JJ....',
              'JJ....',
              'JJ....',
              'KK....'],
    'up': ['....WW',
           '....GW',
           'HH.G..',
           'HFgF..',
           'SS.s..',
           'SSs...',
           'SS....',
           'JJ....',
           'JJ....',
           'JJ....',
           'KK....'],
}
TRUMP_COL = {'H': '#1A1216', 'F': '#9A6446', 'S': '#7A3458', 's': '#A2536B', 'J': '#2C3660', 'K': '#121018',
             'G': '#F6C64C', 'g': '#B8822C', 'W': '#FFF2B4'}
# his phrase: a pose a beat step
TRUMP_STORY = (['lift', 'level', 'level', 'up', 'up', 'level', 'up', 'up', 'up', 'level', 'level', 'up', 'level',
                'up', 'up', 'up', 'level', 'level', 'lift'] + ['rest'] * 13)


def lay_sprite(im, rows, colmap, x0, y_foot, alpha=1.0):
    h = len(rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in colmap:
                x, y = x0 + i, y_foot - h + 1 + j
                if 0 <= x < N and 0 <= y < N:
                    im[y, x] = im[y, x] + (col(colmap[ch]) - im[y, x]) * alpha


def lay_trumpeter(im, s, art):
    lay_sprite(im, TRUMP_POSES[TRUMP_STORY[s]], TRUMP_COL, TRUMPETER_X[art], KERB - 1)


# the cat, a grey tabby sitting on the doorstep, seen from the front with no eyes drawn (two dark eyes on a small pale
# face read as a skull): two ears with a gap, a round head, a pear-shaped body, the tail along the step; on two poses
# the tail flicks up beside it
CAT_POSES = {
    0: ['e..e.',
        'hhhh.',
        'shhs.',
        'bccb.',
        'bbbbt'],
    1: ['e..e.',
        'hhhh.',
        'shhst',
        'bccbt',
        'bbbb.'],
}
CAT_COL = {'e': '#9A8A82', 'h': '#B4A498', 'm': '#D6CABE', 'b': '#9A8C80', 's': '#6E625C', 't': '#7E7068',
           'c': '#DCD0C2'}
CAT_STORY = {9: 1, 10: 1, 12: 1, 13: 1}


def lay_cat(im, s, art):
    f = [f for f in FRONTS[art] if '_door' in f][0]
    dx, dtop, w, dh = f['_door']
    lay_sprite(im, CAT_POSES[CAT_STORY.get(s, 0)], CAT_COL, dx, FOOT)


# the walker in a gold raincoat, one hand (F, column 4) on the stick (t) of a purple umbrella, facing right, in blue
# trousers and pale rubber boots, both lighter than the wet street, over a dark shadow on the panel's last row. L and
# B are the near leg and its boot, l and w the far one's. Four poses, 3 px apart: a long step, then the passing pose,
# for each leg in turn. The boot that lands at columns 4-5 stands at columns 1-2 in the next pose, so it stays where
# it is on the street; each leg is three pixels from hip to sole in every pose.
WALK_BODY = ['..uuu..',
             '.uUUUu.',
             'uUUUUUu',
             'u...t.u',
             '..HHt..',
             '..HFt..',
             '..CCF..',
             '..cCc..']
WALK_LEGS = [
    ['..lL...',
     'wl..L..',
     '....BB.'],
    ['..Lll..',
     '..L.w..',
     '.BB....'],
    ['..Ll...',
     'BL..l..',
     '....ww.'],
    ['..lLL..',
     '..l.B..',
     '.ww....'],
]
WALK_COL = {'u': '#B880D8', 'U': '#7A38A8', 't': '#B4A4B8', 'H': '#3A2420', 'F': '#C89070', 'C': '#E8B430',
            'c': '#BC7E1E', 'L': '#6C7FA1', 'l': '#4B608C', 'B': '#D8E2EE', 'w': '#C0CBD9'}
WALK_START, WALK_PACE = 3, 3
WALK_FOOT = N - 1


def walker_x(s):
    return -8 + WALK_PACE * (s - WALK_START)


def lay_walker(im, s):
    if s < WALK_START:
        return
    x = walker_x(s)
    if x > N:
        return
    for i in range(7):                          # the shadow the walker stands in, softer at its ends
        if 0 <= x + i < N:
            im[WALK_FOOT, x + i] += (col('#121832') - im[WALK_FOOT, x + i]) * (0.6 if 1 <= i <= 5 else 0.3)
    lay_sprite(im, WALK_BODY + WALK_LEGS[s % 4], WALK_COL, x, WALK_FOOT)


# ---- light

def gold_of(c):
    """What a colour turns to in the sun's warm light."""
    return np.clip(c * np.array([1.12, 1.03, 0.84]) + np.array([20, 10, -2]), 0, 255)


def streak_at(x):
    """How strongly column x of the street holds its reflection: soft uneven streaks."""
    return 0.5 + 0.5 * pk.vnoise(x * 2.2, 0, 2.0, 71)


def street_reflection(im):
    """The wet street mirrors what stands above the kerb, smeared down each column into soft streaks, mixed 60% toward
    deep blue, with a pale line along the kerb's foot. The pavement holds a fainter mirror of the fronts' feet."""
    deep = col('#2E2C5C')
    src = im.copy()
    for y in range(KERB + 1, N):
        j = y - KERB
        for x in range(N):
            sy = FOOT - (j - 1) * 1.3
            acc, wsum = np.zeros(3), 0.0
            for dy in (-2, -1, 0, 1, 2):
                yy = int(round(sy + dy))
                if 0 <= yy <= FOOT:
                    w = 1.0 - abs(dy) * 0.2
                    acc += src[yy, x] * w
                    wsum += w
            r = acc / max(wsum, 1e-6) * 0.5 + deep * 0.5
            ripple = 0.85 + 0.15 * math.cos(2 * math.pi * (y / 3.3 + 0.4 * pk.noise(x, 0, 72)))
            strength = (0.92 - 0.03 * j) * streak_at(x) * ripple
            im[y, x] = im[y, x] + (r - im[y, x]) * strength
    for y in (FOOT + 1, FOOT + 2):
        for x in range(N):
            r = src[2 * FOOT + 1 - y, x] * 0.5 + deep * 0.5
            im[y, x] = im[y, x] + (r - im[y, x]) * 0.25
    for y in range(KERB + 1, N):                  # the pale sky's sheen on the wet surface, strongest by the kerb
        j = y - KERB
        for x in range(N):
            a = 0.22 * (1 - j / 12.0) * smoothstep((pk.vnoise(x * 1.6, y * 0.4, 3.0, 73) - 0.3) / 0.4)
            im[y, x] = im[y, x] + (col('#B8B0D0') - im[y, x]) * max(0.0, a)
    for x in range(N):
        im[KERB + 1, x] = im[KERB + 1, x] * 0.65 + col('#9C98C0') * 0.35


def light_reflection(im, cv):
    """The lantern and the lit doors as warm streaks on the wet street, longer than they are, broken by the ripples."""
    tops = {}
    for (x, y), s in cv.emit.items():
        tops[x] = max(tops.get(x, 0.0), s)
    for x, s in tops.items():
        for yy in range(KERB + 1, N):
            j = yy - KERB
            a = 0.55 * s * (0.6 + 0.4 * streak_at(x)) * (1 - j / 13.0) * (0.75 + 0.25 * math.cos(2 * math.pi * yy / 3.3))
            if a > 0.02:
                im[yy, x] = im[yy, x] + (col('#FFC070') - im[yy, x]) * min(0.75, a)


def street_frame(k, art):
    """A frame of the street without the drops and the rain."""
    cv, lit, drips, W, sky0, sky1 = static(art)
    s = beat(k)
    sun = sun_level(s)
    im = compose(cv, W)
    sky_px = (cv.ramp == '') & np.array([[(x, y) not in cv.fixed for x in range(N)] for y in range(N)])
    sky = sky0 + (sky1 - sky0) * (sun if art else 0.0)
    im[sky_px] = sky[sky_px]
    if sun > 0:                                     # the sun's warmth on sunlit surfaces
        k_map = cv.sun_k * sun * 0.6
        if not art:
            yy, xx = np.mgrid[0:N, 0:N]
            inside = (xx >= 10) & (xx <= 54) & (yy <= 27)
            side = np.clip(np.maximum(10 - xx, xx - 54) / 4.0, 0, 1)
            k_map = np.where(inside, 0.0, np.where(yy <= 27, k_map * side, k_map))
        im = im + (gold_of(im) - im) * k_map[..., None]
    lay_cat(im, s, art)
    lay_trumpeter(im, s, art)
    street_reflection(im)
    light_reflection(im, cv)
    if sun > 0:                                     # the sun's sheen on the wet street, in streaks
        for y in range(KERB + 1, N):
            for x in range(N):
                p = smoothstep((pk.vnoise(x * 2.0, y * 0.5, 4.0, 81) - 0.3) / 0.4)
                warm = ramp('la_gold', 6.0 + 1.6 * p) * 0.75 + col('#F0909C') * 0.25     # gold with rose, never khaki
                im[y, x] = im[y, x] + (warm - im[y, x]) * sun * (0.06 + 0.42 * p)
    lay_walker(im, s)
    return im


# ---- drops, rings and rain: laid last, each only where the street itself does not change within three frames

def drip_events(art):
    """Every drop of the loop: (x, the row it gathers at, the row it lands on, the step it gathers)."""
    _, _, drips, _, _, _ = static(art)
    rnd = random.Random(17 if art else 23)
    out = []
    for (kind, x, y) in drips:
        if not 0 <= x < N or (not art and 10 <= x <= 54 and y <= 29):
            continue
        land = FOOT + 2
        period = rnd.choice((12, 14, 16, 18))
        ph = rnd.randrange(period)
        for s0 in range(ph, STEPS, period):
            if s0 + (land - y) // 3 + 2 < STEPS or True:
                out.append((x, y, land, s0))
    return out


def lay_drops(im, s, art, ok):
    """A drop gathers at its source for a step, then falls 3 px a step, a short splash where it lands."""
    for (x, y0, land, s0) in drip_events(art):
        age = (s - s0) % STEPS
        if age == 0:
            pts = [(x, y0, 0.5)]
        else:
            yy = y0 + 3 * age - 1
            if yy >= land + 3:
                continue
            if yy >= land:
                pts = [(x - 1, land, 0.35), (x + 1, land, 0.35)] if yy - land < 3 else []
            else:
                pts = [(x, yy, 0.8), (x, yy - 1, 0.35)]
        for (px, py, a) in pts:
            if 0 <= px < N and 0 <= py < N and ok(px, py):
                im[py, px] = im[py, px] + (col('#E6F0FF') - im[py, px]) * a


def ring_events():
    rnd = random.Random(31)
    return [(rnd.uniform(3, 60), rnd.uniform(KERB + 3, N - 2), s0, rnd.random()) for s0 in range(STEPS)]


def lay_rings(im, s, ok):
    """Rings on the wet street where drops of the shower land: they spread over three steps and fade."""
    for (cx, cy, s0, r0) in ring_events():
        age = (s - s0) % STEPS
        if age >= 3 or r0 > rain_level(s0) * 0.9 + 0.05:
            continue
        r = 0.6 + 1.2 * age
        a = (0.4, 0.28, 0.14)[age]
        pts = set()
        for ang in range(0, 360, 10):
            pts.add((int(round(cx + r * math.cos(math.radians(ang)))),
                     int(round(cy + 0.4 * r * math.sin(math.radians(ang))))))
        for (px, py) in pts:
            if KERB + 2 <= py < N and 0 <= px < N and ok(px, py):
                im[py, px] = im[py, px] + (col('#B4B0D8') - im[py, px]) * a


def streaks():
    rnd = random.Random(53)
    return [(rnd.uniform(-4, 72), rnd.uniform(0, 1), rnd.uniform(0, 1)) for _ in range(16)]


def lay_rain(im, s, art, ok):
    """Soft, sparse streaks of rain: 4 px long, leaning a little; how many fall follows rain_level."""
    lv = rain_level(s)
    for (x0, ph, thresh) in streaks():
        if thresh > lv:
            continue
        y = int(round(((s / 11 + ph) % 1.0) * (N + 10) - 5))
        for j in range(4):
            yy = y - j
            xx = int(round(x0 - 0.25 * yy))
            if 0 <= xx < N and 0 <= yy < N and ok(xx, yy) and (art or not (10 <= xx <= 54 and yy <= 29)):
                im[yy, xx] = im[yy, xx] + (col('#D0D6F0') - im[yy, xx]) * (0.34 - 0.06 * j)


_FILM = {}


def film(art):
    """The loop: the street's frames, then drops, rings and rain over them. Each is left out where the street itself
    changes within three frames, so it never adds a turn to a pixel that is already turning."""
    if art in _FILM:
        return _FILM[art]
    static(art)
    base = np.stack([street_frame(k, art) for k in range(FRAMES)])
    lum = base @ np.array([0.299, 0.587, 0.114])
    moving = np.abs(np.roll(lum, -1, axis=0) - lum) > 3
    busy = np.zeros_like(moving, dtype=bool)
    for d in range(-3, 4):
        busy |= np.roll(moving, d, axis=0)
    # a step's frames share one mask, so whatever is laid holds through the beat's third frame
    step_busy = {}
    for k in range(FRAMES):
        step_busy[beat(k)] = step_busy.get(beat(k), np.zeros((N, N), bool)) | busy[k]
    out = []
    for k in range(FRAMES):
        im = base[k].copy()
        s = beat(k)

        def ok(x, y, s=s):
            return not step_busy[s][y, x]
        lay_rings(im, s, ok)
        lay_drops(im, s, art, ok)
        lay_rain(im, s, art, ok)
        out.append(np.clip(im, 0, 255))
    out = np.stack(out)
    held = calm_blinks(out)
    print('art' if art else 'face', 'held:', len(held), 'px')
    _FILM[art] = out
    return out


def calm_blinks(film):
    """Hold the few pixels whose light peaks again within 0.6 s: through the dip between two such peaks the pixel
    keeps the first peak's colour, so it changes once instead of twice (as in old_montreal_snow.py)."""
    L = pk.lightness(film)
    held = set()
    for y, x in zip(*np.nonzero(np.ptp(L, axis=0) >= 8)):
        for _ in range(12):
            pairs = []
            for seq in [L[:, y, x]] + [np.round(L[:, y, x] / q) * q for q in (3, 6, 10)]:
                i0 = int(np.argmin(seq))
                peaks = sorted((i0 + s) % FRAMES for s in pk._peaks(seq, 6.0))
                if len(peaks) >= 2:
                    pairs += [(a, b) for a, b in zip(peaks, peaks[1:] + [peaks[0] + FRAMES]) if b - a < 3]
            if not pairs:
                break
            a, b = pairs[0]
            for k in range(a + 1, b + 1):
                film[k % FRAMES, y, x] = film[a % FRAMES, y, x]
            L[:, y, x] = pk.lightness(film[:, y:y + 1, x:x + 1])[:, 0, 0]
            held.add((int(x), int(y)))
    return held


# ---- the approved picture's colours

# The colours the picture had when it was approved, each as whole.fraction (RRGGBB.rrggbb, the fraction in 256ths). The
# kit fits a palette at every build, so a figure in new colours would shift sky and light by a level; with these the
# scenery keeps the approved colours to the last pixel, and a figure drawn again takes the nearest of them.
PALETTE = """
131720.076389 DB8A92.003151 5F9881.851FD5 243F73.DBBB3B 7A38A8.000000 FEF1B4.E5F059 A0CDAF.97B60E E8B430.000000
A9566B.602A77 B880D8.000000 205637.E72587 8C78A6.A0ADF3 59526A.AF2A33 EBBF6E.7E381D BF8A42.E93D3C DBC1BB.EFF997
27284E.D9087D F3B897.45A1A2 78434E.7035BF BCACC0.7D3AE0 9B867D.B6383D C77382.A28047 222830.19B6C2 777096.77CF72
AC2960.870CC9 DAA651.489844 996343.83F755 82B89B.D2D352 806A60.8AD5F1 468329.A06F33 463845.5C300B A18CB8.38CD28
4A4058.125385 17412D.779C63 DD7A76.F46AA3 F6C64C.000000 F19A89.5F0241 B6A4A1.24644F CA6569.973D5D 1E3564.DF75BA
151B36.032E3B D7E1ED.EDFD9E C59472.39BE1F A0C994.16627A 905457.279EF7 BC7E1E.000000 E59C9E.AE7B96 F8D796.457125
C3B0D1.FF9BA1 8DC1A2.401801 538977.074CA2 D9957C.6F0FBA A6869D.F42F42 5B454C.E7EE1A 6E9F76.CC5047 327029.2BB6F0
353359.B3D4D1 B4D69F.76619F 685860.E9B9E9 BC7669.BA9511 3A2420.000000 CDB088.AF7E04 86B484.C64DD4 ECAB8B.1037BF
425951.66C7B1 CAAEB3.9CBB26 314568.1DB3E4 75AC91.A7728D AC97C1.15D081 F0D4B0.287A86 D9943C.FFF2EB ED9D72.6F6E2A
C6B3C0.45DB13 F6B480.301670 B55E73.6FFE8C 1E6A30.A58FE4 F8C563.7D48AA FCD77D.5A6FC5 D03762.B65C3D 0F132A.BFBCBA
FEAD4E.C5B75A 967860.D0CFB9 1B2E5A.34984B 60607F.AD458B 2C5C32.E8961D E3B35C.FF5E89 9A2356.152451 91788B.142C47
937FAC.BE7940 5B402B.A7A441 F8BE88.E7C2F3 D27D60.22FB4C 215725.C7E722 2B2D2C.E48193 142A24.EA0C70 B57E3D.4BA86C
B694A7.D18997 DF9197.B7ECE8 353A51.E2CC23 7B3857.E2BA51 37324A.0D8145 BFCBD8.9E71ED BD5D63.391771 14572C.FC1193
BB316B.1753C1 74592F.F42ABF E6CAB9.34C13E F0C779.6D3EF0 224827.CF683B 29477C.B48519 1B4B32.912329 6F6272.5A13FC
2B3B5D.B45E73 B3A4B8.8C0D6E BCA9CE.A528B3 2A1A30.000000 474D62.C4D030 E6857F.8EDE25 EBAA47.7F77F3 A78E83.F40BD4
513628.460BA6 403853.EFF458 BD687A.8B504F AA9690.7CE2DD D17F8A.F68D80 22293F.34C0FB C19FB0.E1E7C4 1A1C1F.9B78BB
68A088.C9EE74 659570.E5D484 937A71.63C820 5B5278.A199DE BAA28D.4622AC BF2E57.9E5ED1 844749.9F5A9A 964B63.E72F47
D0BBBD.583AA6 75618E.5232F8 C7806E.59609E E7E2E4.4D7D6E E3CBA4.7A6FF4 29633D.46ADC8 203020.302ED4 FAC4A1.69D2BA
655030.B6A7F1 735F57.59DE71 B8822C.000000 AA99A8.34C30A C69045.9EB73B 5F4F5E.CCBEB3 283450.4BFE1A A15A50.D9F5F5
94C08D.E9D082 968893.3345CD EFB190.2F0DCB 8D5B3A.BF126B 806B98.3C77FB 3A792A.D08D6A 847C96.058DDB 6C7EA0.6FEFB2
2F6222.DC765D 95C6A7.74A324 17203B.39A23D E38D68.09CBF5 5D3B3C.07967E F5D087.EA3577 645351.5DC0A6 2C2D45.EAD217
EF9283.1716C3 194420.E1C439 D7CCD6.D33FDF 534B53.4A7D20 FAE0A5.298451 255D3B.5BA84D D4BDB0.F295B4 2E2D53.5EDCE1
417152.444D4D 9F816F.FD492D E3A084.C28E1F 27512D.4F862E 364D71.FD6C22 124D28.32E4CF 635A6F.458F8E FCE798.90FC16
D29E4D.618B4A 4B414B.EFDDF4 E1C5B0.6902A9 79A87C.1E4007 D5B2BB.FCABB2 171C24.600967 17602F.CEBCFE 3B3E5B.A19762
BDADB5.259104 CE8874.4F6D52 A9CF98.481C6C 53435A.D2E398 B4A0C8.CD7F5C 505F49.BFCBC5 43425F.7DF96F AF2951.E8998C
A2255A.24DA82 897369.DC1CE9 ABCEBE.54D29B 564F5D.4D28F3 F1B750.30EA44 4B5F8B.7A9EB7 6D4742.35BD5D 648678.2D85C2
F7CE6F.73566D AB9DB6.4F757F 525570.2EFA2E 344B42.3D329C A2526A.0F88BB 637499.61BF06 736164.BA83A6 568E7B.8EB926
E0AE55.910EA6 7F707A.AAF94A 203869.AD889B A196B4.539400 775642.2848CA 6D6987.3CAA45 F3C05B.A8A488 CC8B3B.B78B81
121731.5A9887 FFB759.00AB40 F2A391.E08D2E FBDF8A.6FC14B B37066.E00D2D A5703C.E79545 E6928D.F20BDB 326536.73BB32
256027.FE9536 58786D.009E53 B18E72.149BB1 9E7E98.D1D9AE E7B965.DD7EC1 D26E6F.A8A8A8 452D23.568062 504967.13EF94
"""


def fitted(film):
    """The film in the approved colours, each pixel in the nearest one."""
    parts = [[bytes.fromhex(h) for h in c.split('.')] for c in PALETTE.split()]
    pal = np.array([[a + b / 256 for a, b in zip(*p)] for p in parts])
    cols, at = np.unique(film.round().astype(int).reshape(-1, 3), axis=0, return_inverse=True)
    near = pal[np.argmin(((cols[:, None] - pal[None]) ** 2).sum(-1), axis=1)].round()
    return near[at.reshape(-1)].reshape(film.shape)


def paint(v):
    frames = fitted(film(v.art))
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in frames], 'quarter')


def look(keys=(0, 6, 12, 18, 24, 30, 36, 42)):
    """A quick review without building: the listed frames of both versions at 8x, and at 1x and 2x."""
    from PIL import Image
    d = os.path.join(pk.DESIGNS, SLUG)
    os.makedirs(d, exist_ok=True)
    for art in (False, True):
        fr = film(art)
        name = 'art' if art else 'face'
        im = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        for i, k in enumerate(keys):
            im.paste(Image.fromarray(fr[k].round().astype('uint8')).resize((512, 512), 0), (i % 4 * 516, i // 4 * 516))
        im.save(os.path.join(d, f'look-{name}.png'))
        im = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(keys):
            f = Image.fromarray(fr[k].round().astype('uint8'))
            im.paste(f, (8 + i * 136, 8))
            im.paste(f.resize((128, 128), 0), (8 + i * 136, 80))
        im.save(os.path.join(d, f'look-panel-{name}.png'))


if __name__ == '__main__':
    if '--look' in sys.argv:
        look()
        sys.exit(0)
    sky = static(False)[4]
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': [(y, hexc(sky[y, 32])) for y in range(0, 28, 3)]})
    pk.finish(problems, code)
