"""bourbon-barrels: Barrel House, in the Kentucky series.

The picture. A dim barrel house of dark timber. Big oak barrels lie on their sides in a timber rack, two and three high, and run
away down the aisle. From a small louvred window high on the left one shaft of gold sun slants across the aisle and lights a
single barrel: its blank head, the bulge of its side, its hoops and its bung. A grey tabby lies curled up asleep on top. Another
barrel stands on its end in the half dark on the left.

The story, once a loop (48 frames at 200 ms). Frame 0: the cat sleeps, its side rising and falling one row, and dust drifts in
the light. Its ear flicks; it lifts its head, looks at a mote that comes by, yawns, looks again and curls up. Meanwhile the
shaft grows a step warmer, and cools again.

The face. The same house from a little further back, the rack two high and the window lower, so that the clock and the date sit
on a plain timber wall and the light begins below them. Nothing at x 10-54 above row 28 changes.

How it is drawn. The house is a small model in metres, seen through one camera, six rays a pixel each way; each pixel is given
whole to the thing and the part that cover most of it, in one tone rounded to a whole ramp step, so that edges stay crisp. Light is
added as steps: the sun where the shaft lands, the shaft itself in the air. The cat is drawn by hand.

Helpers to copy: barrel_hit (a barrel with a true bulge, lying or standing), survey, light and pixels (the model as pixel
art), shaft (a soft stepped band of light), motes (dust that drifts and never blinks), CAT and FUR (grey or ginger).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bourbon-barrels'
FRAMES, SPEED = 48, 200
META = {"title": "Barrel House", "category": "creative",
        "description": "A cat sleeps in a shaft of sun on an oak barrel in a dim Kentucky barrel house, dust drifting in the light. "
                       "#kentucky #cat #pixelart"}
TEXT = ('#E2F6E2', '#FFD45E')          # the series' pair for indoor scenes, light on dark

pk.register_ramps({
    # dark timber, posts, floor (the series' ramp)
    'ky_oak': pk.make_ramp(['#1A1220', '#3C2228', '#6E3C2A', '#A86434', '#DC9C54', '#FBDCA0']),
    # barrel oak: brown shade (0-2), amber (3-6), honey in the sun (7-10)
    'ky_barrel_oak': pk.make_ramp(['#24141C', '#4C2820', '#84481F', '#C0762A', '#F2B04A', '#FFEBAA']),
    # hoop iron: blue-black shade to a warm gleam
    'ky_barrel_iron': pk.make_ramp(['#15101E', '#262030', '#3E3440', '#6C5650', '#B4906A', '#FFE2A4']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUB = 6                                # rays a pixel, each way

# ---- the barrel house in metres: x right across the aisle, y up, z down the aisle. The rick stands at x >= 0, every barrel
# lying across it with its head to the aisle (facing -x).
RB, RH, LONG = 0.335, 0.272, 0.92      # a barrel: its bulge, its head, its length
HOOPS = [(0.018, 0.07), (0.235, 0.292)]     # from each end
PITCH, TIER, FIRST = 0.75, 0.80, 0.50  # columns down the aisle, tiers up, the first tier's axis


def barrel_hit(O, D, cx, cy, cz):
    """Where rays meet one barrel: distance (inf: none), the place along it from its head (0..LONG), and its normal."""
    t_best = np.full(D.shape[0], np.inf)
    # rough cull with a ball round it
    c = np.array([cx + LONG / 2, cy, cz])
    b = (D * (c - O)).sum(1)
    d2 = ((O + D * b[:, None] - c) ** 2).sum(1)
    idx = np.nonzero((d2 < 0.335) & (b > 0.1))[0]
    along, nrm = np.zeros(D.shape[0]), np.zeros((D.shape[0], 3))
    if not len(idx):
        return t_best, along, nrm
    d, b = D[idx], b[idx]

    def inside(t):
        p = O + d * t[:, None]
        u = (p[:, 0] - cx) / LONG
        r = RB - (RB - RH) * (2 * u - 1) ** 2
        return (u >= 0) & (u <= 1) & ((p[:, 1] - cy) ** 2 + (p[:, 2] - cz) ** 2 <= r * r)
    lo, hi, found = b - 0.6, b - 0.6, np.zeros(len(idx), bool)
    for s in np.linspace(-0.6, 0.6, 70)[1:]:
        t = b + s
        hit = inside(t) & ~found
        hi = np.where(hit, t, hi)
        lo = np.where(hit, t - 1.2 / 69, lo)
        found |= hit
    for _ in range(12):
        m = (lo + hi) / 2
        k = inside(m)
        hi, lo = np.where(k, m, hi), np.where(k, lo, m)
    p = O + d * hi[:, None]
    u = (p[:, 0] - cx) / LONG
    head = u < 0.004
    n = np.stack([np.where(head, -1.0, 0.45 * (2 * u - 1)), np.where(head, 0, (p[:, 1] - cy) / RB), np.where(head, 0, (p[:, 2] - cz) / RB)], 1)
    n /= np.linalg.norm(n, axis=1)[:, None]
    q = idx[found]
    t_best[q], along[q], nrm[q] = hi[found], np.clip(u[found], 0, 1) * LONG, n[found]
    return t_best, along, nrm


def box_hit(O, D, b):
    """Where rays meet a box (x0, x1, y0, y1, z0, z1): distance and which face (0 x, 1 y, 2 z)."""
    lo, hi = np.array(b[0::2]), np.array(b[1::2])
    with np.errstate(divide='ignore', invalid='ignore'):
        a, c = (lo - O) / D, (hi - O) / D
    near, far = np.minimum(a, c), np.maximum(a, c)
    t0, t1 = near.max(1), far.min(1)
    return np.where((t0 < t1) & (t0 > 0.05), t0, np.inf), near.argmax(1)


# what a ray can land on
WALL, END, FLOOR, WOOD, SIDE, HOOP, HEAD, CHIME, GROOVE, BUNG = range(10)


def survey(V):
    """One look down the aisle: for every pixel its thing, part, tone step and light. V: the view (a PLAN entry)."""
    yaw = math.radians(V['yaw'])
    f, (u0, v0) = V['f'], V['centre']
    g = (np.arange(N * SUB) + 0.5) / SUB
    sx, sy = np.meshgrid(g, g)
    fw, rt = np.array([math.sin(yaw), 0, math.cos(yaw)]), np.array([math.cos(yaw), 0, -math.sin(yaw)])
    D = fw + ((sx - u0) / f)[..., None] * rt + (-(sy - v0) / f)[..., None] * np.array([0, 1.0, 0])
    D = D.reshape(-1, 3)
    D /= np.linalg.norm(D, axis=1)[:, None]
    O = np.array(V['eye'], float)
    n = len(D)
    T, part, obj = np.full(n, np.inf), np.zeros(n, int), np.zeros(n, int)
    step, nrm = np.zeros(n), np.zeros((n, 3))

    def take(t, p, o, s, normal):
        on = t < T
        T[on], obj[on] = t[on], o
        part[on] = np.broadcast_to(p, n)[on]
        step[on] = np.broadcast_to(s, n)[on]
        nrm[on] = np.broadcast_to(normal, (n, 3))[on]

    with np.errstate(divide='ignore', invalid='ignore'):
        # the back wall, the end wall, the floor
        t = np.where(D[:, 0] > 0, (V['back'] - O[0]) / D[:, 0], np.inf)
        z = O[2] + D[:, 2] * t
        take(t, WALL, 1, V['wall'] + 0.5 * (_hash(np.floor(z / 0.42), 0, 3) - 0.5), (-1, 0, 0))
        t = np.where(D[:, 2] > 0, (V['end'] - O[2]) / D[:, 2], np.inf)
        x = O[0] + D[:, 0] * t
        take(t, END, 2, V['wall'] - 0.4 + 0.5 * (_hash(np.floor(x / 0.42), 0, 4) - 0.5), (0, 0, -1))
        t = np.where(D[:, 1] < 0, -O[1] / D[:, 1], np.inf)
        x = O[0] + D[:, 0] * t
        take(t, FLOOR, 3, V['floor'] + V['boards'] * (_hash(np.floor(x / 0.36), 0, 5) - 0.5), (0, 1, 0))
    for i, b in enumerate(V['beams']):
        t, face = box_hit(O, D, b[:6])
        tone = b[6] + np.choose(face, [0.6, 1.4, -0.4])
        take(t, WOOD, 20 + i, tone, np.eye(3)[0])
    barrels = [(0.0, FIRST + TIER * j, PITCH * c, c, j) for c in range(V['columns']) for j in range(V['tiers'](c))] + V.get('more', [])
    for i, (cx, cy, cz, c, j) in enumerate(barrels):
        up = j < 0                                       # one stands on its end in the aisle: turn the house instead
        if up:
            t, a, nn = barrel_hit(np.array([LONG - O[1], O[0], O[2]]), np.stack([-D[:, 1], D[:, 0], D[:, 2]], 1), 0, cx, cz)
        else:
            t, a, nn = barrel_hit(O, D, cx, cy, cz)
        ok = np.isfinite(t)
        if not ok.any():
            continue
        p = O + D * np.where(ok, t, 0)[:, None]
        h, w = p[:, 0] - cx if up else p[:, 1] - cy, p[:, 2] - cz
        rad, ang = np.hypot(h, w), np.arctan2(h, -w)
        head = nn[:, 0] < -0.98
        far = c >= V.get('plain', 3)
        lean = math.radians([24, -14, 35, -30, 12][(c * 2 + j * 3) % 5])
        board = np.floor((w * math.cos(lean) + h * math.sin(lean) + 0.03) / 0.105)
        stave = np.floor(ang / (2 * math.pi / 22))
        e = np.minimum(a, LONG - a) if c == 0 else a     # only near barrels show the hoops of their far end
        k = np.full(n, SIDE)
        s = 0.9 * (_hash(stave, c * 7 + j, 8) - 0.5)
        for lo, hi in HOOPS[:1 if c > 2 else 2]:
            k = np.where((e >= lo) & (e <= hi), HOOP, k)
        kh = np.where(rad > (0.242 if c < 2 else 0.225), CHIME, np.where((rad > 0.205) & (c < 2), GROOVE, HEAD))
        sh = (0.4 if far else 1.0) * np.where(board % 2 == 0, 0.5, -0.5) + 0.3 * (_hash(board, c * 5 + j, 9) - 0.5)
        k, s = np.where(head, kh, k), np.where(head, np.where(kh == HEAD, sh, 0), s)
        if up:
            nn = np.stack([nn[:, 1], -nn[:, 0], nn[:, 2]], 1)
            s = s + V['aside']
        take(t, k, 100 + i, s, nn)
    P = O + D * np.where(np.isfinite(T), T, 50)[:, None]
    return dict(T=T, part=part, obj=obj, step=step, n=nrm, P=P, barrels=barrels, proj=(O, fw, rt, f, u0, v0))


def project(V, p):
    yaw = math.radians(V['yaw'])
    q = np.array(p, float) - np.array(V['eye'])
    d = q[0] * math.sin(yaw) + q[2] * math.cos(yaw)
    return V['centre'][0] + V['f'] * (q[0] * math.cos(yaw) - q[2] * math.sin(yaw)) / d, V['centre'][1] - V['f'] * q[1] / d, d


# toward the sun, as the light falls on the rick: from up the aisle, across it
SUN = np.array([-0.62, 0.66, 0.42])


def light(V, S):
    """Every ray's tone in the half dark, as a ramp step, and the steps the sun adds where the shaft lands."""
    n, part, P = S['n'], S['part'], S['P']
    amb = V['amb'] + 0.9 * n[:, 1] - 0.9 * n[:, 0] + 0.5 * -n[:, 2]
    barrel = part >= SIDE
    base = np.where(barrel, amb + S['step'], S['step'])
    depth = np.where(np.isfinite(S['T']), S['T'], 9)
    base = base - np.where(barrel, V.get('deep', 0.35) * np.clip(depth - 2, 0, 4), 0)
    base = base + np.select([part == CHIME, part == GROOVE, part == HOOP, part == BUNG], [1.0, -2.0, 0.0, 3.0], 0)
    # the shaft: soft in steps round the line from the window to the lit barrel
    a, b = np.array(V['window']), np.array(V['lands'])
    ax = (b - a) / np.linalg.norm(b - a)
    q = P - a
    along = (q * ax).sum(1)
    off = np.linalg.norm(q - along[:, None] * ax, axis=1)
    inside = np.clip((V['wide'] - off) / V['soft'], 0, 1) * np.select([S['obj'] == 101, S['obj'] >= 120], [1, 0], V['spill'])
    face = np.clip((n * (SUN / np.linalg.norm(SUN))).sum(1), 0, 1)
    return base, np.where(barrel, inside * (0.6 + V['bright'] * face ** 0.8), 0)


