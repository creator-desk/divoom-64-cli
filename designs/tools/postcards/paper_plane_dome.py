"""paper-plane-dome: under the round glass dome at West Baden Springs a boy lets a paper plane go from the upper balcony; it sails round the whole hall, one head after another turns with it, and it lands in a cup of tea; for the Indiana series, held, 20 May 2029, on a 64x64 LED panel.

The picture. A great round hall by day, the inside of a grand house. Two galleries with a white balustrade and tall lit windows, and an arcade below them, bend round to both sides; slim light columns run from the floor to the cornice, closer together toward the sides, and go on as the ribs of the dome, 15 degrees apart. In front, large, a lady of about seventy-five in a plum cardigan, white bun, sits in profile at a small round table with a cup of tea on its saucer, one hand flat on the table, a brick-red rug under it. Round the hall, none like another: a boy with red hair on the upper gallery at the left, a man with white hair and a blue shirt on the lower one; at the right a woman with a coral head wrap; on the floor somebody in a wheelchair, a man in a mustard shirt, a woman in a green dress, somebody with a green hat.

The story (48 frames at 200 ms, every frame drawn). The plane has just left the boy's hand. It crosses in front, banks at the right, goes back along the far wall, small, banks at the left and crosses in front once more: a turn and a quarter, always the same way round. Every head follows it, each when it passes. The lady sips her tea twice and sees nothing. It comes over her shoulder and goes nose first into the cup: two drops, and her hand on the table starts. She bends to look into the cup; the boy ducks behind the rail, only his hair and two hands are left. She looks up, and the whole hall is looking at something else, everybody in another direction. She pulls the plane out by its tail, a drop falls from its nose, and she lets it go herself.

How the loop closes. Warm air rises under a sunlit dome: the plane climbs round the rest of the hall, the other three quarters of its second turn, the boy catches it with a straight arm, turns it round and draws the arm back; the next frame is the first one, in which it has left his hand.

The face. The light text pair stands on the dome in shade, whose cornice hangs lowest in the middle, at row 28, so the round of the hall makes the room for the clock; its ribs, a quarter step from the panels beside the text, run together behind the clock. Boy and plane stay left of column 10 while they are above row 28. The art version raises everything by five rows and shows the crown: a round drum, 24 ribs like spokes, glass in the inner half and closed panels in the outer.

Facts, each from a page or a form that was read. National Park Service, National Historic Landmark form for the building: a circular hall rising the full height, under a steel and glass dome 195 feet in diameter and 130 feet high, carried by 24 steel ribs that meet in a circular plate drum at the crown and stand on shoes with rollers; built in 1901 and 1902; two rings of rooms round the hall on each floor. The American Society of Civil Engineers gives 200 feet across. Discover Indiana, a site of Indiana history: six storeys, with an open atrium 195 feet across. Paper darts, Princeton University's page on their flight: 3 g, 28 cm long, 12 cm across the wings, 3.7 m/s and 5.2 to one in the best glide; launched by hand faster than about 5 m/s they bend.

Sizes. In life the hall is 59 m across, about as many metres as the picture has columns, and a person at the far wall would be two rows high. Drawn are 6 rows of somebody behind a rail, 8 of the boy, and 9 to 11 of those on the floor, so the people round the hall are five to six times too large, and two galleries and an arcade stand for the six storeys, or no head could be seen to turn. The lady has a scale of her own, about 19 px to the metre: 24 rows from her hair to the rug for some 1.25 m, sitting. By it the cup, 7 px wide without its handle, is about four times life size, so that a plane can stand in it, and the plane, 9 px in front, two thirds longer than life; at the back it is 6 px. From a balcony 20 m up, at 5.2 to one, a dart comes some 100 m, not quite once round close to the wall, in about half a minute; here it does a turn and a quarter in five seconds.

Where it departs from them. How glass and closed panels are shared out in the dome is made up for the picture. Colours, windows, balustrades and furnishing are invented, and there is no sign.

Set here: `spot` and `ring`, one lens for all rings of a round wall seen from within, `GROW` for how much nearer its sides are, `vault` for the dome over it; `WAY`, the plane's place, size and heading for each frame, which also turns the heads (`looks`); `bend`, which stops the build when a hand is out of reach.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'paper-plane-dome'
FRAMES, SPEED = 48, 200
META = {"title": "The Long Way Down", "category": "creative",
        "description": "West Baden Springs, Indiana: a round hall under a huge glass dome, and up on the balcony a boy with red hair lets a paper plane go. It sails once round the whole hall, and one head after another turns with it. Only the lady in the plum cardigan sees nothing, because she is having her tea. Plip. She looks into the cup, she looks up, and everybody is suddenly very interested in something else. "
                       "#indiana #dome #paperplane #tea #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_rowbrick': pk.make_ramp(['#44201E', '#7C3A2C', '#B05C40', '#D4865E', '#EEB690', '#FFE8D0']),
    'in_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'in_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'in_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'in_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'in_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'in_skinumber': pk.make_ramp(['#120C16', '#281A1E', '#483028', '#74523A', '#AC825E', '#E6C8A2']),
    'in_tannerystone': pk.make_ramp(['#443C4A', '#746664', '#A8947E', '#D4C0A0', '#F2E4C8', '#FFFBF0']),
    'in_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'in_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'in_greathall': pk.make_ramp(['#2A1C2A', '#5E3E32', '#9A6E40', '#D2A456', '#F6D68C', '#FFF6D6']),
    'in_cavesand': pk.make_ramp(['#35283C', '#665054', '#987A6A', '#C6A788', '#E8D2AE', '#FFF6E0']),
    'in_pearlsky': pk.make_ramp(['#44526A', '#71818F', '#9DABB1', '#C3CCCA', '#E2E5DC', '#FAFAF0']),
    'in_sycamore': pk.make_ramp(['#3A3E48', '#6A6C6A', '#9E9C8E', '#CECAB6', '#F0ECDA', '#FFFFF6']),
    'in_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'in_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'in_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'in_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'in_tufa': pk.make_ramp(['#38284A', '#6E4E5E', '#A67E70', '#D2AA84', '#EED0A2', '#FFF0D0']),
    'in_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'in_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'in_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'in_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'in_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'in_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'in_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'in_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'in_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'in_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('in_sycamore', 'in_tannerystone', 'in_pearlsky',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def at_pose(table, p):
    """What a table of (first frame: state) says at frame p."""
    return table[max(q for q in table if q <= p)]


# ---- the round hall. One lens: a point `turn` degrees round from the back, `high` over the eye and `out` from the middle (1: the wall). Heights are in rows at the back wall; toward the sides, which are nearer, they grow by GROW
MID, LENS, CX = 2.2, 64.0, 31.5
EYE = {False: 43, True: 38}
_t = np.radians(np.arange(-116, 116.01, .1))
TURN = np.degrees(np.interp(XX - CX, LENS * np.sin(_t) / (MID + np.cos(_t)), _t))
GROW = (MID + 1) / (MID + np.cos(np.radians(TURN)))
TOP, UPPER, LOWER, FLOOR = 15.0, 7.4, .6, -5.4                               # cornice, the floors of the two galleries, the floor of the hall
HUB = 23.4                                                                  # the crown of the dome


def spot(turn, high, art, out=1.0):
    """Column and row of a point of the hall."""
    a = np.radians(turn)
    near = MID + out * np.cos(a)
    return CX + LENS * out * np.sin(a) / near, EYE[art] - high * (MID + 1) / near


def ring(high, art):
    """The row of a level ring round the wall, in every column."""
    return np.round(EYE[art] - high * GROW)


def vault(turn, out, art):
    """A point of the dome's inside, `out` from its crown (0) to the cornice (1)."""
    return spot(turn, TOP + (HUB - TOP) * (1 - out ** 2), art, out)


