"""first-flight-lesson: a beginner's first flight under a hang glider on the great dune at Jockey's Ridge, an instructor jogging at either wing tip; the opener of the North Carolina series, for 3 April 2028, on a 64x64 LED panel.

The picture. One long pale dune falls across the panel from the left. Over it hangs a single wide wing: flat, thin and swept, yellow in the middle, raspberry at both pointed tips and along the leading edges, with a sharp nose ahead, a trailing edge scalloped between battens, a keel that sticks out behind and a short king post with two thin wires on top. Under it, from a grey strap that runs from the keel to the middle of the back, slack on the ground and taut in the air, hangs the beginner, a woman of about fifty with a lime helmet and a coral wind jacket, both hands round the uprights of a pale three-cornered control frame. At the left tip goes a tall man in a white shirt, at the right tip a young woman with a black ponytail and a teal shirt. Behind them lies the sound with a dark line of live oaks, before them some beach grass that the wind bends up the slope.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She waits under the glider while the wind lifts it at her back; then she runs. In the eighth pose the sand falls away from under her and her shadow lets go of her shoes. Her feet do not notice: they go on running on nothing, for fifteen frames, which is three seconds by the clock. She laughs; the young woman lets go of her line and runs along with both arms out like wings. The body swings level, the glider comes down nose up, and she slides on her belly into the soft sand. She lies there laughing under the wing, propped on her arms, and her feet are still running. The man claps.

How the loop closes. She gets up, still hooked in; the two take hold of the tips again, turn round and walk uphill, and she steps backwards between them with the wind in the wing, until all three stand where they began, for the next go. The turn is the gap between feet and shadow: none, then a hand's breadth, then as much as her legs are long, then none.

The face. The sky was measured both ways. The dark text pair needs a sky so pale that the picture with its pale sand comes out far above the brightness limit; the light pair on the deep blue of a high clear sky stays well inside it. So the upper sky is deep blue and grows pale only from row 26 down, over the water. On the face the dune falls faster under the flight and runs out at its foot, so the glider flies almost level at the full size of the art version without coming above row 28. The art version has a steeper dune, more sky and two small clouds.

Facts, each from a page that was read. The lesson page of a dune hang gliding school: a beginner launches alone into the wind from the dune, flies 5 to 15 feet up and 30 to over 100 yards far, five flights in about three hours, and lands on feet or wheels; an instructor carries the glider back. National Geographic: an instructor runs alongside each student and calls out directions; the frame is aluminium and the wing Dacron, the dunes are about 100 feet high, the wind is steadiest in spring and autumn, and a flight ends in soft sand. North Carolina's state parks: the tallest living sand dune system on the Atlantic coast, with live oaks, beside Roanoke Sound. Wills Wing, a maker of training gliders: spans of 11.9 m and 10.9 m for its two large trainers, flying from about 13 miles an hour; the owner's manual of its Falcon 3 has a king post on the keel, with a top front wire to the nose and a top rear wire to the end of the keel, and speaks of gliders in training use. weather-stats.com for Nags Head in April: about 16 degrees by day and a wind of 12.6 miles an hour on average.

Sizes. People are 14 to 15 px high, 7.8 px to the metre. The wing is 37 px from tip to tip: seen three quarters from the front a true one would take about 60, so it is drawn at some six tenths of its size, or the two at the tips would be outside the panel. The control frame is 15 px high for some 11 true ones, because heads and helmets are large. The flight is up to 6 px over the sand, 0.8 m. It covers 9 columns, a good 1 m, where a real first flight goes at least 27 m; its length is told by its three seconds. The dune would be 190 to 230 px high; only a part of its slope is in the picture.

Where it departs from them. No page read tells of an instructor at each wing tip at once, or of a landing on the belly as the lesson's aim; feet and wheels are usual. The three carry the wing back in it, hooked in, which is quicker to tell than to unhook. Wing, clothes and people are our own and copy no maker, school or person.

Set here for the series: the ramps `nc_*` listed below as new, the light text pair on a deep spring sky; `Glider` with `wing`, `frame`, `wires` and `strap`, `ground` as one clean line for all feet, `shade`, `grass`, and `limb` and `leg` with `joint` for people of 14 px.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'first-flight-lesson'
FRAMES, SPEED = 48, 200
META = {"title": "Three Seconds of Flight", "category": "creative",
        "description": "A clear April morning on the huge dune at Jockey's Ridge in North Carolina. A beginner runs down the sand under a bright hang glider, an instructor jogging at each wing tip, and then her shadow lets go of her shoes. For three seconds she runs on nothing at all. She comes down on her belly in the soft sand, and her feet still have not noticed. "
                       "#northcarolina #hanggliding #dunes #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_dunesky': pk.make_ramp(['#123674', '#1C549E', '#3C82C4', '#7EB6DC', '#BEDEE6', '#F4F8EE']),
    'nc_jockeysand': pk.make_ramp(['#64546C', '#987E7C', '#C6A88C', '#E6CCA4', '#F6E4C4', '#FFF8E8']),
    'nc_soundwater': pk.make_ramp(['#123A5C', '#1C6486', '#3E92AA', '#80BEC6', '#BEE0D8', '#F2FAEE']),
    'nc_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'nc_duneoats': pk.make_ramp(['#2E3E30', '#566634', '#889044', '#BCB864', '#E6DC9C', '#FBF8DA']),
    'nc_sailgold': pk.make_ramp(['#7A4612', '#C07A12', '#F2B01C', '#FFD648', '#FFEC98', '#FFFCE2']),
    'nc_sailrose': pk.make_ramp(['#520E38', '#981C58', '#D83A78', '#F67AA0', '#FFBAC8', '#FFF0EE']),
    'nc_helmetlime': pk.make_ramp(['#1E4026', '#3C7A2A', '#72B032', '#ACD850', '#DCF29A', '#FAFFE2']),
    'nc_viaduct': pk.make_ramp(['#3E4656', '#6A7078', '#9A9C9A', '#C6C4B8', '#E8E4D4', '#FEFCF2']),
    'nc_skinhoney': pk.make_ramp(['#38202A', '#7A4A38', '#BA7E50', '#E4B07A', '#FAD6A8', '#FFF2DA']),
    'nc_skinwalnut': pk.make_ramp(['#1C1018', '#42241F', '#70432C', '#A06C46', '#D0A074', '#F6DAB6']),
    # ---- carried over through Thailand's opener from earlier series, colours unchanged
    'nc_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nc_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nc_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nc_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nc_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nc_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('nc_dunesky', 'nc_jockeysand',)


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


# ---- the plan. One slope, one glider, three people; the art version has more sky and a steeper dune, the figures are the same
LINE = {False: ((-6, 2, 13, 23, 35, 44, 64), (44.0, 46.2, 49.8, 53.8, 58.8, 60.6, 62.6)), True: ((-6, 13, 44, 64), (29.0, 36.4, 51.4, 58.4))}
SHORE = {False: 48, True: 41}                                                 # the last row of the far woods; below it lies the sound


def lift_off(p, art):
    """How high she is over the sand; on the face the wing keeps clear of the clock."""
    return GAP.get(p, 0) * (1 if art else .9)


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def ground(x, art):
    """The row of the dune's edge at a column: one clean line."""
    return np.interp(x, *LINE[art])


