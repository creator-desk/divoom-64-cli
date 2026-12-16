"""Black Smokers: tall mineral chimneys pouring dark hot water on the Pacific sea floor, red-plumed tube worms and pale crabs around them, a small research submersible's lamps. Below the Surface series.

The picture: a vent field on the crest of the East Pacific Rise, about 9 to 10 degrees north and 2,500 m down. Craggy chimneys of brown, ochre, sulphur and black mineral stand at unlike heights, and dark hot water billows out of them and leans with a slow current. Giant tube worms (Riftia pachyptila) crowd the warm water at their feet with two pale vent crabs, a clump of mussels and an eelpout nosing at their plumes. No sunlight reaches this depth: the light is the submersible's.

Scale. The chimneys and the submersible stand about 20 m from us, at 2.7 pixels to the metre in the art (hull 7 m, 19 px; the tallest chimney 37 px above its foot, about 14 m; the others 7 to 9 m) and 2 to the metre on the face (14 px; 11 m). The small thicket at their foot is at 6 pixels to the metre (tubes up to 1.7 m). The ledge in front is 2 m from us, at 26 to the metre: the crabs 35 and 30 cm across their legs, the eelpout 60 cm, and the upper part only of each near worm. A near tube is 2 px wide, 8 cm, about twice its true width, so that it can have a lit and a shaded side.

The story, one a loop: the second lamp drifts over the near worms, and each draws its red plume in as the light comes; it rests, then goes back, and they come out again behind it, more slowly. Meanwhile a crab sidles along its ledge and back, the submersible sinks a pixel and rises, and the plumes climb without a break.

The motion: every billow of a plume moves exactly four places up its path in a loop, and there are four drawings of a billow, so the last pose runs into the first. Billows start close together and spread as they swell.

The face: the same field smaller, with the plumes in the side columns and below row 28; nothing moves, and no light changes, at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'black-smokers'
FRAMES, SPEED = 48, 200
META = {"title": "Black Smokers", "category": "nature",
        "description": "Tall mineral chimneys pour dark hot water on the Pacific sea floor, with red-plumed tube worms and pale crabs around them, in the lamps of a small research submersible. #ocean #deepsea #pixelart"}
# the series' light pair, for deep and dark water: a clock in ice white and a date in living-light cyan
TEXT_LIGHT = ('#F2FCFF', '#86F2E6')
SAFE_LIGHT = {
    'uw_column': 3.9, 'uw_surface': None, 'uw_shallow': 0.6, 'uw_open': 3.8, 'uw_teal': 3.6, 'uw_indigo': 6.3, 'uw_abyss': 8.6, 'uw_shaft': 0.9, 'uw_ice': 2.2, 'uw_sand': 0.9,
    'uw_deep_sand': 4.9, 'uw_rock': 3.6, 'uw_basalt': 6.4, 'uw_mineral': 4.5, 'uw_rust': 4.7, 'uw_coral_pink': 2.4, 'uw_coral_orange': 2.6, 'uw_coral_violet': 3.5, 'uw_coral_gold': 1.9,
    'uw_sponge_red': 3.9, 'uw_soft_coral': 2.5, 'uw_seagrass': 2.4, 'uw_root': 4.2, 'uw_jelly': None, 'uw_ring': 0.5, 'uw_silver': 2.2, 'uw_gold_fish': 1.6, 'uw_skin_grey': 3.2,
    'uw_whale_shark': 3.8, 'uw_white': None, 'uw_black': 6.6, 'uw_glow_cyan': 3.3, 'uw_glow_violet': 4.3, 'uw_glow_amber': 3.6, 'uw_lamp': 3.2, 'uw_red_lamp': 5.2, 'uw_skin': 3.2, 'uw_suit':
    5.5, 'uw_fin_orange': 1.8, 'uw_fin_yellow': 1.0, 'uw_fin_coral': 2.4}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # ---- water
    # the whole water column, top to bottom of the series: ink indigo (0-1), indigo (2), deep teal blue (3-4), clear blue (5-6), sunlit blue (7-8), shine (9-10)
    'uw_column': pk.make_ramp(['#0A0C3A', '#152C80', '#0E66A8', '#1E98DA', '#62C4F6', '#DCF8FF']),
    # the surface seen from below: clear blue (0-2), bright aqua (3-5), pale (6-8), sun white (9-10)
    'uw_surface': pk.make_ramp(['#2488CC', '#4CB6EC', '#8CDCFA', '#CCF4FC', '#FFFFF0']),
    # shallow water over pale sand: deep turquoise (0-2), turquoise (3-5), aqua (6-8), sunlit (9-10)
    'uw_shallow': pk.make_ramp(['#0A5A96', '#1490B8', '#34C2CC', '#86E6DC', '#E8FFF0']),
    # clear open ocean, pure blue: navy (0-1), cobalt (2-4), blue (5-6), light blue (7-8), pale (9-10)
    'uw_open': pk.make_ramp(['#081450', '#0E3690', '#1C64C8', '#4298EC', '#92CCFA', '#E4F6FF']),
    # teal middle water, blue rather than green: ink teal (0-1), deep teal (2-4), teal (5-6), pale teal (7-10)
    'uw_teal': pk.make_ramp(['#06203E', '#0A4468', '#107494', '#34A6BC', '#86D4DA', '#E0F8F4']),
    # deep indigo: ink (0-1), indigo (2-5), violet blue (6-7), lilac blue (8-10)
    'uw_indigo': pk.make_ramp(['#070824', '#10144C', '#1E2A7C', '#3C50AE', '#7C92D8', '#CCDAF8']),
    # near-black water of the deep, never empty: blue black (0-2), midnight (3-5), dim blue (6-8), haze round a lamp (9-10)
    'uw_abyss': pk.make_ramp(['#03040F', '#080C26', '#0E1A40', '#18305E', '#2C5282', '#5C8CB0']),
    # a sun shaft laid on any dark water: teal blue (0-2), blue (3-4), pale aqua (5-7), cream (8-10)
    'uw_shaft': pk.make_ramp(['#0E4C86', '#2484BE', '#62BCE2', '#B0E6EE', '#F2FCE4', '#FFFFF4']),
    # sunlight through sea ice: night blue (0-1), ice blue (2-4), glowing aqua (5-7), white (8-10)
    'uw_ice': pk.make_ramp(['#0C2460', '#1C5CA4', '#3E9CD2', '#84D2EC', '#CCF2F8', '#FFFFF8']),
    # ---- the bottom
    # pale sand under water: blue violet shade (0-2), blue grey (3-4), soft sand (5-7), sunlit and bent light on it (8-10)
    'uw_sand': pk.make_ramp(['#284880', '#5484A8', '#94B4B8', '#D2D2B4', '#F4EACA', '#FFFBE8']),
    # sand far down: ink (0-1), slate blue (2-5), dun (6-8), lamplit (9-10)
    'uw_deep_sand': pk.make_ramp(['#0A1030', '#1C2C58', '#3A5076', '#6C7C8C', '#A8A494', '#E8D8B0']),
    # reef and wreck rock: indigo (0-2), blue mauve (3-5), warm grey (6-8), sunlit (9-10)
    'uw_rock': pk.make_ramp(['#10184A', '#2E3E72', '#5C6A90', '#94989E', '#CCC4AE', '#F8EED0']),
    # basalt and black mineral: black (0-1), ink blue (2-4), slate (5-7), lamplit edge (8-10)
    'uw_basalt': pk.make_ramp(['#05060F', '#121630', '#28304E', '#4C566E', '#868C94', '#D0C8B4']),
    # mineral crust of a vent: plum black (0-1), brown (2-4), ochre (5-7), pale sulphur (8-10)
    'uw_mineral': pk.make_ramp(['#120E20', '#3A2A38', '#6E4C40', '#A88250', '#DCBC7C', '#FAEEC0']),
    # rusted iron under water: ink (0-1), rust plum (2-3), rust (4-6), orange (7-8), pale (9-10)
    'uw_rust': pk.make_ramp(['#101838', '#3C2C4C', '#7A4448', '#B46C4C', '#E0A46C', '#FAE0B0']),
    # ---- corals, sponges and plants
    'uw_coral_pink': pk.make_ramp(['#3C1A5C', '#8C3480', '#DC5C94', '#FF94A8', '#FFCCC4', '#FFF2E4']),
    'uw_coral_orange': pk.make_ramp(['#3C1C50', '#8E3450', '#DC5C3C', '#FC9248', '#FFC878', '#FFF2C4']),
    'uw_coral_violet': pk.make_ramp(['#1C1A5C', '#48348E', '#7C58C0', '#AC8CE0', '#D8C4F4', '#F8F0FF']),
    'uw_coral_gold': pk.make_ramp(['#34305C', '#74604C', '#B8923C', '#ECC450', '#FFE690', '#FFFBD4']),
    'uw_sponge_red': pk.make_ramp(['#2A1244', '#701C4C', '#BC2C48', '#EC5850', '#FF9C80', '#FFE0C8']),
    'uw_soft_coral': pk.make_ramp(['#341E64', '#743C94', '#BC68B4', '#EC9CCC', '#FFCCE0', '#FFF4F4']),
    # seagrass: deep blue green (0-2), green (3-5), leaf green (6-7), sunlit (8-10)
    'uw_seagrass': pk.make_ramp(['#0A3858', '#12645E', '#2C9458', '#74C05C', '#C0E284', '#F4FCCC']),
    # roots, bark and brown weed: ink plum (0-1), brown (2-5), tan (6-8), pale (9-10)
    'uw_root': pk.make_ramp(['#1C1C40', '#44344A', '#785450', '#AE8260', '#DCB884', '#FAE8BE']),
    # ---- animals
    # milky bell of a moon jelly, laid half clear over the water: blue (0-2), pale blue (3-6), milk (7-8), white (9-10)
    'uw_jelly': pk.make_ramp(['#4C86D0', '#80B2EA', '#B4D6F8', '#DCEEFF', '#F4FCFF', '#FFFFFF']),
    # its four rings: violet (0-3), orchid (4-6), pink (7-8), lit pink (9-10)
    'uw_ring': pk.make_ramp(['#5C48B0', '#9464CC', '#CC84DC', '#F8A4DC', '#FFCCE8', '#FFF2FA']),
    # silver fish: deep blue back (0-2), steel (3-5), silver (6-8), glint (9-10)
    'uw_silver': pk.make_ramp(['#0E2A66', '#2C5C96', '#6C9CC4', '#B0CEDC', '#E8F2F0', '#FFFFFA']),
    # yellow and gold fish: teal shade (0-1), bronze (2-3), gold (4-7), pale (8-10)
    'uw_gold_fish': pk.make_ramp(['#24486C', '#8A6048', '#DCA430', '#FFD040', '#FFEC90', '#FFFDDC']),
    # grey skin (dolphin, seal, dugong): ink blue (0-1), slate (2-4), blue grey (5-7), pale belly (8-10)
    'uw_skin_grey': pk.make_ramp(['#122048', '#304672', '#5C7698', '#92A8BA', '#CCD8DA', '#FBFAF0']),
    # whale shark's back: navy (0-2), slate blue (3-5), blue grey (6-7), its pale spots (8-10)
    'uw_whale_shark': pk.make_ramp(['#0E1E50', '#20407A', '#3C689E', '#7098BC', '#BCD6E0', '#FFFFF0']),
    # white and cream feathers, bellies and shells, in blue light: blue (0-2), pale blue (3-5), cream (6-8), white (9-10)
    'uw_white': pk.make_ramp(['#3C6CB4', '#7CA8D8', '#B8D4EC', '#E8ECE8', '#FFF8E6', '#FFFFFC']),
    # black of penguins, gannets' wing ends, dark eyes: black (0-2), blue black (3-5), slate sheen (6-8)
    'uw_black': pk.make_ramp(['#040614', '#0C1430', '#1C2A50', '#3C5078', '#7C90AC', '#CCD8E0']),
    # ---- living light and lamps
    'uw_glow_cyan': pk.make_ramp(['#061434', '#083C64', '#0C82A0', '#22CCD0', '#86F6E6', '#F0FFF8']),
    'uw_glow_violet': pk.make_ramp(['#0E0C38', '#34207C', '#6C3CC4', '#A86CF0', '#DCB0FF', '#FCF0FF']),
    'uw_glow_amber': pk.make_ramp(['#1A0E34', '#5C2444', '#B44C38', '#F48C34', '#FFCC68', '#FFF8D8']),
    # a lamp or torch in deep water: blue black (0-1), teal (2-4), pale teal (5-6), cream (7-8), white (9-10)
    'uw_lamp': pk.make_ramp(['#081230', '#12406A', '#3C8498', '#A0C8B0', '#FCEEB8', '#FFFFF0']),
    # a dim red lamp: ink (0-1), maroon (2-4), red (5-7), rose (8-10)
    'uw_red_lamp': pk.make_ramp(['#0C0A2C', '#3C1038', '#841E40', '#D03C44', '#F88468', '#FFDCB8']),
    # ---- people
    # a diver's or snorkeller's skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), tan (7), fair (8-9)
    'uw_skin': pk.make_ramp(['#241C3C', '#60383C', '#A0664C', '#D4986C', '#F2C49C', '#FFECD8']),
    # suit: black (0-1), navy (2-4), slate (5-7), pale edge (8-10)
    'uw_suit': pk.make_ramp(['#070A22', '#14204E', '#28407C', '#4C6CA4', '#8CACCC', '#DCE8F0']),
    # fins, masks and tanks, one bright colour each
    'uw_fin_orange': pk.make_ramp(['#5C1C3C', '#B43C2C', '#FC7C24', '#FFB044', '#FFDE88', '#FFF8D8']),
    'uw_fin_yellow': pk.make_ramp(['#4C3C48', '#A47C34', '#F4C42C', '#FFE254', '#FFF2A0', '#FFFDE4']),
    'uw_fin_coral': pk.make_ramp(['#4C1444', '#A42850', '#F04C5C', '#FF8478', '#FFBCA4', '#FFECDC']),
})
FINE = ('uw_column', 'uw_surface', 'uw_shallow', 'uw_open', 'uw_teal', 'uw_indigo', 'uw_abyss', 'uw_shaft', 'uw_ice')   # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS            # one turn a loop, a pose at a time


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
    """Round tones to whole steps (per=2: half steps, 4: quarter steps), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, bent light) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, y0, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its first row on row y0; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def water(stops, ramp_wander=0.0, seed=4):
    """The water column as steps of one ramp: stops of (row, step), straight between them. ramp_wander: how many steps the bands wander along their length, so that no depth is a ruled line."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    return s + ramp_wander * (vn(XX, YY * 2.2, 13.0, seed) - 0.5)


def glow(x, y, reach=10.0, steps=3.0, flat=1.0):
    """The steps a light at (x, y) adds around it, strongest at its heart and gone at about twice `reach`: for an animal's own light, a lamp's haze, a torch on rock. flat under 1 squashes it."""
    return steps * np.exp(-(np.hypot(XX - x, (YY - y) / flat) / reach) ** 2)


def cone(x, y, angle, half=0.20, reach=34.0, steps=4.0):
    """The steps a lamp's beam adds: a wedge from (x, y) toward `angle` (radians, 0 right, positive down), `half` radians to either side, soft at its edges and fading along its length."""
    d, a = np.hypot(XX - x, YY - y), np.arctan2(YY - y, XX - x)
    off = np.abs((a - angle + math.pi) % (2 * math.pi) - math.pi)
    return steps * ease((half - off) / (half * 0.55)) * np.clip(1 - d / reach, 0, 1) ** 0.7


