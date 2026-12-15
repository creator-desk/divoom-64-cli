"""race-day: Race Day, in the Kentucky series.

The picture. The last bend of a brown dirt track on a soft spring day, seen from a little above over the heads of the crowd in
the infield. The track sweeps in from the far right, round a broad curve and away at the lower left, so the field runs
counterclockwise, as it does in Kentucky. A smooth white inner rail on short posts follows the curve, with bright mown grass
inside it. Beyond the track: a thin far rail, two plain low tents and a line of trees.

Something alive. Six horses at full gallop in a loose bunch, each with a small crouched rider in one plain bright colour:
two chestnuts, a bay, a black, a grey and a brown. Dirt flies behind the hooves and low tan dust hangs over the track. Along
the lower edge the crowd stands in big spring hats, seen from behind.

The story, once a loop (48 frames at 200 ms). Frame 0: the field is spread across the bend. The horses come round and pass
the crowd, arms up and hats bobbing; the last one leaves, the dust settles and the arms come down. Then the field appears
again at the far side and comes round to its places.

The gallop. Three sizes, four hand-drawn moments each: gathered, pushing off, stretched, landing (BIG, MID, SML). A
horse goes six pixels a step, on every second frame; half the field steps on the even frames and half on the odd (`slot`), so
no more than three move at once and no pixel blinks. The sprites grow as the horses come nearer, and lean where the bend is
tightest. The dust changes on even frames, a step of its ramp at a time (`dust`).

The face. The bend is drawn again lower down with smaller horses; the clock and the date sit on plain day sky, and nothing
at x 10-54 above row 28 changes.

Helpers worth copying: lanes (a track between two curves), horse with its sprites, hat and person (a spring hat from behind, at any
tilt, with a band and a trim), dust, joined.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'race-day'
FRAMES, SPEED = 48, 200
META = {"title": "Race Day", "category": "nature",
        "description": "A field of racehorses rounds the last bend of a Kentucky dirt track, dust flying, past a crowd in bright "
                       "spring hats along the rail. #kentucky #horses #pixelart"}
# the series' day pair, dark on pale: an oak-brown clock and a deep blue date
TEXT = ('#3C1A0A', '#06304A')

pk.register_ramps({
    # the series' ramps
    # sunrise and soft day sky: clear blue (0-2), lilac-blue (3-4), rose and peach (5-7), gold (8), sun (9-10)
    'ky_sky': pk.make_ramp(['#4C74B4', '#86ACDA', '#C4C4E0', '#F4C6BC', '#FFDC9C', '#FFF3CC']),
    # bluegrass: blue shade (0-2), blue-green (3-5), fresh green (6-7), low sun on it (8-10)
    'ky_grass': pk.make_ramp(['#082A3C', '#0E4A54', '#1C7264', '#3E9C6C', '#8CC676', '#EEF0A4']),
    # spring trees, mint, tobacco: blue-green shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'ky_leaf': pk.make_ramp(['#10303A', '#1E5646', '#3C7E3E', '#74A83C', '#B8D058', '#F4EE9C']),
    # hazy ridges: near blue (0-2), middle (3-5), far lilac (6-8), rose-gold haze (9-10)
    'ky_hill': pk.make_ramp(['#234A6E', '#42708C', '#6E94AC', '#A0B2C4', '#D8CACC', '#FAE4C4']),
    # mist, silver, frost: blue shade (0-3), silver (4-6), white-gold (7-10)
    'ky_mist': pk.make_ramp(['#44587C', '#7488A8', '#A2B4C8', '#CCD4D6', '#F0E6D0', '#FFF8E2']),
    # hats, roses, ribbons: plum (0-2), rose red (3-5), pink (6-7), blush (8-10)
    'ky_rose': pk.make_ramp(['#40103C', '#861C50', '#CC3A64', '#F07888', '#FCB8B4', '#FFEAE0']),
    # ragwort and other yellow flowers, gold: olive (0-2), old gold (3-5), yellow (6-8), pale (9-10)
    'ky_ragwort': pk.make_ramp(['#3C3A14', '#74661A', '#B8941C', '#F0C428', '#FFE260', '#FFF8B8']),
    # this design's dirt track: plum shade (0-2), brown earth (3-5), dry tan (6-7), dust in the light (8-10)
    'ky_race_dirt': pk.make_ramp(['#3C2630', '#664238', '#926A54', '#BC9070', '#DEBA90', '#F6E4C0']),
    # and the crowd's hats and dresses: mint, lilac, cream straw; pink is ky_rose, yellow ky_ragwort
    'ky_race_mint': pk.make_ramp(['#1C4C5A', '#2E8480', '#5CBC9E', '#A2E4C0', '#E6FCE0']),
    'ky_race_lilac': pk.make_ramp(['#3C2A6A', '#6C50A4', '#A084D4', '#CCB4EE', '#F2E4FC']),
    'ky_race_cream': pk.make_ramp(['#6A4A54', '#A88078', '#DCB898', '#F6E2BC', '#FFF8E4']),
    'ky_race_coral': pk.make_ramp(['#6A1C38', '#B83C40', '#F06A4C', '#FF9E78', '#FFD8B8']),
    'ky_race_skin': pk.make_ramp(['#4A2430', '#7C4838', '#B07450', '#DCA47C', '#FCD8B4']),
    'ky_race_hair': pk.make_ramp(['#1E1424', '#4A2A2A', '#84502E', '#C48C48', '#F0CC84']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name == 'ky_sky' else 2))[on]


# ---- the ground

def sky(T, P):
    """Plain soft day sky, with thin clouds lit along their lower edge on the art version."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    for i, (cx, cy, half, deep) in enumerate(P['clouds']):
        u = (XX - cx) / half
        y0 = cy - 0.05 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.7 + 0.6 * vn(XX, 0 * XX, 6, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.4 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY < N, 'ky_sky', whole(np.clip(s, 0, 9.0), 4))