# ---- limbs: two bones of one length each, the joint found from both ends
def joint(a, c, bone, side):
    """The elbow or knee between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'{c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    d = d or 1
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def within(a, c, most):
    """The place c, brought nearer to a when it is more than `most` away."""
    d = float(np.hypot(c[0] - a[0], c[1] - a[1]))
    k = min(1, most / (d or 1))
    return a[0] + (c[0] - a[0]) * k, a[1] + (c[1] - a[1]) * k


def bar(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))) or 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def inside(pts):
    """The pixels inside a closed outline, by the even-odd rule at pixel centres."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


# ---- the three people. h hair or helmet, H its light, k rim, s skin, e eye, n nose, m mouth, M open mouth, d shut eye, w jacket, W lit, v shade, r trousers, b shoe
ARM, LEG = 2.6, 2.6                                                           # each half of an arm and of a leg, in pixels: the same for all three, in every pose


def ink(ramp, skin, top, tone, legs, dark, hair):
    return dict(s=(ramp, skin), n=(ramp, skin), m=(ramp, skin - .8), M=(ramp, skin - 2.0), d=(ramp, skin - 3.2), e=('nc_hair', 0), h=hair, w=(top, tone), W=(top, tone + 1.0), v=(top, tone - 1.4),
                r=(legs, dark), R=(legs, dark + 1.0), b=('nc_hair', 2.6), g=('nc_hair', 5.0), H=('nc_helmetlime', 6.6), k=('nc_helmetlime', 3.4), K=('nc_helmetlime', 5.0))


