"""hawksbill-crag: a hiker with a flask sits on Hawksbill Crag, a flat beak of sandstone over a valley of copper and gold oaks in the Ozarks, while hawks circle below; Arkansas, the opener, on a 64x64 LED panel.

The picture. The crag comes in from the wooded bluff on the left: one long flat-topped slab of bedded grey sandstone, seen from the side and slightly above, lichen on its top, joints and broken
lips along its edge, each bed under the cap broken off further back than the one above, so that it hangs over empty air. A near oak that still holds its copper leaves and a small red cedar
stand on its root. Past the tip the valley goes away slope behind slope, crown after crown: russet in the shade of the near side, copper and gold where the sun lies along the far side, dark
pines in drifts, a jade thread of creek far down, thin mist over it, and everything paler and bluer with distance.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The hiker sits well back from the tip, lifts the flask's cup, drinks, lowers it and turns to follow a hawk. Hawks
(three in the art, two on the face) circle below the rock, seen from above, the near one passing out of the sun on the rock's side and into it again. A cloud's shadow crosses the slopes, the
mist slides down the valley, and a few leaves of the near oak let go and drift past the rock.

The loop closes without a jump because each hawk flies exactly one whole circle in it, the mist and the steam move by whole waves, the cloud's shadow comes in from beyond the left edge after the
start and is gone past the right one before the end, each leaf falls on through the join and is off the panel before it lets go again, and the hiker is back at rest.

The face. Plain sky holds the clock, nothing moves above row 29, and the slab lies in the lower half with the valley and both hawks under it.

The place. Whitaker Point, called Hawksbill Crag, in the Upper Buffalo Wilderness: sandstone of the Bloyd formation that juts about 9 m out over the valley of Whitaker Creek, some 60 m above its
floor. The valley here is an invented one of that depth, not a survey.

Scale. One pinhole camera per version, its eye level with the hills. Art: f = 100 px a metre at 1 m, horizon on row 13; the rock 15 m away (6.5 px a metre, about 2.5 m thick at its root), the
seated hiker 1.3 m = 8.5 px, drawn 12 rows so that the face reads; the creek 58 m below the eye; oaks 15-20 m tall, 5-7 px across where they are nearest. A red-tailed hawk spans 1.2 m: the big one
is drawn 13 px, true at 9 m from the eye, the others 8-9 px. Face: f = 80, horizon on row 34, the rock at 0.85 of that size.

The sun. Early and low, behind the camera and to the left (`SUN`): it lies along the far slope and leaves the near one in shade.

Set here for the series: the ar_* ramps and the text pairs (see "Set by the opener of Arkansas" in the brief), `land`, `sunlit` and `Valley` (a wooded valley in metres, painted crown by crown in sun
and in shade), `slab`, `oak`, `stroke`, `HAWK`, `hawk` and `lap`, `mist`, `cloud`, `leaves`, `steam`, and the seated hiker."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hawksbill-crag'
FRAMES, SPEED = 48, 200
META = {"title": "The Crag", "category": "nature",
        "description": "Early morning in the Ozarks: a hiker with a warm flask sits on Hawksbill Crag, a beak of sandstone over a valley of copper and gold oaks, while hawks circle below. "
                       "#arkansas #ozarks #pixelart"}
# the series' text pairs: dark for pale morning and day skies, light for dusk, lamplight and night
TEXT = ('#081640', '#4C0C2A')
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    # ---- skies
    # dawn: slate blue (0-2), grey-blue (3-5), rose grey (6), peach haze (7-10)
    'ar_dawn': pk.make_ramp(['#33456A', '#5C7296', '#8C9EB8', '#C2B8BA', '#F0CCAA', '#FFEBCB']),
    # a soft hazy morning blue going to cream gold
    'ar_day': pk.make_ramp(['#33527A', '#5880A6', '#86AAC6', '#B6CBD2', '#E8DCC0', '#FFF1D2']),
    # low gold: mauve grey (0-2), amber (4-5), honey (6-8), cream (9-10)
    'ar_honey': pk.make_ramp(['#46465E', '#80717A', '#BC9878', '#E6B872', '#FAD896', '#FFF1CC']),
    # dusk: slate violet overhead (0-5), rose (6-7), coral at the horizon (8-9)
    'ar_dusk': pk.make_ramp(['#17193A', '#2A2C56', '#484674', '#7C5E86', '#CE7C78', '#FBB888']),
    # night: blue-black (0-3), slate blue (4-7), star and lamp haze (8-10)
    'ar_night': pk.make_ramp(['#080C1E', '#101A36', '#1C2C52', '#34486E', '#667A98', '#C6CCD0']),
    # mist: blue in shade, gold cream where the sun is in it
    'ar_mist': pk.make_ramp(['#46587A', '#6C82A2', '#98AABE', '#C4C8C8', '#EADCC2', '#FFF3DA']),
    # ---- trees
    # oaks that hold their leaves: plum shade (0-2), russet (3-4), copper (5-7), gold edge (8-10)
    'ar_oak': pk.make_ramp(['#26203C', '#4E2E40', '#883F34', '#C0652F', '#EA9C48', '#FFDC92']),
    # hickory gold, the last leaves
    'ar_hickory': pk.make_ramp(['#2A2440', '#5C3E48', '#A06C38', '#D2A038', '#F2CC64', '#FFF0B4']),
    # far forest: blue haze in its shade, dusty rose copper, peach where the sun lies on it
    'ar_far': pk.make_ramp(['#3E5074', '#5F7494', '#8A93A4', '#B89C90', '#DEB68E', '#F8DEB4']),
    'ar_pine': pk.make_ramp(['#0E1C2A', '#183440', '#2A5048', '#4A6E4A', '#829258', '#C6C286']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    # leaves on the ground and in the air: brown, copper, pale gold
    'ar_leaf': pk.make_ramp(['#2C1C2A', '#5C3230', '#965030', '#CE8038', '#F0B45C', '#FFE6A6']),
    # ---- stone
    # sandstone and limestone bluffs: slate violet shade (0-3), warm grey (4-6), honey cream (7-10)
    'ar_bluff': pk.make_ramp(['#24263C', '#444860', '#6E6C76', '#A2947E', '#D8C098', '#FCEBC4']),
    # what water leaves on a bluff: near black, rust, ochre
    'ar_stain': pk.make_ramp(['#1A1824', '#36303A', '#64463C', '#966240', '#C49260', '#EACA98']),
    # lichen on rock: grey green to pale celadon
    'ar_lichen': pk.make_ramp(['#26323A', '#46584E', '#707E62', '#9CA67C', '#C8CC9E', '#EEECC8']),
    # flowstone by lamplight: umber, amber, cream
    'ar_flowstone': pk.make_ramp(['#1C1420', '#46302C', '#805838', '#B88A56', '#E4C088', '#FFF0CC']),
    'ar_brick': pk.make_ramp(['#28182C', '#542C3A', '#86463E', '#B26C50', '#D89C76', '#F6D2AC']),
    'ar_plaster': pk.make_ramp(['#363A54', '#666A80', '#9C9A9C', '#CCBEA8', '#EED8B0', '#FFF2D6']),
    'ar_slate': pk.make_ramp(['#121826', '#263044', '#424E62', '#687280', '#9CA09E', '#D8D0BC']),
    # ---- ground
    'ar_hay': pk.make_ramp(['#30304A', '#625650', '#987C50', '#C8A45C', '#E8CC86', '#FFF0C0']),
    'ar_grass': pk.make_ramp(['#17262E', '#30483E', '#566A46', '#868C52', '#BEB674', '#ECE0AC']),
    # ploughed earth, grey green
    'ar_furrow': pk.make_ramp(['#20262E', '#3C4644', '#62685A', '#8E8E72', '#BCB490', '#E8DCB8']),
    'ar_gravel': pk.make_ramp(['#2A2E3E', '#50545E', '#7E7C7A', '#AEA490', '#D8C8A6', '#F8EACA']),
    # ---- water
    # a jade river under bluffs, the sky in it at 8-10
    'ar_jade': pk.make_ramp(['#0C2632', '#16444A', '#2A6A62', '#549280', '#98BEA2', '#DEEACA']),
    # a still plunge pool: bottle green, slate, pale
    'ar_pool': pk.make_ramp(['#0E1E28', '#1C383E', '#38585A', '#64807A', '#A2B2A0', '#E2E2CA']),
    # flooded timber: brown black water, gold ripples
    'ar_timber': pk.make_ramp(['#141420', '#2C2630', '#54423C', '#8C6844', '#D2A05C', '#FFE0A0']),
    # the river at night
    'ar_river': pk.make_ramp(['#060A1A', '#0E1830', '#1A2C4A', '#344C6A', '#6C849A', '#C6D0D0']),
    'ar_foam': pk.make_ramp(['#3A5068', '#688496', '#9CB2B8', '#CCD6D0', '#EEEADA', '#FFFAEA']),
    'ar_steam': pk.make_ramp(['#3E4868', '#6A7694', '#9CA4B4', '#CEC8C2', '#F2DEBC', '#FFF6E2']),
    # ---- made things
    'ar_wood': pk.make_ramp(['#1A1622', '#382C32', '#5E4A40', '#8C6E50', '#BE9C6E', '#ECD4A2']),
    # planed instrument wood, honey and satin
    'ar_maple': pk.make_ramp(['#3A2028', '#743E2A', '#B06C34', '#DEA050', '#F6CE84', '#FFF0C8']),
    'ar_iron': pk.make_ramp(['#0C0E18', '#1E222E', '#363C46', '#585E64', '#8C8A82', '#CEC2A4']),
    # a weathered barn: grey brown boards with old red left in them
    'ar_barn': pk.make_ramp(['#221620', '#46282E', '#744038', '#A0644E', '#C89878', '#EED0AC']),
    # the mill's red
    'ar_millred': pk.make_ramp(['#280E20', '#5C1828', '#982A2A', '#C84C36', '#EA8A60', '#FFCCA2']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    # lamps and lit windows: dim (0-3), amber (4-6), bright (7-10)
    'ar_lamp': pk.make_ramp(['#38202E', '#80442E', '#CC7C30', '#FAB648', '#FFDE8E', '#FFF8E0']),
    'ar_paint_blue': pk.make_ramp(['#162040', '#28426C', '#446C98', '#7498B4', '#AEC6CE', '#E8EEE4']),
    'ar_paint_green': pk.make_ramp(['#12242A', '#224840', '#3C6E56', '#6C9670', '#AAC29A', '#E6ECCA']),
    'ar_paint_rose': pk.make_ramp(['#36223A', '#6C4256', '#A66A72', '#D2988A', '#F0C4AA', '#FFE8D2']),
    # ---- living things
    # elk: dark neck and legs (1-3), tan body (5-7), pale rump (8-10)
    'ar_elk': pk.make_ramp(['#1E1620', '#42302E', '#6E5038', '#A27C50', '#D0AC7C', '#F4E2BC']),
    # hawk: dark wingtips (0-2), warm brown (3-5), rufous tail and sunlit back (6-7), cream (9-10)
    'ar_hawk': pk.make_ramp(['#181220', '#38262C', '#6C4632', '#A66E42', '#DCA668', '#FCE6B8']),
    'ar_mallard_head': pk.make_ramp(['#08181E', '#0E3232', '#165648', '#2E805E', '#6EB082', '#C4E2B2']),
    'ar_duck': pk.make_ramp(['#16141E', '#362A2C', '#604A3A', '#8E7050', '#C2A680', '#F0E2C4']),
    'ar_heron': pk.make_ramp(['#161C2C', '#303C50', '#526274', '#7E8E9A', '#B2BCBC', '#EAE6D6']),
    'ar_kingfisher': pk.make_ramp(['#12203A', '#1E3E62', '#346690', '#6494B0', '#A8C4CC', '#F0F0E4']),
    'ar_raccoon': pk.make_ramp(['#121218', '#2A2A32', '#4C4A4E', '#767068', '#AAA08C', '#E6DCC2']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'ar_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'ar_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'ar_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'ar_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'ar_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'ar_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
})
FINE = ('ar_dawn', 'ar_day', 'ar_honey', 'ar_dusk', 'ar_night', 'ar_mist', 'ar_far', 'ar_jade', 'ar_pool', 'ar_timber', 'ar_river', 'ar_foam', 'ar_steam')   # quarter steps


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



# ---- the camera and the sun

class Camera:
    """A pinhole at the eye, looking level: f px a metre at 1 m; the horizon on row `horizon`; the eye `eye` m above Y = 0; the axis on column cx. World: X right, Y up, Z away.
    `mirrored(level)` is the same eye's view of the world turned upside down about still water at Y = level: what the water shows."""

    def __init__(self, f, horizon, eye=1.7, cx=31.5, flip=None):
        self.f, self.h, self.eye, self.cx, self.flip = f, horizon, eye, cx, flip

    def mirrored(self, level):
        return Camera(self.f, self.h, self.eye, self.cx, flip=level)

    def up(self, y):
        return y if self.flip is None else 2 * self.flip - y

    def row(self, y, z):
        return self.h - self.f * (self.up(y) - self.eye) / z

    def col(self, x, z):
        return self.cx + self.f * x / z

    def per(self, z):
        return self.f / z

    def ground(self, y=0.0):
        """The world (X, Z) of level ground at height y seen by each pixel; Z is huge at and above the horizon."""
        d = np.maximum(YY - self.h, 1e-3)
        z = self.f * (self.eye - y) / d
        return (XX - self.cx) * z / self.f, z