def dome(T, art):
    """The dome from below: 24 ribs like spokes from the drum at the crown, every second one from a ring farther out; glass in the inner half, closed panels in the outer. On the face all of it is in shade, its crown behind the clock."""
    turn, out = np.meshgrid(np.arange(-180, 180, .5), np.arange(0, 1.001, .01))
    x, y = (np.round(v).astype(int) for v in vault(turn, out, art))
    on = (x >= 0) & (x < N) & (y >= 0) & (y < N)
    far = np.ones((N, N))
    far[y[on], x[on]] = out[on]
    under = YY < ring(TOP, art)
    glass = under & (far < GLASS)
    if art:
        T.put(under, 'in_tannerystone', whole(1.8 + 1.4 * far, 2))
        T.put(glass, 'in_pearlsky', whole(7.6 - 2.4 * far, 2))
    else:
        T.put(under, 'in_sycamore', 1.0 * np.clip(np.abs(XX - CX) / 16 - 1.1, 0, 1))
    for k, a in enumerate(range(-180, 180, 15)):
        for o in np.arange(.16 if k % 2 else .42, 1, .004):
            x, y = (int(round(float(v))) for v in vault(a, o, art))
            if not (0 <= x < N and 0 <= y < N and under[y, x]):
                continue
            if art:
                T.dot(x, y, 'in_tannerystone', 3.8 if o < GLASS else 5.0 if k % 2 else 4.2)
            else:
                T.dot(x, y, 'in_sycamore', .25 + np.clip(abs(x - CX) / 10 - 2.0, 0, 1))
    if art:
        T.put(glass & ~shifted(glass, 0, -1), 'in_tannerystone', 7.0)
        T.sprite(['..oooo..', '.oiiiio.', 'oiiiiiio', '.oiiiio.', '..uuuu..'], 28, 6, {'o': ('in_tannerystone', 8.0), 'i': ('in_tannerystone', 2.4), 'u': ('in_tannerystone', 4.6)})