pk.register_ramps({
    # the hot water's dark cloud: black plum in its folds (0-2), charcoal (3-5), warm grey where the lamps touch it (6-8)
    'uw_smoker_plume': pk.make_ramp(['#0A0816', '#1A1526', '#302A38', '#4E454E', '#786A68', '#A89888']),
    # a vent crab's shell: plum shade (0-2), rose brown (3-4), soft apricot (5-6), cream (7-10)
    'uw_smoker_crab': pk.make_ramp(['#3A2438', '#7C4E54', '#C4866C', '#F0BE94', '#FFEAC8', '#FFFBEA']),
    # the eelpout: violet shade (0-2), mauve fins (3-4), rose (5-6), rose white (7-10)
    'uw_smoker_fish': pk.make_ramp(['#241E44', '#5A4668', '#9C7488', '#D8A8AC', '#F8DAD2', '#FFF4EC']),
})


# ---- the chimneys

def column(keys, seed):
    """The left and right edge of a chimney at each row of the panel, from hand-laid (row, left, right), straight between them; nan outside."""
    r = [k[0] for k in keys]
    rows = np.arange(N)
    out = [np.where((rows >= r[0]) & (rows <= r[-1]), np.interp(rows, r, [k[i] for k in keys]), np.nan) for i in (1, 2)]
    rough = [1.6 * (vn(rows * 1.0, 0 * rows, 2.2, seed + i) - 0.5) for i in (0, 1)]
    return np.floor(out[0] + rough[0] + 0.5), np.floor(out[1] + rough[1] + 0.5)