def crowns(T, rank, seed):
    """One rank of far round trees: (column, row of the middle, radius) each; step: its tone; lit from the right."""
    step, trees = rank
    T.put(YY >= max(cy for _, cy, _ in trees) + 1, 'ky_leaf', step - 2.4)
    for i, (cx, cy, r) in enumerate(trees):
        a = np.arctan2(YY - cy, XX - cx)
        d = np.hypot(XX - cx, (YY - cy) * 1.15) / (r * (1 + 0.36 * (vn(4 + 3 * np.cos(a), 4 + 3 * np.sin(a), 1.0, seed + i) - 0.5)))
        light = 0.75 * (XX - cx) / r - 0.75 * (YY - cy) / r
        T.put((np.abs(XX - cx) < 0.8 * r) & (YY > cy), 'ky_leaf', step - 1.8)
        T.put(d <= 1, 'ky_leaf', whole(np.clip(step + 1.5 * light + 1.2 * (vn(XX, YY, 2.2, seed + 31 + i) - 0.5), 1, 7.5), 1))


def lanes(P):
    """The track: its far edge and near edge at each column, and how far across it each pixel lies (0 far, 1 at the rail)."""
    far, near = curve(P['far'], XX[0]), curve(P['near'], XX[0])
    return far, near, (YY - far) / np.maximum(near - far, 1)


def track(T, P):
    """The dirt: brown, drier in the middle, with a few soft harrow marks that follow the bend, and churned by the rail."""
    far, near, w = lanes(P)
    s = 4.0 + 0.7 * np.sin(math.pi * np.clip(w, 0, 1)) + 0.012 * (XX - 32)
    s = s - 0.5 * (np.abs((w * 5.0) % 1.0 - 0.5) < 0.16) - 0.5 * (w > 0.86)
    T.put((YY >= np.round(far)) & (YY < np.round(near) + 1), 'ky_race_dirt', whole(s, 2))


def grass(T, P):
    """The verge beyond the track, and the bright infield on our side of it, mown in broad bands that follow the bend."""
    far, near, w = lanes(P)
    T.put(YY >= np.round(far) - P['verge'], 'ky_grass', whole(5.4 + 0.8 * (YY > far - 2), 1))
    d = YY - near
    s = 5.6 + 1.0 * (np.floor(d / (3.2 + 0.05 * (64 - XX)) + 0.2) % 2) - 1.7 * ease((d - 4) / 18)
    s = s + 0.8 * (vn(XX + 0.3 * YY, YY * 0.4, 1.5, 9) > 0.80)
    T.put(YY > np.round(near), 'ky_grass', whole(s, 1))


