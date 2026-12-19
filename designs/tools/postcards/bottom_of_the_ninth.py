"""bottom-of-the-ninth: a night ball game and one long home run, on a 64x64 LED panel.

The picture. We stand just behind home plate at a small ballpark on a summer night. The batter, large and near on the left, is side-on to us in plain cream with a plum helmet, plum sleeves and a mint belt; nobody wears a number or a badge.
Beyond are the tan home circle with its chalk lines, the infield mown in soft bands, the pitcher small on the mound, fielders smaller still, a level fence, the dark stands full of people and the light towers, under a deep blue sky.

Scale. One camera for everything: 14.4 px a metre at the plate, 6 m from us, so the batter (1.8 m) is 26 px tall when upright and 24 in the stance; 3.6 px a metre at the mound, 18.4 m further on (the pitcher is 7 px); 0.75 px a metre at the
fence, about 110 m away (2 px). The people in the stands are drawn at about twice their true size, so that they show when they rise; the ball is too, so that the eye can follow it.

The story, once a loop (48 frames at 200 ms). Stillness, with a small waggle of the bat; the pitcher winds up and throws; a stride, the swing, the crack; the ball climbs past the lights and comes down beyond the fence. The people round the place
where it lands are on their feet first and the wave of raised arms runs outward from there, under two slow fireworks. The batter has lowered the bat and shades the eyes to watch. Then the crowd sits down, the batter lifts the bat
back to the shoulder, and the next pitch may come. The batter never leaves the plate, so the loop closes by itself. The frames are turned (FIRST) so that the film starts just after the crack.

The face. The same field from a little lower, below the clock's plain night sky: the batter, the same drawings, stands under the date, a light tower has the left column and the ball climbs out through the right one. Nothing at x 10-54 above
row 28 changes. Text: TEXT, a light pair on the dark sky."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bottom-of-the-ninth'
FRAMES, SPEED = 48, 200
FIRST = 17                            # the story's frame that the film starts on
META = {"title": "Bottom of the Ninth", "category": "creative",
        "description": "A night ball game under the lights: the batter swings, the ball sails over the fence and the whole crowd rises. #baseball #movienight #pixelart"}
TEXT = ('#FFF4D6', '#A6F0CC')

# Ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'fm_ninth_sky': pk.make_ramp(['#0B1242', '#122060', '#1D3484', '#3458A8', '#6C92CC', '#C6DCEC']),
    'fm_ninth_grass': pk.make_ramp(['#0C3A4A', '#14604E', '#238A4C', '#4CB050', '#8CD060', '#D4EE98']),
    'fm_ninth_clay': pk.make_ramp(['#4A2A4C', '#7C4650', '#AE6C50', '#D2945E', '#EABC84', '#FFE6BC']),
    'fm_ninth_cream': pk.make_ramp(['#5A5690', '#8C88B4', '#C0B8C8', '#EADCC8', '#FFF2D8', '#FFFFF4']),
    'fm_ninth_plum': pk.make_ramp(['#240E3C', '#48195C', '#742A80', '#A4489E', '#D480BC', '#FFCCE4']),
    'fm_ninth_mint': pk.make_ramp(['#0E4456', '#1C7878', '#3EB090', '#7CDCB0', '#BCF6D0', '#F4FFEE']),
    'fm_ninth_skin': pk.make_ramp(['#34162C', '#683430', '#9C583C', '#C88252', '#EEB280', '#FFE4C0']),
    'fm_ninth_stand': pk.make_ramp(['#10123C', '#1C1E52', '#2C2E68', '#44487E', '#686C98', '#A4A4BC']),
    'fm_ninth_warm': pk.make_ramp(['#2A1840', '#5A2C50', '#96485A', '#CC7460', '#F0AC78', '#FFE4B4']),
    'fm_ninth_cool': pk.make_ramp(['#141C4C', '#26407A', '#3C6CA4', '#5E9CC0', '#94CCD4', '#DCF4EC']),
    'fm_ninth_lamp': pk.make_ramp(['#1D3484', '#4C6CB0', '#92A8CC', '#DCD8D0', '#FFF2CC', '#FFFFF0']),
    'fm_ninth_wood': pk.make_ramp(['#3A1C34', '#74403C', '#B07848', '#DCA864', '#F8D698', '#FFF6D8']),
    'fm_ninth_rose': pk.make_ramp(['#122060', '#3C2C78', '#84408C', '#D0608C', '#FF9C9C', '#FFE4CC']),
    'fm_ninth_gold': pk.make_ramp(['#122060', '#38386C', '#806060', '#CC9850', '#FFD46C', '#FFF8D0']),
})
FINE = ('fm_ninth_sky',)              # ramps laid in quarter steps; the others in half steps


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    return np.round(np.asarray(step) * per) / per


def near(v):
    return int(np.floor(v + 0.5))


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel, so that light can be laid on along each material's own ramp."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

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

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the field, laid out in metres and seen through one camera

SCALE, HOME = 87.0, 6.0               # px a metre at 1 m; metres from us to the plate
PLATE = 0.42                          # the plate's metres to the right of our line of sight
TURN = np.radians(11.0)               # the mound lies a little to the right of straight ahead


def spot(P, along, across=0.0, up=0.0):
    """The column, row and px a metre of a place on the field: metres from the plate toward the mound, metres to the right of that line, metres above the ground."""
    x = PLATE + along * np.sin(TURN) + across * np.cos(TURN)
    z = HOME + along * np.cos(TURN) - across * np.sin(TURN)
    s = SCALE / z
    return 32 + x * s, P['horizon'] + (P['eye'] - up) * s, s


def field(T, P):
    """Grass in soft mown bands, the clay of the infield and the chalk. Every pixel takes the material that covers most of it."""
    votes = np.zeros((3, N, N))
    band = np.zeros((N, N))
    for dy in (-0.33, 0.0, 0.33):
        for dx in (-0.33, 0.0, 0.33):
            z = SCALE * P['eye'] / np.maximum(YY + dy - P['horizon'], 0.05)
            x = (XX + dx - 32) / SCALE * z - PLATE
            z = z - HOME
            a, b = x * np.sin(TURN) + z * np.cos(TURN), x * np.cos(TURN) - z * np.sin(TURN)      # toward the mound, across
            u, v = (a + b) / np.sqrt(2), (a - b) / np.sqrt(2)                                     # along the two base lines
            mound = np.hypot(a - 18.0, b) < 2.7
            clay = (np.hypot(a, b) < 4.0) | ((np.minimum(u, v) < 1.0) & (np.minimum(u, v) > -1.1) & (np.maximum(u, v) < 30))
            clay |= (np.hypot(a - 18.4, b) < 29.0) & ((u > 26.0) | (v > 26.0)) & (np.minimum(u, v) > -1.1)
            votes[0] += ~(mound | clay)
            votes[1] += clay & ~mound
            votes[2] += mound
            band += np.floor((b + 62.1) / np.where(a < 48, 2.6, 7.8)) % 2 / 9
    on = YY > P['horizon']
    best = votes.argmax(0)
    T.put(on, 'fm_ninth_grass', 4.9 + 1.2 * (band > 0.5) - 0.5 * np.clip((YY - 52) / 11, 0, 1))
    worn = vn(XX / 2.4, YY, 2.6, 5)
    T.put(on & (best == 1), 'fm_ninth_clay', 4.0 + 0.5 * (worn > 0.66) - 0.5 * (worn < 0.3) - 0.6 * np.clip((YY - 50) / 12, 0, 1))
    T.put(on & (best == 2), 'fm_ninth_clay', 6.0)

    def chalk(p, q, up):
        (x0, y0, _), (x1, y1, _) = spot(P, *p), spot(P, *q)
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n + 1):
            T.dot(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, 'fm_ninth_cream', up)
    chalk((1.9, -1.9), (19.4, -19.4), 6.6)                                 # the two foul lines
    chalk((0.8, 0.8), (19.4, 19.4), 6.6)
    for side in (-1, 1):                                                   # the two batter's boxes
        a, b = 0.45 * side, 1.85 * side
        for p, q in (((-0.95, a), (0.95, a)), ((-0.95, b), (0.95, b)), ((0.95, a), (0.95, b)), ((-0.95, a), (-0.95, b))):
            chalk(p, q, 5.6)
    x, y, _ = spot(P, 0.1)
    for j, (a, b) in enumerate(((-3, 3), (-3, 3), (-1, 2))):               # the plate
        for i in range(a, b + 1):
            T.dot(x + i, y + j - 1, 'fm_ninth_cream', 9.0 if j < 2 else 6.0)


def sky(T, P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    for x, y, r, up in P['glow']:
        s = s + up * np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / r ** 2)
    T.put(YY < N, 'fm_ninth_sky', whole(np.clip(s, 0, 10), 4))
    for x, y in P['stars']:
        T.dot(x, y, 'fm_ninth_sky', 6.0)


def tower(T, x, top, foot):
    """A light tower: a bank of lamps in three rows, each row set a little to one side of the one above, on two legs with one slanting brace to a bay."""
    wide, rows = 9, 3
    last = top + rows * 2
    l, r = x + 2, x + 6
    for y in range(last, foot + 1):
        T.dot(l, y, 'fm_ninth_stand', 5.4)
        T.dot(r, y, 'fm_ninth_stand', 7.4)
        i = (y - last) % 8
        if i % 4:
            T.dot(l + i if i < 4 else r - (i - 4), y, 'fm_ninth_stand', 5.8)
    T.put((YY >= top - 1) & (YY < last) & (XX >= x - 1) & (XX <= x + wide), 'fm_ninth_stand', 2.0)
    for j in range(rows):
        for i in range(wide):
            if (i + j) % 3 < 2:
                T.dot(x + i, top + 2 * j, 'fm_ninth_lamp', 9.4 if (i + j) % 3 == 0 else 8.4)


def people(P):
    """Everyone in the stands: (column, row of the lap, head, shirt, width, who gets up, share of a frame late)."""
    out, dice = [], np.random.default_rng(P['seed'])
    for n, y in enumerate(P['seats']):
        x = -1 + (n * 2) % 3
        while x < N:
            h = [float(v) for v in dice.random(6)]
            w = 2 if h[0] > 0.62 else 1
            if h[1] > 0.10 and not any(a <= x <= b for a, b in P['aisles'](y)):
                dim = P['dim'] * (len(P['seats']) - 1 - n)
                warm = h[2] < 0.5
                shirt = ('fm_ninth_warm' if warm else 'fm_ninth_cool', 2.9 + 2.0 * h[3] - dim)
                head = ('fm_ninth_skin', 3.2 + 2.6 * h[4] - dim)
                out.append((x, y, head, shirt, w, h[5] > 0.12, 2.4 * h[0]))
            x += w + (1 if h[3] < 0.72 else 2)
    return out


def stands(T, P):
    """The dark stands behind a level fence: a seat row to each rank of people, a pale front edge and a lit roof line."""
    top, fence = P['stand'], P['fence']
    T.put((YY >= top) & (YY < fence), 'fm_ninth_stand', 1.6 + 1.2 * (YY - top) / (fence - top))
    T.put(YY == top, 'fm_ninth_stand', 4.6)
    T.put((YY >= fence) & (YY <= P['horizon'] + 1), 'fm_ninth_mint', 1.6)
    T.put(YY == fence, 'fm_ninth_mint', 5.0)


def board(T, P):
    """The scoreboard: a dark panel with plain bars and dots of colour, nothing to read."""
    if 'board' not in P:
        return
    x, y, w, h = P['board']
    T.put((XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h), 'fm_ninth_stand', 0.6)
    T.put((XX >= x) & (XX < x + w) & (YY == y), 'fm_ninth_stand', 5.0)
    for dx, dy, n, name, s in ((2, 2, 4, 'gold', 6.6), (8, 2, 2, 'mint', 5.0), (2, 4, 2, 'rose', 6.4), (6, 4, 5, 'mint', 5.6)):
        for i in range(n):
            T.dot(x + dx + i, y + dy, 'fm_ninth_' + name, s)


# ---- the batter: joints set by hand, simple solids on a fine grid, a hand-drawn head

# Places in px from the middle of the feet: right, up. hip, neck; feet (heel), knees; hands, elbows (b: the back or left one, f: the front or right one); bat: its knob and its tip; head: its drawing and its lower left pixel.
POSES = {
    'stance': dict(hip=(-1.5, 11.5), neck=(0.0, 18.5), bf=(-6, 0), bk=(-5.5, 6), ff=(5, 1), fk=(4.5, 7), be=(-7.4, 16.0), fe=(-0.4, 15.4), bh=(-5.0, 19.2), fh=(-4.2, 17.8), bat=((-4.6, 17.5), (-8.0, 29.0)), head=('level', -2, 18)),
}
POSES['waggle'] = dict(POSES['stance'], bat=((-4.6, 17.5), (-5.4, 29.5)))
POSES['load'] = dict(POSES['stance'], hip=(-2.5, 11.5), neck=(-1.0, 18.5), ff=(3.0, 4), fk=(4.0, 9.5), be=(-8.4, 16.6), fe=(-1.4, 15.6), bh=(-6.4, 19.8), fh=(-5.6, 18.4), bat=((-6.0, 18.0), (-5.0, 30.0)), head=('level', -3, 18))
POSES['stride'] = dict(POSES['stance'], hip=(-0.5, 10.8), neck=(-0.5, 17.8), ff=(8.0, 1), fk=(5.5, 6.5), be=(-6.0, 14.0), fe=(0.5, 14.5), bh=(-3.6, 16.2), fh=(-2.8, 15.6), bat=((-3.0, 15.8), (-13.6, 21.0)), head=('level', -2, 17))
POSES['contact'] = dict(POSES['stance'], hip=(0.5, 11.0), neck=(-0.5, 18.0), bf=(-6, 1), bk=(-2.5, 5.0), ff=(8.0, 1), fk=(5.0, 6.5), be=(2.5, 13.5), fe=(5.0, 16.0), bh=(8.0, 14.2), fh=(8.6, 14.8), bat=((8.0, 14.6), (20.0, 15.6)), head=('level', -2, 17))
POSES['lift'] = dict(POSES['contact'], neck=(0.0, 18.2), be=(4.5, 15.0), fe=(5.5, 18.0), bh=(8.6, 18.6), fh=(8.8, 19.4), bat=((8.4, 18.4), (15.0, 28.6)), head=('level', -2, 17))
POSES['wrap'] = dict(POSES['contact'], hip=(0.8, 11.5), neck=(0.8, 18.8), be=(5.2, 15.4), fe=(7.0, 17.0), bh=(4.4, 18.0), fh=(4.4, 19.0), bat=((2.0, 20.0), (-9.6, 15.4)), head=('up', -1, 18), behind=True)
POSES['lower'] = dict(hip=(-0.5, 12.2), neck=(0.0, 19.4), bf=(-4.5, 0), bk=(-3.5, 6), ff=(4.5, 1), fk=(3.5, 7), be=(-4.6, 15.0), fe=(5.4, 14.6), bh=(-6.6, 11.6), fh=(8.5, 17.5), bat=((-6.6, 12.2), (-12.6, 2.6)), head=('up', -2, 19))
POSES['watch'] = dict(POSES['lower'], bat=((-6.6, 12.4), (-9.4, 1.0)), fe=(8.6, 19.2), fh=(6.0, 23.4), head=('up', -2, 19))
POSES['raise'] = dict(POSES['stance'], neck=(0.0, 19.0), hip=(-1.0, 12.0), ff=(4.5, 1), fk=(4.0, 7), bf=(-5, 0), bk=(-4.5, 6), be=(-6.0, 15.0), fe=(1.5, 14.5), bh=(-4.0, 16.0), fh=(-3.0, 15.4), bat=((-3.4, 15.0), (-13.6, 21.6)), head=('level', -2, 18))

# The batter's head in a helmet, looking right: p P Q the plum from shade to light, M the brim, s z skin lit and shaded, e the eye, n the nose, m the mouth's corner, h hair.
HEADS = {
    'level': ['..PPQ...', '.PPPPQ..', 'pPPPPPMM', 'pPPses..', 'pPPzssn.', '.hzssm..', '..zss...'],
    'up': ['.PPPQ.M.', 'pPPPPMM.', 'pPPsesn.', 'pPPzss..', '.hzssm..', '..zss...', '..zz....'],
}
WEAR = dict(p=('fm_ninth_plum', 2.0), P=('fm_ninth_plum', 4.2), Q=('fm_ninth_plum', 6.6), M=('fm_ninth_mint', 7.0), s=('fm_ninth_skin', 6.6), z=('fm_ninth_skin', 4.8), e=('fm_ninth_skin', 0.6), n=('fm_ninth_skin', 7.2), m=('fm_ninth_skin', 3.6), h=('fm_ninth_skin', 0.4))
PARTS = [('fm_ninth_cream', 4.4), ('fm_ninth_cream', 7.6), ('fm_ninth_cream', 3.2), ('fm_ninth_cream', 6.0), ('fm_ninth_plum', 3.2), ('fm_ninth_plum', 5.4), ('fm_ninth_skin', 4.6), ('fm_ninth_skin', 6.8), ('fm_ninth_stand', 0.8), ('fm_ninth_stand', 2.4),
         ('fm_ninth_mint', 5.6), ('fm_ninth_mint', 7.2), ('fm_ninth_wood', 4.8), ('fm_ninth_wood', 7.4)]
CREAM, FAR, PLUM, SKIN, SHOE, MINT, WOOD = range(0, 14, 2)
FINER = 6


def batter(T, pose, x, foot):
    """The batter in one pose: every solid split into a shaded and a lit side (the light comes from the upper right), each pixel whole to what covers most of it."""
    J = POSES[pose]
    g = (np.arange(N * FINER) + 0.5) / FINER - 0.5
    gx, gy = np.meshgrid(g - x, foot - g)
    part = np.full(gx.shape, -1)

    def rod(a, b, ra, rb, kind, edge=0.1):
        (ax, ay), (bx, by) = a, b
        dx, dy = bx - ax, by - ay
        t = np.clip(((gx - ax) * dx + (gy - ay) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
        ox, oy, r = gx - ax - t * dx, gy - ay - t * dy, ra + (rb - ra) * t
        on = np.hypot(ox, oy) < r
        part[on] = (kind + (ox * 0.75 + oy * 0.5 > -edge * r))[on]

    def shoe(p):
        rod((p[0] - 0.4, p[1] + 0.6), (p[0] + 2.4, p[1] + 0.4), 1.0, 0.8, SHOE)

    def leg(f, k, kind):
        shoe(f)
        rod((J['hip'][0] + (1.0 if kind == FAR else -0.6), J['hip'][1]), k, 2.5, 2.1, kind)
        rod(k, (f[0], f[1] + 2.4), 2.0, 1.4, kind)

    def arm(s, e, h, far):
        rod(s, e, 1.9, 1.6, FAR if far else CREAM)
        rod(e, h, 1.35, 1.1, PLUM)
        rod(h, (h[0] + 0.1, h[1]), 1.15, 1.15, SKIN)

    def bat():
        (ax, ay), (bx, by) = J['bat']
        mx, my = ax + 0.42 * (bx - ax), ay + 0.42 * (by - ay)
        rod((ax, ay), (mx, my), 0.62, 0.7, WOOD, 9)
        rod((mx, my), (bx, by), 0.8, 1.15, WOOD)
    nx, ny = J['neck']
    front, back = (nx + 2.0, ny - 1.4), (nx - 2.2, ny - 1.6)
    if J.get('behind') or pose in ('lower', 'watch'):
        bat()
    far_first = pose in ('stance', 'waggle', 'load', 'stride', 'raise')
    leg(J['ff'], J['fk'], FAR)
    if not far_first and pose not in ('lower', 'watch', 'wrap'):
        arm(front, J['fe'], J['fh'], True)
    leg(J['bf'], J['bk'], CREAM)
    hx, hy = J['hip']
    rod((hx, hy + 0.6), (nx - 0.2, ny - 2.2), 3.0, 3.5, CREAM, 0.0)
    rod((hx - 2.2, hy + 0.9), (hx + 2.4, hy + 0.9), 0.55, 0.55, MINT)
    rod((nx + 0.3, ny + 0.4), (nx + 0.6, ny + 1.4), 1.3, 1.3, SKIN)
    if far_first:
        bat()
        arm(back, J['be'], J['bh'], False)
        arm(front, J['fe'], J['fh'], False)
    elif pose in ('lower', 'watch'):
        arm(back, J['be'], J['bh'], False)
    else:
        if not J.get('behind'):
            bat()
        arm(back, J['be'], J['bh'], False)
    count = np.stack([(part == i).reshape(N, FINER, N, FINER).sum((1, 3)) for i in range(len(PARTS))])
    full = count.sum(0) >= 0.5 * FINER ** 2
    best = count.argmax(0)
    for i, (name, step) in enumerate(PARTS):
        T.put(full & (best == i), name, step)
    name, hx, hy = J['head']
    T.sprite(HEADS[name], x + hx, foot - hy, WEAR)
    if pose in ('lower', 'watch', 'wrap'):                                  # the front arm passes before the face
        part[:] = -1
        arm(front, J['fe'], J['fh'], False)
        count = np.stack([(part == i).reshape(N, FINER, N, FINER).sum((1, 3)) for i in range(len(PARTS))])
        for i, (name, step) in enumerate(PARTS):
            T.put((count.sum(0) >= 0.5 * FINER ** 2) & (count.argmax(0) == i), name, step)


# ---- the small figures

PITCHER = {
    'set': ['.cc.', '.ss.', 'jjjj', 'jjj.', '.tt.', '.tt.', '.uu.'],
    'wind': ['.sj.', '.cc.', '.ss.', 'jjj.', 'ttj.', '.tt.', '..u.'],
    'throw': ['s.cc.', 'j.ss.', '.jjj.', '.jj..', 'tt.t.', 'u..tt', '....u'],
    'after': ['.....', '.cc..', '.ssj.', '.jjj.', 'jtt..', '.t.t.', 'u..u.'],
}
KIT = dict(c=('fm_ninth_plum', 1.4), s=('fm_ninth_skin', 5.8), j=('fm_ninth_cool', 8.0), t=('fm_ninth_cool', 6.6), u=('fm_ninth_stand', 0.6))
FIELDERS = [(37.0, -20.0, 'near'), (39.0, 8.0, 'near'), (70.0, -16.0, 'far'), (70.0, 3.0, 'far')]          # metres from the plate, metres across


def fielders(T, P):
    for a, b, kind in FIELDERS:
        x, y, _ = spot(P, a, b)
        rows = ['c.', 's.', 'jj', 'tt'] if kind == 'near' else ['j', 't']
        T.sprite(rows, near(x), near(y), KIT)


# ---- the ball

def ball_at(P, t):
    """The ball's column and row, its size in px and whether it shows, by the story's frame."""
    path = P['pitch'] + P['flight']
    if not path[0][0] <= t <= path[-1][0]:
        return None
    i = max(n for n, q in enumerate(path) if q[0] <= t)
    if path[i][0] == t or i == len(path) - 1:
        return path[i][1:]
    a, b = path[i], path[i + 1]
    u = (t - a[0]) / (b[0] - a[0])
    return tuple(a[j] + (b[j] - a[j]) * u for j in (1, 2)) + (a[3],)


def lay_ball(T, P, t):
    """The ball and its short fading trail."""
    here = ball_at(P, t)
    was = ball_at(P, t - 1)
    if was and here and t > HIT:
        n = int(max(abs(here[0] - was[0]), abs(here[1] - was[1]))) + 1
        for i in range(n):
            u = i / n
            if n * (1 - u) < 7:
                T.dot(was[0] + (here[0] - was[0]) * u, was[1] + (here[1] - was[1]) * u, 'fm_ninth_lamp', 3.0 + 3.6 * u)
    if here:
        x, y, size = here
        for j in range(size):
            for i in range(size):
                T.dot(x + i, y + j, 'fm_ninth_lamp', 10 if (i, j) != (0, 1) or size < 2 else 8.0)


# Streaks of a firework: degrees, where each starts and ends as shares of the radius.
RAYS = ((4, .55, 1.0), (38, .5, .9), (70, .6, 1.0), (103, .5, .95), (139, .55, 1.0), (172, .5, .85), (206, .6, 1.0), (241, .5, .9), (275, .6, .95), (318, .5, 1.0), (22, .15, .35), (95, .2, .35), (158, .15, .3), (228, .2, .35), (300, .2, .35))


def burst(T, x, y, r, name, age, left=0):
    """A slow firework: separate streaks that run outward over five frames and sink a little, in a soft glow on the sky's own ramp, then a long fade. Every pixel lights once and dims once."""
    if not 0 <= age <= 15:
        return
    glow = 1.75 * np.clip(age / 4.0, 0, 1) * np.clip((15 - age) / 9.0, 0, 1)
    on = (T.name == T.index('fm_ninth_sky')) & (XX >= left)
    T.step[on] = whole(T.step + glow * np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / (0.75 * r) ** 2), 4)[on]
    lit = {}
    for turn, a, b in RAYS[:10] if r < 6 else RAYS:
        for q in np.arange(r * a, r * b + 0.01, 0.5):
            t = np.radians(turn)
            p = near(x + q * np.cos(t)), near(y - 0.92 * q * np.sin(t) + 0.02 * q * q)
            born = q / r * 5.0
            up = np.clip(min((age - born + 1) / 3.0, 1 - (age - born - 3.0) / 7.0), 0, 1)
            lit[p] = max(lit.get(p, 0), up * (0.6 + 0.4 * q / (r * b)))
    for (px, py), up in sorted(lit.items()):
        if up > 0.08 and 0 <= px < N and 0 <= py < N and on[py, px]:
            T.dot(px, py, name, 2.0 + 6.8 * up)


