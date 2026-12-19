"""big-number: a whole street breaks into a dance number, on a 64x64 LED panel.

The picture. A still from a film musical that was never made. Evening, the sky going from deep turquoise to rose. Five neighbours have come out of the shops and dance in one row on the washed, shining street: a courier in a blue cap, an older woman
in a yellow dress, a man in a plum suit who dances in his wheelchair, a baker in an apron and a florist in green overalls. Behind them stand a florist's with buckets of flowers, a bakery and a small theatre with a plain canopy of steady bulbs; on
the iron fire escape of the brick house three more neighbours, one to a landing, repeat each step a moment later. All clothes are plain ones of today.

Scale. One eye about 2.6 m up, as from a low camera crane. The front row stands 10 px to the metre (1.7 m is 17 px); the houses behind have 3.2 px to the metre, so a storey of 3.5 m is 11 px and a person on a landing 6 px.

The light. Warm, from the front left, like a stage: fronts are lit at the left and low down, and go to cool plum higher up and to the right.

The dance, once a loop: 16 beats of three frames (48 frames at 200 ms). On a beat's first frame the legs and the body take the new step, on its second the arms follow, on its third everyone in the front row holds still; the people on the fire
escape take the step then. STEPS is the routine: a lift of the arms with a spray of petals from a flower bucket (frame 0), open arms, a rest in which the baker's assistant taps a foot at the door, step-kick left, step-kick right, arms up, a turn,
open arms, a dip, and the lift again. Every pose comes from its place in the loop, so the loop closes on the beat.

The face. The same street under a plain turquoise sky: the fire escape has the left column and the theatre's tower the right one; nothing at x 10-54 above row 28 changes. Text: TEXT, a light pair.

Helpers to reuse: POSES, OUTFITS, figure (one table of joints for everybody, clothes by person), HEADS, chair (a wheelchair seen from the side, the back and the front), ESCAPE, small, mirror (colours in a wet street along each colour's own ramp)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'big-number'
FRAMES, SPEED = 48, 200
META = {"title": "Big Number", "category": "creative",
        "description": "A whole street breaks into a dance number: baker, florist, courier and neighbours kick and turn in one row while the fire escape answers every step. #musical #dance #pixelart"}
TEXT = ('#FFF6DE', '#FFD2B8')

# Ramps: shadow .. full light, 11 steps (0-10). Every shade runs to plum or indigo, so a colour lying in the wet street is a few steps down its own ramp.
pk.register_ramps({
    'fm_number_sky': pk.make_ramp(['#0E3A5A', '#125A74', '#1E8296', '#5C92B8', '#B488BC', '#F48CA4', '#FFC09A']),
    'fm_number_street': pk.make_ramp(['#2C2460', '#4C3C82', '#7C62A4', '#AC8CB8', '#E0B4B8', '#FFE2C0']),
    'fm_number_brick': pk.make_ramp(['#2E1C4C', '#54285C', '#8A3C5C', '#BC5A58', '#E4885E', '#FFC48C']),
    'fm_number_plaster': pk.make_ramp(['#3A2A66', '#6A4C8A', '#A878A0', '#E0A8A0', '#FFD8AC', '#FFF4D4']),
    'fm_number_teal': pk.make_ramp(['#1C1E50', '#1E4470', '#1E7488', '#34A89C', '#84DCB8', '#E4FCDC']),
    'fm_number_iron': pk.make_ramp(['#16123A', '#282258', '#443E78', '#706C9C', '#A8A4BC', '#E8E0DC']),
    'fm_number_lamp': pk.make_ramp(['#4A1C50', '#8C3450', '#D86444', '#FFA03C', '#FFD468', '#FFF8D0']),
    'fm_number_blue': pk.make_ramp(['#1E1A58', '#203A90', '#2460C8', '#3C90EC', '#84C4FC', '#E0F4FF']),
    'fm_number_yellow': pk.make_ramp(['#6A3058', '#B05A40', '#EC9C28', '#FFCC30', '#FFE66C', '#FFFAC8']),
    'fm_number_plum': pk.make_ramp(['#2A1250', '#5A1C70', '#9C2C8C', '#D84CA0', '#FF8CBC', '#FFDCE4']),
    'fm_number_cream': pk.make_ramp(['#4C4084', '#8878AC', '#C8B4C4', '#F4DCC8', '#FFF4DC', '#FFFFF4']),
    'fm_number_coral': pk.make_ramp(['#4C1650', '#942850', '#DC4448', '#FF7458', '#FFAC88', '#FFE4CC']),
    'fm_number_green': pk.make_ramp(['#142450', '#145058', '#1C8454', '#50B850', '#A4E068', '#ECFCB4']),
    'fm_number_skin': pk.make_ramp(['#2C1230', '#56262E', '#8A4632', '#BC6C44', '#E89C6C', '#FFD4A8', '#FFF0D8']),
    'fm_number_hair': pk.make_ramp(['#140C28', '#2E1A34', '#5C2C34', '#9C4C34', '#D08848', '#F4D08C']),
})
SKY, STREET, BRICK, PLASTER, TEAL, IRON, LAMP, BLUE = ('fm_number_' + n for n in ('sky', 'street', 'brick', 'plaster', 'teal', 'iron', 'lamp', 'blue'))
YELLOW, PLUM, CREAM, CORAL, GREEN, SKIN, HAIR = ('fm_number_' + n for n in ('yellow', 'plum', 'cream', 'coral', 'green', 'skin', 'hair'))
FINE = (SKY, STREET)                  # ramps laid in quarter steps; the others in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def near(v):
    return int(np.floor(v + 0.5))


class Tones:
    """A painting kept as ramp and step for each pixel, so that light and shade move along each material's own ramp."""

    def __init__(self, names=()):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = list(names)
        self.wet = []                                                      # (column, row, ramp, step, strength): colours lying in the wet street

    def copy(self):
        T = Tones()
        T.step, T.name, T.names, T.wet = self.step.copy(), self.name.copy(), self.names, list(self.wet)
        return T

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def box(self, x0, y0, x1, y1, name, step):
        """Fill columns x0..x1 and rows y0..y1, ends included."""
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        x, y = near(x), near(y)
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, *legend[ch])

    def picture(self):
        im = np.zeros((N, N, 3))
        for i, name in enumerate(self.names):
            on = self.name == i
            per = 4 if name in FINE else 2
            im[on] = colours(name, np.round(self.step * per) / per)[on]
        for x, y, name, step, strength in self.wet:
            im[y, x] += strength * (colours(name, np.array(step)) - im[y, x])
        return np.clip(im, 0, 255).round()


