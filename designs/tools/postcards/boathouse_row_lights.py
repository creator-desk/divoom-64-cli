"""boathouse-row-lights: Philadelphia's old boathouses drawn by strings of white lamps across a black river, a runner pulled up short by a dog that has seen a duck; Pennsylvania, on a 64x64 LED panel.

The picture. Night on the west bank of the Schuylkill. Across black water stands a row of old boathouses on one level line, no two alike: steep gables in brick and stone, a round stair turret, a long low green one with its boats' lamp on. Each roof, eave and corner is drawn by a string of small cold white lamps on a solid dark house.
Below each house hangs its own likeness in the water, longer than the house is tall and cut by slow ripples. On our side: a little snow, a cleared path, one lamp post and its gold on the ground.

The story, once a loop (48 frames at 200 ms). A runner comes along the path with a small dog behind and eyes on the way ahead. A drake swims by the other way; the dog turns, digs in, and the runner is pulled up at the end of the lead, jogs on the spot, looks back. The drake turns round and swims out over the lights in the water, the dog's
nose follows, the runner's eyes follow the dog's, and there is the row, all lit. They stand and look, the dog sitting. The runner looks down at the dog and the dog looks up. Then the dog is off after the drake, and it is the runner who is pulled along.

How the loop closes. The drake never leaves the picture: it swims to the right with the dog's eyes on it and back to the left while nobody is there. The runner and the dog go out at the right and come in at the left, on the path that goes round the river, a lap of about eight miles: it is the next lap, and the drake does it to them every time. The water's
ripple moves one whole length a loop, and the wake is worked out from where the drake has been over the last ten poses, round the join. The lamps do not twinkle: the shimmer is all in the water.

Who moves when. The runner and the drake move on the first two frames of each beat of three, the dog and the water on the third, in longer steps. So no frame changes more than a twentieth of the panel by a jump.

The face. The sky takes the upper half, the row stands on rows 23 to 38 with a stout little lighthouse at its far left end, and nothing changes above row 28. The art is another view, nearer the middle of the row: four houses half as large again, their likenesses filling half the panel.

Facts, from written sources (the encyclopedia article on the row, a television report of the relighting in 2024, and two visitors' guides to the river paths): fifteen boathouses on the east bank, late Victorian and Gothic, many of brick; lamps have outlined them since 1979, plain white being the usual setting; the last of them keeps a small lighthouse; a loop of
eight to nine miles runs up one bank and down the other.

Where it departs from them. The houses, their colours and their order are invented, four in each version, and nothing is named, numbered or flagged. The row is about 350 m long; here a house 10 to 15 m high is 11 to 13 rows on the face and 15 to 20 in the art, so that only a part of the row fits. The river is drawn far
narrower than it is. The lamp post is little more than half its true height beside the runner.

Scale. The runner is 20 rows tall with the hat, about twelve to a metre; the dog 11 columns long and 8 rows high, a small terrier; the drake 8 columns, about one and a half times life. The head is 8 rows with its hat, more than twice too large, so that the face has a brow, a nose, a mouth and a chin.

From the series' opener (duquesne_incline_snow.py): the pa_* ramps, the light text pair, `Tones` and the small helpers around it. New here: the ramps `pa_rowlight`, `pa_lightwater` and `pa_cloth_rose`; `string`, `slopes`, `gable`, `hall`, `turret`, `bay` and `pane` (houses from their measures, each edge a string of lamps), `halo`,
`river` (each house upside down in broken water), `wake`, `bank`, `lamp`, `glow`; `limb` and `runner` (a jogging figure from joints, a planted foot staying where it is for two poses), `hound`, `duck`, `lead`, `breath`; `steady` (holds the pixels that would blink).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'boathouse-row-lights'
FRAMES, SPEED = 48, 200
META = {"title": "Boathouse Row", "category": "creative",
        "description": "White lights draw the old boathouses of Philadelphia on the black Schuylkill. A runner would have gone by without looking up, but the dog has seen a duck. "
                       "#philadelphia #night #pixelart"}
# the series' light text pair
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({     # from duquesne_incline_snow.py, the opener of the series
    'pa_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'pa_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'pa_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    'pa_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'pa_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'pa_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'pa_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'pa_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'pa_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'pa_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'pa_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'pa_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'pa_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'pa_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'pa_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'pa_citylight': pk.make_ramp(['#141C3A', '#283254', '#4C4A66', '#A8785C', '#EDB868', '#FFEEB8']),
    'pa_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'pa_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'pa_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'pa_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'pa_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'pa_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'pa_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'pa_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    # ---- new here
    'pa_rowlight': pk.make_ramp(['#141C38', '#36466E', '#6C80A8', '#A8BCD4', '#E0EAF2', '#FFFFFF']),      # the strings of small white lamps, cold white
    'pa_lightwater': pk.make_ramp(['#070D20', '#122040', '#2A4268', '#567498', '#94AEC4', '#DCE8EE']),   # the same light on black water
    'pa_cloth_rose': pk.make_ramp(['#38103C', '#741A54', '#B42C6C', '#E2568A', '#F896B0', '#FFDCE0']),
})
FINE = ('pa_night', 'pa_blackwater', 'pa_citywater', 'pa_nightsnow', 'pa_lightwater', 'pa_rowlight')   # quarter steps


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# water: the first row of the river; bank: the first row of the near bank; foot: the row the runner's and the dog's feet stand on; stretch: how much longer a house is in the water than on land
PLAN = {
    True: dict(water=25, bank=56, foot=61, stretch=1.55, sky=[(0, 1.2), (12, 2.4), (24, 3.8)], duck=49),
    False: dict(water=39, bank=57, foot=62, stretch=1.45, sky=[(0, 0.8), (14, 1.8), (26, 3.0), (38, 3.8)], duck=51),
}


# ---- the houses: solid dark shapes, each with a string of small lamps along its edges

def string(T, pts, step=9.0):
    """A string of lamps along pixels: every second lamp a little nearer to us, so that the line is beaded and still a line."""
    for i, (x, y) in enumerate(pts):
        T.dot(x, y, 'pa_rowlight', step - (2.6 if i % 2 else 0))


def slopes(cx, apex, foot, run):
    """The two slopes of a gable from its apex row to its foot row, `run` columns to a row, mirrored about cx (a whole or half column)."""
    left, right, last = [], [], -1
    for y in range(apex, foot + 1):
        far = int(np.floor((y - apex) * run + 1e-6))
        for d in range(min(last + 1, far), far + 1):
            left.append((int(np.ceil(cx)) - d - (cx % 1 > 0) * 1 + (0 if cx % 1 else 0), y))
            right.append((int(np.ceil(cx)) + d, y))
        last = far
    return left, right


def gable(T, cx, apex, eave, foot, run, wall, tone, roof=None, corners=True, tie=False, step=9.0):
    """A gabled front: its triangle and wall filled, lamps up both slopes and down the corners. roof: fill the triangle as a roof. tie: a string across at the eave."""
    left, right = slopes(cx, apex, eave, run)
    a, b = min(x for x, _ in left), max(x for x, _ in right)
    for (x, y) in left:
        T.put(box(x, y, 2 * cx - x, y), *(roof or (wall, tone + 0.5)))
    T.put(box(a, eave + 1, b, foot), wall, tone)
    if corners:
        for x in (a, b):
            string(T, [(x, y) for y in range(eave + 1, foot + 1)], step - 3.4)
    if tie:
        string(T, [(x, eave) for x in range(a + 1, b)], step - 2.0)
    string(T, left, step)
    string(T, right, step)
    return a, b


def hall(T, x0, x1, top, eave, foot, run, wall, tone, step=9.0):
    """A long low house seen from its side: a hipped roof with a lit ridge, slopes and eave, and the wall under it."""
    for y in range(top, eave + 1):
        d = int((eave - y) * run)
        T.put(box(x0 + d, y, x1 - d, y), 'pa_slateroof', 1.6)
    T.put(box(x0, eave + 1, x1, foot), wall, tone)
    for s, x in ((1, x0), (-1, x1)):
        string(T, [(x + s * int((eave - y) * run), y) for y in range(eave, top, -1)], step - 0.6)
        string(T, [(x, y) for y in range(eave + 1, foot + 1)], step - 3.4)
    d = int((eave - top) * run)
    string(T, [(x, top) for x in range(x0 + d, x1 - d + 1)], step)
    string(T, [(x, eave) for x in range(x0, x1 + 1)], step - 1.0)


def bay(T, x0, x1, top, foot, lit=0.0):
    """A boat bay: a wide dark door with a darker mouth, or lamplight behind it."""
    T.put(box(x0, top, x1, foot), 'pa_window' if lit else 'pa_shutter_black', lit or 0.8)
    if lit:
        T.put(box(x0, top, x1, top), 'pa_window', lit - 1.6)


def pane(T, x0, x1, y0, y1, lit=0.0):
    """A window: one sheet of glass, dark or lit."""
    T.put(box(x0, y0, x1, y1), 'pa_window' if lit else 'pa_shutter_black', lit or 1.6)


def turret(T, cx, apex, eave, foot, half, wall, tone):
    """A round stair turret with a steep cap, wider than its shaft by a column at the eave."""
    run = (half + 1) / (eave - apex)
    left, right = slopes(cx, apex, eave, run)
    for x, y in left:
        T.put(box(x, y, 2 * cx - x, y), 'pa_slateroof', 1.8)
    T.put(box(cx - half, eave + 1, cx + half, foot), wall, tone)
    T.put(box(cx + half, eave + 1, cx + half, foot), wall, tone - 0.8)
    string(T, left)
    string(T, right)
    string(T, [(x, eave) for x in range(int(cx - half), int(cx + half) + 1)], 7.4)


def houses(T, art):
    W = PLAN[art]['water'] - 1
    if art:
        # 1, cut by the left edge: a broad gable of dark stone with a lit club room
        gable(T, 2, 8, 15, W, 1.0, 'pa_ledge', 2.3, tie=True)
        pane(T, 1, 3, 12, 13)
        pane(T, -1, 5, 18, 19, 5.0)
        bay(T, 0, 4, 22, W)
        # 2: brick, a steep front gable at the left and a round turret at the right
        hall(T, 13, 31, 13, 16, W, 1.0, 'pa_brick', 1.3)
        gable(T, 18, 6, 14, W, 0.75, 'pa_brick', 1.7)
        pane(T, 17, 19, 12, 13, 5.4)
        pane(T, 16, 17, 17, 18)
        bay(T, 16, 20, 21, W)
        turret(T, 28, 6, 11, W, 3, 'pa_brick', 1.7)
        pane(T, 27, 28, 14, 15)
        # 3: long and low, green boards, a wide dormer off the middle, one bay lit
        hall(T, 33, 49, 14, 18, W, 1.0, 'pa_shutter_green', 1.9)
        gable(T, 39, 11, 15, 17, 1.0, 'pa_shutter_green', 2.3, corners=False)
        pane(T, 38, 40, 15, 16)
        bay(T, 36, 39, 21, W, 5.4)
        bay(T, 43, 46, 21, W)
        # 4, cut by the right edge: the tall one, two unlike gables
        gable(T, 60, 5, 13, W, 1.0, 'pa_stone', 1.7, tie=True)
        gable(T, 54, 11, 15, W, 1.0, 'pa_stone', 2.0)
        pane(T, 59, 61, 9, 11)
        pane(T, 61, 63, 16, 17, 5.2)
        pane(T, 53, 55, 17, 18)
        bay(T, 60, 63, 21, W)
    else:
        # the far end of the row at the left: a stout little lighthouse on its rock
        T.put(box(1, 29, 6, W), 'pa_stone', 1.9)
        T.put(box(5, 29, 6, W), 'pa_stone', 1.2)
        T.put(box(2, 26, 5, 27), 'pa_lamp', 7.4)
        T.put(box(5, 26, 5, 27), 'pa_lamp', 5.0)
        string(T, [(x, 28) for x in range(0, 8)], 8.8)
        string(T, [(1, 25), (2, 24), (3, 23), (4, 23), (5, 24), (6, 25)], 9.0)
        T.put(box(2, 25, 5, 25) | box(3, 24, 4, 24), 'pa_slateroof', 1.8)
        for x in (1, 6):
            string(T, [(x, y) for y in range(29, W + 1)], 6.6)
        pane(T, 3, 4, 32, 33)
        # brick with a round turret
        hall(T, 9, 21, 30, 33, W, 1.0, 'pa_brick', 1.7)
        gable(T, 12, 28, 32, W, 1.0, 'pa_brick', 1.9)
        bay(T, 11, 13, 36, W)
        turret(T, 20, 26, 30, W, 2, 'pa_brick', 1.9)
        pane(T, 15, 16, 35, 36, 5.2)
        # long, low and green
        hall(T, 23, 35, 31, 34, W, 1.0, 'pa_shutter_green', 2.1)
        bay(T, 26, 28, 36, W, 5.4)
        bay(T, 31, 33, 36, W)
        # tall, pale stone, one great gable
        gable(T, 42, 27, 32, W, 1.0, 'pa_stone', 1.9, tie=True)
        pane(T, 41, 43, 30, 30)
        pane(T, 44, 45, 34, 35, 5.0)
        bay(T, 39, 41, 36, W)
        # two gables of unlike size, cut by the right edge
        hall(T, 49, 68, 29, 32, W, 1.0, 'pa_ledge', 2.1)
        gable(T, 59, 26, 32, W, 1.0, 'pa_ledge', 2.5)
        pane(T, 58, 60, 31, 32, 5.2)
        pane(T, 51, 52, 34, 35)
        bay(T, 57, 61, 36, W)


def shore(T, art):
    """Night sky with few stars, the dark wooded hill behind the row, plain far blocks, the houses, the snowy apron at the water."""
    P = PLAN[art]
    W = P['water']
    T.put(YY < W, 'pa_night', whole(sky_steps(P['sky'], YY), 4))
    for x, y, s in ((8, 3, 8.0), (23, 1, 7.4), (41, 4, 8.4), (52, 1, 7.4), (36, 7, 7.2)) if art else ((3, 4, 8.0), (7, 13, 7.2), (59, 3, 8.4), (61, 15, 7.4), (30, 1, 7.4)):
        T.dot(x, y, 'pa_night', s)
    for x0, x1, h in ((44, 47, 13), (48, 51, 10), (31, 35, 9)) if art else ((46, 48, 9), (22, 26, 9)):                   # far blocks
        T.put(box(x0, W - h, x1, W), 'pa_citylight', 2.4)
        T.dot(x0 + 1, W - h + 2, 'pa_citylight', 5.6)
    top = W - (9.0 if art else 7.0) - 3.0 * vn(XX / 5.0, 0 * XX, 1.0, 3) - 1.6 * vn(XX / 1.7, 0 * XX, 1.0, 5)
    T.put((YY >= top) & (YY < W), 'pa_hillside', whole(1.2 + 0.9 * (vn(XX / 1.6, YY / 2.0, 1.0, 8) - 0.5), 2))
    houses(T, art)
    T.put(YY == W - 1, 'pa_nightsnow', whole(3.0 + 3.6 * (vn(XX / 3.0, YY, 1.0, 9) - 0.5), 4))


# ---- the river

def river(T, art, p):
    """Black water with the lights in it: every house upside down below itself and drawn out, wavering slowly; dark ripples cut it into pieces, and the duck's wake bends it further."""
    P = PLAN[art]
    W, Z = P['water'], P['stretch']
    base = 1.3 + 1.2 * (vn(XX / 9.0, YY / 1.1, 1.0, 21) - 0.5) + np.interp(YY - W, [0, 8, 30], [0.9, 0.2, 0.0])
    T.put((YY >= W) & (YY < P['bank'] + 1), 'pa_blackwater', whole(base, 4))
    S = still(art)
    bend, crest = wake(art, p)
    d = (YY - W).astype(int)
    amp = np.interp(d, [0, 3, 30], [0.2, 0.7, 1.7])
    sway = amp * np.sin(2 * np.pi * (d / np.interp(d, [0, 30], [5.0, 9.0]) - p / 32.0))              # one ripple's length a loop
    x = np.clip(np.round(XX + sway + bend), 0, N - 1).astype(int)
    r = np.clip(W - 2 - np.floor((d + 0.5) / Z), 0, N - 1).astype(int)                        # the row of the house this row of water shows; the snowy apron is left out
    lit = np.where(S.isa('pa_rowlight'), S.step, 0)
    for way in (0, 1):
        lit = np.maximum(lit, np.maximum(np.roll(lit, 1, way), np.roll(lit, -1, way)) * (lit > 0))             # the beads run together
    level = (lit > 0) & (np.roll(lit, 1, 1) > 0) & (np.roll(lit, -1, 1) > 0)                          # ridges and eaves lie fainter on the water than slopes and corners
    lit = lit * np.where(level, 0.62, 1.0)
    cold = lit[r, x]
    soft = np.maximum(lit[r, np.clip(x - 1, 0, N - 1)], lit[r, np.clip(x + 1, 0, N - 1)])
    warm = np.where(S.isa('pa_window', 'pa_lamp') & (S.step > 4), S.step, 0)[r, x] * (d < 18 if art else d < 13)
    cut = (d % 5 == 3) | (d > 9) & (d % 5 == 0)                                                       # rows where the water leans away from the lights
    cut &= vn(XX / 4.0, YY * 1.0, 1.0, 23) < 0.72
    on = (YY >= W) & (YY < P['bank'] + 1) & (r > 0)
    on &= YY > W
    for name in ('pa_brick', 'pa_ledge', 'pa_stone', 'pa_shutter_green', 'pa_slateroof'):
        T.put(on & ~cut & S.isa(name)[r, x], name, whole((1.1 if name == 'pa_brick' else 0.8) - d * 0.012, 4))
    T.put(on & (soft > 0) & ~cut, 'pa_lightwater', whole(0.9 + soft * 0.24 - d * 0.03, 4))
    T.put(on & (cold > 0), 'pa_lightwater', whole((1.0 + cold * 0.80 - d * 0.075) * np.where(cut, 0.55, 1.0), 4))
    T.put(on & (warm > 0), 'pa_citywater', whole(np.where(cut, 3.2, 6.4 - d * 0.05), 4))
    T.put((crest > 0) & on, 'pa_lightwater', whole(np.clip(np.maximum(T.step, 1.5) + crest, 0, 7.0), 4))