def pixels(S, tone, sun):
    """Give each pixel whole to one thing: the object and then the part that cover most of it."""
    shape = (N, SUB, N, SUB)
    order = lambda a: a.reshape(shape).transpose(0, 2, 1, 3).reshape(N, N, -1)
    obj, part, tone, sun = order(S['obj']), order(S['part']), order(tone), order(sun)
    out, lit, kind, thing = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N), int), np.zeros((N, N), int)
    for y in range(N):
        for x in range(N):
            o = np.bincount(obj[y, x]).argmax()
            m = obj[y, x] == o
            cnt = np.bincount(part[y, x][m], minlength=11).astype(float)
            cnt[HOOP] *= 1.9
            cnt[CHIME] *= 1.3
            cnt[GROOVE] *= 1.5
            cnt[BUNG] *= 3
            k = cnt.argmax()
            q = m & (part[y, x] == k)
            out[y, x], lit[y, x], kind[y, x], thing[y, x] = tone[y, x][q].mean(), sun[y, x][q].mean(), k, o
    return out, lit, kind, thing


def timbers(top):
    """The rick's timbers: two rails under each tier, along the aisle, a post behind its near end, and the dark inside the rick."""
    out = [(0.98, 1.16, 0, 6, -0.42, -0.24, 2.0), (0.90, 0.94, 0, FIRST + TIER * 1.3, -0.3, 6.2, 0.6)]
    for j in range(3):
        y = FIRST + TIER * j - RB - 0.015
        z0 = -0.36 if j < 2 else PITCH * top - 0.4
        out += [(0.16, 0.28, y - 0.12, y, z0, 6.2, 2.4), (0.66, 0.78, y - 0.12, y, z0, 6.2, 1.8)]
    return out


