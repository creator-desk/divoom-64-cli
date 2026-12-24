"""guntersville-fog: two people in a small open boat on Lake Guntersville, Alabama, in morning fog, one of them casting to the stumps, and a great blue heron on the nearest stump that catches the fish
instead; on a 64x64 LED panel.

The picture. We sit low on the water near the drowned edge of the lake. The sun is a pale disc in the fog at the left, a thin streak of fog across it. From the right wooded bluffs come out of the fog in
three depths, the nearest gold and russet, the next with its sandstone showing under the trees, the last only a tint; fog lies along their feet and creeps by. The water is still and pewter green, pale far
out and dark toward us, with the bluffs, the boat and the sun lying in it as broken strokes. Near us a dark stump, a drowned log with a broken limb, a few dry reeds and curled lily pads: the dark things
that let the fog glow.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The float has just landed and a small ring opens (the first frame). The line sinks, the man in the knitted cap drinks from his
mug, the heron preens. The boat drifts two pixels toward the stumps. The heron looks up and draws its neck back; the float goes under; the young woman lifts the rod, and the hook comes back empty. In the
same moment the heron strikes beside its stump and comes up with a small fish. The man raises his mug to it, both smile, the heron swallows and shakes out its feathers. Then the rod goes back, the line runs
out in an arc, and the float lands where it did.

How the loop closes. Every movement ends where it began: the last pose is the cast that the first frame completes. The boat drifts two pixels in and, while they laugh, two pixels back, as a boat does that
lies in a slow eddy; it never jumps and never leaves. The fog bank along the bluffs moves on by exactly its own pattern's length.

The face. The picture is laid out again for it: the water's edge nine rows lower, the clock and date on plain fog, the sun low at the left edge under them, the near bluff kept to the right edge, and
everything that moves from row 29 down.

The place, from written sources: a reservoir on the Tennessee River filled in 1939, with wooded hills above the water and hardwoods in colour into November. This bay, its bluffs and
its stumps are invented. The boat is no real model and bears no marks.

Scale. The eye is 1.75 m above the water in the art and 1.4 m on the face, so a row's distance below the water's far edge gives the pixels to a metre: about 17.5 at the heron's stump in both. The heron is 18
rows at rest and 21 at full stretch, 1.05 and 1.2 m; the stump is about 0.7 m across. The boat lies at 10 px a metre in the art and 12 on the face, 32 px long: a boat of 4.5 to 5 m turned well toward us,
still about a quarter short. The two in it are about one and a half times true size, so that their faces can be read.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'guntersville-fog'
FRAMES, SPEED = 48, 200
META = {"title": "Lake Guntersville", "category": "nature",
        "description": "Morning fog on Lake Guntersville, Alabama: two friends drift in a small open boat below gold bluffs and cast to the stumps, and a great blue heron shows them how it is done. "
                       "#alabama #heron #pixelart"}
# the series' dark text pair, for day and fog
TEXT = ('#0A1744', '#520E2C')

pk.register_ramps({
    'al_fog': pk.make_ramp(['#4E5C78', '#7A88A0', '#AAAEB8', '#D2C6BC', '#F0D8B8', '#FFF2DA']),
    'al_lake': pk.make_ramp(['#22344A', '#3E566C', '#64808E', '#94A8A8', '#C8CCBC', '#F2E8CE']),
    'al_gold': pk.make_ramp(['#46283A', '#865030', '#C48428', '#F0B438', '#FFD974', '#FFF4C2']),
    'al_copper': pk.make_ramp(['#321A32', '#642E34', '#A04C2C', '#CE7634', '#F0A85A', '#FFDCA0']),
    'al_sandstone': pk.make_ramp(['#3A2A44', '#6E4E56', '#A87656', '#D49E66', '#F0C88C', '#FFEBC0']),
    'al_pine': pk.make_ramp(['#102632', '#1C4244', '#32664C', '#648C52', '#A8B46A', '#E8E0A4']),
    'al_heron': pk.make_ramp(['#161C32', '#323E5A', '#5A6C84', '#8A9AA6', '#C4CAC4', '#FAF2DE']),
    'al_paint_yellow': pk.make_ramp(['#4E2E3A', '#98622E', '#DC9E2E', '#FCCC4A', '#FFE890', '#FFF9D6']),
    'al_bark': pk.make_ramp(['#1E1836', '#3A2A4A', '#64465A', '#986458', '#DC965C', '#FFD088']),
    'al_marsh': pk.make_ramp(['#262A40', '#48483E', '#7E7038', '#BC9A40', '#ECC464', '#FFEAA4']),
    'al_steel': pk.make_ramp(['#1C2640', '#3C4A62', '#66788A', '#96A4A8', '#C8CCC0', '#F4ECD6']),
    'al_timber': pk.make_ramp(['#241830', '#48303C', '#785040', '#AA7A50', '#DAAC74', '#FADCA8']),
    'al_iron': pk.make_ramp(['#10122A', '#24263E', '#424458', '#6A6A74', '#A09A94', '#DACCB6']),
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'al_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'al_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'al_canvas': pk.make_ramp(['#4A4668', '#807A92', '#B8AAA8', '#E2D0B8', '#FAEBCE', '#FFFAE8']),
    'al_twig': pk.make_ramp(['#2A2240', '#4C3850', '#765658', '#A47C66', '#D0A882', '#F2D6AC']),
    'al_moss': pk.make_ramp(['#142C2C', '#285038', '#4C7A3A', '#86A448', '#C2CC70', '#F0F0B4']),
    'al_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    # added here. still water under fog, pewter green: bottle ink (0-1), pewter (3-5), pale straw grey (7-8), the light of the fog (10)
    'al_pewter': pk.make_ramp(['#14262E', '#2C464A', '#54706C', '#86988A', '#BEC2AC', '#F4E8CA']),
    # lily pads gone brown
    'al_leaf': pk.make_ramp(['#2A1C32', '#543438', '#8A543A', '#B87E4C', '#DEAE72', '#F8DEAC']),
    # an old painted hull, blue green
    'al_hullgreen': pk.make_ramp(['#0E2230', '#1A3C46', '#2C5E5E', '#548A7C', '#96B89C', '#DCE6C4']),
    # drowned wood, wet and grey: ink plum (0-2), grey brown (4-5), bleached (7-10)
    'al_snag': pk.make_ramp(['#161828', '#302E3C', '#575056', '#8A7C72', '#BCAA92', '#EEDDBA']),
})
FINE = ('al_fog', 'al_lake', 'al_pewter')   # quarter steps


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




def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


# ---- the great blue heron on its stump, facing right: hand-drawn sprites, one for each thing it does, never rotated. The last row stands on the stump.
# R the back's edge toward the sun, S s the slate wing lit and in shade, d the dark shoulder and flight feathers, g the grey neck, p its pale front, h the white face, c the black crown and plume, e the eye,
# Y y the bill, r the rusty thigh, l m the legs, f the long feathers of the breast, F a fish, w water flying

LEGS = ['.....l..m......',
        '.....l..m......',
        '.....l..m......',
        '.....l..m......',
        '.....ll.mm.....']
TRUNK = ['....RSSsggp....',
         '...RSSSssgp....',
         '..RSSSsssdf....',
         '.RSSssssdff....',
         '.Rsssssddf.....',
         'Rssdd.rr.......',
         'Rd...rr.m......']
HERON = {
    # neck stretched up, looking out over the water
    'tall': ['.......ccc.......',
             '.....ccchhYy.....',
             '....c.hhehYYYY...',
             '.......ghh.......',
             '.......gp........',
             '.......gp........',
             '.......gp........',
             '......ggp........',
             '......gp.........',
             '......ggp........'] + TRUNK + LEGS,
    # at rest, the neck in a loose curve
    'ess': ['.......cccc......',
            '....cccchehYYYY..',
            '......cghhyy.....',
            '.......ggh.......',
            '........gp.......',
            '.......ggp.......',
            '......ggp........'] + TRUNK + LEGS,
    # the bill laid into the shoulder feathers
    'preen': ['.....cggg........',
              '...cchhggg.......',
              '...hehh.ggp......',
              '..YYh...ggp......',
              '..Yy....ggp......'] + ['..YSSSssggp....'] + TRUNK[1:] + LEGS,
    'preen2': ['.....ggg.........',
               '...cchggg........',
               '..cchhh.ggp......',
               '..hehh..ggp......',
               '..YYh...ggp......'] + ['..YRSSssggp....', '..YRSSssgp.....'] + TRUNK[2:] + LEGS,
    # the neck drawn back, ready
    'coil': ['.........cccc....',
             '......cccchehYYYY',
             '........gghhyy...',
             '.....ggggg.......',
             '.....ggg.........',
             '......gggpp......'] + TRUNK + LEGS,
    'crouch': ['..........cccc...',
               '.......cccchehYy.',
               '.........gghhYYYY',
               '..RSS..gg........',
               '.RSSSSsggg.......',
               'RSSSSssssggpp....',
               'RSSssssssdgpf....',
               'Rsssssssddff.....',
               '.Rsdd.rrr........',
               '......rl.m.......',
               '......l..m.......',
               '.....l..m........',
               '.....ll.mm.......'],
    # the strike: body tipped, neck straight down past the edge of the stump
    'strike': ['...RSS...........',
               '..RSSSSs.........',
               '.RSSSSSssgg......',
               '.RSSssssssggg....',
               'Rsssssssddfpgg...',
               'Rssddd.rr...pgg..',
               'Rd....rr.m...pgg.',
               '......l..m...pgg.',
               '......l..m....pgg',
               '.....l..m.....pcc',
               '.....l..m.....hec',
               '.....ll.mm....hhc',
               '..............yYh',
               '...............YY',
               '...............Y.',
               '...............Y.'],
    # up again with a small fish in its bill
    'fish': ['.......cccc........',
             '....cccchehYY......',
             '......cghhyYYYk....',
             '.......ggh...kFk...',
             '........gp...kFFk..',
             '.......ggp....kFFF.',
             '......ggp......F.k.'] + TRUNK + LEGS,
    # and down it goes
    'gulp': ['..........YY.....',
             '.........yYY.....',
             '........hhY......',
             '......cchhy......',
             '.....cchehp......',
             '....cc.ghp.......',
             '.......gp........',
             '.......ggpp......',
             '......ggpp.......',
             '......ggp........'] + TRUNK + LEGS,
    # shaking out every feather, broad and ragged
    'shake': ['........cccc.....',
              '.....c.cchehYYYY.',
              '......ccghhyy....',
              '......gggp.......',
              '..R.Rggggpp......',
              '..RSSSgggppf.....',
              'R.RSSSSssgpff....',
              '.RSSSSsssdfff....',
              'RSSssssssdff.f...',
              '.RsssssdddffF....'.replace('F', '.'),
              'RssdddrrrdF......'.replace('F', '.'),
              'R.d..rrr.........'] + LEGS,
    'shake2': ['.......cccc......',
               '....cccchehYYYY..',
               '......cghhyy.....',
               '......gggpp......',
               '...RRSggggpp.....',
               '.R.RSSSgggpff....',
               '..RSSSSssgpff....',
               'RRSSSSssddfff....',
               '.RSSsssssdfff....',
               'R.RssssddddfF....'.replace('F', '.'),
               '.RsdddrrrrF......'.replace('F', '.'),
               '.R.d..rrr........'] + LEGS}
PLUME = dict(R=('al_heron', 7.0), S=('al_heron', 4.4), s=('al_heron', 3.2), d=('al_heron', 1.4), g=('al_heron', 5.4), p=('al_heron', 8.8), h=('al_heron', 9.6), c=('al_heron', 0.2), e=('al_heron', 0.0),
             Y=('al_paint_yellow', 5.6), y=('al_paint_yellow', 3.4), f=('al_heron', 7.4), r=('al_copper', 3.6), l=('al_snag', 2.4), m=('al_snag', 1.2), F=('al_heron', 9.8), k=('al_heron', 3.0))

# ---- the two in the boat, looking left; the last row meets the gunwale. l the edge of the face toward the sun, s the face, a the ear, e the eye, o the corner of a smile, O an open laugh, h H the hair,
# k K the knitted cap and its cuff, V v D the life jacket lit, plain and in shade, b its belt, c C the sleeve
ANGLER = {'look': ['...hhhh...',
                   '..Hhhhhhh.',
                   '..lsshhhhh',
                   '..lesahhhh',
                   '..lssshhh.',
                   '..lossh...',
                   '...lss....'],
          'laugh': ['...hhhh...',
                    '..Hhhhhhh.',
                    '..lsshhhhh',
                    '..lesahhhh',
                    '..lsOshhh.',
                    '..lOssh...',
                    '...lss....']}
OLDER = {'look': ['...kkkk..',
                  '..Kkkkkk.',
                  '..KKKKKK.',
                  '..lsshH..',
                  '..lesaH..',
                  '..lssshH.',
                  '..losss..',
                  '...lss...'],
         'laugh': ['...kkkk..',
                   '..Kkkkkk.',
                   '..KKKKKK.',
                   '..lsshH..',
                   '..lesaH..',
                   '..lsOshH.',
                   '..lOsss..',
                   '...lss...']}
VEST = ['..VvvvvD..',
        '.VVvvvvDD.',
        '.VbbbbbbD.',
        '.VVvvvvDD.']


# ---- the plan of each version: rows and columns on the panel

# far: the row where the water meets the fog; sky: stops on al_fog; sun: its middle and radius; ridges: crest lines, far to near, each with the row of its foot, how much fog lies before it, a seed;
# boat: its bow's column at rest and the row of its waterline; heron: first column, row of its feet, row of the water at the stump; float: where the cast lands
PLAN = {
    True: dict(far=30, sky=[(0, 1.9), (10, 2.7), (20, 4.2), (30, 5.4)], sun=(14.5, 13.0, 4.3), top=0,
               ridges=[([(9, 31), (14, 28.4), (19, 24.6), (23, 22.0), (30, 21.4), (37, 20.4), (50, 20)], 0.70, 3),
                       ([(27, 31), (32, 27), (36, 22), (39, 17.6), (43, 15.0), (47, 13.0), (51, 13.8), (56, 11.6), (64, 11)], 0.42, 5),
                       ([(48, 31), (52, 26), (55, 18), (59, 10.6), (62, 7), (64, 5)], 0.12, 9)],
               boat=(29, 48), heron=(1, 56, 61), float=(21, 49), log=(35, 61), rest=(-9, -11), lift=(-6, -14), throw=(-10, -8), air=((11, 25), (18, 33))),
    False: dict(far=39, sky=[(0, 2.7), (12, 2.9), (25, 3.3), (32, 4.6), (39, 5.6)], sun=(5.0, 32.0, 3.5), top=29,
                ridges=[([(12, 40), (17, 37), (24, 33.6), (31, 31.6), (37, 31.6), (44, 33), (52, 35)], 0.68, 3),
                        ([(30, 40), (35, 37), (38, 33), (41, 30.6), (47, 30.0), (53, 29.6), (64, 29.4)], 0.42, 5),
                        ([(48, 40), (52, 36), (55, 31), (57, 26), (60, 19), (62, 16), (64, 14)], 0.12, 9)],
                boat=(29, 56), heron=(1, 59, 63), float=(21, 57), log=(37, 63), rest=(-10, -10), lift=(-7, -13), throw=(-10, -7), air=((12, 33), (18, 41))),
}
START = 1
_STILL = {}


def over(im, name, step, a):
    """Lay a ramp over the picture at a strength of 0..1, both in small whole steps so that nothing shimmers."""
    a = np.round(np.clip(a, 0, 1) * 16)[..., None] / 16
    return im * (1 - a) + colours(name, whole(step, 4)) * a


# ---- the fog, the sun and the bluffs

def glowing(art):
    """How much the sun lifts the fog round it, in steps of the fog's own ramp."""
    x, y, _ = PLAN[art]['sun']
    d = np.hypot((XX - x) / 1.5, YY - y)
    g = 2.6 * np.clip(1 - d / (17.0 if art else 13.0), 0, 1) ** 1.3
    return g if art else g * np.clip((YY - 26) / 5.0, 0, 1)