# ---- the near bank

def halo(im, art):
    """The strings' own faint light on the air and the walls beside them."""
    S = still(art)
    lit = np.where(S.isa('pa_rowlight'), S.step / 10.0, 0)
    q = np.zeros((N, N))
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            q += np.roll(lit, (dy, dx), (0, 1)) * np.exp(-(dx * dx + dy * dy) / 2.2)
    q = np.where((YY < PLAN[art]['water']) & (lit == 0), np.clip(q * 0.085, 0, 0.30), 0)
    q = np.round(q * 24) / 24
    im += (np.array([150.0, 186.0, 226.0]) - im) * q[..., None]


def bank(T, art):
    """Our side: a thin fall of snow, a cleared path along the water, one lamp at the right and its gold on the snow."""
    P = PLAN[art]
    B = P['bank']
    edge = B + (vn(XX / 6.0, 0 * XX, 1.0, 31) > 0.55)
    T.put(YY >= edge, 'pa_nightsnow', whole(4.4 + 1.2 * (vn(XX / 5.0, YY / 1.5, 1.0, 32) - 0.5), 4))
    T.put(YY == edge, 'pa_nightsnow', 5.0)
    path = (YY >= P['foot'] - 1) & (YY <= P['foot'] + 1)
    T.put(path, 'pa_asphalt', whole(2.6 + 0.6 * (vn(XX / 3.0, YY, 1.0, 33) - 0.5), 2))
    T.put((YY == P['foot'] + 1) & (vn(XX / 4.0, 0 * XX, 1.0, 34) > 0.6), 'pa_nightsnow', 4.6)
    T.put(YY > P['foot'] + 1, 'pa_nightsnow', 4.8)


