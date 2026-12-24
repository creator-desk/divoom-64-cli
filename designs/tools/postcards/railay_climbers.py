"""railay-climbers: two climbers rest high on an orange limestone wall at Railay in southern Thailand; a loose shoe slips off somebody's toes, falls the whole way to the beach, and comes up again on the hauling line; for the Thailand series, 14 April 2028, on a 64x64 LED panel.

The picture. A lit pillar of orange rock stands under a deep overhang with a few unlike stone drips. Two people hold on to it from either side, face to face: on the left, before the shaded hollow, a woman with a black ponytail, yellow helmet, turquoise top and plum leggings; on the right, before the open sea, a dark brown man with a shaved head under a blue helmet, an orange top and short blue trousers. The light blue rope hangs from each harness in a small slack curve and goes up the pillar to one bolt between them, clear of every arm. Behind him there is only air: green water, a curve of pale sand far below, and two wooden long-tail boats with their bows on it, each about as long as a climber is tall.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He has eased one tight shoe off his heel, and it hangs on his toes. It slips. Both look down after it: it turns over once, grows smaller, is two pixels, then one, and lands on the empty sand in a small puff. He wiggles bare toes; she laughs. A tiny boatman walks over and picks it up, the thin hauling line comes down from the harness, the boatman ties the shoe to it and waves, and he pulls it up with one hand while the other keeps its hold, and it grows all the way.

How the loop closes. He takes the shoe off the line, pulls it on, and at once eases the heel out again, because it is just as tight as before. The line is back in its coil at his hip and the boatman is back beside the boat: the last frame and the first show the same shoe hanging on the same toes.

The face. The overhang comes down to row 27 and carries clock and date in deep shade with the light text pair; behind the digits it has soft tones a quarter step apart. Pillar, climbers and rope are the same drawing as on the art version, seventeen rows lower, and beach, boats and boatman stand on the same pixels, so the shoe leaves from lower down and drifts out farther. Under the lip a strip of hazy sky and sea shows beside the drips.

Facts, each from a page that was read. Wikipedia on Railay: a small peninsula between Krabi and Ao Nang, reached only by boat because of high limestone cliffs, West Railay flanked by cliffs on both sides, long-tail boats for hire. Khaleej Times: the Thaiwand Wall is a tower of rock 200 m high, another wall 50 m; long-tail boats lie on the sands below, and there are hanging stalactites. GEO ExPro: the cliffs of Krabi are white and grey rock with yellow streaks from staining, with dripstone hanging from those at Railay. Mountain Project: 381 bolted routes, some of four and five pitches. Wikipedia on climbing with several pitches: the leader is tied to an anchor and takes the rope in until it is taut to the partner, a pitch is up to a rope's length, 50 to 70 m. Wikipedia on climbing shoes: a rubber sole with a rand up to heel and toe, one or two straps, worn tight and mostly without socks. Wikipedia on long-tail boats: the engine turns on a pole and drives a propeller on a rod several metres long. The sun, computed for 8 degrees north on this date: at five in the afternoon it stands 16 degrees high, a little north of west. Not read on the page itself, only as a search engine quotes it: SCMP's Post Magazine gives a medium long-tail boat about 9 m in length and 2.5 m in width.

Sizes. As they hang, he is 18 rows and she 21 from helmet to the shoe on the rock; standing straight they would be about 22, some 13 px to the metre. An arm is two bones of 2.9 px, a leg two of 3.8. The shoe is 4 px long, a quarter longer than life. The boats are 14 and 13 px for 9 m, nearly nine times smaller than the climbers' scale: that is what a beach some 45 m down looks like from five metres beside the climbers. The boatman, at three pixels, is a little too tall for the boats.

Where it departs from them. The rock is more orange than the pages say, whose words are white, grey and yellow; the late sun and the plan's line ask for it. A thing dropped from an overhang lands at its foot: here it drifts out over the sand so that one sees it land. Two people would stand at one belay or a rope's length apart. A real hauling line would need all its length. Rock, beach, boats and people are our own and copy no real wall.

Set here for the series: `way` (one path for the fall, the line and the haul), `FALL` with `WAY` (a thing that gets smaller as it falls), `leg` with `elbow`, `BOATS`, `drips`, `rope` with `thin` (a line without the corners of its stairs).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'railay-climbers'
FRAMES, SPEED = 48, 200
META = {"title": "Over the Bay", "category": "nature",
        "description": "Late afternoon on the limestone walls of Railay in southern Thailand. Two climbers rest high on warm orange rock, wooden long-tail boats nose onto the sand far below, and a loose shoe slips off somebody's toes. It is a long way down. "
                       "#thailand #climbing #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_karstrock': pk.make_ramp(['#1C2C3C', '#3E5460', '#6C8288', '#A2B0AC', '#D4D8C6', '#F8F4DE']),
    'th_karstfar': pk.make_ramp(['#5C8290', '#86A6A8', '#AEC2B4', '#D0D6B8', '#EEE6C2', '#FFF8E0']),
    'th_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'th_hornblack': pk.make_ramp(['#0C1020', '#262C3C', '#565C68', '#98988E', '#DEDAC2', '#FFFCEC']),
    'th_jungleshade': pk.make_ramp(['#081C28', '#123834', '#245E44', '#528A50', '#98BC6C', '#E4ECB4']),
    'th_awninglime': pk.make_ramp(['#184430', '#347434', '#74AC34', '#B6D84E', '#E6F294', '#FCFFDC']),
    'th_awningpink': pk.make_ramp(['#501440', '#9C2064', '#E23E86', '#FF80AC', '#FFBCCA', '#FFF0EC']),
    'th_awningsky': pk.make_ramp(['#143A68', '#1E6C9C', '#3AA4CC', '#84D0DE', '#C6ECE6', '#F4FEF6']),
    'th_orangerock': pk.make_ramp(['#3C2038', '#7C3E3A', '#C26C38', '#EE9E54', '#FFD08E', '#FFF4D6']),
    'th_bayhaze': pk.make_ramp(['#2C6090', '#5C94B0', '#98C0C2', '#D4DCC0', '#FAEAB8', '#FFFAE0']),
    'th_greenbay': pk.make_ramp(['#08344C', '#0E6668', '#2A9C88', '#70CCA4', '#BEEABE', '#F8F8D8']),
    'th_mangoflesh': pk.make_ramp(['#8C3C10', '#D27412', '#F8A420', '#FFC842', '#FFE684', '#FFFAD8']),
    'th_yardnoon': pk.make_ramp(['#503C46', '#8A6C60', '#C09E80', '#E4CAA4', '#F8EACA', '#FFFDF0']),
    'th_parasolviolet': pk.make_ramp(['#2A1A50', '#563482', '#8A5CB6', '#BC92D4', '#E2C8E8', '#FCF4F8']),
    'th_showergold': pk.make_ramp(['#5C4418', '#A07C14', '#E4B81C', '#FCDC4A', '#FFF092', '#FFFCDA']),
    'th_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    'th_skindark': pk.make_ramp(['#1A0E1C', '#3C2026', '#66402E', '#946442', '#C49870', '#F2D6B2']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'th_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'th_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('th_karstfar', 'th_bayhaze',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out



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


# ---- the plan. Beach, boats and boatman stand on the same pixels in both versions. The two climbers, their pillar, ropes and bolt move together: TOP is the second row of the helmets
TOP = {True: 13, False: 30}
HIM, HER = 30, 9                                                              # the first column of each head


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def edge(art):
    """The last column of rock in every row: the overhang at the top, the pillar's right side with a knob under each of his hands and a ledge for his foot, the wall falling away below."""
    t = TOP[art]
    pts = ((-20, 53), (t - 13, 52), (t - 10, 50), (t - 8, 49), (t - 6, 45), (t - 4, 43), (t - 3, 27), (t + 2, 26), (t + 6, 26), (t + 7, 28), (t + 8, 27), (t + 9, 26), (t + 10, 26), (t + 11, 28),
           (t + 12, 27), (t + 13, 26), (t + 16, 26), (t + 17, 29), (t + 18, 28), (t + 19, 26), (t + 22, 24), (t + 26, 21),
           (63, 17 if art else 20))
    ys, xs = zip(*pts)
    k = np.arange(N)
    e = np.interp(k, ys, xs) + (1.6 * (vn(k / 2.2, 0 * k, 1.0, 5) - .5)) * ((k < t) | (k > t + 18))
    return np.round(e)