def fog_steps(art):
    return sky_steps(PLAN[art]['sky'], YY) + glowing(art)


def ridge(im, art, pts, fog, seed):
    """One bluff: hardwoods in gold, copper and a little pine, crown behind crown, sandstone showing where it is steep; fog lies before it, thicker toward its foot."""
    far = PLAN[art]['far']
    x = np.arange(-2, N + 2, dtype=float)
    line = curve(pts, x) - 1.8 * (vn(x / 3.4, 0 * x, 1.0, seed) - 0.5) - 1.6 * (vn(x / 1.7, 0 * x, 1.0, seed + 1) - 0.5)
    crest = np.interp(XX, x, line)
    on = (YY >= np.round(crest)) & (YY < far + 1) & (XX >= pts[0][0])
    d = YY - crest
    T = Tones()
    # crowns: rows of rounded heads, each lit at its upper left and dark under it
    best, tone, kind = np.full((N, N), -9.0), np.zeros((N, N)), np.zeros((N, N))
    rows = int(far - min(q for _, q in pts)) // 2 + 2
    for r in range(rows):
        for c in range(24):
            cx = c * 3.3 + 1.7 * (r % 2) + 2.0 * (_hash(c, r, seed + 2) - 0.5) - 3
            cy = float(np.interp(cx, x, line)) + 1.0 + 2.3 * r + 0.9 * (_hash(c, r, seed + 3) - 0.5)
            rx, ry = 2.1 + 0.8 * _hash(c, r, seed + 4), 1.7 + 0.6 * _hash(c, r, seed + 5)
            u, v = (XX - cx) / rx, (YY - cy) / ry
            m = u * u + v * v < 1
            tone[m] = (4.9 - 1.3 * u - 1.7 * v + 1.2 * (_hash(c, r, seed + 6) - 0.5))[m]
            kind[m] = 0.75 * _hash(c, r, seed + 7) + 0.45 * vn(np.array(c / 2.2), np.array(r / 1.6), 1.0, seed + 11) - 0.06
            best[m] = r
    on &= (best > -1) | (d > 2)
    tone = np.where(best < -1, 2.8, tone)
    T.put(on, 'al_copper', whole(tone - 0.5, 2))
    T.put(on & (kind > 0.36), 'al_gold', whole(tone - 1.2, 2))
    T.put(on & (kind > 0.84), 'al_pine', whole(tone - 1.6, 2))
    # the bluff's own rock, in broken ledges
    ledge = 3.2 + 1.6 * vn(XX / 7.0, 0 * XX, 1.0, seed + 8)
    rock = on & (d > ledge) & (d < ledge + 3.6 * vn(XX / 8.0, 0 * XX, 1.0, seed + 9) + 0.8) & (vn(XX / 8.0, 0 * XX, 1.0, seed + 9) > 0.34)
    T.put(rock, 'al_sandstone', whole(6.8 - 3.0 * (_hash(XX, np.floor((YY + XX / 3.0) / 5.0), seed + 10) > 0.66) - 0.5 * (d - ledge), 2))
    layer = im.copy()
    T.lay(layer)
    low = np.clip(np.maximum((YY - (far - 11.0)) / 11.0, (d - 3.0) / 17.0), 0, 1) ** 1.3
    a = np.clip(fog + (0.92 - fog) * low, 0, 1)
    veil = fog_steps(art) + 0.4 * low
    a = np.round(a * 16)[..., None] / 16
    layer = layer * (1 - a) + colours('al_fog', whole(veil, 4)) * a
    out = im.copy()
    out[on] = layer[on]
    return out


