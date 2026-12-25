"""linn-cove-viaduct: two cyclists come out of a scrap of cloud on the Linn Cove Viaduct, a raven rises beside them on the wind, and for a moment nobody pedals; for the North Carolina series, 7 April 2028, on a 64x64 LED panel.

The picture. A slim pale deck leaves the boulders of Grandfather Mountain at the left, swings out over the air on a few thin piers, nearer and wider at its outermost point, and turns back in behind a great rounded boulder at the right. Above it stand bare violet-grey woods, below it new green climbs between the rocks. Behind lie a high ridge in blue shade, morning mist and pale blue hills; under the bend there is only air, with one tall pier before it. Two cyclists ride to the right, on the right-hand side, which is the side of the air: the first in a mint jacket and a raspberry helmet, the second in an orange jacket and a lime helmet.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A level scrap of cloud lies on the road. First the mint rider comes out of it, then the orange one, each as a whole figure that grows clearer in four steps, never cut by the cloud's edge. A raven comes up from the trees below the bend on the wind that climbs the slope, without one beat of its wings, and hangs in the air ahead of them. The mint rider stops pedalling and sits up, two poses later the orange one does the same: now all three are gliding. Then the raven tips over a wing and slips away round the mountain; the riders bend down again and go on pedalling. While the cloud thins the sun creeps up the green slope.

How the loop closes. The two ride out of sight behind the boulder, first one, then the other, and the bend is empty for four poses. The next scrap of cloud drifts in from the left and settles on the road, the sun goes back down the slope, and out of the cloud come riders again. The film opens in the middle of this, with all three gliding.

The face. A near ridge in blue shade fills the panel down to row 27 and carries clock and date with the light text pair; its spurs differ by a quarter step. Mist grows pale under it, and road, riders, cloud and raven stay below row 28. The art version is the same drawing fourteen rows higher: the ridge shows its crest against the sky, and the slope and the tall pier go on down.

Facts, each from a page that was read. The National Park Service on the viaduct: 1,243 feet long, 153 segments of 50 tons each, an S-curve in which only the southernmost segment is straight, seven permanent piers whose foundations were the only work on the ground, built from the top down so that no heavy machine stood on the slope, concrete tinted with iron oxide to go with the rocks, the deck at about 4,100 feet. Wikipedia: a longest span of 180 feet, a deck about 39.5 feet wide; built from 1979 to 1983, opened in 1987. The park service on cycling there: well to the right, in single file, bright clothing, a helmet at any age, and better not in fog. The Forest Service: spring greenup comes later the higher one goes, because of temperature. Wikipedia on the common raven: 54 to 71 cm long, a span of 116 to 153 cm, a wedge-shaped tail, little flapping, soaring on ridge lift. Known only as a search engine quotes them: the PCI Journal gives the deck 35 feet, and a biology page of Appalachian State University says that the greens are out along the Parkway while the highest trees are still bare.

Sizes. A cyclist with the bicycle is 7 px high far off, 8 near and 9 when sitting up, and 9 to 11 px long, some 5 px to the metre; wheels are 3 px far off and 4 px near, 0.68 m. At that scale the deck would be 55 px wide seen from above and the piers 270 px apart; road and piers are drawn about ten times smaller than the riders, for otherwise only a piece of one span would fit. The deck is 5 rows deep at the left and 9 at the bend, the three piers in view stand 13 and 15 px apart. The raven is 11 px across for 1.35 m, a little nearer to the viewer than the road, so half as large again as at the riders' scale.

Where it departs from them. Three piers of seven are in view. The new green stands as high as the foot of the piers, which is early at this height in the first week of April; the plan's line asks for it. The rail along the edge is left out, so that the wheels can be seen. Nobody should ride in thick fog; here it is a scrap that is crossed in a few seconds. Road, riders and rocks are our own and copy no real person and no photograph.

Set here for the series: the ramp `nc_twigviolet`; `crowns` and `bare` for a wooded slope seen from across a cove, `boulder`, `road` with `LANE`, `WIDE` and `DEEP`, `rider` with `joint`, `cloud` and `over` for a figure that comes out of the mist whole.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'linn-cove-viaduct'
FRAMES, SPEED = 48, 200
META = {"title": "Round the Mountain", "category": "nature",
        "description": "A cool April morning on the Linn Cove Viaduct, where the Blue Ridge Parkway swings out round the boulders of Grandfather Mountain. The woods above are still bare, new green is climbing from below. Two cyclists come out of a scrap of cloud, a raven rises beside them on the wind, and for a moment nobody has to pedal. "
                       "#northcarolina #cycling #mountains #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_twigviolet': pk.make_ramp(['#2A2634', '#4C4754', '#787280', '#A49CA4', '#D0C9C6', '#F4EFE6']),
    'nc_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'nc_sailrose': pk.make_ramp(['#520E38', '#981C58', '#D83A78', '#F67AA0', '#FFBAC8', '#FFF0EE']),
    'nc_helmetlime': pk.make_ramp(['#1E4026', '#3C7A2A', '#72B032', '#ACD850', '#DCF29A', '#FAFFE2']),
    'nc_crackglow': pk.make_ramp(['#4A1016', '#9A2214', '#E2520E', '#FF9420', '#FFD468', '#FFF8D8']),
    'nc_ridgemorning': pk.make_ramp(['#2A4874', '#4C749E', '#84A6C0', '#BACED4', '#E2E8DE', '#FCFAEE']),
    'nc_ridgeshade': pk.make_ramp(['#10223C', '#20405E', '#3E667E', '#7898A4', '#B8CAC6', '#EEF0E2']),
    'nc_newleaf': pk.make_ramp(['#2C4A2E', '#558038', '#8CB446', '#BED668', '#E6F0A6', '#FDFEE4']),
    'nc_viaduct': pk.make_ramp(['#3E4656', '#6A7078', '#9A9C9A', '#C6C4B8', '#E8E4D4', '#FEFCF2']),
    'nc_boulder': pk.make_ramp(['#22262E', '#444A50', '#6E7472', '#9CA094', '#CCCCB8', '#F4F2E2']),
    'nc_castiron': pk.make_ramp(['#0E1016', '#22262C', '#42464A', '#72746E', '#ACA898', '#ECE6D2']),
    'nc_skinwalnut': pk.make_ramp(['#1C1018', '#42241F', '#70432C', '#A06C46', '#D0A074', '#F6DAB6']),
    # ---- carried over through Thailand's opener from earlier series, colours unchanged
    'nc_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'nc_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nc_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('nc_ridgemorning', 'nc_ridgeshade',)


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def curve(x, pts):
    """A line through the points, read at the columns x."""
    return np.interp(x, *zip(*pts))


# ---- the plan. Road, riders, cloud and raven are one drawing in both versions; UP lifts it on the art version, where the long slope below is seen
UP = {True: 14, False: 0}
START = 13                                                                    # the pose of the story that opens the loop

# the row on which the near wheels stand, column by column: the road swings out toward the viewer and turns back in behind the last boulder. Its steps lie seven columns apart, a wheelbase, so that the two wheels never differ by more than a row
LANE = ((0, 41.0), (6, 40.2), (12, 40.5), (19, 41.5), (26, 42.5), (33, 43.5), (40, 44.5), (43, 44.7), (46, 44.45), (53, 43.45), (60, 42.4), (63, 42.0))
WIDE = ((0, 1.8), (10, 1.8), (24, 2.6), (40, 3.6), (50, 3.2), (63, 2.0))      # rows of road behind the wheels
DEEP = ((0, 1.8), (12, 1.8), (28, 2.6), (41, 3.4), (51, 3.0), (63, 2.2))      # rows of the hollow beam under the edge


def lane(x):
    """The row on which a wheel stands at column x, on whole pixels."""
    return np.floor(curve(x, LANE) + .5)


def slope(x):
    """The ground under the road: it leaves the road at the left and falls away to the valley."""
    return curve(x, ((0, 40), (8, 43), (14, 48), (20, 51), (27, 54), (34, 59), (41, 62), (48, 65), (63, 68)))


def crown(x):
    """The upper edge of the bare woods on the flank above the road."""
    return curve(x, ((0, 26), (6, 27), (12, 29), (18, 32), (24, 36), (30, 41), (35, 47), (40, 56), (46, 70)))


def backdrop(T, art):
    """What lies behind the mountain's flank: a high ridge in blue shade, morning mist at its foot, low hills in new green."""
    u = UP[art]
    y = YY + u
    if art:
        T.put(YY >= 0, 'nc_ridgemorning', whole(np.interp(YY, (0, 10, 18), (2.6, 4.1, 5.2)), 4))
        top = curve(XX, ((0, 5), (7, 4), (13, 6), (20, 5), (28, 8), (36, 11), (44, 12), (52, 15), (63, 17))) + 1.0 * (vn(XX / 2.0, 0 * XX, 1.0, 12) - .5)
        on = YY >= np.round(top)
        T.put(on, 'nc_ridgeshade', whole(np.interp(YY, (4, 11, 15, 19), (2.4, 3.2, 4.6, 6.6)), 4))
    else:
        fold = vn((XX + .9 * YY) / 9.0, (YY - .5 * XX) / 15.0, 1.0, 44)       # spurs of the ridge, a quarter step apart
        T.put(YY >= 0, 'nc_ridgeshade', whole((.3 * (fold > .58) - .25 * (fold < .36)) * (YY < 28) + np.interp(YY, (0, 12, 25, 28, 30, 33), (.6, 1.0, 1.5, 3.2, 4.8, 6.6)), 4))
    T.put(y >= 33, 'nc_ridgemorning', whole(np.interp(y, (33, 38, 46), (5.6, 6.4, 6.0)), 4))
    for pts, s in (((( 0, 47), (20, 48), (34, 46), (44, 48), (54, 45), (63, 47)), 5.0),
                                  (((0, 52), (30, 54), (42, 51), (52, 53), (63, 50)), 3.8)):
        T.put(y >= np.round(curve(XX, pts)), 'nc_ridgemorning', whole(s + .22 * (y - 50), 4))
    low = np.round(curve(XX, ((0, 58), (36, 59), (46, 57), (56, 59), (63, 56))) + vn(XX / 2.4, 0 * XX, 1.0, 33) - .5)
    T.put(y >= low, 'nc_livewoods', whole(6.4 - .1 * (y - 58) + .5 * (vn(XX / 2.6, y / 1.8, 1.0, 9) > .55), 2))


