"""dominoes, "Dominoes": a sidewalk domino game on a folding table under a mango tree, for Games IV: Game Night (2027-09-16, 18:00).

The picture. We are the near player at a sidewalk domino game in the afternoon, sitting in the green shade of a mango tree. Across
the street stands a sunlit coral stucco wall with a teal louvred shutter at the right, its pavement and kerb running level across the
panel; our side of the street lies in shade. The tree's dark trunk rises at the left edge; its canopy runs along the top, with fans of
long, narrow, pointed mango leaves drooping from it and a few mangoes hanging on long stalks, green-gold at the shoulder and ripening
to orange with a red blush. A small plain radio, a mint box with a round-holed speaker grille and no dial, name or numbers, hangs by its
handle from a low limb; a faint light at its grille comes and goes with the tune. The game stands on a folding card table: a level
blue-grey top with an aluminium rim and, on the face, two symmetrical legs. Our opponent, an older neighbour with grey hair and dark
skin in a mustard shirt, sits across the table on a red crate (its front and his shins show under the table on the face). Our right
hand comes in from the bottom edge in a lilac sleeve. On the art a small cup of coffee stands on its saucer at our corner.

The game, as played. A double-six set: 28 tiles, each with a centre line and two ends of 0 to 6 pips (here ivory faces with black
pips and dark ebony backs, as the "sandwich" bone-and-ebony tiles). Two play the Block game: seven tiles each, stood on edge with their
faces to their owner and their backs out; the other fourteen lie face down at the side as the sleeping tiles, the boneyard, and are not
drawn from in the Block game. The highest double held opens; a double is laid crosswise, the other tiles end to end, and every tile
played must match the open end it touches (Wikipedia, "Dominoes": the double-six set, the line of play, doubles laid crosswise, the
Block and Draw games, seven tiles each for two, the sleeping tiles and the wash; Wikipedia, "Block game"). Here the 6-6 and 5-5 are
asleep, so our 4-4 is the highest double held and opens. Our seven: 4-4, 4-3, 0-3, 2-3, 3-3, 0-4, 2-2. The line: we slap 4-4 crosswise
in the middle; he answers 2-4 on its left end (4 touches 4); we play 4-3 on the right end (4 touches 4); he plays 0-2 on the left end
(2 touches 2). The line then reads 0-2, 2-4, [4-4], 4-3. Pips: only 0, 2, 3 and 4 show. 2 and 3 are diagonals and 4 is the full
square pattern, so no pair of pips stands level alone like eyes.

Scale. A card table of about 86 cm comes out 52 px across its near edge on the face, about 60 px a metre. The tiles are hand-set:
5 x 9 px on the face and 7 x 13 on the art, about three times their true 25 x 50 mm, so that every pip sits in its own square with
ivory round it and the centre line shows. The people and the table keep the table's scale. The street and the wall are painted level
behind the table, not cast through the camera. The art comes about 1.5 times closer: the table runs off both sides, the far player is
seen from the chest up, and our own standing tiles are below the panel's bottom edge.

The story, once a loop (48 frames at 200 ms on the shared three-frame beat, 32 poses). The loop is one short hand, cut short and in
time-lapse. Pose 0: our hand is raised with the 4-4 pinched at the fingertips, our six other tiles standing before us, his seven backs
standing before him, the sleeping tiles heaped at the left. Poses 1-3: the hand comes down and the double is slapped crosswise in the
middle; the slap is the hand going flat over three poses, with no flash. Then 2-4 (his hand, pose 8), 4-3 (ours, pose 11), 0-2 (his,
pose 15). From pose 16 the line rests; the rest of the hand is skipped. Poses 17-20: the four line tiles are turned face down, one a
pose; from pose 20 our stand is laid face down, one tile a pose, and his stand and the sleeping tiles are pushed into the middle. Poses
21-29: the wash, both hands stirring the face-down heap, the tiles shifting a pixel or two every second pose. Poses 25-30: seven tiles
are drawn back to his stand, fourteen to the sleeping heap and six to ours, one a pose, stood up. Poses 30-31: our hand takes one more
tile from the heap and lifts it, and it is the 4-4 again. So the loop closes on the draw: the wash shuffles the tiles but each loop
deals us the same seven back, which a real wash would not. The art's loop starts at pose 16, the whole line on the table, the face's
at pose 0 with the double in hand. Nothing blinks faster than twice a second, and the leaves and light stay still.

The face: the clock and date on the sunlit coral wall between the canopy's leaf fans, which are cut back clear of the text; nothing at
x 10-54 above row 28 changes.

Helpers: Tones (a painting kept as ramp and step per pixel), PLAN (each version laid out in pixels), street, tree, table, PIPS,
tile_rows, flat, standing_face, standing_back, OURS and the timeline (LAID, FLIP, OUR_DOWN, GATHER, OUR_UP), the wash (wash_tiles,
heap_places, wash_at), radio, cup, far_player, the hands (NEAR_HAND, FAR_HAND, sleeve, near_path, far_path, far_left, far_arms)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dominoes'
FRAMES, SPEED = 48, 200
META = {"title": "Dominoes", "category": "creative",
        "description": "A sidewalk domino game in the green shade of a mango tree: the opening double is slapped down on a folding "
                       "table, the line grows, and the tiles are washed and drawn again while a little radio plays. "
                       "#gamenight #dominoes #pixelart"}
TEXT = ('#0E2618', '#5A1A0C')          # clock in deep leaf green, date in deep brick, on the sunlit wall across the street

pk.register_ramps({
    # across the street: a sunlit coral stucco wall, its pavement and the street in sun
    'gn_dominoes_wall': pk.make_ramp(['#4E2C2C', '#844A44', '#B86E5E', '#DE9C84', '#F2C2A6', '#FFE4CE']),
    'gn_dominoes_street': pk.make_ramp(['#1E2024', '#383A3E', '#5C5C5E', '#868480', '#B2ACA2', '#DED6C6']),
    'gn_dominoes_shutter': pk.make_ramp(['#0C2222', '#163C3A', '#245A54', '#367C72', '#5AA294', '#90CABA']),
    # our side: the pavement in the mango's green shade
    'gn_dominoes_shade': pk.make_ramp(['#0C1812', '#18281E', '#26382A', '#384C38', '#52664C', '#768A68']),
    # the mango tree: leaves, bark and fruit
    'gn_dominoes_leaf': pk.make_ramp(['#06140C', '#0E2614', '#183C1C', '#245626', '#3C7630', '#6EA048']),
    'gn_dominoes_bark': pk.make_ramp(['#140E0C', '#2A1E18', '#423028', '#5C463A', '#7A6250', '#9E866E']),
    'gn_dominoes_mango': pk.make_ramp(['#3A1410', '#7A2818', '#B8461E', '#E2782A', '#F4AE3C', '#FFDC74']),
    # the folding table: a blue-grey painted top on an aluminium frame
    'gn_dominoes_table': pk.make_ramp(['#10161E', '#1E2834', '#2E3C4C', '#425466', '#5C7082', '#8496A4']),
    'gn_dominoes_frame': pk.make_ramp(['#1A1E22', '#33393E', '#545A60', '#7A8086', '#A4AAAE', '#D2D6D6']),
    # the tiles: ivory faces, black pips
    'gn_dominoes_ivory': pk.make_ramp(['#3A342A', '#6C6456', '#A09684', '#CAC0AA', '#E8E0CA', '#FFFAEC']),
    'gn_dominoes_ebony': pk.make_ramp(['#0A0808', '#181412', '#28221E', '#3A322C', '#4E443C', '#665A50']),
    'gn_dominoes_pip': pk.make_ramp(['#08080A', '#16141A', '#28242A', '#3E383E', '#5A5258', '#7C7478']),
    # people: the far player, an older man in a mustard shirt; our own hand in a lilac sleeve
    'gn_dominoes_skin_far': pk.make_ramp(['#1E0E08', '#3E2014', '#64361E', '#8C512E', '#B07042', '#CC925E']),
    'gn_dominoes_skin_near': pk.make_ramp(['#2E1A10', '#5E3822', '#8E5A3A', '#B88058', '#D8A47A', '#F2C8A0']),
    'gn_dominoes_hair': pk.make_ramp(['#1E1E20', '#3A3A3C', '#5E5E5E', '#8A8884', '#B4B2AC', '#DEDCD4']),
    'gn_dominoes_shirt': pk.make_ramp(['#2A1E08', '#54400E', '#806218', '#AA8424', '#CCA640', '#EAC870']),
    'gn_dominoes_denim': pk.make_ramp(['#0E1220', '#1A2238', '#283450', '#3A4A6C', '#56688A', '#7E90AE']),
    'gn_dominoes_sleeve': pk.make_ramp(['#1C1228', '#33224A', '#4E366C', '#6C4E8E', '#9070B0', '#B89CD0']),
    # the radio and the crate he sits on
    'gn_dominoes_radio': pk.make_ramp(['#142420', '#263E36', '#3E5E50', '#5E8270', '#88AA94', '#BCD4BC']),
    'gn_dominoes_crate': pk.make_ramp(['#2A0A0C', '#541418', '#842026', '#B03034', '#D45048', '#F07E6A']),
})
(WALL, STREET, SHUTTER, SHADE, LEAF, BARK, MANGO, TABLE, FRAME, IVORY, EBONY, PIP, SKIN_F, SKIN_N, HAIR, SHIRT, DENIM, SLEEVE,
 RADIO, CRATE) = ('gn_dominoes_' + w for w in ('wall street shutter shade leaf bark mango table frame ivory ebony pip skin_far '
                                               'skin_near hair shirt denim sleeve radio crate').split())
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def colours(name, step):
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def vn(x, y, scale=4.0, seed=0):
    """Smooth noise in 0..1 over arrays of places."""
    x, y = np.broadcast_arrays(np.asarray(x, float) / scale, np.asarray(y, float) / scale)
    x0, y0 = np.floor(x), np.floor(y)

    def h(a, b):
        v = np.sin(a * 127.1 + b * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    return (h(x0, y0) * (1 - tx) + h(x0 + 1, y0) * tx) * (1 - ty) + (h(x0, y0 + 1) * (1 - tx) + h(x0 + 1, y0 + 1) * tx) * ty


class Tones:
    """A painting kept as ramp and step for each pixel, so that light and shade are laid on along each material's own ramp."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lift(self, on, by, only=None):
        on = on & (self.step >= 0)
        if only is not None:
            on &= np.isin(self.name, [self.index(n) for n in only])
        self.step[on] = np.clip(self.step + by, 0, 10)[on]

    def sprite(self, rows, x0, y0, legend, flip=False):
        """A hand-drawn sprite of letters, its top left at (x0, y0); legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def is_(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            im[on] = colours(name, np.floor(self.step * 2 + 0.5) / 2)[on]


def mask(rows, x0, y0):
    """The pixels a sprite covers."""
    on = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != '.' and 0 <= x0 + i < N and 0 <= y0 + j < N:
                on[y0 + j, x0 + i] = True
    return on


# ---- each version laid out in pixels. n: a tile half's pip field (3 or 5 px); the rows of the far wall's foot, the far kerb, our
# kerb; the table's far and near rows and its left and right columns at each; the far player's head; the stands; the line.

PLAN = {
    False: dict(n=3, wall_foot=27, kerb_far=30, kerb_near=35, top=37, near=55, far_l=10, far_r=53, near_l=6, near_r=57,
                legs=True, trunk=(0, 4), head=(45, 24), body='face', back_w=3, back_h=4, far_stand=(35, 33), our_stand=(8, 46),
                line_y=38, line_x=19, radio=(2, 14), pile=(8, 36, 0, 0), shutter=(56, 4, 63, 22)),
    True: dict(n=5, wall_foot=19, kerb_far=22, kerb_near=27, top=30, near=74, far_l=-2, far_r=65, near_l=-8, near_r=71,
               legs=False, trunk=(-3, 1), head=(42, 10), body='art', back_w=6, back_h=8, far_stand=(19, 22), our_stand=(4, 76),
               line_y=36, line_x=14, radio=(3, 12), pile=(-10, 32, 0, 0), shutter=(56, 0, 63, 16)),
}


def table_rows(P, y):
    """The table top's left and right columns on row y (a trapezoid in perspective, symmetrical)."""
    u = (y - P['top']) / max(1, P['near'] - P['top'])
    return P['far_l'] + (P['near_l'] - P['far_l']) * u, P['far_r'] + (P['near_r'] - P['far_r']) * u


