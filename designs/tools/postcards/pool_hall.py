"""Pool Hall: the break scatters balls across green felt under a hanging lamp, chalk dust in the light.
Games IV: Game Night, 2027-09-08 18:00.

The picture: a pool table in a dark hall, lit only by its own long hanging lamp. The table is a 7-foot table with a playing surface of
1.98 x 0.99 m (2:1), cushions 5 cm wide, mahogany rails 10 cm wide, six pockets (corner mouths 11.5 cm, sides 13 cm), an apron
and four square legs set symmetrically at the corners. Its lamp is one long green enamel shade, 1.2 m long, hung on two chains
over the table's middle with its rim 95 cm above the bed; it lights the felt and little else, so the hall falls away into a dark
plain wall. The game is 8-ball: fifteen balls racked in a triangle, the apex ball on the foot spot, the 8 in the middle of the
third row and a stripe and a solid in the two back corners; the cue ball is placed behind the head string and broken from the
side of the kitchen (World Pool-Billiard Association, Rules of Play, 8-ball: 3.2 and 3.3; WPA Equipment Specifications: tables,
pockets, balls of 57.15 mm). Balls are plain colours (yellow, blue, red, purple, orange, green, maroon and black) or the same
colours with a white stripe, and carry no numbers.

People: the breaker, a young woman with deep brown skin and her black hair in a bun, in a rust long-sleeved top and jeans, is
down on the shot at the head end: feet apart behind the head rail, her left hand a bridge flat on the felt, her right hand
holding the butt with the forearm hanging under the elbow, the cue under her chin. The racker, a man with light skin and short
greying hair in a chambray shirt and khaki trousers, stands beyond the foot rail holding the wooden triangle.

Scale, two level cameras without perspective, both from the table's long side, centred on its own middle so the table, its legs
and the lamp stay symmetrical: the face looks down 40 degrees at 19 px a metre (the whole table 43 px long, a ball 1 px, people
about 25 px tall), the art comes three times closer and looks down 35 degrees at 56 px a metre over the foot half (a ball 3 px),
where only the racker's forearms and hands reach in. People, the cue, the triangle and the balls are solids in metres lit by the
lamp, so they keep their places in both views; heads are drawn by hand on the face.

The story, 48 frames at 200 ms: the cue ball is struck at frame 37 and runs up the table (a slowed break); it meets the rack at
frame 46 and frame 0 shows the pack bursting, chalk dust from the tip still hanging in the light. The balls roll, bank off the
cushions at equal angles, slow and stop by frame 19 (a small simulation of the break, slowed most where it is fastest; no ball is
pocketed). Then the racker leans in and lays the triangle on the foot spot, the balls are rolled back up to him and settle in it,
each in its own place, the cue ball is rolled back to the breaker's spot, and he lifts the triangle off (frame 31). She takes
two practice strokes and breaks again: the loop closes on the same rack.

Helpers: Tones, colours, whole (as in park_chess.py); a small ray caster (hit_box, hit_ball, hit_rod, trace) with lamp light
and shadows; simulate, schedule and balls_at for the break and the re-rack; BREAKER, RACKER and bodies for the people; HEADS for
the face's heads.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pool-hall'
FRAMES, SPEED = 48, 200
META = {"title": "Pool Hall", "category": "creative",
        "description": "The break: the cue ball meets the rack and the balls scatter across green felt under the one hanging "
                       "lamp, chalk dust in the light. #pool #billiards #pixelart"}
TEXT = ('#FFF4DC', '#EED28C')

pk.register_ramps({
    # the cloth: deep green in the dark, lit green under the lamp
    'gn_pool_felt': pk.make_ramp(['#03100A', '#082416', '#103E24', '#1C6034', '#33844A', '#6EAE68']),
    # mahogany rails, apron and legs
    'gn_pool_wood': pk.make_ramp(['#0A0505', '#1E0C0A', '#3A1810', '#5E2C1A', '#8A4A2A', '#C27E4C']),
    # the hall: a dark warm wall and a dark oak floor
    'gn_pool_wall': pk.make_ramp(['#080A09', '#111512', '#1C211C', '#2A2E27', '#3E3E33', '#5A5646']),
    'gn_pool_floor': pk.make_ramp(['#070506', '#130E0C', '#221812', '#36261A', '#503826', '#76563A']),
    # the lamp: green enamel outside, a brass rim that catches the bulbs' light
    'gn_pool_shade': pk.make_ramp(['#030806', '#0A1610', '#142A1E', '#204232', '#36644C', '#62947A']),
    'gn_pool_brass': pk.make_ramp(['#160E06', '#33240E', '#62461A', '#9C762E', '#D6AE58', '#FFEAB0']),
    # the balls
    'gn_pool_ivory': pk.make_ramp(['#2A2A26', '#5A5850', '#9A968A', '#CFCABA', '#EEEADC', '#FFFFF6']),
    'gn_pool_yellow': pk.make_ramp(['#2A1C02', '#5E4206', '#A07A0A', '#DCB01A', '#F6D640', '#FFF2A0']),
    'gn_pool_blue': pk.make_ramp(['#050A22', '#0C1A4C', '#16307E', '#2850B4', '#4C7ADC', '#94B4F4']),
    'gn_pool_red': pk.make_ramp(['#220406', '#4E0A0E', '#861418', '#BC2426', '#E2483E', '#FF9A84']),
    'gn_pool_purple': pk.make_ramp(['#12061E', '#2A0E42', '#46186C', '#682A98', '#9050C0', '#C496E8']),
    'gn_pool_orange': pk.make_ramp(['#2A0E02', '#5E2204', '#A0400A', '#DC6416', '#F68C3A', '#FFC690']),
    'gn_pool_green': pk.make_ramp(['#021008', '#06261A', '#0C4430', '#166A4C', '#2C9670', '#7ACCAE']),
    'gn_pool_maroon': pk.make_ramp(['#160406', '#30080C', '#521016', '#781C22', '#A03438', '#D27A74']),
    'gn_pool_black': pk.make_ramp(['#030304', '#08080A', '#111114', '#1C1C22', '#34343E', '#70707E']),
    # the cue's maple shaft and the chalk on its tip
    'gn_pool_maple': pk.make_ramp(['#24160A', '#4E3418', '#80602E', '#B0904E', '#D8BE84', '#F6E6C0']),
    'gn_pool_chalk': pk.make_ramp(['#0A1626', '#18304C', '#2A5482', '#4A82B4', '#86B2D8', '#D0E6F4']),
    # the triangle: honey wood
    'gn_pool_honey': pk.make_ramp(['#1C1006', '#3C240C', '#684012', '#986422', '#C8903A', '#F2C47A']),
    # people: two skins, hair, and plain clothes in colours apart from the felt and the wood
    'gn_pool_skin_deep': pk.make_ramp(['#1A0C0A', '#36180F', '#55291A', '#764028', '#985A3A', '#BC7E58']),
    'gn_pool_skin_light': pk.make_ramp(['#3A201A', '#7A4A38', '#B27A5E', '#D8A27E', '#F0C6A2', '#FFE6CE']),
    'gn_pool_hair': pk.make_ramp(['#0C0808', '#1E1414', '#36242A', '#56383A', '#7E5A52', '#A88478']),
    'gn_pool_grey': pk.make_ramp(['#24242A', '#44444A', '#6C6C6E', '#96948E', '#BEBAB0', '#E6E2D6']),
    'gn_pool_rust': pk.make_ramp(['#2A0C0C', '#521814', '#80281C', '#A83E26', '#CC623C', '#EC9466']),
    'gn_pool_denim': pk.make_ramp(['#0E1424', '#1A263E', '#2A3A5A', '#405478', '#607698', '#8C9EBA']),
    'gn_pool_chambray': pk.make_ramp(['#141C2A', '#26364E', '#3E5676', '#5E7EA0', '#88A6C4', '#C0D4E6']),
    'gn_pool_khaki': pk.make_ramp(['#1A160E', '#342C1C', '#54482E', '#786A46', '#A09064', '#CCBE92']),
    'gn_pool_charcoal': pk.make_ramp(['#08080A', '#141418', '#222228', '#34343C', '#4C4C56', '#727280']),
})
FELT, WOOD, WALL, FLOOR, SHADE, BRASS, IVORY, MAPLE, CHALK, HONEY = (
    'gn_pool_' + w for w in ('felt', 'wood', 'wall', 'floor', 'shade', 'brass', 'ivory', 'maple', 'chalk', 'honey'))
SKIN_D, SKIN_L, HAIR, GREY, RUST, DENIM, CHAMBRAY, CHARCOAL = (
    'gn_pool_' + w for w in ('skin_deep', 'skin_light', 'hair', 'grey', 'rust', 'denim', 'chambray', 'charcoal'))
FINE = (FELT, WALL, FLOOR)              # laid in quarter steps; the others in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.floor(np.asarray(step) * per + 0.5) / per


class Tones:
    """A painting kept as ramp and step for each pixel, so that light is laid along each material's own ramp. -1: nothing."""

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
        x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, y0, legend, flip=False):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the table and the hall, in metres: x along the table (head end at -x, foot end at +x), y up, z away from us.

