"""pierogi-friday: three neighbours in a Cleveland community hall who pinch dumplings shut faster and faster until a puff of flour covers the table; Pierogi Friday, for the Ohio series, 10 March 2028, on a 64x64 LED panel.

The picture. A long table of weathered boards. Behind it stand an older man in blue-green with grey hair, a young woman in pink with a red bun and a third neighbour in blue with black hair, all in plain dark aprons. In their hands are rounds of dough with a spoon of mash. In front of them lies one long wooden tray, on the right a wide pan with golden pierogi, onions and butter and a wooden turner. Farther back the door is open on a wet grey evening, and a queue stands there in a red, a yellow and a violet coat, one with a folded umbrella.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). They begin one after the other down the row: fold, press, set down. The second round follows closer, the third and the fourth overlap, a hand coming down on the tray at nearly every pose, each dumpling with a breath of flour, and after the last a cloud stands over the table and all three shut their eyes. The tray is full: twelve. The man takes it by the rim and passes it on along the table, hand over hand, out of the picture, to be boiled; the flour settles behind it. In every step of its way one of his hands holds the rim and goes as far as the tray goes. The one at the end turns the pan, it hisses, the steam drifts to the door, and the first in the queue lifts a nose to it.

How the loop closes. He stretches out of the picture, changes the full tray for an empty one and draws it in by its rim the same way. His next round of dough waits on the table's edge until his hands are free; then he takes it and folds again, slowly. The pan holds the same pierogi throughout: they are only turned.

The face. Clock and date stand on the plain wall in the light text pair, and nothing changes at columns 10-54 above row 28. The art version moves everything up by eight rows and shows two lamps, a notice board without writing and the table's front edge.

Facts, each from a page that was read. VOA Learning English on a volunteer kitchen near Cleveland: the dough is rolled out and cut into rounds, volunteers fill the rounds and pinch them closed, and see that they are closed so that they do not open in the water; then they are boiled; they sell on Thursdays and Fridays, about four times as many in Lent. Cleveland Magazine: a crew in Parma sells every Friday from fall to spring; rounds of 3 inches. Signal Cleveland, 2026: suppers on the Fridays of Lent from about 4 to 8 in the evening, pierogi among the dishes, two of them in national halls. America's Test Kitchen: 3-inch rounds, a tablespoon of filling, folded to a half-moon, the edge pinched, boiled 5 to 6 minutes, then fried in butter until golden, 1 to 2 minutes a side, in a 12-inch skillet with onions. WebstaurantStore: a wood-top work table is 35 inches high. Timeanddate: the sun sets at 6:28 pm on 10 March 2028. The National Weather Service at Cleveland: 19 days with rain or snow in March 2024.

Sizes. From the table's top to the crown is about 0.8 m for an adult of 1.7 m, drawn 22 to 23 px: 28 px to the metre. A folded 3-inch round is 0.076 m, 2.1 px; it is drawn 5 px wide, 2.3 times life, a little wider than a hand. Beside the hands that hold it, 4 px wide, it is about 1.4 times life. Heads are 1.6 times life. The pan, 0.5 m, would be 14 px and is 22: it stands nearer.

Where it departs from them. The kitchens read about are mostly in churches; this is a hall without any sign, as the plan asks. A home skillet is 0.3 m, the pan here is a wide one for a crowd. The pot for boiling is out of the picture. The people, the hall and the queue are made up.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pierogi-friday'
FRAMES, SPEED = 48, 200
META = {"title": "Pierogi Friday", "category": "creative",
        "description": "A wet Friday evening in a Cleveland community hall. Three neighbours pinch dumplings shut in a row, first one after the other, then faster, then all at once, until a puff of flour hides the table. When it settles the tray is full. It goes off to be boiled, the butter and onions hiss in the wide pan, and the first in the queue lifts a nose to the smell. "
                       "#pierogi #cleveland #pixelart"}
# the series' text pairs: dark for pale mist, haze, noon and thaw skies; light for shaded rock, night, dusk, halls and workshops
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'oh_hallwarm': pk.make_ramp(['#302028', '#6A4630', '#A8783E', '#DCAE5E', '#F8DC9A', '#FFF8E0']),
    'oh_doorgrey': pk.make_ramp(['#1A2638', '#384A62', '#5E738A', '#8EA0AE', '#C2CCCE', '#F0F2EA']),
    'oh_pierogi': pk.make_ramp(['#7A5A50', '#B08E74', '#D8BE9A', '#F0E0C0', '#FCF4E0', '#FFFFFA']),
    'oh_coasterwood': pk.make_ramp(['#343C54', '#646C80', '#949A9E', '#C2C2B8', '#E6E2D2', '#FEFCF0']),
    'oh_counterlamp': pk.make_ramp(['#3A1E28', '#7C4632', '#BE8248', '#ECC27C', '#FEECBC', '#FFFEF0']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'oh_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'oh_tulipred': pk.make_ramp(['#42081E', '#8E1228', '#D8242C', '#F85A44', '#FFA48C', '#FFE2D4']),
    'oh_tulippink': pk.make_ramp(['#34104A', '#7A2470', '#C44494', '#F07EB4', '#FCB8D2', '#FFECEE']),
    'oh_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    'oh_batter': pk.make_ramp(['#4A2414', '#90541E', '#CC8C32', '#F0BE64', '#FCE2A4', '#FFF8E0']),
    'oh_friedgold': pk.make_ramp(['#44200E', '#8A4A16', '#C88028', '#ECB050', '#FCDC96', '#FFF6D6']),
    'oh_dough': pk.make_ramp(['#645070', '#9E8488', '#CEB294', '#EAD4AE', '#F8EACE', '#FFFAEC']),
    'oh_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'oh_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'oh_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'oh_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'oh_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'oh_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'oh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'oh_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'oh_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'oh_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('oh_hallwarm',)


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


# ---- the plan of each version: rows from the top of the panel; the face keeps the wall behind the clock plain
PLAN = {False: dict(edge=50, door=(49, 13)), True: dict(edge=41, door=(49, 5))}
ROOM = {False: ((0, 1.4), (12, 1.8), (25, 2.4), (31, 2.8), (50, 3.4)), True: ((0, 1.6), (12, 2.6), (25, 3.2), (41, 3.6))}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(k for k in table if k <= p)]


# ---- the three at the table. Letters: h hair, H its light, s skin, S nose, e eye, m mouth, l lid
WHO = {
    'elder': dict(x=7, up=1, deep=12, h=('oh_hair', 7.4), H=('oh_hair', 8.6), skin='oh_skindeep', s=5.0, shirt='oh_cloth_teal', c=6.2, apron=('oh_denim', 1.4), bare=False),
    'young': dict(x=25, up=0, deep=13, h=('oh_cloth_rust', 4.0), H=('oh_cloth_rust', 5.2), skin='oh_skinrose', s=7.0, shirt='oh_tulippink', c=4.4, apron=('oh_shutter_green', 2.0), bare=True),
    'third': dict(x=43, up=0, deep=14, h=('oh_hair', .4), H=('oh_hair', 1.8), skin='oh_skin', s=6.4, shirt='oh_paint_blue', c=5.0, apron=('oh_cloth_plum', 1.4), bare=True)}
FACES = {
    'elder': ['..hHHHh..', '.hHhhhHh.', 'hhsssssHh', 'hsssssssh', 'ssessses.', '.sssSsss.', '.snsssns.', '.ssmmmss.', '..sssss..'],
    'young': ['...hHh...', '...hhh...', '.hhHHHhh.', 'hhHhhhhhh', 'hhssssshh', 'hsesssesh', '.sssSsss.', '.snsssns.', '.ssmmmss.', '..sssss..'],
    'third': ['..hhHhh..', '.hhHhhhh.', 'hhhhhhhhh', 'hhsssshhh', 'hsssssssh', 'hsesssesh', 'hsssSsssh', 'hsnsssnsh', 'hssmmmssh', '.hsssssh.']}


def head(T, who, x, y, look):
    """A head seen from the front; x: its middle column, y: the row of the chin. look: 'work' (bowed over the hands: the crown grows by a row, the face sits a row lower), 'shut' or 'ahead'."""
    W = WHO[who]
    skin, s = W['skin'], W['s']
    rows, eye = FACES[who], [i for i, r in enumerate(FACES[who]) if 'e' in r][0]
    if look == 'work':
        rows = rows[:eye - 2] + [rows[eye - 3]] + rows[eye - 2:eye + 2] + rows[eye + 3:]
    elif look == 'shut':
        rows = [r.replace('e', 'l') for r in rows]
    T.put(box(x - 1, y + 1, x + 1, y + 1), skin, s - 1.4)
    T.sprite(rows, x - 4, y, dict(h=W['h'], H=W['H'], s=(skin, s), S=(skin, s + .9), e=('oh_hair', .4), l=(skin, s - 2.6), m=(skin, s - 1.1), n=(skin, s - .6)))


def limb(T, a, b, w, name, step):
    """A limb `w` wide from a to b with round ends."""
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay
    u = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    T.put(np.hypot(XX - ax - u * dx, YY - ay - u * dy) <= w / 2, name, step)


BONE = 6.1


def elbow(a, c, out):
    """The elbow between shoulder a and wrist c, both bones BONE long, on the side `out` (-1 left, 1 right)."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    assert 2 < d <= 2 * BONE, ('out of reach', a, c, round(d, 2))
    k = np.sqrt(BONE ** 2 - d * d / 4)
    best = [((a[0] + c[0]) / 2 + s * k * dy / d, (a[1] + c[1]) / 2 - s * k * dx / d) for s in (1, -1)]
    return max(best, key=lambda e: e[0] * out)


