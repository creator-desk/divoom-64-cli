"""stone-forest: Stone Forest, a design of Wild Places (undated).

The picture. A city of limestone in Madagascar, early in the morning: knife-edged grey blades,
fluted by rain, in ranks of unlike height, with the low sun from the left catching each one's
edge in cream and apricot and leaving its other side in cool slate and violet. Two tall
clusters stand at the sides; between them a canyon brims with green forest and winds away
behind the blades, with two bottle trees standing out of it and a band of mist at its far bend.
Beyond, rank after rank of spires fades into mauve haze under a clear, pale sky. One block is
broken off flat, in three uneven slabs.

The loop, 48 frames at 200 ms (9.6 s). Four sifakas, white with brown caps, dark faces and
long tails, each 7 px tall sitting and at most 9 px either way in the air, cross the canyon from a spire to the flat
block. The first sits, looks round, gathers itself and leaps; a second follows, then a mother
with a baby on her back. The last one climbs a spire farther off, looks down, scratches its
head, and makes the longest leap of all, past the others' spire: it only just gets there and
wobbles with its tail up while two of them watch. They climb down out of sight, and another
comes up to the first one's place as the loop joins. The mist slides along the canyon once.

Flicker. White on a darker rock is the trap. A leap's poses are held 2, 1, 2 and 1 frames, so a
pixel that a head, a gap and a limb cross in turn takes at least three frames to go on, off and
on again. The leaps start seven frames or more apart.

The face. The clock and date sit on the pale sky; every tip between x 10 and 54, and every leap,
stays at row 28 or below. The art version lifts the ranks nine rows, with higher spires behind
and more of the canyon in front.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wild_kit as wk  # noqa: E402
from wild_kit import N, mix, noise, vnoise, smoothstep  # noqa: E402

SLUG = 'stone-forest'
FRAMES = 48
SPEED = 200
META = {"title": "Stone Forest", "category": "nature",
        "description": "White sifakas leap between razor-sharp limestone spires above a green "
                       "canyon in Madagascar. #madagascar #lemur #pixelart"}

STOPS = [(0, '#A4C6EC'), (12, '#BAD4F0'), (24, '#D6E2EE'), (32, '#F4E2D0'), (42, '#FFDDB4'), (63, '#FFDDB4')]

# limestone: violet clefts, slate, silver, then the low sun's apricot and cream
ROCK = ['#1E1A46', '#2E2B5E', '#444572', '#5E6388', '#7E859F', '#A0A6B8', '#C4C1C6', '#E6CCBA', '#FAD3A4',
        '#FFE7BE', '#FFF6DE']
LEAF = ['#0C2E3A', '#114838', '#1C6A38', '#35903C', '#62B43E', '#9AD24A', '#D4EA72']
HAZE = '#B8A0C0'
HAZE2 = '#8E7CAC'


def tone(cols, s):
    s = max(0.0, min(len(cols) - 1.0, s))
    i = min(len(cols) - 2, int(s))
    return mix(cols[i], cols[i + 1], s - i)


# ---- the rock

def blade(f, ax, ay, wl, wr, seed, lean=0.0, reach=26.0, flat=0, air=0.0, drop=0.0, base=N, mask=None,
          power=0.8, haze=HAZE):
    """One blade of limestone, its tip at (ax, ay), spreading to wl and wr either side `reach`
    rows down. The low sun is to the left: the left face is lit, its edge brightest, and the
    right one lies in cool shade, with a groove or two cut by the rain in each. flat: a broken
    top that many pixels wide. drop: steps darker all over."""
    for y in range(max(0, ay), base):
        d = y - ay
        t = min(1.5, (d + 0.4) / reach)
        c = ax + lean * d
        j1 = 0.9 * (noise(1, (y + seed) // 3, seed) - 0.5) if d > 2 else 0
        j2 = 0.9 * (noise(2, (y + seed * 2) // 4, seed + 3) - 0.5) if d > 2 else 0
        xl = c - wl * t ** power + j1
        xr = c + flat + wr * t ** power + j2
        x0, x1 = math.floor(xl + 0.5), math.floor(xr + 0.5)
        if ax < 4 and d > 2:
            x0 = min(x0, 0)
        ridge = c + flat * 0.45 + (wr - wl) * 0.12 * t + 0.7 * math.sin(d * 0.3 + seed)
        deep = smoothstep(d / 36.0)
        for x in range(x0, x1 + 1):
            if not 0 <= x < N:
                continue
            u = x - int(lean * d)                                  # the rain's grooves run with the blade
            g, start = noise(u // (2 if x1 - x0 > 7 else 1), 7, seed), 3 + 9 * noise(u, 8, seed)
            if x <= ridge or (d < 1 and flat):
                s = 8.1 - 4.2 * deep
                if x == x0:
                    s += 1.2
                elif g > 0.62 and d > start:
                    s -= 2.2
                elif x + 1 > ridge and x1 - x0 > 4:
                    s -= 0.7
                if d < 3:
                    s += 0.8
            else:
                s = 4.2 - 2.3 * deep
                if x == x1 and x1 - x0 > 2:
                    s -= 1.2
                elif g > 0.66 and d > start:
                    s -= 0.9
                elif g < 0.28 and d > 2:
                    s += 0.9
            col = tone(ROCK, round((s - drop) * 2) / 2)
            f[(x, y)] = mix(col, haze, air) if air else col
            if mask is not None:
                mask.add((x, y))


def massif(f, ax, ay, w, seed, n=4, **kw):
    """A blade with smaller ones broken from its flanks, at uneven heights."""
    blade(f, ax, ay, w * 0.5, w * 0.5, seed, **kw)
    kw = dict(kw, flat=0)
    for i in range(n):
        side = -1 if i % 2 == seed % 2 else 1
        off = side * w * (0.28 + 0.34 * noise(i, 2, seed))
        dy = int(3 + abs(off) * 1.5 + 8 * noise(i, 3, seed) + i * 3)
        blade(f, ax + off, ay + dy, max(1.5, w * (0.15 + 0.14 * noise(i, 4, seed))),
              max(1.5, w * (0.17 + 0.16 * noise(i, 5, seed))), seed + 11 * (i + 1),
              **dict(kw, lean=0.12 * (noise(i, 6, seed) - 0.5), reach=12 + 10 * noise(i, 7, seed)))


def rank(f, tops, seed, air, drop=0.0, haze=HAZE):
    """A far rank: each (x, row of the tip, width) a blade, some with a lower one at its flank."""
    for i, (x, y, w) in enumerate(tops):
        k = 0.35 + 0.3 * noise(i, 1, seed)
        kw = dict(air=air, drop=drop, haze=haze)
        blade(f, x, y, w * k, w * (1 - k), seed + 7 * i, lean=0.2 * (noise(i, 3, seed) - 0.5),
              reach=11 + 5 * noise(i, 4, seed), power=0.95, flat=2 if noise(i, 5, seed) > 0.8 else 0, **kw)
        if w > 6:
            blade(f, x + (1 if noise(i, 6, seed) > 0.5 else -1) * w * 0.4, y + 4 + int(4 * noise(i, 7, seed)), w * 0.25,
                  w * 0.25, seed + 5 * i, reach=9, **kw)


def crown(f, cx, cy, r, seed, far=0.0, dim=0.0):
    """One tree's rounded crown, lit from the upper left, with the dark of the forest under it."""
    rx = r * 1.25
    for y in range(math.floor(cy - r), math.ceil(cy + r) + 2):
        for x in range(math.floor(cx - rx - 1), math.ceil(cx + rx) + 2):
            dx, dy = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / r
            d = math.hypot(dx, dy)
            if not (0 <= x < N and 0 <= y < N) or d > 1.0 + (0.9 / r if dy > -0.2 else 0):
                continue
            s = 0.6 if d > 1 else 3.0 - 1.4 * dx - 2.4 * dy + 0.8 * (noise(x, y, seed) - 0.5)
            f[(x, y)] = mix(tone(LEAF, round(max(0.2, s - dim))), '#B9C9BC', far)


