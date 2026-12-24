"""snow-carvers: three carvers scrape a giant sleeping bear out of a block of snow, and their crumbs land on its nose; Wisconsin, for Friday 26 January 2029, on a 64x64 LED panel.

The picture. Blue dusk by a frozen lake with dark spruces on its far shore. A tall block of packed snow stands on the trodden ground. A bear is coming out of it, asleep on its forepaws: head, back, haunch and paws are smooth and done, and behind the shoulder they run into the block, which is still flat, square at the edges and scored by the saw. Two work lamps burn on plain stands. The near one, at the left, turns the bear amber on that side and leaves it blue on the other. One carver on a ladder at the left draws a scraper down the shoulder, one on a ladder behind the bear works with a small shovel, one on a ladder at the right pulls a long saw across the top. Each keeps the other hand on a rail or on the block. All three wear tinted goggles. A child stands before the bear's nose.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; even poses show one frame, odd poses two). The carvers work hard and chips fly (0-18). Each scraping sends a crumb down the bear's brow; they pile up on its nose (3, 6, 9). The child leans in (9). The bear breathes out and the crumbs are gone in one puff (12-16). The child shuts its eyes, then stares (12-17). Nobody else has seen it. So it puts a finger to its lips and looks up at the carvers (18-22). One after another they stop and turn (19-21). While the child asks us for the same with a wink (23-27), they go on in small careful strokes (24-29).

How the loop closes. They soon forget and work as hard as before (29-30), and the next crumb starts down the brow (30). Nothing is put back on the block: crumbs are loose snow, the puff thins out in the air, and tools, people and crumbs are all that moves. The bear itself never changes.

The face. The block is lower, so that clock and date stand in the open dusk with the light text pair. The carver in the middle faces left there and scrapes the back, because the edge lies too near the saw; the second lamp stands between the left two instead of behind the block. The tale is the same in both versions.

Facts, from written sources (NPR, 29 January 2021, on the national championship in Lake Geneva; CBS News Minnesota and Fox 6 Milwaukee on the same event; Visit Lake Geneva on its invitational). Teams of three get a block of packed snow about 8 feet across and 9 to 10 feet high. They work by hand with saws, files, shovels, scaffolds and tools they make themselves; power tools are not allowed. Many work through the night.

Sizes. About 12 px to the metre: the carvers are 22 to 26 px (1.8 to 2.1 m with their hats), the child 18 px (1.5 m with its bobble), the block 42 px (3.5 m) in the art and 31 px (2.6 m) on the face, the bear 46 px long (3.8 m).

Where it departs from them. The art's block is half a metre higher and a metre wider than the ones in the reports. Those speak of scaffolds; ladders come from the plan. No real event, team or sculpture is meant. Heads are large for the bodies, so that faces can be read. And snow does not breathe.

Helpers: `at_pose`, `thick`, `dusk`, `solid`, `block`, `bear`, `head`, `limb`, `coat`, `mitten`, `ladder`, `lamp`, `glow`, `pool`, `stroke_at`, `side_at`, `carver_left`, `left_arm`, `carver_mid`, `mid_arm`, `carver_right`, `child`, `crumbs`, `chips`, `breath`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'snow-carvers'
FRAMES, SPEED = 48, 200
META = {"title": "Snow Carvers", "category": "creative",
        "description": "By a frozen Wisconsin lake at blue dusk, three carvers on ladders scrape a giant sleeping bear out of a tall block of snow. Their crumbs roll down onto its nose, and the bear blows them off. Only a child sees it, and asks the carvers to work more quietly. "
                       "#snowsculpture #wisconsin #pixelart"}
# the series' light text pair, on a dusk sky
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- made for this design
    'wi_carved': pk.make_ramp(['#17244E', '#2E4684', '#5C76B0', '#AE98B0', '#EEBC88', '#FFF0CE']),
    'wi_packed': pk.make_ramp(['#141F48', '#263C74', '#4A659E', '#7E96C0', '#B8C4D8', '#F2E6D8']),
    # ---- from the opener of the series
    'wi_bluedusk': pk.make_ramp(['#0E1A42', '#1E3468', '#3C5A92', '#6E86B4', '#AFB8CC', '#F2DEC2']),
    'wi_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'wi_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'wi_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'wi_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'wi_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'wi_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'wi_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'wi_globelamp': pk.make_ramp(['#3C1C34', '#8A4430', '#D88A3C', '#F8C466', '#FFE8A8', '#FFFBE8']),
    'wi_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'wi_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'wi_neonrose': pk.make_ramp(['#240A34', '#6A1458', '#C82478', '#FF5C98', '#FFA8BC', '#FFECE8']),
    'wi_newgrass': pk.make_ramp(['#2C2652', '#48486A', '#5A7854', '#92A652', '#D0CA78', '#F6EAB6']),
    'wi_plank': pk.make_ramp(['#24182A', '#4C3030', '#7E5238', '#B07E4E', '#DCB07C', '#F8E2B8']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'wi_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
})
# drawn in quarter steps
FINE = ('wi_bluedusk',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version
# foot: the row the bear lies on; shore: the lake's far edge; sky: steps by row; head: rows by which the bear's head group is moved; body: the bear's trunk and haunch (on the face a shoulder first, so that the back can lie lower behind it) as ellipsoids (column, rows above the foot, radii across, up and toward us, depth);
# top: the rough block's upper edge as (first column, rows above the foot), from the left; left, mid, right: where each carver's head starts
PLAN = {
    True: dict(foot=59, shore=35, sky=[(0, .9), (14, 2.0), (26, 3.2), (35, 4.6)],
               body=[(40, 15, 14, 18.5, 9, 0), (45, 9, 9.5, 10, 8, 6)],
               top=[(39, 34), (42, 42), (53, 37), (58, 30)], left=(16, 18), mid=(30, 6), right=(55, 11), lamp=(4, 21), second=(50, 6)),
    False: dict(foot=61, shore=43, sky=[(0, .9), (14, 1.6), (28, 2.8), (43, 4.4)],
                body=[(32, 10, 9, 14.4, 9, 0), (40, 8, 14, 12.6, 9, 0), (45, 7.5, 9.5, 8, 8, 6)],
                top=[(39, 20), (48, 31), (55, 28), (59, 22)], left=(15, 28), mid=(38, 26), right=(56, 20), lamp=(4, 28), second=(29, 29)),
}
HEAD = [(28, 13, 8, 7.6, 8, 8), (20.5, 9.6, 5.6, 4.1, 5, 10), (33, 19.4, 2.7, 2.8, 2, 11), (25.5, 20.0, 2.3, 2.4, 1.5, 3), (35, 5, 8, 5, 6, 8), (22, 2.6, 8.6, 3.1, 4, 13), (45, 2.6, 7.5, 3.0, 4, 14)]
SUN = np.array([-.74, -.42, .52]) / np.linalg.norm([-.74, -.42, .52])            # where the lamp's light comes from: left, a little above, toward us


def at_pose(table, p):
    """The last entry of a table at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """A straight limb between two (column, row) points, with a radius at each end."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= ra + (rb - ra) * t


# ---- dusk, lake, shore
SPRUCE = (['..a..', '..a..', '.ba..', '.baa.', '..aa.', 'baaa.', '.baaa', 'baaaa'],
          ['..a..', '..aa.', '.ba..', '.baa.', 'baaa.', '.baaa'],
          ['..a..', '.ba..', '..a..', '.baa.', 'baaa.', '.baa.', '.baaa', 'baaaa', 'baaaa'])
TREES = [(1, 1, 0), (7, 0, 0), (11, 1, 1), (17, 2, 0), (22, 1, 0), (26, 0, 0), (31, 1, 0), (36, 2, 1), (41, 0, 0), (47, 1, 0), (52, 2, 0), (57, 0, 0), (62, 1, 0)]      # column, kind, rows lower: the far shore
def dusk(T, art):
    P = PLAN[art]
    T.put(np.ones((N, N), bool), 'wi_bluedusk', whole(sky_steps(P['sky'], YY), 4))
    s = P['shore']
    T.put((YY >= np.round(s - 1.6 - 1.4 * vn(XX / 7.0, 0 * XX, 1.0, 4))) & (YY < s), 'wi_spruce', 1.6)
    for x, kind, low in TREES:
        T.sprite(SPRUCE[kind], x - 2, s - 1 + low, dict(a=('wi_spruce', 1.6), b=('wi_spruce', 2.6)))
    d = YY - s
    T.put(d >= 0, 'wi_packed', whole(np.clip(5.2 - .05 * d, 3.6, 6) + .5 * (vn(XX / 14.0, YY / 2.0, 1.0, 5) - .5), 2))
    T.put(d == 0, 'wi_packed', 6.4)
    # trodden snow around the block
    f = P['foot']
    near = YY >= np.round(f - 5 + 1.6 * vn(XX / 9.0, 0 * XX, 1.0, 12))
    T.put(near, 'wi_packed', whole(4.4 + .8 * (vn(XX / 5.0, YY / 1.6, 1.0, 14) - .5), 2))


# ---- block and bear
def solid(parts, foot):
    """Ellipsoids as one surface: which part is in front at each pixel, its depth and the way it faces."""
    z = np.full((N, N), -99.0)
    who = np.full((N, N), -1)
    n = np.zeros((N, N, 3))
    for i, (x, up, a, b, c, d) in enumerate(parts):
        u, v = (XX - x) / a, (YY - foot + up) / b
        q = 1 - u * u - v * v
        w = np.sqrt(np.clip(q, 0, 1))
        m = (q > 0) & (d + c * w > z)
        z[m], who[m] = (d + c * w)[m], i
        k = np.stack([u / a, v / b, w / c], -1)
        k /= np.maximum(1e-6, np.linalg.norm(k, axis=-1))[..., None]
        n[m] = k[m]
    return who, z, n


def block(T, art):
    P = PLAN[art]
    f = P['foot']
    edge = np.full(N, 99.0)
    for i, (x, up) in enumerate(P['top']):
        x1 = P['top'][i + 1][0] if i + 1 < len(P['top']) else 61
        edge[x:x1] = f - up
    e = edge[XX.astype(int)]
    on = (YY >= e) & (YY <= f)
    v = 4.2 - .10 * (XX - 44) + .5 * (vn(XX / 4.0, YY / 5.0, 1.0, 17) - .5)
    T.put(on, 'wi_carved', whole(v, 2))
    saw = on & (np.mod(np.round(XX + (YY - e) * .35), 4) < 1) & (np.mod(YY * 1.0 + 5 * np.floor(XX / 4), 9) > 1)      # marks of the long saw
    T.lift(saw, -1.0)
    T.lift(on & (YY == e), 1.6)
    side = on & ~shifted(on, 1, 0)
    T.lift(side, 2.2)
    return on


def bear(T, art):
    P = PLAN[art]
    f = P['foot']
    parts = P['body'] + HEAD
    who, z, n = solid(parts, f)
    on = (who >= 0) & (YY <= f)
    lamp = np.clip(n @ SUN, 0, 1)
    v = 1.7 + 1.1 * np.clip(-n[..., 1], 0, 1) + 6.4 * lamp ** .9
    v = np.where(who < len(P['body']), v - .4, v)
    T.put(on, 'wi_carved', whole(np.clip(v, 1, 9.4), 1))
    # a darker line where one part lies in front of another
    for dx, dy in ((1, 0), (-1, 0), (0, -1), (0, 1)):
        zz = np.where(shifted(on, dx, dy), np.roll(z, (dy, dx), (0, 1)), -99)
        T.lift(on & (zz > z + 3.0), -1.4)
    T.bear = on
    # nose, mouth, the shut eye, the claws
    ink = 'wi_carved'
    T.sprite(['nnn', 'nno', '.n.'], 14, f - 9, dict(n=(ink, 1.6), o=(ink, .4)))
    T.sprite(['.......mm', 'mmmmmmm..'], 17, f - 5, dict(m=(ink, 2.6)))
    T.sprite(['e....e', '.eeee.'], 23, f - 12, dict(e=(ink, .8)))
    for x in (14, 17, 20):
        T.put(box(x, f - 3, x, f - 1), ink, 3.0)
    for x in (39, 42, 45):
        T.put(box(x, f - 3, x, f - 1), ink, 2.0)
    T.put(np.hypot((XX - 33.2) / 1.5, (YY - f + 19.4) / 1.8) < 1, ink, 3.4)


# ---- people
def skin(s):
    """Letters for a face whose lit skin lies at step s: s, S lit, n nose, d shade, m mouth."""
    return dict(s=('wi_skin', s), S=('wi_skin', s + .6), n=('wi_skin', s + .9), d=('wi_skin', s - .9), m=('wi_skin', max(.6, s - 2.0)))


# heads look to the right here; the last letter of the nose's row is its tip; g, G: the tinted lens of the goggles, e: the eye in it, t: their strap
LEFT = ['..hhH...',
        '.hhhhH..',
        '.bbbbbb.',
        '.kkssGG.',
        '.ktsseg.',
        '.kksssSn',
        '..dsssm.',
        '...dsS..']
MID = ['..hhH...',
       '.hhhhH..',
       '.hhhhhH.',
       '.bbbbbb.',
       '.kkssGG.',
       '.ktsseg.',
       '.kksssSn',
       '.kdsssm.',
       'kk.dsS..']
CHILD = ['...oo...',
         '...oo...',
         '..hhhH..',
         '.hhhhhH.',
         '.bbbbbb.',
         '.kksssS.',
         '.kksssS.',
         '.kdsssSn',
         '..dssss.',
         '...dsS..']
FRONT = ['...oo...',
         '...oo...',
         '..hhhH..',
         '.hhhhhH.',
         '.bbbbbb.',
         'kssssssk',
         'ksessesk',
         'kssrsssk',
         '.sssmms.',
         '..ssss..']
WINK = FRONT[:6] + ['ksesmmsk'] + FRONT[7:]
CAST = {
    'left': dict(rows=LEFT, ink=dict(skin(4.4), h=('wi_cloth_plum', 4.4), H=('wi_cloth_plum', 5.6), b=('wi_cloth_plum', 7.0), k=('wi_hair', .8), t=('wi_steel', 3.0), g=('wi_cloth_teal', 4.4), G=('wi_cloth_teal', 6.6), e=('wi_hair', .2))),
    'mid': dict(rows=MID, ink=dict(skin(6.8), h=('wi_cloth_rust', 4.6), H=('wi_cloth_rust', 5.8), b=('wi_cloth_rust', 7.4), k=('wi_hair', 3.6), t=('wi_steel', 3.0), g=('wi_cloth_teal', 4.4), G=('wi_cloth_teal', 6.6), e=('wi_hair', .2))),
    'right': dict(rows=LEFT, ink=dict(skin(3.2), h=('wi_cloth_teal', 5.0), H=('wi_cloth_teal', 6.4), b=('wi_cloth_teal', 3.6), k=('wi_hair', .4), t=('wi_steel', 3.0), g=('wi_cloth_plum', 5.0), G=('wi_cloth_plum', 6.8), e=('wi_hair', .2))),
    'child': dict(rows=CHILD, ink=dict(skin(6.0), r=('wi_skin', 4.6), h=('wi_newgrass', 5.4), H=('wi_newgrass', 6.6), b=('wi_newgrass', 7.8), o=('wi_neonrose', 5.0), k=('wi_hair', 2.6), e=('wi_hair', .2))),
}


def head(T, who, x, y, left=False, mouth='flat'):
    """A carver's head with its top left corner at (x, y)."""
    C = CAST[who]
    rows = C['rows']
    T.sprite(rows, x, y + len(rows) - 1, C['ink'], flip=left)
    if mouth == 'oh':
        T.dot(x + (2 if left else 5), y + len(rows) - 2, *C['ink']['m'])