R = 0.028575                            # a ball's radius (57.15 mm across)
DIA = 2 * R
HALF_L, HALF_W = 0.99, 0.495            # the playing surface, cushion nose to cushion nose: 1.98 x 0.99 m
YF = 0.78                               # the bed (the felt's top), in metres above the floor
CUSH, RAIL = 0.05, 0.10                 # cushion and rail widths
OUT_L, OUT_W = HALF_L + CUSH + RAIL, HALF_W + CUSH + RAIL
RAIL_TOP = YF + 0.042
FOOT_SPOT = (HALF_L / 2, 0.0)           # on the long string, at the second diamond from the foot rail
HEAD_STRING = -HALF_L / 2
POCKETS = [(sx * 1.015, sz * 0.52, 0.064) for sx in (-1, 1) for sz in (-1, 1)] + [(0.0, sz * 0.535, 0.066) for sz in (-1, 1)]
WALL_Z = 1.9
LAMP_RIM = YF + 0.95                    # the shade's rim above the floor
LAMP = dict(hx=0.60, hz=0.16, h=0.15, top_x=0.52, top_z=0.07)
BULBS = [(-0.40, LAMP_RIM + 0.05, 0.0), (0.0, LAMP_RIM + 0.05, 0.0), (0.40, LAMP_RIM + 0.05, 0.0)]

# still solids: (x0, x1, y0, y1, z0, z1, part)
CUSH_TOP = YF + 0.036                   # the cushion's nose at about 63% of a ball's height
BOXES = [(-OUT_L, OUT_L, YF - 0.20, YF, -OUT_W, OUT_W, 'body'),                 # the bed and the apron below it
         ] + [(-HALF_L, HALF_L, YF - 0.01, CUSH_TOP, sz * HALF_W, sz * (HALF_W + CUSH), 'cushion') for sz in (-1, 1)] + [
         (sx * HALF_L, sx * (HALF_L + CUSH), YF - 0.01, CUSH_TOP, -HALF_W, HALF_W, 'cushion') for sx in (-1, 1)] + [
         (-OUT_L, OUT_L, YF - 0.20, RAIL_TOP, sz * (HALF_W + CUSH), sz * OUT_W, 'rail') for sz in (-1, 1)] + [
         (sx * (HALF_L + CUSH), sx * OUT_L, YF - 0.20, RAIL_TOP, -OUT_W, OUT_W, 'rail') for sx in (-1, 1)] + [(sx * 0.96 - 0.05, sx * 0.96 + 0.05, 0.0, YF - 0.20, sz * 0.50 - 0.05, sz * 0.50 + 0.05, 'leg')
              for sx in (-1, 1) for sz in (-1, 1)]


def shade_planes():
    """The lamp's shade as planes (normal, offset) bounding a solid: a rim 1.2 x 0.32 m tapering to 1.04 x 0.14 m on top."""
    h, y0 = LAMP['h'], LAMP_RIM
    out = [(np.array([0.0, -1.0, 0.0]), -y0), (np.array([0.0, 1.0, 0.0]), y0 + h)]
    for ax, w0, w1 in ((0, LAMP['hx'], LAMP['top_x']), (2, LAMP['hz'], LAMP['top_z'])):
        for sg in (-1, 1):
            n = np.zeros(3)
            n[ax] = sg * h
            n[1] = w0 - w1
            n /= np.linalg.norm(n)
            q = np.zeros(3)
            q[ax] = sg * w0
            q[1] = y0
            out.append((n, float(n @ q)))
    return out


SHADE_PLANES = shade_planes()
CHAINS = [((sx * 0.36, LAMP_RIM + LAMP['h'], 0.0), (sx * 0.36, 3.2, 0.0)) for sx in (-1, 1)]

VIEW = {False: dict(s=19.0, pitch=40.0, cx=36.0, x0=0.0, r0=44.0),
        True: dict(s=56.0, pitch=35.0, cx=32.0, x0=0.30, r0=44.0)}