def land(art):
    """All that stands still behind the water."""
    P = PLAN[art]
    im = colours('al_fog', whole(fog_steps(art), 4))
    x, y, r = P['sun']
    d = np.hypot(XX - x, YY - y)
    disc = np.clip(r + 0.5 - d, 0, 1) * np.clip(1.2 - np.clip(YY - y, 0, 9) * (0.13 if art else 0.08), 0.5, 1)
    im = over(im, 'al_fog', np.full((N, N), 9.2), disc)
    streak = (np.abs(YY - (y + 1.6 + 0.9 * np.sin(XX / 4.0))) < 0.6) * np.clip(1.2 - np.abs(XX - x - 1.5) / 9.0, 0, 1)
    im = over(im, 'al_fog', np.full((N, N), 7.2), 0.55 * streak)
    for pts, fog, seed in P['ridges']:
        im = ridge(im, art, pts, fog, seed)
    return im


def banks(im, art, p):
    """Fog lying on the water at the bluffs' feet: two long soft banks. One creeps along by its own length once a loop, the other thickens and thins."""
    P = PLAN[art]
    far = P['far']
    for row, deep, most, seed, go in ((far - 1.5, 3.2, 0.72, 41, 1), (far - 7.5, 1.7, 0.46, 47, -1)):
        n = pvn(XX / 16.0 - go * 4.0 * p / BEATS, 0 * XX + seed, 4, seed)
        mid = row - 1.8 * (n - 0.5)
        a = np.exp(-(np.clip(np.abs(YY - mid), 0, 99) / deep) ** 2) * most * (0.35 + 0.9 * n)
        a = a * np.clip((XX - 6) / 14.0, 0, 1)
        if not art:
            a = a * np.clip((YY - 28) / 3.0, 0, 1)
        im = over(im, 'al_fog', fog_steps(art) + 0.9, a)
    return im


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the lake