def limb(T, pts, ramp, step, r=1.4):
    """An arm or a leg through points, darker along its lower edge."""
    on = np.zeros((N, N), bool)
    for a, b in zip(pts, pts[1:]):
        on |= thick(a, b, r, r)
    rim = (shifted(on, 0, 1) | shifted(on, 1, 0)) & ~on
    T.lift(rim, -1.0)
    T.put(on, ramp, step)
    T.lift(on & ~shifted(on, 0, 1), .8)
    T.lift(on & ~shifted(on, 0, -1), -1.0)


def coat(T, x, y, rows, ramp, step):
    """A coat from (left, right) columns row by row from (x, y) down, lit from the lamp's side."""
    on = np.zeros((N, N), bool)
    for j, (a, b) in enumerate(rows):
        on |= box(x + a, y + j, x + b, y + j)
    T.put(on, ramp, step)
    T.lift(on & ~shifted(on, 1, 0), 1.4)
    T.lift(on & ~shifted(on, -1, 0), -1.4)
    return on


def mitten(T, x, y, ramp, step):
    T.put(box(x, y, x + 1, y + 2), ramp, step)
    T.dot(x, y, ramp, step + 1.2)


def ladder(T, a, b, wide, step=4.6):
    """A wooden ladder that leans from its foot a to its top b, seen a little from the side: two rails, rungs only between them."""
    n = int(abs(b[1] - a[1]))
    for k in range(n + 1):
        x, y = a[0] + (b[0] - a[0]) * k / n, a[1] - k
        if k % 4 == 2:
            T.put(box(round(x) + 1, y, round(x) + wide - 1, y), 'wi_plank', step + .6)
        T.dot(x, y, 'wi_plank', step + 1.6)
        T.dot(round(x) + wide, y, 'wi_plank', step - 1.0)


