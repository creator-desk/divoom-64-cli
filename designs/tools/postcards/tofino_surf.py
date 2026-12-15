"""tofino-surf: Tofino, in the British Columbia series.

The picture. The sun has just gone down off the west coast of Vancouver Island, at the left. The sky is deep rose going to coral
and copper at the horizon, and the sea under it is violet. At low tide the beach is wide, flat and wet, and it holds the whole
sky upside down: copper far out, then coral, rose and lilac near us. Three surfers in wetsuits walk away from us over it toward
the water, each with a board of another colour: one upright at the side, two slanting under an arm. A dog runs ahead of them.
Offshore at the right stands a steep dark islet with a few pines that the wind has bent one way. Long low lines of surf roll in.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: all three stride out, the dog at full
stretch. They walk on a few steps while a wave's thin sheet slides up the sand with a lacy edge, and it wets their feet. The dog
has dashed ahead; it skids in the shallow water, turns and runs back. The surfers give the cold water a few steps, as people do,
the sheet slides back and leaves a fading line of foam, and the dog comes round them and sets off again.

How it closes: the surfers go out four steps and come back the same four; each line of surf rolls to the place of the one
before it; the sheet goes out and back; the dog's path is a closed round.

The face. The same beach with the horizon lower on the panel: the clock and the date sit on plain rose sky, the
islet's pines stand only in the right side column above row 28, and nothing at x 10-54 above row 28 changes.

The ramps bc_* are the series' own, from its opener (stanley_park_seawall.py); bc_tofino_* are for this evening.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tofino-surf'
FRAMES, SPEED = 48, 200
META = {"title": "Tofino", "category": "nature",
        "description": "Surfers in wetsuits carry their boards over shining wet sand at Tofino after sunset, a dog running ahead, "
                       "with bent pines on a rocky islet. #tofino #surfing #pixelart"}
TEXT = ('#06332C', '#5E1020')         # the series' day and sunset pair, dark on pale
TEXT_MIN_LUMA = 0.31

pk.register_ramps({
    # the series' ramps used here
    'bc_cedar': pk.make_ramp(['#0A1C36', '#0E3442', '#1A504A', '#387656', '#7CA462', '#E0D48C']),
    # this evening's sky and its mirror in the sand: violet (0-1), lilac (2-3), deep rose (4-5), coral (6-7), copper (8), gold (9-10)
    'bc_tofino_sky': pk.make_ramp(['#7C68AC', '#BE86BE', '#E47890', '#F48870', '#F49A54', '#FFD892']),
    # the sea: deep violet (0-2), violet (3-4), mauve (5-6), rose (7-8), a crest with the light through it (9-10)
    'bc_tofino_sea': pk.make_ramp(['#2C2058', '#48367E', '#6C4E98', '#A06CA4', '#E298A0', '#FFD8B4']),
    # the islet's rock: violet-black (0-2), plum (3-4), rust where the afterglow reaches (5-7), copper (8-10)
    'bc_tofino_rock': pk.make_ramp(['#1E1838', '#38284E', '#5E3E60', '#8E5464', '#CC7C62', '#F8B480']),
    # foam and thin water: lilac shade (0-3), rose-white (4-7), warm white (8-10)
    'bc_tofino_foam': pk.make_ramp(['#8E6CA4', '#C08CB0', '#E8B0B4', '#FFD6C0', '#FFF0DC']),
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


def inside(pts):
    """The pixels whose middle lies in a polygon."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


# ---- the islet: steep, in flat faces, its lit side to the left; placed by (column, row above its foot)

