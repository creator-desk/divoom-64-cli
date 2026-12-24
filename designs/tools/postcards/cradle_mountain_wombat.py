"""cradle-mountain-wombat ("Dove Lake"): a wombat on the boardwalk past the old boat shed below Cradle Mountain, Tasmania, on a long January dusk; Australia, the sixth, on a 64x64 LED panel.

The picture. We crouch on the boardwalk at the north end of Dove Lake and look south-south-west. The mountain stands across the dark water, its broken dolerite crest rose where it faces the last light, slate in shade, with scree and dark scrub down to the lake. At the left stands the empty boat shed, seen from
its landward corner. The planks run past our feet, bend away and lead back to the shed through russet button grass. Three walkers have stepped to the edge of them: a grandparent, a child with both hands over a grin, and another walker with a pack.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). The wombat ambles along the planks (poses 0-3), sits down and looks up at the people (4-7), then turns about (8-9), backs up to an old post and rubs its rump on it with its eyes shut, the post giving a little (10-18, with a rest at 14-15).
Satisfied, it shows everyone its broad back (19-22) and ambles home the way it came (23-26). The child laughs behind its hands with its eyes screwed up, then drops them and grins openly. At the big tussock the wombat takes a mouthful of grass (27-28), turns round toward us chewing (29-31), and sets out along the planks once more.

How the loop closes. Nothing is swapped: the wombat walks out and back over the same planks and turns twice, once away from us and once toward us, so the last pose leads into the first. The strokes on the lake drift one whole repeat in 32 poses.

Facts, from written sources. The mountain has four named summits: Cradle Mountain 1545 m, Smithies Peak 1527 m, Weindorfers Tower 1459 m and Little Horn 1355 m. By their positions on the map, seen from the north end of the lake (about 938 m) Little Horn stands at the left (east) end and the main summit at the right (west)
end, so the right end is the higher. The shed was built in 1940 by the ranger of the time: a timber frame, shingles on walls and roof, no floor; it held boats for visitors. Wombats in Tasmania are smaller than those of the mainland; about 1 m long is a large one. No size for the shed was found: about 4 x 6 m is assumed.
In January the sun sets in the west-south-west, to the right of this view and behind the ridge, so what faces right or up has the light.

Scale. The wombat is 23 px long and 13 high where it walks, about 24 px a metre. The walkers stand about two and a half times as far away, well up the boardwalk: the grown-ups are 17 and 18 rows for 1.7 m, about 10 px a metre, and the child 12 rows for 1.15 m. The planks narrow toward them, and at least 5 rows on the face and 9 in the art
stay clear between the wombat's nose and their feet. The shed's front is 11 px for 4 m seen at a slant. The mountain is drawn about twice as high as true perspective gives.

The face. The eye is lower and the lake's far shore lies on row 35 instead of 24. The saddle and the lower end stay below the date, and the high end rises at the right of it.

New here: the ramps au_lastlight (dolerite in the last rose light) and au_deck (planks at dusk), and the helpers `coat`, `walker`, `mountain`, `lake`, `moor`, `shed`, `tussock`, `post`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cradle-mountain-wombat'
FRAMES, SPEED = 48, 200
META = {"title": "Dove Lake", "category": "nature",
        "description": "A wombat ambles along the boardwalk past the old boat shed on Dove Lake, below Cradle Mountain in Tasmania, and stops to rub its rump on a post while the walkers stand aside and wait. "
                       "#australia #wombat #pixelart"}
# the series' text pairs: light for the violet top of a sunrise or sunset, storm, dusk and night; dark for morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    'au_dusk': pk.make_ramp(['#10304C', '#1F5268', '#4C7C8C', '#9C93A0', '#DE9C9C', '#FCCFAE']),
    'au_tarn': pk.make_ramp(['#0E1A30', '#1C3448', '#365866', '#648488', '#A2B4AC', '#E6E2CC']),
    'au_darkrock': pk.make_ramp(['#121630', '#262A44', '#42465A', '#6C6A72', '#A49688', '#E0CCAA']),
    # added here: dolerite in the last light, and boardwalk planks at dusk
    'au_lastlight': pk.make_ramp(['#1C2440', '#3A4258', '#6C6470', '#A87E80', '#DE9E92', '#FCCFAE']),
    'au_deck': pk.make_ramp(['#1C2434', '#36424E', '#5C666A', '#8C9088', '#BCB6A2', '#EADCC0']),
    'au_dolerite': pk.make_ramp(['#181C38', '#30364E', '#525A6C', '#7E8288', '#B2ACA2', '#E8DAC2']),
    'au_buttongrass': pk.make_ramp(['#221E30', '#46383A', '#785A3C', '#A88648', '#D2B676', '#F4E6B8']),
    'au_gum': pk.make_ramp(['#1C2636', '#36443E', '#5C6A4C', '#8A9266', '#BEBE8E', '#EEE8C4']),
    'au_headland': pk.make_ramp(['#141A38', '#232C4A', '#38465A', '#5A6A64', '#969672', '#E0CC94']),
    'au_timber': pk.make_ramp(['#1E1628', '#3E2C36', '#6A4A40', '#9A7054', '#CAA076', '#F0D4A6']),
    'au_oldboard': pk.make_ramp(['#22202E', '#423E48', '#6C6866', '#989286', '#C6BEAA', '#F2EAD2']),
    'au_wombat': pk.make_ramp(['#1C1626', '#3A2E36', '#64524C', '#907A66', '#C0AA88', '#EADCB8']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'au_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'au_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'au_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'au_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'au_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'au_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'au_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'au_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'au_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'au_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
FINE = ('au_dusk', 'au_tarn')   # quarter steps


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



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


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


# ---- the wombat, drawn facing right. m coat, l the thigh in the light, k a strand of darker fur, r edge of an ear, d shade, D deep shade, b muzzle, E inside of an ear, e eye, n bare nose, c claws, g grass in its mouth
BODY = ['....mmmmmmmm...........',
        '..mmmmmmmmmmmm.r.rr....',
        '.mmmmmmmmmmmmmmrrrEr...',
        'mmmmkkmmmmmmkkmmmmmmmm.',
        'mmmmmmmmmmmmmmmmmmemmnn',
        'mmmmmmmkkmmmmdmmmmmmbnn',
        'dmmmmmmmmmmmmdmmmmmbbbb',
        'dmmmmkdmmmmmmmdmmmbbbbb',
        'ddmmmddddmmmmmmddddbbb.',
        '.dddddDDDDDdddddDDd....']
SIT = ['..........r.rr....',
       '.........rrrEr....',
       '.......mmmmmmmmm..',
       '.....mmmmmmmmemnn.',
       '....mmmmmmmmmmmnn.',
       '...mmmmkkmmmmmbbb.',
       '..mmmmmmmmmdmmbbb.',
       '.mmmmmmmmmmmddd...',
       '.mmmkkmmmmmmmmm...',
       'mmmmmmmmdmmmmmm...',
       'mmmmmmmmmdmmmmm...',
       'mmmmmmmmmdmdmmm...',
       'dmmmmmmmddDDdmm...',
       'ddcccdccDDD.mccc..']
HALF = ['.............r.rr....',
        '........mmmmrrrEr....',
        '.....mmmmmmmmmmmmm...',
        '...mmmmmmmkkmmmmemnn.',
        '..mmmmmmmmmmmmmmmmnn.',
        '.mmmkkmmmmmmdmmmbbbb.',
        '.mmmmmmmmmmmdmmmbbbb.',
        'mmmmmmmmkkmmmddddb...',
        'mmmmmmmmdmmmmmm......',
        'dmmmmmmddDDmmmm......',
        'ddmmmmmdDDDDdmmm.....',
        '.dcccddcc...mccc.....']
# turning: seen half from behind, and from behind, its ears over a square rump
HIND34 = ['....mmmmm..r.rr...',
          '..mmmmmmmmrrrrrr..',
          '.mmmmmmmmmmmmmmmm.',
          '.mmmmkkmmmmmmmmmm.',
          'mmmmmmmmmkkmdmmmmn',
          'mmmkkmmmmmmmdmmmbn',
          'mmmmdmmmmmmmmdmbbb',
          'mmmmdmmmmkkmmddbb.',
          'dmmmmdmmmmmmmdd...',
          'ddmmmdDmmmmmmdd...',
          '.mmmm.DmmmmDdmm...',
          '.mmmm..mmmm.dmm...',
          '.dccd..dccd.......']
HIND = ['..rr.....rr..',
        '..rrmmmmmrr..',
        '.mmmmmmmmmmm.',
        '.mmmkkmmmmmm.',
        'mmmmmmmmkkmmm',
        'mmmmmmmmmmmmm',
        'mmkkmmdmmmmmm',
        'mmmmmmdmmkkmm',
        'mmmmmmdmmmmmm',
        'dmmmmddmmmmmd',
        '.mmmmdDdmmmm.',
        '.mmmm...mmmm.',
        '.dccd...dccd.']
# turning toward us: the broad flat face with its bare nose, a tuft of grass in its mouth
FORE34 = ['...mmmmm............',
          '.mmmmmmmm.rr...rr...',
          '.mmmkkmmmmErmmmrE...',
          'mmmmmmmmmdmmmmmmmm..',
          'mmmmmmkkmdmmmmmmmm..',
          'mmkkmmmmmdmemmmmem..',
          'mmmmmmmmmdmbbbbbmm..',
          'dmmmmkkmmdmbnnnbbm..',
          'dmmmmmmmmddbbnnbbmg.',
          'ddmmmmmmmmddbbbgggg.',
          '.dDDDDDmmmmDddggd..g',
          '..DD...mmmm..mmmmg..',
          '.......cccc..cccc...']
FORE = ['...mmmmmmmm....',
        '.rrmmmmmmmmrr..',
        '.Ermmmmmmmmrd..',
        'mmmmmmmmmmmmmm.',
        'mmkmmmmmmmmkmm.',
        'mmmemmmmmmemmm.',
        'mmmmmbbbbmmmmm.',
        'mmmmbbnnnbbmmm.',
        'mdmmbbnnnbbmdm.',
        'mmddmbbbbbgggg.',
        '.mmmddbbbdggmmg',
        '.mmmm.DDD.mmmm.',
        '.cccc.....cccc.']
# its rump against a post, eyes shut with pleasure
RUB = ['.........rr...rr.',
       '...mmmmmmErmmmrE.',
       '.mmmmmmmmmmmmmmm.',
       '.mmmkkmmmdmmmmmmm',
       'mmmmmmmmmdmDDmDDm',
       'mmmmmmkkmdmmbbbmm',
       'mmkkmmmmmdmbbbbbm',
       'mmmmmmmmmdmbnnnbm',
       'dmmmmkkmmddbnnnbb',
       'ddmmmmmmmmddbbbbd',
       '.dDDDDDmmmmDddddd',
       '..DD...mmmm..mmmm',
       '.......cccc..cccc']
TONE = dict(l=5.3, D=1.2, d=2.3, m=4.2, k=3.5, r=5.4, b=5.7, E=2.0, e=0, n=0.3, c=5.0)
RIM = 7.6


def coat(rows, x0, foot, flip=False):
    """A drawing of the wombat as {(x, y): (ramp, step)}, with the last light along every edge that faces up and, more weakly, along the edge toward the west at the right."""
    w = max(map(len, rows))
    rows = [r.ljust(w, '.') for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    at = lambda i, j: rows[j][i] if 0 <= i < w and 0 <= j < len(rows) else '.'      # noqa: E731
    out = {}
    for j in range(len(rows)):
        for i in range(w):
            c = at(i, j)
            if c == '.':
                continue
            if c == 'g':
                out[(x0 + i, foot - len(rows) + 1 + j)] = ('au_buttongrass', 5.4 + (i + j) % 2)
                continue
            s = TONE[c] - (1.1 * (j / len(rows) + 0.22 * (float(_hash(i // 2, j // 2, 7)) - 0.5)) if c in 'mk' else 0)
            if c in 'mkr' and j < len(rows) - 3:
                if at(i, j - 1) == '.':
                    s = 6.6 if c == 'r' else RIM if i > w * 0.12 else 6.4
                elif at(i + 1, j) == '.':
                    s += 1.4
            if c == 'n' and at(i, j - 1) != 'n' and at(i - 1, j) != 'n':                           # a bare, damp nose
                s = 2.6
            out[(x0 + i, foot - len(rows) + 1 + j)] = ('au_wombat', s)
    return out


def leg(out, x, foot, up, far):
    """One short stout leg, a claw's length wider at the sole; the far ones are narrower."""
    for r in range(4):
        for i in range(3 if far else 4):
            y = foot - 3 - up + r
            s = (1.5 if far else 3.6) - (0.7 if i == 0 else 0)
            if r == 3 and i >= 2:
                s = 2.6 if far else 5.0
            q = (x + i + (1 if r == 3 else 0), y)
            if far and q in out:
                continue
            out[q] = ('au_wombat', s)