WHO = {'pilot': ink('nc_skinhoney', 6.0, 'nc_cloth_red', 5.6, 'nc_denim', 2.0, ('nc_hair', 5.0)),
       'man': ink('nc_skinwalnut', 4.6, 'nc_cloth_white', 7.4, 'nc_denim', 3.4, ('nc_hair', .5)),
       'woman': ink('nc_skintan', 5.4, 'nc_cloth_teal', 4.8, 'nc_cloth_plum', 4.4, ('nc_hair', .6))}
HEAD = {'pilot': ['.KHH..', 'KKKHH.', 'kkkkkk', 'gssss.', 'gsses.', 'gssssn', '.smms.'],
        'man': ['.hhh..', 'hhhhh.', 'hhsss.', 'hsses.', 'hssssn', '.smms.'],
        'woman': ['.hhhh.', 'hhhhh.', 'hhsss.', 'hsses.', 'hssssn', '.smms.']}


def laugh(rows):
    """The same head laughing: the eye shut, the mouth open."""
    return [w.replace('e', 'd').replace('mm', 'MM') for w in rows]


ARMS = {}


def limb(T, who, a, c, side, far):
    """An arm from shoulder a to hand c in a long sleeve, with a bare hand of two pixels."""
    C, b = WHO[who], joint(a, c, ARM, side)
    ARMS.setdefault(who, []).append((a, b, c))
    for q in stroke(a, b) + stroke(b, c):
        T.dot(*q, *C['v' if far else 'W'])
    x, y = (int(np.floor(v + .5)) for v in c)
    for i in (0, -1):
        T.dot(x, y + i, C['s'][0], C['s'][1] - (.8 if far else -.4))


def leg(T, C, a, c, side, far, toe=(1, 0)):
    """A leg from hip a to ankle c in long trousers, and a shoe with heel and toe."""
    b = joint(a, c, LEG, side)
    s = C['r'][1] + (1.2 if far else 0)
    x, y = (int(np.floor(v + .5)) for v in c)
    hem = (YY < y) | (c[1] <= b[1]) | (toe == (0, 1)) & (YY == y) & ((XX - x) * (a[0] - x) > 0)     # no trouser beside or below a shoe that stands
    T.put((bar(a, b, .95) | bar(b, c, .7)) & hem, C['r'][0], s)
    for i, j in ((0, 0), toe):
        T.dot(x + i, y + j, C['b'][0], C['b'][1] + (.8 if far else 0))


# one stride in four poses, where the ankle is from the hip: ahead, under the body, pushing off behind, swinging through with the knee up
STRIDE = ((3.4, 3.2), (.2, 4.4), (-3.4, 3.0), (-.6, 2.4))
TOE = ((1, 0), (1, 0), (0, 1), (1, 1))
STEP = ((1.8, 4.2), (0, 4.4), (-1.8, 4.2), (0, 3.8))                          # the same at a walk
STAND = ((1.4, 4.2), (-1.4, 4.2))


def stride(table, k):
    """Ankles of the near and the far leg, half a stride apart, and which way the shoes point."""
    k = int(k) % 4
    return (table[k], table[(k + 2) % 4]), (TOE[k], TOE[(k + 2) % 4]) if table is STRIDE else ((1, 0), (1, 0))