def tent(T, x0, x1, foot, high):
    """A plain low marquee: one long pale roof, sloping at both ends, over a band of shade."""
    for r in range(high + 2):
        for x in range(x0, x1 + 1):
            inset = 2 * max(0, high - 1 - r)
            if r < high and x0 + inset <= x <= x1 - inset:
                T.dot(x, foot - high - 1 + r, 'ky_mist', 9.4 if x > x0 + (x1 - x0) * 0.6 else 7.6)
            elif r >= high and x0 < x < x1:
                T.dot(x, foot - high - 1 + r, 'ky_mist', 3.4 if x < x1 - 2 else 5.0)


def rails(T, P, F):
    """The white rails. T takes the thin far one; F, laid over the horses, the near one: a smooth run two pixels deep, on
    short posts that lean out over the grass and stop below it."""
    far, near, _ = lanes(P)
    top = np.round(near).astype(int) - P['rail']
    for x in range(N):
        T.dot(x, int(round(far[x])) - 1, 'ky_mist', 7.4)
    for x in P['posts']:
        for j in range(1 + (x < 44) + (x < 18)):
            F.dot(x, top[x] + 2 + j, 'ky_mist', 4.4)
    for x in range(N):
        F.dot(x, top[x] + 1, 'ky_mist', 5.6)
    for x in range(N):
        F.dot(x, top[x], 'ky_mist', 9.6)
        for y in range(top[x] + 1, top[min(N - 1, max(0, x - 1))]):       # a step of more than a row stays joined
            F.dot(x, y, 'ky_mist', 9.6)


# ---- the horses

# Drawn by hand, facing right (they are mirrored to run left). c cap, f face, s silk, S silk in the light, w breeches, b boot,
# B coat, L back in the light, D girth, H head, h muzzle, e ear, m mane and tail, K near leg, F far leg. Four moments of the gallop.
BIG={
 'stretch':[
 '......Scc......',
 '....SSsf....e..',
 '...Ssss...mHH..',
 'mm.wwbLmmmBHHH.',
 '.mLLLLLBBBBB.hh',
 '..BBBBBBBBB....',
 '..BBBBDBBB.....',
 '.BBF....BKFF...',
 '.KKFF....KKFF..',
 'KK..F......KKF.',
 'K............K.'],
 'land':[
 '.......Scc.....',
 '.m...SSsf......',
 'm.m.Ssss....e..',
 '..LLwwbLmmmHHH.',
 '..LBBBLLBBBBHHh',
 '..BBBBBBBBB..hh',
 '.BBBBDBBBB.....',
 'KKFF...BKF.....',
 'K.FF....KFF....',
 '.........K.F...',
 '.........KK....'],
 'gather':[
 '......Scc......',
 '....SSsf...e...',
 '...Ssss...mHH..',
 '...wwbLmmmBHHH.',
 '.mLLLLLBBBBB.hh',
 'mmBBBBBBBBB....',
 'm.BBBBDBBB.....',
 '..BBKF..KKF....',
 '...KKFF.KF.....',
 '....KKF.KK.....',
 '......KKFF.....'],
 'push':[
 '......Scc...e..',
 '....SSsf..mHH..',
 '...Ssss..mBHHH.',
 '...wwbLmmBBB.hh',
 '.mLLLLLBBBBB...',
 'mmBBBBBBBBB....',
 'm.BBBBDBBBKK...',
 '..BBFF...FFKK..',
 '.KKFF.....F.K..',
 '.K..F..........',
 'KK...F.........'],
}
MID={
 'stretch':[
 '.....Scc.....',
 '...SSsf...e..',
 'm.Ssss..mHH..',
 '.mwwbLmmBHHH.',
 '..LLLLBBBB.hh',
 '..BBBBBBB....',
 '..BBBDBBB....',
 '.KKF...BKFF..',
 'KK.FF...KKKF.',
 'K..........K.'],
 'land':[
 '......Scc....',
 '.m..SSsf.....',
 'm.LSsss...e..',
 '..LwwbLmmHHH.',
 '..BBLLLBBBHHh',
 '..BBBBBBB..h.',
 '.KBBDBBB.....',
 'KKFF..BKF....',
 'K.F....KFF...',
 '.......KK....'],
 'gather':[
 '.....Scc.....',
 '...SSsf..e...',
 '..Ssss..mHH..',
 '..wwbLmmBHHH.',
 'mLLLLLBBBB.hh',
 'm.BBBBBBB....',
 '..BBBDBBB....',
 '..BKF..KKF...',
 '...KKF..KF...',
 '....KK.KK....'],
 'push':[
 '.....Scc..e..',
 '...SSsf.mHH..',
 '..Ssss.mBHHH.',
 '..wwbLmBBB.hh',
 'mLLLLLBBBB...',
 'm.BBBBBBB....',
 '..BBBDBBKK...',
 '..BFF..FFKK..',
 '.KKF......K..',
 'KK..F........'],
}
SML={
 'stretch':[
 '....Scc....',
 '..SSsf..e..',
 '.Ssss..HH..',
 'mwwLmmBBHH.',
 '.LLLLBBB.hh',
 '.BBBBBBB...',
 '.BBDBBB....',
 'KKF..KKFF..',
 'K.F....KKF.'],
 'land':[
 '.....Scc...',
 '...SSsf....',
 'm.Ssss..e..',
 '.LwwLmmHHH.',
 '.BBLLBBBBHh',
 '.BBBBBBB...',
 'KBBDBBB....',
 'KFF..KFF...',
 '.....KK....'],
 'gather':[
 '....Scc....',
 '..SSsf.e...',
 '.Ssss..HH..',
 '.wwLmmBBHH.',
 'mLLLLBBB.hh',
 'mBBBBBBB...',
 '.BBDBBB....',
 '..KF..KKF..',
 '...KK.KK...'],
 'push':[
 '....Scc.e..',
 '..SSsf.HH..',
 '.Ssss.BBHH.',
 '.wwLmmBB.hh',
 'mLLLLBBB...',
 'mBBBBBBB...',
 '.BBDBBKKK..',
 '.BFF.FF.K..',
 'KK.F.......'],
}
STEPS = FRAMES // 2
STRIDE = ('gather', 'push', 'stretch', 'land')