# ---- the sun and the valley

# early sun: low, behind us and to the left; it lies along the far slope and leaves the near one in shade
SUN = np.array([-0.62, 0.40, -0.675])


def axis(z):
    """Where the creek runs, metres right of the view's middle, at z metres away: it winds."""
    return np.interp(z, [40, 100, 125, 150, 175, 205, 250, 300, 360, 440, 600, 800, 1100, 1700], [4, 10, 19, 31, 31, 24, 27, 45, 52, 60, 98, 100, 120, 210])


def bed(z):
    """The creek's height below the eye, metres: 60 under the rock, falling away down the valley."""
    return np.interp(z, [0, 90, 200, 500, 1700], [-58, -64, -78, -100, -125])


def land(x, z):
    """The ground's height at (x, z): a wooded valley cut into a level plateau, its sides thrown into spurs and hollows."""
    d = x - axis(z)
    right = d > 0
    spur = np.where(right, 46 * np.sin(z / 52.0 + 0.9) + 14 * np.sin(z / 23.0 + 1.0), 34 * np.sin(z / 70.0 + 3.3) + 10 * np.sin(z / 31.0))
    spur = spur * np.interp(z, [100, 300, 1000], [0.55, 1.0, 1.9]) + 5 * np.sin(z / 11.0 + x / 24)
    run = np.where(right, 128, 112) * np.interp(z, [100, 400, 1500], [0.85, 1.0, 1.9])
    t = np.clip((np.abs(d) - 9 - 0.45 * np.clip(spur, 0, 90)) / np.maximum(run - 0.6 * spur, 30), 0, 1)
    rise = 0.70 * t + 0.30 * t * t * (3 - 2 * t)
    top = np.where(right, 9, 3) + 5 * np.sin(x / 90.0 + z / 160.0) + 3 * np.sin(z / 70.0)
    return bed(z) + rise * (top - bed(z))


