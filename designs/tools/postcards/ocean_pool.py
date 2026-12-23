"""ocean-pool: early swimmers in a sea pool cut into the rocks below a Sydney headland, as the light comes up behind the sea wall; Australia, on a 64x64 LED panel.

The picture. The view looks east, out to sea, from the rock beside the pool. The pool lies in perspective: a rough low wall on the sea side with weed along its foot, an end wall that comes towards us on the right with two bent steel handrails, natural rock at the left and
at our feet. A sandstone headland comes down from the left in weathered beds with coastal heath on its top. The sun is still behind a bank of cloud on the skyline, just off the middle, and lights the cloud's edge and the tops of the swells. Calm green water lies
beside the moving violet sea. The near swimmer has a yellow cap and brown skin, the second one a rose cap and fair skin; an older swimmer with white hair and deep brown skin sits on the edge with both feet in the water. In the art version a towel and a pair of thongs lie on the rock.

The stroke. Front crawl in six drawings: the near elbow high and the face turned to breathe, the arm over, the hand in, a glide while the far elbow lifts, the far arm over, the far hand in while the near elbow leaves the water. The head travels crown first, so the
goggles stand between the cap and the cheek. Never two arms out at once.

The story, once a loop (48 frames at 200 ms, on a three-frame beat). The swimmers come along the pool. A swell rises out at sea, meets the corner of the wall and runs along it towards the headland, knee-high, pouring over in a white sheet. One low fold crosses the
pool. The near swimmer stops to look, is lifted, pushes the goggles up and laughs with all their teeth while the water carries them back, slaps the water and flicks spray towards the older swimmer, who kicks, waves and laughs too; the second one swims on all the same and goes backwards. The last water runs off the wall, the pool goes still, the
near swimmer wipes their face, puts the goggles on again and sets off.

How the loop closes. A length of a pool like this is about 30 m, half a minute of swimming, and the panel shows about 5 m of it, so a whole lap cannot be swum in ten seconds. The wave closes the loop instead: it carries both swimmers back exactly as far as they swam, and
they swim the same strokes again. The swells, the water's sway and the line on the floor each close after 32 poses.

The face. The skyline is twelve rows lower than in the art, on row 29, and the headland keeps to the left of the date, so that the clock and date have plain violet sky and the light text pair. The wave stays below row 28.

Facts, from written sources: Sydney's coast has many such pools, cut into the sandstone or walled off on the rock shelf; one was built in 1887 and another in the 1930s. One listed at 30 m is built into the foot of the cliff and faces the eastern horizon, and at high tide
waves splash over it. This pool is invented and copies none of them.

Scale. The near swimmer's body is 24 columns for 1.75 m, about 14 to the metre; the second swimmer is about half that size, some 6 m farther out. The wall stands 3 rows above the water at the far side, 0.5 to 0.6 m; the wave rises 3 to 6 rows over it. Heads are drawn
about a third larger than life, so that the faces read.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ocean-pool'
FRAMES, SPEED = 48, 200
META = {"title": "The Ocean Pool", "category": "nature",
        "description": "Early swimmers do their laps in a sea pool cut into the sandstone below a Sydney headland. A wave spills over the wall, carries everybody back a few strokes, and they laugh and swim them again. "
                       "#australia #ocean #pixelart"}
# the series' text pairs: light for the violet top of a sunrise or sunset, storm, dusk and night
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- skies
    'au_sunrise': pk.make_ramp(['#1C1E50', '#43347C', '#8E4C8A', '#E07A78', '#FBB56E', '#FFECBE']),
    # ---- water
    'au_sea': pk.make_ramp(['#17244E', '#2F4070', '#6A5688', '#BC7484', '#F2A878', '#FFE6B4']),
    'au_pool': pk.make_ramp(['#0E3850', '#14605F', '#2A9088', '#66BCA6', '#B0DEC4', '#F2F8E2']),
    'au_foam': pk.make_ramp(['#5C5A8C', '#9084AC', '#C4AABC', '#EACBC0', '#FCE6CC', '#FFF9EC']),
    'au_wade': pk.make_ramp(['#123C50', '#22605F', '#4C8472', '#7E9E80', '#B4C09A', '#E6E4C0']),   # skin seen through the pool's water
    # ---- ground
    'au_rock': pk.make_ramp(['#2C2440', '#54424E', '#86685A', '#B8936C', '#E2C08E', '#FBE8BE']),
    'au_darkrock': pk.make_ramp(['#121630', '#262A44', '#42465A', '#6C6A72', '#A49688', '#E0CCAA']),
    # ---- plants
    'au_gum': pk.make_ramp(['#1C2636', '#36443E', '#5C6A4C', '#8A9266', '#BEBE8E', '#EEE8C4']),
    # ---- made things
    'au_pylon': pk.make_ramp(['#2C2A48', '#5A5468', '#8C8286', '#BEAC98', '#E6D0AC', '#FFF2D2']),
    'au_iron': pk.make_ramp(['#1E2438', '#3E485A', '#6C7880', '#9CA4A0', '#CECAB6', '#F8EED2']),
    'au_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'au_paint_rose': pk.make_ramp(['#42204C', '#82406A', '#C06882', '#E896A0', '#FAC4BC', '#FFEADC']),
    # ---- living things
    'au_pod': pk.make_ramp(['#1E1A2C', '#3E3A34', '#6A6A3A', '#A09244', '#D8BE6C', '#FBEAB0']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'au_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'au_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'au_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'au_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'au_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'au_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'au_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'au_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
FINE = ('au_sunrise', 'au_sea', 'au_pool')   # quarter steps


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the people, drawn by hand. The near swimmer goes to the right, crown of the head first; row 8 of each drawing (the ninth) is the water's surface.
# y Y o cap (Y towards the light, o shade), g goggles, S s d skin (lit, plain, shade), v the far arm, P p suit, u skin under water, q suit under water, m mouth, w W foam
CRAWL = [
    # 0: the near elbow high over the shoulder, the hand swinging forward, the face turned to us for a breath
    ['...............SS...................',
     '..............SssSSS................',
     '..............ss..ssSSS.............',
     '..............ss....sssS............',
     '..............sss...................',
     '...............ssS..oyYYy...........',
     '.........PPSSSSSSssSSgyyYy..........',
     '........PPpppsssssdmSgyyyy..........',
     '...Ss.PPpppppddsssdsSSyyo...........',
     '.uuuuuqqqqqqquuuuu..uuuu..uuuuuu....'],
    # 1: the arm over the water, reaching; the face down again
    ['....................................',
     '....................................',
     '.................SSSSS..............',
     '...............SSsssssSSS...........',
     '..............Sss......ssSS.........',
     '..............sss...yYYy.sssS.......',
     '.........PPSSSSSss.oyyyYy..ss.......',
     '........PPpppsssssssyyyyyy..........',
     '..Sss.PPpppppddsssdssgyyo...........',
     '.uuuuuqqqqqqquuuuu..uuuu..uuuu......'],
    # 2: the hand goes in ahead of the cap
    ['....................................',
     '....................................',
     '....................................',
     '..................SSSSS.............',
     '...............SSSsssssSS...........',
     '..............Ssss..YYy.sSSS........',
     '.........PPSSSSSss.oyyyYy..sSS..W...',
     '........PPpppsssssssyyyyyy...ssW....',
     '...Ss.PPpppppddsssdssgyyo...WWssWwW.',
     '.uuuuuqqqqqqquuuuu..uuuu.....uuuu...'],
    # 3: a long glide; the far elbow lifts out behind the back
    ['....................................',
     '....................................',
     '....................................',
     '.............vvv....................',
     '............vv.vvv..................',
     '............v....vv.yYYy............',
     '...........vPSSSSSSoyyyYy...........',
     '........PPPppsssssssyyyyyy..........',
     '..Sss.PPpppppdssssssgyyosSSSSs......',
     '.uuuuuqqqqqqquuuuddssssssssssuuuw...'],
    # 4: the far arm comes over beyond the cap; the near one pulls down under the water
    ['....................................',
     '....................................',
     '..................vvvv..............',
     '................vvv..vvvv...........',
     '...............vv.......vvv.........',
     '...............v....yYYy..vv........',
     '.........PPSSSSSSs.oyyyYy..v........',
     '........PPpppsssssssyyyyyy..........',
     '...Ss.PPpppppddsssdssgyyo...........',
     '.uuuuuqqqqqqquuuuuuuuuuu............',
     '....................uuuuu...........'],
    # 5: the far hand goes in; the near elbow lifts at the hip, the head begins to roll
    ['....................................',
     '....................................',
     '...........SSS......................',
     '..........SsssSS....................',
     '..........ss..ssSS..................',
     '.........ss.....ssS.oyYYy...........',
     '.........s..SSSSSssSSgyyYy..........',
     '........WsPPpssssssSSgyyyy..........',
     '..Sss.PPpppppdsssdsssSyyo...WvvwW...',
     '.uuuuuqqqqqqquuuuu..uuuu..uuuuuu....'],
]
KICK = [[(0, 0, 'w'), (-1, -1, 'W'), (-2, 0, 'w')], [(-1, 0, 'W'), (1, -1, 'w'), (-3, 0, 'w')], [(0, -1, 'W'), (-2, -1, 'w'), (-1, 0, 'w'), (-4, 0, 'w')]]     # the feet's white trail
CAP = 24                                            # the column of the cap's front in these drawings

# upright in the water, the shoulders just out; the row before the last is the surface. G the goggles pushed up on the cap, b eyes squeezed shut in a laugh, c a rosy cheek, x the corner of a mouth, i teeth, l closed lips
UP = {
    'see': ['.......yYYy...',                          # in profile: it stops and looks at what is coming, lips closed
            '......yyyYYy..',
            '......oyyygg..',
            '......osSSgg..',
            '......dsSSSSs.',
            '.......dsSll..',
            '.....SSdsSS...',
            '....SSsssSSS..',
            '....uSssssssu.',
            '.....uuu.uuu..'],
    'grin': ['.......yYYYy...',                        # the goggles up, eyes shut, a row of teeth, the shoulders lifted
             '......yYYyyyo..',
             '......yGGGGGo..',
             '......SbSSSbs..',
             '......SSSSSSs..',
             '......cxSSSxc..',
             '......SsiiiSd..',
             '....SS.SSSsd.SS',
             '....SSSSsssSSSs',
             '....usssssssssu',
             '.....uuu...uuu.'],
    'slap': ['.......yYYYy...',                        # one flat hand comes down on the water, towards the edge where the older swimmer sits
             '......yYYyyyo..',
             '......yGGGGGo..',
             '......SbSSSbs..',
             '......SSSSSSs..',
             '......cxSSSxc..',
             '......SsiiiSd..',
             '....SS.SSSsd.SS',
             '.SSSSSSSsssSSSs',
             'SSs.usssssssssu',
             '.....uuu...uuu.'],
    'tip': ['.....yYYYy.....',                         # the head thrown to one side, the hand flicking up spray
            '....yYYyyyo....',
            '....yGGGGGo....',
            '.....SbSSSbs...',
            '.....SSSSSSs...',
            '......cxSSSxc..',
            'S.....SsiiiSd..',
            'SS..SS.SSSsd.SS',
            '.SSSSSSSsssSSSs',
            '..s.usssssssssu',
            '.....uuu...uuu.'],
    'wipe': ['.......yYYYy...',                        # the other hand wipes the water off one cheek
             '......yYYyyyo..',
             '......yGGGGGo..',
             '......SbSSSSSS.',
             '......SSSSSSsss',
             '......cxSSSs.ss',
             '......SsiixSdss',
             '....SS.SSSsd.ss',
             '....SSSSssdSsss',
             '....ussssssss..',
             '.....uuu...uuu.'],
    'smile': ['.......yYYYy...',                       # lips closed, still smiling
              '......yYYyyyo..',
              '......yGGGGGo..',
              '......SbSSSbs..',
              '......SSSSSSs..',
              '......cxSSSxc..',
              '......SslllSd..',
              '.......SSSsd...',
              '.....SSSsssSSS.',
              '....SSssssssssS',
              '.....uuu...uuu.'],
}

# the second swimmer, farther out: r R cap, t T suit
SECOND = [
    ['.......ss......', '......s..ss....', '......s...rRr..', '.ttTSSSs.srrr..', '..ssttsssssrr..'],
    ['...............', '.......sss.....', '.....ss...ss...', '.ttTSSs.rRr.s..', '..ssttssrrrr...'],
    ['...............', '...............', '......ssss.....', '.ttTSSs.rRrssW.', '..ssttssrrrrWsW'],
    ['...............', '....vv.........', '...v..v.rRr....', '.ttTSSSsrrrr...', '..ssttssrrrsss.'],
    ['...............', '.......vvv.....', '......v...vv...', '.ttTSSSsrRr.v..', '..ssttssrrrr...'],
    ['...............', '...sss.........', '..s...s.rRr....', '..tTSSSsrrrr...', '..ssttssrrr.vv.'],
]

# the older swimmer on the edge, in profile, feet in the water; the last row is the surface. H h hair, k K suit, a A towel
SIT = {
    'rest': ['..hHHh.....',
             '.hHHHSs....',
             '.hhhses....',
             '.hhdsSS....',
             '..hdsll....',
             '..aAssS....',
             '.aAAKss....',
             '.aAkKkss...',
             '.aakkk.ss..',
             '..dkkkkSSSs',
             '..kkkksssss',
             '.........ds',
             '.........ds',
             '........uuu'],
}
SIT['kick'] = SIT['rest'][:9] + ['..dkkkkSSSSs.S.', '..kkkkssssssss.', '..........dss..', '...............', '...............']
SIT['wave'] = ['..hHHh....S', '.hHHHSs..Ss', '.hhhsbs..S.', '.hhdxSS..s.', '..hdsii.ss.', '..aAsssss..', '.aAAKss....', '.aAkKk.....', '.aakkk.....'] + SIT['kick'][9:]


def ink(skin, suit=('au_cloth_plum', 3.4), cap=('au_cloth_yellow', 6.4)):
    """The letters of a person: the light comes from beyond the sea, so whatever faces up is bright and whatever faces us is a step or two down."""
    s, c, (t, k) = skin, cap[0], suit
    return {'s': ('au_skin', s), 'S': ('au_skin', s + 1.9), 'd': ('au_skin', s - 1.0), 'v': ('au_skin', s - 1.2), 'm': ('au_skin', 0.6), 'x': ('au_skin', s - 1.8), 'e': ('au_hair', 0.4), 'b': ('au_skin', max(0.6, s - 2.3)), 'l': ('au_skin', s - 1.6), 'i': ('au_foam', 8.8), 'c': ('au_paint_rose', 5.2), 'n': ('au_skin', s + 1.2),
            'y': (c, cap[1]), 'Y': (c, cap[1] + 1.8), 'o': (c, cap[1] - 2.0), 'r': (c, cap[1]), 'R': (c, cap[1] + 1.8), 'g': ('au_denim', 0.8), 'G': ('au_denim', 7.0),
            'p': (t, k), 'P': (t, k + 2.0), 't': (t, k), 'T': (t, k + 2.0), 'k': (t, k), 'K': (t, k + 1.6), 'w': ('au_foam', 5.4), 'W': ('au_foam', 8.6),
            'h': ('au_hair', 8.2), 'H': ('au_hair', 9.6), 'a': ('au_cloth_white', 3.0), 'A': ('au_cloth_white', 5.4)}


# ---- the plan of each version: rows and columns on the panel

# hor: the sea's first row; wall: the top of the sea wall, (column, row) from the headland to the corner; run: the end wall's foot from the corner out of the picture; lane, far: the surface row of the two swimmers;
# head: the headland's outline; left, near: the pool's natural edge at the left and at our feet; seat: where the older swimmer sits
PLAN = {
    True: dict(hor=17, sky=[(0, 1.6), (6, 2.9), (11, 4.6), (15, 6.4), (17, 7.4)], wall=[(10, 25.0), (30, 26.2), (49, 27.4)], out=(66, 37.5), lane=45, far=33,
               head=[(-1, 1.6), (3, 1.8), (6, 3.4), (9, 4.0), (10, 7.4), (13, 9.2), (14, 13.6), (17, 15.0), (18.4, 18.6), (22, 20.0), (24, 23.0), (28, 24.4), (30, 27)],
               left=[(14, 28.6), (10, 31), (12.5, 34), (8.5, 38), (9.5, 41), (7, 43), (7, 46), (11.5, 48), (9, 51)], near=[(0, 49.6), (9, 50.4), (14, 53), (23, 52.2), (31, 54.4), (42, 53.4), (50, 55.6), (64, 54.6)], seat=(0, 45)),
    False: dict(hor=29, sky=[(0, 0.9), (12, 1.9), (24, 3.0), (26, 4.4), (29, 7.2)], wall=[(10, 36.0), (30, 37.0), (49, 38.2)], out=(66, 48.0), lane=54, far=43,
                head=[(-1, 19.4), (3, 19.6), (5, 21.2), (8, 21.8), (9, 25.0), (12, 26.6), (13, 29.4), (17, 30.4), (19, 32.6), (23, 33.4), (26, 35.4), (29, 37.5)],
                left=[(14, 39.6), (10, 42), (12.5, 45), (9, 48), (9.5, 50), (7, 52), (7, 55), (11, 57), (9, 60)], near=[(0, 58.4), (9, 59.2), (14, 61.2), (23, 60.6), (31, 62.2), (42, 61.4), (50, 62.8), (64, 61.8)], seat=(0, 54)),
}
HIGH = 3                                           # rows of wall above the still water at the far side
SUN = 45                                           # the column behind whose cloud the sun is


def geometry(art):
    """The masks that never change: headland, walls, pool, near ledge."""
    P = PLAN[art]
    top = np.round(curve(P['wall'], XX) + 0.6 * (vn(XX / 5.0, 0 * XX, 1.0, 8) - 0.5))
    cx, cy = P['wall'][-1]
    ox, oy = P['out']
    k = np.clip((XX - cx) / (ox - cx), 0, 1)
    endtop = np.round(cy + (oy - cy - 2.0) * k)                             # the end wall comes towards us, so it grows
    foot = np.where(XX <= cx, top + HIGH, endtop + HIGH + 2.0 * k)
    lip = np.where(XX <= cx, top, endtop)
    x_left = np.interp(YY, [r for _, r in P['left']], [c for c, _ in P['left']])
    near = curve(P['near'], XX) + 0.9 * (vn(XX / 2.6, 0 * XX, 1.0, 12) - 0.5)
    pool = (YY >= foot) & (XX > x_left) & (YY < near)
    head = (YY + 0.5 > curve(P['head'], XX + 0.5)) & (XX < P['head'][-1][0]) & (YY < top + HIGH)
    return dict(lip=lip, foot=foot, k=k, pool=pool, head=head, near=(YY >= near), nearline=near, left=(XX <= x_left) & (YY >= top) & (YY < near))


_GEO = {}


def geo(art):
    if art not in _GEO:
        _GEO[art] = geometry(art)
    return _GEO[art]


# ---- the wave: the swell meets the corner first and runs along the wall towards the headland

def over(p):
    """How far the wave stands over the wall at each column, 0 to 1."""
    t = p - 6.5 - np.maximum(50 - XX, 0) / 8.0 - np.maximum(XX - 50, 0) / 16.0
    return ease(t / 5.2) * (1 - ease((t - 4.0) / 5.0))


def drain(p):
    """How much water still runs down the inside of the wall after the crest has gone."""
    t = p - 7.5 - np.maximum(50 - XX, 0) / 8.0 - np.maximum(XX - 50, 0) / 16.0
    return ease(t / 5.2) * (1 - ease((t - 7.0) / 7.0))


# rows the surge lifts the near swimmer, pose by pose
LIFT = {9: 1, 10: 1, 11: 1, 12: 2, 13: 2, 14: 1, 15: 1, 16: 1}


def sky(T, art):
    P = PLAN[art]
    h = P['hor']
    glow = np.exp(-(((XX - SUN) / 15.0) ** 2 + ((YY - h) / 6.0) ** 2))
    st = sky_steps(P['sky'], YY) + 1.3 * glow
    T.put(YY < h, 'au_sunrise', whole(st, 4))
    for i, (x, dy, a, b) in enumerate(((SUN + 3, 2.4, 17, 1.9), (SUN - 14, 1.6, 8, 1.0), (SUN + 12, 4.6, 8, 0.9)) + (((38, 9.5, 13, 1.1), (54, 13.0, 9, 1.0), (24, 12.6, 7, 0.8)) if art else ())):
        u = (XX - x) / a
        thick = b * np.sqrt(np.clip(1 - u * u, 0, 1)) * (0.55 + 0.9 * vn(XX / 3.2, 0 * XX, 1.0, 40 + i))
        on = (np.abs(YY - (h - dy)) < thick) & (YY < h)
        T.put(on, 'au_sunrise', whole(st - 0.8 if i > 2 else 4.6, 4))
        edge = on & ~shifted(on, 0, 1) if i < 1 else on & ~shifted(on, 0, -1)
        T.put(edge, 'au_sunrise', whole((9.4 if i < 1 else 6.2) - 3.4 * np.minimum(1, np.abs(XX - SUN) / 15.0) if i < 3 else np.minimum(st + 1.6, 7.0), 4))


def sea(T, art, p):
    """The open sea: long swells that come in towards the wall, bright along their tops under the light, and one that is higher than the rest."""
    P, G = PLAN[art], geo(art)
    h = P['hor']
    d = YY - h
    on = (d >= 0) & (YY < G['foot'])
    glow = np.exp(-((XX - SUN) / (4.5 + 0.8 * np.maximum(d, 0))) ** 2)
    st = 3.7 - 0.12 * d + 1.5 * glow + 1.0 * (pvn(XX / 8.0 - p / 8.0, YY * 1.0, 4, 3) - 0.5)
    T.put(on, 'au_sea', whole(st, 4))
    for k in range(4):                                                      # four swells, one loop from the skyline to the wall
        t = ((p + 8 * k + 8) % 32) / 32.0
        big = float(1 - ease((t - 0.7) / 0.2)) if k == 2 else 0.0           # it sinks into the wave that stands up at the wall
        row = h + 0.4 + (10.5 + 5.0 * G['k']) * t ** 1.5 + 0.9 * np.sin(XX / 9.0 + 2.1 * k) * t
        tall = (0.5 + 1.5 * t) * (1 + 0.7 * big)
        broken = vn(XX / 5.0 + 3 * k, 0 * XX + 7 * k, 1.0, 50) > (0.30 - 0.25 * big)
        crest = on & (np.abs(YY - row) < 0.5) & broken
        face = on & (YY > row) & (YY < row + tall + 0.6)
        T.put(face, 'au_sea', whole(st - 0.7 - 1.0 * t, 4))
        T.put(crest, 'au_sea', whole(st + (1.1 * (1 - 0.6 * ease((t - 0.75) / 0.2)) + 2.9 * glow) * (0.3 + 0.7 * ease(t / 0.3)) + 1.3 * big, 4))


def rocks(T, art):
    """The headland's beds of sandstone, the wall, and the dark wet shelf the pool is cut into."""
    P, G = PLAN[art], geo(art)
    top = curve(P['head'], XX + 0.5)
    bed = YY - 0.16 * XX + 1.2 * (vn(XX, YY, 7.0, 21) - 0.5)               # the beds dip a little towards the sea
    edges = np.array([-9, 3.0, 4.2, 7.6, 9.0, 13.4, 15.0, 17.2, 21.0, 22.2, 26.0]) + (0 if art else 17.0)
    i = np.clip(np.searchsorted(edges, bed), 0, len(edges))
    tone = np.array([4.4, 4.4, 2.2, 3.8, 1.8, 4.2, 2.6, 3.6, 2.4, 3.4, 2.2, 2.6])[i]
    joint = _hash(np.floor((XX + 3 * i) / 5.0), i, 5)
    T.put(G['head'], 'au_rock', whole(tone - 0.5 + 1.4 * (joint - 0.5) + 0.7 * (vn(XX / 1.7, YY / 1.3, 1.0, 9) - 0.5), 2))
    rim = G['head'] & ~shifted(G['head'], -1, 0)
    T.put(rim, 'au_rock', whole(6.6 - 0.05 * (YY - top), 2))
    T.put(G['head'] & ~shifted(G['head'], 0, 1), 'au_rock', 6.4)
    heath = G['head'] & (YY - top < 1.8 + 1.6 * vn(XX / 1.8, 0 * XX, 1.0, 31)) & (XX < 9)
    T.put(heath, 'au_gum', whole(2.4 + 2.2 * (vn(XX / 1.3, YY, 1.0, 32) - 0.4), 2))
    T.put(heath & ~shifted(heath, 0, 1), 'au_gum', 5.0)
    wet = G['head'] & (YY > PLAN[art]['wall'][0][1] - 3)
    T.put(wet, 'au_darkrock', whole(2.4 + 2.0 * (vn(XX / 2.4, YY / 1.5, 1.0, 14) - 0.4), 2))
    # the shelf at the left: dark blocks with lit tops
    n = vn(XX / 5.5, YY / 3.0, 1.0, 15)
    T.put(G['left'], 'au_darkrock', whole(2.2 + 3.0 * (n - 0.4), 2))
    lit = G['left'] & (n > 0.52) & (np.roll(n, 1, 0) <= 0.52)
    T.put(lit, 'au_darkrock', whole(5.0 + 1.2 * vn(XX / 2.0, YY, 1.0, 13), 2))
    # the wall: rough concrete over rock, a pale worn top, weed at the waterline
    lip, foot = G['lip'], G['foot']
    wall = (YY >= lip) & (YY < foot) & (XX > 9)
    T.put(wall, 'au_darkrock', whole(3.4 + 1.8 * (vn(XX / 3.0, YY / 1.4, 1.0, 16) - 0.5), 2))
    T.put(wall & (YY == lip), 'au_pylon', whole(4.4 + 1.6 * (vn(XX / 2.7, 0 * XX, 1.0, 17) - 0.5), 2))
    T.put(wall & (YY >= lip + 1) & (YY <= lip + 1 + G['k'] * 1.4) & (G['k'] > 0), 'au_pylon', whole(3.6 + 1.2 * (vn(XX / 2.7, YY, 1.0, 18) - 0.5), 2))
    T.put(wall & (YY >= foot - 1.4 * vn(XX / 2.2, 0 * XX, 1.0, 19) - 0.4), 'au_pod', whole(2.4 + 1.4 * vn(XX, YY, 1.6, 20), 2))