def lake(art, p, back):
    """Still pewter-green water: the light of the fog in it far out, dark toward us; the gold bluffs and the sun lie in it as long broken strokes."""
    P = PLAN[art]
    far = P['far']
    t = np.clip((YY - far) / (N - 1.0 - far), 0, 1)
    long = vn(XX / (15 - 5 * t), YY / 1.0, 1.0, 21) - 0.5
    fine = vn(XX / 6.0, YY / 0.9, 1.0, 23) - 0.5
    slow = np.round(2 * np.sin(2 * np.pi * (p / BEATS + vn(XX / 10.0, YY, 1.0, 25)))) / 2
    left = np.clip(1 - np.abs(XX - P['sun'][0]) / 26.0, 0, 1)
    step = np.interp(t, [0, 0.12, 0.35, 0.65, 1.0], [7.0, 5.8, 3.9, 2.2, 0.8]) + 1.1 * left * (1 - 0.6 * t) + (1.3 * long + 0.8 * fine) * (0.4 + t)
    im = colours('al_pewter', whole(np.clip(step + 0.2 * slow, 0.4, 9.4), 4))
    im = over(im, 'al_fog', fog_steps(art) + 0.6, 0.85 * np.clip(1 - (YY - far) / (6.0 if art else 4.5), 0, 1))
    # the bluffs upside down, softened, cut into strokes
    ys = np.clip(np.round(far - 1 - (YY - far) * (0.86 if art else 0.60)), 0, N - 1).astype(int)
    xs = np.clip(XX.astype(int) + np.round(3 * long).astype(int), 0, N - 1)
    m = sum(back[ys, np.clip(xs + u, 0, N - 1)] for u in (-2, -1, 0, 1, 2)) / 5.0
    k = np.clip((XX - 24) / 16.0, 0, 1) * np.clip(1.0 - t * 0.9, 0, 1) * np.clip(0.55 + 1.5 * fine + 1.0 * long, 0, 0.8)
    k = np.round(k * 12)[..., None] / 12
    im = im * (1 - k) + m * np.array([0.84, 0.86, 0.80]) * k
    # the sun's pale double: a few level strokes, none joined to the next
    x, y, r = P['sun']
    for row, half, shift, st, a in (((36, 3.6, 0.4, 9.4, 0.75), (38, 2.4, -1.0, 9.0, 0.6), (41, 3.0, 1.4, 8.4, 0.5)) if art else ((42, 3.0, 0.4, 9.4, 0.7), (44, 2.0, -0.8, 9.0, 0.5))):
        im = over(im, 'al_fog', np.full((N, N), st), ((YY == row) & (np.abs(XX - x - shift) < half)) * (a + 0.06 * np.sin(2 * np.pi * (p / BEATS + row / 7.0))))
    return im


def ring(im, art, cx, cy, age, most, lap=3.0, start=1.5, grow=0.95, life=11.0, near=-1):
    """One flat ring on the water: a lit line with a darker one inside it, thinning as it widens."""
    fade = float(np.clip((life - age) / (life * 0.7), 0, 1)) * most
    if age < 0 or fade <= 0:
        return im
    far = np.hypot(XX - cx, (YY - cy) * lap)
    e = (far - (start + grow * age)) * np.maximum(far, 1) / np.maximum(np.hypot(XX - cx, (YY - cy) * lap * lap), 1)        # how far off the ring, in pixels
    wet = YY > PLAN[art]['far'] + 2
    side = np.where(((XX - cx) * near > 0) == (YY > cy), 1.0, 0.5) * np.clip(0.30 + 0.9 * np.abs(YY - cy) * lap / np.maximum(far, 1), 0, 1) * (np.abs(XX - cx) > 0.5)                                           # strongest at the near left (near=1: right) and across from it, faint at its ends: never a level bar under the line
    im = over(im, 'al_pewter', np.full((N, N), 9.0), (np.abs(e) < 0.56) * wet * fade * side * np.where(YY > cy, 0.75, 0.40))
    return over(im, 'al_pewter', np.full((N, N), 1.4), ((e <= -0.56) & (e > -1.5)) * wet * fade * 0.40)