def normal(x, z, e=4.0):
    gx = (land(x + e, z) - land(x - e, z)) / (2 * e)
    gz = (land(x, z + e) - land(x, z - e)) / (2 * e)
    k = np.sqrt(gx * gx + gz * gz + 1)
    return -gx / k, 1 / k, -gz / k


def sunlit(x, y, z):
    """0..1: how far the sun reaches a crown at (x, y, z) over the land between."""
    out = np.ones(np.shape(x))
    for s in (12, 20, 30, 42, 56, 72, 92, 116, 146):
        gap = y + SUN[1] * s - (land(x + SUN[0] * s, z + SUN[2] * s) + 12)
        out = np.minimum(out, np.clip(0.5 + gap / 10.0, 0, 1))
    return out


HAZE = 640.0


class Valley:
    """The forest and the creek under one camera, painted once: `sun` and `shade` are the same picture with and without direct light, `X`, `Y`, `Z` each pixel's place in the world."""

    def __init__(self, cam, seed=4, drift=(1, 21)):
        self.cam, self.drift = cam, drift
        self.X = np.zeros((N, N))
        self.Y = np.zeros((N, N))
        self.Z = np.full((N, N), 1e5)
        self.a = Tones()                                   # in the sun
        self.b = Tones()                                   # in a cloud's shadow
        self.ground()
        self.crowns(seed)
        self.creek()

    def put(self, m, name, step, shade, x, y, z):
        self.a.put(m, name, step)
        self.b.put(m, name, shade)
        self.X[m], self.Y[m], self.Z[m] = x, y, z

    def ground(self):
        cam, z0 = self.cam, 58.0
        hit = np.zeros((N, N), bool)
        zs = np.geomspace(z0, 1500, 420)
        dx, dy = (XX - cam.cx) / cam.f, (cam.h - YY) / cam.f
        for z in zs:
            h = land(dx * z, z)
            m = ~hit & (dy * z + cam.eye <= h)
            self.X[m], self.Y[m], self.Z[m] = (dx * z)[m], h[m], z
            hit |= m
        self.hit = hit
        d = np.abs(self.X - axis(self.Z))
        for t in (self.a, self.b):
            t.put(hit, 'ar_oak', 2.0)
        bank = hit & (d < 6)
        self.a.put(bank, 'ar_gravel', 4.0)
        self.b.put(bank, 'ar_gravel', 2.8)

    def creek(self):
        """The creek far down: a thread of jade and sky glints that shows between the crowns and is lost behind them."""
        at = {}
        for z in np.geomspace(112, 215, 200):
            x = axis(z)
            c, r = int(round(self.cam.col(x, z))), int(round(self.cam.row(bed(z), z)))
            if 0 <= c < N - 1 and 0 <= r < N and vn(np.array(z / 9.0), np.array(0.0), 1.0, 91) >= 0.22:
                at[c, r] = (x, bed(z), z)
                if z < 165:
                    at[c + 1, r] = at[c, r]
        if len(at) < 6:                                    # too little of it in view to read as water
            return
        for (c, r), q in at.items():
            m = np.zeros((N, N), bool)
            m[r, c] = True
            self.put(m, 'ar_jade', 6.4 + 1.8 * (r % 3 == 0), 4.8, *q)

    def crowns(self, seed):
        cam = self.cam
        rng = np.random.default_rng(seed)
        z, rows = 1500.0, []
        while z > 56:
            sp = max(9.0, z * 0.0205)                      # far away one mark is a clump of trees
            half = z * 40 / cam.f + 20
            xs = np.arange(-half, half, sp) + rng.uniform(0, sp)
            xs = xs + rng.uniform(-0.42, 0.42, len(xs)) * sp
            zz = z + rng.uniform(-0.45, 0.45, len(xs)) * sp
            rows.append(np.stack([xs, zz, np.full(len(xs), sp), rng.uniform(0, 1, len(xs)), rng.uniform(0, 1, len(xs)), rng.uniform(0, 1, len(xs))], 1))
            z -= sp * 0.80
        T = np.concatenate(rows)
        x, z = T[:, 0], T[:, 1]
        keep = np.abs(x - axis(z)) > np.interp(z, [100, 400, 900], [8.0, 8.0, 4.0]) + 0.1 * T[:, 2]
        T, x, z = T[keep], x[keep], z[keep]
        y = land(x, z)
        nx, ny, nz = normal(x, z)
        face = np.clip((nx * SUN[0] + ny * SUN[1] + nz * SUN[2]) / 0.75, -0.2, 1)
        lit = sunlit(x, y + 8, z) * np.clip(face * 1.3, 0, 1)
        stand = vn(x, z, 38.0, self.drift[0])                          # pines and gold hickories stand in drifts
        gold = vn(x + 300, z, 34.0, self.drift[1])
        order = np.argsort(-z, kind='stable')
        for i in order:
            sp, r1, r2, r3 = T[i, 2:]
            px = cam.f / z[i]
            loose = 0.24 if z[i] < 300 else 0.10
            if stand[i] + loose * (r1 - 0.5) > 0.76 or (r3 > 0.955 and z[i] < 190):
                self.pine(x[i], y[i], z[i], px, sp, lit[i], r2)
            else:
                name = 'ar_hickory' if gold[i] + 0.18 * (r1 - 0.5) > 0.70 + 0.35 * (1 - lit[i]) else 'ar_oak'
                self.oak(name, x[i], y[i], z[i], px, sp, lit[i], r2, r3)

    def oak(self, name, x, y, z, px, sp, lit, r2, r3):
        cam = self.cam
        rad = sp * (0.66 + 0.22 * r2) * px
        cx, cy = cam.col(x, z), cam.row(y + 9 + 3 * r3, z)
        if cx < -rad - 1 or cx > N + rad or cy - rad > N:
            return
        x0, x1 = int(max(0, cx - rad - 1)), int(min(N, cx + rad + 2))
        y0, y1 = int(max(0, cy - rad - 1)), int(min(N, cy + rad * 1.5 + 2))
        if x0 >= x1 or y0 >= y1:
            return
        u, v = (XX[y0:y1, x0:x1] - cx) / max(rad, 0.6), (YY[y0:y1, x0:x1] - cy) / max(rad * 0.82, 0.6)
        edge = 1.0 + (0.30 * (vn(XX[y0:y1, x0:x1], YY[y0:y1, x0:x1], 1.9, int(r2 * 999)) - 0.5) if rad > 1.6 else 0)
        on = u * u + v * v < edge * edge
        # a dome lit from the upper left, with two or three billows of its own when it is near
        local = np.clip(-0.62 * u - 0.78 * v, -1, 1)
        if rad > 2.4:
            local = local + 0.9 * (vn(XX[y0:y1, x0:x1] + 7 * r3, YY[y0:y1, x0:x1], 2.1, int(r3 * 997)) - 0.5)
        tone = (1.4 if z < 300 else 0.8) * (r3 - 0.5)
        sun = 3.1 + lit * (1.6 + 2.5 * local) + (1 - lit) * (0.9 * local - 1.2) + tone * (0.4 + 0.6 * lit)
        if rad > 1.9:                                      # its shaded foot, against the crown in front of the next
            foot = on & (0.5 * u + 0.85 * v > 0.45)
            sun = np.where(foot, sun - 1.7, sun)
        dim = 2.5 + 0.8 * local + 0.4 * tone
        self.stamp(on, (y0, y1, x0, x1), name, sun, dim, x, y, z)

    def pine(self, x, y, z, px, sp, lit, r2):
        cam = self.cam
        tall, wide = (15 + 6 * r2) * px, max(0.62, 3.7 * px)
        cx, foot = cam.col(x, z), cam.row(y, z)
        top = foot - tall
        x0, x1 = int(max(0, cx - wide - 1)), int(min(N, cx + wide + 2))
        y0, y1 = int(max(0, top)), int(min(N, foot + 1))
        if x0 >= x1 or y0 >= y1:
            return
        u, v = XX[y0:y1, x0:x1] - cx, (YY[y0:y1, x0:x1] - top) / max(tall, 1)
        w = wide * np.minimum(0.16 + 1.7 * v, 1.0) * (1 + (0.35 * np.sin(YY[y0:y1, x0:x1] * 2.1 + r2 * 9) if wide > 1.6 else 0))
        on = np.abs(u) < np.maximum(w, 0.5)
        local = np.clip(-u / wide, -1, 1)
        self.stamp(on, (y0, y1, x0, x1), 'ar_pine', 2.5 + 0.8 * r2 + 0.8 * local + lit * (0.8 + 1.4 * local), 1.9 + 0.6 * r2 + 0.5 * local, x, y, z)

    def stamp(self, on, win, name, sun, dim, x, y, z):
        y0, y1, x0, x1 = win
        for t, s in ((self.a, sun), (self.b, dim)):
            t.step[y0:y1, x0:x1][on] = np.clip(s, 0, 10)[on]
            t.name[y0:y1, x0:x1][on] = t.index(name)
        self.X[y0:y1, x0:x1][on], self.Y[y0:y1, x0:x1][on], self.Z[y0:y1, x0:x1][on] = x, y + 8, z
        self.hit[y0:y1, x0:x1][on] = True

    def pictures(self):
        """The valley in colour, in the sun and in cloud shadow, with the haze of its distance laid over it."""
        out = []
        t = 1 - np.exp(-np.maximum(self.Z - 90, 0) / HAZE)
        t = np.round(np.clip(t, 0, 0.93) * 14) / 14
        glow = np.clip(1.0 - (XX + 0.4 * YY) / 80.0, 0, 1)[..., None]
        haze = colours('ar_day', whole(4.4 + 2.0 * t + 0.8 * glow[..., 0], 4))
        for tones, dark in ((self.a, 0.0), (self.b, 0.12)):
            im = np.zeros((N, N, 3))
            tones.lay(im)
            out.append(im * (1 - t[..., None]) + haze * (1 - dark) * t[..., None])
        return out