# ---- the street behind, in sun, and the tree

def street(T, art):
    P = PLAN[art]
    wf, kf, kn = P['wall_foot'], P['kerb_far'], P['kerb_near']
    # the wall: sunlit stucco with broad soft patches and a faint wash of leaf shadow near the top
    st = 7.7 + 0.5 * (vn(XX, YY * 1.4, 6.0, 2) - 0.5) + 0.25 * (vn(XX, YY, 2.5, 5) - 0.5)
    T.put(YY <= wf, WALL, st)
    T.put(YY == wf, WALL, 6.2)                                     # its foot in a thin shadow
    x0, y0, x1, y1 = P['shutter']
    sh = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    T.put(sh, SHUTTER, 5.2)
    T.put(sh & ((YY - y0) % 2 == 1), SHUTTER, 4.0)                 # louvres
    T.put(sh & (XX == x0), SHUTTER, 6.6)
    T.put((XX == x0 - 1) & (YY >= y0) & (YY <= y1 + 1), WALL, 6.4)  # the frame's shadow
    T.put((YY == y1 + 1) & (XX >= x0 - 1) & (XX <= x1), WALL, 9.0)  # a pale sill
    # the far pavement in sun, its kerb, the street, our kerb
    T.put((YY > wf) & (YY < kf), STREET, 8.0)
    T.put(YY == kf, STREET, 9.2)
    T.put(YY == kf + 1, STREET, 5.0)
    road = 5.0 + 0.3 * (vn(XX * 0.4, YY * 2, 3.0, 7) - 0.5)
    T.put((YY > kf + 1) & (YY < kn), STREET, road)
    T.put(YY == kn, STREET, 6.8)
    # our pavement, in the mango's green shade, darker toward us, a few soft dapples of sun
    sd = 4.0 - 1.2 * (YY - kn) / (N - kn) + 0.4 * (vn(XX, YY * 1.6, 4.0, 3) - 0.5)
    T.put(YY > kn, SHADE, sd)