EDGES = [(50, 28, 44), (53, 26, 43), (56, 23, 45), (60, 18, 49), (64, 13, 53), (70, 8, 57)]


def canyon(y):
    """The canyon floor's left and right edges at row y of the face."""
    for (y0, a0, b0), (y1, a1, b1) in zip(EDGES, EDGES[1:]):
        if y <= y1:
            t = (y - y0) / (y1 - y0)
            return a0 + (a1 - a0) * t, b0 + (b1 - b0) * t
    return EDGES[-1][1:]


def forest(f, far):
    """The canyon's forest, crown by crown from the far bend (row `far`) to our feet."""
    t, i = 0.0, 0
    while t < 1.12:
        y = far + (64 - far) * t
        xl, xr = canyon(50 + 14 * t)
        r = 1.5 + 2.0 * t
        for x in range(int(xl), int(xr) + 1):
            for yy in range(int(y), int(y + r) + 1):
                if 0 <= yy < N:
                    f[(x, yy)] = LEAF[0]
        x = xl + 2 * noise(i, 1, 9)
        while x < xr:
            shade = max(0.0, 1 - (x - xl) / (0.5 * (xr - xl)))        # under the left wall
            crown(f, x, y + 1.6 * (noise(i, 2, 9) - 0.5), r * (0.75 + 0.5 * noise(i, 3, 9)), i,
                  0.35 * max(0, 1 - t * 2.4), 2.0 * shade)
            x += r * (2.1 + 0.7 * noise(i, 4, 9))
            i += 1
        t += r * 1.25 / (64 - far)