def person(T, who, hip, legs, toes, near, far, lean=0, tall=4, face='', turn=False, sides=(1, 1), neck=0):
    """One person in profile. hip: the hip joint; legs: ankles of the near and the far leg from it; near, far: the hands from their shoulders; lean: how far the shoulders are ahead; turn: facing left."""
    C, f = WHO[who], -1 if turn else 1
    hx, hy = hip
    P = lambda q: (hx + f * q[0], hy + q[1])
    top = hy - tall + 1                                                       # the row of the shoulders
    a, b = ((hx + f * (lean + dx), top + .4) for dx in (-.6, .8))
    if far:
        limb(T, who, b, (b[0] + f * far[0], b[1] + far[1]), sides[1] * f, True)
    leg(T, C, P((.5, 0)), P(legs[1]), -f, True, (f * toes[1][0], toes[1][1]))
    leg(T, C, P((-.3, 0)), P(legs[0]), -f, False, (f * toes[0][0], toes[0][1]))
    for j in range(tall):
        q = int(round(lean * (tall - 1 - j) / max(1, tall - 1)))
        T.sprite(['vwwW' if j else '.wwW'], hx - 2 + f * q + turn, top + j, C, turn)
    x = hx + f * (lean - neck) - 2 - turn
    if neck:                                                                  # the collar, under a head that is carried a little behind the shoulders
        T.sprite(['.www..'], x, top, C, turn)
    T.sprite(laugh(HEAD[who]) if face == 'laugh' else HEAD[who], x, top - 1, C, turn)
    if who == 'woman':                                                        # a ponytail
        for i, j in ((3, 4), (3, 3), (4, 2)):
            T.dot(hx + f * (lean - i), top - j, *C['h'])
    if near:
        limb(T, who, a, (a[0] + f * near[0], a[1] + near[1]), sides[0] * f, False)


# ---- the glider, seen from the front and a little below, three quarters: places from its hang point, right and down
NOSE, LEFT, RIGHT, ROOT, TAIL = (15.6, -6.4), (-17.0, -.6), (19.0, -1.4), (0, -.5), (-8.4, 2.4)
POST, APEX, NEARFOOT, FARFOOT = (2.4, -7.4), (6.0, -2.4), (3.0, 13.0), (9.0, 12.4)


class Glider:
    """The wing at a hang point; tilt: degrees nose up."""

    def __init__(self, x, y, tilt=0):
        self.x, self.y, self.t = x, y, np.radians(tilt)

    def at(self, q):
        c, s = np.cos(self.t), np.sin(self.t)
        return self.x + q[0] * c + q[1] * s, self.y - q[0] * s + q[1] * c


def wing(T, G):
    """The sail with the sun on it: a sharp nose, two flat swept halves with pointed tips, the far one short; a trailing edge scalloped between battens, a yellow middle and raspberry tips, a dark leading edge; the keel under it."""
    near, far = ((-11.4, .2), (-5.6, .4)), ((7, -1.9), (13.6, -2.4))             # where the battens end
    trail = [LEFT, (-14.2, -.6), near[0], (-8.6, -.5), near[1], (-2.8, .2), ROOT]
    left = inside([G.at(q) for q in [NOSE] + trail])
    right = inside([G.at(q) for q in (NOSE, (11, -5.4), ROOT, (3.4, -1.8), far[0], (10.4, -2.8), far[1], (16.2, -2.2), RIGHT, (13.4, -5.2))])
    T.put(left, 'nc_sailgold', 4.8)
    T.put(right, 'nc_sailgold', 4.0)
    T.put(left & (XX < G.at((-9, 0))[0] + (YY - G.y) * .8), 'nc_sailrose', 5.6)
    T.put(right & (XX > G.at((14, 0))[0] - (YY - G.y) * .5), 'nc_sailrose', 4.0)
    for m in near + far:
        for q in stroke(G.at((NOSE[0] * .3 + m[0] * .7, NOSE[1] * .3 + m[1] * .7)), G.at(m)):
            if left[q[1], min(63, q[0])] or right[q[1], min(63, q[0])]:
                T.dot(*q, 'nc_sailgold', 3.6)
    for q in stroke(G.at((13, -5.4)), G.at((-3, .6))):
        T.dot(*q, 'nc_sailgold', 2.6)
    for q in stroke(G.at(NOSE), G.at(LEFT)) + stroke(G.at((13.6, -5.4)), G.at(RIGHT)):
        T.dot(*q, 'nc_sailrose', 4.6)