COAT = {
    'bay': dict(B='#7E3C2A', L='#C07C48', H='#7E3C2A', h='#3A1E26', m='#301C26', e='#3A1E26', D='#5A2A26', K='#3A2028', F='#603630'),
    'chestnut': dict(B='#CC6A28', L='#F2AC5C', H='#CC6A28', h='#94482A', m='#A04E22', e='#94482A', D='#9C4C24', K='#9A4A26', F='#7E4832'),
    'brown': dict(B='#74402F', L='#A87050', H='#74402F', h='#3A2026', m='#341E28', e='#3A2026', D='#522E2A', K='#42262A', F='#64403A'),
    'black': dict(B='#3E2C38', L='#75605C', H='#3E2C38', h='#1E1420', m='#1C1220', e='#1E1420', D='#2A1C28', K='#241824', F='#4A3A44'),
    'grey': dict(B='#9492A6', L='#CCC8CC', H='#A09EB0', h='#454054', m='#403A50', e='#454054', D='#6C687E', K='#48425A', F='#6A6378'),
}
# plain colours: the silk, its light, and a cap of the same colour
SILK = {
    'red': ('#E42E3C', '#FF6A60', '#FF5A54'), 'blue': ('#2C64E0', '#5C94F8', '#78AEFF'), 'yellow': ('#F4B81C', '#FFD84C', '#FFE070'),
    'violet': ('#8438C8', '#A864EC', '#C08CF4'), 'orange': ('#F8701C', '#FF9444', '#FFB070'),
    'pink': ('#EC4C90', '#FF80B4', '#FFA0C8'),
}


def slot(k, odd):
    """The number of steps a horse has taken by frame k: it steps on every second frame, half the field on the even ones and
    half on the odd, so no pixel goes dark and light again within half a second."""
    return (k + 1 - odd) // 2


