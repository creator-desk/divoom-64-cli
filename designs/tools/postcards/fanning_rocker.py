"""fanning-rocker: the giant rocking chair beside the old Route 66 at Fanning, Missouri, a family at its feet for a photograph and a kitten on one runner; the last but one of the Missouri series, for 21 April 2029, on a 64x64 LED panel.

The picture. One orange rocking chair fills the panel, seen from low down and from its front corner: two curved runners on the grass, four legs that stand on them, a flat seat with its light top, two arm rests, each on one front post, and a tall back that leans a little and rises from the seat in one line: two posts, a top rail and upright slats that pass behind the near arm and end at a low rail just above the seat. Behind it hangs a slate storm cloud in heavy rolls with a paler lip and a strip of clear light below; the field in front lies in the sun. A family of four stands in a row at its foot like beads. A small camera on a tripod waits in the grass at the left.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). All four stand still for the camera. That is when the kitten gets up from the end of the runner, climbs down, walks across the grass and sits down right in front of the lens. The four go on standing still. Then the tall one in white runs over, the kitten trots back up to its place, the shutter is set again, and the tall one runs back into the gap in the row. Meanwhile the edge of the cloud's shadow passes over field and chair: the orange goes dull and glows again, once a loop. No flash and no lightning.

How the loop closes. The end is the beginning: the four stand in their row again, the kitten sits on the runner and the sun is back on the chair. The timer has been set anew, so they have to stand still, and standing still is what brings the kitten down. The rolls of the cloud come round after 32 columns, one column a pose.

The face. The light text pair stands on the storm cloud. The chair is turned a little more to the side, and the whole of it stays in the picture: its seat, arms, legs, runners and the family stand below row 28, and its back rises beside the clock in columns 55 to 63, so that clock and date stand where somebody would sit. Above row 28 the cloud is a still gradient; only the back of the chair takes the shadow there, outside the clock's space.

Facts, each from a page that was read. Missouri Division of Tourism: a steel rocker of 42 feet and 1 inch, on historic Route 66 about four miles west of Cuba, holder of the world record from 2008 until a larger one was built, and orange now (visitmo.com, things to do, route-66-red-rocker). Route 66 News: 42 feet 1 inch high and 20 feet 3 inches wide, about 27,500 pounds; built in April 2008, black at first, painted red in December 2015, which is why its older name speaks of red; it was cut loose once and rocked for the record and is welded down for safety. Roadside America: 42 feet 4 inches, steel pipe, runners 31.5 feet long, a seat 20 feet wide. The three heights differ by three inches, a third of a pixel. Wikipedia, article on the cat: a grown one is about 46 cm long without its tail and 23 to 25 cm high.

Sizes. The chair, 12.8 m high, 6.2 m wide and 9.6 m along the runners, is 50 px high on the face and 52 px in the art, about 4 px to the metre at its near side; the four storeys of the plan's line are its height. The seat is at a third of the height and the arm at a half. The far runner comes to 38 px, seen at an angle; the near one to 36 px in the art, and on the face it ends at the edge of the panel after 29. The family stands a few steps nearer to us, where a metre is a little over 5 px in this perspective: grown-ups of 8 and 7 px (1.55 and 1.35 m by that count, a little small), children of 7 and 6 px. No faces at that size.

Where it departs from them. The kitten is 5 px high when it sits, 4 when it walks, and 6 px long with its tail, about four times life, because in scale it would be one pixel. The camera is about twice its size. The far arm rest is drawn higher than the near one, as from a little above, so that the two do not cover each other, and the seat shows its top for the same reason; the front end of the far runner is level for five columns, a seat for the kitten. The buildings and signs beside the real chair are left out, there is nothing on its backrest, and the old highway passes as a plain grey strip with a low fence.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fanning-rocker'
FRAMES, SPEED = 48, 200
META = {"title": "The Very Big Chair", "category": "creative",
        "description": "A rocking chair as tall as a four-storey house stands in a field beside the old Route 66 at Fanning, Missouri, with a storm cloud going by behind it. A family lines up at its feet for a photograph. Each time all four stand still, a kitten climbs down from the chair and sits right in front of the camera. "
                       "#missouri #route66 #kitten #springstorm #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'mo_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'mo_stormslate': pk.make_ramp(['#141E34', '#2A3A54', '#465E70', '#748A84', '#BCBE9C', '#F8EEC8']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'mo_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'mo_pumpkin': pk.make_ramp(['#6E220E', '#B44610', '#EC7A1C', '#FEAA48', '#FFD690', '#FFF6E0']),
    'mo_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mo_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'mo_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'mo_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'mo_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
})
# drawn in quarter steps
FINE = ('mo_hollowshade', 'mo_stormslate',)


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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, *legend[ch])

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


PAINT = 'mo_pumpkin'

# ---- the plan of each version. hor: the row of the horizon. The chair by its sides: every pair is (column, row); the near side stands to the right.
# front, back: the columns of the legs; base: the row of the runner's middle; seat, arm, top: rows; lean: the rows above which the back moves one column to the right; slats: columns from the far post
PLAN = {False: dict(hor=42, lean=(34, 17), slats=(2, 4), near=dict(front=42, back=60, base=57, mid=51, reach=(35, 63), rise=5, seat=40, arm=33, top=8),
                    far=dict(front=35, back=54, base=53, mid=42, reach=(22, 59), flat=5, rise=5, seat=37, arm=29, top=12)),
        True: dict(hor=40, lean=(33, 26, 19, 12), slats=(3, 6, 9, 12), near=dict(front=34, back=53, base=56, mid=43, reach=(26, 61), rise=6, seat=39, arm=30, top=5),
                   far=dict(front=20, back=38, base=53, mid=29, reach=(11, 48), flat=5, rise=5, seat=36, arm=26, top=9))}


def runner_row(c, x):
    """The upper row of a runner at column x: level in the middle, both ends bent up; its first columns may be level again (flat), a seat for the kitten."""
    m, a, flat = c['mid'], c['reach'][0], c.get('flat', 0)
    front = np.minimum((m - x) / (m - a - flat), 1.0 if flat else 9)
    return c['base'] - 1 - np.round(c['rise'] * np.where(x < m, front, (x - m) / (m - a)) ** 2)


def chair(T, art):
    v = PLAN[art]
    n, f = v['near'], v['far']
    lean = sum((YY < r).astype(int) for r in v['lean'])           # columns to the right of the seat's rear edge, by row

    def paint(on, s):
        T.put(on, PAINT, s)

    def under(c, s, wide):
        """Runner, two legs and the front post, which goes on up to the arm rest."""
        r = runner_row(c, XX)
        run = (XX >= c['reach'][0]) & (XX <= c['reach'][1]) & (YY >= r) & (YY <= r + 1)
        paint(box(c['back'], c['seat'], c['back'] + wide - 1, 99) & (YY <= r), s)
        paint(run, s)
        paint(run & (YY == r), s + (1.2 if c is n else .6))
        paint(box(c['front'], c['arm'], c['front'] + 1, 99) & (YY <= r), s)
        paint(box(c['front'], c['arm'], c['front'], 99) & (YY <= r), s + 1)

    def rest(c, s):
        beam = (XX >= c['front'] - 2) & (XX <= c['back'] + lean + (1 if c is n else 0))
        paint(beam & (YY == c['arm']), s + 1.4)
        paint(beam & (YY == c['arm'] + 1), s - .4)

    under(f, 2.8, 1)
    rest(f, 2.8)
    # the back: two posts and the slats between them, all in one line from the seat to the top rail; what is behind the near arm and below it lies in the dark
    x = XX - lean
    at = np.clip((x - f['back']) / (n['back'] - f['back']), 0, 1)          # 0 at the far post, 1 at the near one
    top, low = np.round(f['top'] + (n['top'] - f['top']) * at), np.round(f['seat'] + (n['seat'] - f['seat']) * at) - 1
    up, dark = (YY >= top) & (YY <= low), YY > n['arm']
    for k in v['slats']:
        paint((x == f['back'] + k) & up, np.where(dark, 1.8, 4.0))
    paint((x == f['back']) & up, np.where(dark, 2.2, 3.2))
    across = (x >= f['back']) & (x <= n['back'] + 1)
    paint(across & (YY == low), 1.8)
    paint(across & (YY >= top) & (YY < top + 3), 5.0)
    paint(across & (YY == top), 6.2)
    # the seat: its light top between the rear edge and the front one, then the edge of the board
    for u in range(f['front'], n['back'] + 1):
        y0, y1 = (round(float(np.interp(u, (f[k], n[k]), (f['seat'], n['seat'])))) for k in ('back', 'front'))
        paint(box(u, y0, u, y1), 6.2)
        paint(box(u, y1 + 1, u, y1 + 1), 4.4)
        paint(box(u, y1 + 2, u, y1 + 2), 2.2)
    under(n, 4.4, 2)
    post = (x >= n['back']) & (x <= n['back'] + 1) & (YY >= n['top']) & (YY <= n['seat'] + 2)
    paint(post, 4.4)
    paint(post & (YY == n['top']), 6.2)
    rest(n, 4.4)


# ---- storm cloud, clear strip, woods, road and field
LOBES = ((0, 7.5, 3.6), (11, 5.0, 2.2), (20, 8.5, 4.2), (28, 4.5, 2.0))        # the cloud's rolls: middle, half width, depth in pixels


def rolls(level, shift, deep):
    """The lower edge of a layer of cloud with rounded rolls hanging from it, by column; the row of rolls comes round after 32 columns."""
    x = np.arange(-4.0, N + 4)
    out = np.zeros(len(x))
    for m, w, d in LOBES:
        u = (x - shift - m + 16) % 32 - 16
        out = np.maximum(out, deep * d * np.sqrt(np.clip(1 - (u / w) ** 2, 0, 1)))
    out = np.round(level(x) + out)
    # no gap between two rolls and no tip is narrower than five columns, or the light in it is a spire
    row = np.array([np.median(out[i:i + 9]) for i in range(N)])
    return np.broadcast_to(row, (N, N))


def back(T, p, art):
    h = PLAN[art]['hor']
    T.put(YY >= 0, 'mo_stormslate', whole(np.interp(YY, (h - 11, h - 2), (7.4, 9.0)), 4))
    e = rolls(lambda x: h - 10.5 + 1.6 * np.sin(x / 14.0 + .9), p, 1)
    if art:
        s = np.interp(YY, (0, 10, 22, 32), (3.2, 3.0, 2.4, 3.2))
        for row, shift, k in ((5, p + 13, .8), (15, p + 5, 1.1)):
            r = rolls(lambda x: row + 1.8 * np.sin(x / 12.0 + row), shift, k)
            s = np.where(YY > r, s - .5 * np.clip(1 - (YY - r - 1) / 7, 0, 1), s + np.clip(1 - (r - YY) / 4, 0, 1) * .4)
    else:
        s = np.interp(YY, (0, 12, 25, 31, 37), (.6, 1.4, 2.6, 3.2, 3.6))
    T.put(YY < e, 'mo_stormslate', whole(s, 4))
    T.put((YY < e) & (YY >= e - 2) & (YY >= 28), 'mo_stormslate', 4.6)
    T.put((YY < e) & (YY >= e - 1), 'mo_stormslate', 6.2)
    wood = h - 1.2 - 2.2 * vn(XX / 4.0, 0 * XX, 1.0, 7) * (.5 + .5 * vn(XX / 11.0, 0 * XX, 1.0, 8))
    T.put(YY >= wood, 'mo_hollowshade', 4.2)
    T.put((YY >= wood) & (YY < wood + 1), 'mo_hollowshade', 5.4)
    g = YY >= h + 1
    T.put(g, 'mo_youngleaf', whole(np.interp(YY, (h + 1, h + 8, 63), (6.6, 6.2, 5.6)) + .9 * (vn(XX / 5.0, YY / 1.4, 1.0, 17) - .5), 2))
    T.put(box(0, h + 4, 63, h + 5), 'mo_gravel', 3.6)
    for x, y in ((3, 53), (17, 57), (20, 52), (31, 51), (8, 49), (47, 50), (61, 60), (57, 61), (54, 62), (19, 61), (62, 49)):
        T.put(box(x, y, x, y + 1) | box(x + 1, y + 1, x + 1, y + 1), 'mo_youngleaf', 4.6)
    gap = (30, 39) if art else (47, 55)                                       # a gateway, so that no rail runs behind the chair's thin far leg
    T.put(box(0, h + 2, 63, h + 2) & ~box(gap[0] + 1, 0, gap[1] - 1, 63), 'mo_youngleaf', 3.4)
    for x in (3, 8, 19, 30, 39, 47, 55):
        T.put(box(x, h + 2, x, h + 3), 'mo_hollowshade', 3.0)


# ---- the family, the camera and the kitten: letters to ramps

def look(coat, skin, hair, legs, s=5.6):
    return dict(h=hair, s=(skin, s), c=(coat[0], coat[1]), C=(coat[0], coat[1] - 1.2), t=legs, T=(legs[0], legs[1] - 1.2), b=('mo_hair', .8))


WHO = {'white': look(('mo_cloth_white', 8.6), 'mo_skinchestnut', ('mo_hair', .8), ('mo_denim', 3.4)),
       'yellow': look(('mo_cloth_yellow', 6.4), 'mo_skinchestnut', ('mo_hair', 1.0), ('mo_denim', 4.4)),
       'grey': look(('mo_steel', 5.4), 'mo_skinwheat', ('mo_hair', 3.4), ('mo_hair', 2.0)),
       'teal': look(('mo_cloth_teal', 4.6), 'mo_skinwheat', ('mo_hair', 2.4), ('mo_steel', 2.2))}
MAN = {'stand': ['.hh.', '.ss.', 'cccC', 'cccC', 'sTts', '.Tt.', '.Tt.', '.bb.'],
       'run1': ['..hh..', '..ss..', '.ccCC.', 'sccc.s', '..tT..', '.tt.T.', '.t..T.', 'bb..b.'],
       'run2': ['.hh..', '.ss..', '.ccC.', '.ccCs', '.stT.', '..tT.', '..tT.', '..bb.'],
       'press': ['..hh...', '..ss...', 'sccccC.', '..cccC.', '....ts.', '..ttTT.', '..t.TT.', '..bbbb.']}
STILL = {'yellow': ['.h.', '.s.', 'ccC', 'scs', 't.T', 't.T'],
         'grey': ['.hh.', 'hssh', 'cccC', 'cccC', 'sTts', '.Tt.', '.bb.'],
         'teal': ['.h.', '.s.', 'ccC', 'ccC', 'sts', 't.T', 't.T']}
# every arm as a chain of pixels (column, row) from the shoulder over the elbow to the hand: three for the three taller ones, two for the small child
HANG = (((0, 2), (0, 3), (0, 4)), ((3, 2), (3, 3), (3, 4)))
SLIM = (((0, 2), (0, 3), (0, 4)), ((2, 2), (2, 3), (2, 4)))
ARMS = {'stand': HANG, 'run1': (((1, 2), (1, 3), (0, 3)), ((3, 2), (4, 2), (5, 3))), 'run2': (((1, 2), (1, 3), (1, 4)), ((3, 2), (3, 3), (4, 3))),
        'press': (((2, 2), (1, 2), (0, 2)), ((5, 2), (5, 3), (5, 4))), 'grey': HANG, 'teal': SLIM, 'yellow': tuple(a[:1] + ((a[0][0], 3),) for a in SLIM)}
for pose, arms in ARMS.items():
    rows = {**MAN, **STILL}[pose]
    for a in arms:
        if len(a) != (2 if pose == 'yellow' else 3) or rows[a[-1][1]][a[-1][0]] != 's' or any(rows[y][x] not in 'cC' for x, y in a[:-1]) or any(max(abs(x - u), abs(y - w)) != 1 for (x, y), (u, w) in zip(a, a[1:])):
            raise ValueError(f'an arm of the pose {pose} is broken or of another length: {a}')

CAT = {'w': ('mo_cloth_white', 9.4), 'g': ('mo_steel', 4.0), 'h': ('mo_steel', 4.8), 'e': ('mo_hair', .6)}
KIT = {'sit': ['h.h...', 'hhh...', 'ewe...', 'wwhh..', 'wwhhhh'], 'w1': ['g.g.gg', 'www.g.', 'wwwwg.', '.w..w.'], 'w2': ['g.g.gg', 'www.g.', 'wwwwg.', '..ww..']}
CAM = ['kkl', 'kkk', '.m.', '.m.', 'm.m']
KODAK = {'k': ('mo_steel', 1.0), 'l': ('mo_steel', 9.4), 'm': ('mo_steel', 2.4)}

# ---- where everybody is. Feet rows and first columns
SPOT = {False: dict(cam=(2, 62), lens=(7, 61), perch=(22, 47), white=(23, 62), yellow=(28, 62), grey=(32, 62), teal=(37, 62), home=((9, 58), (11, 54), (15, 51), (17, 49))),
        True: dict(cam=(2, 62), lens=(7, 61), perch=(11, 46), white=(17, 62), yellow=(22, 62), grey=(26, 62), teal=(31, 62), home=((7, 58), (6, 54), (5, 51), (6, 48)))}


def kitten_at(s, v):
    """First column, row of the feet, pose and whether it goes to the right."""
    (x0, y0), (x1, y1) = v['perch'], v['lens']
    if s == 4:
        return x0, y0, 'w1', False
    if 5 <= s < 10:
        t = (s - 5) / 5
        return x0 - 4 + (x1 - x0 + 4) * t, y0 + 4 + (y1 - y0 - 4) * t, 'w2' if s % 2 else 'w1', False
    if 10 <= s < 18:
        return x1, y1, 'sit', False
    if 18 <= s < 22:
        return *v['home'][s - 18], 'w1' if s % 2 else 'w2', True
    return x0, y0, 'sit', False


def white_at(s, v):
    x, y = v['white']
    q = v['cam'][0] + 5
    if 19 <= s < 23:
        return x + (q - x) * (s - 18) / 5, y, 'run1' if s % 2 else 'run2', False
    if 23 <= s < 26:
        return v['cam'][0] + 2, y, 'press', False
    if 26 <= s < 31:
        return q + 1 + (x - q - 1) * (s - 25) / 5, y, 'run1' if s % 2 else 'run2', True
    return x, y, 'stand', False


def shade(s):
    """The cloud's shadow on the field, 0 to 1: a broad band that comes in at the left and leaves at the right once a loop."""
    x = XX + .9 * (YY - 50) + 2.5 * np.sin(YY / 5.0)
    lead = -14 + 5.5 * (s - 1)
    return np.clip((lead - x) / 7, 0, 1) * np.clip((x - lead + 66) / 7, 0, 1)