def ladder(T, art):
    """Two bent steel handrails where the steps go down inside the end wall."""
    lip = geo(art)['lip']
    for x, tone in ((57, 5.0), (61, 7.0)):
        y = int(lip[0, x])
        for dx, dy in ((0, 0), (0, -1), (0, -2), (-1, -3), (-2, -3), (-3, -2), (-3, -1), (-3, 0), (-3, 1), (-3, 2), (-3, 3)):
            T.dot(x + dx, y + dy, 'au_iron', tone if dy < 1 else tone - 1.5)


THINGS = ['....CCRCCCCCRCC',
          '...CCRCCCCCRCC.',
          '..CCRCCCCCRCCc.',
          '.CCRCCCcCRCCc..',
          'cccrcccccrccc..']
SANDALS = ['.BB...BB',
           'BdB..BdB',
           'BBB.BBB.',
           '.BB.BB..']


def towel_and_thongs(T):
    """A striped towel dropped on the rock and, beside it, a pair of thongs."""
    T.sprite(THINGS, 47, 61, {'C': ('au_cloth_white', 5.6), 'c': ('au_cloth_white', 3.4), 'R': ('au_paint_blue', 4.0), 'r': ('au_paint_blue', 2.6)})
    T.sprite(SANDALS, 35, 62, {'B': ('au_cloth_teal', 5.0), 'd': ('au_cloth_teal', 0.8)})