# ---- stumps, the drowned log, reeds

def stump(T, x0, x1, top, foot, seed, tone=3.0, fogged=0.0):
    """A sawn stump standing in the shallows: a ragged level top, wider at the water, lit along its left side."""
    for y in range(top, foot + 1):
        u = (y - top) / max(1.0, foot - top)
        a, b = x0 - round(1.6 * u ** 2), x1 + round(1.8 * u ** 2)
        for x in range(int(a), int(b) + 1):
            if y == top and (x < x0 + 2 or x > x1 - 2) and _hash(x, 1, seed) > 0.45:
                continue
            v = (x - a) / max(1.0, b - a)
            grain = 1.5 * (float(_hash(x, 0, seed + 1)) - 0.5)
            T.dot(x, y, 'al_snag', tone + 1.0 - 2.4 * v + grain + (2.6 if x == a and u < 0.8 else 0) + (1.5 if y == top else 0) - 1.0 * (y == foot) + fogged)


def near(art):
    """What lies close to us: the heron's stump at the left, a drowned log at the right with its broken limb, dry reeds, a few curled lily pads."""
    P = PLAN[art]
    T = Tones()
    x, foot, water = P['heron']
    stump(T, x + 2, x + 11, foot + 1, water, 7, 2.6)
    dim = (YY > water) & (np.abs(XX - x - 6.5) < 7.5 + 3.0 * (vn(XX / 3.0, YY * 1.7, 1.0, 12) - 0.5) - 1.2 * (YY - water)) & (vn(XX / 4.0, YY * 1.3, 1.0, 14) > 0.22)
    T.put(dim, 'al_pewter', whole(0.6 + 0.8 * (vn(XX / 4.0, YY, 1.0, 3) - 0.5), 4))
    lx, ly = P['log']
    for c in range(lx, N):                                                  # the log, climbing out of the water to the right
        u = (c - lx) / (N - lx)
        thick, mid = 1.2 + 2.2 * u, ly - 3.2 * u
        for y in range(int(np.round(mid - thick / 2)), int(np.round(mid + thick)) + 1):
            v = (y - mid + thick / 2) / (1.5 * thick)
            T.dot(c, y, 'al_snag', 5.6 - 5.2 * v + 1.4 * (float(vn(np.array(c / 4.0), np.array(y * 1.0), 1.0, 17)) - 0.5))
    for i in range(6):                                                      # its broken limb
        T.dot(lx + 15 + i * 0.7, ly - 3 - i, 'al_snag', 4.6 - 0.2 * i)
        T.dot(lx + 16 + i * 0.7, ly - 3 - i, 'al_snag', 2.0)
    return T


def far_stump(im, art):
    """Another stump farther out, only a tone in the fog."""
    T = Tones()
    far = PLAN[art]['far']
    a = far + 6 if art else far + 5
    stump(T, 60, 62, a - 3, a, 31, 3.4)
    layer = im.copy()
    T.lay(layer)
    on = T.step >= 0
    k = 0.66
    im[on] = (im * k + layer * (1 - k))[on]
    return im


REEDS = [(60, 6, -4.6, 4.4), (61, 9, -2.2, 5.2), (62, 7, 1.4, 4.8)]     # column, height, lean, tone
PADS = [(26, 58, 5, 4.6), (32, 56, 4, 4.0), (20, 61, 4, 4.4)]                             # column, row, width, tone


def reeds(T, art, p):
    """A few dry blades behind the log, each with its own lean, and three curled brown lily pads."""
    lx, ly = PLAN[art]['log']
    for x, h, lean, tone in REEDS:
        k = 1.0 if art else 0.62
        root = ly - 3.2 * (x - lx) / (N - lx) - 1
        sway = 0.6 * np.sin(2 * np.pi * (p / BEATS + x / 40.0))
        for a, b in path([(x, root), (x + 0.35 * lean, root - 0.62 * h * k), (x + lean + sway, root - h * k)]):
            T.dot(a, b, 'al_marsh', tone - 2.4 + 2.4 * (root - b) / (h * k))
    for x, y, w, tone in PADS:
        y = min(62, y + (0 if art else 2))
        for i in range(w):
            T.dot(x + i, y + 1, 'al_marsh', tone - 1.6 - 0.3 * i)
            if 0 < i < w - 1:
                T.dot(x + i, y, 'al_marsh', tone + 0.6 - 0.4 * i)


# ---- the boat and the two in it

LONG = 32
DRIFT = [0, 0, 0, 0, -1, -1, -1, -1, -1, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -1, -1, -1, -1, -1, 0, 0, 0, 0, 0, 0]


def inside(T, x, water):
    """The far rail and the boat's inside in shade, painted before the two who sit in it."""
    T.put(box(x + 5, water - 7, x + LONG - 3, water - 7), 'al_timber', 5.0)
    T.put(box(x + 4, water - 6, x + LONG - 3, water - 4), 'al_timber', 1.4)


def hull(T, x, water):
    """A small open boat of plain painted wood, bow to the left, turned a little so that the flat transom shows: a rising stem, a worn pale rail, two strakes, a small motor on the stern."""
    for c in range(LONG):
        up = 3.0 * max(0.0, 1 - c / 13.0) ** 1.5
        top = int(round(water - 4.6 - up))
        low = water - max(0, int(round(4.6 - 1.25 * c)))
        stern = c > LONG - 5
        for y in range(top, low + 1):
            d = y - top
            if d == 0:
                T.dot(x + c, y, 'al_timber', 8.0 - 0.07 * c - 1.4 * stern)
            else:
                T.dot(x + c, y, 'al_hullgreen', (4.8 if d == 1 else 3.4 if d == 2 else 3.9 if d == 3 else 2.8 if y < low else 1.4) - (1.6 if stern else 0) + (1.4 if c < 3 else 0) - 0.02 * c)
    T.put(box(x + LONG - 2, water - 9, x + LONG + 1, water - 7), 'al_iron', 3.0)                  # the motor: a low rounded hood on a thin leg
    T.put(box(x + LONG - 2, water - 9, x + LONG, water - 9), 'al_iron', 5.4)
    T.put(box(x + LONG, water - 6, x + LONG, water), 'al_iron', 2.0)