GLASS = .56
#       columns stand every 30 degrees, with two tall windows on each gallery and one wide arch below between them; RUG: the row of the rug's middle
BAY, WINDOW = 30, 8.0
RUG = {False: 64, True: 61}
ROOM = {'lit': (('in_greathall', 6.6), ('in_greathall', 5.8)), 'curtain': (('in_driftsand', 6.0), ('in_driftsand', 5.2)), 'dim': (('in_greathall', 2.4), ('in_greathall', 1.8))}


def hall(T, art):
    """Cornice, two galleries with lit rooms behind a white balustrade, the arcade below, slim columns through all storeys, then the floor with its rings. Nothing here moves."""
    sun = 4.6 - .5 * np.cos(np.radians(TURN + 70))                                               # the right side of the round is the brighter one
    rows = [ring(h, art) for h in (TOP, UPPER, LOWER, FLOOR)]
    T.put(YY >= rows[0], 'in_tufa', whole(sun - .6 * (YY > rows[1]) - .6 * (YY > rows[2]), 2))
    rails = [np.round(foot - 2 * GROW) for foot in rows[1:3]]
    T.put((YY > rows[0]) & (YY < rails[0]) & (XX > 1) & (XX < 16), 'in_tufa', 3.0)                 # the wall behind the boy is in shadow, for his arm and hands
    for n, (top, foot, rail) in enumerate(zip(rows[:2], rows[1:3], rails)):
        for k in range(-7, 8):
            for side in (-1, 1):
                x = int(np.floor(spot(k * BAY + side * WINDOW, 0, art)[0]))
                if abs(k) > 3 or not -2 < x < N or any(abs(x - at) < 5 for at in ((11,) if n else (6, 57))):       # plain wall behind those who stand there
                    continue
                kind = ('lit', 'curtain', 'lit', 'dim', 'lit')[(2 * k + (side > 0) + 3 * n) % 5]
                if n == 0 and x < 22:                                            # the dark one is where the boy's hand reaches
                    kind = 'dim' if 11 < x < 16 else 'lit'
                for i in (0, 1):
                    if 0 <= x + i < N:
                        t = top[0, x + i] + 2
                        T.put((XX == x + i) & (YY >= t) & (YY < rail[0, x + i]), *ROOM[kind][i])
        T.put((YY > rail) & (YY < foot), 'in_tufa', whole(sun - .6 + 2.0 * (XX % 2 == 0), 2))
        T.put(YY == rail, 'in_tannerystone', 8.0)
        T.put(YY == foot, 'in_tufa', whole(sun - 1.4, 2))
    dev = np.abs((TURN + BAY / 2) % BAY - BAY / 2)
    arch = (dev < 10.5) & (YY >= rows[2] + 2) & (YY < rows[3])
    T.put(arch, 'in_greathall', whole(2.4 + .5 * (YY - rows[2] - 2), 2))
    T.put(arch & (YY == rows[2] + 2) & ~(shifted(arch, 1, 0) & shifted(arch, -1, 0)), 'in_tufa', 3.0)
    for a in range(-105, 106, BAY):
        x = int(np.floor(spot(a, 0, art)[0] + .5))
        if 0 <= x < N:
            T.put((XX == x) & (YY > rows[0]) & (YY < rows[3]), 'in_tannerystone', 5.0)
            for edge in (rows[0], *rails):                                   # the shadow of the cornice and of each handrail
                T.put((XX == x) & (YY == edge + 1), 'in_tufa', 4.0)
    T.put(YY == rows[0], 'in_tannerystone', 8.4)
    # the floor: each pixel's distance from the middle of the hall, in radii
    on = YY >= rows[3]
    z = (MID + 1) * -FLOOR / np.maximum(YY + .5 - EYE[art], 1)
    r = np.hypot((XX - CX) * z / LENS, z - MID)
    T.put(on, 'in_cavesand', whole(3.2 + 1.0 * (r < .62), 2))
    T.put(on & (np.abs(r - .8) < .05), 'in_cavesand', 2.5)
    T.put(on & (np.abs(r - .62) < .035), 'in_cavesand', 2.5)
    T.put(on & (r > 1.04), 'in_cavesand', 2.5)
    # a round rug under the table in front
    rug = np.hypot((XX - 33) / 29, (YY - RUG[art]) / 5.4)
    T.put(rug < 1, 'in_driftsand', 4.6)
    T.put(rug < .84, 'in_rowbrick', 1.6)
    T.put((rug < .84) & (YY > RUG[art] - 3) & (YY % 2 == 0) & ((XX + YY // 2 * 3) % 7 < 2), 'in_rowbrick', 2.4)
    T.put(on & (YY == rows[3]), 'in_cavesand', 1.6)


# ---- the people round the hall. A head has three views: right profile (left is its mirror), the same looking up, when it goes back over the neck, and the back of it
SHORT = {'R': ['.hhh.', '.hhss', '.hsss', '..ss.'], 'U': ['.hhh.', 'hhhss', 'hhsss', '..ss.', '..ss.'], 'B': ['.hhh.', '.hhhh', '.hhhh', '..ss.']}
LONG = {'R': ['.hhh.', '.hhss', '.hhss', '.hhs.'], 'U': ['.hhh.', 'hhhss', 'hhsss', 'hhss.', 'hh...'], 'B': ['.hhh.', '.hhhh', '.hhhh', '.hhhh']}
HAT = {'R': ['.kkk.', 'kkkkk', '.hhss', '..sss'], 'U': ['.kkk.', 'kkkkk', 'hhsss', '.hsss', '..ss.'], 'B': ['.kkk.', 'kkkkk', '.hhh.', '.hhh.']}
WRAP = {'R': ['.kkk.', 'kkkss', 'kksss', '..ss.'], 'U': ['.kkk.', 'kkkss', 'kksss', '..ss.', '..ss.'], 'B': ['.kkk.', 'kkkkk', 'kkkkk', '.kkk.']}
STAND = ['.ccc.', 'ccccc', 'ccccc', '.ddd.', '.d.d.', '.d.d.', '.b.b.']
DRESS = ['.ccc.', 'ccccc', '.ccc.', '.ccc.', 'ccccc', '.s.s.', '.b.b.']
LEAN = ['.ccc.', 'ccccc']
CHAIR = ['.ccc..', '.ccc..', 'wcdddd', 'w.gggd', 'gg.g.d', 'g.gg.b', '.gg...']
#        where: the floor of a gallery and a column, or the row of the feet and a column; where they look when she looks up (- mirrors)
CROWD = {'wrap': dict(at=(UPPER, 57), body=LEAN, head=WRAP, k=('in_coral', 5.0), s=('in_skinumber', 5.4), c=('in_cloth_yellow', 6.0), shy='B'),
         'blue': dict(at=(LOWER, 11), body=LEAN, head=SHORT, h=('in_hair', 10), s=('in_skinchestnut', 4.6), c=('in_shirtblue', 3.6), shy='-U'),
         'wheels': dict(at=(57, 6), body=CHAIR, head=SHORT, h=('in_hair', .8), s=('in_skinchestnut', 5.4), c=('in_paint_red', 4.4), d=('in_denim', 3.0), b=('in_hair', 1.0), g=('in_steel', 1.6), w=('in_steel', 4.0), shy='-R'),
         'tall': dict(at=(53, 13), body=STAND, head=SHORT, h=('in_hair', 1.0), s=('in_skinwheat', 5.6), c=('in_mustard', 4.6), d=('in_denim', 2.6), b=('in_hair', 1.0), shy='U'),
         'dress': dict(at=(54, 51), body=DRESS, head=LONG, h=('in_hair', 5.0), s=('in_skinolive', 5.4), c=('in_seaglaze', 3.0), b=('in_hair', 2.0), shy='U'),
         'hat': dict(at=(57, 60), body=STAND, head=HAT, h=('in_hair', 6.4), k=('in_cloth_green', 4.0), s=('in_skinlight', 5.4), c=('in_violetshade', 4.4), d=('in_hair', 3.0), b=('in_hair', 1.0), shy='B')}


def behind_rail(high, x, art):
    """The row just above the handrail of a gallery at column x."""
    return int(np.round(ring(high, art)[0, x] - 2 * GROW[0, x])) - 1


def looks(who, y, p):
    """How somebody with the head on row y of the face looks: after the plane while it flies, at the cup when it has landed, and quickly elsewhere when she looks up."""
    if LOOKUP[0] <= p < LOOKUP[1]:
        return who['shy']
    at, x = who['at']
    px, py, size, *_ = WAY[p]
    if LAND <= p < TAKEN:
        px, py = 40, 54
    if at > 20 and size == 6 and abs(px - x) < 12:                           # it passes behind them
        return 'B'
    return ('-' if px < x else '') + ('U' if y - py > .4 * abs(px - x) else 'R')


def crowd(T, p, art, floor):
    dy = EYE[art] - EYE[False]
    for who in CROWD.values():
        at, x = who['at']
        if (at > 20) != floor:
            continue
        y = at + dy if floor else behind_rail(at, x, art)
        neck = y - len(who['body'])
        how = looks(who, neck - 2 - dy, p)
        if floor:
            T.put((YY == y) & (np.abs(XX - x) <= 3), 'in_cavesand', 2.2)
        T.sprite(who['body'], x - 2, y, who)
        T.sprite(who['head'][how[-1]], x - 2, neck, who, flip=how[0] == '-')


# ---- the boy on the upper gallery at the left, a size larger than the others there
BOY_AT = 6
BOY = {'S': ('in_skinlight', 4.4), 'h': ('in_ginger', 4.0), 'H': ('in_ginger', 2.8), 's': ('in_skinlight', 5.4), 'e': ('in_hair', 1.0), 'c': ('in_cloth_teal', 5.0), 'C': ('in_cloth_teal', 3.6)}
BOYHEAD = ['.hhhh..', 'hhhhhh.', 'Hhhhss.', 'Hhsses.', '.Hsssss', '..sss..']
#        his arm from the shoulder, which is a row under the chin: c its lit upper side, C the lower, s the hand
REACH = {'thrown': ['ccccss', 'CCCCss'], 'wait': ['c...', 'cc..', 'Css.', '.ss.'], 'catch': ['ccccss', 'CCCCss'], 'aim': ['c.ss', 'ccss', 'CC..']}


def boy(T, p, art):
    x, y = BOY_AT, behind_rail(UPPER, BOY_AT, art)
    how = at_pose(HIS, p)
    if how == 'gone':
        return
    if how == 'peep':
        T.sprite(BOYHEAD[:2], x - 3, y, BOY)
        T.sprite(['ss', 'ss'], x + 4, y + 2, BOY)
    else:
        T.sprite(['.ccccc.', 'ccccccc'], x - 3, y, BOY)
        T.sprite(BOYHEAD, x - 3, y - 2, BOY)
        T.sprite(REACH[how], x + 3, y - 2 + len(REACH[how]), BOY)
    T.sprite(['ss', 'ss'], x - 4, y + 1, BOY)


# ---- the paper plane, a folded dart with its nose to the right: w the lit wing, s the near one in shade. Two sizes; level, falling, rising, and banked in the turns, when both wings are seen
W_ = {'w': ('in_wadsilver', 10), 's': ('in_wadsilver', 4.2)}
DART = {9: {'level': ['www......', '.wwwwww..', '..sswwwww', '.ssss....'], 'fall': ['www....', 'swwww..', '.sswww.', '.sssww.', '...ssww'], 'rise': ['.....www', '..wwwww.', 'wwwwsss.', '.wsss...', '..s.....'], 'bank': ['ww......', 'wwww....', '.wwwwwww', '.sssss..', 'sss.....']},
        6: {'level': ['ww....', '.wwwww', '.sss..'], 'fall': ['ww...', '.www.', '.ssww', '..s.w'], 'rise': ['...www', '.wwww.', 'wsss..'], 'bank': ['ww....', '.www..', '.swwww', 'sss...']}}
#        frame: middle column and row on the face, size, facing right, attitude. None: held by a hand, or in the cup
R, L = True, False
WAY = {0: (19, 30, 6, R, 'level'), 1: (22, 31, 9, R, 'level'), 2: (26, 31, 9, R, 'level'), 3: (30, 31, 9, R, 'level'), 4: (34, 31, 9, R, 'level'), 5: (39, 32, 9, R, 'level'), 6: (45, 33, 9, R, 'level'),
       7: (49, 35, 9, R, 'fall'), 8: (50, 37, 9, R, 'bank'), 9: (49, 38, 6, L, 'bank'), 10: (44, 38, 6, L, 'level'), 11: (42, 38, 6, L, 'level'), 12: (38, 38, 6, L, 'level'), 13: (34, 38, 6, L, 'level'),
       14: (30, 38, 6, L, 'level'), 15: (27, 38, 6, L, 'level'), 16: (24, 38, 6, L, 'level'), 17: (21, 38, 6, L, 'level'), 18: (17, 38, 6, L, 'bank'), 19: (17, 39, 6, R, 'bank'), 20: (19, 40, 9, R, 'bank'),
       21: (24, 39, 9, R, 'level'), 22: (26, 38, 9, R, 'level'), 23: (30, 38, 9, R, 'level'), 24: (35, 40, 9, R, 'fall'), 25: (39, 46, 9, R, 'fall')}
LAND, LOOKUP, TAKEN, THROWN = 26, (29, 33), 33, 36
WAY.update({k: (40, 50, 0, R, None) for k in range(LAND, THROWN)})
WAY.update({36: (43, 42, 9, R, 'rise'), 37: (48, 39, 9, R, 'rise'), 38: (50, 35, 9, R, 'bank'), 39: (49, 33, 6, L, 'bank'), 40: (45, 32, 6, L, 'level'), 41: (40, 31, 6, L, 'level'), 42: (35, 31, 6, L, 'level'), 43: (30, 31, 6, L, 'level'),
            44: (25, 31, 6, L, 'level'), 45: (20, 31, 6, L, 'level'), 46: (16, 30, 6, L, 'level'), 47: (15, 29, 6, R, 'level')})
HIS = {0: 'thrown', 3: 'wait', 28: 'peep', 29: 'gone', 33: 'peep', 36: 'wait', 45: 'catch', 47: 'aim'}


def dart(T, x, y, size, right, how):
    rows = DART[size][how]
    T.sprite(rows, x - len(rows[0]) // 2, y + len(rows) // 2, W_, flip=not right)


# ---- the lady with the tea: in profile, facing right, 18 rows from the hair to the lap. b hair, B its shade, s skin, e eye, n nose, m mouth, S neck, c cardigan, C its shade, k collar, d skirt
SHE = {'b': ('in_hair', 10), 'B': ('in_wadsilver', 6.6), 's': ('in_skincoffee', 4.7), 'e': ('in_hair', 0.0), 'n': ('in_skincoffee', 4.7), 'm': ('in_skincoffee', 3.6), 'S': ('in_skincoffee', 3.8), 'l': ('in_skincoffee', 3.4),
       'c': ('in_cloth_plum', 4.0), 'C': ('in_cloth_plum', 2.6), 'k': ('in_cloth_white', 6.6), 'd': ('in_denim', 3.0), 'D': ('in_denim', 2.0), 'g': ('in_honeywood', 3.4), 'h': ('in_hair', .8)}
HERHEAD = {'level': ['.....bbbb..', '.bb..bbbbb.', 'bbbbbbbsss.', 'bbbBbbbsss.', '.BB.bbsses.', '....bbssssn', '.....sssss.', '.....ssmms.', '.....ssss..'],
           'shut': ['.....bbbb..', '.bb..bbbbb.', 'bbbbbbbsss.', 'bbbBbbbsss.', '.BB.bbssss.', '....bbsslsn', '.....sssss.', '.....ssmms.', '.....ssss..'],
           'up': ['....bbbb...', '....bbbsss.', '.bb.bbsses.', 'bbbbbbssssn', 'bbbBbbsssm.', '.BBBbsssss.', '.....ssss..', '.....SSS...']}
HERBODY = ['......SSS..', '.....kkkk..', '..cccccccc.', 'g.cccccccc.', 'gCcccccccc.', 'gCcccccccc.', 'gCcccccccc.', 'gCccccccccC', 'gCccccccccC', 'gCCccccccCC', 'gddddddddddd', 'ggdddddddddd', '.ggDDddddddd', '.g...DDddddd', '.g......dddd', '.g......dddd', '.g......dddd', '.g......hhhhh']
SEAT = (17, 63)


def bend(s, h, bone, back=True):
    """The elbow between shoulder and hand, both bones of one length; stops the build when a hand is out of reach."""
    dx, dy = h[0] - s[0], h[1] - s[1]
    d = np.hypot(dx, dy)
    if d > 2 * bone + .01 or d < .5:
        raise ValueError(f'a hand {d:.2f} from its shoulder, the arm is {2 * bone:.2f}')
    k = np.sqrt(max(0, bone ** 2 - d * d / 4)) / d * (1 if back else -1)
    return (s[0] + h[0]) / 2 - dy * k, (s[1] + h[1]) / 2 + dx * k


def sleeve(T, a, b, wide, tone, first=0):
    for t in np.linspace(first, 1, 21):
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        for j in range(wide):
            T.dot(np.floor(x), np.floor(y) + j, *tone)


BONE = 4.7
SHOULDER, FAR = (25.5, 53.0), (27.0, 54.0)
#        head, its shift, hand on the face, the cup's left column and top row (None: on its saucer), the plane in her hand (None or an attitude). At rest it lies on the table beside the other one, which is always there
SIP = ('shut', (0, 0), (28.2, 51.2), (28, 49), None)
UP, TOPS, LIFT, HOLD = ('level', (0, 0), (32.4, 53.5), (35, 52), None), (31.2, 57.2), (33.4, 54.4), (0, 0)
DOWN = (0, 1)
HERS = {0: UP, 2: SIP, 6: UP, 8: ('level', HOLD, LIFT, None, None), 10: ('level', HOLD, TOPS, None, None), 12: ('level', HOLD, LIFT, None, None), 13: UP, 15: SIP, 20: UP, 22: ('level', HOLD, LIFT, None, None),
        24: ('level', HOLD, TOPS, None, None), 27: ('level', (1, 1), TOPS, None, None), 29: ('up', DOWN, TOPS, None, None), 33: ('level', (1, 1), (34.0, 50.0), None, None), 34: ('level', (1, 1), (34.0, 49.5), None, 'fall'),
        35: ('up', DOWN, (33.2, 48.0), None, 'rise'), 36: ('up', DOWN, (33.4, 48.5), None, None), 39: ('up', DOWN, TOPS, None, None), 43: ('level', HOLD, LIFT, None, None)}
CUP = ['..wtttttw', 'hhwwwwwww', 'h..wwwww.', '....sss..']
CHINA = {'w': ('in_cloth_white', 9.0), 's': ('in_cloth_white', 4.6), 'h': ('in_cloth_white', 7.0), 't': ('in_honeywood', 1.6), 'g': ('in_greathall', 3.0), 'G': ('in_greathall', 2.0), 'L': ('in_greathall', 4.4)}
HOME = (37, 54)


def arm(T, s, h, near, far, skin, flat=False):
    """Sleeve and hand from shoulder to hand, with an elbow."""
    e = bend(s, h, BONE)
    hangs = near > 3 and e[1] > s[1] + 1
    if hangs:                                                                # one dark line down the back of a hanging upper arm sets it off from the body
        sleeve(T, (s[0] - 1, s[1]), (e[0] - 1, e[1]), 2, ('in_cloth_plum', far))
    for wide, low in ((3, far), (2, near)):
        sleeve(T, s, e, wide, ('in_cloth_plum', low), 0 if hangs or wide == 2 else .4)
        sleeve(T, e, h, wide, ('in_cloth_plum', low + (wide == 2 and near > 3)))
    for i, j in ((0, 1), (1, 1), (2, 1)) if flat else ((0, 0), (1, 0), (0, 1), (1, 1)):
        T.dot(np.floor(h[0]) + i, np.floor(h[1]) + j, *skin)


def lady(T, p, art):
    dy = EYE[art] - EYE[False]
    head, (hx, hy), hand, cup, held = at_pose(HERS, p)
    x, foot = SEAT[0], SEAT[1] + dy
    y0 = foot - 12
    s, h = (SHOULDER[0], SHOULDER[1] + dy), (hand[0], hand[1] + dy)
    flat = (33.3, 55.0 + dy) if p in (LAND, LAND + 1) else (33.0, 56.0 + dy)
    arm(T, (FAR[0], FAR[1] + dy), flat, 2.6, 1.6, ('in_skincoffee', 4.0), True)
    T.sprite(HERBODY, x, y0 + len(HERBODY) - 1, SHE)
    T.sprite(HERHEAD[head], x + 1 + hx, y0 - 1 + hy, SHE)
    # the table, round and small, with its saucer
    tx, ty = 31, 58 + dy
    T.sprite(['.LLLLLLLLLLLLLLLLLL.', 'gggggggggggggggggggg', '.GGGGGGGGGGGGGGGGGG.'], tx, ty + 2, CHINA)
    T.put((np.abs(XX - 41) <= .6) & (YY > ty + 2) & (YY < ty + 10), 'in_greathall', .6)
    T.put((np.abs(XX - 41) <= 2.6) & (YY == ty + 10), 'in_greathall', .6)
    T.sprite(['hhhhhhhhh'], HOME[0] - 1, ty, CHINA)
    cx, cy = (cup[0], cup[1] + dy) if cup else (HOME[0], HOME[1] + dy)
    if LAND <= p < 34:                                                       # the tail of the plane stands out of the cup
        T.sprite(['www....', 'swwww..', '.sswww.', '..ssww.', '...ssww'], cx - 1, cy, W_)
    T.sprite([row[2:] for row in CUP] if head == 'shut' else CUP, cx - 2 * (head != 'shut'), cy + 3, CHINA)
    if p == LAND:
        for k, j in ((-2, -3), (7, -2)):
            T.dot(cx + k, cy + j, *CHINA['t'])
    if held:
        rows = DART[9][held]
        T.sprite(rows, np.floor(h[0]) + 1, np.floor(h[1]) + (3 if held == 'fall' else 1), W_)
        if held == 'fall':                                                   # tea drips from its nose
            T.dot(cx + 3, cy - 1, *CHINA['t'])
    arm(T, s, h, 4.0, 2.6, SHE['s'])


def scene(p, art):
    p = p % FRAMES
    T = Tones()
    dome(T, art)
    hall(T, art)
    dy = EYE[art] - EYE[False]
    crowd(T, p, art, False)
    crowd(T, p, art, True)
    x, y, size, right, how = WAY[p]
    if how:
        dart(T, x, y + dy, size, right, how)
    boy(T, p, art)
    lady(T, p, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(p, art), 0, 255).round() for p in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the long way down')


if __name__ == '__main__':
    walls = {'the dome in shade': [(y, pk.shade('in_sycamore', s)) for y, s in ((0, 0), (24, .3))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