# a fat-trunked tree, pale bark in the sun, with a small flat crown
BOTTLE = ["..ghG..gG.",
          ".ghhGGgGGd",
          ".dGGd.dGd.",
          "....b.bd..",
          "...lb.b...",
          "...ltbm...",
          "...lttm...",
          "..llttm...",
          "..ltttmm..",
          "..ltttmm..",
          "..ltttmm..",
          "..ltttmm..",
          "...lttm..."]
# a younger one, its crown lopsided
SAPLING = ["..ghG..",
           ".ghGGd.",
           ".dGd.Gd",
           "...bb..",
           "..lt...",
           "..ltm..",
           "..ltm..",
           "..ltm..",
           "..ltm..",
           "...tm.."]
BOTTLE_C = {'g': '#C8EA6A', 'G': '#62B43E', 'h': '#E6F48A', 'd': '#1C6A38', 'b': '#84647A', 'l': '#FFE9C4', 't': '#D2AC94',
            'm': '#86648A'}


def tree(f, x, y, far, rows=BOTTLE):
    """A bottle tree standing out of the forest, the green round it deeper."""
    for j in range(len(rows) - 3):
        for i in range(len(rows[0])):
            q = (x + i, y + j)
            if q[1] > far + 1:
                f[q] = mix(f[q], LEAF[0], 0.6)
    wk.sprite(f, x, y, rows, BOTTLE_C)


# ---- the sifakas: white, with a dark face and a long tail, all seen from the side

FUR = {'W': '#FFFFFF', 'V': '#C0BAE4', 'C': '#80492E', 'K': '#1E1630', 'E': '#F0B45C', 'H': '#33264A', 'T': '#FAF7FF',
       'B': '#FFF6E6', 'S': '#7C72A6'}