def shore():
    """How many rows each pixel lies below the waterline, a curve that comes in from the right and swings down to the foot of the wall."""
    line = np.interp(XX, (14, 24, 30, 36, 42, 48, 54, 60, 64), (62.4, 60.6, 59.4, 57.6, 55.4, 53, 51, 49.4, 48.6))
    return YY - np.round(line)


def sea(T, art):
    """Hazy sky and far islands, green water that grows shallow toward a curve of pale sand."""
    h = 17 if art else 33                                                     # the horizon
    T.put(YY < h, 'th_bayhaze', whole(np.interp(YY, (h - 17, h - 8, h), (3.4, 4.8, 6.4)), 4))
    if art:                                                                   # one long low island in the haze
        far = np.interp(XX, (46, 48, 50, 53, 56, 58, 61, 64), (h, h - 2.4, h - 3.6, h - 4.6, h - 4.2, h - 2.6, h - 2.4, h - 1))
        T.put((YY >= np.round(far)) & (YY < h) & (XX > 46), 'th_karstfar', whole(3.0 + .7 * (XX > 55) + .8 * (YY > h - 2), 2))
    d = shore()                                                               # rows from the waterline, below 0 out at sea
    s = np.interp(YY, (h, h + 3, h + 6, h + 10, 50), (7.0, 6.2, 5.0, 3.8, 3.6))
    s = np.maximum(s, np.interp(d, (-13, -8, -4, -1), (0, 4.4, 5.8, 7.2)))
    reef = vn(XX / 8.0 + YY / 15.0, YY / 2.7, 1.0, 21)                        # paler banks and darker weed, long and flat, soft at the ends
    s = s + .5 * (reef > .6) + .4 * (reef > .74) - .5 * (reef < .3)
    T.put((YY >= h) & (d < 0), 'th_greenbay', whole(s, 2))
    T.put((YY >= h) & (d == -1), 'th_greenbay', 8.6)
    T.put((YY >= h) & (d >= 0), 'th_yardnoon', whole(np.interp(d, (0, 1, 2, 12), (5.2, 6.0, 6.8, 6.4)), 2))