def limb(T, pts, name, step, thick=2):
    """An arm or a sleeve through (x, row) points, lit along its upper side."""
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        n = int(max(abs(xb - xa), abs(yb - ya), 1))
        for i in range(n + 1):
            a, b = xa + (xb - xa) * i / n, ya + (yb - ya) * i / n
            for k in range(thick):
                T.dot(a, b + k, name, step + 1.0 - 1.6 * k)


def rod_of(art, p, x, rail):
    """The hands and the rod's tip at pose p."""
    P = PLAN[art]
    hand = (x + 6, rail - 4)
    if p in (28, 29):                                                       # back over the shoulder
        hand = (x + 6, rail - 7)
        return hand, (x + 7 + 3 * (p == 29), rail - 21 + 2 * (p == 29))
    if p in (30, 31):
        dx, dy = P['throw'] if p == 30 else [(a + b) / 2 for a, b in zip(P['throw'], P['rest'])]
        return (x + 5, rail - 6), (x + 5 + dx, rail - 6 + dy)
    if 13 <= p <= 27:
        dx, dy = P['lift']
        k = 1 if p < 24 else 0.5
        rx, ry = P['rest']
        return (hand[0], hand[1] - 1), (hand[0] + dx * k + rx * (1 - k), hand[1] - 1 + dy * k + ry * (1 - k))
    dx, dy = P['rest']
    return hand, (hand[0] + dx, hand[1] + dy + (1 if p in (11, 12) else 0))


def angler(T, art, p, x, rail):
    """A young woman with deep brown skin, black hair tied up at the back, a red life jacket over a teal sweater."""
    mood = 'laugh' if 16 <= p <= 25 else 'look'
    T.sprite(VEST, x + 8, rail - 1, dict(V=('al_cloth_red', 7.0), v=('al_cloth_red', 5.2), D=('al_cloth_red', 3.4), b=('al_cloth_red', 2.4)))
    T.sprite(ANGLER[mood], x + 8, rail - 5, dict(l=('al_skin', 4.6), s=('al_skin', 2.9), a=('al_skin', 2.2), e=('al_hair', 0.0), o=('al_skin', 1.2), O=('al_skin', 1.7), h=('al_hair', 0.4), H=('al_hair', 2.2)))
    hand, tip = rod_of(art, p, x, rail)
    limb(T, [(x + 12, rail - 4), (hand[0] + 1, hand[1])], 'al_cloth_teal', 4.2)
    T.dot(hand[0], hand[1], 'al_skin', 4.4)
    T.dot(hand[0], hand[1] + 1, 'al_skin', 3.0)


# the older man's cup arm, 6.6 px from shoulder to hand in every pose and the elbow always below: first column from the bow, first row over the rail; P p the sleeve, f F the hand
CUPARM = {'rest': (20, 4, ['....Pp',
                           '.fP.Pp',
                           'FfpPPp',
                           '...ppp']),
          'sip': (21, 5, ['ff....',
                          '.Pp.Pp',
                          '.Pp.Pp',
                          '.PpPPp',
                          '..ppp.']),
          'toast': (20, 9, ['.f....',
                            'fF....',
                            '.Pp...',
                            '.Pp...',
                            '..Pp..',
                            '..PPPp',
                            '...ppp'])}


def older(T, art, p, x, rail):
    """An older man with fair skin and grey hair, a knitted cap and a yellow life jacket over a plum sweater, with something hot in a tin cup."""
    toast, sip = 17 <= p <= 23, p in (5, 6, 7)
    T.sprite(VEST, x + 21, rail - 1, dict(V=('al_cloth_yellow', 7.0), v=('al_cloth_yellow', 5.2), D=('al_cloth_yellow', 3.6), b=('al_cloth_yellow', 2.8)))
    T.sprite(OLDER['laugh' if 17 <= p <= 24 else 'look'], x + 21, rail - 5, dict(l=('al_skin', 9.0), s=('al_skin', 7.6), a=('al_skin', 6.6), e=('al_hair', 0.4), o=('al_skin', 5.2), O=('al_skin', 4.8), h=('al_hair', 9.0),
                                                                              H=('al_steel', 5.6), k=('al_denim', 3.0), K=('al_denim', 5.6)))
    cx, cy = (x + 19, rail - 10) if toast else (x + 21, rail - 7) if sip else (x + 19, rail - 4)
    ax, up, arm = CUPARM['toast' if toast else 'sip' if sip else 'rest']
    T.sprite(arm, x + ax, rail - up + len(arm) - 1, dict(P=('al_cloth_plum', 5.4), p=('al_cloth_plum', 3.8), f=('al_skin', 8.0), F=('al_skin', 7.0)))
    T.put(box(cx, cy, cx + 1, cy + 1), 'al_denim', 3.0)
    T.dot(cx, cy + 1, 'al_denim', 4.6)
    T.put(box(cx, cy, cx + 1, cy), 'al_steel', 9.0)
    return cx, cy


def thin(cells):
    """A line one pixel thick: no corner is filled where it steps."""
    out = []
    for c in cells:
        if out and out[-1] == c:
            continue
        while len(out) > 1 and max(abs(out[-2][0] - c[0]), abs(out[-2][1] - c[1])) <= 1:
            out.pop()
        out.append(c)
    return out


def path(points, n=60):
    """A smooth line through three or four points (a Bezier curve)."""
    out = []
    pts = np.array(points, float)
    for t in np.linspace(0, 1, n):
        q = pts
        while len(q) > 1:
            q = q[:-1] * (1 - t) + q[1:] * t
        out.append((int(np.floor(q[0][0] + 0.5)), int(np.floor(q[0][1] + 0.5))))
    return thin(out)