def tree(T, art):
    """The mango: a dark trunk at the left, the canopy along the top with long hanging leaves, a few mangoes on long stalks."""
    P = PLAN[art]
    a, b = P['trunk']
    trunk = (XX >= a) & (XX <= b + 0.8 * (YY > N - 12)) & (YY >= 0)
    T.put(trunk, BARK, 3.0 + 0.6 * (vn(XX * 2, YY * 0.3, 2.0, 9) - 0.5))
    T.put(trunk & (XX == b), BARK, 4.6)
    # a low limb from the trunk, the radio hung from it by its handle
    lx, ly = P['radio']
    for i in range(9):
        T.dot(b + i, ly - 1 - i * 0.55, BARK, 3.6 - 0.1 * i)
        T.dot(b + i, ly - i * 0.55, BARK, 2.4)
    # canopy: a band of overlapping leaf masses along the top, deeper at the corners
    depth = (3.0 if not art else 4.5) + (14 if not art else 10) * np.clip(np.abs(XX - 31.5) / 31.5 - 0.62, 0, 1) / 0.38
    depth = depth + 1.5 * (vn(XX, 0, 3.0, 4) - 0.5)
    can = YY < depth
    T.put(can, LEAF, 2.2 + 1.4 * vn(XX, YY, 3.0, 1))
    # mango leaves hang in loose fans from the canopy's edge: long, narrow and pointed, lit along the midrib near the stalk
    fans = ([(3, 5, 0), (8, 3, 0), (13, 6, 0), (16, 2, 0), (47, 2, 0), (51, 5, 0), (56, 3, 0), (61, 8, 0)] if not art else
            [(3, 6, 0), (10, 4, 0), (18, 3, 0), (27, 4, 0), (36, 2, 0), (45, 4, 0), (54, 6, 0), (60, 5, 0)])
    for k, (ax, ay, _) in enumerate(fans):
        # each fan droops: leaves leave the twig at most 45 degrees from straight down and bend further down along their length
        angles = [-42, -18, 6, 30] if k % 2 else [-30, -6, 20, 44]
        for j, ang in enumerate(angles):
            ln = (5 + (j + k) % 3) if not art else (7 + (j * 2 + k) % 4)
            r = math.radians(ang)
            seen = set()
            for i in range(2 * ln + 1):
                t = i / 2
                u = t / ln
                bend = r * (1 - 0.55 * u)
                x = ax + math.sin(bend) * t
                y = ay + math.cos(bend) * t
                q = (int(math.floor(x + 0.5)), int(math.floor(y + 0.5)))
                if q in seen:
                    continue
                seen.add(q)
                if not art and 17 <= q[0] <= 45 and q[1] > 3:
                    continue
                T.dot(q[0], q[1], LEAF, 5.0 - 2.4 * u)
                if art and 0.3 < u < 0.7:
                    T.dot(q[0] + (1 if ang < 0 else -1), q[1], LEAF, 3.4 - 1.2 * u)
    # mangoes on long stalks from the leaf fans: green-gold at the shoulder, ripening gold and orange with a red blush
    fruits = [(13, 6, 5), (11, 6, 7), (51, 5, 6)] if not art else [(19, 3, 7), (24, 4, 9), (57, 3, 6), (61, 5, 5)]
    for x, stalk, ln in fruits:
        for i in range(ln):
            T.dot(x, stalk + i, BARK, 3.8)
        y = stalk + ln
        rows = ['yMm', 'MMm', 'rMm', '.r.'] if not art else ['.yMm.', 'yMMMm', 'MMMMm', 'rMMMm', 'rrMm.', '.rm..']
        T.sprite(rows, x - (1 if not art else 2), y, dict(y=(LEAF, 8.6), M=(MANGO, 8.4), m=(MANGO, 6.4), r=(CRATE, 6.0)))


# ---- the table

def table(T, art):
    P = PLAN[art]
    top, near = P['top'], P['near']
    l = np.zeros((N, N)); r = np.zeros((N, N))
    for y in range(N):
        a, b = table_rows(P, y)
        l[y], r[y] = a, b
    on = (YY >= top) & (YY <= near) & (XX >= np.floor(l + 0.5)) & (XX <= np.floor(r + 0.5))
    grain = vn(XX * 0.35, YY * 1.5, 3.0, 6)
    T.put(on, TABLE, 6.9 + 0.4 * (grain - 0.5) - 0.3 * (YY - top) / (near - top))
    T.put(on & (YY == top), TABLE, 8.2)                       # the far edge catches the street's light
    if P['legs']:
        # the near side of the aluminium frame, then two pairs of folding legs, symmetrical, feet on the pavement
        a, b = table_rows(P, near)
        a, b = int(math.floor(a + 0.5)), int(math.floor(b + 0.5))
        T.put((YY == near + 1) & (XX >= a) & (XX <= b), FRAME, 6.4)
        T.put((YY == near + 2) & (XX >= a) & (XX <= b), FRAME, 3.6)
        T.put((YY == near + 3) & (XX >= a + 1) & (XX <= b - 1), SHADE, 0.8)      # the shadow under the frame
        fa, fb = int(round(table_rows(P, top)[0])) + 2, int(round(table_rows(P, top)[1])) - 2
        for x, y0, y1, s in ((fa, near + 3, N - 4, 3.2), (fb, near + 3, N - 4, 3.2), (a + 1, near + 3, N - 1, 5.0),
                             (b - 1, near + 3, N - 1, 5.0)):
            T.put((XX == x) & (YY >= y0) & (YY <= y1), FRAME, s)