LAMP = 60


def lamp(T, art):
    foot = PLAN[art]['bank'] + 1
    top = foot - 23
    T.put(box(LAMP, top + 6, LAMP, foot), 'pa_shutter_black', 3.6)
    T.put(box(LAMP - 1, foot - 1, LAMP + 1, foot), 'pa_shutter_black', 3.0)
    T.sprite(['.s.', 'sss', 'kkk', 'gGg', 'gGg', 'gGg', 'kkk'], LAMP - 1, top + 6, dict(s=('pa_nightsnow', 7.0), k=('pa_shutter_black', 2.4), g=('pa_lamp', 7.0), G=('pa_lamp', 9.4)))


def glow(im, art):
    """The lamp's warm light laid on what is painted: a pool on the bank and a soft round about the glass."""
    foot = PLAN[art]['bank'] + 1
    a = 0.80 * np.clip(1 - np.hypot((XX - LAMP + 2) / 34.0, (YY - foot - 2) / 11.0), 0, 1) ** 0.8 * (YY >= PLAN[art]['bank'])
    r = np.hypot(XX - LAMP, YY - (foot - 19))
    a = np.maximum(a, 0.30 * np.clip(1 - r / 9.0, 0, 1) * (r > 2.4) * (YY < PLAN[art]['bank']))
    a = np.round(a * 12) / 12
    lum = im @ [0.299, 0.587, 0.114]
    im += (np.array([255.0, 178.0, 96.0]) * np.clip(0.16 + 0.80 * lum[..., None] / 115.0, 0, 1) - im) * a[..., None]