# ---- the rock

BACK = [(-4, 22.6), (8, 23.4), (18, 24.6), (30, 25.4), (40, 26.6), (47, 27.6), (50, 28.8)]        # the slab's far edge, seen from slightly above
FRONT = [(-4, 30.0), (10, 30.4), (22, 31.4), (34, 31.2), (44, 30.4), (48, 30.0), (51, 29.0)]      # its near edge
# the beds under the near edge: how thick, how far out each one still reaches, its tone
BEDS = [(4.6, 50.4, 4.8), (3.2, 46.5, 4.4), (5.2, 37.0, 4.1), (3.4, 25.5, 3.4), (5.6, 17.5, 3.1), (60, 7.5, 2.6)]
CRACKS = [(0, 34.5, 0.35), (1, 36.0, 0.30), (2, 23.0, -0.5), (2, 9.5, 0.45)]


def slab(T, ox=0.0, oy=0.0, k=1.0):
    """Hawksbill Crag: a flat-topped slab of bedded sandstone reaching out of the bluff on the left, each bed under the cap broken off further back than the one above. (ox, oy) moves it, k scales it."""
    x, y = (XX - ox) / k, (YY - oy) / k
    back, front = curve(BACK, x), curve(FRONT, x)
    wob = 0.9 * (vn(x, 0 * x, 5.0, 3) - 0.5)
    top = (y >= back + wob) & (y < front) & (x < 50.4)
    grain = vn(x / 7.0, y / 1.1, 1.0, 11) - 0.5
    T.put(top, 'ar_bluff', whole(7.4 + 1.8 * grain - 0.09 * (y - back), 2))
    # lichen in a few patches, the far rim catching the sun, joints running across the top
    lich = vn(x / 5.0, y / 1.5, 1.0, 23)
    T.put(top & (lich > 0.70), 'ar_lichen', whole(6.6 + 1.5 * grain, 2))
    for x0, sl in ((17.0, 1.1), (38.5, 0.8), (45.0, 0.9)):
        j = top & (np.abs(x - x0 - sl * (y - front)) < 0.55 / k) & (y > back + 0.9)
        T.put(j, 'ar_bluff', 4.6)
    y0 = front
    for i, (thick, reach, tone) in enumerate(BEDS):
        end = reach - 0.35 * (y - y0) + 1.4 * (vn(y * 1.0, 0 * y + i, 1.6, 31) - 0.5)
        y1 = y0 + thick * (1 + 0.22 * np.sin(x / 9.0 + i * 1.7))
        on = (y >= y0) & (y < y1) & (x < end)
        g = vn(x / 8.0, y / 2.6, 1.0, 41 + i) - 0.5
        run = vn(x / 6.0, 0 * x + i, 1.0, 47)                          # where a bed's lip stands proud, and where two beds run together
        s = tone + 1.5 * g + 0.8 * (vn(x + 1.5 * (y - y0), 0 * x, 4.0, 51 + i) - 0.5)
        s = np.where((y < y0 + 1.0 / k) & (run > 0.42), tone + (1.3 - 0.15 * i if i else 0.5), s)
        s = np.where((y >= y1 - 1.0 / k) & (run < 0.62), tone - 1.4, s)
        s = np.where((y >= y1 - 1.0 / k) & (x > end - 7), tone - 2.0, s)
        s = np.where(x > end - 1.3 / k, s - 1.4, s)                    # the broken end faces away from the sun
        T.put(on, 'ar_bluff', whole(s, 2))
        for b, x0, sl in CRACKS:
            if b == i:
                T.put(on & (np.abs(x - x0 - sl * (y - y0)) < 0.5 / k), 'ar_bluff', max(0.8, tone - 2.4))
        y0 = y1