def arm(T, who, a, c, out):
    """Sleeve, forearm and the hand at c."""
    W = WHO[who]
    e = elbow(a, c, out)
    k = 1 - 1.3 / BONE                                                        # the hand covers the last of the forearm
    w = (e[0] + (c[0] - e[0]) * k, e[1] + (c[1] - e[1]) * k)
    limb(T, a, e, 3.6, W['shirt'], W['c'] + .8)
    if W['bare']:
        limb(T, e, w, 2.9, W['skin'], W['s'] - .6)
        limb(T, a, e, 3.6, W['shirt'], W['c'] + .8)
    else:
        limb(T, e, w, 2.9, W['shirt'], W['c'] + 1.6)
    return e


def hand(T, who, c, out, how='hold'):
    """A hand of 4 by 3 pixels, its thumb on the inner side on top."""
    W = WHO[who]
    x, y = int(round(c[0])), int(round(c[1]))
    rows = {'hold': ['.tt.', 'sssf', 'ssff'], 'flat': ['.sss', 'ssst', 'fsf.'], 'drop': ['.sst', 'ssss', 'fssf']}[how]
    k = (W['skin'], W['s'])
    T.sprite(rows, x - 2 if out < 0 else x - 1, y + 1, dict(s=k, t=(k[0], k[1] + .9), f=(k[0], k[1] - .7)), flip=out > 0)