def chimney(T, spec, light, dim=0.0):
    """A chimney built up of mineral knobs. spec: 'outline', hand-laid edges; 'ledges', (row, first column, last column) of the shelves that jut from it, each a lit lip over a dark underside; 'seed', its knobs; 'crust', how far it leans to ochre.
    The whole column is shaded first, bright on the lamps' side and dark away from them, and each knob after that. `light` is the steps the lamps add at each pixel; dim: how far off it stands, 0 to 1."""
    left, right = column(spec['outline'], spec['seed'])
    on = (XX >= left[:, None]) & (XX <= right[:, None])
    mid, half = (left + right)[:, None] / 2, (right - left)[:, None] / 2 + 0.8
    across = np.where(on, (XX - mid) / half, 0)
    best, tone, stuff = np.full((N, N), -9.0), np.zeros((N, N)), np.zeros((N, N))
    rows = range(spec['outline'][0][0] - 2, spec['outline'][-1][0] + 3, 3)
    for j, y in enumerate(rows):          # the knobs: 3 to 4 px across and taller than wide, on a staggered, jittered lattice
        for i, x in enumerate(range(-4, N + 4, 4)):
            a, b, c = (float(_hash(float(i), float(j), spec['seed'] + s)) for s in range(3))
            cx, cy, r = x + 2 * (j % 2) + 2.4 * (a - 0.5), y + 2.0 * (b - 0.5), 2.1 + 0.9 * c
            dx, dy = (XX - cx) / r, (YY - cy) / (r * 1.25)
            z = 1 - dx ** 2 - dy ** 2 + 0.5 * c
            top = z > best
            best = np.where(top, z, best)
            tone = np.where(top, 1.5 * dx - 1.1 * dy + 1.1 * (b - 0.5), tone)
            stuff = np.where(top, a, stuff)
    step = 3.4 + 1.5 * across + tone - 1.2 * (best < 0.25) + spec.get('crust', 0.0)
    for y, x0, x1 in spec['ledges']:
        here = (XX >= x0) & (XX <= x1)
        on = on | (here & ((YY == y) | (YY == y + 1) & (XX > x0) & (XX < x1)))
        step = np.where(here & (YY == y), 5.6 + across, step)
        step = np.where(here & (YY > y) & (YY <= y + 2), 1.2 + 0.8 * across, step)
    step = np.clip(whole(step - 1.5 * dim + light), 0.5, 10)
    T.put(on, 'uw_mineral', step)
    T.put(on & (stuff > 0.66), 'uw_basalt', np.clip(step + 0.4, 1, 8))
    T.put(on & (stuff < 0.16) & (YY > spec['outline'][0][0] + 4), 'uw_rust', np.clip(0.75 * step, 0.5, 5.5))          # never orange: lit orange rock under dark smoke is a fire
    return on