SHADED = '#463C78'                  # laid over the rock between its limbs in the air
# each pose's rows, the column of its feet, and how many rows hang below them (its tail). A brown
# cap, a pale brow, a small dark face with a lit eye, dark hands and feet; rock shows between the
# limbs, a little shaded ('s') in the air. 'b' is its back and 'v' its front: whichever is
# away from the sun, on the right, is lilac
POSES = {
    'sit': (["..CCWW.",
            "..WWEK.",
            "...WKK.",
            "..bWv..",
            "..bWVW.",
            ".TbWVWv",
            "T.bHWVH",
            "T......",
            "T......",
            ".T....."], 4, 3),
    'look': (["..WWCC.",
             "..KEWW.",
             "..KKW..",
             "..bWv..",
             "..bWVW.",
             ".TbWVWv",
             "T.bHWVH",
             "T......",
             "T......",
             ".T....."], 4, 3),
    'down': ([".......",
             "..CC...",
             ".CCWWW.",
             "..bWEK.",
             "..bWKKv",
             ".TbWVWv",
             "T.bHWVH",
             "T......",
             "T......",
             ".T....."], 4, 3),
    'scratch1': (["..CCWWH",
                 "..WWEKW",
                 "...WKKW",
                 "..bWWv.",
                 "..bWVW.",
                 ".TbWVWv",
                 "T.bHWVH",
                 "T......",
                 "T......",
                 ".T....."], 4, 3),
    'scratch2': (["..CCWW.",
                 "..WWEK.",
                 "...WKKH",
                 "..bWWWv",
                 "..bWVW.",
                 ".TbWVWv",
                 "T.bHWVH",
                 "T......",
                 "T......",
                 ".T....."], 4, 3),
    'crouch': (["....CCWW",
               "....WWEK",
               "..bWWWKK",
               ".bWWWv..",
               "TbWVWWv.",
               "T.WvH.WH",
               "T.......",
               ".T......"], 4, 2),
    'push': (["....CCWW.",
             "....WWEK.",
             "....bWKK.",
             "...bWWWWH",
             "T..bWvs..",
             ".TTWWv...",
             "..WWsWv..",
             ".WvssWWH.",
             "HH......."], 4, 0),
    'rise': (["...CCWW.H",
             "...WWEKsW",
             "....WKKW.",
             "T..bWvss.",
             ".T.bWvsW.",
             ".T.bWvWsW",
             "..TbWWs.H",
             "....vWH.."], 4, 0),
    'high': (["T..CCWW.H",
             "T..WWEKsW",
             ".T..WKKW.",
             ".T.bWvss.",
             "..TbWvssH",
             "...bWvWW.",
             "...bWWss.",
             "....vWWs.",
             "......WWH"], 4, 0),
    'fall': (["TT.CCWW..",
             ".T.WWEKsH",
             ".T..WKKW.",
             ".T.bWvs..",
             "..TbWvs..",
             "...bWvW..",
             "...bWWsW.",
             "....vWssW",
             ".....H..H"], 4, 0),
    'land': (["T.CCWW..",
             "T.WWEK..",
             "T..WKK..",
             ".TbWWWWH",
             ".TbWv...",
             "..bWVWWv",
             "..WWH.vH"], 4, 0),
    'wobble': ([".TT......",
               "T..CCWW.H",
               "T..WWEK.W",
               "T...WKKW.",
               ".T.bWWv..",
               "..TbWv...",
               "...bWVWv.",
               "...HW..WH"], 4, 0),
}
# the baby on its mother's back: where its 2 x 3 pixels go in each of her poses
BABY = {'sit': (1, 3), 'crouch': (1, 1), 'push': (2, 2), 'rise': (2, 3), 'high': (2, 2), 'fall': (2, 3), 'land': (1, 2)}


def scenery(art):
    """Everything that stands still, and each perch's own rock (for whoever climbs behind it)."""
    U = -9 if art else 0                                  # the art version's ranks stand higher
    far = 50 + int(U * 0.7)                               # the row where the canyon bends out of sight
    mA, mB, mZ = set(), set(), set()
    f = {(x, y): wk.sky_colour(STOPS, y) for y in range(N) for x in range(N)}
    rank(f, [(1, 20, 7), (12, 29, 8), (16, 31, 5), (21, 29, 10), (27, 30, 9), (31, 28, 12), (37, 30, 10), (42, 29, 10),
             (49, 30, 8), (56, 24, 7)] if not art else
         [(1, 10, 7), (10, 18, 7), (14, 22, 6), (20, 13, 8), (24, 19, 7), (29, 22, 6), (33, 17, 7), (37, 21, 6),
          (42, 12, 8), (45, 18, 7), (50, 22, 5), (53, 16, 7), (57, 19, 7)], 5, 0.58, 0.7)
    rank(f, [(9, 34 + U, 8), (15, 37 + U, 6), (19, 34 + U, 9), (27, 36 + U, 9), (32, 34 + U, 7), (37, 37 + U, 8),
             (42, 36 + U, 7), (46, 35 + U, 10), (52, 37 + U, 7), (56, 31 + U, 8)], 31, 0.42, 1.0, HAZE2)
    massif(f, 2, 9 + U, 12, 3, n=5, lean=0.05, reach=30)
    massif(f, 61, 4 + U + (6 if art else 0), 11, 8, n=5, lean=-0.04, reach=30)
    massif(f, 56, 27 + U, 7, 21, n=3, reach=24)
    blade(f, 17, 47 + U, 3, 3, 14, reach=16)
    massif(f, 23, 43 + U, 9, 12, n=4, reach=20, flat=1, mask=mA)
    massif(f, 10, 41 + U, 9, 17, n=4, reach=22, flat=1, mask=mZ)
    blade(f, 52, 45 + U, 1, 2, 29, reach=20, flat=4, mask=mB)
    blade(f, 47, 44 + U, 1, 1.5, 28, reach=20, flat=4, mask=mB)
    blade(f, 42, 45 + U, 2, 1.5, 26, reach=20, flat=4, mask=mB)
    blade(f, 40, 52 + U, 1.5, 2, 33, reach=14)
    for (x, y, w, d) in ((31, 43, 2.5, 1.2), (36, 41, 3, 1.0), (40, 45, 2, 1.2), (34, 46, 2.5, .8), (38, 47, 2, .7)):
        blade(f, x, y + U, w, w, 80 + x, reach=10, drop=d, air=0.12)
    forest(f, far)
    open_ = dict(f)
    tree(f, 33, far - 7, far)
    tree(f, 24, far - 2, far, SAPLING)
    behind = dict(f)
    blade(f, 25, far + 3, 2, 2.5, 66, reach=12, lean=-0.12)
    blade(f, 46, far + 5, 1.5, 2.5, 67, reach=12, lean=0.15)
    massif(f, 3, 52, 9, 41, n=3, reach=18)
    massif(f, 57, 54, 9, 47, n=3, reach=18)
    massif(f, 62, 49, 9, 52, n=3, reach=18)
    massif(f, 13, 56, 7, 55, n=2, reach=12)
    blade(f, 33, 60, 1.5, 2, 70, reach=8, flat=1)
    near = mA | mB | mZ
    veil = [q for q in f if f[q] == behind[q] == open_[q] and q not in near and 12 <= q[0] <= 45 and far - 6 <= q[1] <= far + 7]
    return f, {'A': mA, 'B': mB, 'Z': mZ}, veil, far