# ---- the three of them: what each does at each pose

# the duck's middle column: over to the right with the dog's eyes on it, and back to the left while nobody looks
DUCK = {0: 15, 1: 17, 2: 19, 3: 21, 4: 24, 5: 28, 6: 34, 7: 40, 8: 46, 9: 51, 10: 54, 11: 54, 12: 54, 13: 54, 14: 53, 15: 53, 16: 51, 17: 48, 18: 44, 19: 40, 20: 36, 21: 32, 22: 28, 23: 24, 24: 20, 25: 16, 26: 12, 27: 9, 28: 7, 29: 7, 30: 9, 31: 12}
# runner: (hip column, pose); dog: (middle column, pose)
RUN = {0: (34, 'back'), 1: (34, 'back'), 2: (34, 'back'), 3: (34, 'back'), 4: (34, 'down'), 5: (34, 'down'), 6: (34, 'back'), 7: (34, 'tug'), 8: (35, 'pulled'),
       **{9 + i: (40 + 5 * i, 'ABCD'[(i + 1) % 4]) for i in range(8)}, **{19 + i: (-7 + 5 * i, 'ABCD'[i % 4]) for i in range(8)},
       27: (33, 'yank'), 28: (33, 'jog1'), 29: (33, 'jog2'), 30: (34, 'behind'), 31: (34, 'turn')}