def rock(T, art):
    """The wall in broad planes: the shaded overhang, the shaded hollow behind her, the lit pillar between the two, and the lit wall that falls away into haze."""
    t, e = TOP[art], edge(art)
    on = XX <= e[:, None]
    roof = np.interp(XX, (0, 14, 20, 27, 38, 44, 50, 56, 64), (t + 1, t - 1, t - 2, t - 3, t - 3, t - 2.4, t - 1.6, t - 2, t - .6))
    roof = np.round(roof + 1.2 * (vn(XX / 2.4, 0 * XX, 1.0, 9) - .5))
    if not art:
        on = np.where(XX > 27, YY < roof, on) | (YY < roof) | on & (YY > 30)
    deep = np.clip((YY - t - 14) / 34, 0, 1)                                  # 0 at the climbers, 1 at the foot: what is farther down is finer and paler
    k = 1 + .45 * deep
    y = YY - t + TOP[True]                                                    # the pillar is one drawing in both versions
    fold = vn((XX / 4.2 + y / 26.0) * k, (y / 8.0 - XX / 11.0) * k, 1.0, 34)  # tall slanting masses, never level
    hi, lo = fold > .60, fold < .37
    lit = 4.8 + .8 * hi - 1.3 * lo + .8 * (hi & ~shifted(hi, -1, 0)) - .9 * (lo & ~shifted(lo, 1, 0)) + .9 * deep
    T.put(on, 'th_orangerock', whole(lit, 2))
    pale = on & (vn(XX / 3.2 + y / 17.0, y / 19.0, 1.0, 57) > .68) & (YY > t + 17)
    T.put(pale, 'th_karstrock', whole(6.2 + .8 * hi - 1.4 * lo + .6 * deep, 2))
    hollow = on & (YY >= t - 4) & (XX < np.interp(YY, (t, t + 7, t + 8, t + 9, t + 10, t + 11, t + 12, t + 16, t + 19, t + 22, t + 25), (19, 18, 16, 18, 18, 16, 18, 17, 14, 8, 0)))
    T.put(hollow, 'th_orangerock', whole(1.9 + .5 * hi - .5 * lo, 2))
    for x0, x1, y in ((26, 28, 7), (26, 28, 11)):                          # the lit edge under each of his hands
        T.put(box(x0, t + y, x1, t + y), 'th_orangerock', 6.0)
    up = on & (YY < roof)
    if art:
        s = np.interp(YY, (0, t - 3), (3.4, 1.8)) + .7 * hi - .6 * lo + 2.2 * (XX > e[:, None] - 2)
    else:
        big = vn(XX / 7.0 + YY / 16.0, YY / 14.0, 1.0, 44)
        s = np.interp(YY + 7 * vn(XX / 9.0, 0 * XX, 1.0, 45) - 3.5, (0, 12, 25, 29), (.6, .8, 1.2, 1.6)) + np.where(big > .58, .3, 0) - np.where(big < .36, .3, 0)
        s = s + .8 * (YY >= roof - 1) * (XX > 27)
    T.put(up, 'th_orangerock', whole(s, 4))
    drips(T, art, roof)
    crown = 61.2 - 2.2 * vn(XX / 1.9, 0 * XX, 1.0, 71)                        # tiny crowns of trees at the foot of the wall
    wood = (YY >= np.round(crown)) & (XX < 21 - .5 * (YY - 60) ** 2)
    T.put(wood, 'th_jungleshade', whole(4.2 + 1.8 * (YY < np.round(crown) + 1) - 1.0 * (vn(XX / 1.5, YY / 1.5, 1.0, 72) > .58), 2))