for _v in VIEW.values():
    _c, _s = math.cos(math.radians(_v['pitch'])), math.sin(math.radians(_v['pitch']))
    _v.update(cos=_c, sin=_s, fwd=np.array([0.0, -_s, _c]), upv=np.array([0.0, _c, _s]))


def to_panel(art, x, y, z):
    v = VIEW[art]
    return v['cx'] + v['s'] * (x - v['x0']), v['r0'] - v['s'] * (v['cos'] * (y - YF) + v['sin'] * z)


def rays(art, ss=4):
    v = VIEW[art]
    off = (np.arange(ss) + 0.5) / ss
    px = XX[..., None, None] + off[None, None, :, None]
    py = YY[..., None, None] + off[None, None, None, :]
    px, py = np.broadcast_arrays(px, py)
    X = v['x0'] + (px - v['cx']) / v['s']
    U = (v['r0'] - py) / v['s']
    P = np.stack([X, np.full(X.shape, YF), np.zeros(X.shape)], -1) + U[..., None] * v['upv']
    o = P - 8.0 * v['fwd']
    d = np.broadcast_to(v['fwd'], o.shape)
    return o, d


def hit_box(o, d, b):
    lo, hi = np.array([b[0], b[2], b[4]]), np.array([b[1], b[3], b[5]])
    with np.errstate(divide='ignore', invalid='ignore'):
        t0, t1 = (lo - o) / d, (hi - o) / d
    tmin = np.nanmax(np.minimum(t0, t1), axis=-1)
    tmax = np.nanmin(np.maximum(t0, t1), axis=-1)
    ok = (tmax >= tmin) & (tmax > 1e-6)
    t = np.where(ok, np.maximum(tmin, 1e-6), np.inf)
    p = o + d * np.where(np.isfinite(t), t, 0)[..., None]
    n = np.zeros_like(p)
    for a in range(3):
        n[..., a] = np.where(np.abs(p[..., a] - lo[a]) < 1e-6, -1.0, np.where(np.abs(p[..., a] - hi[a]) < 1e-6, 1.0, 0.0))
    return t, n


def hit_convex(o, d, planes):
    """A convex solid bounded by planes n . p <= c."""
    tn = np.full(o.shape[:-1], -np.inf)
    tf = np.full(o.shape[:-1], np.inf)
    nn = np.zeros(o.shape)
    for n, c in planes:
        dn = d @ n
        on = o @ n
        with np.errstate(divide='ignore', invalid='ignore'):
            t = (c - on) / dn
        enter = dn < 0
        better = enter & (t > tn)
        nn = np.where(better[..., None], n, nn)
        tn = np.where(better, t, tn)
        tf = np.where(~enter & (dn > 0), np.minimum(tf, t), tf)
        tf = np.where((dn == 0) & (on > c), -np.inf, tf)
    t = np.where((tn <= tf) & (tn > 1e-6), tn, np.inf)
    return t, nn


def hit_ball(o, d, c, r):
    oc = o - np.asarray(c)
    b = (oc * d).sum(-1)
    cc = (oc * oc).sum(-1) - r * r
    h = b * b - cc
    t = np.where(h >= 0, -b - np.sqrt(np.maximum(h, 0)), np.inf)
    t = np.where(t > 1e-6, t, np.inf)
    p = o + d * np.where(np.isfinite(t), t, 0)[..., None]
    return t, (p - np.asarray(c)) / r


def hit_rod(o, d, a, b, r):
    """A capsule from a to b of radius r: its body as a cylinder, then its two round caps."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    ba = b - a
    oa = o - a
    baba = ba @ ba
    bard = d @ ba
    baoa = oa @ ba
    rdoa = (d * oa).sum(-1)
    oaoa = (oa * oa).sum(-1)
    A = baba - bard * bard
    B = baba * rdoa - baoa * bard
    C = baba * oaoa - baoa * baoa - r * r * baba
    h = B * B - A * C
    with np.errstate(divide='ignore', invalid='ignore'):
        t = np.where((h >= 0) & (A > 1e-12), (-B - np.sqrt(np.maximum(h, 0))) / A, np.inf)
    y = baoa + t * bard
    body = np.isfinite(t) & (y > 0) & (y < baba)
    oc = np.where((y <= 0)[..., None], oa, o - b)
    bb = (d * oc).sum(-1)
    cc = (oc * oc).sum(-1) - r * r
    hh = bb * bb - cc
    tc = np.where(hh > 0, -bb - np.sqrt(np.maximum(hh, 0)), np.inf)
    t = np.where(body, t, np.where(h >= 0, tc, np.inf))
    t = np.where(t > 1e-6, t, np.inf)
    p = o + d * np.where(np.isfinite(t), t, 0)[..., None]
    q = np.clip(((p - a) @ ba) / baba, 0, 1)
    n = (p - (a + q[..., None] * ba)) / r
    return t, n


# ---- the break: a small simulation in the bed's plane. Equal balls, collisions with restitution 0.93, cushions that keep the
# angle and take 30% of the speed, and the cloth slowing every ball evenly until it stops.

H_ROW = DIA * math.sqrt(3) / 2
RACK = [[1], [9, 2], [10, 8, 3], [11, 4, 12, 5], [6, 13, 7, 14, 15]]   # 8 in the middle of the third row, a solid and a stripe behind
CUE_SPOT = (-0.53, -0.25)               # behind the head string, toward the near side rail
SIM = dict(seed=6, v0=8.0, a=0.7, ec=0.7, eb=0.93)


def rack_places(seed):
    rnd = np.random.RandomState(seed)
    P = np.zeros((16, 2))
    for r, row in enumerate(RACK):
        for i, b in enumerate(row):
            P[b] = (FOOT_SPOT[0] + r * (H_ROW + 0.0002), (i - r / 2) * (DIA + 0.0002))
    P[1:] += rnd.normal(0, 0.0004, (15, 2))
    P[1] = FOOT_SPOT
    P[0] = CUE_SPOT
    return P, rnd


def simulate():
    """Ball places every 4 ms from the strike to rest, the time of first contact, and whether any ball reached a pocket."""
    P, rnd = rack_places(SIM['seed'])
    V = np.zeros((16, 2))
    u = P[1] - P[0]
    u /= np.linalg.norm(u)
    ang = rnd.normal(0, 0.004)
    c, s = math.cos(ang), math.sin(ang)
    V[0] = np.array([c * u[0] - s * u[1], s * u[0] + c * u[1]]) * SIM['v0']
    XB, ZB = HALF_L - R, HALF_W - R
    dt, t, tc = 0.0004, 0.0, None
    out, ts, potted = [P.copy()], [0.0], set()
    while t < 9.0:
        dd = P[:, None, :] - P[None, :, :]
        dist = np.linalg.norm(dd, axis=-1) + np.eye(16)
        for i, j in zip(*np.nonzero(np.triu(dist < DIA, 1))):
            n = (P[i] - P[j]) / dist[i, j]
            rv = np.dot(V[i] - V[j], n)
            if rv < 0:
                tc = t if tc is None else tc
                J = -(1 + SIM['eb']) / 2 * rv
                V[i] += J * n
                V[j] -= J * n
            ov = DIA - dist[i, j]
            P[i] += n * ov / 2
            P[j] -= n * ov / 2
        for k in range(16):
            hit = False
            if abs(P[k, 0]) > XB and P[k, 0] * V[k, 0] > 0:
                P[k, 0] = np.sign(P[k, 0]) * (2 * XB - abs(P[k, 0]))
                V[k, 0] *= -1
                hit = True
            if abs(P[k, 1]) > ZB and P[k, 1] * V[k, 1] > 0:
                P[k, 1] = np.sign(P[k, 1]) * (2 * ZB - abs(P[k, 1]))
                V[k, 1] *= -1
                hit = True
            if hit:
                V[k] *= SIM['ec']
            x, z = abs(P[k, 0]), abs(P[k, 1])
            if math.hypot(x - HALF_L, z - HALF_W) < 0.075 or (x < 0.055 and z > ZB - 0.004):
                potted.add(k)
        sp = np.linalg.norm(V, axis=1)
        V -= V / np.maximum(sp, 1e-9)[:, None] * np.minimum(sp, SIM['a'] * dt)[:, None]
        P += V * dt
        t += dt
        if t - ts[-1] >= 0.004 - 1e-9:
            out.append(P.copy())
            ts.append(t)
        if tc is not None and sp.max() < 1e-4:
            break
    return np.array(ts), np.array(out), tc, potted


TS, PATH, T_CONTACT, POTTED = simulate()
T_END = TS[-1]
assert not POTTED, POTTED


def sim_at(t):
    i = int(np.clip(np.searchsorted(TS, t), 1, len(TS) - 1))
    f = np.clip((t - TS[i - 1]) / (TS[i] - TS[i - 1]), 0, 1)
    return PATH[i - 1] * (1 - f) + PATH[i] * f


F_STRIKE, F_CONTACT, F_REST = 37, 46, 19        # the cue meets the cue ball, the cue ball meets the rack, all at rest
F_TRI_DOWN, F_LIFT = 21, 31                     # the triangle on the felt, and lifted off
SCATTER = (F_REST - F_CONTACT) % FRAMES         # 21 frames of scatter


def sim_time(k):
    """The simulation's time shown at frame k, or None when the balls are not following it (the re-rack and the wait)."""
    if F_STRIKE <= k <= F_CONTACT:
        return T_CONTACT * (k - F_STRIKE) / (F_CONTACT - F_STRIKE)
    j = (k - F_CONTACT) % FRAMES
    if j <= SCATTER:
        return T_CONTACT + (T_END - T_CONTACT) * (j / SCATTER) ** 1.9
    return None


