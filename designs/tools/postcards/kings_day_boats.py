"""kings-day-boats: a streamer let go from a bridge settles on a dog's paper ruff, a trumpeter breathes it in with a very deep breath, and the next note comes out as a streamer; Amsterdam, the opener of the Netherlands, for 27 April 2028, on a 64x64 LED panel.

The picture. Noon on a green-black canal between brick quays. Four small open boats lie side by side and nose to tail: a navy one with a trumpeter and a drummer, a green one with two people and paper cups of lemonade, a white one with a dog at the bow, a child in a life jacket and somebody at the tiller, a varnished one with somebody who waves with both arms. On the low stone bridge at the left somebody in amber lets streamers go. Young elms, and on the art version a pale hint of gables. The orange is of four kinds (tangerine, amber, vermilion and coral), broken by denim, white and teal.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A white streamer with orange stripes floats down from the bridge, lies over the dog's nose for one beat and settles on its ruff like one more frill. Just above, the trumpeter takes a very deep breath for the big note, and the streamer goes up into the bell. The trumpet goes up, the note comes out as the streamer, and it flies to the bridge. The last note pushes the boats against each other by one pixel, the cups go up and the child waves at the bridge.

How the loop closes. The one on the bridge catches the streamer, holds it over the parapet and lets go of it again. Nothing is used up. A loose orange ribbon sinks behind the white boat meanwhile.

The face. The same boats and people at the same size, five to eight rows lower. The clock and the date stand on open noon sky between the head on the bridge and the elm, with the dark text pair, and nothing changes at columns 10-54 above row 28. The streamer flies only at columns 0-9 there. The art version lifts quay and boats and opens more water below.

Facts, each from a page that was read. I amsterdam on King's Day: 27 April, orange from head to toe, thousands of decorated boats on the canals, bridges as the place to watch them. I amsterdam on the rules for boats that day: at most 10 metres long, 6 kilometres an hour, no amplified music, so the music here is a trumpet and a drum. I amsterdam on boating: the clearance under bridges is usually less than two metres. IamExpat: elms line the canals and drop their seeds in spring. The FCI breed standard of the Drentsche Patrijshond: white with brown markings, brown ears, a bushy tail, 58 to 63 cm at the withers for dogs and 55 to 60 for bitches. A design report for the quay at Prinsengracht 320, made for the city of Amsterdam: its top lies 1.0 to 1.9 m above NAP and the water 0.4 m below it, so the wall stands 1.4 to 2.3 m over the water. Statistics Netherlands: at 19 years men were 182.9 cm and women 169.3 cm tall. A boat24 listing: an open canal sloop 4.75 m long. The American NHANES III survey: sitting height 91.9 cm for men and 85.5 cm for women.

Sizes, at about 10.5 px to the metre: a standing adult is 18 to 19 px, a seated one 9 to 10. The white boat is 44 px, 4.2 m, a little short. The quay stands 18 px (1.7 m) over the water on the face and 20 px (1.9 m) on the art version. The bridge's opening is 14 and 15 px high, 1.3 and 1.4 m.

Where it departs from them. Heads are 7 to 8 px, about three times life, or they would be dots; so the seated people are 12 rows high over the gunwale. The dog is about twice its size and its ruff is wider than a real one. The streamer is two pixels, 20 cm, wide. The boats behind are drawn as large as those in front, and boats and people are cut off only at the frame. The canal is squeezed: no page with its width in metres could be opened.

Set here for the series: the two text pairs, the ramps `nl_*` listed below as new, the dark pair on nl_noonsky; `stack`, `arm`, `torso`, `head`, `hull`, `mirror`, `crown`, `curl` and the seven heads.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kings-day-boats'
FRAMES, SPEED = 48, 200
META = {"title": "King's Day", "category": "holiday",
        "description": "Noon on 27 April in Amsterdam: small open boats jam a canal from wall to wall, everybody in orange, and a dog in a big paper ruff keeps the bow. A streamer let go from the bridge settles on the ruff. Above it a trumpeter takes a very deep breath, and the streamer is gone. The next note comes out as a streamer. "
                       "#kingsday #amsterdam #pixelart"}
# the series' text pair for this light
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nl_noonsky': pk.make_ramp(['#1E4C94', '#3E78C2', '#6AA2DC', '#9CC6E8', '#CCE2EC', '#F6F4E4']),
    'nl_canal': pk.make_ramp(['#050F16', '#0C2426', '#1C4640', '#40786A', '#92BAA6', '#E8F2DE']),
    'nl_quaybrick': pk.make_ramp(['#1A1220', '#38222C', '#64383A', '#9A5E50', '#CE9A7C', '#F4DEC2']),
    'nl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'nl_amber': pk.make_ramp(['#5A240E', '#AA5606', '#EE940A', '#FFC024', '#FFDE7E', '#FFF7D8']),
    'nl_vermilion': pk.make_ramp(['#460C2C', '#9A2432', '#E64A30', '#FF7A58', '#FFB69C', '#FFE8DC']),
    'nl_elmgreen': pk.make_ramp(['#0E2C2E', '#275838', '#568A38', '#96BE48', '#CEE286', '#F6FAD4']),
    'nl_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'nl_nightblue': pk.make_ramp(['#0A1028', '#162650', '#28467E', '#4C76AE', '#96B4D2', '#E6EEF0']),
    'nl_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'nl_brass': pk.make_ramp(['#32201C', '#745018', '#B88A20', '#E8C244', '#FFEA96', '#FFFCE4']),
    'nl_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'nl_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'nl_bigcloud': pk.make_ramp(['#44587E', '#7286A6', '#A4B2C4', '#D2D8DA', '#F2F0E6', '#FFFEF6']),
    'nl_punshade': pk.make_ramp(['#0A2226', '#18443A', '#3A6E46', '#74A05C', '#BCD086', '#F4F6CC']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nl_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'nl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'nl_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('nl_noonsky',)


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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# rows. quay: the coping's top row; hump: how much higher the bridge's parapet stands at the left edge; far, near: the waterlines of the two rows of boats; sky: (row, step)
PLAN = {True: dict(quay=19, hump=5, far=39, near=60, sky=[(0, 3.6), (10, 4.6), (20, 5.8)]),
        False: dict(quay=27, hump=3, far=45, near=62, sky=[(0, 5.0), (12, 5.6), (25, 6.6), (30, 7.0)])}
ARCH = (-20, 26)                                                               # the bridge's opening, cut off by the left edge


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, dx=0, dy=0):
    """Lay the painted pixels of B over T, moved by whole pixels, keeping ramp and step."""
    on = B.step >= 0
    m = shifted(on, dx, dy)
    for i, n in enumerate(B.names):
        k = shifted(on & (B.name == i), dx, dy)
        if k.any():
            T.put(k, n, np.where(m, _slid(B.step, dx, dy), 0))


def _slid(a, dx, dy):
    return np.roll(a, (dy, dx), (0, 1))


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- quay, bridge and trees
def parapet(art):
    """The top row of the bridge's parapet and of the quay's coping, column by column."""
    P = PLAN[art]
    return np.round(P['quay'] - P['hump'] * np.clip((30 - XX[0]) / 30, 0, 1) ** 1.3)


def crown(T, puffs, seed, dim=0.0):
    """Young elm leaves: round puffs lit from above, ragged at the rim, with holes of sky."""
    for x, y, a, b in puffs:
        d = np.hypot((XX + .5 - x) / a, (YY + .5 - y) / b)
        on = d < 1 - .5 * vn(XX / 1.5, YY / 1.5, 1.0, seed)
        T.put(on, 'nl_elmgreen', whole(np.clip(5.4 - dim - 2.0 * (YY + .5 - y) / b + 2.4 * (vn(XX / 1.7, YY / 1.4, 1.0, seed + 3) - .5), 2.4, 8), 2))


def quay(T, art):
    P = PLAN[art]
    T.put(YY >= 0, 'nl_noonsky', whole(sky_steps(P['sky'], YY), 4))
    q = P['quay']
    if art:                                                                   # far gables, only hinted at in the haze
        for x0, x1, top, tone, steps in ((26, 32, 11, 6.6, 1), (33, 37, 8, 7.4, 2), (38, 44, 11, 6.8, 0), (45, 50, 9, 7.4, 1)):
            off = np.abs(XX - (x0 + x1) / 2)
            edge = top + (np.maximum(0, off - .6) if steps == 1 else 2.0 * (off > 1.2) if steps == 2 else np.maximum(0, off - 2.2) * 2)
            T.put(box(x0, top, x1, q) & (YY >= np.round(edge)), 'nl_bigcloud', tone - 1.4)
            for u in range(x0 + 1, x1, 2):
                T.put(box(u, top + 5, u, top + 6), 'nl_bigcloud', tone - 2.2)
        crown(T, [(5, 1, 9, 5), (15, 2, 7, 4)], 5, .6)
    trunk = (57, 60)
    T.put(box(trunk[0], 6, trunk[1], q), 'nl_elmbark', whole(4.6 - .8 * (XX - trunk[0]) + .8 * (vn(XX, YY / 3, 1.0, 8) - .5), 2))
    T.put(along((58.5, 13), (53.5, 5), .8) | along((59.5, 11), (64, 6), .8), 'nl_elmbark', 3.2)
    crown(T, [(60, 1, 8, 7), (54, 3, 5, 4), (63, 9, 4, 4)] if not art else [(57, 0, 13, 7), (47, 2, 6, 4), (62, 8, 6, 4)], 2)
    top = parapet(art)[None, :]
    wall = YY >= top
    T.put(wall, 'nl_quaybrick', 3.0)
    row = np.floor(YY - q)
    joint = (np.mod(row, 2) == 1) | (np.mod(XX + 2 * np.mod(np.floor(row / 2), 2), 5) == 0)
    T.lift(wall, whole(.9 * (_hash(np.floor((XX + 2 * np.mod(np.floor(row / 2), 2)) / 5), np.floor(row / 2), 3) - .5) - .5 * joint - .05 * (YY - top), 2))
    # the opening of the bridge under a ring of stone
    a, b = ARCH
    mid, half = (a + b) / 2, (b - a) / 2
    crownrow = q + (5 if art else 4)
    rise = np.clip(1 - ((XX + .5 - mid) / half) ** 2, 0, 1)
    foot = P['far'] - 1
    arch = YY >= foot - (foot - crownrow) * rise
    ring = YY >= foot - (foot - crownrow + 2.0) * np.clip(1 - ((XX + .5 - mid) / (half + 2.0)) ** 2, 0, 1)
    T.put(ring & wall & (XX < b + 3) & (YY < foot), 'nl_hardstone', whole(5.8 - 1.4 * (np.mod(np.round(XX - .6 * (YY - crownrow)), 4) == 0), 2))
    T.put(arch & (XX < b), 'nl_canal', whole(.8 + .8 * np.clip((YY - crownrow) / 12, 0, 1), 2))
    T.put(wall & (YY < top + 1), 'nl_hardstone', 7.0)
    T.put((YY >= top + 1) & (YY < top + 2), 'nl_hardstone', 3.6)
    T.put(YY >= P['far'] - 2, 'nl_canal', 1.4)


def water(T, art):
    """Green-black water, a little lighter in broad level patches."""
    T.put(YY >= PLAN[art]['far'] - 2, 'nl_canal', whole(1.6 + 1.2 * (vn(XX / 6.0, YY * 1.4, 1.0, 32) - .5), 2))


def glints(T, art, p):
    """Level glints of the sky: each lives for a while, a pixel wider and narrower again, and they come and go at different times."""
    P = PLAN[art]
    for i in range(34):
        y = P['far'] + int((N - P['far']) * _hash(i, 1, 21))
        x = int(N * _hash(i, 2, 21))
        q = (p + int(BEATS * _hash(i, 3, 21))) % BEATS
        long = {0: 0, 2: 2, 5: 4, 9: 5, 15: 4, 19: 2, 22: 0}
        w = at_pose(long, q)
        if w:
            T.put(box(x - w // 2, y, x - w // 2 + w - 1, y) & T.isa('nl_canal'), 'nl_canal', 3.0 + .8 * (i % 3 == 0))


# ---- the boats: x0, x1 their ends (some lie beyond the frame), the bow at x0; paint: hull ramp and step
BOATS = {'C': dict(x=(-5, 31), paint=('nl_nightblue', 3.0), band=('nl_amber', 6.0)), 'D': dict(x=(34, 66), paint=('nl_punshade', 2.6), band=('nl_hullwhite', 6.4)),
         'A': dict(x=(1, 44), paint=('nl_hullwhite', 6.6), band=('nl_tangerine', 5.0)), 'B': dict(x=(47, 72), paint=('nl_varnish', 4.4), band=('nl_amber', 6.0))}
TALL = 5                                                                      # rows of side above the water amidships


def hull(B, who, w):
    """An open boat from the side: a raised round bow at the left, a straight stern, a rubbing strake, a dark foot."""
    x0, x1 = BOATS[who]['x']
    (r, s), band = BOATS[who]['paint'], BOATS[who]['band']
    u = np.clip((XX - x0) / 9, 0, 1)
    top = w - TALL - np.round(2.0 * (1 - u) ** 1.6)
    cut = x0 + np.round(np.clip((YY - top) / (TALL + 2), 0, 1) ** 1.5 * 5)
    side = (YY >= top) & (YY < w) & (XX >= cut) & (XX <= x1 - (YY >= w - 2))
    B.put(side, r, whole(s - .35 * (YY - top - 2), 2))
    B.put(side & (YY == top), 'nl_haywood', 6.6)
    B.put(side & (YY == top + 1), *band)
    B.put(side & (YY == w - 1), r, max(.6, s - 3.4))
    return top


# ---- people. Letters: h hair, H lit hair, s skin, n nose, m mouth, e eye
def ink(skin, hair, ramp='nl_skin', locks='nl_hair', **more):
    return dict(h=(locks, hair), H=(locks, hair + 1.3), s=(ramp, skin), n=(ramp, skin + .7), m=(ramp, skin - .9), e=('nl_hair', 0), **more)


CROP = ['.hhhh..',
        'hhHHhh.',
        'hhhhss.',
        'hhsses.',
        '.hssssn',
        '..smms.',
        '..ssss.']
HAT = ['.oooo..',
       '.OOOOO.',
       'ddddddd',
       'hhsses.',
       '.hssssn',
       '..smms.',
       '..ssss.']
CURLS = ['.hhhh..',
         'hhHHhh.',
         'hhhhss.',
         'hhsses.',
         'hhssssn',
         '.hsmms.',
         '..ssss.']
GREY = ['..hhh..',
        '.hHHhh.',
        'hhhhss.',
        'hhsses.',
        'hhssssn',
        'h.smms.',
        '..ssss.']
SCARF = ['.ooOO..',
         'oooOOo.',
         'oooosso',
         'oooses.',
         'ooosssn',
         '.osmms.',
         '.oooss.']
KID = ['.hhhh..',
       'hhHHhh.',
       'hhhsss.',
       'hhsses.',
       '.sssssn',
       '..smms.',
       '..sss..']
BUN = ['...hh...',
       '..hHHh..',
       '.hhhhhh.',
       'htttttth',
       'hssssssh',
       '.sesses.',
       '.ssnsss.',
       '..smms..',
       '..ssss..']
BONE = {'big': 4.1, 'kid': 3.3}
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(T, who, a, c, side, cloth, skin, dim=0.0, bone='big', bare=False, wide=0.0):
    """An arm of two bones of one length: a sleeve to the elbow or the wrist, and a hand of its own shape, wider than the wrist. skin: (ramp, step)."""
    e = elbow(a, c, BONE[bone], side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    upper = along(a, e, (.85 if bone == 'big' else .75) + wide)
    near = max(np.hypot(c[0] - e[0], c[1] - e[1]), .1)
    wrist = (c[0] - .8 * (c[0] - e[0]) / near, c[1] - .8 * (c[1] - e[1]) / near)
    fore = along(e, wrist, (.75 if bone == 'big' else .6) + wide)
    fold = shifted(upper | fore, 0, 1) & ~(upper | fore) & T.isa(cloth[0]) & (dim == 0)      # the shade under a sleeve parts it from the shirt
    T.lift(fold, -1.6)
    T.put(fore, *((skin[0], skin[1] - dim) if bare else (cloth[0], cloth[1] - .4 - dim)))
    T.put(upper, cloth[0], cloth[1] - dim)
    fist(T, c, skin, dim)
    return e


def fist(T, c, skin, dim=0.0):
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(box(x, y, x + 1, y + 1), skin[0], skin[1] + .5 - dim)


def torso(T, x, y, foot, cloth, half=3):
    """Shoulders and chest from row y down; x: the middle column."""
    on = box(x - half, y, x + half, foot) & ~((YY == y) & (np.abs(XX - x) == half))
    T.put(on, cloth[0], cloth[1])
    T.put(on & (YY == y), cloth[0], cloth[1] + 1.0)
    T.put(on & (XX == x + half), cloth[0], cloth[1] - 1.0)
    return on


# skin and clothes of everybody
SK = dict(blower=('nl_skindeep', 4.6), drummer=('nl_skinrose', 6.6), host=('nl_skinrose', 6.2), guest=('nl_skindeep', 6.2), kid=('nl_skinrose', 6.8), helm=('nl_skin', 6.4), waver=('nl_skindeep', 4.4), thrower=('nl_skindeep', 5.4))


def face_of(who, hair, locks='nl_hair', **more):
    return ink(SK[who][1], hair, SK[who][0], locks, **more)


def head(T, rows, x, foot, who, flip=True):
    """A head whose chin stands on row `foot`; x: the middle column of the body under it."""
    T.sprite(rows, x - len(rows[0]) // 2 + (0 if flip or len(rows[0]) > 7 else 1) - (1 if flip and len(rows[0]) == 7 else 0) + (1 if flip and len(rows[0]) == 7 else 0), foot, who, flip)


# ---- the trumpet, bell to the left: Y bell, y tube, o the loop and valves, M mouthpiece; the lips stand right of M
HORN = {'low': ['........yM',
                '......yyy.',
                'Y...yyoo..',
                'YYyyyoo...',
                '.YYyo.....',
                '..YY......',
                '...Y......'],
        'level': ['Y.........',
                  'YY........',
                  'YYyyyyyyyM',
                  'YY..ooo...',
                  'Y.........'],
        'up': ['...Y......',
               '..YY......',
               '.YYyo.....',
               'YYyyyoo...',
               'Y...yyoo..',
               '......yyy.',
               '........yM']}
BRASS = dict(Y=('nl_brass', 8.6), y=('nl_brass', 6.4), o=('nl_brass', 4.0), M=('nl_brass', 7.4))
GRIP = {'low': ((-4.8, 3.6), (-2.6, 2.2)), 'level': ((-4.8, 1.2), (-2.4, 1.0)), 'up': ((-4.2, -1.8), (-2.0, -.6))}      # far and near hand, from the mouthpiece's right edge
MOUTH = {'low': 0, 'level': 2, 'up': 6}                                       # the mouthpiece's row in the drawing


def boat_C(art, p):
    """The band: a trumpeter and a drummer, back to back."""
    B = Tones()
    w = PLAN[art]['far']
    y = w - 10
    how = at_pose(BLOWS, p)
    # the drummer
    x = 23
    skin, cloth = SK['drummer'], ('nl_hullwhite', 7.0)
    hits = at_pose(DRUM, p)
    for near in (False, True):
        up = 1.2 if hits == (1 if near else 2) else 0
        c = (x + (4.2 if near else 5.6), y + 1.4 - up)
        if near:
            on = torso(B, x, y, w - 3, cloth)
            B.put(on & (YY <= y + 1) & (np.abs(XX - x) <= 1), 'nl_vermilion', 6.4)
            head(B, GREY, x, y - 1, face_of('drummer', 7.4), False)
        if up:                                                                # a lifted stick stands clear of the one that lies on the skin
            for j in range(3):
                B.dot(int(c[0]) + 2 + j, y - 1 - j, 'nl_haywood', 8.4)
        else:
            B.put(along((c[0] + 1.5, c[1] + .5), (c[0] + 4.0, y + 1.6), .5), 'nl_haywood', 7.0)
        arm(B, 'drummer', (x + (1.0 if near else 2.0), y + 1.6), c, 1, ('nl_vermilion', 5.6), skin, 0 if near else 1.4)
    # the trumpeter
    x = 15
    skin, coat = SK['blower'], ('nl_tangerine', 5.0)
    lean = 1 if how == 'breath' else 0
    horn = {'low': 'low', 'breath': 'low', 'stuck': 'low', 'half': 'level', 'up': 'up', 'toot': 'up'}[how]
    lx, ly = x - 4 + lean, y - 2                                              # the mouthpiece's pixel, before the lips
    far, near = (((lx + 1 + u, ly + .5 + v)) for u, v in GRIP[horn])
    arm(B, 'trumpeter', (x - 1.0 + lean, y + 1.8), far, -1, coat, skin, 1.4)
    torso(B, x + lean, y, w - 3, coat, 4 if how == 'breath' else 3)
    head(B, HAT, x + lean, y - 1, face_of('blower', .8, o=('nl_amber', 5.0), O=('nl_amber', 6.4), d=('nl_amber', 3.6)))
    if how in ('toot', 'stuck'):                                              # full cheeks
        B.put(box(x - 1 + lean, y - 3, x + lean, y - 2), skin[0], skin[1] + .5)
    rows = HORN[horn]
    B.sprite(rows, lx - 9, ly - MOUTH[horn] + len(rows) - 1, BRASS)
    arm(B, 'trumpeter', (x + .8 + lean, y + 1.4), near, -1, (coat[0], coat[1] + 1.2), skin)
    hull(B, 'C', w)
    # the drum stands on the stern
    B.put(box(27, y + 3, 32, y + 5), 'nl_cloth_teal', whole(4.6 - .4 * np.abs(XX - 29), 2))
    B.put(box(27, y + 2, 32, y + 2), 'nl_hullwhite', 9.2)
    B.put(box(27, y + 3, 32, y + 3), 'nl_tangerine', 6.0)
    return B


def cup(B, c, left):
    """A paper cup with a straw, standing on the hand at c."""
    x, y = int(np.floor(c[0])) - left, int(np.floor(c[1]))
    B.put(box(x, y - 3, x + 2, y - 1), 'nl_hullwhite', 8.6)
    B.put(box(x, y - 2, x + 2, y - 2), 'nl_tangerine', 6.0)
    for u, v in ((1, 4), (1, 5), (2 if left else 0, 6)):                      # one pixel wide, leaning to the one who drinks
        B.dot(x + u, y - v, 'nl_cloth_teal', 7.4)


def boat_D(art, p):
    """Two who drink each other's health in lemonade."""
    B = Tones()
    w = PLAN[art]['far']
    y = w - 10
    clink = at_pose(CLINKS, p)
    for x, who, cloth, rows, flip, hair, more in ((39, 'host', ('nl_denim', 5.0), CROP, False, 4.6, {}), (56, 'guest', ('nl_hullwhite', 7.2), SCARF, True, .5, dict(o=('nl_tangerine', 5.4), O=('nl_tangerine', 6.6)))):
        f = 1 if flip else -1
        skin = SK[who]
        arm(B, who, (x - 2 * f + .5, y + 1.5), (x - 4.6 * f + .5, y + 3.6), -f, cloth, skin, 1.0)
        on = torso(B, x, y, w - 3, cloth)
        if who == 'host':
            B.put(on & (np.abs(XX - x + f) <= 1), 'nl_tangerine', 6.0)
        else:
            B.put(on & (YY <= y + 1), 'nl_tangerine', 5.4)
        head(B, rows, x, y - 1, face_of(who, hair, **more), flip)
        c = (45.5 if who == 'host' else 50.5, y + {0: 3.0, 1: 1.0}[clink])                     # a clear column between each cup and its face, and one between the cups
        cup(B, c, flip)
        arm(B, who, (x - f * .6 + .5, y + 1.6), c, -f, (cloth[0], cloth[1] + 1.0), skin)
    hull(B, 'D', w)
    return B