# ---- the story

HIT = 14
ACTS = [(0, 'stance'), (4, 'waggle'), (7, 'stance'), (10, 'load'), (12, 'stride'), (14, 'contact'), (16, 'lift'), (18, 'wrap'), (21, 'lower'), (23, 'watch'), (38, 'lower'), (40, 'raise'), (42, 'stance')]
THROWS = [(0, 'set'), (6, 'wind'), (10, 'throw'), (12, 'after'), (18, 'set')]
DOWN = 27                             # the ball comes down among the people


def act(table, t):
    return [p for k, p in table if k <= t][-1]


def up_at(P, x, late, t):
    """How far someone in the stands has risen, 0 to 1: the wave runs outward from where the ball comes down, and everyone sits again in the same order."""
    far = abs(x - P['flight'][-1][1])
    a, b = DOWN - 2 + far / 6.0 + late, DOWN + 10 + far / 10.0 + late
    return float(np.clip((t - a) / 3.0, 0, 1) * np.clip((b + 3 - t) / 3.0, 0, 1))


def crowd(T, P, t):
    for x, y, head, shirt, w, rises, late in P['people']:
        up = up_at(P, x, late, t) if rises else 0.0
        lift = 0 if up < 0.34 else 1
        for i in range(w):
            T.dot(x + i, y, shirt[0], shirt[1] + 1.0 * up)
            if lift:
                T.dot(x + i, y - 1, shirt[0], shirt[1] + 1.4 * up)
        T.dot(x, y - 1 - lift, head[0], head[1] + 1.5 * up)
        if up > 0.67 and y - 3 >= P['ceiling']:
            T.dot(x + (w if late > 1.2 else -1), y - 3, head[0], head[1] + 2.0)