def lamp(T, art):
    """Two work lamps on plain stands: a bowl on a pole."""
    f = PLAN[art]['foot']
    for (x, y), left in ((PLAN[art]['lamp'], False), (PLAN[art]['second'], art)):
        d = 1 if left else -1
        T.put(box(x + 2 * d, y + 2, x + 2 * d, f - 3), 'wi_steel', 3.4)
        T.sprite(['.kkk.', 'kkkkW', 'kkkWW', '.kWWw', '..Ww.'], x - (1 if left else 3), y + 2, dict(k=('wi_steel', 2.0), W=('wi_globelamp', 9.6), w=('wi_globelamp', 7.4)), flip=left)


def glow(im, art):
    """The lamps' light in the air round their bowls."""
    for (x, y), far in ((PLAN[art]['lamp'], 9.0), (PLAN[art]['second'], 7.0)):
        w = np.clip(1 - np.hypot(XX - x - (-1 if art and far < 8 else 1), YY - y - 1) / far, 0, 1) ** 2 * .5
        w = np.round(w * 14) / 14 * (YY < PLAN[art]['shore'])
        if not art:
            w = w * ((YY > 27) | (XX < 10))
        im[:] = im + (255 - im) / 255 * np.array([255, 190, 110.]) * w[..., None]


def pool(T, art):
    """The lamp's pool on the trodden snow, amber melting into blue."""
    f = PLAN[art]['foot']
    wave = 3.0 * (vn(XX / 6.0, YY / 1.6, 1.0, 31) - .5)
    w = np.clip(1 - np.hypot((XX - 12 + wave) / 27, (YY - f - 1) / 10.0), 0, 1)
    T.put(w > .12, 'wi_carved', whole(np.minimum(3.2 + 3.6 * w, 6), 2))


