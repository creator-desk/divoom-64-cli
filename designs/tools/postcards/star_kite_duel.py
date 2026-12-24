"""star-kite-duel: a kite duel over a dry field in Thailand, late in the afternoon; four people haul on the line of a huge paper star, one child flies a tiny pink diamond with two fingers, the crowd leans with them, and the small one wins; in the Thailand series, held for 10 April 2029, on a 64x64 LED panel.

The picture. A sky that is deep blue at the top and pales to gold above the field. In it a big taut star of white paper with five slender points, a spine and two bent spars of bamboo showing through it, and a few short indigo tassels at uneven places along its edge; beside it a hot pink diamond a third as wide, with a long tail that whips behind it. Below, dry stubble in low sun. At the left four people lean back as one on one straight indigo rope, which is also the star's line, in saffron, berry, peach and melon shirts; at the right one child with a black bob, white shirt and blue shorts holds a thin lilac line in one hand and a small teal reel in the other. A low row of crowd in two groups stands far off before hazy trees and a few palms.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The star swings to the right after the diamond, and the four are pulled a step one after the other. The diamond hops over the star to the left; the star tips after it; the crowd leans right, then left. The diamond dips under the star and comes up on the right again, and now its line lies round the big line. The child gives one small tug: the big line is drawn aside, the star tilts and sails down like a tired leaf, on the child's side of the field. The four sit down one after another and laugh, the crowd throws up its arms, the diamond flies a round of its own, which also takes its line off the other.

How the loop closes. The four get up in the order in which they sat down and walk backwards into their places; the pull and the wind lift the star from the ground, and in seven poses it is back where it hung. The diamond has waited for it at the right, its tail wagging. Nothing is swapped or left out of sight.

The face. The clock and the date stand on the deep blue part of the same sky, with the light text pair. The whole fight takes place below row 27: the star is 17 px across there and 22 on the art version, the diamond 7 px on both. Ground, people and crowd stand on the same pixels in both versions; the art has the pale part of the sky begin higher.

Facts, each from a page that was read. Wikipedia on Thai kites: the chula is a five-pointed star on five sticks of bamboo, covered with mulberry paper; the pakpao is a rhombus of thin paper on bamboo with a long cloth tail; the winner is the side that drags the other kite down into its own area; games are flown in the afternoons of March and April, when the warm southern winds are at their best. The kite maker's page of Lion Brand: a standard chula is 254 cm tall and about 193 cm wide, a pakpao about 88 cm by 75; 20 people in a chula team, 4 in a pakpao team; the pakpao catches the chula with loops of its line, so that it loses its balance and falls. The competition page of Planetkite: the winner is the team that grounds the kites in its own part of the field. Fah Thai magazine: a pakpao can be flown by one person alone.

Sizes. An adult is 17 px upright for 1.65 m, so about 10 px to the metre; the child is 14 px, 1.36 m. At that scale the star would be 26 px tall and 20 wide and the diamond 9 by 8. On the art version the star is 22 px tall and wide and the diamond 7 by 7, a little further off than the people; on the face the star is 17 by 17. It comes down a little farther off than it flies, 17 px wide on the ground, and lies there seen at a slant. The crowd is 5 to 6 px for a standing adult, a third of the near scale.

Where it departs from them. The lines of real kites are far longer than the picture is high. The team is four instead of twenty, and the pakpao has one child instead of four adults. The hooks on the big line, the loop on the small one and the rope across the field are left out. A real star is not righted by its line alone from flat on the ground: somebody lifts its head. Colours of kites and clothes are our own, and nobody here is a real person or team.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'star-kite-duel'
FRAMES, SPEED = 48, 200
META = {"title": "The Star and the Diamond", "category": "creative",
        "description": "Late afternoon in the kite season in Thailand. Four people haul on the line of a huge paper star, and it chases a small pink diamond with a long tail that one child flies with two fingers. The crowd leans left and right with them. The diamond hops over the star, dips under it and is round its line: one small tug, and the big one sails down like a tired leaf. The team sits down laughing, then walks the star up again. "
                       "#thailand #kites #windy #summer #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')


pk.register_ramps({
    # ---- new in this series
    'th_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'th_awningsky': pk.make_ramp(['#143A68', '#1E6C9C', '#3AA4CC', '#84D0DE', '#C6ECE6', '#F4FEF6']),
    'th_dryfield': pk.make_ramp(['#3E2C32', '#74563E', '#AE8850', '#D8B870', '#F2DDA4', '#FFF8DC']),
    'th_parasolred': pk.make_ramp(['#4A1428', '#922434', '#D64A3E', '#F6845E', '#FFC09A', '#FFF0DC']),
    'th_skinfair': pk.make_ramp(['#38202E', '#744A3C', '#B47C54', '#E0AE7C', '#F8D6AC', '#FFF2DC']),
    'th_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    'th_skindark': pk.make_ramp(['#1A0E1C', '#3C2026', '#66402E', '#946442', '#C49870', '#F2D6B2']),
    'th_duelsky': pk.make_ramp(['#18366C', '#2A5A98', '#6CA6BC', '#D8C69A', '#F0CC86', '#FFF0C8']),
    'th_starpaper': pk.make_ramp(['#6E6070', '#A6968E', '#D2BFA8', '#EEE4D2', '#FAF4E6', '#FFFEFA']),
    'th_starrim': pk.make_ramp(['#3C2A5C', '#66489A', '#9474BE', '#BCA0D8', '#DECCEA', '#FBF6FC']),
    'th_pinkkite': pk.make_ramp(['#5C1038', '#A81C5C', '#E83678', '#FF7898', '#FFBCC0', '#FFF0EA']),
    'th_farpalms': pk.make_ramp(['#2C5460', '#4C7A72', '#7A9C7C', '#A8B88A', '#D4CE9C', '#F4E8BC']),
    'th_shirtmelon': pk.make_ramp(['#4C1428', '#94283C', '#D44C4C', '#F28472', '#FCC0A4', '#FFF0E0']),
    'th_shirtsaffron': pk.make_ramp(['#5A2E1C', '#A45C18', '#E89A1C', '#FCC648', '#FFE698', '#FFF8DC']),
    'th_shirtberry': pk.make_ramp(['#34102E', '#6A1E4C', '#A4386C', '#D06E94', '#F0B0BE', '#FFEEEA']),
    'th_shirtpeach': pk.make_ramp(['#6A2E3C', '#B0606A', '#E8949A', '#FCC0B8', '#FFE0D2', '#FFF6EC']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'th_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'th_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'th_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('th_duelsky',)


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


# ---- the plan. Ground, people and crowd stand on the same pixels in both versions; the art has more sky and a larger star
HORIZON = 43                                                                  # the last row of the sky


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


SKY = {False: ((0, 16, 25, 29, 34, 39, 43), (.3, .6, .9, 2.8, 5.0, 6.8, 7.8)), True: ((0, 9, 14, 19, 25, 34, 43), (.2, 1.0, 2.2, 4.0, 5.1, 5.8, 6.6))}


def sky(T, art):
    T.put(YY >= 0, 'th_duelsky', whole(np.interp(YY, *SKY[art]), 4))
    if art:                                                                   # one soft cloud, away from the kites' path
        puff = np.zeros((N, N))
        for x, y, a, b in ((3, 6, 6, 3.1), (10, 7.5, 5, 2.4), (6, 8.5, 9, 1.8)):
            puff = np.maximum(puff, 1.3 - ((XX - x) / a) ** 2 - ((YY - y) / b) ** 2)
        T.put((puff > .3) & (YY < 10), 'th_duelsky', 4.4)
        T.put((puff > .7) & (YY < 9), 'th_starpaper', 6.4)


PALM = [['.ff.ff..', 'f..ft.f.', '...t....', '...t....', '...t....'], ['.fff.f.', 'f..tf.f', '...t...', '...t...']]


def land(T):
    """A far line of trees and a few palms in the haze, then the dry field, lighter where the stubble catches the sun."""
    top = 41.4 - 1.6 * (vn(XX / 6.0, 0 * XX, 1.0, 11) > .5) - 1.0 * (vn(XX / 2.7, 0 * XX, 1.0, 12) > .62)
    T.put((YY >= top) & (YY <= HORIZON), 'th_farpalms', 5.0)
    for x, foot, k in ((3, 40, 0), (12, 41, 1), (51, 41, 1), (57, 40, 0)):
        T.sprite(PALM[k], x, foot, dict(f=('th_farpalms', 4.0), t=('th_farpalms', 4.6)), x > 30)
    d = YY - HORIZON
    s = np.interp(d, (1, 6, 14, 20), (5.7, 5.3, 4.9, 4.3))
    s = s + .5 * (vn(XX / 7.0, YY / 1.3, 1.0, 21) > .62) - .6 * (vn(XX / 5.0, YY / 1.1, 1.0, 22) > .7) * (d > 3)
    T.put(d >= 1, 'th_dryfield', whole(s, 2))


# ---- the crowd: h hair, s skin, w clothes
CROWD = ((0, 0, 'plum', 1), (4, 1, 'teal', 0), (8, 0, 'white', 2), (12, 1, 'rust', 0), (16, 0, 'teal', 1), (20, 0, 'white', 0), (24, 1, 'plum', 2), (28, 0, 'rust', 0),
         (41, 0, 'teal', 1), (45, 1, 'white', 0), (49, 0, 'plum', 2), (53, 0, 'rust', 0), (57, 1, 'white', 1), (61, 0, 'teal', 0))
WEAR = {'plum': ('th_cloth_plum', 4.4), 'teal': ('th_cloth_teal', 4.4), 'white': ('th_cloth_white', 6.0), 'rust': ('th_parasolred', 4.0)}
LEAN = {0: 0, 1: 1, 8: 0, 11: -1, 12: 0, 13: 1, 16: 0}
CHEER = {0: 0, 21: 1, 27: 0}


def crowd(T, p):
    for i, (x, low, wear, tone) in enumerate(CROWD):
        q = (p - (x < 36)) % BEATS                                            # the left group a pose behind the right one
        lean, y = at_pose(LEAN, q), 40 + low
        c = WEAR[wear]
        T.put(box(x, y + 3, x + 3, 44), *c)
        T.put(box(x + i % 2, y + 2, x + 2 + i % 2, y + 2), *c)
        T.put(box(x + 3, y + 3, x + 3, 44), c[0], c[1] - 1)
        T.put(box(x + 1 + lean, y, x + 2 + lean, y), 'th_hair', (.8, 1.6, 1.0)[tone])
        T.put(box(x + 1 + lean, y + 1, x + 2 + lean, y + 1), 'th_skinbrown', (5.2, 4.2, 6.0)[tone])
        if at_pose(CHEER, (p - i % 3) % BEATS):
            for q in ((0,), (0, 3), (3,), (0, 3))[i % 4]:
                T.put(box(x + q, y - 1, x + q, y), 'th_skinbrown', 5.8)
                T.dot(x + q, y + 1, *c)


# ---- the people. Arms are lighter or darker than the face where its tone is that of the field. h hair, s skin, f a fist, g its lower edge, a A the near and far forearm, u U the near and far upper arm, e eye, d shut eye, n nose, m M mouth, w shirt, W lit, v shade, r trousers, R lit, b shoes
def ink(ramp, skin, cloth, tone, legs, dark, hair=.8, arm=.6, sleeve=None):
    """The tones of one person. arm: how much darker than the face the bare forearms and fists are; sleeve: long sleeves instead, the near one this much lighter than the shirt."""
    if sleeve is None:
        arms = dict(f=(ramp, skin - arm), g=(ramp, skin - arm), a=(ramp, skin - arm), A=(ramp, skin - arm - .3), u=(cloth, tone + 1.3), U=(cloth, tone - 1.5))
    else:
        arms = dict(f=(ramp, skin - arm), g=(ramp, skin - 1.9), a=(cloth, tone + sleeve), A=(cloth, tone - 1.5), u=(cloth, tone + sleeve), U=(cloth, tone - 1.5))
    return dict(arms, s=(ramp, skin), n=(ramp, skin), m=(ramp, skin - .7), M=(ramp, skin - 1.0), e=('th_hair', 0), h=('th_hair', hair), w=(cloth, tone), W=(cloth, tone + 1.3), v=(cloth, tone - 1.5),
                r=(legs, dark), R=(legs, dark + .9), b=('th_raftwood', .8), d=(ramp, skin - 1.9))


WHO = [ink('th_skinbrown', 4.8, 'th_shirtsaffron', 5.0, 'th_denim', 1.8), ink('th_skinfair', 5.8, 'th_shirtberry', 3.6, 'th_raftwood', 2.4, .5, 0, 1.3),
       ink('th_skindark', 4.8, 'th_shirtpeach', 6.0, 'th_denim', 1.2, .4), ink('th_skintan', 5.4, 'th_shirtmelon', 4.4, 'th_raftwood', 1.8, 1.6, .9, -1.0),
       ink('th_skinbrown', 5.4, 'th_cloth_white', 8.4, 'th_awningsky', 2.4, .5)]
CHILD = 4
HEADS = [['.hhh..', 'hhhhh.', 'hhsss.', 'hsses.', 'hssssn', '.smms.', '.ssss.'],       # one per person of the team, the child last
         ['.hhhh.', 'hhhhh.', 'hhhss.', 'hhses.', 'hhsssn', 'hsmms.', '.ssss.'],
         ['.hhh..', 'hhhhh.', 'hssss.', 'hsses.', 'hssssn', '.smms.', '.ssss.'],
         ['.hhhh.', 'hhhhhh', 'hhhss.', 'hhses.', 'hssssn', '.smms.', '.ssss.'],
         ['.hhhh.', 'hhhhh.', 'hhhss.', 'hhses.', 'hhsssn', 'hhmms.', '.ssss.']]


def laugh(rows):
    """The same head laughing: the eye is shut in a short line, the mouth is open a row lower."""
    k = next(j for j, w in enumerate(rows) if 'mm' in w)
    out = [w.replace('se', 'dd').replace('he', 'hd').replace('mm', 'ss') for w in rows]
    out[k + 1] = out[k + 1][:2] + 'MM' + out[k + 1][4:]
    return out


TRUNK = ['wwwW.', 'vwwwW', 'vwwwW', 'vwwwW', 'vwww.']
HAUL = ['.rrrR...', '.rrrRR..', '.rr..RR.', '.rr...RR', '.bbb..bbb']
STEP = ['.rrrR...', '.rrrR...', '.rrrRR..', '..rr.RR.', '..bbbbbb.']
LOW = ['.rrrRRR..', 'rrr...RR.', 'bbb...bbb']
SEAT = ['.....RR..', 'rrrrRRRR.', 'rrrr..RRb', '.rr....bb']
BONE, SMALL = 2.75, 2.25                                                      # upper arm and forearm, in pixels: the four of the team, the child


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))) or 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def arm(T, who, a, c, bone, side, far=False):
    """An arm from shoulder a to hand c: an upper arm, a forearm, a fist of one pixel at its end; the sleeve is short or runs to the wrist."""
    C, b = WHO[who], elbow(a, c, bone, side)
    for x, y in stroke(b, c):
        T.dot(x, y, *C['A' if far else 'a'])
    for x, y in stroke(a, b)[:-1]:
        T.dot(x, y, *C['U' if far else 'u'])


CORD, THREAD = ('th_starrim', 1.4), ('th_starrim', 5.4)                       # the team's rope, and the child's thin line: each one tone, seen against sky and field alike
FOOT = (62, 61, 62, 61)
# what the leader does; each of the others does it a pose after the one before
DOES = {0: 'haul', 3: 'step', 7: 'haul', 14: 'step', 18: 'seat', 23: 'low', 27: 'haul'}


def team_pose(i, p):
    """What person i of the team does at pose p, and the column of the hips."""
    how = at_pose(DOES, (p - (3 - i)) % BEATS)
    return how, 3 + 9 * i - (i == 3) + (how in ('step', 'seat'))


REACH = 4.4                                                                   # how far the front fist is ahead of the hips; the back fist is a pixel behind it


def rope(p):
    """The rope as one straight line through all eight fists: its row at a column. Its two ends stand as high as the leader and the last of the four hold it."""
    ends = []
    for i in (0, 3):
        how, x = team_pose(i, p)
        ends.append((x + REACH, {'haul': 55, 'step': 55, 'low': 56, 'seat': 57}[how]))
    (a, u), (b, w) = ends
    return lambda x: u + (w - u) * max(0, x - a) / (b - a)


def grip(i, p):
    """Where the two hands of person i hold the rope: the back one, the front one."""
    x, y = team_pose(i, p)[1] + REACH, rope(p)
    return (x - 1, y(x - 1)), (x, y(x))


def puller(T, i, p):
    how, x = team_pose(i, p)
    foot, C = FOOT[i], WHO[i]
    legs, lean = {'haul': (HAUL, 3), 'step': (STEP, 2), 'low': (LOW, 2), 'seat': (SEAT, 1)}[how]
    n = len(legs)
    waist = foot - n if how != 'seat' else foot - 2
    top = waist - 4                                                           # the row of the shoulders
    back, front = grip(i, p)
    at = lambda j: x - int(round(lean * (4 - j) / 4))
    left = at(0) - (how == 'seat')                                            # both shoulders in profile, as far back as a nearly straight arm wants
    a, b = ((min(max(h[0] - min(4.8, np.sqrt(27 - (h[1] - top - 1.2) ** 2)), left + .3), left + 3.2), top + 1.2) for h in (back, front))
    arm(T, i, b, front, BONE, 1, far=True)
    T.sprite(legs, x - 1, foot, C)
    for j, row in enumerate(TRUNK):
        T.sprite([row], at(j) - (0 if how != 'seat' else 1), top + j, C)
    T.sprite(laugh(HEADS[i]) if how == 'seat' else HEADS[i], at(0) - (how == 'seat'), top - 1, C)
    if i == 1:                                                                # a black plait down the back
        for w in range(3):
            T.dot(at(0) - (how == 'seat') + (w > 0), top - 1 + w, *C['h'])
    return a, back


def team(T, p):
    """The four, from the last to the leader: the rope runs along the far side of the bodies and shows in every gap, where the fists close round it."""
    y = rope(p)
    for x in range(int(round(grip(3, p)[1][0]))):
        T.dot(x, y(x), *CORD)
    for i, (a, c) in enumerate([puller(T, i, p) for i in range(4)]):
        arm(T, i, a, c, BONE, 1)
        for x, y in grip(i, p):                                               # the knuckles, over the rope
            T.dot(x, y, *WHO[i]['f' if (x, y) == c else 'g'])
            T.dot(x, round(y) - 1, *WHO[i]['f'])


def child(T, p):
    foot, x, C = 61, 56, WHO[CHILD]
    T.sprite(['.rRRr..', '.rRRr..', '.s..s..', '.bb.bb.'], x + 1, foot, C, True)
    a = (x + 3.2, foot - 6.0)
    hand = child_hand(p)
    arm(T, CHILD, a, hand, SMALL, -1, far=True)
    T.dot(hand[0], hand[1] - 1, *C['f'])
    T.sprite(['.www.', 'Wwwv.', 'Wwwwv'], x + 1, foot - 4, C)
    T.sprite(laugh(HEADS[CHILD]) if 18 <= p < 26 else HEADS[CHILD], x + 1, foot - 7, C, True)
    T.sprite(['tt', 'TT'], x + 1, foot - 4, dict(t=('th_cloth_teal', 5.0), T=('th_cloth_teal', 2.6)))
    arm(T, CHILD, (x + 4.8, foot - 5.8), (x + 3, foot - 4.4), SMALL, -1)


def child_hand(p):
    return (54.8, 54.8) if p in (15, 16) else (54.9, 54.0)


# ---- the kites
FACE = dict(S=((0, 37, 37, 14), (1, 37, 37, 14), (3, 39, 37, 14), (4, 40, 37, 14), (6, 40, 37, 14), (7, 40, 37, 7), (8, 39, 37, 0), (9, 39, 37, -7), (10, 38, 37, -14), (12, 37, 37, -7), (13, 38, 37, 0), (14, 38, 37, 7),
               (15, 38, 37, 14), (16, 39, 38, 26), (17, 41, 41, 14), (18, 42, 44, 7), (19, 43, 47, 0), (20, 43, 50, -7), (21, 43, 53, -4), (22, 44, 55, 0), (24, 44, 55, 0), (25, 44, 53, 7), (26, 44, 50, 7), (27, 43, 47, 14), (28, 42, 43, 14),
               (30, 38, 39, 14), (31, 37, 38, 14)),
            D=((0, 50, 33), (1, 50, 32), (2, 51, 33), (3, 50, 32), (4, 47, 32), (5, 40, 32), (6, 32, 32), (7, 25, 33), (8, 19, 34), (9, 17, 35), (10, 20, 37), (11, 28, 39), (12, 38, 42), (13, 46, 41), (14, 50, 36), (15, 50, 33),
               (17, 50, 32), (18, 50, 32), (19, 49, 32), (20, 48, 32), (21, 47, 32), (22, 39, 32), (23, 32, 36), (24, 37, 40), (25, 46, 37), (26, 49, 34), (27, 50, 33), (31, 50, 33)))
ART = dict(S=((0, 37, 25, 14), (1, 37, 25, 14), (3, 39, 25, 14), (4, 40, 25, 14), (6, 40, 25, 14), (7, 40, 25, 7), (8, 39, 25, 0), (9, 39, 25, -7), (10, 38, 25, -14), (12, 37, 25, -7), (13, 38, 25, 0), (14, 38, 25, 7),
              (15, 38, 25, 14), (16, 38, 27, 26), (17, 38, 31, 18), (18, 39, 36, 7), (19, 40, 41, 0), (20, 42, 46, -7), (21, 43, 49, -4), (22, 44, 55, 0), (24, 44, 55, 0), (25, 44, 52, 7), (26, 43, 48, 10), (28, 41, 40, 14), (31, 37, 28, 14)),
           D=((0, 52, 13), (1, 52, 11), (2, 53, 12), (3, 51, 8), (4, 46, 5), (5, 38, 5), (6, 29, 7), (7, 21, 11), (8, 16, 17), (9, 14, 24), (10, 19, 32), (11, 28, 38), (12, 38, 40), (13, 47, 34), (14, 52, 25), (15, 52, 18),
              (17, 52, 13), (18, 52, 12), (19, 51, 11), (20, 50, 10), (21, 50, 10), (22, 42, 8), (23, 31, 13), (24, 36, 21), (25, 47, 20), (26, 50, 17), (27, 52, 14), (31, 52, 14)))


def along(table, p):
    """A place read off a table of (pose, values...) at pose p, which may lie between two poses or before the loop's start."""
    p = p % BEATS
    t = list(table) + [(BEATS,) + tuple(table[0][1:])]
    return [float(np.interp(p, [r[0] for r in t], [r[k] for r in t])) for k in range(1, len(t[0]))]