# ---- the dog, looking left. b brown, w white, e eye, n nose, E ear, m mouth
DOGHEAD = {'calm': ['...bbbb..',
                    '..wbbbEE.',
                    '.wwewbEEE',
                    'nwwwwwEEE',
                    '.wwwwwEE.',
                    '..mwww...'],
           'up': ['nw.......',
                  'wwwwbbb..',
                  '.wwewbbE.',
                  '.mwwwwEEE',
                  '..wwwwEEE',
                  '...wwwEE.']}
DOGBODY = ['..wwwwwbb...',
           '..wwwwwbbb..',
           '..wwwwwwbbb.',
           '..wwwwwwwbb.',
           '..wwdwwwwww.',
           '.wwdwwdwwww.']
DOG = dict(b=('nl_dog', 3.6), E=('nl_dog', 2.4), w=('nl_hullwhite', 8.0), d=('nl_hullwhite', 4.4), e=('nl_hair', 0), n=('nl_dog', 3.4), m=('nl_dog', 3.0))


def dog(B, x, foot, look, tail):
    """The dog on the bow, its feet on row foot, x the left column; its ruff: a flat ring of pleated paper."""
    B.sprite({0: ['.w', '.b', 'b.'], 1: ['w.', 'b.', 'b.']}[tail], x + 11, foot - 1, DOG)
    B.sprite(DOGBODY, x, foot, DOG)
    neck = foot - len(DOGBODY)
    for i in range(12):
        c = x + i
        up = 0 if 2 <= i <= 9 else 1
        lit = i % 2 == 0
        B.put(box(c, neck - 1 + up, c, neck + 2 - up), 'nl_tangerine', 6.6 if lit else 4.6)
        B.put(box(c, neck + 2 - up, c, neck + 2 - up), 'nl_amber', 8.6 if lit else 6.0)
    B.sprite(DOGHEAD[look], x + 1, neck - 1, DOG)


