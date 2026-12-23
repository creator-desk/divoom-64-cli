"""Giant's Causeway: a green winter swell breaks over the six-sided basalt columns of the Antrim coast.

The picture is the stone: level six-sided tops packed edge to edge in offset files with a dark joint between them, a few five-sided, some narrow, some broad. Twos to fours share a height; between
groups the step down shows straight upright sides, each in three facets: brown toward the low sun on the left, slate to us, dark away from it. The tops grow smaller and flatter up to a cliff of tall
columns, and the lowest, by the sea, are wet and carry the sky.

The story closes at frame 0, the burst at its height. The spray falls and wears thin, pale trickles run down the joints, the wet heads shine and then dry, the sea lies calm; a new swell rises, whitens
from its shoulder and breaks on the outer columns again. The oystercatcher looks up, hops back a step as the wave strikes and walks down again in the calm. Two walkers in winter jackets stand on the
high dry columns, and in the art version one of them points at the burst.

The face keeps the clock and the date on plain sky; sea, columns and spray stay below row 28.

Place: the columns are mostly six-sided (four to eight sides occur), about 0.45 m across, the tallest about 12 m. Far columns are drawn wider than true so that each still reads as a column, and
the bird is a little larger than true. The swell and its fan of spray are adapted from portland_head_surf.py; the ramps and small helpers are those of cotswold_frost.py, the opener of the series.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'giants-causeway'
FRAMES, SPEED = 48, 200
META = {"title": "Giant's Causeway", "category": "nature",
        "description": "A green swell breaks over the six-sided stone columns of the Giant's Causeway in low winter sun, water draining down the joints, two walkers and an oystercatcher watching. "
                       "#northernireland #ocean #pixelart"}
# the series' dark text pair, for pale winter skies
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({
    # ---- skies
    # winter dawn away from or beside the sun: slate blue (0-2), blue-grey (3-5), rose (6-7), honey cream (8-10)
    'uk_dawn': pk.make_ramp(['#34466E', '#5E759E', '#8A9FC2', '#C2B4C4', '#F0CDB0', '#FFECC8']),
    # pale cold winter blue
    'uk_day': pk.make_ramp(['#2C4468', '#4C6E96', '#7698BA', '#A4BED2', '#D0DEE2', '#F4F2E8']),
    # low gold over the moor and the plain: slate (0-1), mauve grey (2-3), amber (4-5), honey (6-8), cream (9-10)
    'uk_honey': pk.make_ramp(['#3C4260', '#746C80', '#B49080', '#E4B474', '#FAD690', '#FFF0C8']),
    # sunset over the sea: violet (0-3), rose (4-5), apricot (6-8), pale gold (9-10)
    'uk_sunset': pk.make_ramp(['#2A2450', '#544078', '#965A80', '#DC7E6C', '#FAB070', '#FFE2A8']),
    # dusk: slate blue overhead (0-4), mauve (5-6), rose at the horizon (7-9)
    'uk_dusk': pk.make_ramp(['#141C38', '#243256', '#405078', '#746C90', '#BC8494', '#F2B49C']),
    # mist on river and moor: blue in shade, cream where the sun is in it
    'uk_mist': pk.make_ramp(['#4A5876', '#7082A0', '#98A8BE', '#C0C6CE', '#E6DCCC', '#FFF2DC']),
    # ---- ground
    # hoar frost: blue shade (0-4), pale blue (5), honey (7-8), honey white (9-10)
    'uk_frost': pk.make_ramp(['#24345C', '#45608E', '#7492BC', '#AFC2DA', '#F4D9A8', '#FFF3D4']),
    # snow: violet blue shade, rose in pink light, cream
    'uk_snow': pk.make_ramp(['#2E3A66', '#5A6CA0', '#8E9CC8', '#C8BCD6', '#F4CCC6', '#FFEEDC']),
    # winter grass under frost: blue-green shade, sage, straw gold in the sun
    'uk_grass': pk.make_ramp(['#16283A', '#2C4A56', '#4C6E6A', '#7E9474', '#B8B678', '#ECE0A8']),
    # moor: heather brown to tawny gold
    'uk_moor': pk.make_ramp(['#22202E', '#443A46', '#6C5648', '#9A7848', '#CCA460', '#F2D89C']),
    'uk_sand': pk.make_ramp(['#2C3040', '#565460', '#8A7E74', '#B8A284', '#DEC8A0', '#FAECCC']),
    # ---- water
    # a clear shallow chalk stream: deep blue-green, weed green, the sky at 6-10
    'uk_stream': pk.make_ramp(['#0E2234', '#1C3E50', '#32606C', '#5C8890', '#98B4B8', '#DCE4DA']),
    # the Thames: grey-green to pearl
    'uk_thames': pk.make_ramp(['#141E2A', '#2A3A46', '#46585E', '#6E7E7E', '#A6ACA2', '#E4DCC6']),
    # the green Atlantic swell, light through it at 6-8
    'uk_swell': pk.make_ramp(['#08202A', '#10404A', '#1C665E', '#40927A', '#88C0A0', '#D6ECCC']),
    'uk_sea': pk.make_ramp(['#101C34', '#203654', '#3A5674', '#627E94', '#9CB0B8', '#DCE0DA']),
    # foam: blue shade, white, cream; tint it toward the sky's ramp
    'uk_foam': pk.make_ramp(['#33486A', '#647E9C', '#98AEC0', '#C8D4D6', '#ECEAE0', '#FFFAEC']),
    # ---- stone
    # Cotswold limestone: blue-violet in frost shade (0-4), honey in the sun (6-8), cream gold (9-10)
    'uk_honeystone': pk.make_ramp(['#1E2A4E', '#3E4C74', '#6E7898', '#BE8E62', '#EEBA66', '#FFE4A4']),
    # stone-tile roofs: slate blue shade, lichen brown, honey grey in the sun
    'uk_stonetile': pk.make_ramp(['#1C2744', '#384868', '#5E6E8C', '#8E7064', '#C4905C', '#F0CE90']),
    # pale northern limestone (Ribblehead, Hadrian's Wall)
    'uk_limestone': pk.make_ramp(['#262C40', '#4C5468', '#7C808C', '#ACA496', '#DCCCA6', '#FAEECC']),
    'uk_basalt': pk.make_ramp(['#0C1018', '#1E2630', '#38424A', '#62645E', '#9E947C', '#DECCA2']),
    'uk_sarsen': pk.make_ramp(['#20263A', '#40485C', '#686C78', '#989082', '#CEB88E', '#F6E4BA']),
    'uk_granite': pk.make_ramp(['#22242E', '#444854', '#70727A', '#A09C98', '#CEC4B4', '#F4EAD6']),
    # clay pantiles and red brick
    'uk_pantile': pk.make_ramp(['#2A1A2E', '#5A2C3A', '#94423A', '#C46444', '#E69260', '#FACC9C']),
    'uk_brick': pk.make_ramp(['#28182A', '#522A38', '#80423E', '#AC6450', '#D29272', '#F2C8A4']),
    # ---- trees and reeds
    # bare twigs: plum brown, grey-brown, frosted at 8-10
    'uk_twig': pk.make_ramp(['#1E1A2C', '#3A3244', '#5E5058', '#8A7468', '#BCA488', '#EEDCB8']),
    'uk_bark': pk.make_ramp(['#161424', '#2C2838', '#4A4148', '#6E5E54', '#A08664', '#DCBE8A']),
    'uk_reed': pk.make_ramp(['#262436', '#4C4648', '#7C6A4C', '#AE9054', '#DCC07A', '#F8E8B8']),
    'uk_evergreen': pk.make_ramp(['#0C1822', '#162E34', '#264A44', '#40684E', '#728E60', '#B4BE88']),
    # ---- made things
    'uk_iron': pk.make_ramp(['#0A0C18', '#1A1E2E', '#303646', '#50545E', '#848078', '#C8B898']),
    # painted bridge blue
    'uk_steelblue': pk.make_ramp(['#101E3C', '#1E3C68', '#346496', '#6494BA', '#A4C2D2', '#E6ECE4']),
    'uk_white': pk.make_ramp(['#34405E', '#66769A', '#98A6BE', '#CACED2', '#EEE6D6', '#FFFAEA']),
    # rust-red sails
    'uk_sail': pk.make_ramp(['#26121E', '#542028', '#8A342C', '#B85636', '#DE8A54', '#F8C692']),
    'uk_wood': pk.make_ramp(['#181420', '#342A34', '#584640', '#84684E', '#B69468', '#E8CE9C']),
    'uk_hull': pk.make_ramp(['#0C1626', '#183048', '#28506A', '#547E8C', '#9CB6B4', '#EEEEDE']),
    # an invented engine's dark plum-slate paint, no railway's green, black, blue or maroon
    'uk_engine': pk.make_ramp(['#0E0C18', '#221C34', '#3A3050', '#5C4C68', '#94807C', '#DCC8A0']),
    # lamps and lit windows: dim (0-3), amber (4-6), bright (7-10)
    'uk_lamp': pk.make_ramp(['#3A2230', '#824630', '#CE7E30', '#FCB848', '#FFDE90', '#FFF8E0']),
    # steam and smoke: blue below, gold where they reach the sun
    'uk_steam': pk.make_ramp(['#38466A', '#647698', '#96A6BE', '#CCCACC', '#F8DCAC', '#FFF6E0']),
    'uk_smoke': pk.make_ramp(['#3A4A70', '#5C6E96', '#8494B4', '#B8AEB8', '#F0C896', '#FFE8C0']),
    # house paints
    'uk_paint_red': pk.make_ramp(['#2A1230', '#661C34', '#A4302E', '#D25440', '#F08E68', '#FFCCA8']),
    'uk_paint_yellow': pk.make_ramp(['#3A3048', '#7A6048', '#BC9038', '#E8BC48', '#FADC84', '#FFF4C8']),
    'uk_paint_blue': pk.make_ramp(['#141E48', '#243E7A', '#3E68A8', '#6E98C4', '#AACADC', '#E8F0EA']),
    'uk_paint_green': pk.make_ramp(['#10242E', '#1E4844', '#357058', '#669A70', '#A6C69A', '#E4EECC']),
    'uk_paint_rose': pk.make_ramp(['#34223E', '#6A425E', '#A66A7C', '#D49894', '#F2C4B0', '#FFE8D4']),
    # ---- living things
    'uk_sheep': pk.make_ramp(['#282A3A', '#525266', '#86828A', '#B8AE9E', '#E4D4B0', '#FCF0D2']),
    # reindeer: grey-brown bodies (2-5), pale necks (7-9)
    'uk_reindeer': pk.make_ramp(['#201C2A', '#42383E', '#6A5A52', '#968470', '#C8B69C', '#F2E6D0']),
    'uk_pony': pk.make_ramp(['#1A121A', '#3A2428', '#643E30', '#926042', '#C49668', '#F0D2A4']),
    'uk_seal': pk.make_ramp(['#1E222E', '#40464E', '#6C6E6E', '#9E9A8E', '#D0C6AE', '#FAF2DC']),
    'uk_gull': pk.make_ramp(['#1E2436', '#4A566C', '#7E8CA0', '#B4BEC6', '#E4E2D8', '#FFFAEE']),
    # mallard browns: dark (0-2), brown (3-6), buff breast and pale flank (7-10)
    'uk_duck': pk.make_ramp(['#14121C', '#34282A', '#5E4634', '#8C6C4A', '#C0A27C', '#EEDFC2']),
    # a drake's head, dark green with a sheen
    'uk_drake': pk.make_ramp(['#08161C', '#0E3030', '#16544A', '#2C7E62', '#6AAE84', '#C0E0B4']),
    'uk_bill': pk.make_ramp(['#3A2A2A', '#7A5628', '#B88A2C', '#E0B840', '#F4DA7C', '#FFF2C0']),
    'uk_jackdaw': pk.make_ramp(['#06080E', '#141824', '#282E3C', '#484E5E', '#7C828E', '#BEBEBC']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'uk_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'uk_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'uk_cloth_red': pk.make_ramp(['#34102E', '#701632', '#AE2632', '#DC4C3C', '#F88E6C', '#FFD8BE']),
    'uk_cloth_yellow': pk.make_ramp(['#4E2E3C', '#966034', '#D89A30', '#FAC84C', '#FFE692', '#FFF8D6']),
    'uk_cloth_green': pk.make_ramp(['#0E2428', '#184A38', '#2A6E42', '#549A50', '#9AC67E', '#E2F0C8']),
    'uk_cloth_teal': pk.make_ramp(['#0E2A4E', '#145A78', '#208E94', '#58BEB0', '#A6E0CC', '#ECF8EA']),
    'uk_cloth_navy': pk.make_ramp(['#0C1230', '#1A2650', '#304476', '#5C74A2', '#9CB0CC', '#E4EAEE']),
    'uk_cloth_plum': pk.make_ramp(['#201240', '#46286A', '#744492', '#A67CBC', '#D6B6DC', '#F6ECF2']),
})

pk.register_ramps({
    # basalt columns in low sun: black (0-1), blue slate shade (2-4), rust brown (5-6), honey (7-8), cream gold (9-10)
    'uk_causeway': pk.make_ramp(['#0B1020', '#1A2438', '#363E50', '#6E5648', '#B8864E', '#F6D08A']),
    # a wet head shining with the sky: black, sea blue, pale sky, a gold glint
    'uk_causeway_wet': pk.make_ramp(['#0A1220', '#16263A', '#33506A', '#6C8CA4', '#B2C8D0', '#FAE6B8']),
    # the far cliffs, hazed
    'uk_causeway_far': pk.make_ramp(['#1E2A44', '#34425E', '#4E5C76', '#747C8C', '#A89C94', '#DCC8A8']),
    # broken water with the low sun on it: sea shade (0-3), pale aqua (4-5), white (7-8), gold (9-10)
    'uk_causeway_spray': pk.make_ramp(['#2A5260', '#568890', '#94BCC4', '#CCDEDC', '#F6EEDA', '#FFE2A4']),
    # an oystercatcher's bill: deep red to orange
    'uk_causeway_bill': pk.make_ramp(['#4A1420', '#8E2A20', '#D8562A', '#FF7A22', '#FFA84E', '#FFD894']),
})
FINE = ('uk_dawn', 'uk_day', 'uk_honey', 'uk_sunset', 'uk_dusk', 'uk_mist', 'uk_frost', 'uk_snow', 'uk_stream', 'uk_thames', 'uk_swell', 'uk_sea', 'uk_foam')   # quarter steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m


# ---- the causeway: six-sided columns drawn whole, back to front, like tiles

def hexagon(w, d, five=False):
    """The rows of one level top as (left inset, width): level back and front edges, the corners at the middle of each side; `five`: the far right corner is square, so five sides show."""
    cut = max(1, int(round(w / 4.6))) if d > 1 else 0
    mid, out = (d - 1) / 2, []
    near = mid % 1
    for j in range(d):
        far = (abs(j - mid) - near) / max(mid - near, 1)
        n = int(cut * far + 0.5)
        out.append((n, w - n if five and j < mid else w - 2 * n))
    return out


def widths(seed, count):
    """How wide each file of columns is, against the usual: most alike, some narrow, some broad."""
    return np.random.default_rng(seed).choice([0.84, 0.93, 1.0, 1.0, 1.08, 1.17], count)


class Causeway:
    """Files of columns running away from us, each file set half a column off the next so that the tops pack edge to edge. `stand(x, y)` gives a group's height in rows, or None for open sea.
    Painted from the back: a column's sides hang straight down from its top, the width of the top, and nearer columns cover them."""

    def __init__(self, P, stand):
        ranks, files = P['ranks'], 40
        ws = widths(P['seed'], files)
        mids = np.cumsum(ws) - ws / 2
        mids = (mids - mids[files // 2]) * 0.79                                                # the pitch: a width less one cut corner
        rng = np.random.default_rng(P['seed'] + 1)
        spots = []
        for f in range(files):
            for r in range(ranks):
                t = r + 0.5 * (f % 2)
                w = P['wide'] * P['fall'] ** t
                spots.append([t, f, r, w, P['axis'] + mids[f] * w, w * ws[f]])
        # where each rank lies: its depth in rows and one row of joint added up from the bottom of the picture
        lie, y = [P['low']], P['low']
        for h in range(2 * ranks + 2):
            w = P['wide'] * P['fall'] ** (h / 2)
            y -= (self.deep(w, h / 2, P) + 1) / 2
            lie.append(y)
        self.spots = []
        for t, f, r, w, x, own in spots:
            if -14 < x < N + 14:
                self.spots.append(dict(t=t, f=f, r=r, x=x, y=lie[int(2 * t)], w=max(3, int(round(own))), d=max(1, int(round(self.deep(w, t, P)))), five=bool(_hash(f, r, 4) < 0.14)))
        # neighbours in twos to fours share a height: each belongs to the nearest of some scattered middles
        middles = [s for s in self.spots if rng.uniform() < 0.36]
        for s in self.spots:
            g = min(middles, key=lambda m: ((m['x'] - s['x']) / s['w']) ** 2 + (1.3 * (m['t'] - s['t'])) ** 2)
            s['up'], s['group'] = stand(g['x'], g['y'], s['x'], s['y'], s['w']), (g['f'], g['r'])
        self.spots = [s for s in self.spots if s['up'] is not None]
        self.spots.sort(key=lambda s: (-s['t'], s['f']))

    @staticmethod
    def deep(w, t, P):
        return w * np.interp(t, [0, 3, 8], P['flat'])

    def paint(self):
        """For each pixel: the column (-1: none), whether it is a top, the facet of the side (0 toward the sun, 1 to us, 2 away), and the rim of a top."""
        i, top, facet, rim = np.full((N, N), -1), np.zeros((N, N), bool), np.full((N, N), -1), np.zeros((N, N), bool)

        def put(x, y, a, **k):
            if 0 <= x < N and 0 <= y < N:
                i[y, x], top[y, x], facet[y, x], rim[y, x] = a, k.get('top', False), k.get('facet', -1), k.get('rim', False)

        for n, s in enumerate(self.spots):
            rows = hexagon(s['w'], s['d'], s['five'])
            x0, y0 = int(round(s['x'] - s['w'] / 2)), int(round(s['y'] - s['up'])) - s['d'] + 1
            s['box'] = (x0, y0, s['w'], s['d'])
            foot = int(round(s['y'])) + 3
            for c in range(s['w']):
                last = max(j for j, (a, w) in enumerate(rows) if a <= c < a + w)
                a, w = rows[-1]
                for y in range(y0 + last + 1, max(foot, y0 + s['d'] + 1) + 1):
                    put(x0 + c, y, n, facet=0 if c < max(a, 1) else 2 if c >= min(a + w, s['w'] - 1) else 1)
            for j, (a, w) in enumerate(rows):
                for c in range(a, a + w):
                    put(x0 + c, y0 + j, n, top=True, rim=(j == 0 and s['d'] > 1) or (c == a and j <= (s['d'] - 1) / 2 and s['d'] > 3))
        return i, top, facet, rim




def stand(P):
    """How high each group of columns stands, in rows: a stair out of the sea toward the right, and behind it the cliff."""
    def at(gx, gy, x, y, w):
        if x < np.interp(y, *zip(*P['shore'])):
            return None
        x0, front, head, lean = P['cliff']
        past = gx - x0 - (gy - front) * lean
        if gy < front and past > 0:                          # the cliff, lower by steps at its seaward end
            low = P['steps'][min(len(P['steps']) - 1, int(past / 5))]
            return y - head - low - int(_hash(int(gx), int(gy), 3) * 2)
        e = gx - np.interp(gy, *zip(*P['shore']))
        step = np.interp(e, *zip(*P['stair'])) * np.interp(gy, *zip(*P['front'])) + 0.9 * (_hash(int(gx), int(gy), 8) - 0.5)
        return max(0, int(round(step))) * int(round(P['rise'] * gy / N))
    return at


# ---- the plan of each version

PLAN = {
    True: dict(level=22, sky=[(0, 3.0), (8, 4.4), (16, 6.6), (21, 8.4)],
               land=[(9, 22), (12, 20), (16, 19), (18, 17), (23, 16), (25, 14), (33, 13), (64, 12)],
               clouds=[(-6, 6, 34, 2.4), (14, 9, 26, 1.7)], strike=(20, 42), fan=0.86, sharp=1.0, top=0, place=(0, 0, 1.0, 1.0),
               seed=5, wide=13, fall=0.93, flat=(0.5, 0.45, 0.32), axis=30, low=76, ranks=13, rise=5.0, shore=[(24, 40), (34, 27), (44, 14), (52, -2), (60, -16), (70, -30)],
               stair=[(0, 0), (12, 1), (26, 2), (44, 3), (60, 4)], cliff=(42, 42, 16, 0.4), steps=(9, 5, 0), front=[(40, 1.0), (56, 0.8), (70, 0.3)],
               walkers=[('a', 52, 16), ('b', 58, 16)], bird=(43, 57), hop=1),
    False: dict(level=36, sky=[(0, 3.8), (24, 4.3), (30, 6.2), (35, 8.2)],
                land=[(8, 36), (12, 34), (17, 33), (19, 31), (25, 30), (32, 29), (64, 29)],
                clouds=[], strike=(19, 53), fan=0.64, sharp=1.2, top=29, place=(0, 14, 1.0, 0.88),
                seed=6, wide=11, fall=0.93, flat=(0.48, 0.42, 0.3), axis=30, low=72, ranks=11, rise=4.0, shore=[(38, 40), (46, 28), (54, 14), (60, 2), (70, -14)],
                stair=[(0, 0), (12, 1), (30, 2), (50, 3)], cliff=(42, 52, 32, 0.4), steps=(7, 4, 0), front=[(48, 1.0), (58, 0.7), (70, 0.3)],
                walkers=[('c', 54, 32), ('d', 59, 32)], bird=(39, 60), hop=1),
}
_FIELD = {}


def field(art):
    """The columns of one version: a dict of masks and arrays, still for the whole loop."""
    if art in _FIELD:
        return _FIELD[art]
    P = PLAN[art]
    C = Causeway(P, stand(P))
    i, top, facet, rim = C.paint()
    on = i >= 0
    wall = on & ~top
    j = np.maximum(i, 0)
    area = np.bincount(i[top], minlength=len(C.spots))[j]
    slip = top & (area < 5) & (shifted(wall, -1, 0) | shifted(wall, 1, 0))                 # slivers of a top between two sides
    top, wall, facet = top & ~slip, wall | slip, np.where(slip, 1, facet)
    of = lambda k: np.array([s[k] for s in C.spots], float)[j]
    other = lambda dx, dy: i != shifted(i + 1, dx, dy) - 1
    joint = wall & (shifted(top, 0, 1) | ~shifted(on, 0, 1)) & shifted(top, 0, -1)                            # one row between two tops is a joint, not a side
    joint |= top & shifted(top, 1, 0) & other(1, 0) & ~rim
    F = dict(on=on, top=top & ~joint, wall=wall & ~joint, facet=facet, rim=rim & ~joint, id=i, joint=joint, x=of('x'), base=of('y'), up=of('up'), w=of('w'), spots=C.spots,
             y=of('y') - of('up'), own=np.random.default_rng(5).uniform(-0.5, 0.5, len(C.spots))[j], area=area)
    _FIELD[art] = F
    return F


def sky(T, P):
    h = P['level']
    T.put(YY < h + 1, 'uk_day', whole(np.interp(YY, *zip(*P['sky'])), 4))
    for x, y, long, up in P['clouds']:                       # long thin cloud, lit cream from the left and below
        u = (XX - x) / long
        thick = up * np.clip(1 - np.abs(2 * u - 1) ** 2.4, 0, 1) * (0.55 + 0.9 * vn(XX, 0 * XX + y, 4.0, 81))
        d = np.round(y - YY)
        T.put((u > 0) & (u < 1) & (d >= 0) & (d < np.round(thick)), 'uk_day', whole(np.where(d == 0, 8.8, 7.2) - 1.4 * u, 2))


def headland(T, P):
    """The dark cliffs across the bay: old lava flows one on another, slanting gullies, and a little frosted green along the top."""
    h = P['level']
    xs, ys = zip(*P['land'])
    top = np.round(np.interp(XX, xs, ys) + 0.5 * (vn(XX / 5.0, 0 * XX, 1.0, 31) - 0.5))
    on = (XX >= xs[0]) & (YY >= top) & (YY < h)
    d = YY - top
    gully = vn(XX + 0.6 * d + 1.6 * vn(XX, YY, 4.0, 38), YY / 9.0, 3.4, 33)
    T.put(on, 'uk_causeway_far', whole(3.2 + 2.0 * (gully > 0.6) - 1.0 * (gully < 0.36) + 0.6 * (vn(XX / 3.0, YY, 1.4, 39) > 0.62), 2))
    T.put(on & (d < 2 + (vn(XX, 0 * XX, 3.0, 35) > 0.6)) & (XX > xs[2]), 'uk_grass', whole(4.8 + 1.6 * (d == 0) - 1.2 * (vn(XX, YY, 2.0, 36) < 0.35), 2))
    T.put(on & (YY == h - 1) & (vn(XX, 0 * XX, 2.2, 37) > 0.55), 'uk_foam', 6.0)


def sea(T, top, p, far=6.0, near=2.6, lift=0.8, seed=2):
    """Open water from the horizon `top` (portland_head_surf.py): one ramp from far to near, long low swells that draw together toward the horizon and roll one place nearer in a loop."""
    q = np.clip(YY - top, 0, None)
    deep = 5.2 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, seed) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, seed + 1) - 0.5)
    roll = np.sin(2 * np.pi * (deep * 0.62 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 3, 12, N - top], [far, far - 0.9, (far + near) / 2 - 0.2, near]) + lift * np.where(roll > 0.45, 1, np.where(roll < -0.5, -0.8, 0))
    T.put(YY >= top, 'uk_swell', whole(s, 2))