def boulder(T, x, y, a, b, seed, tone=4.4):
    """A rounded grey boulder: a light top, a shaded foot, a patch of moss."""
    r = ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 + .22 * (vn(XX / 4, YY / 4, 1.0, seed) - .5)
    on = r <= 1
    v = (YY - y) / b * .8 + (XX - x) / a * .35
    s = tone + 1.4 * (v < -.45) + .6 * (v < -.1) - 1.2 * (v > .4) - .8 * (v > .75)
    T.put(on, 'nc_boulder', whole(s, 2))
    moss = on & (v < -.2) & (vn(XX / 3.2, YY / 1.4, 1.0, seed + 5) > .68)
    T.put(moss, 'nc_livewoods', whole(4.8 + .8 * (v < -.5), 2))
    return on


def crowns(T, x, y, r, seed, green):
    """One tree in new leaf seen from across the cove, its foot at y: a rounded crown, lit at the upper left, dark at its foot."""
    v = ((XX - x) / r) ** 2 + ((YY - y + r) / (r * .85)) ** 2 + .5 * (vn(XX / 1.6, YY / 1.6, 1.0, seed) - .5)
    k = (YY - y + r) / r + (XX - x) / r * .25
    T.put(v <= 1, 'nc_newleaf', whole(green + 1.0 * (k < -.35) - .9 * (k > .3) - .9 * ((k > .7) | (v > .8) & (k > -.2)), 2))