def boat_A(art, p):
    """The nearest boat: the dog at the bow, a child in a life jacket, somebody at the tiller."""
    B = Tones()
    w = PLAN[art]['near']
    y = w - 10
    # at the tiller
    x = 36
    skin, cloth = SK['helm'], ('nl_denim', 4.6)
    arm(B, 'helmsman', (x - 1.4, y + 1.8), (x - 3.8, y + 3.6), -1, cloth, skin, 1.0)
    on = torso(B, x, y, w - 3, cloth)
    B.put(on & (np.abs(XX - x + 1) <= 1), 'nl_amber', 6.4)
    head(B, HAT, x, y - 1, face_of('helm', .6, o=('nl_vermilion', 5.2), O=('nl_vermilion', 6.2), d=('nl_vermilion', 4.0)))
    B.put(along((46.0, y + 4.8), (40.0, y + 2.6), .6), 'nl_haywood', 8.0)
    arm(B, 'helmsman', (x + 1.6, y + 1.6), (x + 4.6, y + 2.6), 1, (cloth[0], cloth[1] + 1.2), skin)
    # the child
    x, y = 24, y + 1
    skin, cloth = SK['kid'], ('nl_cloth_teal', 6.0)
    how = at_pose(KID_DOES, p)
    arm(B, 'child', (x - 1.2, y + 1.6), {'sit': (x - 4.6, y + 2.8), 'wave': (x - 5.4, y - 2.0)}[how], -1, cloth, skin, .8, 'kid', wide=.35 if how == 'wave' else 0)
    on = torso(B, x, y, w - 3, ('nl_tangerine', 6.0), 3)
    B.put(on & (YY == y + 2), 'nl_hullwhite', 8.0)
    head(B, KID, x, y - 1, face_of('kid', 3.2))
    arm(B, 'child', (x + 3.4, y + .8), (x + 3.0, y + 2.95), -1, cloth, skin, 0, 'kid')      # the elbow out and below the shoulder
    hull(B, 'A', w)
    dog(B, 5, w - TALL - 1, at_pose(LOOK, p), at_pose(TAIL, p))
    return B