# (corners, step of bc_tofino_rock): three lit walls climbing like a broken stair, a dark core, lower blocks behind
FACES = [
    ([(-0.5, 0), (0.5, 3), (2.5, 4), (3.4, 0)], 6.0),
    ([(2.5, 4), (3, 8), (4.6, 9), (6, 3), (3.4, 0)], 5.0),
    ([(4.6, 9), (5, 13.5), (7, 15), (8.6, 9), (6, 3)], 6.4),
    ([(7, 15), (8.5, 18), (11, 18.5), (11, 12), (8.6, 9)], 4.6),
    ([(11, 18.5), (13, 16), (14, 8), (10, 0), (3.4, 0), (6, 3), (8.6, 9), (11, 12)], 1.2),
    ([(13, 16), (15.5, 15.5), (17, 12.5), (16, 6), (14, 8)], 3.2),
    ([(17, 12.5), (22, 11.5), (22, 0), (16.5, 0), (16, 6)], 2.0),
    ([(14, 8), (16, 6), (16.5, 0), (10, 0)], 0.4),
]
# pines that the wind off the sea has combed to the left, by hand: g lit needles, G needles, d their shade, T the stem. The last
# letter of the last row stands on the rock.
PINES = {
    'big': ['....ggg......',
            '.ggGGGGGd....',
            'gGGGGGddddT..',
            '..ddd....T...',
            '...ggGGG.T...',
            '.gGGGGGGdTT..',
            'gGGGGddd..T..',
            '..dd.gGGGdT..',
            '...gGGGGGGTT.',
            '..GGGddd...T.',
            '...........TT',
            '............T'],
    'small': ['..ggg....',
              'gGGGGdT..',
              '.ddd..T..',
              '..gGGGdT.',
              '.GGGGddT.',
              '..dd...TT',
              '........T'],
    'low': ['.gg....',
            'gGGGd..',
            '.ddGGT.',
            '..dd.T.',
            '......T'],
}
NEEDLES = dict(g=4.6, G=3.0, d=1.4)

def islet(P):
    """The islet on its own, above its waterline: colour and mask."""
    x0, foot, big, tall = P['islet']
    im, on = np.zeros((N, N, 3)), np.zeros((N, N), bool)

    def at(x, up):
        return x0 + big * x, foot + 0.5 - tall * up
    for pts, step in FACES:
        m = inside([at(x, u) for x, u in pts])
        im[m] = colours('bc_tofino_rock', np.array(step))
        on |= m
    left = on & ~np.roll(on, 1, 1)                       # the afterglow on every edge that faces it
    im[left] = colours('bc_tofino_rock', np.array(8.0))
    brush = on & ~np.roll(on, 1, 0) & (XX > at(7.5, 0)[0])  # salal and grass along the top
    im[brush] = colours('bc_cedar', np.array(3.4))
    im[np.roll(brush, 1, 0) & on & ~brush & (vn(XX, YY, 1.6, 3) > 0.45)] = colours('bc_cedar', np.array(2.0))
    for kind, x, foot_ in P['pines']:
        rows = PINES[kind]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                q = x - len(row) + 1 + i, foot_ - len(rows) + 1 + j
                if ch != '.' and 0 <= q[0] < N and 0 <= q[1] < N:
                    im[q[1], q[0]] = rgb('#34203F') if ch == 'T' else colours('bc_cedar', np.array(NEEDLES[ch]))
                    on[q[1], q[0]] = True
    return im, on


# ---- people, boards and the dog: drawn by hand

# A surfer from behind, striding away. h hair, H hair with the light on it, s skin, n skin in shade, k wetsuit,
# r the rim of afterglow, q the same on the legs, dimmer. Three leg poses: the right foot lifted, both down, the left foot lifted.
BODY = {12: ['..hh..', '.Hhhh.', '.Hhh..', '.rkkk.', 'rkkkkk', 'k.kkkk', 's.kkkk', '.kkkk.'],
        9: ['.hh.', 'Hhh.', 'rkkk', '.kkk', '.kkk', '.kkk']}
LEGS = {6: [['.qk.kk', '.qk.kk', '.qk.nn', '.sn...'], ['.qk.qk', '.qk.qk', '.qk.qk', '.sn.sn'], ['.qk.qk', '.qk.qk', '.nn.qk', '....sn']],
        5: [['.qk.k', '.qk.n', '.sn..'], ['.qk.k', '.qk.k', '.sn.n'], ['.qk.k', '.nn.k', '....n']]}