SIZE = {True: ((0, 11.2, 1, 1), (16, 11.2, 1, 1), (17, 10.9, .96, 1), (18, 10.5, .92, 1), (19, 10.1, .9, 1), (20, 9.6, .86, .95), (21, 9.4, .92, .8), (22, 9.2, .95, .62), (24, 9.2, .95, .62), (25, 9.4, .92, .85), (26, 10, .9, 1), (28, 10.7, .96, 1), (30, 11.2, 1, 1), (31, 11.2, 1, 1)),
        False: ((0, 8.4, 1, 1), (18, 8.4, 1, 1), (19, 8.4, .95, 1), (20, 8.6, .86, .95), (21, 9, .92, .8), (22, 9.2, .95, .62), (24, 9.2, .95, .62), (25, 9, .92, .85), (26, 8.7, .92, 1), (28, 8.4, 1, 1), (31, 8.4, 1, 1))}
INNER = .45                                                                   # how far the corners between the points are from the middle


class Star:
    """The big kite at pose p: its middle, its tilt, its size, and how far it is turned aside (yaw) and laid back (flat). It comes down a little farther off than it flies."""

    def __init__(self, p, art):
        x, y, self.tilt = along((ART if art else FACE)['S'], p)
        self.x, self.y = round(x), round(y)
        self.R, self.yaw, self.flat = along(SIZE[art], p)

    def at(self, r, deg):
        """A place on the kite, r of its size from the middle, deg round from the top point."""
        a = np.radians(deg + self.tilt)
        return self.x + r * self.R * np.sin(a) * self.yaw, self.y - r * self.R * np.cos(a) * self.flat

    def paper(self):
        """The pixels of the paper: five slender points with straight edges and clear corners."""
        S, cover, h, R = 8, np.zeros((N, N)), np.radians(36), self.R + 1.4
        r = INNER * self.R
        for u in (np.arange(S) + .5) / S - .5:
            for v in (np.arange(S) + .5) / S - .5:
                dx, dy = (XX - self.x + u) / self.yaw, (YY - self.y + v) / self.flat
                t = np.radians(np.abs((np.degrees(np.arctan2(dx, -dy)) - self.tilt + 36) % 72 - 36))
                q = np.hypot(dx, dy)
                cover += (q * np.sin(t) * (R - r * np.cos(h)) <= (R - q * np.cos(t)) * r * np.sin(h)) & (q * np.cos(t) <= self.R)
        on = cover >= S * S * .5
        for k in range(5):                                                    # each point runs out into one pixel
            for i, j in stroke(self.at(.6, 72 * k), self.at(1, 72 * k)):
                on[j, i] = True
        return on