# ---- the tale, by pose
# how hard each carver works: 2 full strokes, 1 small and careful ones, 0 the tool rests; look: where the head turns
LOUD = {'left': {0: 2, 19: 0, 24: 1, 29: 2}, 'mid': {0: 2, 20: 0, 25: 1, 30: 2}, 'right': {0: 2, 21: 0, 25: 1, 30: 2}}
TURN = {'left': {0: 'work', 19: 'child', 24: 'work'}, 'mid': {0: 'work', 20: 'child', 25: 'work'}, 'right': {0: 'work', 21: 'child', 25: 'work'}}
CHILD_ACT = {'do': {0: 'watch', 9: 'lean', 12: 'blown', 14: 'gape', 18: 'hush', 23: 'us', 28: 'watch'}}
CRUMBS = (30, 1, 4)                                                             # the pose at which each crumb comes off the scraper
ON_NOSE = {0: 0, 3: 1, 6: 2, 9: 3, 12: 0}                                       # how many lie on the nose
BLOW = 12


def stroke_at(who, p, late=0):
    """How far a tool has gone in its stroke, 0 to 2 pixels."""
    hard = at_pose(LOUD[who], p)
    return [0, 1, 2, 1][(p + late) % 4] if hard == 2 else [0, 0, 1, 1][(p + late) % 4] if hard else 1