def still(P):
    T = Tones()
    sky(T, P)
    for q in P['towers']:
        tower(T, *q)
    board(T, P)
    stands(T, P)
    field(T, P)
    fielders(T, P)
    x, foot = P['batter']
    shade = ((XX - x + 4) / 11.0) ** 2 + ((YY - foot - 0.4) / 2.1) ** 2 < 1
    T.step[shade] = np.maximum(T.step - 1.6, 1.0)[shade]
    return T


def scene(art, t):
    """One frame of the story as tones."""
    P = PLAN[art]
    if art not in _STILL:
        P['people'] = people(P)
        _STILL[art] = still(P)
    S, T = _STILL[art], Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), S.names
    crowd(T, P, t)
    for x, y, r, name, start in P['bursts']:
        burst(T, x, y, r, name, t - start, P.get('clear', 0))
    x, y, _ = spot(P, 18.4, 0, 0.25)
    rows = PITCHER[act(THROWS, t)]
    T.sprite(rows, near(x) - 2, near(y), KIT)
    if t <= HIT:
        lay_ball(T, P, t)
    batter(T, act(ACTS, t), *P['batter'])
    if t > HIT:
        lay_ball(T, P, t)
    return T


PLAN = {
    True: dict(
        horizon=27.0, eye=2.2, stand=13, fence=26, seed=8, ceiling=13, dim=0.35, seats=(16, 19, 22, 25), aisles=lambda y: [(a, a + 1) for a in (near(18 - (y - 13) * 0.3), near(40 + (y - 13) * 0.2), near(58 + (y - 13) * 0.5))],
        sky=[(0, 0.5), (6, 1.75), (12, 3.5), (14, 4.25)], glow=[(5, 6, 10, 2.0), (59, 7, 9, 1.75)], stars=[(17, 2), (30, 5), (41, 1)],
        towers=[(1, 3, 13), (55, 4, 13)], board=(23, 6, 13, 7), batter=(20, 59), bursts=[(16, 6, 6, 'fm_ninth_rose', 27), (45, 7, 7, 'fm_ninth_gold', 32)],
        pitch=[(10, 42, 28, 1), (11, 42, 33, 1), (12, 42, 38, 2), (13, 41, 42, 2), (14, 40, 43, 2)],
        flight=[(15, 40, 36, 2), (16, 39, 28, 2), (17, 39, 20, 2), (18, 39, 14, 2), (19, 40, 9, 2), (20, 41, 6, 2), (21, 42, 4, 2), (22, 43, 3, 2), (23, 44, 3, 2), (24, 45, 5, 2), (25, 46, 8, 2), (26, 47, 12, 2), (27, 48, 17, 2)]),
    False: dict(
        horizon=35.0, eye=1.87, stand=28, fence=34, seed=8, ceiling=28, dim=0.4, seats=(30, 33), aisles=lambda y: [(17, 18), (44, 45)],
        sky=[(0, 0.5), (24, 2.0), (28, 3.5)], glow=[(5, 12, 9, 2.0)], stars=[(3, 3)],
        towers=[(0, 9, 28)], batter=(20, 62), clear=55, bursts=[(62, 11, 7, 'fm_ninth_gold', 31)],
        pitch=[(10, 42, 36, 1), (11, 42, 40, 1), (12, 42, 43, 2), (13, 41, 45, 2), (14, 40, 46, 2)],
        flight=[(15, 46, 39, 2), (16, 51, 33, 2), (17, 56, 27, 2), (18, 58, 21, 2), (19, 59, 16, 2), (20, 60, 12, 2), (21, 60, 9, 2), (22, 61, 7, 2), (23, 61, 7, 2), (24, 61, 10, 2), (25, 61, 15, 2), (26, 61, 22, 2), (27, 61, 30, 2)]),
}
_STILL, _FILM = {}, {}


def film(art):
    if art not in _FILM:
        out = []
        for k in range(FRAMES):
            im = np.zeros((N, N, 3))
            scene(art, (k + FIRST) % FRAMES).lay(im)
            out.append(np.clip(im, 0, 255).round())
        _FILM[art] = np.stack(out)
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ball game')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('fm_ninth_sky', s)) for y, s in PLAN[False]['sky'][:2]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