# ---- the dancers: joints set by hand, the same for everybody, in px from the middle of the feet (right, up)

# hip, neck (between the shoulders); l and r are the legs and arms at our left and right: f foot, k knee, e elbow, h hand; view: which way the figure faces; far: the arm that passes behind the body.
POSES = {
    'rest': dict(hip=(0.0, 7.4), neck=(0.0, 12.0), fl=(-1.6, 0), kl=(-1.5, 3.8), fr=(1.6, 0), kr=(1.6, 3.8), el=(-4.0, 9.4), hl=(-1.9, 7.6), er=(4.0, 9.4), hr=(1.9, 7.6)),
    'kick': dict(hip=(0.3, 7.4), neck=(0.3, 12.0), fl=(-4.8, 3.5), kl=(-2.5, 5.8), fr=(1.4, 0), kr=(1.5, 3.8), el=(-3.8, 9.4), hl=(-1.8, 7.6), er=(3.8, 13.0), hr=(5.5, 16.2)),
    'up': dict(hip=(0.0, 7.4), neck=(0.0, 12.0), fl=(-1.8, 0), kl=(-1.6, 3.9), fr=(1.8, 0), kr=(1.7, 3.9), el=(-4.1, 13.6), hl=(-4.2, 17.4), er=(4.1, 13.6), hr=(4.2, 17.4)),
    'lift': dict(hip=(0.0, 8.0), neck=(0.0, 12.6), fl=(-0.9, 0.5), kl=(-1.0, 4.4), fr=(3.6, 3.2), kr=(2.8, 6.0), el=(-3.7, 14.4), hl=(-5.2, 17.8), er=(3.7, 14.4), hr=(5.2, 17.8)),
    'open': dict(hip=(0.0, 7.4), neck=(0.0, 12.0), fl=(-3.0, 0), kl=(-2.2, 3.9), fr=(2.4, 0), kr=(2.0, 3.9), el=(-3.3, 10.4), hl=(-5.4, 11.6), er=(3.3, 11.8), hr=(5.4, 14.2)),
    'dip': dict(hip=(0.0, 6.3), neck=(0.0, 11.0), fl=(-2.0, 0), kl=(-2.8, 3.5), fr=(2.0, 0), kr=(2.8, 3.5), el=(-3.5, 8.4), hl=(-4.6, 5.6), er=(3.5, 8.4), hr=(4.6, 5.6)),
    'side': dict(hip=(0.0, 7.4), neck=(0.1, 12.0), fl=(-1.9, 0.6), kl=(-0.6, 3.8), fr=(1.4, 0), kr=(1.0, 3.9), el=(-1.6, 9.6), hl=(0.6, 8.4), er=(2.4, 10.6), hr=(3.8, 13.2), view='right'),
    'back': dict(hip=(0.0, 7.4), neck=(0.0, 12.0), fl=(-1.2, 0), kl=(-1.2, 3.9), fr=(1.2, 0), kr=(1.2, 3.9), el=(-3.5, 10.4), hl=(-4.0, 13.8), er=(3.5, 10.4), hr=(4.0, 13.8), view='back'),
}


def mirrored(J):
    """The same pose the other way round."""
    other = dict(l='r', r='l')
    out = {}
    for k, v in J.items():
        if k == 'view':
            out[k] = dict(right='left', left='right').get(v, v)
        elif k in ('hip', 'neck'):
            out[k] = (-v[0], v[1])
        else:
            out[k[0] + other[k[1]]] = (-v[0], v[1])
    return out


POSES['kick2'], POSES['side2'] = mirrored(POSES['kick']), mirrored(POSES['side'])
ARMS = ('el', 'hl', 'er', 'hr')


def between(old, new):
    """The beat's first frame: legs, body and head are in the new step and the arms still in the old one."""
    J = dict(POSES[new])
    was = POSES[old]
    dx, dy = J['neck'][0] - was['neck'][0], J['neck'][1] - was['neck'][1]
    for k in ARMS:
        J[k] = (was[k][0] + dx, was[k][1] + dy)
    return J