# the dog moves once a beat, on the frame on which the runner holds, in bounds of ten columns: so the two never change the picture together
HOUND = {0: (21, 'sit'), 1: (21, 'sit'), 2: (21, 'fond'), 3: (27, 'keen'), 4: (48, 'pull1'), 5: (62, 'go2'), 6: (71, 'go1'), 7: (81, 'go2'), 10: (-18, 'go1'), 11: (-8, 'go2'), 12: (2, 'go1'), 13: (11, 'stop'), 14: (15, 'dig'), 15: (17, 'keen')}


def wake(art, p):
    """What the duck's passing does to the water at a pose: how many columns each pixel's picture is pushed aside, and how much lighter the crests of the wake are. Worked out from its places over the last ten poses, round the loop, so it closes by itself."""
    y0 = PLAN[art]['duck']
    bend, crest = np.zeros((N, N)), np.zeros((N, N))
    for t in range(1, 11):
        a, b = DUCK[(p - t) % 32], DUCK[(p - t + 1) % 32]
        if a == b:
            continue
        cols = (XX > min(a, b) - 0.5) & (XX <= max(a, b) - 0.5)
        half = 0.5 + 0.55 * t
        fade = 1 - t / 11.0
        off = np.abs(YY - y0)
        bend += np.where(cols & (off <= half + 0.5), 2.4 * fade * np.sin(1.7 * YY + 1.1 * t), 0)
        crest = np.maximum(crest, np.where(cols & (np.abs(off - round(half)) < 0.5), 3.4 * fade, 0))
    return bend, crest


INK = dict(W=('pa_cloth_white', 7.0), q=('pa_cloth_rose', 4.4), h=('pa_hair', 3.0), H=('pa_hair', 4.0), P=('pa_hair', 3.6), s=('pa_skin', 6.0), S=('pa_skin', 5.0), m=('pa_skin', 4.2), e=('pa_hair', 0.0), w=('pa_cloth_white', 8.0),
           j=('pa_cloth_rose', 5.0), J=('pa_cloth_rose', 4.4), i=('pa_cloth_rose', 5.6), t=('pa_cloth_plum', 3.6), T=('pa_cloth_plum', 3.0), k=('pa_paint_yellow', 7.4), K=('pa_paint_yellow', 5.0), g=('pa_wool', 5.6), G=('pa_wool', 4.0))