def bare(T, x, y, h, seed):
    """One bare tree, its foot at y: a thin trunk, a limb to one side, and a soft haze of twigs above."""
    v = ((XX - x) / (h * .3)) ** 2 + ((YY - y + h * .72) / (h * .36)) ** 2 + 1.1 * (vn(XX / 1.1, YY / 2.4, 1.0, seed) - .5)
    T.put(v <= 1, 'nc_twigviolet', whole(3.8 + .8 * (YY < y - h * .85), 2))
    side, tone = (-1 if seed % 2 else 1), (5.6 if seed % 3 else 1.6)
    for j in range(int(h * (.8 if tone > 3 else .5))):
        T.dot(x, y - j, 'nc_twigviolet', tone)
    T.dot(x + side, y - int(h * .5) - 1, 'nc_twigviolet', tone)


def flank(T, art):
    """The mountain's own side: bare woods above the road, green coming up from below."""
    u = UP[art]
    y = YY + u
    on = y >= np.round(crown(XX) + 3)
    T.put(on, 'nc_twigviolet', whole(2.4 + .7 * (vn(XX / 1.1, y / 4.0, 1.0, 3) > .6), 2))
    k = 0
    for row in range(28, 100, 2):                                             # from the top of the slope down, each row before the one above it
        for col in range(-3 + 3 * (row % 4 // 2), 68, 6):
            k += 1
            a, b, c = (float(_hash(k, row, 3 + i)) for i in range(3))
            x, f = int(round(col + 4 * a)), int(round(row + 2 * b))
            if f > crown(x) + 3 and f - float(slope(np.array(float(x)))) < 3 + 8 * (c - .5) and (x < 28 or f > 49):
                bare(T, x, f - u, 5.4 + 2 * b, k)
    for i, row in enumerate(range(48, 104, 4)):
        for col in range(-3 + 4 * (i % 2), 70, 8):
            k += 1
            a, b, c = (float(_hash(k, row, 3 + j)) for j in range(3))
            x, f = int(round(col + 3 * a)), int(round(row + 3 * b))
            down = f - float(slope(np.array(float(x))))                       # rows below the line where the first leaves are
            if 0 < down < 13 and b > .64:
                bare(T, x, f - u, 6 + c, k)
            elif down > 1 + 2 * c:
                crowns(T, x, f - u, 3.0 + 1.2 * c + .02 * (f - 48), k, 2.3 + 1.9 * a - .012 * (f - 48))


PIERS = ((17, 2, 3.8), (30, 2, 4.4), (45, 3, 5.0))                            # column, width, tone


def road(T, art):
    """The viaduct: piers first, then the hollow beam in shade, the pale edge and the road."""
    u = UP[art]
    y = YY + u
    w = lane(XX)
    for x, n, s in PIERS:
        foot = slope(np.array(float(x))) + 1
        for i in range(n):
            on = (XX == x + i) & (y > w) & (y <= foot)
            T.put(on, 'nc_viaduct', s - 1.4 * (i == n - 1) - .8 * (y < w + 7))
    deep = np.floor(curve(XX, DEEP) + .5)
    T.put((y > w + 1) & (y <= w + 1 + deep), 'nc_viaduct', whole(3.6 - 1.4 * (y > w + deep), 2))
    T.put(y == w + 1, 'nc_viaduct', 7.8)
    back = np.floor(curve(XX, LANE) - curve(XX, WIDE) + .5)
    T.put((y <= w) & (y > back), 'nc_viaduct', 4.4)
    T.put(y == back, 'nc_viaduct', 6.6)


ROCKS = ((4, 36.5, 6.0, 4.6, 2, 0), (12, 49.5, 5.2, 3.8, 7, 0), (23, 55.5, 5, 3.4, 6, 0), (33, 61, 4, 2.8, 9, 0), (12, 66, 5, 3.4, 10, 0), (36, 73, 5.5, 3.8, 12, 0),
         (0, 44, 6.4, 6, 8, 1), (66, 43.5, 9, 13, 11, 1), (57, 57, 7, 9, 13, 1), (66, 62, 8, 9, 15, 1))


def rocks(T, art, front):
    """The boulders, either those on the slope at the left or those in front at the right, behind which the riders vanish."""
    for x, y, a, b, k, f in ROCKS:
        if f == front:
            boulder(T, x, y - UP[art], a, b, k)


# ---- the riders. They keep to the right-hand side of the road, which is the side of the air. h helmet, s skin, j jacket, l near leg, f far leg, w tyre, o inside of the wheel, r frame
def coat(jacket, helmet, skin):
    return dict(h=helmet, H=(helmet[0], helmet[1] + 1.6), s=(skin, 5.4), j=jacket, J=(jacket[0], jacket[1] + 1.3), d=(jacket[0], jacket[1] - 1.5), l=('nc_denim', 2.4), f=('nc_denim', 1.2),
                w=('nc_castiron', 1.0), W=('nc_castiron', 3.4), r=('nc_viaduct', 8.4), k=('nc_castiron', .6))


WHO = {'lead': coat(('nc_cloth_teal', 7.0), ('nc_sailrose', 4.0), 'nc_skintan'),
       'next': coat(('nc_crackglow', 5.0), ('nc_helmetlime', 6.0), 'nc_skinwalnut')}
ARM, LEG = 1.65, 2.3                                                           # each half of an arm and of a leg, in pixels
ARMS = {}


def joint(a, c, bone, side):
    """The joint between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the end at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2)) + 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


TYRE = {4: ['.ww.', 'woow', 'woow', '.ww.'], 3: ['WwW', 'wow', 'WwW']}                 # o is left open: the road shows through


def rider(T, who, x, turn, tall, art):
    """One cyclist riding to the right, the rear wheel's first column at x; turn: quarter turns of the pedals, None while coasting; tall: sitting up."""
    C, u = WHO[who], UP[art]
    n = 4 if x > 19 else 3                                                    # nearer to the viewer the wheels are a pixel larger
    front = x + n + 3
    yr, yf = int(lane(np.array(x + 1.0))) - u, int(lane(np.array(front + 1.0))) - u
    b, t = min(yr, yf), n                                                     # t: rows from the road to the hip
    hip, crank = (x + 2.6, b - t + .2), (x + n + 1.0, b - 1.2)
    bar = (front - .2, b - n)
    for i, j in stroke((front, b - n + 1), (front + 1, yf - 2)) + stroke((x + 1.5, yr - 1.5), crank):
        T.dot(i, j, *C['r'])
    for wx, wy in ((x, yr), (front, yf)):
        T.sprite(TYRE[n], wx, wy, C)
    q = {None: (0, .2), 0: (0, 1), 1: (-1, 0), 2: (0, -1), 3: (1, 0)}
    for sign, part in ((-1, 'f'), (1, 'l')):
        dx, dy = q[turn]
        if turn is None:
            dx, dy = 1, 0
        foot = (crank[0] + sign * dx * .9, crank[1] + sign * dy * .9)
        knee = joint(hip, foot, LEG, -1)
        for i, j in stroke(hip, knee) + stroke(knee, foot):
            T.dot(i, j, *C[part])
        T.dot(foot[0], foot[1], *C['k'])
    if tall:
        body = ((2, 0, 'd'), (3, 0, 'j'), (2, 1, 'd'), (3, 1, 'j'), (4, 1, 'J'), (3, 2, 'j'), (4, 2, 'J'))
        neck, hx, hy = (x + 4.2, b - t - 1.9), x + 4, b - t - 3
    else:
        body = ((2, 0, 'd'), (3, 0, 'j'), (3, 1, 'j'), (4, 1, 'J'), (5, 1, 'J'), (4, 2, 'J'))
        neck, hx, hy = (x + 5.0, b - t - 1.2), x + 5, b - t - 2
    for i, j, c in body:
        T.dot(x + i, b - t - j, *C[c])
    for i, j, c in ((0, 1, 'h'), (1, 1, 'H'), (2, 1, 'h'), (0, 0, 'h'), (1, 0, 's'), (2, 0, 's')):
        T.dot(hx + i, hy - j, *C[c])
    elbow = joint(neck, bar, ARM, 1)
    ARMS.setdefault(who, []).append((neck, elbow, bar))
    for i, j in stroke(neck, elbow) + stroke(elbow, bar):
        T.dot(i, j, *C['d'])
    T.dot(bar[0], bar[1], *C['s'])


def place(who, p):
    """The first column of a rider's rear wheel at pose p of the story."""
    return 13 + 2 * p - (13 if who == 'next' else 0)


def seen(who, p):
    """How far a rider has come out of the cloud, always the whole figure at once: 0 hidden, 1 clear."""
    x = place(who, p)
    return 0 if x < 14 or x > 60 else {14: .3, 15: .3, 16: .6, 17: .6, 18: .85, 19: .85}.get(x, 1)


# ---- the raven, flying to the right on the wind that comes up the slope, never beating its wings
RAVEN = ['b.........f',
         'bbb.....fff',
         '.bbbbb.fff.',
         '...bbbbbbBk',
         '..ttbbbb...']
TIP = ['bb.........',
       '.bbb.......',
       '..bbbb.....',
       '...bbbbBk..',
       '..ttbbbb...',
       '......fff..',
       '........ff.']
WAY = {5: (47, 60), 6: (49, 54), 7: (51, 47), 8: (52, 40), 9: (53, 35), 10: (53, 33), 11: (54, 32), 12: (54, 32), 13: (54, 32), 14: (55, 32), 15: (56, 33), 16: (58, 33), 17: (62, 35), 18: (66, 39)}


def raven(T, p, art):
    if p in WAY:
        x, y = WAY[p]
        T.sprite(TIP if p > 15 else RAVEN, x - 5, y + 2 - UP[art], dict(b=('nc_castiron', 1.0), f=('nc_castiron', 2.6), t=('nc_castiron', 1.6), B=('nc_castiron', 1.6), k=('nc_castiron', .4)))


# ---- the scraps of cloud: middle, half length, half height
SCRAPS = ((6, 35, 22, 5.0), (15, 39, 17, 4.2), (-4, 41, 16, 3.6), (22, 34, 10, 2.4))


def cloud(p, art):
    """How thick the cloud is at each pixel, 0 to .9, in steps: it drifts in from the left, lies on the road, and thins out."""
    q = p if p < 18 else p - BEATS
    shift = np.interp(q, (-12, -2, 4, 14), (-46, -4, 2, 6))
    most = np.interp(q, (-12, -4, 3, 8, 15), (.9, 1, 1, .6, 0))
    y = YY + UP[art]
    v = np.full((N, N), -9.0)
    for x0, y0, a, b in SCRAPS:
        dy = (y - y0) / np.where(y > y0, b * .7, b)
        v = np.maximum(v, 1.25 - ((XX - x0 - shift) / a) ** 2 - dy ** 2)
    v = v + .25 * (vn((XX - shift) / 6, y / 1.6, 1.0, 40) - .5)
    return np.clip(np.floor(np.clip(v * 1.6, 0, 1) * most * 6 + .5) / 6, 0, 1) * .93


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        backdrop(T, art)
        flank(T, art)
        rocks(T, art, 0)
        for i, (x, f, r) in enumerate(((8, 57, 3), (28, 61, 2.6), (18, 61, 3), (38, 66, 3.4), (6, 71, 4), (18, 72, 3.6), (30, 78, 4), (43, 79, 4))):
            crowns(T, x, f - UP[art], r, 90 + i, 2.6 + .5 * (i % 3))          # trees before the foot of the boulders
        road(T, art)
        _STILL[art] = T
    return _STILL[art]


def sun(T, p, art):
    """The sun creeps up the green slope a row or two at a time while the cloud thins, and goes back when the next one comes."""
    line = np.interp(p, (0, 2, 13, 19, 28, 31), (86, 82, 48, 48, 82, 86))
    y = YY + UP[art]
    T.lift((T.name == T.index('nc_newleaf')) & (y >= np.round(line + 3 * vn(XX / 5, 0 * XX, 1.0, 51))), .7)


def over(im, T, v):
    """Lay the painted pixels of T over the picture, all of them equally strong."""
    top = im.copy()
    T.lay(top)
    return im + (top - im) * v


def scene(p, art):
    p = (p + START) % BEATS
    im = np.zeros((N, N, 3))
    T = still(art).copy()
    sun(T, p, art)
    T.lay(im)
    thick = cloud(p, art)[..., None]
    white = colours('nc_ridgemorning', whole(np.interp(YY + UP[art], (31, 38, 43), (9.0, 8.6, 7.6)), 2))
    im = im + (white - im) * thick
    for who in ('next', 'lead'):
        v = seen(who, p)
        if v:
            R = Tones()
            up = 11 <= p < 17 if who == 'lead' else 13 <= p < 19
            rest = 10 <= p < 18 if who == 'lead' else 12 <= p < 20
            rider(R, who, place(who, p), None if rest else (p + (who == 'next')) % 4, up, art)
            im = over(im, R, v)
    F = Tones()
    rocks(F, art, 1)
    raven(F, p, art)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'round the mountain')


if __name__ == '__main__':
    walls = {'the ridge in shade': [(y, pk.shade('nc_ridgeshade', s)) for y, s in ((0, .6), (12, 1.0), (25, 1.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