def side_at(art, y):
    """The column where the bear's shoulder meets the sky at a row."""
    x, up, a, b = PLAN[art]['body'][0][:4]
    v = (y - PLAN[art]['foot'] + up) / b
    return x - a * np.sqrt(max(0, 1 - v * v))


def carver_left(T, art, p):
    x, y = PLAN[art]['left']
    f = PLAN[art]['foot']
    n = f - 7 - y - 17                                                          # the ladder: its foot in the snow left of the bear's nose, the other rail behind the head
    for k in range(n + 1):
        q = round(x - (x - 11) * k / n)
        T.dot(q, y + 17 + k, 'wi_plank', 5.4)
        if k < n - 3:
            T.dot(q + 7, y + 17 + k, 'wi_plank', 4.0)
        if k and k % 4 == (0 if art else 3):                                    # the boots stand on the second rung
            T.put(box(q + 1, y + 17 + k, q + 6, y + 17 + k), 'wi_plank', 4.6)
    for i, step in ((1, 3.6), (5, 4.6)):
        T.put(box(x + i, y + 17, x + i + 1 + (i == 1), y + 22), 'wi_denim', step)
        T.put(box(x + i, y + 23, x + i + 2, y + 24), 'wi_iron', 2.4)
    coat(T, x, y + 8, [(2, 6), (1, 7), (1, 7), (0, 7), (0, 7), (0, 7), (0, 7), (0, 7), (0, 7)], 'wi_cloth_yellow', 4.0)
    limb(T, [(x + 2, y + 10), (x + 1, y + 13), (x, y + 15)], 'wi_cloth_yellow', 6.0, .9)    # the other hand holds the rail
    mitten(T, x - 1, y + 16, 'wi_cloth_teal', 4.6)
    turned = at_pose(TURN['left'], p) == 'child'
    head(T, 'left', x, y + turned, left=turned)