# ---- the plumes

# The billows of a plume, each a hand-laid cluster of round lobes: (columns from its middle, rows from its middle, how big, how near us), in parts of the plume's own width there.
BILLOWS = (
    ((-0.34, 0.06, 0.92, 0.1), (0.52, -0.30, 0.66, 0.3)),
    ((0.40, 0.10, 0.94, 0.2), (-0.62, -0.10, 0.58, 0.0)),
    ((-0.26, -0.10, 0.98, 0.3), (0.60, 0.34, 0.60, 0.2)),
    ((0.30, -0.06, 0.88, 0.1), (-0.56, 0.30, 0.66, 0.4)))


def along(path, d):
    """The place and the width at the distance d along a plume's hand-laid path of (column, row, half width)."""
    xs, ys, ws = (np.array(v, float) for v in zip(*path))
    s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))])
    return np.interp(d, s, xs), np.interp(d, s, ys), np.interp(d, s, ws), s[-1]


def plume(T, spec, p, light):
    """Dark hot water billowing out of a chimney. spec: 'path', from the mouth up, and 'gap', how far apart the billows are where they are widest. In a loop every billow moves exactly len(BILLOWS) places up the path, so the last pose runs into the first.
    Each lobe is a ball, bright toward the lamps, in a few close tones; a plume that ends in open water thins out over its last third."""
    path, gap = spec['path'], spec['gap']
    many = len(BILLOWS)
    long = along(path, 0)[3]
    best, tone, near = np.full((N, N), -99.0), np.zeros((N, N)), np.zeros((N, N))
    for n in range(-many, 24):
        t = n + many * p / BEATS
        d = gap * (0.42 * t + 0.062 * t * abs(t))          # close together at the mouth, where they are small, and further apart as they swell
        if t < 0 or d > long:
            continue
        x, y, w, _ = along(path, d)
        for dx, dy, r, up in BILLOWS[n % many]:
            cx, cy, r = x + dx * w, y + dy * w, max(1.2, r * w)
            u, v = (XX - cx) / r, (YY - cy) / r
            q = 1 - u ** 2 - v ** 2
            z = np.where(q > 0, np.sqrt(np.maximum(q, 0)) * r + up * w - 0.10 * d, -99)
            top = z > best
            best = np.where(top, z, best)
            tone = np.where(top, 2.0 * u - 2.4 * v - 0.9 * (q < 0.2) * (u < 0.3), tone)
            near = np.where(top, d / long, near)
    on = best > -90
    if spec.get('fades'):
        on &= near < 0.62 + 0.38 * vn(XX, YY, 2.5, 8)
    step = whole(np.clip(spec.get('tone', 3.0) + tone + 0.8 * light, 0.5, 7.5))
    T.put(on, spec.get('ramp', 'uw_smoker_plume'), step)