def boat_B(art, p):
    """The next boat, cut by the frame: somebody waves at the bridge."""
    B = Tones()
    w = PLAN[art]['near']
    y = w - 10
    x = 56
    skin, cloth = SK['waver'], ('nl_amber', 5.6)
    up = at_pose(WAVE, p)
    on = torso(B, x, y, w - 3, cloth)
    B.put(on & (YY == y) & (np.abs(XX - x) <= 1), 'nl_hullwhite', 8.0)
    B.sprite(BUN, x - 4, y - 1, face_of('waver', .5, t=('nl_vermilion', 5.4)))
    arm(B, 'waver', (x + 2.5, y + 1.6), (x + 5.6, y - 2.0), 1, cloth, skin, .8)
    arm(B, 'waver', (x - 2.0, y + 1.6), (x - 6.6 - .8 * up, y - 3.6 + up), -1, (cloth[0], cloth[1] + 1.0), skin)
    hull(B, 'B', w)
    return B


def thrower(T, art, p):
    """The one on the bridge, from the waist up behind the parapet. Returns the hand that throws."""
    top = int(parapet(art)[4])
    x, y = 3, top - 6
    skin, cloth = SK['thrower'], ('nl_amber', 6.0)
    how = at_pose(THROWS, p)
    hand = {'hold': (8.4, y + 4.0), 'let': (8.4, y + 3.0), 'rest': (7.0, y + 4.6), 'catch': (8.4, y + .4), 'have': (8.0, y + 2.4)}[how]
    arm(T, 'thrower', (x + 2.0, y + 1.8), (x + 4.6, y + 4.6), 1, cloth, skin, 1.2, 'kid')
    torso(T, x, y, top - 1, cloth)
    head(T, CURLS, x, y - 1, face_of('thrower', .5), False)
    arm(T, 'thrower', (x + 1.4, y + 1.6), hand, 1, (cloth[0], cloth[1] + 1.2), skin, 0, 'kid')
    return hand