def tackle(im, art, p, x, rail):
    """The rod, the line and the float."""
    P = PLAN[art]
    fx, fy = P['float']
    hand, tip = rod_of(art, p, x, rail)
    sunk = False
    if p in (28, 29):
        end = (tip[0] + 5, tip[1] + 4)
        pts = [tip, (tip[0] + 3, tip[1] - 1), end]
    elif p in (30, 31):
        end = P['air'][p - 30]
        high = (min(end[1], tip[1]) - (9 if art else 5)) if p == 30 else min(end[1], tip[1]) - (8 if art else 6)
        pts = [tip, (tip[0] - 6, high), (end[0] + 3, high), end]
    elif p <= 12:
        end = (fx, fy)
        u = min(1.0, 0.4 + p / 11.0)                                               # the arc sinks until the line hangs in one easy curve
        pts = [tip, (tip[0] - 7 + 6 * u, tip[1] - 5 + 14 * u), (fx - 2 + 5 * u, fy - 15 + 12 * u), end]
        sunk = p == 12
    else:                                                                   # out of the water, empty
        hang = 12 if p < 27 else 8
        swing = {13: -7, 14: -4, 15: 1, 16: 2, 17: 0, 18: -1}.get(p, 0)
        end = (tip[0] + swing, tip[1] + hang - abs(swing) * 0.4)
        pts = [tip, (tip[0] + swing * 0.3, tip[1] + hang * 0.6), end]
    for a, b in path(pts):
        if 0 <= a < N and 0 <= b < N and (art or b > 28):
            pale = im[b, a] @ [0.299, 0.587, 0.114] < 104                       # a pale thread over dark water, a dark one over the fog
            im[b, a] = im[b, a] * 0.60 + colours('al_heron', np.array(8.4 if pale else 1.4)) * 0.40
    cane = path([hand, (hand[0] * 0.55 + tip[0] * 0.45, hand[1] * 0.45 + tip[1] * 0.55), tip])
    for i, (a, b) in enumerate(cane):
        if 0 <= a < N and 0 <= b < N and (art or b > 28):
            im[b, a] = colours('al_bark', np.array(1.4 + 2.6 * i / len(cane)))
    a, b = int(round(end[0])), int(round(end[1]))
    dip = 1 if p == 11 else 0
    if not sunk:
        for j, (name, st) in enumerate((('al_cloth_red', 5.6), ('al_cloth_white', 8.4))):
            y = b - 1 + j + dip
            if 0 <= a < N and (p > 12 or y <= fy) and (art or y > 28):
                im[y, a] = colours(name, np.array(st))
    return im


def steam(im, art, p, cup):
    """A thread of steam from the cup, leaning away from the sun."""
    cx, cy = cup
    for i in range(1, 5):
        a = cx + 1 + 0.35 * i + 0.8 * np.sin(1.3 * i - 2 * np.pi * p / 8)
        c, y = int(round(a)), cy - i
        if 0 <= y < N and 0 <= c < N:
            k = 0.55 - 0.1 * i
            im[y, c] = im[y, c] * (1 - k) + colours('al_fog', np.array(9.4)) * k
    return im


def boat(im, art, p):
    P = PLAN[art]
    x, water = P['boat'][0] + DRIFT[p], P['boat'][1]
    rail = water - 5
    B = Tones()
    inside(B, x, water)
    older(B, art, p, x, rail)
    angler(B, art, p, x, rail)
    hull(B, x, water)
    # its double, broken into strokes, fading toward us
    dark = np.zeros((N, N, 3))
    B.lay(dark)
    on = B.step >= 0
    for y in range(water + 1, min(N, water + 14)):
        src = water - int(round((y - water - 1) * 1.15))
        for c in range(N):
            s = c + int(round(1.6 * (vn(np.array(c / 9.0), np.array(y * 1.0), 1.0, 61) - 0.5) * 2))
            if 0 <= s < N and on[src, s] and vn(np.array(c / 4.0), np.array(y * 1.0), 1.0, 63) > 0.20 + 0.035 * (y - water):
                k = 0.72 - 0.035 * (y - water)
                im[y, c] = im[y, c] * (1 - k) + (dark[src, s] * 0.55 + colours('al_pewter', np.array(1.2)) * 0.45) * k
    B2 = Tones()
    inside(B2, x, water)
    cup = older(B2, art, p, x, rail)
    B2.lay(im)
    im = steam(im, art, p, cup)
    B3 = Tones()
    angler(B3, art, p, x, rail)
    hull(B3, x, water)
    B3.lay(im)
    return tackle(im, art, p, x, rail)


# ---- the heron, pose by pose

DOES = ['tall', 'tall', 'tall', 'preen', 'preen', 'preen2', 'preen2', 'preen', 'preen', 'ess', 'coil', 'coil', 'coil', 'crouch', 'crouch', 'strike', 'strike', 'fish', 'fish', 'fish', 'gulp', 'gulp', 'gulp',
        'shake', 'shake2', 'shake', 'shake2', 'ess', 'ess', 'tall', 'tall', 'tall']


def heron(im, art, p):
    x, foot, water = PLAN[art]['heron']
    T = Tones()
    rows = HERON[DOES[p]]
    low = 4 if DOES[p] == 'strike' else 0
    T.sprite(rows, x, foot + low, PLUME)
    T.lay(im)
    return im