# ---- the sea floor

def pillows(T, lumps, light):
    """Pillow lava: rounded lobes of basalt laid by hand, far ones first: (column, row, half width, half height, tone)."""
    for i, (x, y, a, b, tone) in enumerate(lumps):
        u, v = (XX - x) / a, (YY - y) / b
        q = 1 - np.abs(u) ** 2.3 - np.abs(v) ** 2.3
        crack = vn(XX + 5 * i, YY * 1.6, 3.0, 20 + i)
        step = tone + 1.1 * u - 2.0 * v + 1.1 * (crack - 0.5) - 1.2 * (q < 0.14)
        T.put(q > 0, 'uw_basalt', whole(np.clip(step + light, 0.8, 8)))


# ---- the life: worms, crab, mussels, fish

# a worm's red plume by how far it is out, wide open to drawn in; a lit side, b red, c its shaded side; hand-drawn upright, its last row sitting on the tube
PLUMES = (
    ('.ab.', 'aabc', 'abbc', '.abc', 'abbc', '.bc.'),
    ('.ab.', 'aabc', 'abbc', '.abc', '.bc.'),
    ('.ab.', 'aabc', '.bc.'),
    ('.bb.',),
    ())
RED = {'a': ('uw_sponge_red', 6.6), 'b': ('uw_sponge_red', 5.0), 'c': ('uw_sponge_red', 3.4)}


def worm(T, spec, out, light):
    """One giant tube worm near us: a white tube 2 px wide from its foot to its mouth along (foot column, foot row, mouth column, mouth row, bend), and its red plume. out: 0 wide open .. 4 drawn in. Its size and slant are its own."""
    x0, y0, x1, y1, bend, back = spec
    for y in range(y1, y0 + 1):
        t = (y0 - y) / max(1, y0 - y1)
        x = int(math.floor(x0 + (x1 - x0) * t + bend * math.sin(math.pi * t) + 0.5))
        if not (0 <= y < N):
            continue
        ring = -0.8 if (y - y1) % 4 == 3 else 0.0
        for i, (ramp, s) in enumerate((('uw_rock', 4.6), ('uw_white', 7.0))):
            if 0 <= x + i < N:
                T.dot(x + i, y, ramp, s + ring - 1.0 * back - 2.0 * (1 - t) ** 2 + 0.55 * light[y, x + i])
    rows = PLUMES[out]
    slant = (x1 - x0) / max(1, y0 - y1)
    for j, row in enumerate(rows):
        up = len(rows) - 1 - j
        for i, ch in enumerate(row):
            if ch in RED:
                x, y = x1 - 1 + i + int(math.floor(slant * up + 0.5)), y1 - 1 - up
                if 0 <= x < N and 0 <= y < N:
                    T.dot(x, y, RED[ch][0], RED[ch][1] - 1.5 * back + 0.35 * light[y, x])
    if not rows:
        T.dot(x1, y1 - 1, 'uw_sponge_red', 3.0)
        T.dot(x1 + 1, y1 - 1, 'uw_sponge_red', 4.2)