def shaft(V):
    """The shaft in the air, 0..1 in quarters: a band from the window down to the lit barrel, widening toward us, its edges
    soft and stepped. beam: the middle and half depth of the band at the window and at the barrel."""
    (xa, ya, ha), (xb, yb, hb) = V['beam']
    t = (XX - xa) / (xb - xa)
    d = np.abs(YY - (ya + (yb - ya) * t)) / np.maximum(ha + (hb - ha) * t, 1)
    a = np.clip((1 - d) * 2.4, 0, 1) * (t >= 0) * np.clip((66 - XX) / 8, 0, 1)
    if 'quiet' in V:                                     # on the face it keeps clear of the clock and the date
        a = np.where((XX > 9) & (YY < V['quiet']), 0, a)
    return np.round(a * 4) / 4


# ---- the cat, drawn by hand: asleep in a curl, its tail round to its nose. L lit fur, B fur, S stripe, D shade, W pale,
# k closed eye, n nose, e ear, T tail, g open eye, m open mouth
CAT = {
    'in': ['e....e......',
           'ee..eeDSLL..',
           'LLSSLLDBSBS.',
           'LLLLLLDBSBSB',
           'kkLLkkDBSBSD',
           'STWnnWDBBBBD',
           'TSTTSTTTSTTD'],
    'out': ['e....eLLLL..',
            'ee..eeDSBSB.',
            'LLSSLLDSBSBB',
            'LLLLLLDBSBSD',
            'kkLLkkDBSBSD',
            'STWnnWDBBBBD',
            'TSTTSTTTSTTD'],
    'ear': ['.....eLLLL..',
            'e...eeDSBSB.',
            'eeSSLLDSBSBB',
            'LLLLLLDBSBSD',
            'kkLLkkDBSBSD',
            'STWnnWDBBBBD',
            'TSTTSTTTSTTD'],
    'half': ['e....e......',
             'ee..eeLLLL..',
             'LLSSLLDSBSB.',
             'LLLLLLDSBSBB',
             'kkLLkkDBSBSD',
             'WWnnWWDBSBSD',
             '.WWWWDBBBBBD',
             'TSTTSTTTSTTD'],
    'up': ['e....e......',
           'ee..ee......',
           'LLSSLL......',
           'LgLLgLLLLL..',
           'WWnnWWDSBSB.',
           '.WWWWDDSBSBB',
           '..WWLBDBSBSD',
           '..WWLBBBBBBD',
           'TSTTSTTTSTTD'],
    'yawn': ['e....e......',
             'ee..ee......',
             'LLSSLL......',
             'kkLLkkLLLL..',
             'WWnnWWDSBSB.',
             '.WmmWDDSBSBB',
             '..mmLBDBSBSD',
             '..WWLBBBBBBD',
             'TSTTSTTTSTTD'],
}
# what the cat does at each of the loop's 32 poses: it breathes in its sleep, its ear flicks, it looks up at a mote, yawns
# and curls up again
NAP = (['out'] * 4 + ['in'] * 4 + ['out', 'ear', 'out', 'half'] + ['up'] * 5 + ['yawn'] * 3 + ['up'] * 2 + ['half'] + ['out'] * 2 + ['in'] * 4
       + ['out'] * 3)