def scene(p, art):
    s, v = p % BEATS, SPOT[art]
    T = Tones()
    back(T, p, art)
    dark = shade(s)
    C = Tones()
    chair(C, art)
    for c in (PLAN[art]['near'], PLAN[art]['far']):
        T.put((YY == c['base'] + 1) & (np.abs(XX - c['mid']) < 9), 'mo_youngleaf', 3.8)
    for y, x in zip(*np.nonzero(C.step >= 0)):
        T.dot(x, y, PAINT, C.step[y, x])
    for who in ('yellow', 'grey', 'teal'):
        x, y = v[who]
        T.put(box(x, y + 1, x + 4, y + 1), 'mo_youngleaf', 3.8)
        T.sprite(STILL[who], x, y, WHO[who])
    x, y, pose, flip = white_at(s, v)
    T.put(box(round(x), y + 1, round(x) + 4, y + 1), 'mo_youngleaf', 3.8)
    T.sprite(MAN[pose], round(x), y, WHO['white'], flip)
    x, y, pose, flip = kitten_at(s, v)
    x, y = round(x), round(y)
    if 5 <= s < 22:
        T.put(box(x + 1, y + 1, x + 4, y + 1), 'mo_youngleaf', 3.8)
    T.sprite(KIT[pose], x, y, CAT, flip)
    x, y = v['cam']
    T.put(box(x, y + 1, x + 4, y + 1), 'mo_youngleaf', 3.8)
    T.sprite(CAM, x, y, KODAK)
    T.lift(T.isa('mo_youngleaf'), -whole(2.0 * dark, 4))
    T.lift(T.isa(PAINT), -whole(1.5 * dark, 4))
    T.lift((YY >= PLAN[art]['hor'] - 3) & ~T.isa('mo_youngleaf', PAINT, 'mo_stormslate'), -whole(.8 * dark, 4))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the chair')


if __name__ == '__main__':
    skies = {'the storm cloud': [(y, pk.shade('mo_stormslate', s)) for y, s in ((0, .6), (12, 1.4), (25, 2.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