# a crab in three-quarter view, its front toward the lower left: k lit shell, m its middle, h its warm underside, l the bent legs, p and q the claws, held low in front, e the eyes above the shell; two poses to a step
CRAB = (
    ('..e.e....',
     '..kkkk.l.',
     '.lkkkkk.l',
     'l.mmmmml.',
     'l..hhh..l',
     '.ppp.q..l'),
    ('..e.e....',
     '..kkkk.l.',
     '.lkkkkkl.',
     'l.mmmmm.l',
     '.l.hhh..l',
     'ppp..q.l.'))
# a second one, smaller and turned the other way, sitting still
CRAB_SMALL = ('...e.e..',
              '...kkk..',
              '.lkkkkkl',
              'l.mmmm.l',
              '.l.hh..l',
              'l..q.pp.')
SMALL_PLUMES = ('ab', 'bb', '.c')
SHELL = {'k': ('uw_smoker_crab', 8.0), 'm': ('uw_smoker_crab', 6.2), 'h': ('uw_smoker_crab', 4.2), 'l': ('uw_smoker_crab', 5.6), 'p': ('uw_smoker_crab', 7.0), 'q': ('uw_smoker_crab', 5.6), 'e': ('uw_black', 0.5)}
MUSSEL = {'m': ('uw_root', 6.4), 'n': ('uw_root', 4.4), 'o': ('uw_root', 2.4), 'w': ('uw_root', 8.2)}
MUSSELS = ('.mw..mm..',
           'mnowmnnw.',
           'nomnnommn',
           '.onoo.no.')


# the eelpout's blunt head: b back, a flank, c belly, f fin, e eye
HEAD = ('.bbb',
        'baea',
        'aaaa',
        '.ccc')
ROSE = {'b': ('uw_smoker_fish', 5.8), 'a': ('uw_smoker_fish', 8.2), 'c': ('uw_smoker_fish', 6.4), 'e': ('uw_black', 0.5)}


def eelpout(T, x0, y0, p, long=16):
    """A vent fish heading left: a blunt head that keeps still with its nose at the column x0, a body that tapers away from it, a low dark fin all along its back and belly, and one S-curve along its length that runs back to the tail twice a loop."""
    for i in range(4, long):
        u = i / (long - 1)
        mid = y0 + 0.5 + 1.8 * max(0.0, (u - 0.15) / 0.85) ** 1.15 * math.sin(2 * math.pi * (0.85 * u - 2 * p / BEATS))
        half = 1.8 * (1 - u) ** 0.75 + 0.35
        top = int(math.floor(mid - half + 0.5))
        low = max(top, int(math.floor(mid + half - 0.5)))
        for y in range(top, low + 1):
            T.dot(x0 + i, y, 'uw_smoker_fish', 5.8 if y == top and low > top else 6.4 if y == low and low - top > 1 else 8.2)
        T.dot(x0 + i, top - 1, 'uw_smoker_fish', 3.2)
        if i >= 7:
            T.dot(x0 + i, low + 1, 'uw_smoker_fish', 3.0)
    T.sprite(HEAD, x0, y0 - 1, ROSE)


# ---- the submersible, our own: a pale hull with a clear round bow lit from inside, a low sail, a teal band, a skid, two lamps under the bow. w hull, v its shade, u its lit top, t band, g glass, a the lit cabin, k frame, f tail fin, s sail, L lamp
SUB = ('........sss.......',
       '.......sssSS......',
       '.......sssSS......',
       '...uuuuuuuuuuu....',
       '..ggwwwwwwwwwwwu.f',
       '.gaagwwwwwwwwwwwFf',
       '.gaaagwowwowwowwFf',
       '.gaaagwwwwwwwwwvFf',
       '.ggagtttttttttttFf',
       '..gggTTTTTTTTTT..f',
       '.L.kkkkkkkkkkk....',
       'L.k.kkkkkkkk......')
SUB_SMALL = ('......ssS.....',
             '......ssS.....',
             '..uuuuuuuuu...',
             '.ggwwwwwwwwu.f',
             'gaagwowowowwFf',
             'gaagwwwwwwwvFf',
             '.ggttttttttvFf',
             '..gTTTTTTTT..f',
             '.L.kkkkkkk....',
             'L.kkkkkkk.....')
HULL = {'u': ('uw_white', 8.0), 'w': ('uw_white', 6.0), 'v': ('uw_white', 3.2), 't': ('uw_teal', 4.8), 'g': ('uw_glow_cyan', 5.4), 'a': ('uw_glow_amber', 7.6), 'k': ('uw_basalt', 2.6), 'f': ('uw_teal', 5.0), 'F': ('uw_teal', 2.6), 's': ('uw_teal', 6.0), 'S': ('uw_teal', 4.0), 'T': ('uw_teal', 2.8), 'o': ('uw_suit', 1.5), 'L': ('uw_lamp', 9.6)}


# ---- the picture