# Heads, 5 px wide. h H hair and hair in the light, s S z skin, lit, shaded, e eye, m mouth, c C b cap, lit, peak. Facing right unless it says front or back; the light comes from the left.
HEADS = {
    'cap': dict(front=['.CCc.', 'CCccc', 'bbbbb', 'hesez', 'hSssz', '.smz.'], right=['.CCc..', 'CCccc.', 'hhbbbb', 'hhses.', 'hSssz.', '.ssz..'], back=['.CCc.', 'CCccc', 'ccccc', 'Hhhhh', 'Hhhhh', '.Hh..']),
    'bun': dict(front=['.HHh.', 'HHhhh', 'Hesez', 'sSssz', '.sSz.'], right=['.HHh.', 'HHhhh', 'hhses', 'HhSsz', '.hsz.'], back=['.HHh.', 'HHhhh', 'HhHhh', 'hhhhh', '.hhz.']),
    'crop': dict(front=['.HHh.', 'HHhhh', 'hesez', 'sSssz', '.smz.'], right=['.HHh.', 'HHhhh', 'hhses', 'hSssz', '.ssz.'], back=['.HHh.', 'HHhhh', 'Hhhhh', 'hhhhz', '.szz.']),
    'round': dict(front=['.HHh.', 'HhhhH', 'seses', 'SSssz', '.smz.'], right=['.HHh.', 'HHhhh', 'hsses', 'SSssz', '.ssz.'], back=['.HHh.', 'HHhhh', 'hhhhh', 'shhhz', '.szz.']),
    'afro': dict(front=['.HHhh.', 'HHhhhh', 'Hesesh', 'hSsszh', '.hsSz.'], right=['.HHhh.', 'HHhhhh', 'Hhhses', 'hhSssz', '.hssz.'], back=['.HHhh.', 'HHhhhh', 'HHhhhh', 'hhhhhh', '.hszh.']),
}
OUTFITS = [
    dict(who='courier', skin=8.0, head='cap', hair=(HAIR, 4.8), cap=(BLUE, 5.2), top=(BLUE, 5.0), sleeve=(BLUE, 5.0), leg=(IRON, 2.6), shoe=(CREAM, 8.0), strap=(YELLOW, 6.0), big=0.95),
    dict(who='dress', skin=4.0, head='bun', hair=(CREAM, 5.6), top=(YELLOW, 6.4), sleeve=(YELLOW, 6.4), leg=(SKIN, 4.0), shoe=(CORAL, 4.4), skirt=(YELLOW, 6.4), big=1.0),
    dict(who='suit', skin=5.4, head='crop', hair=(HAIR, 0.8), top=(PLUM, 4.4), sleeve=(PLUM, 4.4), leg=(PLUM, 3.6), shoe=(IRON, 0.8), chair=True, big=1.0),
    dict(who='baker', skin=6.8, head='round', hair=(HAIR, 1.2), top=(CORAL, 4.6), sleeve=(CORAL, 4.6), leg=(TEAL, 2.6), shoe=(IRON, 1.0), apron=(CREAM, 8.0), big=1.3),
    dict(who='florist', skin=3.2, head='afro', hair=(HAIR, 0.6), top=(PLUM, 7.6), sleeve=(PLUM, 7.6), leg=(GREEN, 4.6), shoe=(YELLOW, 5.4), bib=(GREEN, 4.6), big=1.05),
]
PLACES = (6, 19, 32, 45, 58)           # the column between each one's feet
FINER = 6
BOX = 26                               # the square, in px, that a figure is drawn in: column 13 is the middle, the sole's row is 22