# ---- the streamers: paper ribbons, white or orange in front and amber behind
HUNG = {True: [(1, 8, .3, 'nl_tangerine'), (13, 4, 2.0, 'nl_amber'), (18, 4, 0, 'nl_tangerine'), (24, 3, 3.6, 'nl_amber'), (30, 4, 3.4, 'nl_amber'), (34, 3, 3.4, 'nl_tangerine'), (48, 2, 5.0, 'nl_tangerine'), (62, 10, 2.4, 'nl_amber')],
        False: [(1, 6, .3, 'nl_tangerine'), (30, 3, 3.4, 'nl_amber'), (34, 2, 3.4, 'nl_tangerine'), (48, 2, 5.0, 'nl_tangerine'), (62, 8, 2.4, 'nl_amber')]}


def curl(T, x, y, long, phase, name, step=6.0, wide=1.3):
    """A ribbon hanging or falling in slow curls from (x, y); lit where it turns to us."""
    for j in range(long):
        s = j * .95 + phase
        front = np.cos(s) > -.3
        T.dot(x + wide * np.sin(s) * min(1, j / 2), y + j, name if front else 'nl_amber', step + (1.0 if np.cos(s) > .5 else 0) if front else 5.0)


def hung(T, art, p):
    """The ribbons tied to the bridge and the quay: they swing a little, a few at a time."""
    top = parapet(art)
    for i, (x, long, seed, name) in enumerate(HUNG[art]):
        sway = .9 * at_pose({0: 0, 4: 1, 12: 0, 16: -1, 26: 0}, (p + 5 * i) % BEATS)
        if not art and 10 <= x <= 54:                                         # beside the text nothing moves
            T.dot(x, top[x] + 1, name, 6.0)
            curl(T, x, 28, long, seed + sway, name, 8.4 if name == 'nl_hullwhite' else 6.0)
        else:
            curl(T, x, top[x] + 1, long + 1, seed + sway, name, 8.4 if name == 'nl_hullwhite' else 6.0)