PLAN = {
    True: dict(
        water=[(0, 4.75), (14, 6.0), (30, 7.0), (46, 7.25), (63, 6.0)],
        far=((35, 60, 60), (37, 59, 60), (41, 59, 61), (43, 58, 62), (46, 58, 63), (50, 55, 64)),
        chimneys=(
            dict(outline=[(31, 35, 38), (32, 34, 39), (36, 35, 38), (37, 34, 39), (41, 35, 40), (42, 33, 41), (46, 32, 41), (52, 30, 44)], ledges=[], seed=12, crust=0.2, dim=0.3),
            dict(outline=[(27, 3, 6), (28, 2, 7), (31, 3, 7), (34, 2, 7), (35, 1, 8), (40, 2, 8), (41, 1, 9), (46, 1, 9), (54, -3, 13)], ledges=[], seed=23, crust=0.4),
            dict(outline=[(13, 18, 19), (14, 17, 20), (15, 17, 23), (20, 16, 22), (21, 16, 24), (26, 15, 23), (27, 14, 25), (33, 14, 24), (34, 15, 26), (39, 14, 25), (40, 14, 26), (45, 14, 27), (46, 13, 28), (54, 9, 31)], ledges=[], seed=3, crust=0.5),
            dict(outline=[(37, 26, 27), (38, 25, 29), (42, 26, 29), (43, 25, 30), (54, 23, 33)], ledges=[], seed=9, crust=0.5)),
        plumes=(
            dict(path=[(36.5, 33, 2.3), (34, 24, 3.2), (30, 14, 4.4), (26, 4, 5.6), (21, -9, 7.0)], gap=6.4),
            dict(path=[(4.5, 30, 2.3), (2.0, 20, 3.2), (-2, 11, 4.6), (-7, 1, 5.6)], gap=6.4),
            dict(path=[(19.5, 17, 2.5), (17, 8, 3.8), (13, 0, 5.4), (8, -11, 7.0)], gap=6.4)),
        sub=(45, 13), big=True,
        beam=(math.pi * 0.985, 0.21, 46, 3.4), sweep=((17, 51), (33, 52)),
        ground=48,
        pillows=((47, 50, 6, 2.5, 3.6), (55, 51, 9, 3.5, 5.0), (38, 51, 6, 3, 3.2), (3, 53, 6, 3, 3.4), (14, 54, 7, 3, 3.0), (26, 54, 7, 3, 3.2), (62, 54, 5, 4, 3.4), (8, 59, 8, 4, 4.0), (-1, 60, 6, 5, 3.4), (19, 59, 7, 4, 2.8),
                 (54, 57, 10, 5, 4.6), (41, 59, 7, 5, 3.0), (12, 64, 8, 4, 3.2), (62, 62, 7, 5, 3.0), (30, 62, 9, 5, 2.4), (49, 64, 8, 4, 2.8)),
        small=((1, 55, 0), (3, 53, 1), (5, 51, 0), (7, 53, 1), (9, 52, 0), (11, 54, 1), (13, 56, 1)), foot=57,
        worms=((20, 64, 17, 55, -1, 1), (26, 64, 24, 52, 0, 1), (32, 64, 31, 50, -1, 1), (38, 64, 38, 53, 1, 1),
               (23, 64, 21, 59, 0, 0), (29, 64, 28, 56, 0, 0), (35, 64, 35, 57, 0, 0), (41, 64, 42, 58, 0, 0)),
        crab=(48, 51, 4), second=(4, 58), mussels=((55, 59),), fish=(42, 43)),
}
PLAN[False] = dict(
    water=[(0, 4.5), (14, 5.5), (26, 6.5), (40, 7.25), (63, 6.0)],
    far=None,
    chimneys=(
        dict(outline=[(38, 59, 61), (39, 58, 62), (42, 58, 61), (43, 57, 62), (48, 57, 63), (49, 56, 64), (56, 53, 66)], ledges=[], seed=12, crust=1.0),
        dict(outline=[(42, 23, 25), (43, 22, 26), (46, 22, 25), (47, 21, 26), (51, 21, 28), (56, 18, 30)], ledges=[], seed=23, crust=0.4, dim=0.2),
        dict(outline=[(33, 8, 10), (34, 7, 12), (36, 7, 12), (37, 8, 12), (40, 7, 11), (41, 6, 12), (44, 7, 13), (45, 6, 15), (49, 5, 14), (50, 4, 16), (57, 0, 19)], ledges=[(43, 11, 14)], seed=3, crust=0.6),
        dict(outline=[(45, 1, 3), (46, 0, 4), (49, 1, 4), (57, -2, 7)], ledges=[], seed=9, crust=0.3)),
    plumes=(
        dict(path=[(60, 40, 2.0), (60.5, 32, 2.4), (61, 24, 3.0), (60.5, 12, 3.6), (59.5, -8, 3.8)], gap=4.0),
        dict(path=[(24, 44, 1.8), (22, 39, 2.6), (18.5, 34.5, 3.0), (14, 32.5, 2.6), (8, 32, 1.6)], gap=5.4, fades=True),
        dict(path=[(9.5, 35, 2.2), (7, 30, 2.6), (4.5, 25, 3.4), (3.5, 12, 4.4), (-1, -8, 5.8)], gap=5.4)),
    sub=(38, 31), big=False,
    beam=(math.pi * 0.985, 0.21, 40, 3.4), sweep=((15, 54), (31, 55)),
    ground=51,
    pillows=((36, 53, 7, 2.5, 3.6), (52, 54, 9, 3.5, 5.0), (3, 56, 6, 3, 3.4), (14, 57, 7, 3, 3.0), (26, 57, 7, 3, 3.2), (62, 57, 5, 4, 3.4), (8, 60, 8, 4, 3.8), (-1, 63, 6, 5, 3.4), (19, 62, 7, 4, 2.8),
             (53, 59, 10, 5, 4.6), (41, 61, 7, 5, 3.0), (62, 64, 7, 5, 3.0), (30, 64, 9, 5, 2.4), (50, 65, 8, 4, 2.8)),
    small=((1, 55, 0), (3, 53, 1), (5, 51, 0), (7, 53, 1), (9, 52, 0), (11, 54, 1), (13, 56, 1)), foot=57,
    worms=((20, 66, 17, 58, -1, 1), (26, 66, 24, 55, 0, 1), (32, 66, 31, 53, -1, 1), (38, 66, 38, 56, 1, 1),
           (23, 66, 21, 62, 0, 0), (29, 66, 28, 59, 0, 0), (35, 66, 35, 60, 0, 0), (41, 66, 42, 61, 0, 0)),
    crab=(47, 53, 5), second=(4, 58), mussels=((55, 61),), fish=(40, 46))


