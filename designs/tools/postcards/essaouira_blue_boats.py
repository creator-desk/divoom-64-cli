"""essaouira-blue-boats: a gull that flies as hard as it can toward the bow it has chosen, and goes backwards, over a harbour full of small blue boats in Essaouira; part of the Morocco series, for 10 May 2028, on a 64x64 LED panel.

The picture. Bright windy noon. Under a deep blue sky stands the old sea wall in pale ochre stone, with a few worn battlements of unlike width. In its lee lie the small wooden boats, all in one strong blue, bow beside bow and stern behind stern: two large ones and four of middle size with their gunwales, thwarts and a little of the inside seen from above, and against the wall a row of far ones, whole small hulls one can count, greyer with the distance (on the art version two rows): 12 boats on the face, 17 on the art version. Between the far boats and the near ones lies a level channel of open water, which runs on behind the man. On the quay in front, on an upturned box, sits a man of about fifty with short black hair going grey at the side, a navy jumper and orange oilskin trousers, and mends a net: the far arm is stretched out and holds up the torn piece, the near hand works the needle under it. The net lies in a heap beside him with its yellow floats on the stone.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The gull is almost there: feet down, a hand above the high bow on the left. Then the gust comes. The gull beats its wings, its head never turns from the bow, and it slides backwards over boat after boat; twice it wins a little back and loses more. The gust goes through the row as well: one boat after another moves over and knocks against the next, each a beat after the one before it, just as the gull passes above. The man has seen this before; the needle rests and his eyes follow. At the end of the row the gull gives up, folds its wings and drops, and sits on the very heap of net he is mending. He looks at the gull. The gull looks at him, looks away, looks back to see whether he is still looking, and looks away.

How the loop closes. The next gust gets under its feathers and lifts it off the net. Behind the gust there is a lull, and in the lull the gull flies fast and low over all the boats to the same bow, and has its feet down again as the next gust comes. The boats have moved back one by one, and the man has gone back to his net.

The face. The light text pair stands on the high plain sky. Everything that moves stays below row 28: the gull has ten rows between the date and the bows, in front of the wall. On the art version wall, boats and man stand higher, there is torn cloud, a second row of far boats, a bollard, the net spread out on the quay, and room for the gust to lift the gull.

Facts, from pages that were read unless it says otherwise. FAO, on the Moroccan marine fishery: the artisanal fleet is made up of boats of 5 to 6 m with outboard engines. Exploration Vacation: very small boats, almost all painted blue, tied together in the harbour of Essaouira. Nomado Travel: blue-painted wooden hulls, nets repaired on the dock, gulls low overhead, and the defensive sea wall on the northern side of the port still standing; in May the northeast trade wind blows at 16 to 22 knots. African World Heritage Sites: the port has a sea bastion, and the town was built in the 18th century as a fortified seaport. Monaco Nature Encyclopedia and Oiseaux.net: the yellow-legged gull lives in Morocco, is 50 to 70 cm long with a span of 120 to 158 cm, white with grey upper parts, black wing tips and bright yellow legs and bill. How the needle is held (one hand keeps the mesh, the other passes the needle back through it) comes from the search excerpt of a NOAA leaflet on mending nets; the leaflet itself could not be opened.

Sizes. The man, 22 px high as he sits, gives 17 px to the metre on the quay; the boats lie farther off and are drawn at about 4 px to the metre lengthwise: 22 px for the large ones, which we see at a slant, 16 px for those behind and 9 px for the far ones. The gull is 15 px from bill to tail in flight, 9 to 11 px with its wings folded. Folded, that is 60 cm at the scale of the quay; in flight it is half as large again, and about six times the scale of the large boats it passes over, because it is the story and has to be seen from across a room. The floats are a little over life size. The bows are higher than in life, and the needle is 2 px, 12 cm.

Where it departs from them. A page on the town says its nets are of blue twine; this one is red brown, or it would vanish between blue boats. The cannon, flags and square towers of the port are left out, and no boat carries a name or a number. The outboard engines are left out too.

New here: `boat` with `HULLS`, two boats drawn by hand that shade what lies behind them, `far_boats`, rows of small whole hulls, `GULL` with ten views and `net`, a heap whose meshes one can see through at its edge."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'essaouira-blue-boats'
FRAMES, SPEED = 48, 200
META = {"title": "Blue Boats", "category": "creative",
        "description": "Noon and a hard wind in the harbour of Essaouira, Morocco. Small blue boats lie side by side under the old sea wall and knock together, one after another. A gull has picked its landing place, the high bow on the left. It is flying toward it as hard as it can, and going backwards. Somebody mending a net looks up and has seen this before. "
                       "#morocco #harbour #gull #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_jutesack': pk.make_ramp(['#3E2C3A', '#745648', '#B08E68', '#DABE90', '#F4E2BC', '#FFF8E2']),
    'ma_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ma_harboursky': pk.make_ramp(['#0C3A7E', '#1C62B0', '#4A98D6', '#92C8E8', '#D2EAF0', '#FCFEFA']),
    'ma_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'ma_seawall': pk.make_ramp(['#54443E', '#8E7050', '#C4A070', '#E4C898', '#F8E8C6', '#FFFCEE']),
    'ma_limewhite': pk.make_ramp(['#5A6E90', '#90A2B8', '#C4CED4', '#E6E8E0', '#F8F6EA', '#FFFFFA']),
    'ma_oilskin': pk.make_ramp(['#5A1C14', '#A63C10', '#E86818', '#FC9A44', '#FFCE92', '#FFF4E2']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_soundwater': pk.make_ramp(['#123A5C', '#1C6486', '#3E92AA', '#80BEC6', '#BEE0D8', '#F2FAEE']),
    'ma_ruststone': pk.make_ramp(['#2A1222', '#5C2A2A', '#98503A', '#CC7E56', '#EEB88C', '#FFEAD0']),
    'ma_marigold': pk.make_ramp(['#5A1E34', '#A8441E', '#E8820E', '#FFB220', '#FFD860', '#FFF4B8']),
    'ma_palestone': pk.make_ramp(['#3E3450', '#6E5A6C', '#A48A84', '#CEB294', '#EAD4AC', '#FCF0D2']),
    'ma_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ma_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
})
# drawn in quarter steps
FINE = ('ma_harboursky',)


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

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan, in the rows of the face version; on the art version boats, quay and people stand higher by these rows, the far ones by more
LIFT = {False: dict(wall=0, far=0, mid=0, big=0, quay=0), True: dict(wall=12, far=11, mid=8, big=6, quay=6)}
SKY = {False: ((0, 0), (12, .2), (24, .5), (28, 1.6), (34, 3.4)), True: ((0, .2), (8, .8), (16, 1.8), (24, 3.0))}
#      the top of the sea wall: (first column, row), level from there on; two worn battlements on the left, a stump, a broad bastion on the right
WALL = ((0, 30), (4, 33), (6, 30), (10, 33), (12, 31), (15, 33), (22, 34), (30, 33), (34, 31), (38, 33), (47, 34), (49, 29), (51, 27), (55, 30), (57, 27), (61, 30))
FOOT = 39                                                                    # the last row of the far boats; the wall behind them ends one row higher


def backdrop(T, art):
    """The sky, the old sea wall with its few worn battlements, and the water of the harbour."""
    up = LIFT[art]['wall']
    T.put(YY >= 0, 'ma_harboursky', whole(np.interp(YY, *zip(*SKY[art])), 4))
    if art:                                                                  # torn cloud, drawn out by the wind
        for x, y, w in ((-4, 5, 19), (3, 6, 21), (30, 3, 13), (40, 9, 24), (46, 10, 14), (12, 12, 10)):
            T.put((YY == y) & (XX >= x) & (XX < x + w), 'ma_harboursky', whole(np.interp(y, *zip(*SKY[art])) + 4.2 - 1.6 * np.abs(XX - x - w * .4) / w * 2, 4))
    top = np.zeros(N)
    for x, y in WALL:
        top[x:] = y - up - 2 * art
    y0 = YY + up
    foot = FOOT - 1 - LIFT[art]['far']
    on = (YY >= top[None, :]) & (YY <= foot)
    course = np.floor((y0 - 1) / 3)
    joint = ((y0 - 1) % 3 == 2) & (vn(XX / 5.0, course * 3.1, 1.0, 4) > .45)
    T.put(on, 'ma_seawall', whole(4.3 + 1.2 * (vn(XX / 6.0, course * 1.7, 1.0, 9) - .5), 2))
    T.put(on & joint, 'ma_seawall', 3.4)
    T.put(on & (np.floor((XX + 3.7 * course) % 7) == 0) & ((y0 - 1) % 3 < 2) & (vn(XX / 2.0, course * 2.3, 1.0, 6) > .5), 'ma_seawall', 3.6)
    T.put(on & (YY == top[None, :]), 'ma_seawall', 6.2)
    T.put(on & (YY == foot), 'ma_seawall', 3.0)
    T.put(YY > foot, 'ma_soundwater', whole(2.6 + 1.1 * (vn(XX / 4.0, YY / 1.0, 1.0, 14) - .5), 2))


# ---- the boats, drawn by hand, their bows to the left: g G the gunwale, d the flank in shade, p P the flank in light, i the inside, w W the wood in it, n the water under the hull
BIG = ['.gg....................',
       'ggGg...................',
       'dpGg...................',
       'dppGg..................',
       'dppPGg.................',
       'ddppPGgg.........GGgg..',
       '.dpppPGiigg...GGGiiigg.',
       '.dpppPGiiiiGGGiiiiiiig.',
       '.ddpppPGiWWiiiiWWWiiig.',
       '..dppppPGgwWWiiiwwWipg.',
       '..dpppppPGgiwWiiiiigpp.',
       '..ddpppppPGggiiiiggPpp.',
       '...dppppppPPGggggPPppd.',
       '...ddpppppppPPPPPpppd..',
       '....dpppppppppppppppd..',
       '....dddpppppppppppdd...',
       '.....nnnnnnnnnnnnnn....']
MID = ['gg..............',
       'dGg.............',
       'dpGg.......GGg..',
       'dppGggGGGGGiigg.',
       'dppPGgiWWiiiiig.',
       '.dppPGgiiWWiipg.',
       '.dpppPGggiiggpp.',
       '..dppppPGggPppd.',
       '..ddpppppppppd..',
       '...nnnnnnnnnn...']
FAR = ['gg.......',
       'pgggggggg',
       'pppppppp.',
       '..ddddd..']
HULLS = {'big': BIG, 'mid': MID}
RIM = {'big': 8.2, 'mid': 7.0}
#        kind, first column, foot row, tone of the lit flank, bow to the right, the pose in which the gust reaches it
FLEET = (('mid', -6, 51, 3.8, 0, 3), ('mid', 15, 48, 3.5, 0, 6), ('mid', 29, 49, 3.9, 1, 10),
         ('big', 5, 57, 4.4, 0, 4), ('big', 19, 58, 4.0, 0, 8), ('mid', 32, 56, 4.5, 0, 12))


def boat(T, kind, x, foot, t, turned):
    rows, r = HULLS[kind], RIM[kind]
    C = dict(g=('ma_boatblue', r), G=('ma_boatblue', r - 1.2 - .4 * (kind == 'big')), d=('ma_boatblue', t - 2.2), p=('ma_boatblue', t), P=('ma_boatblue', t + .6), i=('ma_boatblue', .8), w=('ma_jutesack', 3.0), W=('ma_jutesack', 4.8), n=('ma_soundwater', .4))
    S = Tones()
    S.sprite([q[::-1] for q in rows] if turned else rows, x, foot, C)
    on = S.step >= 0
    T.lift((shifted(on, -1, 0) | shifted(on, 1, 0)) & ~on & (YY < foot), -1.4)        # its shade on what lies behind it
    stack(T, S)


def stack(T, S):
    """Lay the sheet S over T, ramp and step."""
    for i, name in enumerate(S.names):
        on = S.name == i
        T.put(on, name, S.step)


#       the far boats lie in two rows under the wall, whole hulls one can count: (first column, bow to the right, the pose in which the gust reaches it)
ROWS = (((-5, 0, 1), (7, 0, 3), (19, 1, 6), (32, 0, 8), (44, 0, 10), (57, 0, 13)),
        ((3, 0, 4), (18, 0, 6), (29, 1, 8), (46, 0, 11), (61, 0, 13)))


def far_boats(T, art, p):
    """The far boats, greyer the farther, each row with a level strip of dark water at its foot. The second row is for the art version: on the face the near boats would leave only scraps of it."""
    for row, boats in enumerate(ROWS[:1 + art]):
        foot = FOOT + 5 * row - LIFT[art]['far']
        T.put((YY == foot + 1) & (vn(XX / 3.0, YY / 1.0, 1.0, 21) > .3), 'ma_soundwater', 1.0)
        blue, rim, side, dark = (('ma_harboursky', 4.4, 2.2, .6), ('ma_boatblue', 5.8, 3.2, 1.0))[row]
        for x, turned, when in boats:
            T.sprite([q[::-1] for q in FAR] if turned else FAR, x + (when <= p < when + 2), foot, dict(g=(blue, rim), p=(blue, side), d=(blue, dark)))


def fleet(T, art, p):
    far_boats(T, art, p)
    for kind, x, foot, t, turned, when in FLEET:
        boat(T, kind, x + (when <= p < when + 2), foot - LIFT[art][kind], t, turned)
        if when == p:                                    # the splash where it has touched the next one
            for i, j in ((0, 0), (1, -1), (2, 0)):
                T.dot(x + len(HULLS[kind][0]) - 6 + i, foot + j - LIFT[art][kind], 'ma_soundwater', 8.6)


BOLLARD = ['.KKkkk.',
           'KKkkkkk',
           '.rrrrr.',
           '..Kkk..',
           '..Kkk..',
           '.KKkkk.',
           '.nnnnn.']


def quay(T, art):
    y = 59 - LIFT[art]['quay']
    T.put(YY >= y, 'ma_palestone', whole(5.0 + .8 * (vn(XX / 4.0, YY / 1.3, 1.0, 31) - .5), 2))
    T.put(YY == y, 'ma_palestone', 6.6)
    if art:                                                                  # a bollard with the rope of the nearest boat
        T.put(along((11, 49), (8, 56), .75), 'ma_jutesack', 6.6)
        T.sprite(BOLLARD, 4, 61, dict(k=('ma_steel', 1.4), K=('ma_steel', 4.0), r=('ma_jutesack', 6.6), n=('ma_palestone', 2.6)))


# ---- the fisher, on an upturned box, facing left
BODY = ['.......nnnn...',
        '.....nnnnnnn..',
        '.....nnnnnnn..',
        '.....nnnnnnnn.',
        '.....nnnnnnnn.',
        '.....nnnnnnnn.',
        '.....ooooooo..',
        '..OOOOooooooo.',
        '.OOOoooooooooo',
        '.OOoooookkkkkk',
        '.OOo..cccccccc',
        '.OOo..cCCCCCCc',
        '.OOo..cccccccc',
        '.bbb..cccccccc',
        'bbbb..c......c']
HEAD = {'level': ['..yYYY..', '.yyyyyy.', '.sssHyy.', '.sesHyy.', 'sssssss.', '.smmss..', '..ssss..'],
        'up': ['..yYYYy.', '.ssyyyy.', '.sesHyy.', 'ssssHyy.', '.ssssss.', '.smmss..', '..ssss..'],
        'down': ['..yYYY..', '.yyyyyy.', '.yyyyyy.', '.sssHyy.', '.sesHyy.', 'sssssss.', '.smmss..', '..ssss..']}
MAN = dict(y=('ma_hair', .6), Y=('ma_hair', 1.6), H=('ma_seawall', 1.8), s=('ma_skinchestnut', 5.6), m=('ma_skinchestnut', 4.8), e=('ma_hair', 0), n=('ma_denim', 1.8),
           o=('ma_oilskin', 4.0), O=('ma_oilskin', 5.0), k=('ma_oilskin', 2.6), c=('ma_darkwood', 4.0), C=('ma_darkwood', 2.4), b=('ma_hair', 1.0))
BONE = 4.4                                                                    # both bones of both arms
SHOULDER = {'near': (57.0, 49.6), 'far': (54.8, 49.8)}
ARMS = []


def joint(a, c, side):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {BONE}')
    h = float(np.sqrt(max(0, BONE ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


def arm(T, which, c, up, edge=False):
    """A sleeve from the shoulder to the wrist c and a hand of 2 by 2 with a thumb beyond it."""
    a = SHOULDER[which]
    b = joint(a, c, -1)
    ARMS.append((which, a, b, c))
    far = which == 'far'
    lift = lambda q: (q[0], q[1] - up)
    sleeve = along(lift(a), lift(b), .95) | along(lift(b), lift(c), .8)
    if edge:                                                                 # a line of shade on the water, or the sleeve would drown in it
        T.lift((shifted(sleeve, 0, 1) | shifted(sleeve, 0, -1)) & ~sleeve, -1.8)
    T.put(sleeve, 'ma_denim', 4.6 if far else 5.4)
    x, y = round(c[0]) - 2, round(c[1]) - up
    for i, j in ((0, 0), (1, 0), (0, 1), (1, 1), (0, -1)):
        T.dot(x + i, y + j, 'ma_skinchestnut', 5.4 if far else 6.0)
    return x, y


#         first pose: head, near wrist, far wrist
MEND = {'in': ((51.8, 52.4), (46.4, 48.4)), 'pull': ((52.8, 51.4), (46.4, 48.4)), 'up': ((52.6, 51.6), (46.4, 47.6))}
MAN_AT = {0: ('down', 'in'), 2: ('down', 'pull'), 4: ('down', 'in'), 6: ('level', 'in'), 8: ('up', 'in'), 18: ('level', 'up'), 19: ('down', 'up'), 26: ('level', 'in'), 28: ('up', 'in'), 30: ('down', 'in')}


def fisher(T, p, up, art):
    head, hands = at_pose(MAN_AT, p)
    near, far = MEND[hands]
    arm(T, 'far', far, up, True)
    T.sprite(BODY, 49, 62 - up, MAN)
    T.sprite(HEAD[head], 53, 47 + (head == 'down') - up, MAN)
    net(T, p, up, far, art)
    arm(T, 'far', far, up)
    T.sprite(['nnn', 'nnn'], 55, 50 - up, MAN)
    x, y = arm(T, 'near', near, up)
    T.dot(x - 1, y + 1, 'ma_jutesack', 9.0)                                    # the needle
    T.dot(x - 2, y + 1, 'ma_jutesack', 7.4)


NET = 'ma_ruststone'


def net(T, p, up, hand, art):
    """The heap of net on the quay and over the knees: folds, a line of cork floats, and at both ends single meshes one can see through. The mended corner hangs from the far hand; the heap gives way under the gull."""
    dent = 1.6 if 18 <= p < 26 else 0
    x, y = XX, YY + up
    top = np.interp(x[0], (30, 32, 35, 38, 42, 46, 49, 53, 55), (62, 58.6, 56, 55 + dent, 55.6 + dent / 2, 57.4, 57, 54.4, 57))[None, :]
    knots = ((x + y) % 6 == 0) | ((x - y) % 6 == 2)
    # spread out flat on the quay: one sees the stone through it
    T.put(knots & (y >= 60 - (x > 27)) & (y <= 62 + 4 * art - (x > 38)) & (x >= 19 + (y - 61) ** 2 * .3) & (x < 49), NET, 3.0)
    on = (y >= np.round(top)) & (x >= 30) & (x <= 53) & (y <= np.where(x < 49, 62, 56))
    d = y - top
    T.put(on, NET, whole(3.0 - .28 * d + .7 * np.sin(x * .75 - d * .5), 2))
    T.put(on & knots, NET, whole(5.2 - .3 * d, 2))
    t = np.clip((y - hand[1]) / (57 - hand[1]), 0, 1)                        # the piece being mended: from the far hand down to the heap, wider and wider
    fine = ((x + y) % 4 == 3) | ((x - y) % 4 == 1)
    T.put(fine & (x >= hand[0] - 2 - 2 * t) & (x <= hand[0] - 1 + 3 * t) & (y > hand[1] + 1) & (y <= 58) & ~on, NET, 4.2)
    for u, v in ((20, 61), (25, 60), (30, 59)):                             # corks on the head rope
        T.sprite(['WW', 'wW'], u, v - up, dict(W=('ma_marigold', 6.6), w=('ma_marigold', 4.4)))


# ---- the gull, always with its head to the left, into the wind: raised, the near wing shows its white underside, lowered its grey back
GULL = {'high': ['..........kk..',
                 'kk.......kww..',
                 'Gkk.....wwwv..',
                 '.GGG...wwwv...',
                 '..GGGGwwwv....',
                 '.wwGGGwwwv....',
                 'yewwGwwwv.....',
                 '.wwwwwwwwwwww.',
                 '...wwwwwwww.www',
                 '....yy.yy......'],
        'mid': ['....GGG...www...',
               '..GGGGG..wwwwww.',
               '.kG...GGwwwv.wkk',
               '.k.ww..Gwwv...vk',
               '..yewwwwwwww....',
               '...wwwwwwwwwwww.',
               '.....wwwwww..www'],
        'low': ['..ww............',
               '.yewwwwwwwww....',
               '..wwwGGGGwwwwww.',
               '....wwGGGGww..ww',
               '.....wwGGGG.....',
               '........GGGkk...',
               '..........kkk...'],
        'back': ['.........www....',
                '..GG....wwwwk...',
                '.GGGG..wwwv.kk..',
                '.ww.GG.wwv...k..',
                'yewwwGwwwv......',
                '.wwwwwwwwwwww...',
                '...wwwwwwww.www.'],
        'fast': ['.......GGG......',
                 '.ww..GGGGGGGkk..',
                 'yewwwGGGGG...kk.',
                 '.wwwwwwwwwwww...',
                 '....wwwwwww..ww.'],
        'fold': ['.ww........',
                 'yewwGGG....',
                 '.wwGGGGGkk.',
                 '..wwwwwwwkk',
                 '....www....'],
        'sit': ['..www.....',
                '.yewww....',
                '..www.....',
                '..wwGGGG..',
                '.wwwGGGGGk',
                '..wwwwwwkk',
                '....www...'],
        'back look': ['..www.....',
                      '..wwwey...',
                      '...www....',
                      '..wwGGGG..',
                      '.wwwGGGGGk',
                      '..wwwwwwkk',
                      '....www...'],
        'away': ['.www......',
                 'yewww.....',
                 '..www.....',
                 '..wwGGGG..',
                 '.wwwGGGGGk',
                 '..wwwwwwkk',
                 '....www...'],
        'ruffle': ['..www......',
                  '.yewww..kk.',
                  '..wwwvwwk..',
                  '..wwwwwwv..',
                  '.wwwGGGww..',
                  '..wwwwwwwkk',
                  '....www....']}
WHITE = dict(w=('ma_limewhite', 9.4), v=('ma_limewhite', 2.6), G=('ma_steel', 5.0), k=('ma_steel', .6), y=('ma_marigold', 6.4), e=('ma_hair', 0))
#         pose by pose: view, first column, last row (face version)
GULL_AT = (('high', 5, 39), ('back', 4, 38), ('high', 5, 39), ('mid', 8, 37), ('low', 11, 36), ('back', 13, 36), ('high', 14, 37), ('mid', 12, 36), ('low', 15, 36), ('back', 18, 37), ('high', 21, 38), ('mid', 23, 37), ('low', 21, 36),
           ('back', 24, 37), ('high', 28, 38), ('mid', 32, 38), ('fold', 35, 38), ('fold', 34, 46), ('sit', 33, 56), ('sit', 33, 56), ('back look', 33, 56), ('back look', 33, 56), ('away', 33, 56), ('back look', 33, 56), ('away', 33, 56), ('away', 33, 56),
           ('ruffle', 33, 55), ('high', 31, 47), ('low', 27, 39), ('fast', 22, 37), ('mid', 16, 37), ('fast', 10, 38))


RISE = {0: 0, 3: 2, 4: 4, 5: 5, 15: 4, 16: 3, 17: 0, 28: 2, 29: 5, 30: 4, 31: 2}     # on the art version there is room for the gust to lift it


def gull(T, p, art):
    view, x, y = GULL_AT[p]
    T.sprite(GULL[view], x, y - LIFT[art]['big'] - art * at_pose(RISE, p), WHITE)


def scene(p, art):
    p %= BEATS
    T = Tones()
    backdrop(T, art)
    fleet(T, art, p)
    quay(T, art)
    up = LIFT[art]['quay']
    fisher(T, p, up, art)
    gull(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'blue boats')


if __name__ == '__main__':
    skies = {'the high sky': [(y, pk.shade('ma_harboursky', s)) for y, s in ((0, 0), (12, .2), (24, .5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