# heads looking right, 8 columns and 8 rows: a tail of hair, two columns of it at the back, the face straight from forehead to chin, and the nose alone one column out
SIDE = ['..wWwW..', '.WwWwWw.', '.qqqqqq.', '.hhssss.', 'Phhsses.', 'PhhSssss', 'PhSssms.', '.hSssss.']
HEAD = {'on': SIDE, 'back': ['..WwW..', '.wWwWw.', '.qqqqq.', '.hhHhh.', '.hhHhh.', '.hhHhh.', '.hhPhh.', '..hPh..']}


def limb(T, pts, name, wide=2):
    """An arm or leg along points, `wide` columns thick."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
            for d in range(wide):
                T.dot(int(np.floor(x + 0.5)) + d, int(np.floor(y + 0.5)), *INK[name])


# legs from the hip (0, 0): knee, ankle; the shoe's column at the ankle; rows count down. arms from the shoulder: elbow, hand
GAIT = {
    'A': dict(near=[(0, 0), (2, 2), (3, 5)], far=[(0, 0), (-1, 3), (-4, 3)], arm=[(0, 0), (-1, 2), (2, 4)], other=[(1, 0), (2, 2), (4, 1)], bob=0),
    'B': dict(near=[(0, 0), (0, 3), (-2, 5)], far=[(0, 0), (2, 2), (1, 4)], arm=[(0, 0), (-1, 2), (2, 5)], other=[(1, 0), (1, 2), (3, 2)], bob=1),
    'C': dict(far=[(0, 0), (2, 2), (3, 5)], near=[(0, 0), (-1, 3), (-4, 3)], arm=[(0, 0), (-1, 2), (2, 4)], other=[(1, 0), (-1, 2), (-1, 4)], bob=0),
    'D': dict(far=[(0, 0), (0, 3), (-2, 5)], near=[(0, 0), (2, 2), (1, 4)], arm=[(0, 0), (-1, 2), (2, 5)], other=[(1, 0), (0, 2), (1, 3)], bob=1),
    'yank': dict(near=[(0, 0), (2, 1), (4, 3)], far=[(0, 0), (-1, 3), (-1, 5)], arm=[(0, 0), (-3, 2), (-6, 4)], other=[(1, 0), (3, 1), (5, -1)], bob=0),
    'jog1': dict(near=[(0, 0), (0, 3), (0, 5)], far=[(0, 0), (2, 2), (0, 3)], arm=[(0, 0), (-3, 2), (-5, 4)], other=[(1, 0), (2, 2), (4, 1)], bob=0),
    'jog2': dict(far=[(0, 0), (0, 3), (0, 5)], near=[(0, 0), (2, 2), (0, 3)], arm=[(0, 0), (-3, 2), (-5, 5)], other=[(1, 0), (1, 2), (3, 3)], bob=1),
    'behind': dict(near=[(0, 0), (0, 3), (0, 5)], far=[(-1, 0), (-2, 3), (-2, 5)], arm=[(0, 0), (-2, 2), (-3, 4)], other=[(1, 0), (2, 2), (2, 4)], bob=0),
    'pulled': dict(near=[(0, 0), (1, 3), (0, 5)], far=[(0, 0), (-2, 2), (-3, 5)], other=[(1, 0), (2, 3), (3, 4), (7, 4)], arm=[(0, 0), (-2, 2), (-3, 1)], bob=0),
}
BACK = ['.jjPPjj.', 'jjjPPjjj', 'jjjPPjjj', 'JjjjPjjJ', 'Jj.jjj.J', 'g.JJJJ.g', '..tttt..', '..tt.tt.', '..tt.tt.', '..TT.TT.', '..TT.TT.', '..kk.kk.']


def runner(T, art, p):
    """The runner at a pose; returns the hand that holds the lead and the mouth, or None when out of the picture."""
    if p not in RUN:
        return None, None
    x, how = RUN[p]
    foot = PLAN[art]['foot']
    if how in ('back', 'down', 'tug', 'turn'):
        T.sprite(BACK if how == 'back' else [row.replace('P', 'j') for row in BACK], x - 4, foot, INK)
        if how == 'back':
            T.sprite(HEAD['back'], x - 4, foot - 12, INK)
        else:
            T.sprite(HEAD['on'], x - 4 - (how == 'down'), foot - 12 + (how == 'down'), INK, flip=how != 'tug')
        return (x - 4 if how != 'tug' else x + 3, foot - 6), (x - 6 if how in ('down', 'turn') else x + 5, foot - 13)
    q = GAIT[how]
    b = q['bob']
    hip, neck = foot - 5 - b, foot - 11 - b
    lean = 1 if how in 'ABCD' or how == 'pulled' else 0

    def leg(pts, name, shoe):
        pts = [(x - 1 + a, hip + c + (b if i == 2 and c == 5 else 0)) for i, (a, c) in enumerate(pts)]
        limb(T, pts, name)
        ax, ay = pts[-1]
        if pts[-1][1] - hip >= 4:
            T.put(box(ax, ay, ax + 2, ay), *INK[shoe])
        else:
            T.put(box(ax - 1, ay, ax - 1, ay + 1), *INK[shoe])

    def arm(pts, name, hand):
        pts = [(x - 1 + lean + a, neck + 1 + c) for a, c in pts]
        limb(T, pts, name)
        hx, hy = pts[-1]
        T.put(box(hx, hy, hx + 1, hy), *INK[hand])
        return hx, hy
    o = arm(q['other'], 'J', 'G')
    leg(q['far'], 'T', 'K')
    leg(q['near'], 't', 'k')
    for r in range(neck, hip + 1):
        dx = lean if r < neck + 3 else 0
        T.put(box(x - 2 + dx, r, x + 2 + dx, r), *INK['j' if r < hip else 'J'])
        T.put(box(x + 2 + dx, r, x + 2 + dx, r), *INK['i'])
    flip = how in ('jog1', 'jog2', 'behind')
    T.sprite(HEAD['on'], x - 4 + lean + flip, neck - 1, INK, flip=flip)
    h = arm(q['arm'], 'i' if how in ('yank', 'jog1', 'jog2') else 'J', 'g')
    return (o if how == 'pulled' else h), (x - 5 if flip else x + 5 + lean, neck - 2)


COAT = dict(w=('pa_dog', 9.0), W=('pa_dog', 7.2), v=('pa_nightsnow', 6.4), o=('pa_dog', 4.4), O=('pa_dog', 3.4), e=('pa_hair', 0.0), k=('pa_dog', 2.4), r=('pa_cloth_rose', 5.2))
DOG = {
    'keen': ['......oww..', 'w....oowew.', '.w...oowwwk', '.wwwwwrww..', '.wwwwwwr...', '.WWWWwww...', '.w.W..w.W..', '.w.W..w.W..'],
    'go1': ['......oww..', '.....oowew.', 'ww...oowwwk', '.wwwwwrww..', '.wwwwwwr...', '.WWWwwww...', 'ww.....www.', 'w........ww'],
    'go2': ['......oww..', 'w....oowew.', '.w...oowwwk', '.wwwwwrww..', '.wwwwwwr...', '.WWWwwww...', '..wwW.wW...', '...wWwW....'],
    'pull1': ['.......oww.', '......oowew', 'w....woowwk', '.wwwwwwrw..', '.wwwwwwr...', '.WWWwwww...', '.ww.W..www.', 'ww.W......w'],
    'stop': ['..wwo......', '.wewoo....w', 'kwwwoo...w.', '..wwrwwwww.', '...rwwwwww.', '..wwwwWWWW.', '.ww.W..w.W.', 'ww.W...w.W.'],
    'dig': ['..wwo......', '.wewoo.....', 'kwwwoo.....', '..wwrwww...', '...rwwwwww.', '..wwwwwwwww', '.ww.WWwWww.', 'ww.WW..wwW.'],
    'sit': ['..www..', '.owwwo.', '.owwwo.', '.orrro.', '..www..', '.wwwww.', '.wwwwww', '.WWWWW.'],
    'fond': ['...wek.', '..oowww', '..oowW.', '..orr..', '.wwww..', '.wwwww.', 'wwwwww.', '.WWwwww'],
}


def hound(T, art, j):
    """The dog; returns its collar's place."""
    if j not in HOUND:
        return None
    x, how = HOUND[j]
    rows = DOG[how]
    x0 = x - len(rows[0]) // 2
    T.sprite(rows, x0, PLAN[art]['foot'], COAT)
    for j, r in enumerate(rows):
        if 'r' in r:
            return x0 + r.index('r'), PLAN[art]['foot'] - len(rows) + 1 + j
    return None