def wires(T, G):
    """What lies behind the pilot: the king post over the wing, thin wires from it and from the frame, only a shade lighter than what is behind them, and the end of the keel."""
    for a, b in ((NEARFOOT, (-10, -.6)), (FARFOOT, (14.5, -1)), (POST, NOSE), (POST, TAIL)):
        for x, y in stroke(G.at(a), G.at(b)):
            if 0 <= x < N and 0 <= y < N and T.name[y, x] == T.index('nc_dunesky'):
                T.step[y, x] = min(10, T.step[y, x] + 1.0)
    for q in stroke(G.at(POST), G.at((POST[0], -3))):
        T.dot(*q, 'nc_viaduct', 5.6)
    for q in stroke(G.at((-2, .2)), G.at(TAIL if G.t < .1 else (-5.4, 1.5))):     # on the sand her feet kick where it ends
        T.dot(*q, 'nc_sailgold', 2.6)


def frame(T, G, far):
    """The control frame, a triangle of pale tube: the far upright behind the pilot; the near one and the base bar before."""
    if far:
        for q in stroke(G.at(APEX), G.at(FARFOOT)):
            T.dot(*q, 'nc_viaduct', 4.6)
        return
    for q in stroke(G.at(NEARFOOT), G.at(FARFOOT)):
        T.dot(*q, 'nc_viaduct', 2.0)
    for q in stroke(G.at(APEX), G.at(NEARFOOT)):
        T.dot(*q, 'nc_viaduct', 6.6)


def strap(T, a, m, b):
    """The strap from the keel at a to her back at b, by way of m: slack in a small curve, or taut."""
    for q in stroke(a, m) + stroke(m, b):
        T.dot(*q, 'nc_cloth_white', 3.6)


# ---- the ground, and what lies behind it
SKY = {False: ((0, 16, 25, 28, 32, 38, 48), (.4, .7, 1.05, 2.6, 4.4, 5.8, 7.0)), True: ((0, 6, 12, 18, 28, 41), (.2, .7, 1.9, 3.6, 4.9, 6.5))}


def backdrop(T, art):
    s = SHORE[art]
    T.put(YY >= 0, 'nc_dunesky', whole(np.interp(YY, *SKY[art]), 4))
    wood = 1.6 + 3.0 * vn(XX / 11.0, 0 * XX, 1.0, 14) ** 1.5
    T.put((YY <= s) & (YY > s - wood), 'nc_livewoods', 5.4)
    T.put((YY <= s) & (YY > s - wood * .5), 'nc_livewoods', 4.6)
    if art:                                                                   # two small clouds of a fair day, high over the flight
        puff = np.zeros((N, N))
        for x, y, a, b in ((47, 9, 7, 2.6), (53, 7.4, 5, 3.2), (57, 9.4, 8, 2.0), (11, 6, 4.4, 1.3), (14, 5.4, 3.0, 1.5)):
            puff = np.maximum(puff, 1.3 - ((XX - x) / a) ** 2 - ((YY - y) / b) ** 2)
        T.put((puff > .3) & (YY < 11), 'nc_dunesky', 6.0)
        T.put((puff > .62) & (YY < 10), 'nc_dunesky', 8.6)
    T.put(YY > s, 'nc_soundwater', whole(np.interp(YY - s, (1, 4, 12), (6.6, 5.6, 4.8)) - .5 * (vn(XX / 9.0, YY * 1.3, 1.0, 8) > .66), 2))
    e = np.round(ground(XX, art))
    d = YY - e
    tone = np.interp(d, (0, 3, 9, 26), (7.0, 6.4, 5.7, 4.0 if art else 5.0))
    rip = np.sin((d * 1.0 + 1.6 * vn(XX / 9.0, YY / 7.0, 1.0, 9)) * 1.9 + XX * .10)
    tone = tone - .5 * (rip > .55) * (d > 2)
    T.put(d >= 0, 'nc_jockeysand', whole(tone - .5 * art, 2))
    T.put(d == 0, 'nc_jockeysand', 8.0)


def shade(T, x, half, d0, d1, by, art):
    """A shadow on the sand under column x: it lies between d0 and d1 rows below the edge, whoever throws it."""
    d = YY - np.round(ground(XX, art))
    m = (d >= d0) & (d <= d1) & (np.abs(XX - x) <= half * np.sqrt(np.clip(1 - ((d - (d0 + d1) / 2) / (d1 - d0 + 1.2) * 1.6) ** 2, 0, 1)))
    T.lift(m & (T.name == T.index('nc_jockeysand')), -by)