def place(P, H, n):
    """A horse at step n: (column of its tail, row of its hooves, sprite size, moment of the gallop), or None when it is off
    the panel. H: its column at frame 0, its lane (0 far .. 1 rail), the first moment of its stride."""
    x = H['x'] - n * STEP
    while x < -18:
        x += LAP
    if x > N:
        return None
    lane = H['lane'] + H.get('drift', 0) * math.sin(2 * math.pi * n / STEPS)
    far, near, _ = lanes(P)
    c = int(np.clip(x + 5, 0, N - 1))
    foot = far[c] + (near[c] - far[c]) * lane
    size = [s for limit, s in P['sizes'] if x >= limit][0]
    return x, int(round(foot)), size, STRIDE[(n + H['first']) % 4], x + 5


def horse(size, pose, coat, silk, x, foot, turn):
    """One horse and rider: {(column, row): colour}, running left. turn: how many columns to a row of lean into the bend."""
    rows = size[pose]
    w = len(rows[0])
    s, light, cap = SILK[silk]
    ink = dict(COAT[coat], s=s, S=light, c=cap, f='#C88C68', w='#E8D4B4', b='#2E1C26')
    out = {}
    lift = {'gather': 1, 'push': 0, 'stretch': 1, 'land': 0}[pose]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                lean = int(round((i - w / 2) / turn)) if turn else 0
                out[x + w - 1 - i, foot - len(rows) + 1 + j - lift + lean] = ink[ch]
    return out


# ---- the crowd