# the two who hold a board at their left side: a plain back, the left arm drawn over the board by surfer(), the right one hanging
HOLDING = {14: ['..hh..', '.Hhhh.', '.Hhhh.', '..sn..', '.rkkkk', '.kkkkk', '.kkkkk', '.kkk.k', '.kkk.s', '.kkkk.'],
           13: ['..hh..', '.Hhhh.', '.Hhhh.', '..sn..', '.rkkkk', '.kkkkk', '.kkk.k', '.kkk.s', '.kkkk.'],
           11: ['..hh.', '.Hhh.', '.Hhh.', '.rkkk', '.kkkk', '.kkkk', '.kkks', '.kkk.'],
           10: ['.hh.', 'Hhh.', 'rkkk', 'kkkk', '.kkk', '.kkk']}
# legs for the smallest figures: two clean dark legs with a gap, bare feet (the tallest of the rows left out for the smaller one)
SMALL_LEGS = [['.k.k', '.k.k', '.k.s', '.s..'], ['.k.k', '.k.k', '.k.k', '.s.s'], ['.k.k', '.k.k', '.s.k', '...s']]
SUIT = dict(k='#2A2450', r='#F08C64', q='#74406C')
FOLK = [dict(SUIT, h='#4A2638', H='#C8684C', s='#E8A080', n='#A8607C'),        # dark brown hair
        dict(SUIT, h='#8E4034', H='#FFC07C', s='#F0B090', n='#B86C80'),   # auburn hair
        dict(SUIT, h='#241A34', H='#8C4650', s='#A86450', n='#70405C')]   # black hair
# boards: lit edge, body, shaded edge
BOARDS = [('#FFF8E0', '#F8DCB0', '#B888A0'), ('#FF9C80', '#EC5C58', '#A83A5C'), ('#C8F4D8', '#7CD8B8', '#3E8E98')]

# The upright board, by hand: a pointed nose, widest above the middle, drawn in to a small round tail, leaning 2 px. L lit edge,
# b body, d shaded edge. By the rows of who holds it.
UPRIGHT = {14: ['.L...', '.Lb..', 'Lbb..', 'Lbbd.', 'Lbbd.', 'Lbbd.', 'Lbbd.', 'Lbbd.', '.Lbbd', '.Lbbd', '.Lbbd', '.Lbbd', '..Lbd', '..Lbd', '...Lb',
                '...b.'],
           11: ['.L..', '.Lb.', 'Lbd.', 'Lbd.', 'Lbd.', 'Lbd.', '.Lbd', '.Lbd', '.Lbd', '.Lbd', '..Lb', '..b.']}

# The dog, running to the right. d coat, D its shade, r light along its back, e ear, w pale muzzle and chest
DOG = {
    'stretch': ['t.......er..',
                '.t.....eddw.',
                '..rrrrrrdd..',
                '..dddddddw..',
                '.ddD...Ddd..',
                'DD.......dd.'],
    'land': ['........er..',
             't......eddw.',
             '.trrrrrrdd..',
             '..dddddddw..',
             '..dd..Ddd...',
             '..D.d..D.d..'],
    'gather': ['.........er.',
               '........eddw',
               'ttrrrrrrdd..',
               '..dddddddw..',
               '...dd.ddd...',
               '....D.DDd...'],
    'skid': ['.t......er..',
             '..t....eddw.',
             '..rrrrrrdd..',
             '..dddddddw..',
             '..Ddd..D.dd.',
             '...DD...D.dd'],
}
DOG['stand'] = ['t.......er..', 't......eddw.', '.drrrrrrdd..', '..dddddddw..', '..dD...dD...', '..dD...dD...']
DOG['wag'] = ['........er..', '.t.....eddw.', '.drrrrrrdd..', '..dddddddw..', '..dD...dD...', '..dD...dD...']
DOG['turn'] = ['...er.', '..eddw', '.drrd.', '.dddw.', '.dD.d.', '.dD.d.']
COAT = dict(d='#5C2C34', D='#3C1E38', r='#E88858', e='#2E1830', w='#FFD8B0', t='#8C4438')