DRIPS = {True: ((28, 2, 2), (39, 3, 2), (41, 7, 4)), False: ((41, 3, 2), (43, 7, 4), (54, 5, 3), (58, 2, 2))}   # column, length, width at the root


def drips(T, art, roof):
    """Stone drips under the hanging edge, broad at the root and running out to a point, unlike and unevenly grouped; none over his head."""
    for x, n, w in DRIPS[art]:
        y = int(roof[0, x])
        for j in range(-1, n):
            ww = max(1, int(np.ceil(w * (1 - max(j, 0) / n))))
            a = x + (w - ww + 1) // 2
            T.put(box(a, y + j, a + ww - 1, y + j), 'th_orangerock', 2.6)
            if ww > 1:
                T.dot(a + ww - 1, y + j, 'th_karstrock', 2.6)


# ---- the people. s skin, S lit, d shade, e eye, m mouth, c helmet, C lit, k its rim, x hair or skin
def ink(ramp, skin, helm, top, legs, hair=False):
    return dict(s=(ramp, skin), S=(ramp, skin + .7), d=(ramp, skin - 1.0), m=(ramp, skin - .5), M=(ramp, skin - 2.0), e=('th_hair', 0), x=('th_hair', 1.2) if hair else (ramp, skin), c=(helm[0], helm[1]), C=(helm[0], helm[1] + 2.0), k=(helm[0], helm[1] - 1.0),
                t=(top[0], top[1]), T=(top[0], top[1] + 1.0), v=(top[0], top[1] - 1.2), l=(legs[0], legs[1]), H=('th_hornblack', 1.6), b=('th_hornblack', 7.4))


WHO = {'him': ink('th_skindark', 4.6, ('th_awningsky', 3.2), ('th_mangoflesh', 3.0), ('th_denim', 2.4)),
       'her': ink('th_skintan', 5.8, ('th_showergold', 5.0), ('th_cloth_teal', 5.2), ('th_cloth_plum', 3.4), True)}
# heads seen from the left side, facing left; the other way round they are drawn flipped. x: hair below the rim, his is shaved
HEAD = {'look': ['..cccc.', '.cCcccc', 'ccccccc', 'kkkkkkk', '.ssxxx.', '.sessx.', 'Ssssss.', '.mmsss.', '..sss..'],
        'down': ['..cccc.', '.cCcccc', 'ccccccc', 'kkkkkkk', '.ssxxx.', '.ssssx.', 'Ssesss.', '.mmsss.', '..sss..'],
        'up': ['..cccc.', '.cCcccc', 'ccccccc', 'kkkkkkk', '.ssxxx.', '.sessx.', 'Ssssss.', '.MMsss.', '..sss..']}
TORSO = ['...tTT..', '..vttTT.', '..vttTT.', '..vvtTT.', '...bHHH.']