def adrift(T, art, p):
    """One ribbon that works loose at the corner of the bridge now and then and sinks between the boats, behind the near one."""
    P = PLAN[art]
    a, b = P['quay'] + 1, P['near'] - 7
    y = a + (b - a) * ((p + 10) % BEATS) / BEATS
    y = max(y, a if art else 28)
    curl(T, 30.0 + at_pose(PUSH['A'], p), y, 4, 3.4 + .95 * (y - (a if art else 28)), 'nl_tangerine', 6.4)                 # in step with the two beside it: out of step they close to a ring


def tale(T, art, p, hand):
    """The white streamer of the story: two pixels wide, striped in orange."""
    far, near = PLAN[art]['far'], PLAN[art]['near']
    ly = far - 12                                                             # the mouthpiece's row
    nk = near - 12                                                            # the ruff's middle row
    hx, hy = int(hand[0]), int(hand[1])
    wave = (0, 1, 1, 0, -1, -1)

    def band(cells):                                                          # each cell: the left one of two pixels
        for i, (x, y) in enumerate(cells):
            for u in (0, 1) if art or x < 9 or y > 27 else (0,):               # beside the text it keeps left of column 10
                T.dot(x + u, y, *(('nl_tangerine', 6.4) if i % 3 == 2 else ('nl_hullwhite', 9.6 - 1.4 * u)))

    def spiral(x, y0, y1, turn=0):
        band([(x + wave[(j + turn) % 6], y) for j, y in enumerate(range(y0, y1))])

    if p == 0 or p > 27:
        spiral(hx - 1, hy + 2, hy + 9)
    elif p < 8:
        x = (7, 6, 4, 2, 1, 1, 1)[p - 1]
        y = round(hy + 3 + p / 8 * (nk - 6 - hy))
        spiral(x, y, y + 8, p)
    elif p == 8:                                                              # over the nose, for one beat
        band([(5, nk - 4), (4, nk - 3), (3, nk - 2), (3, nk - 1), (2, nk), (2, nk + 1), (3, nk + 2)])
    elif p < 13:                                                              # one frill more
        band([(1, nk + 5), (0, nk + 4), (1, nk + 3), (2, nk + 2), (2, nk + 1), (4, nk), (6, nk), (8, nk + 1), (10, nk + 1), (12, nk)])
    elif p == 13:
        band([(9, nk + 1), (7, nk + 1), (5, nk), (3, nk), (2, nk - 1), (2, nk - 2), (3, nk - 3), (3, nk - 4), (2, nk - 5), (2, nk - 6)])
    elif p == 14:
        spiral(2, ly + 6, nk - 1)
    elif p == 15:
        spiral(2, ly + 6, ly + 12, 1)
    elif p < 17:                                                              # its end hangs out of the bell
        spiral(2, ly + 6, ly + 9, p)
    elif p == 17:
        band([(1, ly), (0, ly + 1), (0, ly + 2)])
    elif p < 20:
        band([(1, ly - 6), (0, ly - 5), (0, ly - 4)] if p == 18 else [(1, ly - 6), (0, ly - 6), (0, ly - 5)])
    elif p == 20:                                                             # and out it comes
        band([(2, ly - 6), (3, ly - 7), (5, ly - 8), (6, ly - 9), (7, ly - 10), (8, ly - 11), (8, ly - 12), (7, ly - 13), (7, ly - 14)])
    elif p == 21:
        up = 5 if art else 0                                                  # the art version has less room over the bridge
        band([(5 + 3 * art, hy - 14 + up), (6 + 3 * art, hy - 13 + up), (7 + 2 * art, hy - 12 + up)] + [(x, hy - 11 + up + j) for j, x in enumerate((9, 10, 10, 9, 9, 10, 10) if art else (8, 9, 9, 8, 9, 9, 9))])
    elif p == 22:
        band([(10 if art else 9, hy - 3), (9, hy - 2), (9, hy - 1), (8, hy), (8, hy + 1), (7, hy + 2), (7, hy + 3), (8, hy + 4), (8, hy + 5)])      # a clear column before the profile
    else:
        spiral(hx - 1, hy + 1, hy + 7, 1)