# ---- tiles. Bone-and-ebony dominoes: an ivory face laid on a black ebony back. Hand-set: a half is an n x n field of pips inside a
# 1 px rim, the two halves split by a centre line. A tile lying face up shows its face and a 1 px front edge; face down, its dark
# back with a lit rim; standing, its top edge and its face (ours) or its dark back (his).

PIPS = {0: [], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (2, 0), (0, 2), (2, 2)],
        5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)]}


def half_rows(n, v):
    g = [['I'] * n for _ in range(n)]
    for c, r in PIPS[v]:
        g[r * (n - 1) // 2][c * (n - 1) // 2] = 'p'
    return [''.join(row) for row in g]


def tile_rows(kind, a, b, n):
    """kind 'V' (long side upright on the panel) or 'H' (long side level), face up."""
    ha, hb = half_rows(n, a), half_rows(n, b)
    if kind == 'V':
        rows = ['L' + 'L' * n + 'r'] + ['L' + r + 'r' for r in ha] + ['L' + 'l' * n + 'r'] + ['L' + r + 'r' for r in hb]
        rows += ['r' * (n + 2)]
    else:
        rows = ['L' * (2 * n + 3)] + ['L' + ha[j] + 'l' + hb[j] + 'r' for j in range(n)] + ['r' * (2 * n + 3)]
    return rows


def size(kind, n):
    return (2 * n + 3, n + 2) if kind == 'H' else (n + 2, 2 * n + 3)


def back_rows(kind, n):
    w, h = size(kind, n)
    return ['K' * (w - 1) + 'k'] + ['K' + 'b' * (w - 2) + 'k' for _ in range(h - 2)] + ['k' * w]


TILE_INK = dict(L=(IVORY, 9.4), I=(IVORY, 8.6), r=(IVORY, 7.0), l=(IVORY, 5.4), p=(PIP, 1.0), e=(IVORY, 4.6),
                T=(IVORY, 9.6), b=(EBONY, 7.2), K=(EBONY, 9.6), k=(EBONY, 6.2), E=(IVORY, 6.4))


def flat(T, kind, a, b, x, y, n, up=True):
    """A tile lying flat, its top left at (x, y): the face (or the back) and its front edge below, a soft shadow to the right."""
    rows = tile_rows(kind, a, b, n) if up else back_rows(kind, n)
    w, h = len(rows[0]), len(rows)
    T.lift((XX >= x + 1) & (XX <= x + w) & (YY >= y + 1) & (YY <= y + h + 1), -1.0, only=[TABLE, SHADE])
    T.sprite(rows, x, y, TILE_INK)
    T.put((YY == y + h) & (XX >= x) & (XX < x + w), IVORY, 4.6 if up else 2.6)


def standing_face(T, a, b, x, y, n):
    """One of our own tiles standing on its end, its face toward us: the lit top edge, then the face."""
    rows = ['T' * (n + 2)] + tile_rows('V', a, b, n)[1:-1]
    w, h = len(rows[0]), len(rows)
    T.lift((XX == x + w) & (YY >= y + 2) & (YY < y + h), -1.2, only=[TABLE])
    T.sprite(rows, x, y, TILE_INK)


def standing_back(T, x, y, w, h):
    """One of his tiles standing on its end, its ebony back toward us, the ivory edge of its face along the top."""
    rows = ['E' * w] + ['K' + 'b' * (w - 2) + 'k'] * (h - 1)
    T.sprite(rows, x, y, TILE_INK)
    T.put((YY == y + h) & (XX >= x) & (XX < x + w), TABLE, 2.6)


# ---- the game. A double-six set of bone and ebony, two players, the Block game: seven tiles each, the other fourteen set aside face
# down ("sleeping"). The holder of the highest double leads; here the six and five doubles are asleep, so the double four leads.

OURS = [(4, 4), (4, 3), (0, 3), (2, 3), (3, 3), (0, 4), (2, 2)]     # our seven, the double four first; they stand right to left
LAID = {'44': 3, '24': 8, '43': 11, '02': 15}                       # the pose each tile of the line lands
FLIP = {'44': 17, '43': 18, '24': 19, '02': 20}                     # the hand is over: the line turned face down, one by one
OUR_DOWN = {2: 20, 3: 21, 4: 22, 5: 23, 6: 24}                       # our stand laid face down, one by one
GATHER = 21                                                          # the first tiles pushed into the middle
OUR_UP = {6: 25, 5: 26, 4: 27, 3: 28, 2: 29, 1: 30}                  # our seven drawn again, stood up one by one
GRAB, LIFT = 30, 31                                                  # the double four taken from the heap, and lifted


def line_slots(P):
    """Where each tile of the line lies: (kind, a, b, x, y). The double crosswise in the middle, his 2-4 to its left, our 4-3 to
    its right, his 0-2 at the left end. Touching ends match: 0-2, 2-4, 4-4, 4-3."""
    n = P['n']
    lw, lh = size('H', n)
    vw, vh = size('V', n)
    x, y0 = P['line_x'], P['line_y']
    hy = y0 + (vh - lh) // 2
    return {'02': ('H', 0, 2, x, hy), '24': ('H', 2, 4, x + lw + 1, hy), '44': ('V', 4, 4, x + 2 * lw + 2, y0),
            '43': ('H', 4, 3, x + 2 * lw + vw + 3, hy)}


def our_slot(P, i):
    n = P['n']
    sx, sy = P['our_stand']
    return sx + (6 - i) * (n + 3), sy


def his_slot(P, i):
    fx, fy = P['far_stand']
    return fx + i * (P['back_w'] + 1), fy


def his_count(p):
    return 7 - (p >= LAID['24'] - 1) - (p >= LAID['02'] - 2)


def pile_places(P):
    """The fourteen sleeping tiles, face down in a loose heap at the table's left: (kind, x, y), drawn in this order. Hand-set as
    offsets in tile halves, so that each version's heap is the same heap."""
    x0, y0 = P['pile'][:2]
    n = P['n']
    q = (n + 1) / 2
    heap = [('H', 0, 0), ('V', 4.5, -0.5), ('H', 1, 1.5), ('V', -0.5, 1.0), ('H', 2.5, 3.0), ('H', 0.5, 3.5), ('V', 3.5, 2.0),
            ('H', 1.5, 5.0), ('H', -0.5, 5.5), ('V', 4.0, 4.5), ('H', 2.0, 6.5), ('H', 0.0, 7.0), ('V', 5.0, 6.5), ('H', 1.0, 8.0)]
    return [(k, int(round(x0 + dx * q)), int(round(y0 + dy * q * 0.55))) for k, dx, dy in heap]


def heap_places(P):
    """Where the 28 lie while washed: a loose heap in the middle of the table, and each one's small circling while stirred."""
    n = P['n']
    s = line_slots(P)
    lw, _ = size('H', n)
    cx = (s['02'][3] + s['43'][3] + lw) / 2
    cy = P['line_y'] + n + 1
    rx, ry = (15, 6) if not P['legs'] else (13, 5)
    if P['n'] == 5:
        rx, ry = 22, 9
    rng = np.random.RandomState(8)
    out = []
    for i in range(28):
        r = math.sqrt(rng.rand())
        a = rng.rand() * 2 * math.pi
        kind = 'H' if rng.rand() < 0.55 else 'V'
        out.append((kind, cx + rx * r * math.cos(a), cy + ry * r * math.sin(a), rng.rand() * 2 * math.pi))
    return out


def wash_tiles(P):
    """The 28 tiles in the wash: (kind, x, y) where each lay face down at the hand's end, the pose it starts for the middle, its
    place in the heap, where it goes (('ours' | 'his' | 'pile', i)) and the pose it arrives. Tiles that reach the heap late go to
    the places filled late; the double four stays in the heap until our hand takes it."""
    s = line_slots(P)
    src = [((s[k][0], s[k][3], s[k][4]), FLIP[k] + 2) for k in ('02', '24', '44', '43')]
    for i in range(2, 7):
        x, y = our_slot(P, i)
        src.append((('V', x, y), OUR_DOWN[i] + 1))
    for i in range(his_count(GATHER)):
        x, y = his_slot(P, i)
        src.append((('V', x - 1, y), GATHER + i % 3))
    src += [(t, GATHER + 1 + i % 3) for i, t in enumerate(pile_places(P))]
    dst = [(('ours', i), OUR_UP.get(i, GRAB)) for i in range(7)]
    dst += [(('his', i), 25 + i % 5) for i in range(7)] + [(('pile', i), 25 + (i * 2 + 1) % 5) for i in range(14)]
    rng = np.random.RandomState(21)
    src = [src[i] for i in rng.permutation(28)]
    dst = [dst[i] for i in rng.permutation(28)]
    src.sort(key=lambda t: t[1])
    dst.sort(key=lambda t: t[1])
    heap = heap_places(P)
    return [(src[i][0], src[i][1], heap[i], dst[i][0], dst[i][1]) for i in range(28)]


def dst_place(P, d):
    kind, i = d
    if kind == 'ours':
        x, y = our_slot(P, i)
        return 'V', x, y
    if kind == 'his':
        x, y = his_slot(P, i)
        return 'V', x - 1, y
    return pile_places(P)[i]


def hpos(heap, n):
    return heap[1] - size(heap[0], n)[0] / 2, heap[2] - size(heap[0], n)[1] / 2


def wash_at(P, t, p):
    """(kind, x, y) of a wash tile at pose p while it is in motion or in the heap, else None."""
    n = P['n']
    src, start, heap, dst, arr = t
    if p < start or p >= arr:
        return None
    hx, hy = hpos(heap, n)
    if p < start + 2:
        u = (p - start + 1) / 3
        return (src[0] if u < 0.5 else heap[0]), src[1] + (hx - src[1]) * u, src[2] + (hy - src[2]) * u
    leave = max(start + 2, arr - 2)
    if p < leave or dst == ('ours', 0):
        ph = heap[3] + ((p - GATHER) // 2) * 1.7
        return heap[0], hx + 1.0 * math.cos(ph), hy + 0.6 * math.sin(ph)
    kind, dx, dy = dst_place(P, dst)
    u = (p - leave + 1) / (arr - leave + 1)
    return heap[0], hx + (dx - hx) * u, hy + (dy - hy) * u


def tiles(T, art, p):
    """Every tile on the table at pose p, farthest first."""
    P = PLAN[art]
    n = P['n']
    s = line_slots(P)
    draw = []                                  # (foot row, callable)
    W = wash_tiles(P)
    moving = set()                             # sources that have left their place
    arrived = set()
    if GATHER <= p:
        for t in W:
            src, start, heap, dst, arr = t
            if p >= start:
                moving.add(src)
            if p >= arr:
                arrived.add(dst)
            w = wash_at(P, t, p)
            if w is None or (dst == ('ours', 0) and p >= GRAB):
                continue
            kind, x, y = w
            xi, yi = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
            draw.append((yi + size(kind, n)[1], lambda kind=kind, xi=xi, yi=yi: flat(T, kind, 0, 0, xi, yi, n, up=False)))
    # the sleeping pile
    for i, (kind, x, y) in enumerate(pile_places(P)):
        if p < GATHER or ('pile', i) in arrived:
            draw.append((y + size(kind, n)[1] + i * 1e-3, lambda kind=kind, x=x, y=y: flat(T, kind, 0, 0, x, y, n, up=False)))
    # the line
    for key, (kind, a, b, x, y) in s.items():
        if LAID[key] <= p and (kind, x, y) not in moving and p < GRAB:
            up = p < FLIP[key]
            draw.append((y + size(kind, n)[1], lambda kind=kind, a=a, b=b, x=x, y=y, up=up: flat(T, kind, a, b, x, y, n, up)))
    # his stand
    for i in range(7):
        x, y = his_slot(P, i)
        if (p < GATHER and i < his_count(p)) or ('his', i) in arrived:
            draw.append((y + P['back_h'], lambda x=x, y=y: standing_back(T, x, y, P['back_w'], P['back_h'] + 1)))
    # our stand
    for i, (a, b) in enumerate(OURS):
        x, y = our_slot(P, i)
        if i == 0:
            continue                                   # the double four: in our hand, then on the table, then washed
        if p < OUR_UP[6]:
            if i == 1 and p >= LAID['43'] - 2:
                continue
            if ('V', x, y) in moving:
                continue
            if p >= OUR_DOWN.get(i, 99):
                draw.append((y + 2 * n + 3, lambda x=x, y=y: flat(T, 'V', 0, 0, x, y, n, up=False)))
                continue
            draw.append((y + 2 * n + 3, lambda a=a, b=b, x=x, y=y: standing_face(T, a, b, x, y, n)))
        elif ('ours', i) in arrived:
            draw.append((y + 2 * n + 3, lambda a=a, b=b, x=x, y=y: standing_face(T, a, b, x, y, n)))
    for _, f in sorted(draw, key=lambda t: t[0]):
        f()


# ---- the radio: a plain box with a speaker grille and a carrying handle, hung by its handle from a low limb of the mango

def radio(T, art):
    P = PLAN[art]
    x, y = P['radio']
    if not art:
        rows = ['..hhh..', '.h...h.', 'TTTTTTT', 'BgGgBkB', 'BGgGBnB', 'BgGgBkB', 'BBBBBBB']
    else:
        rows = ['....hh....', '...h..h...', '..h....h..', 'TTTTTTTTTT', 'BgGgGgBkkB', 'BGgGgGBknB', 'BgGgGgBkkB',
                'BGgGgGBBBB', 'BgGgGgBkkB', 'BBBBBBBBBB']
    T.sprite(rows, x, y, dict(h=(FRAME, 6.6), T=(RADIO, 8.4), B=(RADIO, 6.0), g=(RADIO, 2.4), G=(RADIO, 3.4), k=(RADIO, 4.6),
                              n=(FRAME, 8.6)))


def radio_notes(T, art, p):
    """The radio plays: its grille's slats breathe a little with the music, up for four poses and down for four."""
    P = PLAN[art]
    x, y = P['radio']
    if (p // 4) % 2 == 0:
        w, h = (4, 3) if not art else (6, 5)
        T.lift((XX >= x + 1) & (XX <= x + w) & (YY >= y + 3) & (YY < y + 3 + h), 0.6, only=[RADIO])


# ---- a small cup of coffee on its saucer at our corner of the table (the art only)

CUP = ['..rrrrr....', '.rcccccr...', '.rcCCccrhh.', '.WrrrrrW.h.', '.WWWWWWwh..', '..WWWWw....', 'SSSSSSSSSs.', '.sssssssss.']


def cup(T, art):
    if not art:
        return
    x, y = 16, 52
    T.lift((XX >= x + 1) & (XX <= x + 10) & (YY >= y + 6) & (YY <= y + 9), -1.2, only=[TABLE])
    T.sprite(CUP, x, y, dict(r=(IVORY, 9.6), c=(BARK, 1.2), C=(BARK, 3.6), W=(IVORY, 8.6), w=(IVORY, 6.4), h=(IVORY, 7.4),
                             S=(IVORY, 9.0), s=(IVORY, 6.0)))


# ---- people

FAR_HEAD = {
    False: ['..hhh..', '.hhhhh.', 'hSSssHh', 'SSesesm', 'SSssssm', '.Sssm..', '..nnn..'],
    True: ['...hhhh...', '.hhhhhhhh.', 'hhhHHHHhhh', 'hSSSssssmh', 'SSSsssssmm', 'SSSessesmm', 'SSSsMsssmm', 'SSSssssmm.',
           '.SSsMMsm..', '..Sssmm...', '...nnnn...'],
}
FAR_HEAD_INK = dict(h=(HAIR, 7.4), H=(HAIR, 5.6), S=(SKIN_F, 6.2), s=(SKIN_F, 5.0), m=(SKIN_F, 3.6), e=(SKIN_F, 0.6),
                    M=(SKIN_F, 4.4), n=(SKIN_F, 3.0))
FAR_BODY = {
    False: ['...ccccc...', '.SSSSsssss.', 'SSSSSssssss', 'SSSSsssssss', 'SSSSssssssm', 'SSSsssssssm'],
    True: ['....cccccc....', '..SSSSSssssss.', '.SSSSSSsssssss', 'SSSSSSSssssssm', 'SSSSSSssssssmm', 'SSSSSssssssmmm',
           'SSSSSssssssmmm', 'SSSSsssssssmmm'],
}
FAR_BODY_INK = dict(c=(SHIRT, 4.0), S=(SHIRT, 7.2), s=(SHIRT, 6.0), m=(SHIRT, 4.6))


def far_player(T, art, lean=0):
    """The far player, an older man with short grey hair, sits behind the table's far side at the right, facing us. He leans in
    for a far reach: his body goes `lean` px to our left under his head."""
    P = PLAN[art]
    hx, hy = P['head']
    T.sprite(FAR_BODY[art], hx - 2 - lean, hy + len(FAR_HEAD[art]) - 1, FAR_BODY_INK)
    T.sprite(FAR_HEAD[art], hx, hy, FAR_HEAD_INK)
    if P['legs']:
        # under the table: his shins and shoes on the pavement, the crate behind them
        T.put((XX >= 44) & (XX <= 55) & (YY >= 57) & (YY <= 60), CRATE, 3.4)
        T.put((XX >= 44) & (XX <= 55) & (YY == 57), CRATE, 4.4)
        T.put(((XX == 47) | (XX == 48) | (XX == 51) | (XX == 52)) & (YY >= 58) & (YY <= 61), DENIM, 3.0)
        T.put(((XX >= 46) & (XX <= 48) | (XX >= 51) & (XX <= 53)) & (YY == 61), PIP, 2.0)


# hands, palm down: S lit knuckles, s skin, m shade between and under, t thumb, w wrist, c cuff. Ours comes up from the bottom
# right, fingers away from us; his reaches across from his shoulder, fingers toward us.
NEAR_HAND = {
    False: {
        'rest': ['S.S.S.', 'SsSsSs', 'ssssss', 'tsssss', '.tsssm', '..www.', '..ccc.'],
        'hold': ['S.S.S.', 'SsSsSs', 'ssssss', 'tssssm', '.tsss.', '..www.', '..ccc.'],
        'flat': ['.S.S.S', 'SsSsSs', 'ssssss', 'tssssm', '.tsssm', '..www.', '..ccc.'],
    },
    True: {
        'rest': ['.S.S.S.S', '.SsSsSsS', '.sSsSsSs', 'msssssss', 'tsssssss', 'tssssssm', '.tsssssm', '..wwwww.', '..ccccc.'],
        'hold': ['.S.S.S.S', '.SsSsSsS', '.sSsSsSs', 'msssssss', 'tsssssss', '.tssssm.', '..sssm..', '..wwww..', '..cccc..'],
        'flat': ['S.S.S.S.', 'SsSsSsSs', 'sSsSsSss', 'ssssssss', 'tsssssss', 'tssssssm', '.tsssssm', '..wwwww.', '..ccccc.'],
    },
}
NEAR_INK = dict(S=(SKIN_N, 6.8), s=(SKIN_N, 5.8), m=(SKIN_N, 4.0), t=(SKIN_N, 5.0), w=(SKIN_N, 3.6), c=(SLEEVE, 6.0))
# his right hand (at our left): 'rest' with the wrist at our left, where the forearm comes back in from the elbow; 'flat' and 'reach'
# with the wrist at our right, toward his shoulder. His left hand is 'rest' turned about.
FAR_HAND = {
    False: {'rest': ['ccc.', 'wwww', 'mssss', 'sSsSt', 'S.S.'], 'flat': ['..ccc', '.wwww', 'mssss', 'sSsSt', 'S.S.'],
            'reach': ['..ccc', '.wwww', 'sssst', 'SsSsS', 'S.S.S']},
    True: {'rest': ['cccc..', 'wwwww.', 'msssss', 'ssssst', 'SsSsSt', 'S.S.S.'],
           'flat': ['..cccc', '.wwwww', 'msssss', 'ssssst', 'SsSsSt', 'S.S.S.'],
           'reach': ['...cccc', '..wwwww', 'ssssssm', 'sssssst', 'SsSsSst', 'S.S.S.S']},
}
FAR_INK = dict(S=(SKIN_F, 6.4), s=(SKIN_F, 5.2), m=(SKIN_F, 3.4), t=(SKIN_F, 4.4), w=(SKIN_F, 3.0), c=(SHIRT, 5.0))


def sleeve(T, x0, y0, x1, y1, width, name, step):
    """A sleeve as a thick straight stroke from (x0, y0) to (x1, y1), lit on its upper side."""
    L = max(1e-6, math.hypot(x1 - x0, y1 - y0))
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    t = np.clip(((XX - x0) * ux + (YY - y0) * uy) / L, 0, 1)
    px, py = x0 + t * (x1 - x0), y0 + t * (y1 - y0)
    d = (XX - px) * -uy + (YY - py) * ux
    on = np.hypot(XX - px, YY - py) <= width / 2
    T.put(on, name, step)
    T.put(on & (d > width / 2 - 1.0), name, step - 1.2)


# our hand: (pose, kind, x, y), the hand's top left; it holds the double four while raised. Poses not listed hold the last.
def near_path(art):
    P = PLAN[art]
    n = P['n']
    s = line_slots(P)
    _, _, _, dx, dy = s['44']
    _, _, _, rx, ry = s['43']
    sx, sy = P['our_stand']
    lift = 4 if not art else 6
    k = 2 * n                          # from the hand's top to the held tile's top
    rest = (sx + 7 * (n + 3) - 1, sy + 3) if not art else (50, 54)
    hx, hy = heap_centre(P)
    g = [t for t in wash_tiles(P) if t[3] == ('ours', 0)][0]
    gx, gy = hpos(g[2], n)
    return [(0, 'hold', dx - 1, dy - lift + k), (2, 'hold', dx - 1, dy - lift // 2 + k), (3, 'flat', dx - 1, dy - 1),
            (5, 'flat', dx, dy + n + 3), (6, 'rest', *rest),
            (LAID['43'] - 2, 'hold', our_slot(P, 1)[0] - 1, sy + k + 1), (LAID['43'] - 1, 'hold', rx + 2, ry + n),
            (LAID['43'], 'flat', rx + 2, ry + 1), (LAID['43'] + 1, 'rest', *rest),
            (FLIP['44'], 'flat', dx - 1, dy + n), (FLIP['43'], 'flat', rx + 3, ry)] + ([
            (OUR_DOWN[2], 'flat', our_slot(P, 2)[0] - 1, sy + 1),
            (OUR_DOWN[4], 'flat', our_slot(P, 4)[0] - 1, sy + 1), (OUR_DOWN[6], 'flat', our_slot(P, 6)[0] - 1, sy + 1),
            (OUR_UP[6], 'rest', *rest)] if not art else [(GATHER - 2, 'flat', int(gx) + 6, int(gy) + 4), (GATHER + 2, 'flat', int(gx) + 8, int(gy) + 5),
            (GATHER + 4, 'flat', int(gx) + 6, int(gy) + 6), (GATHER + 6, 'flat', int(gx) + 8, int(gy) + 5)]) + [ (GRAB, 'hold', int(gx) - 1, int(gy) + k + 1), (LIFT, 'hold', dx - 1, dy - lift + k + 2)]


def heap_centre(P):
    s = line_slots(P)
    lw, _ = size('H', P['n'])
    return (s['02'][3] + s['43'][3] + lw) / 2, P['line_y'] + P['n'] + 1


def at(path, p):
    cur = path[0][1:]
    for q, *rest in path:
        if q <= p:
            cur = tuple(rest)
    return cur


def near_hand(T, art, p):
    P = PLAN[art]
    n = P['n']
    kind, x, y = at(near_path(art), p)
    rows = NEAR_HAND[art][kind]
    if kind == 'hold':
        # the tile is pinched at the fingertips: the double four, or our 4-3 on its way
        if p in (LAID['43'] - 2, LAID['43'] - 1):
            flat(T, 'H', 4, 3, x - 2, y - n, n)
        elif p >= GRAB:
            flat(T, 'V', 4, 4, x + 1, y - 2 * n, n, up=(p != GRAB))
        else:
            flat(T, 'V', 4, 4, x + 1, y - 2 * n, n)
            # its shadow on the table where it will land
            if p < 3 or p == LIFT:
                s = line_slots(P)['44']
                w = n + 2
                T.lift((XX >= s[3] + 1) & (XX <= s[3] + w) & (YY >= s[4] + 2) & (YY <= s[4] + 2 * n + 4), -1.0, only=[TABLE])
    cuff = [i for i, ch in enumerate(rows[-1]) if ch == 'c']
    cx = x + (cuff[0] + cuff[-1]) / 2
    sleeve(T, cx, y + len(rows) - 1, N + 2, N + 14, len(cuff) + 1.2, SLEEVE, 5.6)
    on = mask(rows, x, y)
    ring = (np.roll(on, 1, 1) | np.roll(on, 1, 0)) & ~on
    T.lift(ring, -1.0, only=[TABLE, IVORY, SHADE])
    T.sprite(rows, x, y, NEAR_INK)


FAR_BONE = {False: 7.0, True: 10.0}      # his upper arm, and his elbow to his wrist, in px: the same in every pose


def far_path(art):
    """His right hand: (pose, kind, x, y, lean), the hand's top left and how far he leans toward it at least. A tile is held by its
    near end, so that his upper arm slopes down to the elbow and the forearm turns in to the hand."""
    P = PLAN[art]
    s = line_slots(P)
    cx, cy = heap_centre(P)
    (x1, y1), (x2, y2) = s['24'][3:], s['02'][3:]
    if art:
        rest = ('rest', 42, P['top'] - 1, 0)
        return [(0, *rest), (LAID['24'] - 1, 'reach', x1 + 5, y1 - 4, 0), (LAID['24'], 'flat', x1 + 6, y1 - 2, 0), (LAID['24'] + 1, *rest),
                (LAID['02'] - 2, 'reach', x2 + 17, y2 - 5, 2), (LAID['02'] - 1, 'reach', x2 + 7, y2 - 4, 2),
                (LAID['02'], 'flat', x2 + 8, y2 - 2, 2), (LAID['02'] + 1, *rest),
                (FLIP['24'], 'flat', x1 + 6, y1 - 1, 0), (FLIP['02'], 'flat', x2 + 8, y2 - 2, 2),
                (22, 'flat', int(cx) - 10, int(cy) - 3, 0), (29, *rest)]
    rest = ('rest', 44, P['top'] - 2, 0)
    return [(0, *rest), (LAID['24'] - 1, 'reach', x1 + 6, y1 - 2, 3), (LAID['24'], 'flat', x1 + 6, y1 - 1, 3), (LAID['24'] + 1, *rest),
            (LAID['02'] - 2, 'reach', x2 + 8, y2 - 2, 1), (LAID['02'] - 1, 'reach', x2 + 6, y2 - 3, 3),
            (LAID['02'], 'flat', x2 + 6, y2 - 2, 3), (LAID['02'] + 1, *rest),
            (FLIP['24'], 'flat', x1 + 6, y1 - 1, 3), (FLIP['02'], 'flat', x2 + 6, y2 - 2, 3),
            (22, 'flat', int(cx) - 6, int(cy) - 3, 0), (29, *rest)]


def far_left(art):
    """His left hand: it lies before him beside the right one, and stirs his side of the heap in the wash."""
    y = PLAN[art]['top']
    return ([(0, 'rest', 48, y - 2), (22, 'rest', 50, y + 1), (29, 'rest', 48, y - 2)] if not art else
            [(0, 'rest', 47, y - 1), (22, 'rest', 51, y + 5), (29, 'rest', 47, y - 1)])


def far_arms(art, p):
    """Both his arms at pose p, the resting left one first: [(hand rows, x, y, shoulder, elbow, wrist)], and how far he leans in."""
    P = PLAN[art]
    hx, hy = P['head']
    bone = FAR_BONE[art]
    out, lean = [], 0
    for side, path in ((-1, far_path(art)), (1, far_left(art))):
        kind, x, y, *least = at(path, p)
        lean = max([lean] + least)
        rows = FAR_HAND[art][kind]
        if side > 0:
            w = max(len(row) for row in rows)
            rows = [row.ljust(w, '.')[::-1] for row in rows]
            x -= lean                                           # it slides along the table with him
        cuff = [i for i, ch in enumerate(rows[0]) if ch == 'c']
        w = (x + (cuff[0] + cuff[-1]) / 2, y)
        mid, half = (48, 4.5) if not art else (47, 5.5)
        a = (mid + side * half - lean, hy + len(FAR_HEAD[art]) + (1 if not art else 2))
        while side < 0 and math.hypot(w[0] - a[0], w[1] - a[1]) > 2 * bone:
            lean, a = lean + 1, (a[0] - 1, a[1])
        dx, dy = w[0] - a[0], w[1] - a[1]
        d = math.hypot(dx, dy)
        off = math.sqrt(max(0.0, bone ** 2 - d * d / 4))
        turn = 1 if side * dy - 0.3 * dx > 0 else -1            # the elbow goes out to his side, and down
        e = ((a[0] + w[0]) / 2 + turn * dy / d * off, (a[1] + w[1]) / 2 - turn * dx / d * off)
        out.insert(0, (kind, rows, x, y, a, e, w))
    return out, lean


def far_hands(T, art, p):
    """His arms, each from its shoulder over the elbow to the wrist, and his hands."""
    for kind, rows, x, y, a, e, w in far_arms(art, p)[0]:
        if kind == 'reach':
            # the tile pinched at his fingertips, on its way to the line
            key = '24' if p < LAID['02'] - 2 else '02'
            tk, ta, tb, _, _ = line_slots(PLAN[art])[key]
            flat(T, tk, ta, tb, x - (7 if key == '02' and art else 6 if key == '02' or not art else 5),
                 min(y + len(rows) - 2, line_slots(PLAN[art])[key][4]), PLAN[art]['n'])
        width = 2.6 if not art else 3.6
        # the elbow's outer corner is rounded: nothing is painted at its very tip
        ox, oy = 2 * e[0] - a[0] - w[0], 2 * e[1] - a[1] - w[1]
        o = max(1e-6, math.hypot(ox, oy))
        tip = ((XX - e[0]) * ox + (YY - e[1]) * oy) / o > width / 2 - 0.7
        under = T.step[tip].copy(), T.name[tip].copy()
        sleeve(T, *a, *e, width, SHIRT, 6.4)
        sleeve(T, *e, *w, width, SHIRT, 7.0)
        if kind != 'rest':
            T.step[tip], T.name[tip] = under
        on = mask(rows, x, y)
        ring = (np.roll(on, -1, 1) | np.roll(on, 1, 0)) & ~on
        T.lift(ring, -1.0, only=[TABLE, IVORY])
        T.sprite(rows, x, y, FAR_INK)


# ---- the whole scene

_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        street(T, art)
        tree(T, art)
        table(T, art)
        radio(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(art, p=0):
    T = still(art).copy()
    far_player(T, art, far_arms(art, p)[1])
    radio_notes(T, art, p)
    tiles(T, art, p)
    cup(T, art)            # at the table's near edge, in front of the washed tiles
    far_hands(T, art, p)
    near_hand(T, art, p)
    return T


ART_FROM = 16          # the art's loop starts at the full line, the gallery's first look at it; the face's at the opening slap


def pose(art, k):
    return (beat(k) + (ART_FROM if art else 0)) % BEATS


def picture(art, k):
    im = np.zeros((N, N, 3))
    scene(art, pose(art, k)).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            p = pose(art, k)
            if p not in poses:
                poses[p] = np.clip(picture(art, k), 0, 255).round()
        _CACHE[art] = np.stack([poses[pose(art, k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'play')


def ground():
    """The face's ground behind the clock and date, as stops of (row, colour) down column 31, for the check of the text."""
    im = film(False)[0]
    return [(y, hexc(im[y, 31])) for y in range(4, 26)]


if __name__ == '__main__':
    if '--look' in sys.argv:
        from PIL import Image
        out = os.path.expanduser('~/.cache/pixoo-designs/dominoes/')
        os.makedirs(out, exist_ok=True)
        poses = [int(a) for a in sys.argv[sys.argv.index('--look') + 1:]] or [0]
        row = []
        for art in (False, True):
            for p in poses:
                im = np.zeros((N, N, 3))
                scene(art, p).lay(im)
                row.append(np.clip(im, 0, 255).astype('uint8'))
        big = np.concatenate([np.pad(np.kron(r, np.ones((8, 8, 1), 'uint8')), ((0, 0), (0, 8), (0, 0))) for r in row], 1)
        Image.fromarray(big).save(out + 'look.png')
        one = np.concatenate([np.pad(r, ((0, 0), (0, 4), (0, 0))) for r in row], 1)
        Image.fromarray(np.kron(one, np.ones((2, 2, 1), 'uint8'))).save(out + 'look2.png')
        Image.fromarray(one).save(out + 'look1.png')
        print('luma', [round(float((r.astype(float) @ [0.299, 0.587, 0.114]).mean()), 1) for r in row])
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'wall': ground()})
    pk.finish(problems, code)