def elbow(a, c, bone, side):
    """The joint between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


BONE, LEG = 2.9, 3.8                                                          # each half of an arm and of a leg, in pixels


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2)) + 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def thin(points):
    """The pixels of a line through the points, one wide, without the corners of its stairs."""
    q = list(dict.fromkeys(c for a, b in zip(points, points[1:]) for c in stroke(a, b)))
    i = 1
    while i < len(q) - 1:
        if abs(q[i - 1][0] - q[i + 1][0]) == 1 == abs(q[i - 1][1] - q[i + 1][1]):
            del q[i]
        i += 1
    return q


def rope(T, points):
    """The light blue climbing rope through the points."""
    for x, y in thin(points):
        T.dot(x, y, 'th_awningsky', 7.0)


def arm(T, who, a, c, bone, side, thumb=(-1, 0), far=False):
    """An arm from shoulder a to hand c: two bones, the elbow found, a sleeve darker than the shirt, a hand of two pixels."""
    C, b = WHO[who], elbow(a, c, bone, side)
    for x, y in stroke(a, b) + stroke(b, c):
        T.dot(x, y, *C['d' if far else 'S'])
    for x, y in stroke(a, b)[:4]:
        T.dot(x, y, C['v'][0], C['v'][1] - .8 * far)
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    for i, j in ((0, 0), thumb):
        T.dot(x + i, y + j, C['s'][0], C['s'][1] + 1.4 * (not far))


def leg(T, who, a, c, side, far=False, bare=False):
    """A leg from hip a to ankle c: thigh two pixels thick, the knee found, shin; bare: the trousers end above a bare ankle."""
    C, b = WHO[who], elbow(a, c, LEG, side)
    up = (C['l'][0], C['l'][1] - .9 * far)
    for x, y in stroke(b, c):
        if bare and y > c[1] - 1.6:
            T.dot(x, y, *C['d' if far else 's'])
        else:
            T.dot(x, y, *up)
            T.dot(x + (1 if who == 'her' else -1), y, *up)
    for x, y in stroke(a, b):
        T.dot(x, y, *up)
        T.dot(*((x - 1, y) if abs(b[1] - a[1]) > abs(b[0] - a[0]) else (x, y + 1)), *up)


# ---- the shoe. p pink, P lit, y strap, k sole. WORN: on the foot, toe to the right; HANG: only on the toes, the heel out; FALL: ever farther down
SHOE = {'p': ('th_awningpink', 4.4), 'P': ('th_awningpink', 6.4), 'y': ('th_showergold', 6.4), 'k': ('th_hornblack', 1.2)}
WORN = ['py..', 'pPpp', 'kkkk']
HANG = ['..pPk', '.pPpk', 'yppk.', '.yk..']
FALL = {3: ['yp..', 'pPpp', 'kkkk'], 4: ['kpy', 'kPp', 'kp.', 'kp.'], 5: ['kkkk', 'ppPp', '..py'], 6: ['.pk', '.pk', 'pPk', 'ypk'], 7: ['ypp', 'kkk'], 8: ['pP', 'kk'], 9: ['Pp'], 10: ['p']}
WAY = {3: 0.0, 4: .10, 5: .26, 6: .45, 7: .63, 8: .79, 9: .91, 10: 1.0}       # how far down the way it is
LAND = (56, 60)


def way(art, u):
    """The place at the part u of the long way down, from under his foot to the sand: also the way of the hauling line."""
    a = (HIM + 11, TOP[art] + 20)
    return a[0] + (LAND[0] - a[0]) * u ** 1.25, a[1] + (LAND[1] - a[1]) * u


def shoe(T, p, art):
    """The shoe in the air: falling in poses 3 to 10, coming up on the line in poses 20 to 27."""
    if p in FALL:
        rows, u = FALL[p], WAY[p]
    elif 20 <= p <= 27:
        u = (.93, .82, .69, .55, .41, .27, .13, 0)[p - 20]
        rows = FALL[10] if u > .9 else FALL[9] if u > .7 else FALL[8] if u > .5 else FALL[7] if u > .35 else HANG
    else:
        return
    x, y = way(art, u)
    T.sprite(rows, round(x) - len(rows[0]) // 2, round(y) + len(rows) // 2, SHOE)
    if p == 10:
        for i, j, q in ((-2, 0, 5.4), (2, -1, 7.8), (3, -2, 7.4)):
            T.dot(x + i, y + j, 'th_yardnoon', q)


def line(T, p, art, hand):
    """The thin hauling line from his hand down: let out in poses 15 to 18, hauled in again with the shoe."""
    if not 15 <= p <= 27:
        return
    u = {15: .2, 16: .5, 17: .8}.get(p, 1.0) if p < 20 else (.93, .82, .69, .55, .41, .27, .13, 0)[p - 20]
    a, b = hand, way(art, u)
    q = [(a[0] + (b[0] - a[0]) * (i / 12) ** 1.35, a[1] + (b[1] - a[1]) * i / 12) for i in range(13)]
    sand = (T.name == T.index('th_yardnoon')) & (YY > 44)
    for x, y in thin(q)[:-1]:                                                 # the last pixel is the shoe's
        T.dot(x, y, 'th_yardnoon', 5.0 if 0 <= y < N and 0 <= x < N and sand[y, x] else 8.0)


def him(T, p, art):
    t, x = TOP[art], HIM
    rope(T, ((x + 3, t + 12), (x + 1, t + 13), (x - 2, t + 14), (x - 4, t + 13), (24, t + 10), (24, t + 2)))
    leg(T, 'him', (x + 5, t + 13), (x - 1, t + 15), 1, True, True)
    T.sprite([w[::-1] for w in WORN], x - 3, t + 16, {**SHOE, 'p': ('th_awningpink', 3.6), 'P': ('th_awningpink', 4.8)})
    arm(T, 'him', (x + 3, t + 8), (x - 1.7, t + 6.2), BONE, -1, far=True)
    T.sprite(TORSO, x, t + 11, WHO['him'])
    T.put(box(x + 3, t + 12, x + 6, t + 12), 'th_denim', 1.6)
    T.dot(x + 3, t + 12, 'th_awningsky', 7.0)
    head = at_pose({0: 'look', 3: 'down', 11: 'look', 15: 'down', 28: 'down', 30: 'look'}, p)
    rows = HEAD[head]
    T.sprite(rows[:4] + rows[5:], x + 1, t + 6, WHO['him'], head == 'down')
    if p < 15 or p > 27:
        T.sprite(['cc', 'dc', 'cd'], x + 7, t + 12, dict(c=('th_raftwood', 7.6), d=('th_raftwood', 6.4)))
    # the leg on the side of the air
    fx, fy = foot = (x + 9, t + 17 - 2 * (p in (28, 29)))
    leg(T, 'him', (x + 6, t + 12), foot, -1, False, True)
    if p < 28 or p >= 30:
        toe = p in (11, 13, 15)
        for i, j in ((0, 1), (1, 1), (1, 0), (2, toe)):                       # heel, ball, instep, toes
            T.dot(fx + i, fy + j, 'th_skindark', 5.4)
    if p < 3 or p >= 30:
        T.sprite(HANG, fx + 1, fy + 4 + (p % 2), SHOE)
    hand = (x - 1.6, t + 10.2)
    if 15 <= p <= 27:
        hand = (x + 9.8, t + (10, 7)[p % 2])
    elif p in (28, 29):
        hand = (x + 9, t + 11.9)
    line(T, p, art, hand)
    if p in (28, 29):
        T.sprite(WORN, fx - 1, fy + 1 + (p == 28), SHOE)
    rest = hand[0] < x
    arm(T, 'him', (x + 5 - 2 * rest, t + 8 + rest), hand, BONE, -1 if rest else 1, thumb=(-1, 0) if rest else (0, 1 if p in (28, 29) else -1))


def her(T, p, art):
    t, x = TOP[art] + 1, HER
    C = WHO['her']
    leg(T, 'her', (x + 1, t + 13), (x + 8, t + 13.5), -1, True)
    T.sprite(['ll.', 'kkk'], x + 7, t + 15, dict(l=('th_awninglime', 3.0), k=SHOE['k']))
    arm(T, 'her', (x + 3, t + 8), (x + 8, t + 6.2), BONE, 1, far=True)
    T.sprite(TORSO, x - 1, t + 11, C, True)
    head = at_pose({0: 'look', 4: 'down', 11: 'up', 12: 'look', 13: 'up', 14: 'look', 15: 'down', 29: 'look'}, p)
    T.sprite(HEAD[head], x - 1, t + 6, C, True)
    for i, j in ((-1, 2), (-2, 3), (-2, 4), (-2 - (p % 8 < 4), 5)):
        T.dot(x + i, t + j, *C['x'])
    leg(T, 'her', (x + 1, t + 12), (x + 6, t + 17), -1)
    T.sprite(['lL.', 'kkkk'], x + 5, t + 18, dict(l=('th_awninglime', 4.6), L=('th_awninglime', 6.0), k=SHOE['k']))
    rope(T, ((x + 5, t + 12), (x + 6, t + 14), (x + 8, t + 16), (x + 10, t + 16), (x + 12, t + 14), (x + 13, t + 10), (23, t + 9)))
    arm(T, 'her', (x + 3, t + 8.4), (x + 8, t + 9.2), BONE, 1)


# ---- far below. b hull, w its lit side and the bow, c canopy, p its posts
BOATS = ((49, 51, ('th_parasolviolet', 3.6), ['.............w',
                                              '....ccccc...w.',
                                              '....p...p..ww.',
                                              'wwwwwwwwwwww..',
                                              '.bbbbbbbbbb...']),
         (28, 59, ('th_mangoflesh', 3.4), ['............w',
                                           '.....ccc...w.',
                                           '..ccc..p..ww.',
                                           '..p..wwwwww..',
                                           'wwwwwwbbbbb..',
                                           '.bbbbb.......']))


def boats(T):
    for x, y, c, rows in BOATS:
        T.sprite(rows, x, y, dict(b=('th_raftwood', 3.0), w=('th_raftwood', 5.4), p=('th_raftwood', 3.0), c=c))
        for i, j in ((-1, 1), (-2, 1), (-3, 0), (-4, 0)):                     # the long shaft, flat into the water
            T.dot(x + i, y - j, 'th_raftwood', 2.6)


GLINTS = ((46, 24, 4, 0), (57, 30, 3, 9), (35, 37, 4, 18), (50, 41, 3, 5), (60, 38, 3, 24), (30, 47, 3, 13), (42, 50, 3, 27), (55, 45, 4, 20))


def water(T, p, art):
    """The sea's slow life: a small wash that runs up the sand and back every eight poses, and a few level glints that brighten and fade."""
    d, sea = shore(), T.index('th_greenbay')
    up = (p + np.floor(XX / 9)) % 8 < 4
    T.put((T.name == T.index('th_yardnoon')) & (d == 0) & up, 'th_greenbay', 8.6)
    T.step[(T.name == sea) & (d == -1) & up] = 7.6
    for x, y, n, start in GLINTS:
        age = (p - start) % BEATS
        if y > TOP[art] + 6 and age < 6:
            on = box(x, y, x + n - 1, y) & (T.name == sea)
            T.step[on] = np.minimum(8, T.step + (.5, 1.0, 1.5, 1.5, 1.0, .5)[age])[on]


def boatman(T, p):
    """Two or three pixels of a person on the sand: walks over to the shoe, looks up, ties it to the line, waves and goes back to the boat."""
    x = at_pose({0: 61, 11: 60, 12: 59, 13: 58, 14: 57, 23: 58, 25: 59, 27: 60, 29: 61}, p)
    T.dot(x, 60, 'th_denim', 3.0)
    T.dot(x, 59, 'th_cloth_teal', 3.4)
    T.dot(x, 58, 'th_skinbrown', 4.0)
    if p in (15, 17, 20, 22):
        T.dot(x + 1, 57, 'th_skinbrown', 4.6)
    if 11 <= p < 20:
        T.dot(*(LAND if p < 14 else (56, 59)), 'th_awningpink', 4.6)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sea(T, art)
        rock(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    T = still(art).copy()
    water(T, p, art)
    boats(T)
    her(T, p, art)
    him(T, p, art)
    T.put(box(24, TOP[art] + 1, 25, TOP[art] + 2), 'th_hornblack', 8.0)       # the bolt
    boatman(T, p)
    shoe(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'over the bay')


if __name__ == '__main__':
    walls = {'the overhang': [(y, pk.shade('th_orangerock', s)) for y, s in ((0, .6), (12, .8), (27, 1.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