# ---- the boats in the water
def mirror(T, B, w, heights, clear=None, seed=52):
    """A boat upside down in the canal: the same ramp and a lower step per pixel, in broken level strokes that thin out with depth. heights: (rows under the waterline, rows above it) stops."""
    d = YY - w
    reach = heights[-1][0]
    src = (w - 1 - np.round(np.interp(d, [a for a, _ in heights], [b for _, b in heights]))).astype(int)
    cols = np.clip(XX + np.round(3.0 * (vn(0 * XX + 3, YY * 1.9, 1.0, 51) - .5) * np.clip(d / 4.0, 0, 1)), 0, 63).astype(int)
    ok = (d >= 0) & (src >= 0) & (d <= reach)
    st, nm = B.step[np.where(ok, src, 0), cols], B.name[np.where(ok, src, 0), cols]
    on = ok & (st >= 0) & (vn(XX / 4.6, YY * 2.1, 1.0, seed) > .18 + .34 * d / reach) & T.isa('nl_canal')
    if clear is not None:
        on &= ~clear
    on &= ~((src < w - 9) & np.isin(nm, [B.index(n) for n in ('nl_hullwhite', 'nl_vermilion')]))      # no cups adrift
    core = on & shifted(on, 1, 0) & shifted(on, -1, 0)
    on = core | shifted(core, 1, 0) | shifted(core, -1, 0)                    # no specks: strokes of three and more
    for i, n in enumerate(B.names):
        k = on & (nm == i)
        if k.any():
            if n in ('nl_hair', 'nl_skin', 'nl_skinrose', 'nl_skindeep', 'nl_haywood', 'nl_denim', 'nl_cloth_teal', 'nl_brass', 'nl_dog'):
                T.put(k, 'nl_canal', 1.0)
            elif n == 'nl_vermilion':
                T.put(k, 'nl_tangerine', 3.0)
            elif n == 'nl_hullwhite':
                T.put(k, 'nl_canal', 3.4)
            else:
                T.put(k, n, whole(np.maximum(.8, st * .72 - .6), 2))