# ---- the wooded root of the rock

# billows of the near oak: (x, y, radius), back ones first
OAK = [(-2, 3, 5.5), (5, 0, 5.0), (11, 3, 4.2), (1, 9, 5.0), (9, 8, 4.2), (15, 6.5, 2.8), (-2, 14, 4.0), (5, 13, 3.6), (12.5, 11.5, 2.6)]
LIMBS = [((4.6, 26), (5.0, 18), (6.4, 11), (9.5, 5)), ((5.0, 19), (2.6, 14), (0.5, 9), (-1, 3)), ((5.8, 14), (10, 10.5), (14, 7.5))]


def stroke(T, pts, name, step, width=1):
    """A limb through (x, row) points, `width` pixels thick at its start and one at its end."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for t in np.linspace(0, 1, n):
            T.dot(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, name, step)
            if width > 1:
                T.dot(x0 + (x1 - x0) * t + 1, y0 + (y1 - y0) * t, name, step - 1.6)


def oak(T, ox, oy, k, billows, limbs):
    """A near oak that still holds its leaves: a dark body, then billows lit on the upper left, broken by gaps where the sky and its limbs show."""
    x, y = (XX - ox) / k, (YY - oy) / k
    for i, pts in enumerate(limbs):
        stroke(T, [(ox + k * a, oy + k * b) for a, b in pts], 'ar_bark', 3.4, 2 if i == 0 else 1)
    leaf = vn(x, y, 1.7, 71)
    for i, (cx, cy, r) in enumerate(billows):
        d = np.hypot((x - cx) / r, (y - cy) / (0.86 * r))
        on = d < 0.80 + 0.55 * (leaf - 0.35)
        light = -0.60 * (x - cx) / r - 0.74 * (y - cy) / r
        s = 4.7 + 2.3 * light + 2.2 * (vn(x + 9 * i, y, 1.5, 73) - 0.5)
        T.put(on & (leaf > 0.17), 'ar_oak', whole(s, 2))


# a small red cedar bent by the wind, on the rock's root
CEDAR = ['....Gg..',
         '...GGgg.',
         '..Gg.t..',
         'GGGgt...',
         '.ggg.tGg',
         '....tGGgg',
         '..GGt.g.',
         '.GGggt..',
         '....t...',
         '...tt...']
CEDAR_INK = dict(G=('ar_pine', 5.4), g=('ar_pine', 3.4), t=('ar_bark', 3.0))


# ---- the hiker

REST = ['..KKk........',
        '.wwwWW.......',
        '.hhsSS.......',
        '.hhseS.......',
        '..sSSSn......',
        '...jcc.......',
        '..jjJJ..C....',
        '.jjjJJJgPPp..',
        '.jjjdjjPPpPp.',
        '.djjjjPPp.Pp.',
        '..pppPPp..Ppb',
        '..ppppp...bbb']
HIKER = {
    'rest': REST,
    'lift': REST[:5] + ['...jccgC.....', '..jjJJJg.....', '.jjjJJJ.PPp..'] + REST[8:],
    'drink': ['.KKk.........', 'wwwWW........', '.hhsSS.......', '.hhseSCC.....', '..sSSSCg.....', '...jccJg.....', '..jjJJJJ.....', '.jjjJJ..PPp..'] + REST[8:],
    # looking down over the edge after a hawk, then round toward us as it comes by
    'down': ['.............', '...KKk.......', '..wwwWW......', '..hhsSS......', '..hhseS......', '..jsSSSn.....'] + REST[6:],
    'turn': ['..KKKk.......', '.wwwwWW......', '.hhsSSs......', '.hhseSe......', '..ssSnS......'] + REST[5:],
}


INK = dict(k=('ar_cloth_yellow', 3.6), K=('ar_cloth_yellow', 5.0), w=('ar_white', 7.6), W=('ar_white', 6.0),       # a knit cap with a pale cuff: in one plain yellow it was a hard hat
           h=('ar_hair', 1.4), s=('ar_skin', 4.4), S=('ar_skin', 5.6), n=('ar_skin', 6.0), e=('ar_hair', 0.2), c=('ar_cloth_plum', 4.6),
           d=('ar_cloth_teal', 2.4), j=('ar_cloth_teal', 3.4), J=('ar_cloth_teal', 5.2), g=('ar_skin', 5.0), C=('ar_white', 8.4), p=('ar_cloth_navy', 2.0), P=('ar_denim', 4.2), b=('ar_bark', 3.6))
# a small rucksack leaning on its own weight, and the flask beside it
PACK = ['..dd...', '.rRRr..', 'rRRRrr.', 'rrrrrd.', 'rRRrdd.', 'rrrrdd.', '.rrrd..']
FLASK = ['mm', 'Ss', 'Ss']
PACK_INK = dict(r=('ar_cloth_red', 3.2), R=('ar_cloth_red', 4.8), d=('ar_cloth_red', 1.8), m=('ar_white', 6.6), S=('ar_paint_blue', 6.4), s=('ar_paint_blue', 4.0))
STORY = ['rest'] * 4 + ['down'] * 7 + ['rest'] * 3 + ['lift'] + ['drink'] * 5 + ['lift'] + ['rest'] * 4 + ['turn'] * 5 + ['rest'] * 2


# ---- the hawks

# red-tailed hawks gliding below us, seen from above, hand drawn: N flies away from us, S toward us, W, NW and SW to the left; the other three are mirrored. The wing's lit front edge (L),
# dark flight feathers (d), back (b), head (h), rufous tail (r) and its dark band (t). In every view one wing is higher or longer than the other: they are banking into their circle.
HAWK = {
    'N': ['..........LL.',
          '.......LLLLd.',
          '.....hLLLddd.',
          '...LLbbLdd...',
          '.LLLLbbdd....',
          'LLdddbr......',
          '.dd..rrr.....',
          '.....ttt.....'],
    'S': ['.....ttt.....',
          '.ddd.rrr.....',
          'dddddbr......',
          'LLLLdbbdd....',
          '..LLLbbLdddd.',
          '.....hLLLLddd',
          '........LLLLd',
          '...........L.'],
    'W': ['.....Ld....',
          '....LLd....',
          '....Ldd....',
          '...LLd.....',
          '.hLbbbbrrt.',
          '..hLbbbrrt.',
          '...LLbd....',
          '...LLLdd...',
          '....LLddd..',
          '.....LLdd..',
          '......LLd..'],
    'NW': ['.........LL.',
           '........LLd.',
           '.......LLdd.',
           '..hh..LLdd..',
           '..hLbLLdd...',
           '...LbbLd....',
           '..LLbbbrr...',
           '.LLdddbrrt..',
           'LLddd..tt...',
           'Ldd.........'],
    'SW': ['LL......tt..',
           'LLdd...rrt..',
           '.LLddd.rr...',
           '..LLddbbr...',
           '...LLbbbd...',
           '...hLbLdd...',
           '..hh.LLddd..',
           '......LLddd.',
           '.......LLLd.',
           '.........LL.'],
    'n': ['.......LL',
          '....LLLd.',
          '..LhbLd..',
          'LLLbbd...',
          '.dd.rr...'],
    's': ['.dd.rr...',
          'ddLbbd...',
          '.LLhbLLd.',
          '....LLLLd',
          '.......L.'],
    'w': ['.....Ld',
          '...LLBd',
          '..LLBd.',
          'hLbbbrr',
          '..LLBd.',
          '...LLBd',
          '....LLd'],
    'nw': ['.......L.',
           '.....LLd.',
           '...LLLd..',
           '..hbbd...',
           '.LLbbr...',
           'LLLd.rr..',
           'Ldd......'],
    'sw': ['Ldd......',
           'LLLd.rr..',
           '.LLbbr...',
           '..hbbd...',
           '...LLLd..',
           '.....LLd.',
           '.......L.'],
}
HEADINGS = (('W', True), ('NW', True), ('N', False), ('NW', False), ('W', False), ('SW', False), ('S', False), ('SW', True))      # from the right, anticlockwise


def hawk(T, x, y, heading, big, shade=0.0):
    """One hawk with the middle of its back at (x, y); `heading` in turns anticlockwise from the right; `shade`: steps darker while it is out of the sun."""
    name, flip = HEADINGS[int(np.floor(heading * 8 + 0.5)) % 8]
    rows = HAWK[name if big else name.lower()]
    if flip:
        rows = [q[::-1] for q in rows]
    at = [(i, j) for j, q in enumerate(rows) for i, ch in enumerate(q) if ch == 'b']
    x0 = int(round(x - np.mean([i for i, _ in at])))
    foot = int(round(y - np.mean([j for _, j in at]))) + len(rows) - 1
    ink = dict(L=('ar_hawk', 8.0), b=('ar_hawk', 5.2), B=('ar_hawk', 4.6), d=('ar_hawk', 2.6), D=('ar_hawk', 2.6), h=('ar_hawk', 9.0), r=('ar_oak', 6.6), t=('ar_hawk', 2.0))
    T.sprite(rows, x0, foot, {c: (n, max(0.6, st - shade * (0.3 + st / 12))) for c, (n, st) in ink.items()})


def lap(spec, p):
    """Where a circling hawk is at pose p and its heading: (cx, cy, rx, ry, phase, big). One whole circle a loop."""
    cx, cy, rx, ry, ph, big = spec
    a = 2 * np.pi * (p / BEATS + ph)
    return cx + rx * np.cos(a), cy - ry * np.sin(a), (p / BEATS + ph + 0.25) % 1.0, big


# ---- the plan of each version

PLAN = {
    True: dict(cam=(100.0, 13, 0.0), slab=(0, 0, 1.0), hiker=(21, 29), pack=(13, 28), flask=(36, 29), oak=(0, 0, 1.0), cedar=(6, 24),
               leaves=[(13, 11, 1.9, 0.75, 3), (15, 7, 2.2, 0.9, 6), (12, 14, 2.0, 0.7, 11), (14, 9, 2.1, 0.95, 15), (16, 12, 1.8, 0.8, 9)],
               hawks=[(37, 53, 15, 6.6, 0.60, True), (54, 37, 5, 3.4, 0.625, False), (36, 53, 14, 6.2, 0.10, False)], shade=26, sky=[(0, 3.4), (4, 4.6), (8, 6.4), (12, 8.0)]),
    False: dict(cam=(80.0, 34, 0.0), slab=(-3, 14, 0.85), hiker=(14, 39), pack=(6, 38), flask=(29, 39), oak=(-6, 17, 0.8), cedar=(-2, 34),
                leaves=[(5, 33, 1.0, 1.5, 3), (7, 31, 1.2, 1.3, 7), (4, 34, 1.3, 1.6, 12), (6, 32, 0.9, 1.4, 15)],
                hawks=[(34, 56, 13, 4.0, 0.60, True), (53, 46, 5, 3.0, 0.5625, False)], shade=26, sky=[(0, 2.4), (4, 2.9), (8, 3.0), (25, 3.4), (30, 5.0), (34, 7.0)]),
}


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def far_ridges(T, cam):
    """The level-topped hills beyond the valley's end, each nearer one a little bluer and darker."""
    for up, amp, scale, seed, step in ((2.4, 2.2, 15.0, 3, 6.8), (0.2, 1.8, 10.0, 9, 6.2), (-2.2, 2.0, 8.0, 14, 5.7)):
        crest = cam.h - up - amp * (vn(XX, 0 * XX, scale, seed) - 0.5)
        T.put(YY >= np.round(crest), 'ar_day', whole(step + 0.05 * (YY - crest), 4))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        cam = Camera(P['cam'][0], P['cam'][1], eye=P['cam'][2])
        V = Valley(cam)
        S = Tones()
        S.put(YY < N, 'ar_day', whole(sky_steps(P['sky'], YY), 4))
        far_ridges(S, cam)
        sky = np.zeros((N, N, 3))
        S.lay(sky)
        sun, dim = V.pictures()
        for im in (sun, dim):
            im[~V.hit] = sky[~V.hit]
        _STILL[art] = (V, sun, dim)
    return _STILL[art]