# where each one stands on the face: column of its feet, row of its feet
PERCH = {'A': (23, 42), 'Z': (10, 40), '1': (43, 44), '2': (49, 43), '3': (57, 44)}
HOLDS = (2, 1, 2, 1)                # frames each pose of an ordinary leap is held


def leap(k, start, end, poses, holds, rise):
    """A leap's held poses along one clean arc: [(frame, pose, x, y)]."""
    (x0, y0), (x1, y1) = PERCH[start], PERCH[end]
    n, out = len(poses), []
    for i, (p, h) in enumerate(zip(poses, holds)):
        t = (i + 1) / (n + 1)
        out.append((k, p, round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t - rise * 4 * t * (1 - t))))
        k += h
    return out


def at(k, pose, where, dy=0, dx=0, behind=False):
    x, y = PERCH[where]
    return (k, pose, x + dx, y + dy, where[0] if behind and where in 'AZ' else 'B' if behind else None)


ARC = ('push', 'rise', 'high', 'fall')
# (frame it starts, pose, x, y, the rock it is behind): each holds until the next; None: out of
# sight. '<' before a pose: it faces the other way
FIRST = [at(0, 'sit', 'A'), at(3, 'look', 'A'), at(5, 'crouch', 'A'), *leap(7, 'A', '1', ARC, HOLDS, 6.5),
         at(13, 'land', '1'), at(15, 'crouch', '2'), at(17, 'sit', '3'), at(23, 'sit', '3', 4, behind=True),
         (25, None), at(42, 'sit', 'A', 5, behind=True),
         at(44, 'sit', 'A', 2, behind=True), at(46, 'sit', 'A')]
SECOND = [at(8, 'sit', 'A', 5, behind=True), at(10, 'sit', 'A'), at(12, 'crouch', 'A'),
          *leap(14, 'A', '1', ARC, HOLDS, 6.5), at(20, 'land', '1'), at(22, 'sit', '2'), at(27, 'crouch', '3'),
          at(29, '<sit', '3'), at(44, '<sit', '3', 4, behind=True), (46, None)]
MOTHER = [at(15, 'sit', 'A', 5, behind=True), at(17, 'sit', 'A'), at(19, 'crouch', 'A'),
          *leap(21, 'A', '1', ARC, HOLDS, 6.5), at(27, 'land', '1'), at(29, '<sit', '2'),
          at(45, '<sit', '2', 4, behind=True), (47, None)]