def left_arm(T, art, p):
    """In front of the bear: the arm and the scraper, whose blade lies flat on the shoulder."""
    x, y = PLAN[art]['left']
    if not art:                                                                 # the face's back is low: the blade lies flat on top of the shoulder
        h = x + 14 + stroke_at('left', p)
        limb(T, [(x + 4, y + 10), (x + 7, y + 12), (h, y + 8)], 'wi_cloth_yellow', 5.0, 1.1)
        T.put(box(h, y + 8, h + 3, y + 8), 'wi_steel', 8.6)
        mitten(T, h, y + 6, 'wi_cloth_teal', 5.0)
        return
    q = y + 12 + 2 * stroke_at('left', p)
    c = [int(round(side_at(art, q + k))) for k in range(4)]
    h = c[1] - 5
    limb(T, [(x + 4, y + 10), (x + 6, y + 14), (h, q + 1)], 'wi_cloth_yellow', 5.0, 1.1)
    for i in (1, 2, 3):
        T.dot(h + 1 + i, q + 1, 'wi_plank', 6.0)
    for k in range(4):
        T.dot(c[k], q + k, 'wi_steel', 8.6)
    mitten(T, h, q, 'wi_cloth_teal', 5.0)


def carver_mid(T, art, p):
    """In the art this one trims the block at the right, on the face the bear's back at the left."""
    x, y = PLAN[art]['mid']
    low, high, top, rung = (-1, 9, 12, 14) if art else (-3, 9, 7, 13)           # the ladder: two rails that stand above the back, a level rung below the arm
    T.put(box(x + low, y + rung, x + high, y + rung), 'wi_plank', 4.6)
    T.put(box(x + low, y + top, x + low, y + 26), 'wi_plank', 5.6)
    T.put(box(x + high, y + top, x + high, y + 26), 'wi_plank', 4.6)
    coat(T, x, y + 9, [(2, 6), (1, 7), (1, 7)] + [(0, 7)] * 9 if art else [(1, 6), (0, 7)] + [(-1, 7)] * 9, 'wi_cloth_green', 4.4)
    turned = at_pose(TURN['mid'], p) == 'child'
    head(T, 'mid', x, y + (turned and art), left=turned or not art, mouth='oh' if turned else 'flat')