class Doll:
    """Simple solids on a fine grid, later ones in front; each pixel goes whole to what covers most of it."""

    def __init__(self):
        g = (np.arange(BOX * FINER) + 0.5) / FINER - 0.5
        self.x, self.y = np.meshgrid(g - 13, 22 - g)
        self.part = np.full(self.x.shape, -1)
        self.parts = []

    def add(self, on, look, dim=0.0):
        self.part[on] = len(self.parts)
        self.parts.append((look[0], look[1] - dim))

    def rod(self, a, b, ra, rb, look, dim=0.0):
        dx, dy = b[0] - a[0], b[1] - a[1]
        t = np.clip(((self.x - a[0]) * dx + (self.y - a[1]) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
        self.add(np.hypot(self.x - a[0] - t * dx, self.y - a[1] - t * dy) < ra + (rb - ra) * t, look, dim)

    def slab(self, rows, look, dim=0.0):
        """A shape given as (height, left edge, right edge), from the top down."""
        ys = [-r[0] for r in rows]
        a, b = np.interp(-self.y, ys, [r[1] for r in rows]), np.interp(-self.y, ys, [r[2] for r in rows])
        self.add((-self.y >= ys[0]) & (-self.y < ys[-1]) & (self.x >= a) & (self.x < b), look, dim)

    def pixels(self):
        """{(right, up): (ramp, step)}, with a lit left edge and a shaded right one."""
        count = np.stack([(self.part == i).reshape(BOX, FINER, BOX, FINER).sum((1, 3)) for i in range(len(self.parts))])
        full, best = count.sum(0) >= 0.5 * FINER ** 2, count.argmax(0)
        out = {}
        for r, c in zip(*np.nonzero(full)):
            name, step = self.parts[best[r, c]]
            left, right = best[r, c - 1] if full[r, c - 1] else -1, best[r, c + 1] if full[r, c + 1] else -1
            light = (0.8 if left != best[r, c] else 0) - (1.0 if right != best[r, c] else 0)
            out[(int(c) - 13, 22 - int(r))] = (name, step + light)
        return out


def face_on(out, look, J, x=0.0, up=0.0):
    """Lay the hand-drawn head on the figure."""
    view = J.get('view', 'front')
    rows = HEADS[look['head']]['right' if view == 'left' else view]
    if view == 'left':
        rows = [r[::-1] for r in rows]
    s, (hn, hs) = look['skin'], look['hair']
    ink = dict(h=(hn, hs), H=(hn, hs + 1.4), s=(SKIN, s), S=(SKIN, s + 0.9), z=(SKIN, s - 0.9), e=(SKIN, max(0.6 if s < 3.3 else 1.0, s - 4.4)), m=(SKIN, s - 0.6))
    if 'cap' in look:
        n, c = look['cap']
        ink.update(c=(n, c), C=(n, c + 1.6), b=(n, c - 2.4))
    wide = len(rows[0])
    x0 = near(J['neck'][0] + x) - (2 if view != 'left' else wide - 3)
    y0 = near(J['neck'][1] + up + 0.6)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink:
                out[(x0 + i, y0 + len(rows) - 1 - j)] = ink[ch]


def arm(D, look, J, side, dim=0.0):
    view, big = J.get('view', 'front'), look['big']
    sign = -1 if side == 'l' else 1
    nx, ny = J['neck']
    wide = 0.5 if view in ('left', 'right') else 1.75 * big
    s, e, h = (nx + sign * wide, ny - 0.7), J['e' + side], J['h' + side]
    grow = (big - 1) * 1.2 * sign
    e = (e[0] + grow, e[1])
    D.rod(s, e, 0.95, 0.8, look['sleeve'], dim)
    D.rod(e, h, 0.78, 0.66, (SKIN, look['skin']), dim)


def figure(look, J):
    """One standing dancer in one pose: {(right, up): (ramp, step)}."""
    D, big, view = Doll(), look['big'], J.get('view', 'front')
    side = view in ('left', 'right')
    (hx, hy), (nx, ny) = J['hip'], J['neck']
    wide = 0.4 if side else 0.95 * big
    back_arm = {'right': 'l', 'left': 'r'}.get(view)

    def leg(s, dim):
        sign = -1 if s == 'l' else 1
        f, k = J['f' + s], J['k' + s]
        toe = {'right': 1.0, 'left': -1.0, 'back': 0.0}.get(view, 0.7 * sign)
        D.rod((hx + sign * wide, hy), k, 1.15 * big, 0.95, look['leg'], dim)
        D.rod(k, (f[0], f[1] + 1.0), 0.92, 0.72, look['leg'], dim)
        D.rod((f[0], f[1] + 0.35), (f[0] + toe, f[1] + 0.3), 0.72, 0.6, look['shoe'], dim)
    if back_arm:
        arm(D, look, J, back_arm, 1.0)
    for s in ('lr' if view != 'left' else 'rl'):
        leg(s, 0.7 if s == 'r' else 0.0)
    thin = 0.75 if side else 1.0
    D.rod((hx, hy + 0.4), (hx, hy + 0.6), 1.5 * big * thin, 1.5 * big * thin, look['leg'] if 'skirt' not in look else look['skirt'])
    D.slab([(ny + 0.4, nx - 1.9 * big * thin, nx + 1.9 * big * thin), ((hy + ny) / 2, (hx + nx) / 2 - 1.55 * big * thin, (hx + nx) / 2 + 1.55 * big * thin), (hy + 0.4, hx - 1.6 * big * thin, hx + 1.6 * big * thin)], look['top'])
    if 'skirt' in look:
        mid = (J['kl'][0] + J['kr'][0]) / 2
        low = min(J['kl'][1], J['kr'][1])
        D.slab([(hy + 1.4, hx - 1.5, hx + 1.5), (hy - 0.6, hx - 2.4, hx + 2.4), (low - 0.2, min(J['kl'][0], mid - 1.6) - 1.5, max(J['kr'][0], mid + 1.6) + 1.5)], look['skirt'])
    if 'apron' in look and view != 'back':
        off = 0.5 * big if view == 'right' else -0.5 * big if view == 'left' else 0.0
        w = 0.9 if side else 1.45
        D.slab([(ny - 0.8, nx + off - 0.75 * w, nx + off + 0.75 * w), (hy + 1.4, hx + off - w * 1.2, hx + off + w * 1.2), (hy - 2.6, hx + off - w * 1.4, hx + off + w * 1.4)], look['apron'])
    if 'bib' in look:
        w = 0.8 if side else 1.5
        D.slab([(ny - 1.3, nx - w, nx + w), (hy + 0.3, hx - w * 1.15, hx + w * 1.15)], look['bib'])
    if 'strap' in look and not side:
        D.rod((nx - 1.5, ny - 0.2), (hx + 1.4, hy + 1.2), 0.5, 0.5, look['strap'])
    D.rod((nx, ny), (nx, ny + 1.2), 0.8, 0.8, (SKIN, look['skin'] - 0.8))
    raised = [s for s in 'lr' if s != back_arm]
    for s in raised:
        arm(D, look, J, s)
    out = D.pixels()
    face_on(out, look, J)
    return out


# ---- the dancer in the wheelchair

# The near wheel from the side: r R rim and rim in the light, t tyre, k a spoke, u hub. Two long slanting spokes to a side, none of them at right angles.
WHEELS = {
    'side': ['..RRRr..', '.Roookr.', 'Roookoor', 'Rkkuuoor', 'roouukkr', 'rookooor', '.rkooor.', '..rrtt..'],
    'edge': ['R.', 'Rk', 'Rk', 'Rk', 'rk', 'rk', 'rt', '.t'],
}
SEATS = {'rest': 'side', 'kick': 'side', 'kick2': 'side', 'up': 'side', 'lift': 'side', 'open': 'side', 'dip': 'side', 'side': 'side', 'side2': 'side', 'back': 'edge'}


def chair(look, J, pose):
    """The dancer in the wheelchair: he turns the chair to each side where the others kick, and rocks it back on its large wheels where they leap."""
    D, view = Doll(), J.get('view')
    skin = (SKIN, look['skin'])
    out = {}
    up = 0.9 if pose == 'lift' else -0.9 if pose == 'dip' else 0.0
    nx, ny = 0.0, 10.0 + up
    sgn = -1 if view == 'left' else 1
    ink = dict(r=(CREAM, 6.6), R=(CREAM, 8.6), t=(CREAM, 4.6), k=(CREAM, 3.0), u=(CREAM, 6.6), o=(STREET, 1.8))
    shift = (nx - J['neck'][0], ny - J['neck'][1])
    K = dict(J, neck=(nx, ny))
    for k in ARMS:
        K[k] = (J[k][0] + shift[0], J[k][1] + shift[1])
    if view == 'back':
        D.rod((-1.0, 4.0), (1.0, 4.0), 1.2, 1.2, look['leg'], 1.0)
        D.slab([(ny + 0.4, -1.9, 1.9), (5.0, -1.7, 1.7)], look['top'])
        D.slab([(8.2, -2.4, 2.4), (3.4, -2.4, 2.4)], (IRON, 2.4))
        D.rod((-3.0, 3.2), (3.0, 3.2), 0.5, 0.5, (IRON, 5.0))              # the axle
        for x in (-1.0, 1.0):
            D.rod((x, 2.4), (x, 1.2), 0.6, 0.6, look['shoe'])
        D.rod((0, ny), (0, ny + 1.0), 0.8, 0.8, skin, 0.8)
        for s in 'lr':
            arm(D, look, K, s)
        out = D.pixels()
        for x0, flip in ((-4, False), (3, True)):
            for j, row in enumerate(WHEELS['edge']):
                for i, ch in enumerate(row[::-1] if flip else row):
                    if ch in ink:
                        out[(x0 + i, 7 - j)] = ink[ch]
    else:
        lift = 1.6 if pose == 'lift' else 0.0
        far, close = ('l', 'r') if sgn > 0 else ('r', 'l')
        arm(D, look, K, far, 0.8)
        hip = (-0.6 * sgn, 5.6 + 0.5 * up)
        D.rod(hip, (3.2 * sgn, 6.0 + 0.6 * lift), 1.25, 1.05, look['leg'])
        D.rod((3.2 * sgn, 6.0 + 0.6 * lift), (4.4 * sgn, 2.2 + lift), 0.95, 0.75, look['leg'])
        D.rod((4.4 * sgn, 1.5 + lift), (5.4 * sgn, 1.6 + lift), 0.7, 0.6, look['shoe'])
        D.slab([(ny + 0.4, nx - 1.8, nx + 1.8), (5.6, hip[0] - 1.6, hip[0] + 1.6)], look['top'])
        D.slab([(ny + 0.4, nx + sgn - 0.9, nx + sgn + 0.5), (ny - 2.4, nx + sgn - 0.5, nx + sgn + 0.5)], (CREAM, 8.4))
        D.slab([(8.4, -2.9 * sgn - 0.5, -2.9 * sgn + 0.5), (4.6, -2.9 * sgn - 0.5, -2.9 * sgn + 0.5)], (IRON, 1.6))
        D.rod((nx, ny), (nx, ny + 1.0), 0.8, 0.8, skin, 0.8)
        arm(D, look, K, close)
        out = D.pixels()
        rows = WHEELS['side']
        x0 = -5 if sgn > 0 else -3
        for j, row in enumerate(rows):
            for i, ch in enumerate(row if sgn > 0 else row[::-1]):
                if ch in ink:
                    out[(x0 + i, 7 - j)] = ink[ch]
        raised = 1 if pose == 'lift' else 0
        for dx, dy, step in ((3, 1, 6.6), (4, 1, 3.6), (3, 0, 3.6), (4, 0, 2.6)):          # the small front wheel
            out[(dx * sgn, dy + raised)] = (CREAM, step)
        out[(-4 * sgn, 8)] = (CREAM, 7.0)                                  # the push handle
        out[(-3 * sgn, 8)] = (IRON, 1.6)
    face_on(out, look, K)
    return out


# ---- the people on the landings and at the bakery's door: 6 px, by hand. h hair, s skin, t top, l legs

SMALL = {
    'rest': ['......', '..hh..', '..ss..', '.tttt.', '.stts.', '..ll..', '..ll..'],
    'kick': ['.....s', '..hh.t', '..sst.', '..tt..', '.stt..', '.lll..', 'l..l..'],
    'up': ['.s..s.', '.thht.', '.tsst.', '..tt..', '..tt..', '..ll..', '..ll..'],
    'lift': ['s....s', 't.hh.t', '.tsst.', '..tt..', '..tt..', '..ll..', '..l.l.'],
    'open': ['......', '..hh.s', 's.sst.', '.ttt..', '..tt..', '..ll..', '.l..l.'],
    'dip': ['......', '......', '..hh..', '..ss..', '.tttt.', 's.ll.s', '.l..l.'],
    'side': ['......', '..hh..', '..hs.s', '..ttt.', '..tt..', '..ll..', '.l.l..'],
    'back': ['......', '..hh..', 's.hh.s', '.tttt.', '..tt..', '..ll..', '..ll..'],
}
SMALL['kick2'], SMALL['side2'] = [r[::-1] for r in SMALL['kick']], [r[::-1] for r in SMALL['side']]
ESCAPE = [
    dict(h=(HAIR, 0.6), s=(SKIN, 7.4), t=(YELLOW, 7.0), l=(BLUE, 3.0)),
    dict(h=(HAIR, 5.6), s=(SKIN, 8.4), t=(TEAL, 7.0), l=(CREAM, 8.0)),
    dict(h=(HAIR, 0.4), s=(SKIN, 5.0), t=(CREAM, 8.8), l=(GREEN, 6.0)),
]
KEEPER = dict(h=(HAIR, 0.6), s=(SKIN, 3.8), t=(CREAM, 8.4), l=(BLUE, 3.4))


# ---- the street

BASE = 39                              # the houses' last row; the pavement starts below it
FOOT = 57                              # the row of the front row's soles
LANDINGS = (7, 18, 29)


def sky(T, P):
    T.put(YY < N, SKY, np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]))