def hat(F, cx, cy, size, tilt, name, band, trim, side, step=7.0):
    """A big spring hat from behind and a little above: a broad tilted brim, a low crown set back on it, a band round the
    crown's foot and a trim at one side. Each pixel is whole to the part that covers most of it."""
    q = (np.arange(6) + 0.5) / 6 - 0.5
    c, s = math.cos(tilt), math.sin(tilt)
    votes = {}
    for dy in q:
        for dx in q:
            u, v = (XX + dx - cx) / size, (YY + dy - cy) / size
            u, v = u * c + v * s, -u * s + v * c
            brim = (u / 1.0) ** 2 + (v / 0.32) ** 2 <= 1
            under = ((u / 1.0) ** 2 + ((v - 0.11) / 0.32) ** 2 <= 1) & ~brim
            crown = np.abs((u - 0.02) / 0.43) ** 2.6 + np.abs((v + 0.28) / 0.44) ** 2.6 <= 1
            crown &= v < 0.02 + 0.10 * np.sqrt(np.clip(1 - (u / 0.5) ** 2, 0, 1))
            ribbon = crown & (v > -0.16 + 0.10 * np.sqrt(np.clip(1 - (u / 0.5) ** 2, 0, 1)))
            part = np.where(ribbon, 4, np.where(crown, 3, np.where(brim, 2, np.where(under, 1, 0))))
            for p in range(5):
                votes[p] = votes.get(p, 0) + (part == p)
    best = np.argmax(np.stack([votes[p] for p in range(5)]), axis=0)
    u = (XX - cx) / size
    F.put(best == 1, name, step - 3.6)
    F.put(best == 2, name, whole(step + 0.6 + 1.2 * (u > 0.42) - 1.0 * (u < -0.5), 1))
    F.put(best == 3, name, whole(step + 0.2 + 2.4 * (u > 0.02) - 1.2 * (u < -0.24), 1))
    F.put(best == 4, band[0], band[1])
    tx, ty = cx + side * 0.50 * size, cy - 0.16 * size + side * math.tan(tilt) * 0.5 * size
    for j, row in enumerate(TRIM[trim[0]]):
        for i, ch in enumerate(row if side > 0 else row[::-1]):
            if ch != '.':
                F.dot(round(tx) - len(row) // 2 + i, round(ty) - len(TRIM[trim[0]]) + 2 + j, trim[1], {'a': 5.0, 'b': 7.4, 'c': 9.4}[ch])


TRIM = {'flower': ['.bc.', 'bbcb', 'abba', '.aa.'], 'bow': ['b.b', 'bcb', 'a.a'], 'feather': ['....cb', '..ccb.', '.cbb..', 'bba...', 'a.....'],
        'rose': ['.bb', 'abc', 'aab']}


# a raised arm from the sleeve up, leaning to the right: s sleeve, a skin, capitals in the light; half up and up
ARM = {1: ['...AA.', '..AAA.', '..aA..', '.aA...', '.sSS..', '.sSS..', 'sSS...'],
       2: ['....AA', '..AAAA', '...AAA', '...aA.', '...aA.', '..aA..', '..aA..', '.sSS..', '.sSS..', 'sSS...', 'sSS...']}


def person(F, M, up, arm):
    """One of the crowd from behind: shoulders, hair and neck, then the hat over them; up: rows raised; arm: 0 down, 1 half
    up, 2 up."""
    x, y = M['x'], M['y'] - up
    r = M['size']
    name, tone = M['dress']
    if arm and 'arm' in M:
        side, sleeve, tone2, skin = M['arm']
        rows = ARM[arm]
        ink = {'s': (sleeve, tone2 - 1.6), 'S': (sleeve, tone2), 'a': ('ky_race_skin', skin - 1.4), 'A': ('ky_race_skin', skin)}
        left = round(x + side * 0.78 * r) - (0 if side > 0 else len(rows[0]) - 1)
        F.sprite(rows, left, int(y) + M['low'], ink, side < 0)
    d = ((XX - x) / (0.92 * r)) ** 2 + ((YY - (y + 1.0 * r + 1)) / (0.50 * r)) ** 2
    F.put(d <= 1, name, whole(tone + 1.4 * ((XX - x) > 0.45 * r), 1))
    hair = (np.abs(XX - x) <= 0.34 * r) & (YY > y) & (YY <= y + 0.66 * r)
    F.put(hair, 'ky_race_hair', whole(M['hair'] + 1.4 * ((XX - x) > 0.1 * r), 1))
    hat(F, x, y, r, M['tilt'], *M['hat'])


# ---- the plan

STEP, LAP = 6, 144

FIELD = [dict(x=1, lane=0.56, first=2, coat='chestnut', silk='blue', odd=0),
         dict(x=11, lane=0.34, first=1, coat='bay', silk='yellow', odd=1),
         dict(x=23, lane=0.78, first=3, coat='black', silk='red', odd=0),
         dict(x=32, lane=0.42, first=2, coat='grey', silk='pink', odd=0),
         dict(x=42, lane=0.78, first=1, coat='chestnut', silk='violet', odd=1),
         dict(x=52, lane=0.50, first=2, coat='brown', silk='orange', odd=1)]

CROWD = [dict(x=56.5, y=56, size=8.4, tilt=-0.20, dress=('ky_race_mint', 4), hair=3, hat=('ky_rose', ('ky_rose', 2.0), ('flower', 'ky_race_cream'), -1, 6.2), arm=(-1, 'ky_race_cream', 7.6, 7.6)),
         dict(x=31, y=56, size=8.0, tilt=0.18, dress=('ky_race_coral', 4), hair=1, hat=('ky_race_mint', ('ky_race_mint', 1.6), ('rose', 'ky_race_coral'), 1, 6.2)),
         dict(x=8, y=57, size=8.2, tilt=-0.16, dress=('ky_race_lilac', 4), hair=6, hat=('ky_ragwort', ('ky_race_lilac', 3.0), ('bow', 'ky_race_lilac'), 1, 6.0), arm=(1, 'ky_rose', 6, 8.2)),
         dict(x=43.5, y=60, size=8.6, tilt=0.16, dress=('ky_ragwort', 6), hair=2, hat=('ky_race_lilac', ('ky_race_lilac', 1.6), ('feather', 'ky_race_cream'), 1, 6.0)),
         dict(x=20, y=60.5, size=8.8, tilt=-0.18, dress=('ky_race_mint', 5), hair=4, hat=('ky_race_cream', ('ky_rose', 4.0), ('flower', 'ky_rose'), -1, 6.2))]

PLAN = {
    True: dict(
        sky=[(0, 1.4), (8, 2.6), (16, 4.2)], clouds=[(20, 5, 14, 2.6), (50, 2.6, 12, 2.0)],
        ridge=([(0, 11), (14, 9.6), (30, 10.6), (46, 9), (64, 10.4)], 5.6),
        ranks=[(5.0, [(3, 13, 4), (10, 14, 3.4), (17, 13, 4.2), (25, 14.4, 3.4), (32, 13.4, 4), (40, 14, 3.6), (47, 13, 4.2), (55, 13.8, 3.8), (62, 12.6, 4.4)]),
               (3.6, [(0, 17.6, 4.6), (7.5, 19, 3.4), (45, 16.8, 2.8), (52, 16, 3.8), (60, 15.6, 4.6)])],
        tents=[(2, 13, 24, 3), (38, 46, 18, 2)], verge=3,
        far=[(-10, 40), (0, 32.4), (6, 28.6), (13, 25.4), (22, 23), (34, 21.6), (48, 21), (64, 21), (74, 21)],
        near=[(-10, 72), (0, 59), (6, 53), (13, 47.6), (22, 43), (34, 39.6), (48, 37.8), (64, 37.2), (74, 37)], rail=1,
        posts=[4, 10, 17, 24, 31, 38, 45, 51, 57, 62],
        sizes=[(38, SML), (17, MID), (-99, BIG)], crowd=(0, -1, -1, (0, 2))),
    False: dict(
        sky=[(0, 1.4), (12, 2.4), (28, 3.6)], clouds=[],
        ridge=([(0, 27.6), (14, 27), (30, 28), (46, 27.2), (64, 27)], 5.6),
        ranks=[(5.0, [(3, 29, 3.4), (10, 30.4, 2.8), (17, 30, 3), (25, 31, 2.8), (32, 30.2, 3), (40, 30.8, 2.8), (47, 30, 3.2), (55, 30, 3), (62, 28.8, 3.6)]),
               (3.6, [(0, 32, 3.4), (7, 33, 2.6), (52, 32, 2.6), (60, 31, 3.6)])],
        tents=[(2, 11, 36, 2)], verge=2,
        far=[(-10, 47), (0, 41.4), (6, 39), (13, 37.2), (22, 35.8), (34, 34.8), (48, 34.4), (64, 34.4), (74, 34.4)],
        near=[(-10, 70), (0, 61), (6, 57), (13, 53.4), (22, 50), (34, 47.4), (48, 45.8), (64, 45.2), (74, 45)], rail=1,
        posts=[4, 10, 16, 22, 28, 34, 40, 46, 52, 57, 62],
        sizes=[(30, SML), (-99, MID)], crowd=(0, 0.6, 1, (0,))),
}


PUFF = (3.0, 3.2, 3.0, 2.4, 1.8, 1.2, 0.8)         # how pale a puff is, by age in steps: it swells, then settles


def puffs(P, k):
    """How many steps paler the dirt wants to be at frame k: puffs left where the hooves raised them, low and spreading."""
    lift = np.zeros((N, N))
    for H in FIELD:
        n = slot(k, H['odd'])
        for age, pale in enumerate(PUFF):
            at = place(P, H, n - age)
            if at is None:
                continue
            x, foot = at[0] + len(at[2]['push'][0]) - 1 + age * 0.6, at[1]
            rx, ry = 3.4 + 0.8 * age, 2.3 + 0.25 * age
            d = ((XX - x) / rx) ** 2 + ((YY - foot + ry * 0.7) / ry) ** 2
            lift = np.maximum(lift, pale * np.clip(1.7 * (1 - d), 0, 1))
    return whole(lift, 1)


_DUST = {}


def dust(art, k):
    """The dust at frame k. It changes on the even frames only and by at most one step at a time, so it swells and settles
    softly while the horses pass over it."""
    if art not in _DUST:
        want = [puffs(PLAN[art], q) for q in range(0, FRAMES, 2)]
        now = want[0]
        for _ in range(3):
            laid = []
            for w in want:
                now = np.clip(w, now - 1, now + 1)
                laid.append(now)
        _DUST[art] = laid
    return _DUST[art][k // 2]


CLODS = [((2, 1), (4, 3)), ((1, 3), (4, 2)), ((2, 2), (5, 4)), ((1, 1), (3, 4))]

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        S, G, F = Tones(), Tones(), Tones()
        sky(S, P)
        line, step = P['ridge']
        S.put(YY >= np.round(curve(line, XX)), 'ky_hill', step)
        for i, rank in enumerate(P['ranks']):
            crowns(S, rank, 20 + 20 * i)
        grass(S, P)
        for t in P['tents']:
            tent(S, *t)
        track(G, P)
        rails(S, P, F)
        _STILL[art] = S, G, F
    return _STILL[art]


# when each of the crowd rises on its toes, and when an arm goes half up, up, half down and down: never two at one frame
TOES = [((31, 34), (40, 44)), ((38, 42), (14, 18)), ((13, 17), (20, 24)), ((33, 37), (11, 16)), ((9, 15), (19, 23))]
ARMS = {0: (32, 36, 18, 25), 2: (40, 44, 22, 27)}


def cheer(i, k):
    """How far one of the crowd has risen on its toes, and how far up its arm is, at frame k."""
    up = int(any(a <= k < b for a, b in TOES[i]))
    half, full, half_down, down = ARMS.get(i, (0, 0, 0, 0))
    arm = 0 if down <= k < half else 1 if half <= k < full or half_down <= k < down else 2
    return up, arm


def frame_at(k, art):
    P = PLAN[art]
    S, G, R = still(art)
    im = np.zeros((N, N, 3))
    S.lay(im)
    dirt = G.step >= 0
    field = []
    shade = np.zeros((N, N))
    for H in FIELD:
        n = slot(k, H['odd'])
        at = place(P, H, n)
        if at is None:
            continue
        x, foot, size, pose, c = at
        px = horse(size, pose, H['coat'], H['silk'], x, foot, 7 if x < 14 else 0)
        field.append((foot, px, at, n))
        w = len(size[pose][0])
        d = ((XX - (x + w / 2 - 1.5)) / (0.46 * w)) ** 2 + ((YY - foot - 0.2) / 1.3) ** 2
        shade[d <= 1] = -0.5
    G.lay(im, dust(art, k) + shade)
    for foot, px, (x, f, size, pose, _), n in sorted(field, key=lambda q: q[0]):
        for dx, dy in CLODS[n % 4]:
            xx, yy = x + len(size[pose][0]) - 2 + dx, f - dy
            if 0 <= xx < N and 0 <= yy < N and dirt[yy, xx]:
                im[yy, xx] = colours('ky_race_dirt', np.array(2.4))
        for (xx, yy), c in px.items():
            if 0 <= xx < N and 0 <= yy < N:
                im[yy, xx] = rgb(c)
    R.lay(im)
    F = Tones()
    dx, dy, low, arms = P['crowd']
    for i, M in enumerate(CROWD):
        up, arm = cheer(i, k)
        arm = arm if i in arms else 0
        person(F, dict(M, x=M['x'] + dx, y=M['y'] + dy, low=low), up, arm)
    F.lay(im)
    return im


def joined(fr):
    """Where one horse's tail leaves a pixel a single frame before the next one's nose reaches it, the ground would blink
    there: the pixel keeps the colour of the frame before instead (4 such moments on the face, 21 in the art version; never in frame 0)."""
    weights = np.array([0.299, 0.587, 0.114])
    L, count = pk.lightness(fr), 0
    for y in range(N):
        for x in range(N):
            peaks = pk._peaks(L[:, y, x], 8.0)
            quick = len(peaks) > 1 and any(b - a < 3 for a, b in zip(peaks, peaks[1:] + [peaks[0] + FRAMES]))
            if not quick and not pk._flickers(fr[:, y:y + 1, x:x + 1] @ weights, SPEED / 1000.0, pk.FLICKER_DELTA, pk.FLICKER_SECONDS):
                continue
            for k in range(1, FRAMES):
                a, b, c = L[k - 1, y, x], L[k, y, x], L[(k + 1) % FRAMES, y, x]
                if min(abs(b - a), abs(c - b)) > 5 and (b - a) * (c - b) < 0:
                    fr[k, y, x], L[k, y, x] = fr[k - 1, y, x], a
                    count += 1
    print('joined:', count, 'pixel-frames')
    return fr


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = joined(np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)]))
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'field')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('ky_sky', s)) for y, s in PLAN[False]['sky']]}
    keep = {c for pal in COAT.values() for c in pal.values()} | {c for pal in SILK.values() for c in pal}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