# uneven places along the edges: the point (0 the top one, then clockwise), its side, how far out from the corner
TASSELS = ((0, -1, .3), (0, 1, .5), (1, -1, .42), (1, 1, .2), (2, -1, .55), (2, 1, .35), (3, 1, .5), (3, -1, .22), (4, -1, .5), (4, 1, .3))


def star(T, p, art):
    """The star: taut pale paper on a frame of thin bamboo, a spine and two bent spars, with short dark tassels at uneven places along its edge."""
    K = Star(p, art)
    on = K.paper()
    c, s = np.cos(np.radians(K.tilt)), np.sin(np.radians(K.tilt))
    side = ((XX - K.x) / K.yaw * c + (YY - K.y) / K.flat * s) / K.R           # across the kite: the sun comes from the left
    T.put(on, 'th_starpaper', whole(7.4 - 1.0 * (side > .1), 2))
    for q in np.linspace(-.8, INNER * .9, 40):                                # the spine
        T.dot(*K.at(abs(q), 0 if q < 0 else 180), 'th_starpaper', 4.8)
    for m in (-1, 1):                                                         # a spar on either side, bent, from the upper point to the lower one
        a, b, d = K.at(.8, 72 * m), K.at(.3, 108 * m), K.at(.8, 144 * m)
        for i in np.linspace(0, 1, 40):
            u, w = ((1 - i) ** 2 * a[j] + 2 * i * (1 - i) * b[j] + i * i * d[j] for j in (0, 1))
            if on[int(round(w)), int(round(u))]:
                T.dot(u, w, 'th_starpaper', 5.0)
    rim = on & ~(shifted(on, 1, 0) & shifted(on, -1, 0) & shifted(on, 0, 1) & shifted(on, 0, -1))
    ys, xs = np.nonzero(rim)
    for k, m, out in TASSELS:
        a, b = K.at(1, 72 * k), K.at(INNER, 72 * k + 36 * m)
        u, w = b[0] + (a[0] - b[0]) * out, b[1] + (a[1] - b[1]) * out
        i = int(np.argmin((xs - u) ** 2 + (ys - w) ** 2))
        T.dot(xs[i], ys[i], *CORD)