def mist(V, p):
    """How thick the mist lies at each pixel, 0..1: a level pool over the creek from the first bend on, the crowns that stand taller than it left clear, with thicker and thinner patches
    sliding down the valley by whole lengths a loop."""
    u = p / BEATS
    x, z = V.X, np.minimum(V.Z, 1800)
    y = (V.cam.h - YY) * z / V.cam.f                       # the height of what the pixel shows
    swell = 5 * np.sin(2 * np.pi * (z / 210 - u) + x / 40)
    low = np.clip((bed(z) + 17 + 0.034 * z + swell - y) / (7 + 0.02 * z), 0, 1)
    lz = 60 * np.log(np.maximum(z, 60))                    # patches look alike in size near and far
    w = 0.74 + 0.20 * np.sin(2 * np.pi * (lz / 24 - u) + x / 60) + 0.12 * np.sin(2 * np.pi * (lz / 10 - 2 * u) + 2 - x / 34)
    a = low * np.clip(w, 0, 1) * np.interp(z, [140, 190, 260, 700], [0.0, 0.42, 0.74, 0.78])
    return np.round(a * 10) / 10 * V.hit


def cloud(V, p):
    """How deep each pixel lies in the cloud's shadow, 0..1. The shadow comes in from beyond the left edge after the loop starts and is gone past the right one before it ends."""
    q = (p - 3) / (BEATS - 7)
    if not 0 <= q <= 1:
        return np.zeros((N, N))
    z = np.minimum(V.Z, 3000)
    cx = -330 + 700 * q
    d = np.hypot((V.X - cx) / 125.0, (z - 430) / 210.0) + 0.5 * (vn(V.X - cx, z, 60.0, 81) - 0.5)
    return np.round(ease((1.12 - d) / 0.45) * 6) / 6 * V.hit * (z > 150)