assert len(NAP) == BEATS
FUR = {
    'ginger': dict(L='#FFC46A', B='#E8862E', S='#B04E1C', D='#7A3018', W='#FFF0CC', k='#43181A', n='#E0606A', e='#C86422', T='#F09A40', g='#2A1620', m='#A83848'),
    'grey': dict(L='#E4DCD0', B='#A49CA0', S='#615A6C', D='#443C50', W='#FFF6E4', k='#3E3046', n='#E88890', e='#7C7484', T='#B8B0B0', g='#1C1420', m='#A43A4C'),
}

SHARED = dict(yaw=40, back=2.6, end=6.0, columns=8, bright=6.0, spill=0.45,  aside=-0.5)
PLAN = {
    True: dict(SHARED, f=41, centre=(38, 21), eye=(-1.10, 1.80, -0.92), wall=2.4, air=3.0, floor=2.8, boards=1.5, amb=3.4,
               tiers=lambda c: 2 if c < 2 else 3, more=[(-0.96, 0, 1.0, 0, -1)], bung=(59, 31), beams=timbers(2), hole=(3, 3, 8, 9),
               window=(-0.9, 2.6, 5.0), lands=(0.1, 1.35, 0.0), wide=0.60, soft=0.35,
               beam=((5, 5, 4.5), (50, 27, 19)), cat=(45, 24), mote=(33, 11, 1, 0, 8, 17), dust=8),
    False: dict(SHARED, f=39, centre=(38, 37), eye=(-1.10, 1.80, -0.98), wall=4.6, air=2.2, floor=3.8, boards=0.3, amb=3.6,
                tiers=lambda c: 2, more=[(-0.84, 0, 1.75, 0, -1)], bung=(59, 47), beams=timbers(9), hole=(1, 21, 5, 27),
                window=(-0.9, 2.6, 5.0), lands=(0.1, 1.35, 0.0), wide=0.60, soft=0.35,
                beam=((3, 25.5, 2.5), (50, 46.5, 13.5)), quiet=27, cat=(45, 40), mote=(32, 32, 1, 1, 8, 17), dust=9),
}
COAT = 'grey'
_STILL, _DUST = {}, {}