def lit(x, y):
    """How far the stage light reaches a front: warm at the left and low down, cool higher up and to the right."""
    return 1.6 * np.clip(1 - x / 64, 0, 1) + 1.4 * np.clip((y - 2) / 34, 0, 1)


def wall(T, x0, y0, x1, y1, name, base):
    T.box(x0, y0, x1, y1, name, np.round(2 * (base + lit((x0 + x1) / 2, YY))) / 2)


def bricks(T, x0, y0, x1, y1):
    wall(T, x0, y0, x1, y1, BRICK, 1.2)
    for y in range(y0, y1 + 1, 3):                                         # a few single bricks a shade darker, no joints
        for x in range(x0 + (y * 7) % 9, x1, 11):
            T.step[y, x:min(x + 2, x1 + 1)] -= 0.5


def window(T, x0, y0, x1, y1, glow):
    """A plain pane: lamplit when glow is over 0, else dusk blue with a paler slant."""
    if glow:
        T.box(x0, y0, x1, y1, LAMP, glow)
        T.box(x0, y0, x1, y0, LAMP, glow - 1.4)
    else:
        T.box(x0, y0, x1, y1, TEAL, 2.0)
        T.box(x0, y0, x0, y1, TEAL, 3.4)


def awning(T, x0, x1, y, name, rows=4):
    """A striped awning, 3 px to a stripe, its front edge one row deeper in shade."""
    for j in range(rows):
        for x in range(x0 - (j > 1), x1 + 1 + (j > 1)):
            first = (x - x0) // 3 % 2 == 0
            d = -1.6 if j == rows - 1 else 0.5 if j == 0 else 0.0
            T.dot(x, y + j, *((name, 4.8 + d) if first else (CREAM, 7.6 + d)))