def ledge(T, art):
    """The sandstone at our feet: a worn lit edge, a dark wet drop to the water, joints that run away from us; a towel and a pair of thongs."""
    G = geo(art)
    on, line = G['near'], G['nearline']
    d = YY - line
    n = vn(XX / 6.0 + YY / 9.0, YY / 2.2, 1.0, 24)
    T.put(on, 'au_rock', whole(3.6 + 1.8 * (n - 0.5) + 0.10 * d, 2))
    for x0, x1, dy in ((6, 15, 4), (19, 24, 6), (24, 32, 4)):   # a few cracks along the bed, of unlike length
        crack = on & (XX >= x0) & (XX <= x1) & (np.abs(d - dy - 0.12 * (XX - x0)) < 0.5)
        T.put(crack, 'au_rock', 1.6)
        T.put(shifted(crack, 0, 1) & on, 'au_rock', 5.0)
    if art:
        towel_and_thongs(T)
    T.put(on & (d < 1) & (T.name == T.index('au_rock')), 'au_rock', whole(5.6 + 1.2 * (vn(XX / 3.0, 0 * XX, 1.0, 25) - 0.5), 2))


def water(T, art, p):
    """The pool: still green water, paler far out where it holds the sky, a line of dark tiles on its floor that wavers; the surge crosses it as one low fold."""
    P, G = PLAN[art], geo(art)
    on = G['pool']
    y0, y1 = P['wall'][-1][1] + HIGH, P['near'][3][1]
    v = np.clip((YY - y0) / (y1 - y0), 0, 1)
    glow = np.exp(-((XX - SUN + 3 + 6 * v) / 12.0) ** 2) * (1 - v) ** 0.8
    calm = vn(XX / 8.0 - 0.45 * np.sin(p * np.pi / 16), YY / 1.6, 1.0, 60)            # still water only sways
    st = 4.3 - 1.5 * v + 1.0 * glow + 1.4 * (calm - 0.5)
    floor = vn(XX / 9.0 + v * 2, v * 5.0, 1.0, 63)                          # pale sand and dark weed on the floor, nearer us, where one sees down
    st = st + np.where(v > 0.35, 2.2 * (floor - 0.5) * np.clip((v - 0.35) * 3, 0, 1), 0)
    line = y0 + (y1 - y0) * 0.80 + 0.9 * np.sin(XX / 3.1 + p * np.pi / 8) + 0.05 * (XX - 32)
    st = np.where((np.abs(YY - line) < 0.6) & (vn(XX / 4.0, 0 * XX, 1.0, 64) > 0.25), st - 0.8, st)
    r = p - 9.0                                                             # the surge: a fold that leaves the wall and comes to our feet
    fold = np.exp(-((v * 9.0 - r - (50 - XX) / 40.0) / 1.3) ** 2) if -1 < r < 12 else 0 * XX
    st = st + 1.7 * fold - 0.8 * np.roll(fold, 2, 0)
    T.put(on, 'au_pool', whole(st, 4))
    glint = on & (pvn(XX / 4.0 - p / 8.0, YY * 2.0, 4, 62) > 0.86 - 0.22 * glow) & (glow > 0.3) & (v < 0.24) & (XX > 41) & (YY % 2 == 0)
    T.put(glint, 'au_sea', whole(7.6 + 1.6 * glow, 4))
    edge = on & ~shifted(on, 0, 1)
    T.put(edge, 'au_pool', whole(st - 1.6, 4))