START = PATH[0]
REST = PATH[-1]


def gather_plan():
    """Each ball's (start frame, end frame) for its roll back to its own place in the rack: the back row arrives first, the apex
    last, every ball at most 0.13 m a frame; the cue ball goes back to the breaker's spot."""
    plan = {}
    depth = {b: r for r, row in enumerate(RACK) for b in row}
    for b in range(16):
        dist = float(np.linalg.norm(START[b] - REST[b]))
        n = max(3, int(math.ceil(dist / 0.065)))          # an eased roll covers twice its mean step at the start
        end = (F_TRI_DOWN + 6 + (4 - depth[b])) if b else F_TRI_DOWN + 7
        plan[b] = (max(F_REST + 1, end - n), end)
    return plan


PLAN = gather_plan()


def ball_at(b, k):
    """One ball's place on the bed at frame k."""
    t = sim_time(k)
    if t is not None:
        return sim_at(t)[b]
    s, e = PLAN[b]
    if k >= e:
        return START[b]
    if k <= s:
        return REST[b]
    f = (k - s) / (e - s)
    f = 1 - (1 - f) ** 2                                   # rolled, slowing as it arrives
    return REST[b] * (1 - f) + START[b] * f


def balls_at(k):
    """Every ball's place on the bed at frame k. While the object balls roll, each one moves every second frame, half of them on
    even frames and half on odd, so that no pixel is passed by a ball's lit top and dark foot on neighbouring frames."""
    P = np.zeros((16, 2))
    for b in range(16):
        held = b > 0 or not (F_STRIKE <= k <= F_CONTACT)
        P[b] = ball_at(b, (k - ((k + b) % 2)) % FRAMES if held else k)
    return P


BALL_RAMP = {0: IVORY, 8: 'gn_pool_black'}
for _b, _c in zip(range(1, 8), ('yellow', 'blue', 'red', 'purple', 'orange', 'green', 'maroon')):
    BALL_RAMP[_b] = BALL_RAMP[_b + 8] = 'gn_pool_' + _c
_rs = np.random.RandomState(5)
STRIPE_AXIS = {b: np.array([math.cos(a), math.sin(a) * 0.5, math.sin(a) * 0.86]) for b, a in
               zip(range(9, 16), _rs.uniform(-0.5, 0.5, 7))}
STRIPE_AXIS[11] = np.array([0.55, 0.45, 0.70])     # its band seen square-on at rest made a small white plus

# ---- the cue: the breaker's line from the cue ball to the apex ball, the cue raised 5 degrees

U2 = np.array(FOOT_SPOT) - np.array(CUE_SPOT)
U2 /= np.linalg.norm(U2)
RV2 = np.array([-U2[1], U2[0]])          # the breaker's right, toward the far side
ELEV = math.radians(5.0)
CUE_LEN = 1.47
TIP_Y = YF + R - 0.008


def stroke(k):
    """How far the cue's tip is past the cue ball's spot along the line, in metres (negative: behind it)."""
    table = {32: -0.13, 33: -0.06, 34: -0.15, 35: -0.07, 36: -0.19, 37: -0.026, 38: 0.06, 39: 0.13}
    if k in table:
        return table[k]
    if 40 <= k or k <= 2:
        return 0.13                       # she stays down through the follow-through, watching
    return {3: 0.06, 4: -0.02}.get(k, -0.05)


def cue_at(k):
    """The tip, the grip and the butt of the cue at frame k, in metres."""
    d = stroke(k)
    tip = np.array([CUE_SPOT[0] + U2[0] * d, TIP_Y, CUE_SPOT[1] + U2[1] * d])
    back = np.array([-U2[0] * math.cos(ELEV), math.sin(ELEV), -U2[1] * math.cos(ELEV)])
    return tip, tip + back * 0.95, tip + back * CUE_LEN