def escape(T, P):
    """The fire escape: landings level on one row each, a plain rail behind, one clean flight of stairs from each landing to the next."""
    x0, x1 = P['escape']
    for n, y in enumerate(LANDINGS):
        T.box(x0, y - 3, x1, y - 3, IRON, 2.2)                             # the rail
        if P['posts']:
            for x in (x0, x1):
                T.box(x, y - 3, x, y, IRON, 2.2)
    for n, y in enumerate(LANDINGS[:-1]):
        a, b = P['stairs'][n]
        for j in range(1, 11):
            x = a + (b - a) * j / 11
            T.dot(x, y + j, IRON, 4.6)
            T.dot(x + 1, y + j, IRON, 1.6)
    for y in LANDINGS:
        T.box(x0, y, x1, y, IRON, 5.6)
        T.box(x0, y + 1, x1, y + 1, IRON, 1.2)


def flowers(T, x, foot, name, step):
    """A bucket of flowers: a steel pail 3 px wide under a ragged head of blooms."""
    T.sprite(['aa.b.', 'abbba', 'gbagg', '.pqd.', '.pqd.'], x - 2, foot, dict(a=(name, step), b=(name, step + 1.6), g=(GREEN, 4.0), p=(IRON, 7.6), q=(IRON, 6.0), d=(IRON, 4.4)))