def lay_rows(F, rows, x, foot, ink, flip=False):
    """Lay a hand-drawn figure, its last row on row `foot`, on F = (picture, mask)."""
    im, on = F
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]], on[q[1], q[0]] = rgb(ink[ch]), True


def lay_board(F, x, top, long, lean, ink, wide=3):
    """A surfboard standing on end or slanting, `wide` pixels across in three flat tones. x: its left edge in its top row; long:
    its rows; lean: the columns it moves right for each row down. Its nose (the top) is finer than its tail."""
    im, on = F
    tones = (0, 1, 1, 2) if wide == 4 else (0, 1, 2)
    for j in range(long):
        c = int(round(x + lean * j))
        cut = {0: (1, 1 + (wide > 3)), 1: (0 if lean < 0 else 1, 0 if lean >= 0 else 1), long - 1: (1, 1) if wide > 3 else (0, 1)}.get(j, (0, 0))
        for i in range(cut[0], wide - cut[1]):
            q = c + i, top + j
            if 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]], on[q[1], q[0]] = rgb(ink[tones[i]]), True


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        hor=21, sky=[(0, 2.6), (6, 4.0), (12, 5.6), (17, 7.2), (21, 8.6)], glow=(6, 21, 22, 1.3),
        sand=[(30, 8.6), (36, 7.2), (43, 5.4), (51, 3.9), (58, 2.6), (64, 1.6)],
        islet=(43, 28, 1.0, 0.86), pines=[('big', 55, 12), ('small', 64, 15), ('low', 47, 20)], hill=[(0, 18.6), (5, 18), (11, 19.2), (18, 20.2), (25, 21.4)],
        shore=32.5, reach=21, lines=(0.8, 1.72),
        folk=[(8, 56, 14), (22, 51, 13), (33, 46, 12)], step=4, dog=[(41, 49), (52, 42)], clouds=True),
    False: dict(
        hor=36, sky=[(0, 2.2), (12, 3.4), (22, 4.8), (28, 6.2), (32, 7.6), (36, 8.6)], glow=(6, 36, 20, 1.1),
        sand=[(42, 8.6), (46, 7.2), (50, 5.6), (55, 4.0), (60, 2.8), (64, 1.9)],
        islet=(47, 41, 0.86, 0.66), pines=[('small', 63, 31), ('low', 54, 32)], hill=[(0, 34), (6, 33), (12, 34.4), (18, 35.4), (25, 36.4)],
        shore=43.5, reach=14, lines=(0.7, 1.6),
        folk=[(8, 61, 11), (21, 59, 10), (31, 56, 9)], step=3, dog=[(39, 60), (51, 54)], clouds=False),
}

# the surfers' walk: steps out from their place at each pose, and the wave's reach, 0..1
WALK = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0] + [0] * 8