# the swell that breaks, at key poses: (pose, row of its crest under its highest point, height in rows, foam, column of its highest point)
WAVE = [(9, 25.5, 1.0, 0, -4), (13, 27.5, 3.0, 0, 0), (17, 30.5, 6.0, 0, 4), (20, 33.5, 9.0, 0.12, 7), (23, 38.5, 11.5, 0.6, 9), (25, 42.5, 12.0, 0.9, 9), (28, 45, 10.5, 1.1, 7), (32, 46.5, 8.5, 1.2, 3), (36, 48.5, 4.6, 1.1, 0), (39, 50, 1.6, 0.8, -2)]


def wave(T, P, p):
    """The green swell: a ridge that comes in aslant out of deep water, the sun showing through its thin shoulder, whitening along the lip where it meets the stone first."""
    q = p if p >= 9 else p + BEATS
    if q > 39:
        return
    ks = [w[0] for w in WAVE]
    row, high, foam, peak = (float(np.interp(q, ks, [w[j] for w in WAVE])) for j in (1, 2, 3, 4))
    ox, oy, kx, ky = P['place']
    c = (XX - ox) / kx
    tall = ky * high * np.exp(-((c - peak) / np.where(c > peak, 21, 26)) ** 2)
    crest = oy + ky * (row - 0.10 * (c - peak)) - 0.75 * tall
    d = YY - np.round(crest)
    on = (d >= 0) & (d < np.round(tall)) & (YY > P['level'] + 1)
    u = d / np.maximum(tall, 1)
    s = 1.9 + (6.4 - 6.6 * np.clip(u, 0, 1) ** 0.7) * np.clip(tall / 6, 0.15, 1) + 1.6 * (vn(XX + 0.6 * d, 0 * YY, 2.2, 5) - 0.5) * (u > 0.12)
    T.put(on, 'uk_swell', whole(np.clip(s, 1.4, 8), 1))
    T.put(on & (d == 0), 'uk_swell', whole(np.clip(5.0 + 0.4 * tall, 0, 8.4), 1))
    if foam > 0:
        lip = (tall >= 1.6) * foam * (0.4 + 0.10 * np.clip(c - peak + 6, 0, 20) + 2.2 * vn(XX + 3 * (p // 2), 0 * XX, 2.8, 9)) * np.clip(tall / 4, 0, 1)
        lip = np.where(vn(XX, 0 * XX, 3.4, 12) + 0.03 * (c - peak) > 1.0 - 1.1 * foam, lip, 0)            # it whitens in pieces, first toward the stone
        T.put((d >= -1) & (d < lip) & on | (d == -1) & (lip > 1.6), 'uk_causeway_spray', whole(np.where(d < 1, 8.4, 7.2) - 0.8 * (vn(XX, YY, 2, 3) > 0.6), 1))


STRUCK = 7                                                 # poses from the strike to frame 0
# the fan of water at its height, by hand: (degrees from upright, minus is seaward; reach in rows), tall and short jets in no order
REACH = [(-88, 8), (-76, 15), (-69, 11), (-58, 18), (-50, 14.5), (-41, 21), (-35, 17), (-24, 25), (-18, 21), (-8, 31), (-2, 27), (4, 29), (11, 20), (19, 26), (25, 21), (33, 16), (43, 20), (52, 13), (62, 16), (74, 9), (88, 7)]
GROWN = [0.20, 0.38, 0.53, 0.65, 0.76, 0.85, 0.93, 1.0, 0.99, 0.95, 0.89, 0.80, 0.69, 0.56, 0.42, 0.28]
WORN = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.05, 0.17, 0.27, 0.36, 0.44, 0.51, 0.59, 0.70, 0.83]
SPRAY = [(-33, 28, 1), (-15, 32, 0), (-4, 33, 0), (12, 29, 0), (25, 29, 1), (46, 24, 0), (-48, 24, 0), (-64, 21, 1), (58, 20, 0)]


def fan(T, P, F, p):
    """The swell bursting on the outer columns (the fan of portland_head_surf.py): jets of unlike reach that lean apart as they climb, one mass low down, fraying to spray at the tips; then it
    wears thin from within and falls. Gold toward the sun on the left, sea-blue on the far side of each jet and in the hollows. Columns nearer than the strike stand before it."""
    q = (p + STRUCK) % BEATS
    if q >= len(GROWN):
        return
    (cx, cy), k = P['strike'], P['fan']
    grown, worn = GROWN[q], WORN[q]
    h = np.clip((cy + 4 * k - YY) / k, 0.01, 99)
    dx = (XX - cx) / k
    bend = 1 + 0.016 * h
    ang, r = np.degrees(np.arctan2(dx / bend, h)), np.hypot(dx, h) - 3
    xs, ys = zip(*REACH)
    far = 26 * (np.interp(ang, xs, ys) / 26) ** P['sharp']
    slope = np.interp(ang - 3, xs, ys) - np.interp(ang + 3, xs, ys)
    xx, yy = 46 + dx, 50 + (YY - cy) / k
    fray = vn(ang / 2.6, r / 7.0, 1.0, 5) - 0.5
    reach = far * grown * (1 + 0.16 * fray) + 1.0 * fray
    on = (r < reach) & (YY <= cy + 5 * k)
    share = np.clip(r / np.maximum(reach, 1), 0, 1)
    lump, lace_ = vn(xx - 0.4 * yy, yy, 3.4, 21), vn(xx, yy * 0.7, 1.9, 11)
    whole_fan = on & ~before(P, F)
    on &= (share < 0.84) | (lace_ > 0.34)
    if worn > 0:
        on &= 0.6 * vn(xx - 0.3 * yy, yy * 0.35, 2.8, 13) + 0.4 * (1 - share) > 0.86 * worn - 0.02
    jet = vn(ang / 7.0, r / 16.0, 1.0, 17)                         # long hollows between one jet and the next
    s = 7.8 - 0.34 * np.clip(slope, 0, 6) * (share > 0.3) + 1.1 * (vn(xx, yy, 4.6, 23) > 0.42) * (XX - cx < 0) * (share > 0.4) * (lump >= 0.42) - 1.3 * (jet < 0.36) * (share > 0.3) - 1.0 * (lump < 0.48) - 1.2 * (lump < 0.34) - 0.8 * (share > 0.9)
    s = s - 0.05 * np.clip((XX - cx) / k, -14, 18) - 2.0 * worn
    on &= ~before(P, F)
    T.put(on, 'uk_causeway_spray', whole(np.clip(s, 2.5, 9.8), 1))
    T.mist = np.where(whole_fan & ~on, 0.55 * (1 - worn) ** 0.7, 0)          # what has thinned out hangs as a mist
    if 4 <= q <= 12:
        for a, out, two in SPRAY:
            z = out * (grown + 0.04) + 1.0 - 1.3 * max(0, q - 8)
            x, y = cx + k * z * 1.25 * np.sin(np.radians(a)), cy + 1 - k * z * np.cos(np.radians(a))
            if y < P['top']:
                continue
            T.dot(x, y, 'uk_causeway_spray', 8.6 - 0.3 * q)
            if two:
                T.dot(x, y + 1, 'uk_causeway_spray', 6.6 - 0.2 * q)


def before(P, F):
    """The columns that stand nearer to us than the place where the wave strikes."""
    return F['on'] & (F['base'] > P['strike'][1] + 1)


def soaked(P, F):
    """How far the breaking wave reaches over each column, 1 at the strike and 0 beyond it, one value a column."""
    (cx, cy), k = P['strike'], P['fan']
    d = np.hypot(F['x'] - cx, 1.7 * (F['y'] - cy - 2))
    return np.where(F['on'], np.clip(1.6 - d / (13 * k) - 0.03 * F['up'], 0, 1), 0)


def stone(T, P, F, p):
    """The columns: level honey tops with a lit far rim, sides in three facets (brown toward the sun, slate to us, dark away from it), dark joints; the low tops wet and shining with the sky."""
    own, top, wall, rim = F['own'], F['top'], F['wall'], F['rim']
    T.put(F['on'], 'uk_causeway', np.where(F['up'] > 12, 3.4, 0.6))                       # the joints, faint along the cliff's edge
    T.put(top, 'uk_causeway', whole(7.0 + 0.9 * own, 2))
    T.put(top & rim, 'uk_causeway', whole(8.3 + 0.8 * own, 2))
    grey = top & (_hash(F['id'], 0 * XX, 13) < 0.11)         # some heads bare grey, most stained with rust
    T.put(grey, 'uk_granite', whole(5.0 + 0.8 * own + 1.2 * rim, 2))
    T.put(wall, 'uk_causeway', np.choose(np.clip(F['facet'], 0, 2), [5.0, 2.8 + 0 * own, 1.0]) + 0.6 * own * (F['facet'] == 1))
    T.lift(wall & (shifted(~F['on'], 0, -1) | shifted(~F['on'], 0, -2)), -1.2)               # black at the water
    q = (p + STRUCK) % BEATS                                 # wet again with each wave, then drying through the rest of the loop
    w = soaked(P, F)
    shine = float(np.interp(q, [0, 6, 12, 18, 25, 32], [0.0, 1.0, 1.0, 0.7, 0.3, 0.0]))
    wet = top & ((w > 0.1) | (F['up'] < 1))
    T.put(wet, 'uk_causeway_wet', whole(4.6 + 0.9 * own + 2.2 * shine * w + 1.2 * rim, 2))


def lace(T, P, F, p):
    """White water round the feet of the columns after the burst and over the lowest heads: patches that spread, part and thin out."""
    q = (p + STRUCK) % BEATS
    much = float(np.interp(q, [1, 4, 7, 10, 15, 20, 24], [0.0, 0.34, 0.55, 0.52, 0.36, 0.2, 0.0]))
    if much <= 0:
        return
    (cx, cy), k = P['strike'], P['fan']
    n = 0.86 * vn((XX - 0.25 * q) / 6.5, YY / 1.5, 1.0, 21) + 0.14 * vn(XX / 2.4, YY, 1.0, 4)
    edge = n + 0.42 * np.hypot((XX - cx) / (24 * k), (YY - cy - 3) / (13 * k)) - 0.12
    flood = F['top'] & (F['up'] < 1) & (2 <= q <= 14)
    wet = (~F['on'] & (YY > P['level'] + 6)) | (flood & ~F['joint'] & (F['area'] > 6))
    T.put(wet & tidy(tidy(edge < much)), 'uk_causeway_spray', whole(np.where(edge < much - 0.16, 8.0, 5.4) - 0.08 * q, 1))
    T.put(~F['on'] & (YY > P['level'] + 6) & (edge >= much) & (edge < much + 0.07), 'uk_swell', 5.0)


# where the water drains, by hand: (pose it starts, its pixels from the top down), broken trickles in the joints between columns, no two of a length
TRICKLES = {
    True: [(4, [(25, 45), (25, 46), (26, 47), (25, 48), (25, 49), (25, 51), (26, 53), (26, 54), (26, 55), (26, 57)]), (6, [(11, 51), (12, 51), (13, 53), (13, 55), (13, 56), (13, 58), (13, 59)]),
           (3, [(18, 37), (18, 38), (18, 40), (18, 41), (16, 44), (16, 45)]), (7, [(34, 50), (33, 53), (33, 54), (33, 56)])],
    False: [(3, [(27, 57), (28, 57), (30, 57), (31, 57), (33, 58), (34, 59), (34, 61), (33, 62)]), (5, [(19, 59), (19, 61), (19, 62)])],
}


def threads(T, art, p):
    """The trickles after the burst, pale sea-blue, drying from the top."""
    for start, path in TRICKLES[art]:
        for n, (x, y) in enumerate(path):
            t = p - start - n / 1.6
            if 0 <= t < 9:
                T.dot(x, y, 'uk_causeway_wet', (8.4, 8.2, 7.8, 7.4, 6.8, 6.0, 5.2, 4.2, 3.2)[int(t)])


# ---- the walkers and the bird: hand-drawn, light from the left
# h hat, s face, H hair, J jacket in the sun, j its shade, b rucksack, t trousers, k boots
WALKERS = {
    'a': ['.hh.', '.sH.', '.Jj.', 'JJjj', 'JJjj', '.Jjj', '.tt.', '.tt.', '.kk.'],
    'b': ['.HH.', '.sH.', '.Jjb', 'JJjb', 'JJjb', '.Jj.', '.tt.', '.t.t', '.k.k'],
    'c': ['.hh.', '.sH.', 'JJj.', 'JJj.', '.Jj.', '.tt.', '.kk.'],
    'd': ['.HH.', '.sH.', '.Jjb', 'JJjb', '.Jj.', '.tt.', '.kk.'],
}
CLOTHES = {
    'a': dict(h=('uk_cloth_teal', 3.4), s=('uk_skin', 7.4), H=('uk_hair', 2.4), J=('uk_cloth_yellow', 6.4), j=('uk_cloth_yellow', 4.0), t=('uk_cloth_navy', 2.4), k=('uk_hair', 1.0)),
    'b': dict(s=('uk_skin', 4.0), H=('uk_hair', 0.8), J=('uk_cloth_red', 6.0), j=('uk_cloth_red', 4.0), b=('uk_cloth_navy', 2.6), t=('uk_hair', 3.4), k=('uk_hair', 0.6)),
}
CLOTHES['c'], CLOTHES['d'] = CLOTHES['a'], CLOTHES['b']
# k black, e the red eye, o the long orange bill, w white, l pink legs; it faces the sea on the left
BIRD = {
    'stand': ['...kk......', 'oookek.....', '...kkk.....', '...kkkkkk..', '...kkkkkkk.', '....wwwkkkk', '....wwwwww.', '.....www...', '.....l.l...', '.....l.l...'],
    'look': ['....kk.....', '.oookek....', '....kk.....', '....kkk....', '...kkkkkk..', '...kkkkkkk.', '....wwwkkkk', '....wwwwww.', '.....www...', '.....l.l...', '.....l.l...'],
    'hop': ['.......kk..', '...kk.kkkw.', 'oookekkkw..', '...kkkkkk..', '...kkkkkkk.', '....wwwkkkk', '....wwwww..', '.....ww....', '......ll...'],
}


def bird_at(p, turn=4):
    """(pose, columns to the right, rows up): it looks up as the swell rises, hops back a step when it breaks, and walks down to its place again in the calm."""
    if 11 <= p < 23:
        return 'stand', 0, 0
    if 23 <= p < 26:
        return 'look', 0, 0
    if 26 <= p < 28:
        return 'hop', 2, 2 + (p == 27)
    if p >= 28 or p < 8:
        return ('look' if 28 <= p or p < 2 else 'stand'), turn, 0
    return 'stand', max(0, turn - 2 * (p - 7) // 2 - 1), 0


BIRD_SMALL = {
    'stand': ['...kkk...', 'oookek...', '...kkkk..', '...kkkkk.', '...wkkkkk', '...wwwww.', '....l.l..', '....l.l..'],
    'look': ['...kkk...', 'oookek...', '...kkk...', '...kkkk..', '...kkkkk.', '...wkkkkk', '...wwwww.', '....l.l..', '....l.l..'],
    'hop': ['......kk.', '...kkkkw.', 'oookekw..', '...kkkkk.', '...wkkkkk', '...wwww..', '....ll...'],
}
BIRD_INK = dict(k=('uk_jackdaw', 1.0), e=('uk_cloth_red', 5.0), o=('uk_causeway_bill', 6.0), w=('uk_gull', 9.0), l=('uk_causeway_bill', 2.8))


def scene(art, p):
    P, F = PLAN[art], field(art)
    T, S = Tones(), Tones()
    sky(T, P)
    sea(T, P['level'], p)
    headland(T, P)
    wave(T, P, p)
    stone(S, P, F, p)
    on = F['on']
    T.step[on] = S.step[on]
    for i, n in enumerate(S.names):
        T.name[on & (S.name == i)] = T.index(n)
    lace(T, P, F, p)
    fan(T, P, F, p)
    threads(T, art, p)
    for name, x, foot in P['walkers']:
        foot = int(np.argmax(F['on'][:, x + 1])) - 1          # on the head they stand on, whatever its height
        T.sprite(WALKERS[name], x, foot, CLOTHES[name])
        if name == 'a' and (p >= 28 or p < 5):              # one points down at the burst
            r = foot - len(WALKERS[name]) + 4
            T.dot(x - 1, r, 'uk_cloth_yellow', 6.4)
            T.dot(x - 2, r + 1, 'uk_skin', 7.4)
    x, foot = P['bird']
    pose, dx, up = bird_at(p, P['hop'])
    T.sprite((BIRD if art else BIRD_SMALL)[pose], x + dx, foot - up, BIRD_INK)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im)
    a = whole(getattr(T, 'mist', np.zeros((N, N))), 8)[..., None]
    return im * (1 - a) + colours('uk_causeway_spray', np.full((N, N), 6.0)) * a


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'swell')


if __name__ == '__main__':
    skies = {'winter day': [(y, pk.shade('uk_day', s)) for y, s in PLAN[False]['sky'][:2]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