LAST = [at(16, 'sit', 'Z', 5, behind=True), at(18, 'sit', 'Z'), at(21, 'down', 'Z'), at(24, 'scratch1', 'Z'),
        at(26, 'scratch2', 'Z'), at(28, 'scratch1', 'Z'), at(30, 'sit', 'Z'), at(32, 'crouch', 'Z'),
        *leap(34, 'Z', '1', ('push', 'rise', 'high', 'high', 'fall'), (2, 1, 2, 1, 2), 5.8),
        at(42, 'wobble', '1', 0, -2), at(44, 'land', '1', 0, -1), at(46, 'sit', '1'),
        at(48, 'sit', '1', 4, behind=True), (50, None)]


def when(track, k):
    """The step a track is in at frame k, round the loop."""
    best = None
    for kk in (k, k + FRAMES):
        for s in track:
            if s[0] <= kk:
                best = s if kk == k or kk < track[-1][0] else best
    return best


def draw(f, step, U, masks, baby=False):
    """One sifaka in its pose, hidden where it is behind its rock."""
    if not step or step[1] is None:
        return
    pose, x, y = step[1:4]
    rock = masks[step[4]] if len(step) > 4 and step[4] else ()
    low = PERCH['2'][1] + U + 1 if len(step) > 4 and step[4] == 'B' else 0     # the flat block hides all below its top
    way = -1 if pose[0] == '<' else 1
    pose = pose.lstrip('<')
    rows, foot, hang = POSES[pose]
    show = len(rows) - (hang if rock else 0)              # behind a rock its tail is hidden too
    fur = dict(FUR, v=FUR['V' if way > 0 else 'W'], b=FUR['W' if way > 0 else 'V'], s=None)
    px = {(i, j): fur[ch] for j, row in enumerate(rows[:show]) for i, ch in enumerate(row) if ch in fur}
    if baby and not rock:
        bx, by = BABY[pose]
        for (i, j, c) in ((0, 0, 'C'), (-1, 0, 'C'), (0, 1, 'B'), (-1, 1, 'K'), (0, 2, 'B'), (-1, 2, 'B'), (1, 0, 'S'),
                          (1, 1, 'S'), (1, 2, 'S')):
            if c != 'S' or (bx + i, by + j) in px:
                px[(bx + i, by + j)] = FUR[c]
    for (i, j), c in px.items():
        q = (x + way * (i - foot), y + U + j - (len(rows) - 1 - hang))
        if q in rock or low and q[1] > low:
            continue
        if 0 <= q[0] < N and 0 <= q[1] < N:
            f[q] = mix(f[q], SHADED, 0.5) if c is None else c


MIST = '#FBEDE4'


def mist(x, y, k, far):
    """How thick the canyon's mist is: a wide, soft band that slides along it once a loop."""
    u = k / FRAMES
    band = math.exp(-((y - far - 0.5 + 1.2 * math.sin(x * 0.22)) / 2.6) ** 2)
    w = 0.5 + 0.3 * math.sin(2 * math.pi * (x / 19.0 - u) + y * 0.35) + 0.16 * math.sin(2 * math.pi * (x / 9.0 - u) - y * 0.6 + 1)
    return band * max(0.0, w)


def compose(art):
    """The picture's frames: {(x, y): colour} for every pixel."""
    U = -9 if art else 0
    still, masks, veil, far = scenery(art)
    out = []
    for k in range(FRAMES):
        f = dict(still)
        for (x, y) in veil:
            a = mist(x, y, k, far)
            if a > 0.03:
                f[(x, y)] = mix(f[(x, y)], MIST, min(0.9, 1.05 * a))
        for tr in (FIRST, SECOND, MOTHER, LAST):
            draw(f, when(tr, k), U, masks, tr is MOTHER)
        out.append(f)
    return out


def paint(v):
    frames = compose(v.art)
    still, moving = wk.still_and_moving(frames)
    for (x, y), c in still.items():
        v.back.put(x, y, wk.C(c))
    if not v.art and any(wk.near_calm(*q) for f in moving for q in f):
        raise ValueError('pixels change beside the clock')
    v.anim('motion', moving, role='anim', lit=False)


if __name__ == '__main__':
    rows = [wk.sky_colour(STOPS, y) for y in range(34)]
    _, problems, code = wk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, skies={'pale morning': STOPS},
                                 keep=sorted(set(rows) | set(FUR.values()) | set(BOTTLE_C.values())),
                                 background={"gradient": [STOPS[0][1], STOPS[2][1]]})
    wk.review(SLUG, face_keys=(1, 11, 22, 38), art_keys=(1, 11, 22, 38))
    wk.finish(problems, code)