def drawn_in(x, p, span):
    """How far in a worm at the column x has drawn its plume at the pose p, 0 (open) to 4. They close one after another as the light drifts over them and come out again behind it as it goes back, each more slowly than it went in."""
    at = (x - span[0]) / (span[1] - span[0])
    shut, back = 4 + 7 * at, 17 + 6 * (1 - at)
    return int(min(4, max(0, p - shut + 1), max(0, (back + 8 - p) / 2 + 0.5)))


def sweep_at(p):
    """How far the second lamp has drifted over the worms at the pose p, 0 to 1: out over eleven poses, a rest, and back."""
    return float(ease(np.interp(p, [3, 14, 18, 30], [0, 1, 1, 0])))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sx, sy = P['sub'][0], P['sub'][1] + (9 <= p < 25)          # it sinks by 1 px in the middle of the loop and comes up again
    lamp = (sx + 0.5, sy + (11 if P['big'] else 9))
    s = sweep_at(p)
    (ax, ay), (bx, by) = P['sweep']
    tx, ty = ax + (bx - ax) * s, ay + (by - ay) * s
    ang, half, reach, strong = P['beam']
    one = cone(lamp[0] + 1, lamp[1] - 1, ang + 0.05 * math.sin(TURN * p), half, reach, strong)
    two = cone(*lamp, math.atan2(ty - lamp[1], tx - lamp[0]), 0.19, 66, 3.0)
    beams = np.maximum(one, two)
    halo = glow(*lamp, 7.0, 2.0)
    if not art:          # the lamps' light never reaches the water behind the clock and the date
        halo, beams = halo * np.clip((YY - 27) / 4, 0, 1), beams * np.clip((YY - 27) / 4, 0, 1)
    w = water(P['water'], 0.7) - 1.4 * np.clip(np.hypot((XX - 36) / 44, (YY - 34) / 44) - 0.55, 0, 1)
    T.put(YY < N, 'uw_abyss', whole(np.clip(w + np.maximum(beams * 0.9, halo), 2, 10), 4))
    side = 0.6 * beams
    if P['far']:          # one more chimney far off, a flat shape in the blue
        a, b = column(P['far'], 41)
        T.put((XX >= a[:, None]) & (XX <= b[:, None]), 'uw_abyss', whole(5.0 + 0.75 * (XX > 60), 4))
    T.put(YY >= P['ground'] + 1.2 * vn(XX, 0 * XX, 6.0, 3), 'uw_basalt', whole(3.0 + 1.6 * (vn(XX, YY * 2.5, 5.0, 31) - 0.5) + 0.8 * beams))
    for q in P['plumes']:
        plume(T, q, p, side)
    for c in P['chimneys']:
        chimney(T, c, 1.45 * beams, c.get('dim', 0))
    pillows(T, P['pillows'], 0.9 * beams)
    for i, q in enumerate(P['worms']):
        worm(T, q, min(2 if q[5] else 4, drawn_in(q[2], p, (19, 42))), two)
    for x, y, lean in P['small']:          # a far thicket at the chimney's foot, 1 px to a tube
        for r in range(y, P['foot'] - (3 * x) % 4 // 2):
            T.dot(x + lean * (r < y + 2), r, 'uw_white', 4.6 - 0.8 * (r - y) + 0.5 * two[r, max(x, 0)])
        T.sprite(SMALL_PLUMES, x + lean, y - 3, RED)
    x, y, go = P['crab']
    for mx, my in P['mussels']:
        T.sprite(MUSSELS, mx, my, MUSSEL)
    T.sprite(CRAB_SMALL, *P['second'], SHELL, light=-0.4)
    gone = int(np.interp(p, [7, 7 + go, 20, 20 + go], [0, go, go, 0]))
    T.sprite(CRAB[gone % 2], x + gone, y, SHELL)
    eelpout(T, *P['fish'], p)
    T.sprite(SUB if P['big'] else SUB_SMALL, sx, sy, HULL)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([np.clip(scene(art, beat(k)), 0, 255).round() for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'vents')


if __name__ == '__main__':
    skies = {'deep water': [(y, pk.shade('uw_abyss', s)) for y, s in PLAN[False]['water'] if y <= 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