def shops(T, P):
    """The ground floors: the florist's, the bakery and the theatre's canopy."""
    # florist's
    T.box(0, 30, 17, BASE, GREEN, 2.0)
    window(T, 1, 33, 10, BASE - 2, 6.6)
    T.box(12, 33, 15, BASE, GREEN, 0.8)
    awning(T, 0, 17, 30, GREEN)
    # bakery
    T.box(18, 29, 38, BASE, PLASTER, 4.0)
    window(T, 20, 33, 29, BASE - 2, 7.4)
    for x, w in ((21, 2), (24, 3), (28, 2)):                               # loaves on a shelf
        T.box(x, 36, x + w - 1, 36, HAIR, 6.4)
    T.box(32, 33, 36, BASE, LAMP, 7.4)                                     # the open door, lit
    awning(T, 19, 36, 29, CORAL)
    # theatre
    T.box(39, 28, 63, BASE, TEAL, 2.4)
    for x in (42, 48, 54, 60):
        T.box(x, 34, x + 3, BASE, LAMP, 5.6)
        T.box(x, 34, x + 3, 34, LAMP, 3.8)
    T.box(39, 28, 63, 32, PLUM, 2.4)
    T.box(40, 29, 63, 31, CREAM, 8.0)
    T.box(39, 33, 63, 33, TEAL, 0.8)
    for x in range(40, 64, 3):                                             # steady bulbs
        T.dot(x, 28, LAMP, 8.6)
        T.dot(x, 32, LAMP, 8.6)


def blade(T, x, y0, y1):
    """The theatre's upright sign: a plain pink board in a plum frame with steady bulbs up both sides."""
    T.box(x, y0, x + 4, y1, PLUM, 2.4)
    T.box(x + 1, y0 + 1, x + 3, y1 - 1, PLUM, 6.6)
    T.box(x + 1, y0 + 1, x + 1, y1 - 1, PLUM, 7.6)
    for y in range(y0 + 1, y1, 3):
        T.dot(x, y, LAMP, 8.4)
        T.dot(x + 4, y + 1, LAMP, 8.4)


def houses(T, P):
    if P['art']:
        bricks(T, 0, 0, 20, 29)
        T.box(20, 0, 20, 29, BRICK, 1.6)
        wall(T, 21, 15, 38, 29, PLASTER, 3.4)                              # over the bakery
        T.box(21, 14, 38, 14, PLASTER, 7.4)
        T.box(21, 15, 38, 15, PLASTER, 3.0)
        window(T, 24, 19, 27, 25, 0)
        window(T, 32, 19, 35, 25, 7.6)
        wall(T, 39, 6, 63, 28, TEAL, 2.0)                                  # the theatre
        T.box(39, 5, 63, 5, TEAL, 6.6)
        T.box(39, 6, 63, 6, TEAL, 1.6)
        for x, glow in ((47, 0), (53, 6.6), (59, 0)):
            window(T, x, 13, x + 3, 22, glow)
            T.box(x, 12, x + 3, 12, TEAL, 5.6)
        blade(T, 40, 8, 26)
    else:
        bricks(T, 0, 0, 9, 29)
        T.box(9, 0, 9, 29, BRICK, 1.6)
        wall(T, 56, 10, 63, 28, TEAL, 2.0)
        T.box(55, 9, 63, 9, TEAL, 6.6)
        T.box(56, 10, 63, 10, TEAL, 1.6)
        blade(T, 58, 12, 26)


def street(T, P):
    """The washed street: lilac, paler and rosier where the stage light falls, with broken level gleams of the sky and the shops."""
    pool = np.exp(-(((XX - 22) / 30) ** 2 + ((YY - 57) / 9) ** 2))
    far = np.clip((XX - 36) / 28, 0, 1)
    T.put(YY > BASE, STREET, np.round(2 * (4.6 + 2.2 * pool - 0.9 * far)) / 2)
    T.box(0, BASE + 1, 63, BASE + 1, STREET, 3.2)
    for x0, x1, rows in P['gleams']:                                       # the lit doors and windows, drawn out in the wet street
        for j in range(rows):
            a = (0, 1, 0, -1)[j % 4]
            T.wet += [(x, BASE + 2 + j, PLASTER, 8.0, 0.4 * (1 - j / (rows + 1))) for x in range(max(0, x0 + a), min(N - 1, x1 + a) + 1)]
    for x0, x1, y in SHINE:
        T.box(x0, y, x1, y, STREET, 7.5 - 1.5 * (x0 > 36))


SHINE = ((11, 14, 59), (24, 27, 60), (10, 12, 62), (37, 40, 59), (50, 53, 61), (25, 26, 63), (38, 39, 62))          # level gleams of the sky between the dancers
_STILL = {}


def still(art):
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        sky(T, P)
        houses(T, P)
        shops(T, P)
        escape(T, P)
        street(T, P)
        for x, name, step in P['buckets']:
            flowers(T, x, BASE + 1, name, step)
        _STILL[art] = T
    return _STILL[art]


# ---- the story