def leaves(out, specs, p):
    """Leaves of the near oak let go one by one and drift down past the rock: each a dash of one or two pixels that tips over as it goes."""
    for i, (x0, y0, vx, vy, start) in enumerate(specs):
        q = (p - start) % BEATS                            # still falling when the loop comes round; off the panel before it starts again
        x = x0 + vx * q + 1.2 * np.sin(q * 0.8 + i)
        y = y0 + vy * q + 0.035 * q * q + 0.6 * np.sin(q * 0.8 + i + 1.2)
        flat = (q + i) % 4 < 2
        for dx, dy, st in ((0, 0, 7.6), (1, 0, 6.0)) if flat else ((0, 0, 6.6), (0, 1, 5.0)):
            c, r = int(round(x)) + dx, int(round(y)) + dy
            if 0 <= c < N and 0 <= r < N:
                out[r, c] = colours('ar_leaf', np.array(st))


def steam(out, x, y, p, tall):
    """A thin wisp from the open flask: two or three close tones, thicker low down, leaning away on the air. It turns by whole waves a loop."""
    for j in range(tall):
        u = j / tall
        c = x + 0.9 * u * np.sin(2 * np.pi * (p / 16.0 - j / 6.0)) + 1.6 * u
        a = 0.62 * (1 - u) ** 0.8
        i, f = int(np.floor(c)), c - np.floor(c)
        for d, w in ((0, 1 - f), (1, f)):
            if 0 <= i + d < N and 0 <= y - j < N:
                k = np.round(a * w * 8) / 8
                out[y - j, i + d] = out[y - j, i + d] * (1 - k) + colours('ar_steam', np.array(9.0)) * k