def P_(d, lat, y):
    """A point measured from the cue ball's spot: d metres back along the cue's line, lat to the breaker's right, y high."""
    return np.array([CUE_SPOT[0] - U2[0] * d + RV2[0] * lat, y, CUE_SPOT[1] - U2[1] * d + RV2[1] * lat])


# ---- people as rods in metres: (from, to, radius, part). Parts: skin, hair, top, legs, shoes.

def breaker(k):
    _, grip, _ = cue_at(k)
    J = dict(bridge=P_(0.22, -0.02, YF + 0.025), lel=P_(0.40, -0.14, YF + 0.13), lsh=P_(0.57, -0.28, YF + 0.27),
             rsh=P_(0.62, 0.02, YF + 0.30), rel=P_(0.90, 0.05, YF + 0.37), neck=P_(0.58, -0.13, YF + 0.30),
             head=P_(0.47, -0.04, YF + 0.31), hip=P_(1.05, -0.14, YF + 0.15), lhip=P_(1.00, -0.26, YF + 0.14),
             rhip=P_(1.10, -0.02, YF + 0.14), lknee=P_(0.88, -0.40, 0.48), lfoot=P_(0.80, -0.47, 0.05),
             rknee=P_(1.22, -0.04, 0.48), rfoot=P_(1.32, -0.04, 0.05), grip=grip)
    rods = [(J['lhip'], J['lknee'], 0.075, 'legs'), (J['lknee'], J['lfoot'], 0.058, 'legs'),
            (J['rhip'], J['rknee'], 0.075, 'legs'), (J['rknee'], J['rfoot'], 0.058, 'legs'),
            (J['lfoot'] + [0, -0.02, 0], J['lfoot'] + np.r_[U2[0] * 0.12, -0.02, U2[1] * 0.12], 0.04, 'shoes'),
            (J['rfoot'] + [0, -0.02, 0], J['rfoot'] + np.r_[U2[0] * 0.12, -0.02, U2[1] * 0.12], 0.04, 'shoes'),
            (J['lhip'], J['rhip'], 0.10, 'legs'),
            (J['neck'], J['hip'], 0.13, 'top'), (J['lsh'], J['rsh'], 0.07, 'top'),
            (J['lsh'], J['lel'], 0.045, 'top'), (J['lel'], J['bridge'] + [0, 0.01, 0], 0.040, 'top'),
            (J['rsh'], J['rel'], 0.048, 'top'), (J['rel'], J['grip'] + [0, 0.04, 0], 0.042, 'top'),
            (J['neck'], J['head'], 0.05, 'skin')]
    balls = [(J['head'], 0.105, 'hair'), (J['bridge'], 0.040, 'skin'), (J['grip'], 0.040, 'skin')]
    return J, rods, balls


TRI_OFF = 2 * (R + 0.013)                # the bars' centre line, set out from the balls' centres
TRI = [np.array([FOOT_SPOT[0] - TRI_OFF, 0.0]),
       np.array([FOOT_SPOT[0] + 4 * H_ROW + TRI_OFF / 2, -(2 * DIA + TRI_OFF * math.sqrt(3) / 2)]),
       np.array([FOOT_SPOT[0] + 4 * H_ROW + TRI_OFF / 2, 2 * DIA + TRI_OFF * math.sqrt(3) / 2])]
BACK_X = TRI[1][0]

RACKER = {
    # standing beyond the foot rail, holding the triangle by its back bar at his waist; he faces the table (-x), his right toward us
    'stand': dict(lfoot=(1.40, 0.05, 0.03), rfoot=(1.36, 0.05, -0.23), lknee=(1.38, 0.50, 0.03), rknee=(1.35, 0.50, -0.21),
                  lhip=(1.37, 0.95, 0.03), rhip=(1.36, 0.95, -0.19), hip=(1.37, 0.96, -0.08), neck=(1.37, 1.47, -0.08),
                  head=(1.35, 1.60, -0.08), lsh=(1.37, 1.42, 0.12), rsh=(1.37, 1.42, -0.28), lel=(1.30, 1.15, 0.15),
                  rel=(1.30, 1.15, -0.31), lhand=(1.17, 1.00, 0.08), rhand=(1.17, 1.00, -0.12)),
    # leaning over the foot rail with both hands on the triangle's back bar
    'lean': dict(lfoot=(1.40, 0.05, 0.03), rfoot=(1.36, 0.05, -0.23), lknee=(1.38, 0.50, 0.03), rknee=(1.35, 0.50, -0.21),
                 lhip=(1.41, 0.93, 0.03), rhip=(1.40, 0.93, -0.19), hip=(1.41, 0.94, -0.08), neck=(1.13, 1.27, -0.08),
                 head=(1.03, 1.35, -0.08), lsh=(1.12, 1.22, 0.12), rsh=(1.11, 1.21, -0.28), lel=(0.93, 0.99, 0.18),
                 rel=(0.92, 0.98, -0.27), lhand=(BACK_X + 0.012, YF + 0.05, 0.08), rhand=(BACK_X + 0.012, YF + 0.05, -0.12)),
}
TRI_HELD = np.array([1.17 - (BACK_X + 0.012), 1.00 - (YF + 0.05), 0.0])     # the triangle's offset from the felt to his waist


def racker_mix(k):
    """How far the racker is into the lean, and how high the triangle is lifted off the felt (metres)."""
    # each change is held a frame, so no pixel he passes changes on two neighbouring frames
    lean = {F_TRI_DOWN - 3: 0.3, F_TRI_DOWN - 2: 0.3, F_TRI_DOWN - 1: 0.7, F_LIFT + 1: 0.65, F_LIFT + 2: 0.65, F_LIFT + 3: 0.3,
            F_LIFT + 4: 0.3}.get(k, 1.0 if F_TRI_DOWN <= k <= F_LIFT else 0.0)
    lift = {F_LIFT: 0.05}.get(k, 0.0)
    return lean, lift