def wave(T, art, p):
    """The wave over the wall: a crest above it, a sheet that runs down its inside, a skirt of foam on the pool."""
    G = geo(art)
    a, b = over(p), drain(p)
    if a.max() <= 0.01 and b.max() <= 0.01:
        return
    lip, foot = G['lip'], G['foot']
    col = XX >= 12 + 3.0 * vn(YY / 1.3, 0 * YY, 1.0, 75)
    ragged = vn(XX / 2.4 + p * 0.9, 0 * XX, 1.0, 70)
    strand = vn(XX / 1.3, YY / 9.0 - p * 0.4, 1.0, 71)
    up = a * (1.6 + 2.0 * ragged + 2.6 * vn(XX / 8.0 - p * 0.10, 0 * XX, 1.0, 73) + 1.0 * G['k']) * np.clip((XX - 11) / 9.0, 0, 1)
    crest = col & (YY >= lip - up) & (YY <= lip) & (a > 0.08)
    thin = np.clip((lip - YY) / np.maximum(up, 1), 0, 1)
    T.put(crest, 'au_pool', whole(4.4 + 2.4 * thin + 1.6 * (strand - 0.5), 4))      # low light comes through the green water
    T.put(crest & ((YY < lip - up + 1.8) | (strand > 0.62)), 'au_foam', whole(5.0 + 3.6 * thin + 1.6 * (ragged - 0.5), 2))
    fall = col & (YY >= lip) & (YY < foot + 1) & (strand < 0.08 + 0.95 * b * np.clip((XX - 9) / 9.0, 0, 1)) & (b > 0.06) & (YY >= lip + 0.7 * (17 - XX))
    T.put(fall, 'au_foam', whole(2.6 + 2.2 * b + 4.5 * np.abs(strand - 0.5) + 2.6 * (vn(XX / 5.0, YY / 6.0 - p * 0.3, 1.0, 74) - 0.5) - 0.4 * (YY - lip) - 1.4 * (YY == lip), 2))
    T.put(fall & (YY > lip) & (b > 0.4) & (vn(XX / 1.4 + 3, YY / 8.0 - p * 0.35, 1.0, 76) > 0.74), 'au_pool', whole(5.2 + 1.2 * b, 4))      # glassy streaks between the white ones
    for x, k, h in ((22, 11, 7), (31, 10, 6), (34, 10, 8), (41, 8, 7), (47, 8, 9), (56, 7, 8)):      # drops flung up, one to a place, gold in the low light
        if k <= p < k + 3:
            T.dot(x + (p - k), lip[0, x] - h + (0, 0, 1)[p - k], 'au_foam', 7.6)
    t = p - 8.5 - np.maximum(50 - XX, 0) / 8.0
    reach = 7.0 * ease(t / 7.0)
    old = 1 - ease((t - 5.0) / 9.0)
    d = YY - foot
    lace = vn(XX / 2.6 + p * 0.12, YY / 1.3 - p * 0.15, 1.0, 72)
    skirt = G['pool'] & (d >= 0) & (d < reach) & (lace > 0.98 - 0.72 * old * (1 - 0.6 * d / 8.0)) & (t > 0)
    T.put(skirt, 'au_foam', whole(3.6 + 4.2 * old * (1 - d / 14.0) + 1.0 * (lace - 0.5), 2))