# ---- the tale, by pose
DRUM = {0: 0, 2: 1, 3: 0, 5: 2, 6: 0, 8: 1, 9: 0, 21: 1, 22: 2, 23: 1, 24: 0, 26: 2, 27: 0, 29: 1, 30: 0}
BLOWS = {0: 'low', 11: 'breath', 14: 'stuck', 17: 'half', 18: 'up', 20: 'toot', 23: 'up', 25: 'half', 26: 'low'}
CLINKS = {0: 0, 20: 1, 24: 0}
LOOK = {0: 'calm', 5: 'up', 9: 'calm', 12: 'up', 25: 'calm'}
TAIL = {0: 0, 8: 1, 10: 0, 20: 1, 26: 0}
KID_DOES = {0: 'sit', 20: 'wave', 26: 'sit'}
WAVE = {0: 0, 4: 1, 7: 0, 22: 1, 25: 0}
THROWS = {0: 'hold', 1: 'let', 4: 'rest', 19: 'catch', 23: 'have', 28: 'hold'}


PUSH = {'C': {0: 0, 20: 1, 23: 0}, 'D': {0: 0, 21: 1, 24: 0}, 'A': {0: 0, 22: 1, 27: 0}, 'B': {0: 0, 24: 1, 28: 0}}         # the last note pushes one boat against the next


def still(art):
    if art not in _STILL:
        T = Tones()
        quay(T, art)
        water(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art)
    P = PLAN[art]
    glints(T, art, p)
    hung(T, art, p)
    hand = thrower(T, art, p)
    S = {}
    for who, boat in (('C', boat_C), ('D', boat_D), ('A', boat_A), ('B', boat_B)):
        S[who] = Tones()
        stack(S[who], boat(art, p), at_pose(PUSH[who], p))
    near = np.zeros((N, N), bool)                                             # no reflection within three pixels of a face
    for B in (S['A'], S['B']):
        flesh = (B.step >= 0) & (YY < P['near'] - TALL)
        for dx in range(-3, 4):
            for dy in (0, -1, -2, -3):                                        # nor in the rows over a head: it would be a hat
                near |= shifted(flesh, dx, dy)
    for who in 'CD':
        mirror(T, S[who], P['far'], [(0, 0), (2, 3), (4, 8), (6, 12), (14, 18)], near)
    adrift(T, art, p)
    for who in 'CD':
        stack(T, S[who])
    for who in 'AB':
        mirror(T, S[who], P['near'], [(0, 0), (1, 3), (3, 9)])
        stack(T, S[who])
    tale(T, art, p, hand)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'kings day')


if __name__ == '__main__':
    skies = {'bright noon': [(y, pk.shade('nl_noonsky', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