DRAKE = dict(g=('pa_shutter_green', 5.0), G=('pa_shutter_green', 3.6), y=('pa_paint_yellow', 6.4), e=('pa_hair', 0.0), w=('pa_cloth_white', 7.6), c=('pa_bark', 4.6), a=('pa_wool', 7.6), A=('pa_wool', 6.0), k=('pa_shutter_black', 1.4))
DUCKS = {
    'swim': ['.....gg.', '.....gey', '.....ww.', 'k.aaacc.', '.AaaaAc.'],
    'front': ['..gg..', '..eg..', '..yw..', '.caaa.', '.cAAa.'],
}


def duck(T, art, p, near):
    """The drake, one pixel clear of the runner in front of it, and left out while only scraps of it would show."""
    x = DUCK[p]
    left = 15 <= p <= 29
    how = 'front' if p in (14, 15, 29) else 'swim'
    D = Tones()
    D.sprite(DUCKS[how], x - 4 if how == 'swim' else x - 3, PLAN[art]['duck'], DRAKE, flip=left and how == 'swim')
    on = (D.step >= 0) & ~near
    if on.sum() < 11:
        return on & False
    for i, name in enumerate(D.names):
        T.put(on & (D.name == i), name, D.step)
    return on


def lead(T, a, b):
    """The dog's lead from the hand to the collar, every pixel touching the next: far apart it runs level from the hand and dips to the collar over the last columns; near, it hangs a little."""
    (x0, y0), (x1, y1) = a, b
    n, way = abs(x1 - x0), 1 if x1 > x0 else -1
    if n > 9:
        rows = [y0 + (y1 - y0) * max(0, i - n + 4) / 4 for i in range(n + 1)]
    else:
        rows = [y0 + (y1 - y0) * i / max(n, 1) + 9.6 * i * (n - i) / max(n, 1) ** 2 for i in range(n + 1)]
    rows = [int(np.floor(r + 0.5)) for r in rows]
    for i in range(1, n + 1):
        u, v = rows[i - 1], rows[i]
        for r in range(min(v, u + 1), max(v, u - 1) + 1):
            if (i, r) != (n, y1):
                T.dot(x0 + way * i, r, 'pa_cloth_rose', 5.6)