def still(art):
    """The house without the cat and the dust: tone, the sun's steps, part and thing for each pixel, and the shaft."""
    if art not in _STILL:
        V = PLAN[art]
        S = survey(V)
        tone, sun, kind, thing = pixels(S, *light(V, S))
        air = shaft(V)
        tone[(kind <= END) & (air > 0)] = V['wall']      # no boards show through the light
        _STILL[art] = tone, sun, kind, thing, air
    return _STILL[art]


def warmth(p):
    """The sun a step warmer for the middle of the loop, 0..1: it runs down the shaft from the window, so the light never jumps."""
    late = (XX + 0.4 * YY) / 10
    return ease((p - 2 - late) / 5) * (1 - ease((p - 17 - late) / 5))


# ---- dust

def motes(art):
    """The dust: each mote's place at each pose, {pose: [(x, y, strength)]}. A mote drifts one pixel every three poses, fades in
    and out once, stays in the shaft, off the lit barrel and the cat, at least three pixels from any other, and no pixel is
    lit by two of them. The first is the one the cat looks at."""
    V = PLAN[art]
    tone, sun, kind, thing, air = still(art)
    cx, foot = V['cat']
    ok = (air >= 0.75) & (thing != 101) & ((kind <= WOOD) | (tone + sun < 4.6))
    ok &= ~((XX >= cx - 2) & (XX <= cx + 13) & (YY >= foot - 10))
    ok[:, 62:] = False
    if 'quiet' in V:
        ok[:29] = False
    ok[V['hole'][1] - 1:V['hole'][3] + 2, :V['hole'][2] + 3] = False
    at, used = {p: [] for p in range(BEATS)}, {}

    def add(x, y, dx, dy, start, life, check=True):
        path = []
        for i in range(life):
            n = i // 3
            q = (x + dx * n, y + (dy * n) // 2)
            path.append(((start + i) % BEATS, q, min(1, (i // 2 + 1) / 3, ((life - 1 - i) // 2 + 1) / 3)))
        if check:
            for p, q, _ in path:
                if not (0 <= q[0] < N and 0 <= q[1] < N and ok[q[1], q[0]]) or q in used:
                    return False
                if any(max(abs(q[0] - a), abs(q[1] - b)) < 3 for a, b, _ in at[p]):
                    return False
        for p, q, a in path:
            at[p].append((q[0], q[1], a))
            used[q] = True
        return True
    add(*V['mote'], check=False)
    for n in range(9000):                                # fixed numbers, so every build is the same
        h = [float(_hash(n, i, 21)) for i in range(5)]
        few = min(range(BEATS), key=lambda p: (len(at[p]), p))
        if len(at[few]) >= V['dust']:
            break
        life = 12 + int(h[4] * 7)
        add(int(h[0] * N), int(h[1] * 50), 1 if h[2] < 0.7 else -1, int(h[3] * 4) - 2, (few - life // 2) % BEATS, life)
    return at


def frame_at(p, art):
    V = PLAN[art]
    tone, sun, kind, thing, air = still(art)
    im = np.zeros((N, N, 3))
    up = warmth(p) * (YY >= 28 if 'quiet' in V else 1)
    s = tone + sun + air * np.where(sun > 1.5, 0, np.where(kind <= WOOD, V['air'], 1.3)) + up * np.where(sun > 1.5, 0.7, air * 0.9)
    s = np.where(kind <= END, whole(s, 4), whole(s))
    for on, name in ((kind <= WOOD, 'ky_oak'), (kind == HOOP, 'ky_barrel_iron'), ((kind > WOOD) & (kind != HOOP), 'ky_barrel_oak')):
        im[on] = colours(name, np.clip(s, 0, 10))[on]
    x, y = V['bung']                                     # the one bung, a pale plug in the near barrel's side
    im[y:y + 2, x:x + 2] = rgb(pk.shade('ky_barrel_oak', 8))
    im[y + 2, x:x + 2] = rgb(pk.shade('ky_barrel_oak', 3))
    x0, y0, x1, y1 = V['hole']
    for y in range(y0, y1 + 1):                          # the window: a small louvred opening, level slats only
        for x in range(x0, x1 + 1):
            im[y, x] = rgb('#FFF3C4') if (y - y0) % 2 == 0 else rgb('#F2B04A')
    if art not in _DUST:
        _DUST[art] = motes(art)
    for x, y, a in _DUST[art][p]:
        im[y, x] = im[y, x] * (1 - 0.85 * a) + np.array(rgb('#FFF0B4'), float) * 0.85 * a
    rows, (cx, foot) = CAT[NAP[p]], V['cat']
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                im[foot - len(rows) + 1 + j, cx + i] = rgb(FUR[COAT][ch])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'sunbeam')


if __name__ == '__main__':
    tones = sorted({float(t) for t in whole(still(False)[0][4:27, 10:55], 4).flat})
    skies = {'timber wall': [(i, pk.shade('ky_oak', t)) for i, t in enumerate(tones)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies,
                                 background=pk.shade('ky_oak', 4), keep=set(FUR[COAT].values()))
    pk.finish(problems, code)