def leg_pose(q):
    """Their legs at pose q of their own walk: a stride in frame 0, unlike feet with each step, both feet down while they stand."""
    if q < 2 or q > 29:
        return 0
    return (1, 2, 1, 0)[q // 2 % 4] if q < 9 else (2, 1, 0, 1)[q // 2 % 4] if 16 <= q < 23 else 1


def reach(p):
    """How far the sheet of water has run up the sand at pose p, 0..1."""
    return float(ease((p - 3) / 10) if p < 15 else 1 - ease((p - 15) / 13))


def edge(P, p):
    """The row of the water's edge in every column at pose p: a slanting line of unlike lobes that grow as it runs out."""
    a = reach(p)
    x = XX[0]
    rest = P['shore'] + 0.045 * (32 - x) + 1.6 * (vn(x, 0 * x, 9, 5) - 0.5)
    far = P['reach'] * (0.86 + 0.004 * (32 - x)) + P['reach'] * 0.24 * (vn(x + 3, 0 * x, 11, 8) - 0.5)
    return np.round(rest + a * far)


def dog_at(P, p):
    """The dog at pose p: (x, foot row, pose, facing left, splash)."""
    (xa, ya), (xb, yb) = P['dog']
    stride = ('stretch', 'land', 'gather')
    run = xb - xa
    if p < 6:                                             # out, from its place in frame 0
        u, left = (p + 1.2) / 7.2, False
    elif p < 11:
        return xb, yb, 'skid' if p < 9 else 'gather', p > 8, p < 10
    elif p < 17:
        u, left = 1 - (p - 10) / 6.5, True
    elif p < 19:
        return xa, ya, 'gather', True, False
    elif p < 29:                                          # waits beside them while the water is in
        pose = 'turn' if p in (24, 25) else ('stand', 'wag')[p // 3 % 2]
        return xa + 3 * (pose == 'turn'), ya, pose, p < 24, False
    else:
        u, left = (p - 30) / 14, False
    return int(round(xa + run * max(0, u))), int(round(ya + (yb - ya) * max(0, u))), stride[p % 3], left, True


_STILL = {}


def still(art):
    """The parts that never change: sky, far hill, islet, the sea's ground tone and the sand's mirror of the sky."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    hor = P['hor']
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    gx, gy, gr, up = P['glow']
    glow = up * np.exp(-((XX - gx) / gr) ** 2 - ((YY - gy) / (0.34 * gr)) ** 2)
    s = s + glow * (YY > (0 if art else 28))
    im = colours('bc_tofino_sky', whole(np.clip(s, 0, 10), 4))
    if P['clouds']:
        for cx, cy, half, deep, seed in ((20, 5, 15, 2.6, 1), (8, 10, 12, 0, 2), (33, 12, 8, 0, 3)):
            u = (XX - cx) / half
            y0 = np.round(cy - 0.05 * (XX - cx) * (deep > 0))
            on = (np.abs(u) < 1) & (YY <= y0) & (YY > np.round(y0 - np.maximum(1, deep * (1 - u ** 2) * (0.75 + 0.6 * vn(XX, 0 * XX, 5, seed)))))
            im[on] = colours('bc_tofino_sky', whole(np.where(YY >= y0, s + 2.4, s - 1.0), 2))[on]
    hill = (YY >= np.round(np.interp(XX, *zip(*P['hill'])))) & (XX <= P['hill'][-1][0])
    im[hill] = rgb('#A0648C')
    # the sand: the sky upside down, with the glow under its own place, and ragged level bars of damp sand
    m = np.interp(YY, [r for r, _ in P['sand']], [v for _, v in P['sand']])
    m = m + 1.5 * np.exp(-((XX - gx - 3) / 13) ** 2) * np.clip((64 - YY) / 30, 0, 1)
    sand = colours('bc_tofino_sky', whole(np.clip(m, 0, 9.4), 3)) * ((0.95, 0.92, 0.97) if art else (0.91, 0.87, 0.94))
    near = np.clip((YY - hor - 8) / 34, 0, 1)
    bars = vn(XX * (0.22 - 0.10 * near), YY, 1.3, 31)
    damp = sand.copy()
    damp[bars > 0.70] = (sand * 0.55 + np.array(rgb('#8C4880')) * 0.45)[bars > 0.70]
    rock, rocky = islet(P)
    _STILL[art] = im, sand, damp, rock, rocky
    return _STILL[art]


def mirror(im, F, foot, strength, reach_, wob, where, tint='#80408C', most=0.42):
    """Lay a figure's reflection: F = (picture, mask) turned over about row `foot`, fading over reach_ rows and broken by
    sideways slips of whole pixels; only where `where` is set."""
    pic, on = F
    for r in range(foot + 1, N):
        src = 2 * foot + 1 - r
        a = strength * (1 - (r - foot) / reach_)
        if src < 0 or a <= 0.04:
            break
        dx = wob(r)
        row, m = np.roll(pic[src], dx, 0), np.roll(on[src], dx) & where[r]
        a = round(a * 8) / 8
        im[r][m] = im[r][m] * (1 - a) + (row[m] * (1 - most) + np.array(rgb(tint)) * most) * a


def frame_at(p, art):
    P = PLAN[art]
    sky, sand, damp, rock, rocky = still(art)
    hor = P['hor']
    im = sky.copy()
    e = edge(P, p)
    rest = edge(P, 0)
    wet = YY <= e                                         # under the thin water the mirror is clean
    beach = YY > hor
    im[beach] = np.where(wet[..., None], sand + (np.array(rgb('#FFD8D0')) - sand) * 0.16, damp)[beach]
    # the sea: violet, darker toward us, opening into the sheet
    foot = np.round(np.interp(XX[0], (0, 63), (P['shore'] - 1.0, P['shore'] - 3.0)))
    sea = beach & (YY <= foot)
    d = YY - hor
    deep = max(2, P['shore'] - hor)
    tone = 5.4 - 3.0 * np.clip(d / deep, 0, 1) + 0.8 * np.exp(-((XX - 8) / 14) ** 2) + 1.2 * (vn(XX * 0.25, YY, 1.2, 12) - 0.5)
    im[sea] = colours('bc_tofino_sea', whole(np.clip(tone, 0, 10), 2))[sea]
    # surf: each line rolls to the place of the one before it
    for i in range(4):
        u = i + p / BEATS
        a, g = P['lines']
        top = hor + 0.6 + a * (g ** u - 1) / (g - 1) * (1.15 if art else 1.0)
        line = np.round(top + 0.9 * (vn(XX[0] + 17 * i, 0 * XX[0], 22, 40) - 0.5) * u / 2)
        back = (YY > line) & (YY <= line + round(0.5 * u)) & sea
        im[back] = colours('bc_tofino_sea', np.array(1.6))
        lit = vn(XX + round(7 * u), 0 * XX, 8, 50)
        crest = (YY == line) & sea & (lit > 0.66 - 0.16 * u)
        ends = (lit < 0.76 - 0.16 * u)
        im[crest] = colours('bc_tofino_foam', np.where(ends, 2.2 + 1.0 * u, min(9.0, 4.8 + 1.3 * u)))[crest]
    under = (YY == foot + 1) & (YY <= e)                   # the last low step of white water
    im[under] = colours('bc_tofino_foam', whole(6.0 + 2.0 * (vn(XX, YY * 0, 3, 61) > 0.5)))[under]
    # the sheet's lacy edge, bright as it runs up and thin as it drains
    lace = 9.0 if p <= 15 else float(np.interp(p, (16, 18, 20, 27, 31), (7.5, 6.0, 5.0, 5.0, 8.5)))
    rim = YY == e
    im[rim] = colours('bc_tofino_foam', lace - 2.0 * (vn(XX, 0 * XX, 2.2, 63) < 0.4))[rim]
    holes = (YY == e - 1) & (vn(XX, 0 * XX, 3.1, 64) > 0.45) & (e > rest + 2)
    im[holes] = colours('bc_tofino_foam', np.array(lace - 4.6))
    if p > 15:                                            # the line of foam it leaves at its highest place, fading
        top = edge(P, 15)
        a = round(4 * (1 - (p - 15) / 13)) / 4
        left = (YY == top) & (YY > e) & (vn(XX, 0 * XX, 2.2, 63) > 0.3)
        if a > 0:
            im[left] = im[left] * (1 - a) + colours('bc_tofino_foam', np.array(7.6)) * a

    slip = (0, 0, 1, 1, 0, 0, -1, -1)
    mirror(im, (rock, rocky), P['islet'][1], 0.74, 25 if art else 17, lambda r: slip[r % 8], beach, '#6C3878', 0.72)
    im[rocky] = rock[rocky]
    x0 = int(P['islet'][0])
    foamy = (YY == P['islet'][1] + 1) & (XX >= x0 - 1) & (vn(XX, 0 * XX, 2.6, 70) > 0.42)
    im[foamy] = colours('bc_tofino_foam', np.array(6.4))

    # everyone on the sand, far to near
    things = []
    x, y, pose, left, splash = dog_at(P, p)
    D = np.zeros((N, N, 3)), np.zeros((N, N), bool)
    lay_rows(D, DOG[pose], x, y - (pose == 'gather' and splash), COAT, left)
    things.append((y, D, 0.45, 8))
    for i, (fx, fy, tall) in enumerate(P['folk']):
        F = np.zeros((N, N, 3)), np.zeros((N, N), bool)
        q = (p - i) % BEATS                               # they do not walk in step
        out = min(P['step'], round(WALK[q] * P['step'] / 4))
        yy = fy - out
        surfer(F, fx + out // 2, yy, tall, i, leg_pose(q))
        things.append((yy, F, 0.66, 17 if art else 11))
    things.sort(key=lambda q: q[0])
    for y_, F, a, far in things:
        mirror(im, F, y_, a, far, lambda r: (r // 2) % 3 == 2, beach)
    for y_, F, a, far in things:
        im[F[1]] = F[0][F[1]]
    if splash:                                            # water thrown up behind the dog
        side = 1 if left else -1
        base = x + (10 if left else 1)
        for dx, dy in ((0, 0), (2, -1), (3, 0), (4, -2)) if pose != 'gather' else ((1, 0), (3, -1)):
            q = base + side * -dx * -1, y + dy
            if 0 <= q[0] < N and not D[1][q[1], q[0]]:
                im[q[1], q[0]] = rgb('#FFE8D0')
    return im


def surfer(F, x, foot, tall, who, legs):
    """One surfer with a board: 0 holds it upright at the left side, 1 under the left arm with its tail up behind the shoulder,
    2 under the right arm with its nose up and forward."""
    body = (BODY if who == 2 else HOLDING)[tall]
    wide = len(body[0])
    rows = body + (SMALL_LEGS[legs][10 - tall:] if wide == 4 else LEGS[wide][legs])
    ink, b = FOLK[who], BOARDS[who]
    top = foot - len(rows) + 1
    w = 4 if tall > 11 else 3
    if who == 0:
        up = UPRIGHT[tall]
        lay_rows(F, up, x - w, top - 3 + len(up) + (tall < 12), dict(zip('Lbd', b)))
    elif who == 1:
        lay_board(F, x - w - 2 - (w < 4), top + (w > 3), tall - 1, 0.34, b, w)
    else:
        lay_board(F, x + wide + 3, top - 1, tall - 1, -0.45, b, w)
    lay_rows(F, rows, x, foot, ink)
    y = top + tall // 2 - 1                               # the arm round the board, and the hand
    if who == 2:
        arm = ((wide, 0, 'k'), (wide + 1, 1, 's'))
    elif who == 0:
        arm = ((0, -1, 'r'), (0, 0, 'k'), (-1, 1, 's'))
    else:
        arm = ((0, -1, 'r'), (0, 0, 'k'), (-1, 0, 'k'), (-2, 1, 's')) if tall > 10 else ((-1, -1, 'r'), (-1, 0, 'k'), (-2, 0, 'k'), (-3, 1, 's'))
    for dx, dy, ch in arm:
        F[0][y + dy, x + dx], F[1][y + dy, x + dx] = rgb(ink[ch]), True


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'beach')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('bc_tofino_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for ink in FOLK + [COAT] for c in ink.values()} | {c for b in BOARDS for c in b}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