def scene(art, p=0):
    P = PLAN[art]
    V, sun, dim = still(art)
    free = YY >= (0 if art else 29)                        # nothing moves beside the clock
    k = (cloud(V, p) * free)[..., None]
    out = sun * (1 - k) + dim * k
    m = (mist(V, p) * free)[..., None]
    out = out * (1 - m) + colours('ar_mist', 6.8 + 0.8 * np.clip((XX - 26) / 30, 0, 1) - 1.4 * k[..., 0]) * m
    H = Tones()
    for h in P['hawks'][::-1]:
        x, y, head, big = lap(h, p)
        hawk(H, x, y, head, big, shade=2.6 * whole(ease((P['shade'] + 5 - x) / 10), 4) + 1.8 * (0 if big else whole(ease((x - 43) / 7), 4)))      # out of the sun on the rock's own side; the far one dark on the bright slope
    H.lay(out)
    R = Tones()
    oak(R, *P['oak'], OAK, LIMBS)
    R.sprite(CEDAR, *P['cedar'], CEDAR_INK)
    slab(R, *P['slab'])
    R.lay(out)
    leaves(out, P['leaves'], p)                            # they pass behind the hiker
    R = Tones()
    R.sprite(PACK, *P['pack'], PACK_INK)
    R.sprite(FLASK, *P['flask'], PACK_INK)
    R.sprite(HIKER[STORY[p]], *P['hiker'], INK)
    R.lay(out)
    steam(out, P['flask'][0], P['flask'][1] - 3, p, 6 if art else 5)
    return out


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'valley')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ar_day', i / 10))) for t in TEXT for i in range(29, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ar_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    skies = {'ozark morning': [(y, pk.shade('ar_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