def knot(p, art):
    """Where the big line is tied: in the corner between the two lower points."""
    return Star(p, art).at(INNER * .9, 180)


DIAMOND = {0: ['...a...', '..aAb..', '.aAAbb.', 'aAAAsbb', '.aAsbb.', '..Asb..', '...b...'],
           1: ['....a..', '..aAAb.', '.aAAsbb', 'aAAAsbb', '.aAsbb.', '..Asb..', '..b....'],
           -1: ['..a....', '.aAAb..', 'aAAsbb.', 'aAAAsbb', '.aAAsb.', '..asb..', '....b..']}


_TAILS = {}


def tails(art):
    """The tail at every pose: a chain of links of one pixel that is drawn along behind the kite, sinks a little and is blown a little; two rounds of the loop, so that it closes."""
    if art not in _TAILS:
        D, n, sub = (ART if art else FACE)['D'], 22 if art else 15, 8
        x, y = along(D, 0)
        chain, out = [(x, y + 3 + j) for j in range(n + 1)], {}
        for k in range(2 * BEATS * sub + 1):
            x, y = along(D, k / sub)
            chain[0] = (x, y + 3)
            for j in range(1, n + 1):
                (a, b), (u, w) = chain[j - 1], chain[j]
                u, w = u + .12, w + .4
                d = float(np.hypot(u - a, w - b)) or 1
                chain[j] = (a + (u - a) / d, b + (w - b) / d)
            if k % sub == 0:
                out[k // sub % BEATS] = list(chain)
        _TAILS[art] = out
    return _TAILS[art]


def small(T, p, art):
    """The diamond and its long tail, drawn along behind it."""
    D = (ART if art else FACE)['D']
    x, y = (round(v) for v in along(D, p))
    vx = along(D, p + .5)[0] - along(D, p - .5)[0]
    k = 0 if abs(vx) < 1.5 else 1 if vx > 0 else -1
    chain, pts = tails(art)[p], []
    for j, (u, w) in enumerate(chain):                                        # soft bends run down the chain, across its own direction
        a, b = chain[max(0, j - 1)], chain[min(len(chain) - 1, j + 1)]
        d, bend = float(np.hypot(b[0] - a[0], b[1] - a[1])) or 1, 1.5 * np.sin(j * .7 - p * np.pi / 2) * min(1, j / 4)
        u, w = u - (b[1] - a[1]) / d * bend, w + (b[0] - a[0]) / d * bend
        pts.append((u, min(w, 43) if u < 38 else w))                          # never down among the heads of the team
    m = 0
    for a, b in zip(pts, pts[1:]):
        for u, w in stroke(a, b)[1:]:
            m += 1
            T.dot(u, w, 'th_pinkkite', 3.4 if m // 2 % 2 else 5.4)
    T.sprite(DIAMOND[k], x - 3, y + 3, dict(a=('th_pinkkite', 4.6), A=('th_pinkkite', 5.6), b=('th_pinkkite', 3.4), s=('th_pinkkite', 2.0)))


def cord(T, a, b, sag, bow=0, tone=CORD):
    """A line of one pixel from hand a to kite b, hanging through a little."""
    n = 24
    q = [(a[0] + (b[0] - a[0]) * i / n + bow * 4 * (i / n) * (1 - i / n), a[1] + (b[1] - a[1]) * i / n + sag * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]
    last = None
    for u, w in zip(q, q[1:]):
        for c in stroke(u, w):
            if c != last:
                T.dot(*c, *tone)
            last = c


PULL = {12: 0, 13: 1, 14: 1, 15: 3, 16: 4, 17: 2}                              # poses in which the small line lies round the big one, and by how many pixels it draws it aside


def hook(p, art):
    """Where the small line lies round the big one, or None."""
    if p not in PULL:
        return None
    a, b = grip(3, p)[1], knot(p, art)
    return a[0] + (b[0] - a[0]) * .45 + PULL[p], a[1] + (b[1] - a[1]) * .45


def shade(T, x, y, a, b, much):
    on = ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 <= 1
    on &= T.name == T.index('th_dryfield')
    T.step[on] = np.maximum(0, T.step[on] - much)


# ---- the scene
HAZE = np.array([206., 184., 140.])


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    T = Tones()
    sky(T, art)
    land(T)
    B = Tones()
    crowd(B, p)
    for i in range(4):
        shade(T, team_pose(i, p)[1] + 3, FOOT[i] + .4, 5, 1.2, 1.3)
    shade(T, 60, 61.4, 5, 1.2, 1.3)
    sx, sy, _ = along((ART if art else FACE)['S'], p)
    if sy > 42:
        shade(T, sx + 1, 58, 3.4 + (sy - 42) * .3, 1.4, .8)
    T.lay(im)
    far = im.copy()
    B.lay(far)
    im = np.where((B.name >= 0)[..., None], far * .66 + HAZE * .34, im)     # the crowd stands in the dust and light of the far field
    T = Tones()
    g = grip(3, p)[1]
    low, h = 18 <= p <= 24, hook(p, art)
    for a, b in ((g, h), (h, knot(p, art))) if h else ((g, knot(p, art)),) if not low else ():
        cord(T, a, b, 0 if h else .8, 0 if h else 2.2)
    if low:
        cord(T, g, knot(p, art), {18: 2, 19: 3, 20: 3}.get(p, 1.5))
    star(T, p, art)
    team(T, p)
    small(T, p, art)
    x, y = along((ART if art else FACE)['D'], p)
    c, d = (child_hand(p)[0], child_hand(p)[1] - 1), (round(x), round(y) + 2)
    for a, b in ((c, h), (h, d)) if h else ((c, d),):
        cord(T, a, b, 0 if h else .8, tone=THREAD)
    child(T, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dry field')


if __name__ == '__main__':
    walls = {'the deep blue sky': [(y, pk.shade('th_duelsky', s)) for y, s in zip(*SKY[False]) if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