TUFTS = ((5, 63, (-3, -1, 0, 2), (7, 9, 6, 7)), (12, 64, (-2, 0, 2), (6, 8, 5)), (25, 64, (-1, 1), (5, 4)))


def grass(T, p):
    """Beach grass in front, bent up the slope by the wind; it nods a little."""
    for n, (x, y, roots, tall) in enumerate(TUFTS):
        for u, h in zip(roots, tall):
            push = 3.0 + .9 * np.sin((p + 5 * n + 2 * u) * np.pi / 8)
            for i in range(h + 1):
                T.dot(x + u - push * (i / h) ** 2, y - i, 'nc_duneoats', 3.0 + 4.0 * i / h - (u < 0) * .8)


DUST = {17: ((6, 2), (8, 3), (7, 1), (-6, 2)), 18: ((7, 3), (10, 4), (9, 2), (12, 2), (-7, 3), (8, 1)), 19: ((8, 3), (12, 4), (11, 1), (13, 2), (10, 1)), 20: ((12, 1), (14, 1))}


def dust(T, p, art):
    """Loose sand: a little behind every foot that pushes off, a low spurt before her when she lands."""
    x = X[p]
    out = [(x + u, d) for u, d in DUST.get(p, ())]
    if 3 <= p <= 6 and p % 2 == 1:
        out += [(x - 6, 1), (x - 7, 2)]
    for u, d in out:
        T.dot(u, round(float(ground(u, art))) - d, 'nc_jockeysand', 9.0 - .8 * (d > 3))


# ---- what happens, pose by pose
X = (27, 27, 27, 27, 28, 29, 30, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 39, 40, 41, 41, 41, 41, 41, 40, 38, 37, 35, 34, 31, 30, 28)      # her column
PULL = {23: 20, 24: 18, 26: 14, 28: 10, 30: 6}                                # his, on the way back up
AHEAD = {0: 14, 16: 15, 23: 14, 26: 13}               # how far the young woman is before the pilot
BEHIND = 22                                                                   # and the tall man after her
GAP = {7: 1.4, 8: 3.0, 9: 4.2, 10: 5.2, 11: 6.0, 12: 6.4, 13: 6.0, 14: 5.0, 15: 4.4, 16: 4.0}
ANGLE = {0: 0, 14: 25, 15: 50, 16: 72, 17: 84, 23: 0}                         # how far the body has swung level
FEET = ((-7.4, -4.8), (-8.6, -3.2), (-9.0, -1.4), (-8.6, -3.2))               # her feet on the sand, still running: ankles from the shoulders' column