def scene(p, art):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = (land(art), near(art))
    back, front = _STILL[art]
    back = banks(back, art, p)
    im = back.copy()
    wet = YY >= P['far']
    water = lake(art, p, back)
    fx, fy = P['float']
    water = ring(water, art, fx, fy, p - 0, 0.9)
    water = ring(water, art, fx, fy, p - 11, 0.7, life=8)
    hx, _, hw = P['heron']
    water = ring(water, art, hx + 16, hw, p - 15, 0.9, life=10, near=1)
    im[wet] = water[wet]
    im = far_stump(im, art)
    im = boat(im, art, p)
    T = Tones()
    reeds(T, art, p)
    T.lay(im)
    front.lay(im)
    im = heron(im, art, p)
    if p in (15, 16):                                                       # a few drops where the bill goes in
        D = Tones()
        for dx, dy, st in ((-3, -2, 7.6), (2, -3, 8.6), (3, -1, 9.0), (-2, 0, 8.0), (1, 0, 9.0)) if p == 15 else ((-4, -1, 7.0), (4, -2, 8.0), (2, 0, 8.6), (-2, 0, 7.6)):
            D.dot(hx + 15 + dx, hw + dy, 'al_pewter', st)
        D.lay(im)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '0E80 2280 3080 1180 2880 3680 1480 0E80 1E80 1480 2F80 3B80 1680 1C80 3280 1780 3680 4080 1A7C 2E7B 357C 1A80 1280 2080 1B84 1D84 2CAE 1C80 8480 9080 1D82 3282 3888 1E80 4480 4C80 2063 3675 3CA9 235E 3A53 407D 2380 2380 3280 2380 4D80 5280 24BD 2694 3E38 264E 3E66 43D1 28E3 5625 5921 2981 4249 46FB 2B80 3680 5080 2C91 5E6B 5E84 2C9F 469A 4B0A 2E80 1E80 2880 2E94 3A66 42ED 3080 2E80 3C80 3104 4B72 4F0F 3399 35AA 4BAA 34C2 603D 62FA 3569 2745 46B9 35EC 4411 4800 363C 50A5 534F 3680 6980 6680 3780 AB80 A780 3A80 4E80 7480 3A8B 36E9 4239 3BA1 561A 5788 3E29 4E42 4C57 3EC2 2D91 4C38 3F1A 2AAB 3963 4080 7480 6D80 40DE 5B21 5B7D 419B 46DF 4411 4529 5634 536A 45DC 602B 5F87 45FE 3BF3 44C3 4680 5580 6F80 47F4 4C07 60EA 4946 3446 5035 4A80 7F80 7480 4B09 6616 6468 4BC4 4F86 3D57 4D13 4F79 4E4F 4D80 2680 2F80 4DA5 5350 6676 4F01 5ED2 5A67 4F96 6B42 686F 52AD 5604 411C 5311 3B08 53DB 5380 6B80 9080 53C9 5859 4C58 5476 439B 47DD 5480 8A80 7C80 54CB 7053 6C75 554B 699E 69C5 5780 5080 5680 5780 6580 8280 58BA 5BBD 50AF 5A80 2E80 3080 5AD5 74F9 7037 5BD1 6C2B 650D 5D24 41A6 57CB 5F5B 63A3 58AE 6080 6080 6D80 60C7 4DB0 4D7C 60DB 7A22 7437 6380 5C80 3B80 6480 5B80 5D80 652C 6A12 500C 661C 7722 6DF6 6680 7880 8C80 6807 7F15 76EE 6880 3680 3080 6980 8180 A080 6B46 5A46 55B1 6B62 6F9F 65DE 6DDE 842F 7B4D 6F16 6D9B 5C37 7080 6680 3A80 743A 8922 7F31 752C 8335 7600 761A 75AE 6876 76DC 7D5F 8023 77C0 42FF 41C0 7A80 8880 A080 7B06 8DFA 824C 7B46 7B4A 70B6 7C80 4880 9080 7E80 7080 3880 7EB0 8E67 9EF9 8080 83D0 871D 80B5 931D 8688 8240 6600 68E0 8457 85B0 7692 8480 5A80 4480 8613 9025 7FD4 8651 96E5 8A6A 8653 831A 6B97 8668 927C A683 8680 2180 3680 8683 4B81 3681 8A80 9980 A080 8AB8 99AD 8D8F 8AC2 88A3 8ADE 8C80 9680 A980 8D15 8C16 74C2 8D71 8123 82B1 8DE6 9598 84CE 8E80 7A80 3A80 8F68 755C 7184 904A 9DC6 900D 9180 4480 2E80 9186 657C 488A 927B 9B80 AC80 958F 92DF 7AFA 9680 8880 7A80 9708 A227 9511 9758 86EF 8AF1 9880 A080 AF80 9D3A A6A5 9933 9D80 8580 3C80 9DA6 80AB 7E13 9E80 A480 B280 9F29 8EFF 9096 9F4C 99B8 84BF A080 7080 AC80 A199 7EA8 747C A1E3 8B95 8805 A378 A496 938C A38F A04A 8C71 A480 2B80 3680 A480 A980 B580 A4F1 AA8D 9AC8 A580 5C80 3DD5 A780 B280 B580 A869 AD89 A11A A9C5 7CB1 6CB6 AA80 7A80 5080 AA9F AE9F B880 AC69 8F33 879D ACD0 83F5 7453 AD86 B0E3 A466 ADF7 70BB 5508 AE34 77C0 5F28 AF57 9810 9107 AFB4 A6FD 905F B023 B223 B923 B05E 8A96 7C04 B1E3 6E73 4662 B26D AB3E 979C B2AC 9116 74AC B2FF 811D 6788 B320 B47F A71A B371 7ECD 3D4F B3F6 B3EC B980 B5D3 A07B 95D9 B680 BE80 BC80 B6A4 99D2 8970 B747 8600 5987 B75B AFD4 9C7A B780 8180 3380 B99B B7F7 A9D2 BA51 B7E5 BA33 BA70 9379 7A81 BA83 A795 9E5E BB53 98CE 6BE3 BB57 A35E 8EF8 BC7A 8A43 6938 BE57 B104 AA64 BEB8 7B58 4F55 BF06 A347 7D75 BF5E BB31 BA80 BFA4 AD34 A206 BFC7 BC74 ADDC C036 9ADD 81D2 C126 7526 4380 C14E A879 9482 C161 B459 A41E C1EE A97F 8A1A C22D 8ABB 3B96 C2C5 9336 6298 C450 ADD7 908F C4F3 BE66 BB46 C627 A584 73E5 C682 A874 7E0D C6D3 C014 B314 C718 B324 9E5F C7D4 B900 AB3A C83B 8741 57D1 C88F B1E7 93C2 C90C 9051 31C4 CA01 C171 BAEA CA80 4380 3C80 CB2E AE81 7FA0 CB32 B2F8 8BC7 CB50 B8B2 A222 CC2D ACA3 7245 CCBC BD47 AFF3 CD75 B7DF 956D CDA2 BC71 A889 CE80 A091 6B73 CF3A C49F B8DC CFB1 C0BB B23D D057 A486 599A D280 AA52 7D52 D2B0 C529 B4DF D2D7 B490 7E81 D3DD 9EC5 40DD D5C7 C398 AE42 D5EE B7FD 8860 D780 4E80 4080 D7B3 C9C5 BB20 DA80 AC80 7480 DE01 D673 BFD1 DE67 CE2C B9D2 DE80 DC80 CB80 DF80 DE80 D180 E080 A280 7080 E65E DBF3 C4A2 E97B B47D 4085 EC80 7680 5A80 EC80 E880 D880 F080 BA80 8C80 F480 C080 4380 F880 C680 9A80 F9AA E76C CC97 FA80 F280 DE80 FC80 D880 7180 FC80 D886 B689 FF80 F080 D780'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene((p + START) % BEATS, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'morning')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('al_fog', i / 10))) for t in TEXT for i in range(26, 101)) >= 4.55
    skies = {'fog': [(y, pk.shade('al_fog', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