BREATH = {1: (0, 2), 2: (1, 3), 3: (2, 2), 5: (0, 2), 28: (0, 2), 29: (1, 3), 11: (0, 2), 24: (0, 2), 21: (0, 2)}


def breath(im, art, p, mouth):
    """A small cloud at the mouth: it grows, rises and thins."""
    if p not in BREATH or mouth is None:
        return
    age, size = BREATH[p]
    x, y = mouth
    way = -1 if RUN[p][1] in ('down', 'jog1', 'jog2', 'behind', 'turn') else 1
    for i in range(size):
        for j in range(2):
            u, v = x + way * (i + age), y - age - j + (i == 0)
            if 0 <= u < N and 0 <= v < N and not (j and i == size - 1):
                im[v, u] += (np.array(rgb(pk.shade('pa_steam', 6.0)), float) - im[v, u]) * (0.62 - 0.14 * age)


# ---- the whole picture

_STILL, _CACHE = {}, {}


def still(art):
    if art not in _STILL:
        T = Tones()
        shore(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(k, art, solid=None):
    """Frame k. The runner and the duck go by the 32 poses, on two frames of every three; the dog and the water by 16 steps, on the third. solid: filled with where the runner, the dog and the duck are."""
    p, j = beat(k % FRAMES), (k // 3 + (k % 3 == 2)) % 16
    T = still(art).copy()
    river(T, art, 2 * j)
    F, G, H = Tones(), Tones(), Tones()
    hand, mouth = runner(F, art, p)
    collar = hound(G, art, j)
    near = F.step >= 0
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        near |= np.roll(F.step >= 0, (dy, dx), (0, 1))
    drake = duck(T, art, p, near)
    bank(T, art)
    lamp(T, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    halo(im, art)
    glow(im, art)
    if hand and collar:
        lead(H, hand, collar)
    for layer in (F, G, H):
        layer.lay(im)
    if solid is not None:
        solid[:] = (F.step >= 0) | (G.step >= 0) | (H.step >= 0) | drake
    breath(im, art, p, mouth)
    return im


def steady(F, solid):
    """Hold the few pixels that the runner, the dog or the lead would switch on, off and on again within half a second: such a pixel keeps the colour of the frame before or after, the darker by choice. The water gives way first; a pixel of a figure (`solid`) only when there is no other. The poses are placed so that no figure has to. Rounds run until none is left."""
    lum = np.array([0.299, 0.587, 0.114])
    F = F.copy()
    for _ in range(24):
        bad = {q for d in (8, 12) for q in pk._flickers(F @ lum, SPEED / 1000.0, d, pk.FLICKER_SECONDS)}      # a small step before the first can hide a pixel at one measure
        for x, y in sorted(bad):
            for k in range(FRAMES):
                a, b, c, d = (F[(k + i) % FRAMES, y, x] for i in range(4))
                u, v, w = (b - a) @ lum, (c - b) @ lum, (d - c) @ lum
                if min(abs(u), abs(v), abs(w)) >= 8 and u * v < 0 and v * w < 0:
                    one, two = solid[(k + 1) % FRAMES, y, x], solid[(k + 2) % FRAMES, y, x]
                    if two and not one or one == two and u > 0:
                        F[(k + 1) % FRAMES, y, x] = a
                    else:
                        F[(k + 2) % FRAMES, y, x] = d
        if bad:
            continue
        L, dips = pk.lightness(F), 0                                       # then the dips of one frame between two light ones
        fast = [(x, y) for y in range(N) for x in range(N) if np.ptp(L[:, y, x]) >= 7]
        for x, y in fast:
            low, tops = int(np.argmin(L[:, y, x])), pk._peaks(L[:, y, x], 7.0)
            for a, b in zip(tops, tops[1:] + [t + FRAMES for t in tops[:1]]):
                if b - a == 2:
                    F[(low + a + 1) % FRAMES, y, x] = F[(low + b) % FRAMES, y, x]
                    dips += 1
        if not dips:
            break
    return F


def film(art):
    if art not in _CACHE:
        solid = np.zeros((FRAMES, N, N), bool)
        _CACHE[art] = steady(np.stack([np.clip(scene(k, art, solid[k]), 0, 255).round() for k in range(FRAMES)]), solid)
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('pa_night', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