def racker(k):
    lean, lift = racker_mix(k)
    a, b = RACKER['stand'], RACKER['lean']
    J = {n: np.array(a[n]) * (1 - lean) + np.array(b[n]) * lean for n in a}
    for n in ('lhand', 'rhand'):
        J[n] = J[n] + [0, lift, 0]
    # the triangle hangs from his hands by its back bar while he waits, and turns down flat onto the felt as he leans in
    off = TRI_HELD * (1 - lean) + np.array([0, lift, 0])
    th = math.radians(90.0 * (1 - lean))
    tri = [np.array([BACK_X + (q[0] - BACK_X) * math.cos(th), YF + 0.016 + (q[0] - BACK_X) * math.sin(th), q[1]]) + off
           for q in TRI]
    rods = [(J['lhip'], J['lknee'], 0.08, 'legs'), (J['lknee'], J['lfoot'], 0.06, 'legs'),
            (J['rhip'], J['rknee'], 0.08, 'legs'), (J['rknee'], J['rfoot'], 0.06, 'legs'),
            (J['lfoot'] + [0, -0.02, 0], J['lfoot'] + [-0.12, -0.02, 0], 0.04, 'shoes'),
            (J['rfoot'] + [0, -0.02, 0], J['rfoot'] + [-0.12, -0.02, 0], 0.04, 'shoes'),
            (J['lhip'], J['rhip'], 0.11, 'legs'), (J['neck'], J['hip'], 0.14, 'top'), (J['lsh'], J['rsh'], 0.075, 'top'),
            (J['lsh'], J['lel'], 0.048, 'top'), (J['lel'], J['lhand'] + (J['lel'] - J['lhand']) * 0.25, 0.044, 'top'),
            (J['rsh'], J['rel'], 0.048, 'top'), (J['rel'], J['rhand'] + (J['rel'] - J['rhand']) * 0.25, 0.044, 'top'),
            (J['neck'], J['head'], 0.05, 'skin')]
    for h, e in (('lhand', 'lel'), ('rhand', 'rel')):
        w = (J[e] - J[h]) / np.linalg.norm(J[e] - J[h])
        rods.append((J[h] + w * 0.07, J[h] - w * 0.01, 0.034, 'skin'))
        # the thumb, along the bar toward the other hand
        side = 1.0 if h == 'rhand' else -1.0
        rods.append((J[h] + w * 0.045 + [0, 0.012, side * 0.02], J[h] + [-0.02, 0.016, side * 0.05], 0.012, 'skin'))
    balls = [(J['head'], 0.105, 'hair')]
    bars = [(tri[i], tri[(i + 1) % 3], 0.013, 'tri') for i in range(3)]
    return J, rods + bars, balls


PEOPLE = {
    # who: skin ramp, hair (ramp, step), top ramp, legs ramp, shoes ramp
    'breaker': (SKIN_D, (HAIR, 0.6), RUST, DENIM, CHARCOAL),
    'racker': (SKIN_L, (GREY, 3.4), CHAMBRAY, 'gn_pool_khaki', HAIR),
}


# ---- light: three bulbs in the shade; it lets light out only below its rim, and the table's slab shades the floor

def light(p, n, art):
    """The lamp's light at points p with normals n, without the moving things' shadows (see shadows)."""
    E = np.zeros(p.shape[:-1])
    for bx, by, bz in BULBS:
        L = np.array([bx, by, bz]) - p
        dist = np.linalg.norm(L, axis=-1)
        Lh = L / dist[..., None]
        dy = np.maximum(L[..., 1], 1e-3)
        # where the ray to the bulb crosses the rim's plane, it must be inside the opening
        k = 0.05 / dy
        ox, oz = bx - L[..., 0] * k, bz - L[..., 2] * k
        inside = np.clip((LAMP['hx'] - np.abs(ox)) / 0.10, 0, 1) * np.clip((LAMP['hz'] + 0.02 - np.abs(oz)) / 0.10, 0, 1)
        inside = inside * inside * (3 - 2 * inside)
        inside = inside * (L[..., 1] > 0.051)
        lam = np.clip((n * Lh).sum(-1), 0, 1)
        E += lam * inside / np.maximum(dist, 0.3) ** 2
    return E


def blocked(p, art, solids):
    """How much of the lamp's three bulbs each point sees past the moving solids and the table: 1 all, 0 none."""
    vis = np.zeros(p.shape[:-1])
    for b in BULBS:
        L = np.array(b) - p
        dist = np.linalg.norm(L, axis=-1)
        d = L / dist[..., None]
        o = p + d * 2e-3
        t_hit = np.full(dist.shape, np.inf)
        for kind, a, bb, r in solids:
            if kind == 'ball':
                t, _ = hit_ball(o, d, a, r)
            else:
                t, _ = hit_rod(o, d, a, bb, r)
            t_hit = np.minimum(t_hit, t)
        vis += (t_hit >= dist - 0.01)
    return vis / len(BULBS)


E0 = light(np.array([[0.0, YF, 0.0]]), np.array([[0.0, 1.0, 0.0]]), False)[0]

# ---- the still parts, traced once per version: (t, normal, part) for 4 x 4 rays a pixel

STATIC = {}


def pocket_at(p):
    on = np.zeros(p.shape[:-1], bool)
    for px, pz, pr in POCKETS:
        on |= np.hypot(p[..., 0] - px, p[..., 2] - pz) < pr
    return on