def place(who, p):
    """The column of each of the three. Beside the flight and on the way back up the two instructors step in turn, now one, now the other."""
    if who == 'pilot':
        return X[p]
    if who == 'man':
        return at_pose(PULL, p) if p >= 23 else X[p // 2 * 2 if 7 < p < 17 else p] - BEHIND
    q = p if p < 8 or 16 < p < 23 else (p - 1) // 2 * 2 + 1
    return X[q] + at_pose(AHEAD, q)


def glider(p, art):
    """The wing at pose p: it hangs over her, or stands on its base bar, nose up, when she lies."""
    x = X[p]
    if 17 <= p <= 22:
        t = {17: 6, 18: 8}.get(p, 10)
        x += 2 + (p == 17)
        u, w = Glider(x, 0, t).at(NEARFOOT)
        return Glider(x, round(ground(u, art)) - w, t)
    y = round(ground(x, art) - lift_off(p, art)) - 17.6
    return Glider(x, y + {16: 1, 23: 3, 24: 1}.get(p, 0) - (p == 1), {1: 2, 7: 2, 8: 2, 9: 1, 14: 2, 15: 4, 16: 5, 23: 2}.get(p, 0))


def grip(G, foot, y):
    """Where an upright passes row y."""
    a, b = G.at(APEX), G.at(foot)
    u = (y - a[1]) / (b[1] - a[1])
    return a[0] + (b[0] - a[0]) * u, y


def pilot(T, p, art):
    x, G, C = X[p], glider(p, art), WHO['pilot']
    g = ground(x, art)
    angle = at_pose(ANGLE, p)
    wires(T, G)
    frame(T, G, True)
    if angle == 0:
        hip = (x - 1, round(g - 5 - lift_off(p, art)) + (p == 23))
        lean = 2
        if p > 23:                                                            # back up the slope, backwards
            legs, toes = stride(STEP, -p)
        else:
            legs, toes = stride(STRIDE, p) if p >= 3 and p < 23 else (STAND, ((1, 0), (1, 0)))
        if p == 23:
            legs = ((1.4, 3.2), (-1.4, 3.2))
        top = hip[1] - 3 + .4
        hands = [within((0, 0), h, 5.1) for h in ((c[0] - (hip[0] + lean + d), c[1] - top) for c, d in ((grip(G, NEARFOOT, top + .8), -.6), (grip(G, FARFOOT, top - .6), .8)))]
        slack = 0 if 7 <= p < 17 else 1.0                                     # to the middle of the back, clear of the hair
        strap(T, G.at((-5.0, .6)), (hip[0] - 4 - slack, hip[1] - 5), (hip[0] - 3, hip[1] - 2))
        person(T, 'pilot', hip, legs, toes, hands[0], hands[1], lean=lean, face='laugh' if p >= 8 else '', neck=2)
        for i, j in ((-1, -1), (0, 0), (1, 0), (-1, 0), (-2, 0)):                       # the harness: a band round hips and back, where the strap ends
            T.dot(hip[0] + i, hip[1] + j, 'nc_cloth_plum', 5.0)
    else:
        level(T, p, x, g, angle, G, art)
    frame(T, G, False)
    if p < 17 or p > 22:                                                      # the near hand closes round the upright
        _, _, (u, w) = ARMS['pilot'][-1]
        for i in (0, -1):
            T.dot(int(np.floor(u + .5)), int(np.floor(w + .5)) + i, C['s'][0], C['s'][1] + .4)
    wing(T, G)


def level(T, p, x, g, angle, G, art):
    """Her body swinging level in the harness, and then on the sand with her feet up."""
    C, a = WHO['pilot'], np.radians(angle)
    on = p >= 17
    s = (x + {14: 0, 15: -1.4, 16: -2.0, 17: 2.0}.get(p, 1.0), (ground(x + 1, art) - 4.0) if on else round(g - 5 - lift_off(p, art)) - 3 + {14: 0, 15: -1.0, 16: -1.0}[p])
    h = (s[0] - 4.0 * np.sin(a), s[1] + 4.0 * np.cos(a)) if not on else (s[0] - 4.0, ground(s[0] - 4, art) - 1.8)
    if on:
        k = [FEET[p % 4], FEET[(p + 2) % 4]]
        ank = [(s[0] + q[0], ground(s[0] + q[0], art) + q[1] + .2) for q in k]
        toes = ((-1, 0), (-1, 0))
    else:
        (u, v), toes = stride(STRIDE, p)
        b = min(a * .75, 1.0)
        ank = [(h[0] + q[0] * np.cos(b) - q[1] * np.sin(b), h[1] + q[0] * np.sin(b) + q[1] * np.cos(b)) for q in (u, v)]
        toes = ((0, 1), (0, 1))
    m = (s[0] * .4 + h[0] * .6 - .5, s[1] * .4 + h[1] * .6 - 1.6)
    if p == 14:                                                               # still nearly upright: down behind the hair, then to the back
        strap(T, G.at((-5.0, .6)), (x - 5, s[1] + 1), (x - 3, s[1] + 2.6))
    else:
        strap(T, (m[0], G.y - 1), m, m)
    hand = [grip(G, NEARFOOT, s[1] + 1.4), grip(G, FARFOOT, s[1])] if not on else [(s[0] + 4.0, ground(s[0] + 4, art) - .8), (s[0] + 5.0, ground(s[0] + 5, art) - 1.4)]
    a, b = (s[0] + .8, s[1] + .6), (s[0] - .2, s[1] + .8)
    limb(T, 'pilot', a, within(a, hand[1], 4.9), 1, True)
    leg(T, C, h, within(h, ank[1], 5.1), -1, True, toes[1])
    leg(T, C, h, within(h, ank[0], 5.1), -1, False, toes[0])
    T.put(bar((s[0] - .4, s[1] + .6), h, 1.75), *C['w'])
    T.put(bar((s[0] - .4, s[1] + 1.4), (h[0], h[1] + 1), .8), *C['v'])
    T.sprite(laugh(HEAD['pilot']), round(s[0]) - 1 + (angle > 40) - 2 * (p == 14), round(s[1]) + (angle > 60), C)
    limb(T, 'pilot', b, within(b, hand[0], 4.9), 1, False)


def mate(T, who, p, art):
    """An instructor: jogs beside the wing tip with a hand at its line."""
    man = who == 'man'
    x = place(who, p)
    g = ground(x, art) + (1 if man else 0)
    tall = 5 if man else 4
    G = glider(p, art)
    back, run = p >= 24, 3 <= p <= 18
    hip = (x, round(g - 5))
    legs, toes = stride(STRIDE, p + (1 if man else 3)) if run else stride(STEP, (p - (not man)) // 2 * 2) if back else (STAND, ((1, 0), (1, 0)))
    f = -1 if back or (p >= 23 if man else p >= 19) else 1
    lean = int(run)
    top = hip[1] - tall + 1.4
    tip = G.at(LEFT if man else RIGHT)
    a, b = ((x + f * (lean + d), top) for d in (-.6, .8))
    free = ((3.9, 1.4), (1.2, 2.4), (-3.7, 2.4), (-2.4, 3.6))[p % 4] if run else ((3.6, 1.8), (2.4, 2.6))[(p - (not man)) // 2 % 2] if back else (1.2, 2.4) if man else (-2.0, 4.5)     # never before the hips
    if not man and 8 <= p <= 16:                                              # flying too: both arms out like wings, tipping
        near, far = ((-4.4, 1.8), (4.2, -2.4)) if (p + 1) % 4 < 2 else ((-4.6, .8), (4.5, -1.4))
        sides = (-1, 1)
    elif man and 17 <= p <= 18:
        near, far, sides = free, (3.0, 2.0), (1, 1)
    elif man and 19 <= p <= 22:                                               # he claps
        near, far, sides = ((3.6, 1.6), (3.0, 1.2), (1, 1)) if p % 2 else ((2.8, 3.0), (3.8, -.2), (1, 1))
    elif 17 <= p <= 22:                                                       # she lifts a hand to her
        near, far, sides = (-2.0, 4.5), (4.3, -1.8), (1, 1)
    else:
        v = np.array((4.2, -1.6)) if f > 0 else np.array((4.8, 1.6))       # ahead of the face, or behind the back when they walk up
        far, near, sides = (f * v[0], v[1]), free, (1, 1 if f > 0 else -1)
        c = (b[0] + v[0], b[1] + v[1])
        m = ((c[0] + tip[0]) / 2, (c[1] + tip[1]) / 2 + 1.4 * (abs(c[0] - tip[0]) > 3 > abs(c[1] - tip[1])))      # a slack cord sags
        if not man and f < 0:
            m = (c[0] + 3.3, c[1] - 3.4)                                      # and the wind bows hers out behind her, clear of the hair
        for q in stroke(c, m) + stroke(m, tip):
            T.dot(*q, 'nc_viaduct', 3.4)
    person(T, who, hip, legs, toes, near, far, lean=lean, tall=tall, turn=f < 0, face='laugh' if 9 <= p <= 23 else '', sides=sides, neck=lean)


_STILL = {}


def scene(p, art):
    p %= BEATS
    if art not in _STILL:
        _STILL[art] = Tones()
        backdrop(_STILL[art], art)
    T = _STILL[art].copy()
    x = X[p]
    down = 17 <= p <= 22
    shade(T, x, 15, 5, 7, .8, art)
    for u, w, d in ((place('woman', p), 3, 0), (place('man', p), 3, 1), (x - 1 - 2 * down, 4 + 4 * down, 0)):
        shade(T, u, w, d + 1, d + 2, 2.6, art)
    mate(T, 'woman', p, art)
    pilot(T, p, art)
    mate(T, 'man', p, art)
    dust(T, p, art)
    grass(T, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'first flight')


if __name__ == '__main__':
    skies = {'the high sky': [(y, pk.shade('nc_dunesky', s)) for y, s in ((0, .4), (16, .7), (25, 1.05))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