STRIDE = {0: (3, 0), 1: (0, 0), 2: (-3, 0), 3: (0, 1)}


def walker(x0, foot, phase, flip=False, bite=0):
    """The wombat walking: hind and fore feet move in diagonal pairs, three poses on the ground and one in the air, and the back rolls: the rump sinks as the shoulders rise."""
    roll = {0: (0, 0), 1: (1, 0), 2: (0, 0), 3: (0, 1)}[phase % 4]
    w = 23
    out = {}
    for (x, y), v in coat(BODY, 0, foot - 3).items():
        dy = roll[0] if x < 7 else roll[1] if x > 14 else 0
        out[(x, y + dy + (bite if x > 14 else bite // 2 if x > 11 else 0))] = v
    if any(roll) or bite:                                                  # close the hairline a rolled half leaves
        for x in range(w):
            ys = [y for (a, y) in out if a == x]
            for y in range(min(ys), max(ys)):
                out.setdefault((x, y), ('au_wombat', 3.2))
    a, b = STRIDE[phase % 4], STRIDE[(phase + 2) % 4]
    leg(out, 5 + b[0] * 2 // 3, foot, b[1], True)
    leg(out, 13 + a[0] * 2 // 3, foot, a[1], True)
    leg(out, 3 + a[0], foot, a[1], False)
    leg(out, 11 + b[0], foot, b[1], False)
    return {(x0 + (w - 1 - x if flip else x), y): v for (x, y), v in out.items()}


# ---- the walkers, facing left toward the wombat. Upper case: the shaded side
GRAN = ['..hhhh..',
        '.hhhhhh.',
        '.ssshhh.',
        '.sesShh.',
        'nsssSh..',
        '.mmsS...',
        '..sSS...',
        '.jjjJPP.',
        'jjjjJPPP',
        'jjjjJPPP',
        'jJjjJPPP',
        'jJjjJPPp',
        'sJjjJPp.',
        '.tttTT..',
        '.tt.TT..',
        '.tt.TT..',
        'bbb.bbb.']
TALL = ['..hhhh..',
        '.hhhhhh.',
        '.ssshhh.',
        '.sesShh.',
        'nsssShh.',
        '.mmsS...',
        '..sSS...',
        '.jjjJPP.',
        'jjjaaPPP',
        'jjjaaPPP',
        'jjjaaPPP',
        'jjjaaPPP',
        '.jjzzPPp',
        '.jjzzPp.',
        '.jjjJJ..',
        '.tt.TT..',
        '.tt.TT..',
        'bbb.bbb.']
KID = ['.hhhhhh.',
       'hhsssshh',
       'hseSseSh',
       '.mssSm..',
       '.swwsS..',
       '.jjjjJ..',
       'jjjjjJJ.',
       'jjjjjJJ.',
       's.jjjJs.',
       '..tt.TT.',
       '..tt.TT.',
       '..bb.bb.']
KID_HUSH = KID[:3] + ['.szzzzS.', '.zzszzJ.', 'jjJjjJJJ', 'jJjjjjJJ', '.jjjjJJ.', '.jjjjJJ.'] + KID[9:]      # both hands over its mouth
KID_LAUGH = KID_HUSH[:2] + ['hsmSsmSh'] + KID_HUSH[3:]                       # and its eyes screwed up
INK_GRAN = {'h': ('au_hair', 8.6), 's': ('au_skin', 4.6), 'S': ('au_skin', 3.4), 'n': ('au_skin', 5.2), 'e': ('au_hair', 0), 'm': ('au_skin', 3.0), 'j': ('au_cloth_rust', 5.0), 'J': ('au_cloth_rust', 3.4),
            'P': ('au_cloth_teal', 3.4), 'p': ('au_cloth_teal', 2.2), 't': ('au_denim', 3.4), 'T': ('au_denim', 2.2), 'b': ('au_timber', 2.2)}
INK_TALL = {'h': ('au_hair', 1.6), 's': ('au_skin', 7.6), 'S': ('au_skin', 6.6), 'z': ('au_skin', 7.6), 'a': ('au_cloth_teal', 3.2), 'n': ('au_skin', 8.0), 'e': ('au_hair', 0), 'm': ('au_skin', 5.8), 'j': ('au_cloth_teal', 5.0), 'J': ('au_cloth_teal', 3.4),
            'P': ('au_cloth_plum', 4.4), 'p': ('au_cloth_plum', 3.0), 't': ('au_timber', 4.4), 'T': ('au_timber', 3.0), 'b': ('au_hair', 1.0)}
INK_KID = {'h': ('au_hair', 0.9), 's': ('au_skin', 4.8), 'S': ('au_skin', 3.8), 'z': ('au_skin', 6.9), 'e': ('au_hair', 0), 'w': ('au_cloth_white', 8.0), 'j': ('au_cloth_yellow', 5.6), 'J': ('au_cloth_yellow', 4.0),
           'm': ('au_skin', 2.6), 't': ('au_denim', 3.0), 'T': ('au_denim', 2.0), 'b': ('au_cloth_red', 4.4)}


# ---- the plan of each version. One camera looks level to the south: a point x metres to the right and z metres off stands in column 32 + F x / z, its foot in row hor + F eye / z
F = 64.0
PLAN = {
    True: dict(hor=24, eye=1.56, sky=[(0, 1.2), (6, 2.6), (12, 4.2), (18, 6.2), (24, 7.6)], walk=61, folk=40,
               crest=[(0, 18.5), (3, 16.5), (5, 14.6), (7, 11.8), (9, 11.4), (11, 13.8), (13, 14.8), (15, 11.6), (16, 9.2), (18, 8.4), (20, 9.6), (19, 11.6), (23, 14.4), (26, 16.4), (29, 17.2), (32, 16.2), (34, 13.6), (36, 11.8),
                      (38, 7.8), (40, 6.6), (42, 8.4), (44, 7.2), (47, 4.4), (50, 4.0), (52, 6.2), (55, 7.0), (57, 9.8), (60, 12.0), (64, 14.6)],
               shed=0, drop=0.0),
    False: dict(hor=35, eye=1.217, sky=[(0, 0.6), (14, 1.7), (25, 3.0), (29, 5.2), (35, 7.4)], walk=63, folk=46,
                crest=[(0, 31), (8, 29), (16, 28), (19, 26.4), (21, 27.6), (22, 28.4), (24, 26.4), (26, 25.2), (28, 26.4), (30, 29.0), (33, 30.8), (36, 30.4), (39, 28.4), (41, 27.0), (44, 28.0),
                       (47, 26.6), (52, 26.0), (55, 22.4), (57, 20.0), (60, 18.8), (62, 21.0), (64, 22.0)],
                shed=10, drop=0.0),
}
BANK = {True: [(0, 28), (23, 30.4), (28, 31.6), (36, 33.0), (46, 34.4), (64, 35.6)], False: [(0, 38), (23, 40.4), (28, 41.0), (36, 41.8), (46, 42.6), (64, 43.2)]}      # the near water's edge
PATH = [(-7, 2.85), (-3, 2.85), (-0.6, 2.85), (0.5, 2.95), (1.25, 3.35), (1.62, 4.1), (1.75, 5.2), (1.7, 6.4), (1.3, 7.8), (0.3, 9.4), (-1.2, 11.0), (-2.6, 12.4), (-4.4, 13.6)]      # the boardwalk's middle, in metres
WIDE = 0.72                                         # half its width


def sky(T, art):
    P = PLAN[art]
    glow = np.exp(-(((XX - 66) / 26.0) ** 2 + ((YY - P['hor'] + 6) / 7.0) ** 2))
    st = sky_steps(P['sky'], YY) + 1.2 * glow
    T.put(YY < P['hor'] + 1, 'au_dusk', whole(st, 4))
    if art:                                                                # two thin drifts of cloud that still hold the light
        for i, (x, y, a, b) in enumerate([(25, 3.6, 9, 0.8), (6, 6.4, 6, 0.7), (30, 8.8, 5, 0.6)]):
            u = (XX - x) / a
            on = np.abs(YY - y - 0.05 * (XX - x)) < b * np.sqrt(np.clip(1 - u * u, 0, 1)) * (0.5 + vn(XX / 3.0, 0 * XX, 1.0, 40 + i))
            T.put(on, 'au_dusk', whole(np.maximum(st + 2.4, 7.0) - 0.8 * (YY > y), 4))


def crest_rows(art):
    """The skyline's row at each column: blocks of columns of unlike width, each ending at its own height, so that the ridge is broken."""
    P = PLAN[art]
    x = np.arange(N) + 0.5
    block = np.floor(x / 1.7 + 1.1 * vn(x / 3.0, 0 * x, 1.0, 11))
    return np.round(curve(P['crest'], x) + 2.4 * (_hash(block, 0 * block, 23) - 0.55) + 0.5 * (_hash(x, 0 * x, 5) - 0.5))


def mountain(T, art):
    P = PLAN[art]
    top = crest_rows(art)[None, :] * np.ones((N, 1))
    smooth = curve(P['crest'], XX + 0.5)
    on = (YY >= top) & (YY <= P['hor'])
    d = YY - smooth
    tall = P['hor'] - smooth                                               # how much mountain stands under the crest here
    cliff = np.clip(0.52 * tall, 2.5, 9.5) + 2.2 * (vn(XX / 2.6, 0 * XX, 1.0, 31) - 0.5)
    # upright columns of unlike width: a lit side toward the west, a dark joint
    rib = vn(XX / 1.45 + 0.10 * YY, YY / 9.0, 1.0, 17)
    left = np.roll(smooth, 1, 1)
    slope = np.clip((smooth - left) * 1.0, -1.5, 1.5)                      # ground falling to the right looks at the last light
    st = 4.0 + 3.6 * (rib - 0.5) + 0.75 * slope - 0.16 * np.maximum(d, 0)
    T.put(on, 'au_dolerite', whole(st, 2))
    high = np.clip((tall - 0.35 * tall.max()) / (0.5 * tall.max()), 0, 1)
    glow = on & (d < (0.25 + 0.45 * high) * cliff) & (rib + 0.22 * slope > 0.62 - 0.12 * high)
    T.put(glow, 'au_lastlight', whole(st + 0.9 + 1.1 * high - 0.14 * np.maximum(d, 0), 2))
    # scree: fans that spread from the gullies, paler and smoother than the cliff
    fan = on & (d > cliff)
    T.put(fan, 'au_dolerite', whole(3.5 + 1.8 * (vn(XX / 2.0 + 0.55 * YY, YY / 5.0, 1.0, 19) - 0.5) - 0.06 * d, 2))
    # dark scrub climbs from the lake in tongues
    scrub = on & (YY > P['hor'] - 0.26 * tall - 3.0 * vn(XX / 3.6, 0 * XX, 1.0, 37) + 0.4)
    T.put(scrub, 'au_headland', whole(2.2 + 1.8 * (vn(XX / 1.7, YY / 1.3, 1.0, 41) - 0.4), 2))


def bank(art):
    """The row of the near water's edge at each column."""
    return curve(BANK[art], XX + 0.5) + 1.1 * (vn(XX / 3.0, 0 * XX, 1.0, 51) - 0.5)


def lake(T, art, p):
    """Tea-dark water, almost still. It holds the pale sky, and the crest upside down in a bluer, lighter tone than the rock, broken from the second row on."""
    P = PLAN[art]
    on = (YY > P['hor']) & (YY < bank(art))
    d = YY - P['hor']
    slide = np.round((_hash(YY, 0 * YY, 61) - 0.5) * np.minimum(d, 5) * 0.9 + 0.8 * np.sin(2 * np.pi * (p / 32.0 + _hash(YY, 0 * YY + 3, 62))) * (d > 2))
    cols = np.clip(XX + slide, 0, N - 1).astype(int)
    up = P['hor'] - 1.9 * (d - 0.5)                                        # shortened about two to one
    rock = up > crest_rows(art)[cols]
    rock = tidy(rock)
    lit = rock & (up < crest_rows(art)[cols] + 3)                           # the last light on the summits comes back as a dull violet
    st = np.where(rock, 2.7 + 0.06 * d, 5.6)
    st = st + 0.9 * (pvn(XX / 8.0 + p / 8.0, YY * 1.0, 4, 63) - 0.5)
    T.put(on, 'au_tarn', whole(st, 4))
    T.put(on & lit & (d > 4), 'au_dusk', whole(4.7 + 0.5 * (pvn(XX / 8.0 + p / 8.0, YY * 1.0, 4, 63) - 0.5), 4))
    T.put(on & (d < 1.5), 'au_tarn', whole(4.6 + 0 * d, 4))                # a pale line where lake and shore meet
    for y, x, w in ((6, 25, 6), (5, 30, 4)):       # calm level strokes of the rose sky
        s = 0.5 + 0.5 * np.sin(2 * np.pi * (p / 32.0 + y * 0.17))
        T.put(on & (d == y) & (XX >= x) & (XX < x + w), 'au_dusk', whole(5.0 + 1.3 * s + 0 * d, 4))


def moor(T, art):
    """Peat and button grass between the shore and our feet, russet and moss gold, with the boardwalk crossing it."""
    P = PLAN[art]
    on = (YY >= bank(art)) & (YY > P['hor'])
    z = F * P['eye'] / np.maximum(YY + 0.5 - P['hor'], 0.3)
    x = (XX + 0.5 - 32) * z / F
    n = vn(XX / 3.4, YY / 1.5, 1.0, 71)
    far = np.clip((bank(art) + 13 - YY) / 13.0, 0, 1)                         # paler toward the water, dark where the wombat walks
    st = 1.9 + 1.7 * far + 1.3 * (n - 0.5)
    T.put(on, 'au_buttongrass', whole(st, 2))
    T.put(on & (vn(XX / 9.0, YY / 1.6, 1.0, 73) > 0.52), 'au_gum', whole(st + 0.1, 2))
    T.put(on & (YY < bank(art) + 1), 'au_darkrock', whole(3.0 + 2.6 * (_hash(np.floor(XX / 2), 0 * XX, 75) - 0.4), 2))
    # the boardwalk: each pixel's nearest point on its middle line
    pts = np.array(PATH, float)
    seg = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])
    t = np.linspace(0, seg[-1], 500)
    line = np.stack([np.interp(t, seg, pts[:, i]) for i in (0, 1)], 1)
    for _ in range(12):
        line[1:-1] = (line[:-2] + 2 * line[1:-1] + line[2:]) / 4
    k = np.argmin((x[..., None] - line[:, 0]) ** 2 + (z[..., None] - line[:, 1]) ** 2, axis=2)
    away = np.hypot(x - line[k, 0], z - line[k, 1])
    walk = on & (away < WIDE) & (YY > P['hor'] + 2)
    size = 0.19 * (line[:, 1] / 2.85) ** 1.25                               # planks: gathered a little with distance, or they would be finer than a pixel
    plank = np.floor(np.concatenate([[0], np.cumsum(np.diff(t) / size[1:])]))[k]
    tone = 4.6 + 1.5 * (_hash(plank, 0 * plank, 81) - 0.5) + 0.06 * np.minimum(z - 3, 4)
    T.put(on & shifted(walk, 0, 1) & ~walk, 'au_buttongrass', whole(1.0 + 0.25 * np.minimum(z, 7), 2))
    T.put(walk, 'au_deck', whole(tone, 2))
    side = (plank != shifted_(plank, 1)) & (x < 0.28) & (z < 3.6)             # joints: upright where the walk passes us, level where it leads away
    level = (plank != np.roll(plank, 1, 0)) & (x >= 0.75) & (z < 5.6)
    T.put(walk & (side | level), 'au_deck', whole(tone - np.where(side, 1.6, 1.1), 2))
    T.put(walk & ~shifted(walk, 0, 1) & (x < 0.9), 'au_deck', whole(tone + 1.3, 2))    # the far edge takes the sky
    return walk


def shifted_(a, dx):
    """An array moved dx columns to the right, its first columns repeated."""
    out = a.copy()
    out[:, dx:] = a[:, :-dx]
    return out


def shed(T, art):
    """The old boat shed from its landward corner: the shingled gable with its two openings looks right, over the water; the long side wall is in shade."""
    y = PLAN[art]['shed']
    wall = poly([(1, 22.6 + y), (12, 21.4 + y), (12, 30.4 + y), (1, 29.6 + y)])
    front = poly([(12, 21.4 + y), (17.6, 16.6 + y), (23, 22.4 + y), (23, 30 + y), (12, 30.4 + y)])
    roof = poly([(0, 23.0 + y), (5, 17.0 + y), (18.4, 15.6 + y), (17.6, 17.6 + y), (12.6, 22.4 + y)])
    r = _hash(np.floor((XX + 2 * (YY % 2)) / 3), YY, 91)
    T.put(wall, 'au_oldboard', whole(2.4 + 1.0 * (_hash(XX, 0 * XX, 92) - 0.5), 2))
    T.put(front, 'au_oldboard', whole(5.0 + 1.4 * (_hash(XX, np.floor(YY / 3), 93) - 0.5), 2))
    big = box(14, 24 + y, 16, 30 + y)
    small = box(19, 24 + y, 20, 30 + y) | box(20, 25 + y, 20, 30 + y)
    T.put(front & big, 'au_darkrock', whole(0.8 + 0.0 * XX, 2))
    T.put(front & small, 'au_darkrock', whole(2.6 + 0.0 * XX, 2))
    T.put(roof, 'au_oldboard', whole(4.0 + 1.7 * (r - 0.5), 2))
    T.put(roof & ~shifted(roof, 0, 1), 'au_oldboard', 6.6)
    edge = front & (~shifted(front, 0, 1) | ~shifted(front, -1, 0) & (YY < 23 + y))
    T.put(edge & (XX > 16), 'au_oldboard', 7.4)
    T.put(front & (XX == 12), 'au_oldboard', 3.4)


def scrub(T, art):
    """Bushes at the shed's foot, one across half of the narrow opening, and the stones in front of it."""
    y = PLAN[art]['shed']
    for x, foot, w, h, s in ((21.5, 31.0, 3.4, 4.4, 3), (4, 31.4, 5, 3.4, 5), (-1, 31, 3.6, 7, 7)):
        u, v = (XX + 0.5 - x) / w, (foot + y - YY - 0.5) / h
        on = (np.hypot(u, v) + 0.7 * (vn(XX / 1.5, YY / 1.5, 1.0, 100 + s) - 0.5) < 0.95) & (v > 0)
        on = tidy(on)
        T.put(on, 'au_gum', whole(1.6 + 2.4 * v + 0.9 * u + 1.6 * (vn(XX / 1.3, YY / 1.3, 1.0, 110 + s) - 0.5), 2))
    for x, r, w, s in ((13, 31, 3, 4.6), (17, 31, 2, 5.6), (15, 32, 4, 5.0), (24, 31, 3, 5.4), (20, 32, 3, 4.2), (27, 32, 2, 4.8)):
        T.put(box(x, r + y, x + w - 1, r + y), 'au_dolerite', s)
        T.put(box(x, r + y + 1, x + w - 1, r + y + 1) & (YY >= bank(art)), 'au_darkrock', 1.6)


def tussock(T, x, foot, w, h, seed, tone=3.4):
    """A clump of button grass: a solid mop, dark at the root, with long blades of unlike length that spring out of it, arch over and hang; russet, a little gold toward the west."""
    rng = np.random.default_rng(seed)
    u = (XX + 0.5 - x) / (0.40 * w)
    v = (foot + 0.5 - YY) / (0.62 * h)
    st = tone - 1.8 + 1.2 * np.clip(v, 0, 1) + 1.0 * (vn((XX - x) / (0.8 + 0.7 * np.clip(v, 0, 1)), YY / 4.0, 1.0, seed) - 0.5)
    T.put((v > 0) & (np.abs(u) ** 2.2 + np.clip(v, 0, 9) ** 2.2 < 1), 'au_buttongrass', whole(st, 2))
    n = int(w * 0.85)
    for i in rng.permutation(n):
        a = (i + rng.uniform(0.1, 0.9)) / n * 2 - 1                        # where it leans: -1 left, 1 right
        long = h * rng.uniform(0.75, 1.05) * (1 - 0.22 * abs(a))
        reach = a * 0.62 * w * rng.uniform(0.8, 1.05)
        hang = 0.62 * abs(a) ** 1.5                                        # the outer blades bend back to the ground
        s = tone + rng.uniform(-1.1, 1.0) + 0.5 * a
        last = None
        for t in np.linspace(0, 1, int(h * 5)):
            px, py = int(np.floor(x + 0.16 * w * a + reach * t ** 1.4)), int(np.floor(foot - long * (t * (1 + hang) - hang * 1.35 * t ** 2.6)))
            if (px, py) != last:
                T.dot(px, py, 'au_buttongrass', s - 0.9 + 1.7 * t)
                last = (px, py)


# pose by pose: the wombat's place (its left column), drawing and direction
STEP = 3
PLACE = {p: (5 + STEP * p, 'walk', p + 1, False) for p in range(4)}
PLACE.update({4: (14, 'half', 0, False), 5: (13, 'sit', 0, False), 6: (13, 'sit', 0, False), 7: (14, 'half', 0, False), 8: (14, 'fore34', 0, False), 9: (17, 'fore', 0, False)})
PLACE.update({p: (19 + (k == 2), 'rub', k, True) for p, k in zip(range(10, 19), (0, 1, 2, 1, 0, 0, 1, 2, 1))})      # up and down the post, with a rest at 14-15
PLACE.update({19: (17, 'hind34', 0, True), 20: (19, 'hind', 0, False), 21: (19, 'hind', 0, False), 22: (16, 'hind34', 0, True)})
PLACE.update({23 + i: (12 - STEP * i, 'walk', i, True) for i in range(3)})
PLACE.update({26: (5, 'walk', 1, True), 27: (5, 'bite', 1, True), 28: (5, 'bite', 1, True), 29: (6, 'fore34', 0, True), 30: (8, 'fore', 0, False), 31: (7, 'fore34', 0, False)})
POST = 34                                                                   # the post's left column


def animal(p, foot):
    x, kind, k, flip = PLACE[p]
    if kind == 'walk':
        return walker(x, foot, k, flip)
    if kind == 'bite':
        return walker(x, foot, k, flip, bite=2)
    if kind == 'rub':                                                      # the rump slides down the post and up again, the head stays where it is
        out = coat(RUB, x, foot, flip)
        low = {}
        for (a, y), v in out.items():
            low[(a, y + (k if a > x + 8 and y < foot - 3 else 0))] = v
        return low
    return coat({'half': HALF, 'sit': SIT, 'hind34': HIND34, 'hind': HIND, 'fore34': PLAIN34 if p == 8 else FORE34, 'fore': PLAIN if p == 9 else FORE}[kind], x, foot, flip)


SHAKE = (11, 12, 15, 16, 19, 20)                                     # the child's shoulders while it laughs


def folk(T, art, p):
    """Three walkers who have stepped to the edge of the planks: a grandparent, a child with both hands over a grin, another walker behind."""
    foot = PLAN[art]['folk']
    x = 39
    for dx, w, dy in ((x + 2, 6, 1), (x + 8, 8, 1), (x + 16, 7, 0)):
        T.lift(box(dx, foot + dy, dx + w, foot + dy) & T.isa('au_deck', 'au_buttongrass', 'au_gum'), -1.4)
    T.sprite(TALL, x + 16, foot - 1, INK_TALL)
    T.sprite(GRAN, x + 8, foot, INK_GRAN)
    hush = not 22 <= p <= 27
    rows = KID if not hush else KID_LAUGH if 11 <= p <= 21 else KID_HUSH
    T.sprite(rows[:7] + rows[6:] if p in SHAKE else rows, x, foot + 1, INK_KID)      # shoulders and head go up a row


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        mountain(T, art)
        _STILL[art] = T
    return _STILL[art]


CLUMPS = {True: [(29, 38, 8, 5, 1, 3.2), (11, 40, 9, 5, 3, 3.2), (22, 45, 9, 6, 4, 3.0), (3, 47, 9, 6, 5, 3.6), (63, 50, 9, 8, 6, 3.4)],
          False: [(28, 46, 8, 5, 1, 3.4), (12, 47, 9, 5, 3, 3.4), (3, 51, 9, 6, 5, 3.6), (63, 55, 8, 7, 6, 3.4)]}
NEAR = {True: [(2, 63, 13, 11, 11, 4.2), (61, 64, 11, 8, 12, 4.0)], False: [(2, 64, 13, 10, 11, 4.2), (61, 65, 11, 8, 12, 4.0)]}


PLAIN34 = [r.replace('g', '.') if j != 9 else r.replace('gggg', 'b...') for j, r in enumerate(FORE34)]
PLAIN = [r[:14].replace('gggg', 'bdmm').replace('gg', 'dm') + '.' for r in FORE]


def post(T, art, p):
    """A weathered post bolted to the planks; it gives a little when somebody leans on it."""
    foot = PLAN[art]['walk'] - 4
    lean = {11: 1, 12: 2, 13: 1, 16: 1, 17: 2, 18: 1}.get(p, 0)
    for y in range(foot - 12, foot + 1):
        dx = min(lean, (foot - y) // 5)
        for i, st in enumerate((3.0, 4.4, 6.2)):
            if y == foot - 12 and i == 0:
                continue                                                   # its top is worn to a slant
            T.dot(POST + i + dx, y, 'au_oldboard', st + (1.2 if y <= foot - 11 else 0) - (2.2 if y == foot else 0) - (1.4 if y in (foot - 9, foot - 4) and i >= 1 else 0))


def scene(p, art):
    P = PLAN[art]
    T = still(art).copy()
    lake(T, art, p)
    moor(T, art)
    shed(T, art)
    scrub(T, art)
    for c in CLUMPS[art]:
        tussock(T, *c)
    folk(T, art, p)
    post(T, art, p)
    body = animal(p, P['walk'])
    xs = [x for (x, y) in body if y >= P['walk'] - 1]
    T.lift(box(min(xs) - 1, P['walk'], max(xs) + 1, P['walk'] + 1), -1.8)       # its shade on the planks
    for (x, y), (ramp, s) in body.items():
        T.dot(x, y, ramp, s)
    for c in NEAR[art]:
        tussock(T, *c)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dusk')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('au_dusk', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