def static(art):
    if art in STATIC:
        return STATIC[art]
    o, d = rays(art)
    best = np.full(o.shape[:-1], np.inf)
    nrm = np.zeros(o.shape)
    part = np.full(o.shape[:-1], 'wall', dtype=object)
    cands = []
    with np.errstate(divide='ignore', invalid='ignore'):
        tf = np.where(d[..., 1] < 0, -o[..., 1] / d[..., 1], np.inf)
        tw = np.where(d[..., 2] > 0, (WALL_Z - o[..., 2]) / d[..., 2], np.inf)
    cands.append((tf, np.broadcast_to([0.0, 1.0, 0.0], o.shape), 'floor'))
    cands.append((tw, np.broadcast_to([0.0, 0.0, -1.0], o.shape), 'wall'))
    for b in BOXES:
        t, n = hit_box(o, d, tuple(sorted(b[0:2])) + tuple(sorted(b[2:4])) + tuple(sorted(b[4:6])))
        cands.append((t, n, b[6]))
    t, n = hit_convex(o, d, SHADE_PLANES)
    cands.append((t, n, 'shade'))
    for a, b in CHAINS:
        t, n = hit_rod(o, d, a, b, 0.007)
        cands.append((t, n, 'chain'))
    for t, n, name in cands:
        better = t < best
        best = np.where(better, t, best)
        nrm = np.where(better[..., None], n, nrm)
        part = np.where(better, name, part)
    p = o + d * np.where(np.isfinite(best), best, 0)[..., None]
    # the slab's top: bed, cushions and rails, with the pockets cut through them
    up = nrm[..., 1] > 0.5
    ax, az = np.abs(p[..., 0]), np.abs(p[..., 2])
    inner = ((part == 'cushion') & ~up & (np.maximum(ax - HALF_L, az - HALF_W) < 0.01))
    part = np.where((part == 'body') & up, 'felt', np.where(inner, 'nose', part))
    part = np.where((part == 'rail') & ~up, 'apron', np.where(part == 'body', 'apron', part))
    part = np.where(np.isin(part, ['felt', 'cushion', 'nose', 'rail']) & pocket_at(p), 'pocket', part)
    rim = (part == 'shade') & (p[..., 1] < LAMP_RIM + 0.03) & (nrm[..., 2] < -0.3)
    part = np.where(rim, 'rim', np.where((part == 'shade') & (nrm[..., 1] > 0.9), 'shade_top', part))
    E = light(p, nrm, art)
    # the table's slab shades what lies under it and the floor round its foot
    under = (part == 'floor') | (part == 'leg') | (part == 'wall')
    if under.any():
        vis = np.zeros(E.shape)
        for b in BULBS:
            L = np.array(b) - p
            dd = L / np.linalg.norm(L, axis=-1)[..., None]
            t, _ = hit_box(p + dd * 1e-3, dd, (-OUT_L, OUT_L, YF - 0.20, RAIL_TOP, -OUT_W, OUT_W))
            vis += ~np.isfinite(t)
        E = np.where(under, E * vis / len(BULBS), E)
    # the hall darkens upward and toward its ends, away from the lamp
    adj = np.where(part == 'wall', -1.6 * np.clip((p[..., 1] - 1.1) / 1.1, 0, 1) - 0.8 * np.clip((np.abs(p[..., 0]) - 1.0) / 1.6, 0, 1),
                   np.where(part == 'floor', -1.2 * np.clip((np.abs(p[..., 0]) - 1.2) / 1.2, 0, 1), 0.0))
    if art:
        adj = adj - 1.8 * (part == 'wall')      # closer in, the hall behind the lamp falls darker still
    STATIC[art] = (o, d, best, nrm, part, p, E, adj)
    return STATIC[art]


# each part's tone: (ramp, step in the dark, step the full light adds, vote weight)
TONE = {'floor': (FLOOR, 3.2, 5.0, 1), 'wall': (WALL, 6.6, 6.0, 1), 'felt': (FELT, 1.8, 6.6, 1), 'cushion': (FELT, 1.1, 6.6, 1),
        'nose': (FELT, 0.9, 1.6, 1),
        'rail': (WOOD, 1.4, 5.4, 1), 'apron': (WOOD, 1.0, 2.6, 1), 'leg': (WOOD, 1.0, 2.4, 1), 'pocket': (WALL, 0.2, 0.0, 2),
        'shade': (SHADE, 3.2, 0.0, 2), 'shade_top': (SHADE, 1.8, 0.0, 2), 'rim': (BRASS, 8.0, 0.0, 2), 'chain': (WALL, 3.4, 0.0, 9),
        'cue': (MAPLE, 2.6, 6.0, 9), 'butt': (WOOD, 1.2, 5.2, 9), 'ctip': (CHALK, 2.2, 3.0, 9), 'tri': (HONEY, 2.4, 6.4, 5)}


def frame_solids(k):
    """The moving solids at frame k: ('ball', centre, None, r, part) or ('rod', a, b, r, part), with each part's tone."""
    sol = []
    P = balls_at(k)
    for b in range(16):
        sol.append(('ball', np.array([P[b, 0], YF + R, P[b, 1]]), None, R, ('ball', b)))
    tip, grip, butt = cue_at(k)
    back = (butt - tip) / CUE_LEN
    sol.append(('rod', tip + back * 0.004, tip + back * 0.012, 0.0065, 'ctip'))
    sol.append(('rod', tip + back * 0.012, tip + back * 0.80, 0.0068, 'cue'))
    sol.append(('rod', tip + back * 0.80, butt, 0.0125, 'butt'))
    for who, fn in (('breaker', breaker), ('racker', racker)):
        _, rods, bls = fn(k)
        for a, b, r, part in rods:
            sol.append(('rod', a, b, r, part if part == 'tri' else (who, part)))
        for c, r, part in bls:
            sol.append(('ball', c, None, r, (who, part)))
    return sol


def tone_of(part, n, p, step_light, spec):
    """(ramp, step) arrays for one moving part's samples."""
    if isinstance(part, tuple) and part[0] == 'ball':
        b = part[1]
        ramp = BALL_RAMP[b]
        st = 3.0 + 5.4 * step_light + 2.0 * spec
        if b == 8:
            st = 2.2 + 4.0 * step_light + 3.4 * spec
        if b >= 9:
            band = np.abs(n @ STRIPE_AXIS[b]) < 0.42
            return ramp, st, band
        return ramp, st, None
    if isinstance(part, tuple):
        who, kind = part
        skin, (hr, hs), top, legs, shoes = PEOPLE[who]
        ramp = {'skin': skin, 'hair': hr, 'top': top, 'legs': legs, 'shoes': shoes}[kind]
        base = {'skin': 2.6, 'hair': hs, 'top': 1.8, 'legs': 1.2, 'shoes': 0.6}[kind]
        gain = {'skin': 4.6, 'hair': 3.0, 'top': 5.6, 'legs': 4.0, 'shoes': 2.0}[kind]
        return ramp, base + gain * step_light, None
    ramp, base, gain, _ = TONE[part]
    return ramp, base + gain * step_light, None


def lightness_curve(E):
    return np.clip(E / E0, 0, 1.6) ** 0.6