def mid_arm(T, art, p):
    """The small shovel."""
    x, y = PLAN[art]['mid']
    s = stroke_at('mid', p, 2)
    if art:
        q = y + 12 + s
        limb(T, [(x + 4, y + 11), (x + 5, y + 14), (x + 7, q + 1)], 'wi_cloth_green', 5.4, 1.1)
        T.dot(x + 10, q + 1, 'wi_plank', 6.4)
        T.put(box(x + 11, q, x + 11, q + 2), 'wi_steel', 5.0)
        T.put(box(x + 12, q - 1, x + 12, q + 2), 'wi_steel', 7.4)
        mitten(T, x + 8, q, 'wi_neonrose', 5.0)
        limb(T, [(x + 2, y + 11), (x + 1, y + 14), (x, y + 15)], 'wi_cloth_green', 6.4, .9)    # the other hand holds the rail
        mitten(T, x - 2, y + 15, 'wi_neonrose', 4.4)
    else:
        q = y + 15 + s
        limb(T, [(x, y + 11), (x - 1, y + 14), (x + 1, q + 1)], 'wi_cloth_green', 6.4, .9)      # from the shoulder's outer edge, bent at the elbow
        T.put(box(x - 1, q + 3, x + 3, q + 3), 'wi_steel', 8.6)
        mitten(T, x + 1, q, 'wi_neonrose', 5.0)
        limb(T, [(x + 7, y + 11), (x + 9, y + 10)], 'wi_cloth_green', 3.2, .9)    # the other hand lies on the block
        mitten(T, x + 10, y + 8, 'wi_neonrose', 4.4)