# ---- who is where

FIRST = 29                                         # the loop opens on this pose: the near swimmer whole, an elbow high, the sea quiet
SWIM = 2                                           # columns a pose
START = 35                                         # the cap's front when the lane begins again, at pose 26


def near_at(p):
    """The near swimmer: (column of the cap's front, drawing). Twelve poses of crawl, then stopped by the wave and carried back as far as they swam."""
    q = (p - 26) % 32
    if q < 12:
        return START + SWIM * q, (q + 3) % 6
    k = q - 12                                      # 0 at pose 6
    x = START + SWIM * 12
    back = [0, 0, 0, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 22, 23, 24, 24, 24, 24][k]
    pose = ['see', 'see', 'see', 'see', 'see', 'see', 'grin', 'slap', 'slap', 'tip', 'tip', 'grin', 'wipe', 'wipe', 'wipe', 'smile', 'smile', 'smile', 'see', 'see'][k]
    return x - back, pose


def lay_rows(T, rows, x0, y0, legend, art):
    """A drawing laid with its first row on y0. u and q are what shows through the water: they tint it."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, y0 + j
            if ch in 'uq' and 0 <= x < N and 0 <= y < N:
                if geo(art)['pool'][y, x]:
                    T.dot(x, y, 'au_wade', 4.6 if ch == 'u' else 2.2)
            elif ch in legend:
                T.dot(x, y, *legend[ch])


# the water the near swimmer's hand sends towards the older one, pose by pose: columns from the cap's front, rows above the water
SPRAY = {13: ((-12, 1), (-8, 2)), 14: ((-13, 2), (-11, 3), (-14, 0)), 15: ((-13, 5), (-12, 6), (-15, 4)), 16: ((-15, 6), (-17, 5), (-14, 4)), 17: ((-18, 3), (-16, 2))}


def swimmers(T, art, p):
    P = PLAN[art]
    G = geo(art)
    me = ink(4.6)
    x, pose = near_at(p)
    row = P['lane'] - LIFT.get(p, 0)
    if isinstance(pose, int):
        for dx, dy, ch in KICK[p % 3]:
            if G['pool'][row, x - CAP + dx]:
                T.dot(x - CAP + dx, row + dy, *me[ch])
        lay_rows(T, CRAWL[pose], x - CAP, row - 8, me, art)
    else:
        rows = UP[pose]
        lay_rows(T, rows, x - 10, row - len(rows) + 2, me, art)
        for dx in (-3, -2, 5, 6):
            if pose in ('see', 'smile'):
                T.dot(x - 2 + dx, row, 'au_foam', 5.0)
        for dx, dy in SPRAY.get(p, ()):
            T.dot(x + dx, row - dy, 'au_foam', 8.0)
        for dx, dy in {18: ((-7, 4), (4, 6)), 19: ((-8, 2), (6, 7), (5, 3)), 20: ((-9, 1), (7, 4))}.get(p, ()):     # shaken off
            T.dot(x - 2 + dx, row - dy, 'au_foam', 7.4)


def second(T, art, p):
    P = PLAN[art]
    q = (p - 28) % 32                              # sixteen poses forward, a column each, then carried back, still swimming
    x = 13 + (q if q < 16 else 16 - [1, 3, 5, 7, 9, 11, 13, 14, 15, 16, 16, 16, 16, 16, 16, 16][q - 16])
    row = P['far'] - (1 if 13 <= p <= 15 else 0)
    who = ink(7.0, ('au_denim', 1.4), ('au_paint_rose', 4.6))
    T.dot(x, row, 'au_foam', 6.0 if p % 2 else 4.0)
    T.dot(x - 1, row - p % 2, 'au_foam', 5.0)
    lay_rows(T, SECOND[q % 6 if q < 30 else 30 - q], x, row - 4, who, art)


def older(T, art, p):
    x, row = PLAN[art]['seat']
    kind = 'wave' if 14 <= p < 19 else 'kick' if 12 <= p < 22 else 'rest'
    rows = SIT[kind]
    top = row - len(rows) + 1
    behind = (XX < 12) & (YY >= top) & (YY < top + 9) & T.isa('au_darkrock')    # plain dark rock behind the face and the hand, so that no lit edge touches the mouth
    T.step[behind] = np.minimum(T.step, 2.0)[behind]
    lay_rows(T, rows, x, top, ink(2.6, ('au_cloth_rust', 4.2)), art)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    sea(T, art, p)
    rocks(T, art)
    water(T, art, p)
    ladder(T, art)
    wave(T, art, p)
    second(T, art, p)
    swimmers(T, art, p)
    ledge(T, art)
    older(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[(beat(k) + FIRST) % BEATS] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tide')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('au_sunrise', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