STEPS = ('lift', 'lift', 'open', 'rest', 'rest', 'kick', 'rest', 'kick2', 'rest', 'up', 'side', 'back', 'side2', 'open', 'open', 'dip')
FACING = ('right', 'right', 'right', 'right', 'right', 'left', 'left', 'right', 'right', 'right', 'right', 'back', 'left', 'left', 'left', 'right')        # the wheelchair's way round, beat by beat
FIRST = 4                              # the story's frame that the film starts on: everyone's arms are up and the petals are in the air
LATE = (0, 1, 0, 1, 0)                 # the second and fourth dancer step one frame after the others, so that the picture never jumps as a whole
TAPS = (3, 4, 6, 8)                    # the beats on which the bakery's shopkeeper lifts a foot
PETALS = [(-1.6, 3.6, 0, 9), (-0.7, 4.3, 1, 7), (0.3, 4.7, 0, 9), (1.1, 4.0, 1, 7), (2.0, 3.4, 0, 9), (-0.2, 3.5, 2, 9), (1.5, 4.5, 2, 9), (2.7, 2.9, 1, 7), (3.1, 3.8, 0, 9), (0.8, 3.1, 1, 9)]          # each petal's speed to the right and up, px a frame, how many frames late it leaves, its tone


_DOLLS = {}


def doll(i, k):
    """Dancer i on frame k of the story."""
    k = (k - LATE[i]) % FRAMES
    b, now = k // 3, STEPS[k // 3]
    was = STEPS[b - 1]
    settled = k % 3 > 0 or now == was
    way = FACING[b]
    key = (i, now, None if settled else was, way if i == 2 else '')
    if key not in _DOLLS:
        look = OUTFITS[i]
        J = POSES[now] if settled else between(was, now)
        _DOLLS[key] = chair(look, dict(J, view=way), now) if look.get('chair') else figure(look, J)
    return _DOLLS[key]


GLEAM = ((1, 0, (-2, 2), 0.55), (4, 0, (-2, 2), 0.7), (7, 1, (-3, 2), 0.7), (9, 0, (-2, 2), 0.5), (11, -1, (-2, 2), 0.6), (14, 0, (-1, 1), 0.35))        # row by row: the height mirrored, the slip, the reach, the strength


def mirror(T, i, k):
    """A dancer's colours in the wet street: the figure turned over and squashed to six rows, slipped sideways from row to row and fading toward us."""
    px = doll(i, k)
    for j, (up, slip, (a, b), strength) in enumerate(GLEAM):
        y = FOOT + 1 + j
        for dx in range(a, b + 1):
            q, x = px.get((dx, up)), PLACES[i] + dx + slip
            if q and 0 <= x < N:
                T.wet.append((x, y, q[0], max(2.5, q[1] - 0.5), strength))


def scene(art, film):
    """One frame of the film as tones."""
    P, k = PLAN[art], (film + FIRST) % FRAMES
    T = still(art).copy()
    late = (k - 2) % FRAMES                                                # the fire escape is two frames behind
    pose = STEPS[late // 3]
    for (x, y), look in zip(P['small'], ESCAPE):
        T.sprite(SMALL[pose], x - 2, y - 1, look)
    b = k // 3
    cheer = 'lift' == STEPS[b]
    rows = ['s..s' if cheer else '....', 'thht' if cheer else '.hh.', '.ss.', '.tt.' if cheer else 'tttt', '.tt.' if cheer else 'stts', '.ll.', '.l..' if b in TAPS and k % 3 < 2 else '.ll.']
    T.sprite(rows, P['keeper'], BASE, KEEPER)
    x0, y0 = P['bucket'], BASE - 3
    for vx, vy, wait, tone in PETALS:
        t = (k - wait + 2) % FRAMES
        if 0 < t < 12:
            x, y = x0 + 1.1 * vx * min(t, 5) + 0.3 * max(0, t - 5), y0 - P['spray'] * (vy * t * 0.8 - 0.07 * vy * t * t)
            if y < BASE + 2 and (art or y >= 29):
                T.dot(x, y, PLUM, tone)
    for i in range(5):
        mirror(T, i, k)
    body = set()
    for i, x in enumerate(PLACES):
        for (dx, up), (name, step) in doll(i, k).items():
            T.dot(x + dx, FOOT - up, name, step)
            body.add((x + dx, FOOT - up))
    T.wet = [w for w in T.wet if w[:2] not in body]
    return T


PLAN = {
    True: dict(art=True, sky=[(0, 2.5), (5, 4.0), (9, 6.0), (14, 8.5)], gleams=((24, 26, 5), (37, 39, 6), (50, 52, 5)), escape=(2, 17), posts=True, stairs=((15, 4), (4, 15)), small=((5, 7), (14, 18), (5, 29)), keeper=33, spray=1.35, bucket=14,
               buckets=((2, PLUM, 6.0), (8, YELLOW, 6.0), (14, CORAL, 5.4))),
    False: dict(art=False, sky=[(0, 0.75), (12, 1.5), (25, 1.9), (26, 4.0), (28, 7.5)], gleams=((24, 26, 5), (37, 39, 6), (50, 52, 5)), escape=(0, 9), posts=False, stairs=((8, 4), (4, 8)), small=((2, 7), (2, 18), (2, 29)), keeper=33, spray=0.75, bucket=14,
                buckets=((2, PLUM, 6.0), (8, YELLOW, 6.0), (14, CORAL, 5.4))),
}


def paint_version(v):
    frames = [scene(v.art, k).picture() for k in range(FRAMES)]
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in frames], 'dance')


def ground():
    """The face's sky behind the text as (row, colour) stops."""
    im = scene(False, 0).picture()
    return [(y, hexc(im[y, 30])) for y in range(26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'evening': ground()})
    pk.finish(problems, code)