def picture_tones(art, k):
    """The frame as Tones: the still parts, then the moving solids traced over them, each pixel the part covering most of it."""
    o, d, best0, nrm0, part0, p0, E0s, adj0 = static(art)
    sol = frame_solids(k)
    # nearest moving solid per ray
    best = np.full(best0.shape, np.inf)
    nrm = np.zeros(nrm0.shape)
    who = np.full(best0.shape, -1)
    for i, (kind, a, b, r, part) in enumerate(sol):
        if kind == 'ball':
            t, n = hit_ball(o, d, a, r)
        else:
            t, n = hit_rod(o, d, a, b, r)
        better = t < best
        best = np.where(better, t, best)
        nrm = np.where(better[..., None], n, nrm)
        who = np.where(better, i, who)
    front = best < best0
    p = np.where(front[..., None], o + d * np.where(np.isfinite(best), best, 0)[..., None], p0)
    n = np.where(front[..., None], nrm, nrm0)
    E = np.where(front, light(p, n, art), E0s)
    # the moving things' shadows on everything lit
    lit = E > 1e-4
    casters = [(kind, a, b, r) for kind, a, b, r, part in sol]
    vis = np.ones(E.shape)
    if lit.any():
        vis[lit] = blocked(p[lit], art, casters)
    lv = lightness_curve(E * (0.45 + 0.55 * vis))
    view = -VIEW[art]['fwd']
    # per sample: ramp index and step
    ramp_s = np.full(best0.shape, '', dtype=object)
    step_s = np.zeros(best0.shape)
    w_s = np.ones(best0.shape)
    g_s = np.full(best0.shape, '', dtype=object)
    for name, (ramp, base, gain, w) in TONE.items():
        on = ~front & (part0 == name)
        if on.any():
            ramp_s[on] = ramp
            step_s[on] = base + gain * lv[on] + adj0[on]
            w_s[on] = w
            g_s[on] = name
    for i, (kind, a, b, r, part) in enumerate(sol):
        on = front & (who == i)
        if not on.any():
            continue
        spec = np.zeros(on.sum())
        if kind == 'ball' and isinstance(part, tuple) and part[0] == 'ball':
            for bx, by, bz in BULBS:
                Lh = np.array([bx, by, bz]) - p[on]
                Lh /= np.linalg.norm(Lh, axis=-1)[..., None]
                hh = Lh + view
                hh /= np.linalg.norm(hh, axis=-1)[..., None]
                spec = np.maximum(spec, np.clip((n[on] * hh).sum(-1), 0, 1) ** 30)
        ramp, st, band = tone_of(part, n[on], p[on], lv[on], spec)
        rs = np.full(on.sum(), ramp, dtype=object)
        if band is not None:
            rs[band] = IVORY
        ramp_s[on] = rs
        step_s[on] = st
        if isinstance(part, tuple) and part[0] == 'ball':
            w_s[on], g_s[on] = 5.0, 'ball%d' % part[1]
        elif part == 'tri':
            w_s[on], g_s[on] = TONE['tri'][3], 'tri'
        elif isinstance(part, tuple):
            w_s[on], g_s[on] = (2.5 if part[1] == 'skin' else 1.6), part[0] + part[1]
        else:
            w_s[on], g_s[on] = TONE[part][3], part
    # each pixel: the group with the most weight, then within it the ramp most of its samples show, at their mean step
    T = Tones()
    fr = g_s.reshape(N, N, -1)
    fw = w_s.reshape(N, N, -1)
    fs = step_s.reshape(N, N, -1)
    fm = ramp_s.reshape(N, N, -1)
    for y in range(N):
        for x in range(N):
            g, w, s, m = fr[y, x], fw[y, x], fs[y, x], fm[y, x]
            tot = {}
            for gi, wi in zip(g, w):
                tot[gi] = tot.get(gi, 0.0) + wi
            win = max(sorted(tot), key=lambda q: tot[q])
            sel = g == win
            ms = m[sel]
            cnt = {}
            for q in ms:
                cnt[q] = cnt.get(q, 0) + 1
            ramp = max(sorted(cnt), key=lambda q: cnt[q])
            T.step[y, x] = float(np.clip(s[sel][ms == ramp].mean(), 0, 10))
            T.name[y, x] = T.index(ramp)
    return T


# ---- heads on the face, drawn by hand at about 5 px: h hair, b bun, S lit skin, s skin, d skin in shade, r ear, e eye

HEADS = {
    'breaker': ['.hhh.',
                'bhhSS',
                'bhreS',
                '.hdSS',
                '..dd.'],
    'racker': ['.hhh.',
               'hhhSS',
               'hhreS',
               '.hdSS',
               '..dd.'],
}


def face_heads(T, k):
    for who, fn, flip in (('breaker', breaker, False), ('racker', racker, True)):
        J = fn(k)[0]
        skin, (hr, hs), *_ = PEOPLE[who]
        dark = skin == SKIN_D
        ink = dict(h=(hr, hs), b=(hr, hs - 0.4), S=(skin, 6.4 if dark else 6.0), s=(skin, 5.0 if dark else 4.6),
                   d=(skin, 3.8 if dark else 3.4), r=(skin, 4.2 if dark else 3.8), e=(HAIR, 0.0))
        x, y = to_panel(False, *J['head'])
        T.sprite(HEADS[who], int(math.floor(x - 2.0)), int(math.floor(y - 2.5)), ink, flip=flip)


# ---- chalk: a puff from the tip at the strike that drifts up and fades in the lamp's light

def chalk(T, art, k):
    age = (k - F_STRIKE) % FRAMES
    if age > 13:
        return
    tip, _, _ = cue_at(F_STRIKE)
    x, y = to_panel(art, *(tip + [0.0, 0.03 + 0.012 * age, 0.0]))
    strength = (1.0 - age / 14.0) * 1.6
    for dx, dy, w in ((0, 0, 1.0), (1, 0, 0.6), (0, -1, 0.6), (1, -1, 0.35), (-1, 0, 0.3)):
        xx, yy = int(math.floor(x + dx + 0.5 * (age > 4))), int(math.floor(y + dy))
        if 0 <= xx < N and 0 <= yy < N and T.step[yy, xx] >= 0 and not (not art and 10 <= xx <= 54 and yy <= 28):
            T.step[yy, xx] = min(10, T.step[yy, xx] + strength * w)


MOTES = [(0.05, 0.40, -0.05, 0), (0.32, 0.62, 0.05, 5), (0.55, 0.30, -0.10, 9), (0.78, 0.52, 0.02, 13), (0.18, 0.75, 0.08, 18),
         (0.44, 0.48, -0.02, 22)]


def motes(T, art, k):
    """Chalk dust hanging in the lamp's light over the bed, drifting down a pixel every three frames; only in the art."""
    if not art:
        return
    for x0, h0, z0, ph in MOTES:
        q = ((k // 3) + ph) % 16
        x, y = to_panel(True, x0 + 0.01 * q, YF + h0 - 0.022 * q, z0)
        xx, yy = int(math.floor(x)), int(math.floor(y))
        fade = min(1.0, q / 3.0, (15 - q) / 3.0)
        if 0 <= xx < N and 0 <= yy < N and fade > 0:
            T.step[yy, xx] = min(10, T.step[yy, xx] + 1.1 * fade)


def picture(art, k=0):
    T = picture_tones(art, k)
    if not art:
        face_heads(T, k)
    chalk(T, art, k)
    motes(T, art, k)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def paint_version(v):
    frames = []
    for k in range(FRAMES):
        im = picture(v.art, k)
        frames.append({(x, y): hexc(tuple(int(c + 0.5) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'game')


def ground():
    """The face's ground behind the clock and date as stops of (row, colour), for the check of the text."""
    im = picture(False)
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 31]))) for y in range(4, 26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'hall': ground()})
    pk.finish(problems, code)