def carver_right(T, art, p):
    x, y = PLAN[art]['right']
    f = PLAN[art]['foot']
    ladder(T, (x, f + 1), (x - 2, y + 15), 7)
    rung = next(q for q in range(y + 24, f) if (f + 1 - q) % 4 == 2)             # both boots stand on one rung
    for i, step in ((4, 3.4), (0, 4.4)):
        T.put(box(x + i, y + 17, x + i + 2, rung - 3), 'wi_denim', step)
        T.put(box(x + i, rung - 2, x + i + 2, rung - 1), 'wi_iron', 2.4)
    coat(T, x, y + 8, [(2, 6), (1, 7), (1, 8), (1, 8), (1, 8), (1, 8), (1, 8), (1, 8), (1, 8)], 'wi_cloth_rust', 5.0)
    look = at_pose(TURN['right'], p) == 'child'
    head(T, 'right', x, y + look, left=True, mouth='oh' if look else 'flat')
    s = stroke_at('right', p, 1)
    hx, hy = x - 4 + s, y + 9
    for k in range(10 if art else 4):                                           # the long saw, its teeth in the snow
        T.dot(hx - 1 - k, hy + 1 + k // 2, 'wi_steel', 8.8)
        T.dot(hx - 1 - k, hy + 2 + k // 2, 'wi_steel', 6.0 if k % 2 else 3.4)
    limb(T, [(x + 5, y + 11), (x + 3, y + 15), (x, y + 16)], 'wi_cloth_rust', 3.6, 1.0)    # the other hand holds the rail
    mitten(T, x - 2, y + 15, 'wi_cloth_white', 5.6)
    limb(T, [(x + 4, y + 10), (x + 2, y + 13), (hx + 3, hy + 2)], 'wi_cloth_rust', 6.0, 1.1)
    mitten(T, hx, hy, 'wi_cloth_white', 7.0)


def child(T, art, p):
    f = PLAN[art]['foot'] + 2
    do = at_pose(CHILD_ACT['do'], p)
    x, y = 0 + (do == 'lean') - (do in ('blown', 'gape')), f - 17
    for i in (2, 5):
        T.put(box(i, f - 2, i + 1, f - 1), 'wi_denim', 4.4)
        T.put(box(i, f, i + 2, f), 'wi_iron', 2.0)
    coat(T, 0, y + 10, [(2, 6), (1, 7), (1, 7), (1, 7), (1, 7)], 'wi_neonrose', 3.6)
    C = CAST['child']['ink']
    rows = (WINK if p in (25, 26) else FRONT) if do == 'us' else CHILD
    if do == 'blown':
        rows = ['.oo.....', '.oo.....'] + rows[2:]
    T.sprite(rows, x, y + 9, C)
    if do == 'us':
        T.put(box(1, y + 10, 6, y + 10), 'wi_cloth_yellow', 6.0)
        limb(T, [(1, y + 12), (2, y + 14), (3, y + 12)], 'wi_neonrose', 4.6, 1.0)
        T.put(box(2, y + 10, 4, y + 11), 'wi_cloth_plum', 5.0)
        T.put(box(3, y + 8, 3, y + 9), 'wi_cloth_plum', 6.0)
        return
    T.put(box(x + 2, y + 10, x + 6, y + 10), 'wi_cloth_yellow', 6.0)
    if do == 'blown':
        for i in (4, 5):
            T.dot(x + i, y + 6, *C['m'])
    else:
        T.dot(x + 5, y + 6 - (do == 'hush'), *C['e'])
    T.dot(x + 6, y + 8, *C['m'])
    if do == 'gape':
        T.dot(x + 5, y + 8, *C['m'])
    if do == 'hush':
        limb(T, [(3, y + 12), (5, y + 14), (7, y + 12)], 'wi_neonrose', 4.6, 1.0)
        T.put(box(7, y + 10, 9, y + 11), 'wi_cloth_plum', 5.0)
        T.put(box(8, y + 7, 8, y + 9), 'wi_cloth_plum', 6.4)
    elif do in ('blown', 'gape'):
        limb(T, [(3, y + 12), (6, y + 13)], 'wi_neonrose', 4.6, 1.0)
        mitten(T, 7, y + 11, 'wi_cloth_plum', 5.0)
    else:
        limb(T, [(3, y + 12), (4, y + 13)], 'wi_neonrose', 4.6, 1.0)
        mitten(T, 5, y + 13, 'wi_cloth_plum', 5.0)


# ---- crumbs and breath
def crumbs(T, art, p):
    f = PLAN[art]['foot']
    way = [(28, f - 24), (26, f - 22), (22, f - 19), (19, f - 15), (16, f - 13)]
    for s in CRUMBS:
        k = (p - s) % BEATS
        if k < 5:
            T.dot(*way[k], 'wi_carved', 9.6)
    n = at_pose(ON_NOSE, p)
    for x, up in (((15, 12), (14, 12), (16, 12), (15, 13), (14, 13))[:[0, 1, 3, 5][n]]):
        T.dot(x, f - up, 'wi_carved', 9.8)


def chips(T, art, p):
    """What flies off the block while the tools go hard."""
    if at_pose(LOUD['mid'], p) != 2:
        return
    x, y = PLAN[art]['right']
    for late, way in ((0, [(-9, 5), (-10, 3), (-12, 3), (-13, 5)]), (4, [(-6, 5), (-6, 2), (-7, 0), (-8, 2)]), (2, [(-10, 15), (-10, 18), (-11, 22), (-11, 27)]), (6, [(-7, 15), (-7, 19), (-8, 24), (-8, 30)]), (5, [(-13, 16), (-14, 19), (-15, 23), (-15, 28)])):
        k = (p + late) % 8
        if k < 4:
            a, b = way[k]
            if art or b > (22 if a < -12 else 18):                              # on the face none crosses a coat or a mitten
                T.dot(x + a, y + b, 'wi_carved', 9.0 if b < 9 else 8.0)


CLOUD = [(0, ['..bb', '.bbb', 'abb.', '..a.']),                                 # rows risen, and the shape at each pose
         (0, ['..aa..', '.bbbb.', 'abbbbb', 'abbbba', '..bba.']),
         (5, ['..ab..', '.bbbba', 'abbbbb', '.bbbba', '..ba..']),
         (9, ['....a.', '..abb.', '.abbba', 'a.bb..', '....a.']),
         (13, ['..a..', '.ab.a', 'a..b.', '..a..'])]


def breath(im, art, p):
    """The bear breathes out: the crumbs leave its nose as one puff, which climbs, thins and is gone."""
    f = PLAN[art]['foot']
    k = p - BLOW
    if 0 <= k < len(CLOUD):
        up, rows = CLOUD[k]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    a = (.95, .92, .8, .6, .35)[k] * (1 if ch == 'b' else .7)
                    q, r = 14 - len(row) + i, f - 10 + j - up
                    im[r, q] = im[r, q] * (1 - a) + np.array([255, 236, 200.]) * a


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    T = Tones()
    dusk(T, art)
    pool(T, art)
    T.lay(im)
    glow(im, art)
    T = Tones()
    lamp(T, art)
    carver_left(T, art, p)
    carver_mid(T, art, p)
    block(T, art)
    if art:
        mid_arm(T, art, p)
    bear(T, art)
    if not art:
        mid_arm(T, art, p)
    crumbs(T, art, p)
    left_arm(T, art, p)
    chips(T, art, p)
    carver_right(T, art, p)
    child(T, art, p)
    T.lay(im)
    breath(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'carvers at a block of snow')


if __name__ == '__main__':
    skies = {'blue dusk': [(y, pk.shade('wi_bluedusk', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