# ---- dumplings, 5 by 3 pixels: the pinched edge in light and shade over a round belly
PIEROG = ['.ede.', 'dbbbe', 'ebbbb', '.sss.']
FRONT = ['.ded.', 'ebbbd', 'ebbbb', '.sss.']                                 # turned a little, for the row in front
ROUND = ['..fff..', 'bbfffbb', '.bbbbb.']


BIG = ['..ede..', '.dbbbe.', 'ebbbbbe', '.sssss.']                                 # in the pan, which stands nearer


def pierog(T, x, y, name='oh_pierogi', by=0.0, rows=PIEROG):
    """x: the middle column, y: the lowest row."""
    T.sprite(rows, x - len(rows[0]) // 2, y, dict(e=(name, 8.4 + by), d=(name, 5.0 + by), b=(name, 6.6 + by), s=(name, 4.4 + 2 * by)))


# what each one's hands do, by pose; ('down', slot) sets a dumpling on the tray, slots 0 and 1 in the row at the back, 2 and 3 in front
DOES = {
    'elder': {0: ('rim', 0), 1: 'open', 2: 'fold', 3: 'press', 4: ('down', 0), 6: 'open', 8: 'fold', 10: ('down', 1), 12: 'fold', 14: ('down', 2), 16: 'fold', 18: ('down', 3), 22: ('rim', 0)},
    'young': {0: 'open', 4: 'fold', 5: 'press', 7: ('down', 0), 9: 'fold', 11: ('down', 1), 13: 'fold', 15: ('down', 2), 17: 'fold', 19: ('down', 3), 21: 'rest', 30: 'open'},
    'third': {0: 'open', 6: 'fold', 7: 'press', 8: ('down', 0), 10: 'fold', 12: ('down', 1), 14: 'fold', 16: ('down', 2), 18: 'fold', 20: ('down', 3), 23: 'turn', 31: 'rest'}}
SLOTS = {'elder': ((1, 11), (1, 17), (1, 14), (-1, 8)), 'young': ((-1, 23), (1, 29), (-1, 20), (1, 26)), 'third': ((-1, 35), (-1, 41), (-1, 38), (-1, 32))}   # (the arm that reaches, column)
TRAY = (4, 44)
# the tray's way, hand over hand: pose: (how far the tray is out, his left hand, his right hand, the hand that brought it here, how far he leans after it).
# From one pose to the next the hand that brings it goes exactly as far as the tray; None: that hand lies on the table's edge
WAY = {22: (0, None, 20, 0, 0), 23: (-10, 7, 10, 1, 0), 24: (-19, -2, 20, -1, 0), 25: (-27, 9, 12, 1, 0), 26: (-36, 0, None, -1, -1), 27: (-45, -8.7, None, -1, -2),
       28: (-45, -6, None, 0, -1), 29: (-33, 6, 9, -1, 0), 30: (-22, -5, 19.7, 1, 0), 31: (-11, 6, 9, -1, 0), 0: (0, None, 19.7, 1, 0)}


def slot(who, n):
    """The arm, column and lowest row (below the table's edge) of slot n."""
    side, x = SLOTS[who][n]
    return side, x, 5 if n < 2 else 9


def person(T, who, art, p):
    """One neighbour behind the table: body, head, arms and what the hands hold. Returns what is drawn after the table."""
    W, E = WHO[who], PLAN[art]['edge']
    does = at_pose(DOES[who], p)
    down, rim = does[0] == 'down', does[0] == 'rim'
    lean = int(down or rim or does in ('fold', 'press', 'turn')) + ((W['deep'] <= p < 23 and does != 'rest') or (rim and p in range(22, 28)))      # they bend deeper as it gets faster
    x, sy = W['x'] + (WAY[p][4] if rim else 0), E - 11 + lean
    shirt, c = W['shirt'], W['c']
    T.put(box(x - 5, sy, x + 5, E), shirt, c - .4)
    T.put(box(x - 6, sy + 1, x + 6, E), shirt, c - .4)
    T.put(box(x - 3, sy + 3, x + 3, E), *W['apron'])
    for u in (-3, 3):
        T.put(box(x + u, sy, x + u, sy + 2), *W['apron'])
    head(T, who, x, sy - 2 - W['up'], 'shut' if 20 <= p < (23 if rim else 24) else 'work' if down or does in ('fold', 'press', 'turn') else 'ahead')
    return dict(who=who, does=does, x=x, sy=sy, E=E)


def hands(T, d, p):
    who, does, x, sy, E = (d[k] for k in ('who', 'does', 'x', 'sy', 'E'))
    A = {-1: (x - 4.6, sy + 2), 1: (x + 4.6, sy + 2)}
    held, how = None, {-1: 'hold', 1: 'hold'}
    y = E - 3
    if does == 'open':
        C, held = {-1: (x - 5, y), 1: (x + 5, y)}, 'round'
    elif does == 'fold':
        C, held = {-1: (x - 4, y), 1: (x + 4, y)}, 'half'
    elif does == 'press':
        C, held = {-1: (x - 4, y), 1: (x + 3, y - 1)}, 'half'
    elif does[0] == 'rim':
        G, how = dict(zip((-1, 1), WAY[p][1:3])), {-1: 'flat', 1: 'flat'}
        C = {s: (x + 4 * s, E - 1) if G[s] is None else (G[s], E) for s in G}
        if p in (31, 0):
            T.sprite(ROUND, x - 3, E, dict(b=('oh_pierogi', 7.0), f=('oh_batter', 6.0)))           # his next round waits on the table's edge
    elif does in ('rest', 'turn'):
        C, how = {-1: (x - 4, E - 1), 1: (x + 4, E - 1)}, {-1: 'flat', 1: 'flat'}
        if does == 'turn':
            C[1], how[1] = turner(p)[0], 'hold'
            C[1] = (C[1][0], C[1][1] + E)
    else:
        side, sx, low = slot(who, does[1])
        C = {side: (min(max(sx, x + side * 4.6 - 5), x + side * 4.6 + 5), E + (1 if does[1] < 2 else 4)), -side: (x - side * 4, E - 1)}
        how = {side: 'drop', -side: 'flat'}
    was = T.copy()
    for s in (-1, 1):
        arm(T, who, A[s], C[s], s)
    if does[0] == 'rim':                                                # the sleeves end above the table, only the hands lie on the rim
        T.step[E:], T.name[E:] = was.step[E:], was.name[E:]
    if held == 'round':
        T.sprite(ROUND, x - 3, y + 1, dict(b=('oh_pierogi', 7.0), f=('oh_batter', 6.0)))
    elif held:
        pierog(T, x, y + 1)
    for s in (-1, 1):
        hand(T, who, C[s], s, how[s])


def tray(T, art, p):
    E = PLAN[art]['edge']
    off = WAY[p][0] if p in WAY else 0
    a, b = TRAY[0] + off, TRAY[1] + off
    full = p < 28
    T.put(box(a, E + 1, b, E + 10), 'oh_varnish', 3.4)
    T.put(box(a + 1, E + 2, b - 1, E + 9), 'oh_varnish', 2.0)
    T.put(box(a + 1, E + 2, b - 1, E + 9) & (_hash(XX - off, YY, 8) > .95), 'oh_varnish', 2.6)
    T.put(box(a, E + 11, b, E + 11), 'oh_coasterwood', 1.8)
    if full:
        for n in range(4):
            for who in WHO:
                t = min(k for k, v in DOES[who].items() if v == ('down', n))
                if p >= t:
                    _, x, low = slot(who, n)
                    pierog(T, x + off, E + low, rows=PIEROG if n < 2 else FRONT)


def table(T, art):
    """Long pale boards, their seams and end joints, a dusting of flour; the art version shows the front edge and the dark under it."""
    E = PLAN[art]['edge']
    T.put(box(0, E, 63, 63), 'oh_coasterwood', 3.0)
    grain = vn(XX, YY * 9, 11, 3)
    T.put(box(0, E, 63, 63) & (grain > .72), 'oh_coasterwood', 3.4)
    T.put(box(0, E, 63, 63) & (grain < .2), 'oh_coasterwood', 2.7)
    T.put(box(0, E, 63, E), 'oh_coasterwood', 4.4)
    for y, x in ((E + 5, 3), (E + 10, 47), (E + 14, 22)):
        T.put(box(0, y, 63, y), 'oh_coasterwood', 2.0)
        T.put(box(x, y + 1, x, y + 4), 'oh_coasterwood', 2.0)
    if art:
        T.put(box(0, E + 17, 63, E + 17), 'oh_coasterwood', 4.4)
        T.put(box(0, E + 18, 63, E + 19), 'oh_coasterwood', 2.0)
        T.put(box(0, E + 20, 63, 63), 'oh_hallwarm', .4)


PAN = (55, 9)


GOLD = ((-4, -1), (5, -1), (-5, 4), (4, 4))                            # the dumplings in the pan, from its middle
ONION = ((-9, 0), (0, -4), (0, 0), (-1, 3), (8, 1), (8, 3), (-7, -3), (0, 5))


def turner(p):
    """The wooden turner: where it is held and where its blade is, from the table's edge. It leans on the rim until somebody takes it."""
    u = {25: 1, 26: 2, 27: 1, 28: 0, 29: 1}.get(p, 0)
    return (49 + u, 3 - (p in (26, 27))), (54 + 2 * u, 10)


def pan(T, art, p):
    """The wide pan on its burner, seen a little from above, with a loop for a handle on each side."""
    E = PLAN[art]['edge']
    x, y = PAN[0], E + PAN[1]
    r = lambda a, b, dy=0: ((XX - x) / a) ** 2 + ((YY - y - dy) / b) ** 2 <= 1
    T.put(r(12, 6.2, 4), 'oh_coasterwood', 1.2)
    T.put(r(10.5, 6.2, 3), 'oh_blackiron', .8)
    T.put(r(10.5, 6.2, 2) | r(10.5, 6.2, 1), 'oh_blackiron', 2.2)
    T.put(r(10.8, 6.5), 'oh_blackiron', 5.4)
    T.put(r(9.6, 5.3), 'oh_blackiron', 2.0)
    T.put(r(9.4, 5.0, .8), 'oh_friedgold', 2.9)
    for u, v in ONION:
        T.dot(x + u, y + v, 'oh_dough', 6.4)
        T.dot(x + u + 1, y + v, 'oh_dough', 5.0)
    for i, (u, v) in enumerate(GOLD):
        pierog(T, x + u, y + v - (p == (26, 28, 25, 27)[i]), 'oh_friedgold', -.6, BIG)
    (a, b), (c, d) = turner(p)
    limb(T, (a - .5, b + E - .5), (c, d + E), 1.9, 'oh_wool', 7.4)
    T.put(box(c - 1, d + E, c + 2, d + E + 1), 'oh_wool', 8.2)
    T.put(box(c - 1, d + E + 2, c + 2, d + E + 2), 'oh_friedgold', 1.4)


# ---- the queue, seen from the side, facing the table: h hair, s skin, c coat, d its shaded side, t trousers, b boots
QHEAD = {'ahead': ['.hhh.', 'sshhh', 'sshhh', '.ss..'], 'up': ['s.hh.', 'sshhh', '.sshh', '..s..'], 'hood': ['.ccc.', 'ssccc', 'ssccc', '.sccd']}
QBODY = ['.ccc.', 'ccccd', 'ccccd', 'ccccd', 'ccccd', 'ccccd', 'ccccd', 'ccccd', '.ttt.', '.t.t.', '.t.t.', '.t.t.', 'bb.bb']
QUEUE = ((50, 0, 'ahead', ('oh_tulipred', 4.4), ('oh_hair', 1.0), ('oh_skin', 6.0)),
         (55, -1, 'hood', ('oh_cloth_yellow', 5.6), ('oh_hair', 5.0), ('oh_skindeep', 5.2)),
         (60, -2, 'ahead', ('oh_cloth_plum', 5.0), ('oh_hair', 7.0), ('oh_skinrose', 6.0)))
UMBRELLA = ['s.', 'u.', 'uu', 'uu', '.u', '.u']                    # folded, hanging from the second one's hand


def queue(T, art, p):
    E = PLAN[art]['edge']
    for i, (x, up, look, c, h, s) in reversed(list(enumerate(QUEUE))):
        if i == 0 and (p >= 27 or p < 2):
            look = 'up'
        body = [row.replace('.t.t.', '.ttt.').replace('bb.bb', 'bbbb.') for row in QBODY] if i else QBODY
        T.sprite(QHEAD[look] + body, x, E - 2 + up, dict(h=h, s=s, c=c, d=(c[0], c[1] - 1.4), t=('oh_denim', 2.2), b=('oh_hair', .8)))
        if i == 1:
            T.sprite(UMBRELLA, x + 1, E - 6, dict(s=s, u=('oh_cloth_teal', 3.4)))


def hall(T, art, p):
    E = PLAN[art]['edge']
    T.put(box(0, 0, 63, 63), 'oh_hallwarm', sky_steps(ROOM[art], YY))
    a, b = PLAN[art]['door']
    T.put(box(a, b, 63, 63), 'oh_hallwarm', 5.6)
    T.put(box(a + 1, b + 1, 63, 63), 'oh_doorgrey', np.interp(YY, (b, E - 8), (3.6, 5.0)))
    T.put(box(a + 1, E - 6, 63, E), 'oh_doorgrey', 4.0)


RAIN = tuple((x, (7 * i * i + 5 * i) % 24) for i, x in enumerate(range(51, 64)))


def rain(T, art, p):
    """Thin streaks beyond the open door; on the face none beside the clock."""
    a, b = PLAN[art]['door']
    E = PLAN[art]['edge']
    for x, t in RAIN:
        for k in range(3):
            y = b + 1 + (t + 3 * p) % 24 + 24 * k - 2
            for v in (0, 1):
                if b < y + v < E - 8 and (y + v > 28 or x > 54):
                    T.lift(box(x, y + v, x, y + v), 1.0)


def blob(x, y, a, b):
    """A soft round of 1 in the middle, 0 at its edge."""
    return np.clip(1 - ((XX - x) / a) ** 2 - ((YY - y) / b) ** 2, 0, 1)


def veil(im, a, colour):
    """Blend a colour over the picture, in steps of a tenth."""
    a = np.round(np.clip(a, 0, .9) * 10)[..., None] / 10
    im[:] = im * (1 - a) + np.array(rgb(colour), float) * a


CLOUD = {19: .3, 20: .5, 21: .7, 22: .84, 23: .7, 24: .5, 25: .32, 26: .2, 27: .1}


def flour(im, art, p, skin):
    """A breath of flour at every dumpling set down, and one cloud over the whole table after the last four; it stays below the chins and behind the hands: skin takes a tenth of it at most."""
    E = PLAN[art]['edge']
    a = np.zeros((N, N))
    for who in WHO:
        for t, v in DOES[who].items():
            if v[0] == 'down' and 0 <= p - t < 4 and v[1] < 3:
                _, x, low = slot(who, v[1])
                q = p - t
                a = np.maximum(a, (.2, .3, .2, .1)[q] * blob(x, E + low - q, 5 + q, 3 + q * .7))
    if p in CLOUD:
        q = p - 19
        puffs = [blob(x, E + 7 - h * min(q, 3) / 4 + max(0, q - 3), 8 + q, 6 + .8 * min(q, 3)) for x, h in ((4, 3), (13, 5), (23, 4), (32, 5), (38, 3))]
        a = np.maximum(a, CLOUD[p] * np.clip(1.5 * np.max(puffs, 0), 0, 1) * (.8 + .3 * vn(XX, YY + p, 5, 7)))
    a[:E - 9] = 0
    a[E - 9:E - 6] *= np.array([.3, .6, .85])[:, None]
    a[skin] = np.minimum(a[skin], .1)
    veil(im, a, '#F6EEDC')


def steam(im, art, p):
    """Thin wisps from the pan; when the dumplings are turned there is more of it and it drifts over to the queue."""
    E = PLAN[art]['edge']
    much = np.interp((p - 24) % BEATS, (0, 2, 5, 8, 12, 31), (.12, .3, .42, .4, .16, .12))
    a = np.zeros((N, N))
    for i, x0 in enumerate((56, 59, 62)):
        for k in range(2):
            u = ((p + 5 * i) % 16 / 16 + k) / 2
            y = E + 5 - 24 * u
            x = x0 + 1.6 * np.sin(6 * u + 2 * i)
            a = np.maximum(a, much * np.sin(np.pi * u) ** .6 * np.clip(1.4 * blob(x, y, 2.6 + 1.5 * u, 5), 0, 1))
    a[:, :54] = 0
    if not art:
        a[:28, :55] = 0
    veil(im, a, '#F2EEE4')


def lamps(T, art):
    """What hangs on the wall and from the ceiling of the hall; only the art version has room for it."""
    if not art:
        return
    for x in (17, 38):
        T.put(box(x, 0, x, 3), 'oh_blackiron', 2.0)
        T.sprite(['..ggg..', '.gGggg.', 'ggggggg', '.wwwww.'], x - 3, 7, dict(g=('oh_shutter_green', 5.0), G=('oh_shutter_green', 7.0), w=('oh_counterlamp', 9.6)))
        glow = np.clip(1 - np.hypot(XX - x, (YY - 9) * .9) / 12, 0, 1) * (YY > 7)
        T.lift(T.isa('oh_hallwarm'), glow * 1.6)
    T.put(box(1, 5, 11, 12), 'oh_varnish', 3.0)
    T.put(box(2, 6, 10, 11), 'oh_varnish', 5.4)
    for x, y, w, h, n, v in ((3, 7, 2, 2, 'oh_cloth_white', 7.4), (6, 6, 3, 2, 'oh_cloth_yellow', 6.4), (3, 10, 3, 1, 'oh_cloth_teal', 6.0), (7, 9, 2, 2, 'oh_tulippink', 6.4)):
        T.put(box(x, y, x + w - 1, y + h - 1), n, v)


def scene(p, art):
    p %= BEATS
    T = Tones()
    hall(T, art, p)
    rain(T, art, p)
    queue(T, art, p)
    lamps(T, art)
    D = [person(T, w, art, p) for w in WHO]
    table(T, art)
    tray(T, art, p)
    pan(T, art, p)
    for d in sorted(D, key=lambda d: (d['does'][0] in ('down', 'rim'), (d['who'] == 'young') != (d['does'][0] in ('down', 'rim')))):    # who reaches over the tray is in front, else the one in the middle
        was = T.copy()
        hands(T, d, p)
        back = None                                                     # no scrap of a neighbour's elbow shows between arm and body
        if d['who'] == 'young':
            back = XX < 17 if tuple(D[0]['does'][:2]) == ('down', 1) or (D[0]['does'][0] == 'rim' and (WAY[p][2] or 0) > 19) else XX > 35 if tuple(D[2]['does'][:2]) == ('down', 0) else None
        elif 'down' not in (d['does'][0], D[1]['does'][0]) and d['does'][0] != 'rim':
            back = XX > 16 if d['who'] == 'elder' else XX < 34
        if back is not None:
            T.step[back], T.name[back] = was.step[back], was.name[back]
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam(im, art, p)
    flour(im, art, p, T.isa('oh_skindeep', 'oh_skinrose', 'oh_skin'))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'pierogi friday')


if __name__ == '__main__':
    walls = {'hall wall': [(y, pk.shade('oh_hallwarm', s)) for y, s in ROOM[False] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
