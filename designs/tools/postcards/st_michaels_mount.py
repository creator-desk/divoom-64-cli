"""st-michaels-mount: St Michael's Mount off Cornwall at low tide in the early morning, the first walkers on the stone causeway; United Kingdom, on a 64x64 LED panel.

The picture. The Mount stands in Mount's Bay as it is seen from the Marazion shore: a steep cone of granite, dark trees over its lower slopes, bare crags above them, and on the top a low, broad, blocky
castle of grey granite with a square battlemented tower and uneven roofs. At its foot a stone quay with one row of cottages. Low sun from the left: honey on the crags and the tree tops, blue shade
on the other side. A causeway of large flat setts comes in from the near left, wet and shining, bends behind a weedy rock and runs on to the quay, narrower all the way. The sand is lilac and gold,
and the pools beside the way hold the sky and a broken picture of the island. A great white egret fishes in the near pool of the art version.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Two walkers come in from the left and stop, because a slow swell has slid over the low middle of the way. The thin water
draws back sett by sett with a lit edge (frame 0); they walk across, one with boots in hand, and pass behind the rock; a last wavelet slides over the low place and drains; the next swell comes.

How it closes. The way in lies beyond the left edge and the way out behind the rock, so nobody turns back and nobody vanishes: the pair seen small on the far part of the way is the same pair one loop
later, going from the rock to the quay. The water ends as it began, on one curve (`tide`).

The face. The clock and the date stand on plain sky, and nothing is drawn above row 28: the tower's top is row 29. The Mount is lower and wider there, and the castle is drawn again at that size.

The place. An island of granite about 70 m high with its castle, a castle and a church with an embattled tower on its summit, a harbour and a village at its foot, and a causeway of granite setts, about 500 m
long, open from mid tide to low water. Not a town on a rock and no spire. The wood on its slopes lost most of its trees in a storm in 2026; it is drawn here as it stood before.

Scale. The eye stands about 4 m up on the shore (3 m on the face), looking through a long lens. Art: horizon on row 36; walkers 9 rows at the edge of the water, 5 at the rock, 2 on the far part; the way 3.6 m
wide; the island 30 rows for 70 m, so drawn about twice as steep as it is; the egret 7 rows for a true 6. Face: horizon on row 46, walkers 8 rows, the island 18 rows."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'st-michaels-mount'
FRAMES, SPEED = 48, 200
META = {"title": "St Michael's Mount", "category": "nature",
        "description": "Early morning at low tide off Cornwall: the last thin water slides off the stone causeway and the first walkers cross between the pools to St Michael's Mount. "
                       "#stmichaelsmount #cornwall #pixelart"}
TEXT = ('#081640', '#4C0C2A')          # the series' pair for pale winter skies

pk.register_ramps({
    # from the opener of the series (cotswold_frost.py)
    'uk_dawn': pk.make_ramp(['#34466E', '#5E759E', '#8A9FC2', '#C2B4C4', '#F0CDB0', '#FFECC8']),
    'uk_sea': pk.make_ramp(['#101C34', '#203654', '#3A5674', '#627E94', '#9CB0B8', '#DCE0DA']),
    'uk_foam': pk.make_ramp(['#33486A', '#647E9C', '#98AEC0', '#C8D4D6', '#ECEAE0', '#FFFAEC']),
    'uk_stonetile': pk.make_ramp(['#1C2744', '#384868', '#5E6E8C', '#8E7064', '#C4905C', '#F0CE90']),
    'uk_gull': pk.make_ramp(['#1E2436', '#4A566C', '#7E8CA0', '#B4BEC6', '#E4E2D8', '#FFFAEE']),
    'uk_iron': pk.make_ramp(['#0A0C18', '#1A1E2E', '#303646', '#50545E', '#848078', '#C8B898']),
    'uk_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    'uk_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'uk_cloth_red': pk.make_ramp(['#34102E', '#701632', '#AE2632', '#DC4C3C', '#F88E6C', '#FFD8BE']),
    'uk_cloth_yellow': pk.make_ramp(['#4E2E3C', '#966034', '#D89A30', '#FAC84C', '#FFE692', '#FFF8D6']),
    'uk_cloth_teal': pk.make_ramp(['#0E2A4E', '#145A78', '#208E94', '#58BEB0', '#A6E0CC', '#ECF8EA']),
    'uk_cloth_navy': pk.make_ramp(['#0C1230', '#1A2650', '#304476', '#5C74A2', '#9CB0CC', '#E4EAEE']),
    'uk_cloth_plum': pk.make_ramp(['#201240', '#46286A', '#744492', '#A67CBC', '#D6B6DC', '#F6ECF2']),
    # granite crags: blue in shade (1-4), mauve (5), honey in the low sun (6-8)
    'uk_mount_rock': pk.make_ramp(['#1C2646', '#364266', '#5E668A', '#A88676', '#E4B078', '#FFE0A4']),
    # the castle's dressed granite: greyer and paler than the crags
    'uk_mount_wall': pk.make_ramp(['#222C4E', '#445074', '#727C96', '#ACA09C', '#E2C8A2', '#FFF0CC']),
    # pines and evergreen oaks: blue-green shade, olive, gold where the sun touches the tops
    'uk_mount_wood': pk.make_ramp(['#0C182A', '#162C38', '#26443E', '#50643C', '#9C8C40', '#E0C066']),
    # wet sand: slate violet, lilac, rose, gold
    'uk_mount_sand': pk.make_ramp(['#343A60', '#565680', '#807698', '#B0949E', '#DCB696', '#FAE0B0']),
    # wet setts: dark joints, blue-grey, silver, cream gold
    'uk_mount_sett': pk.make_ramp(['#282C4C', '#4E526E', '#7E7E8E', '#B4A49C', '#E2CAA6', '#FFF2D0']),
    # seaweed: black-brown to olive gold
    'uk_mount_weed': pk.make_ramp(['#12121E', '#262428', '#40382A', '#665630', '#967E40', '#CEB066']),
})
FINE = ('uk_dawn', 'uk_sea', 'uk_foam', 'uk_mount_sand')   # quarter steps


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def tidy(mask):
    """A mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m


# ---- the castle, by hand: L wall in the sun, W wall, S wall in shade, D deep shade, R lit roof, r roof in shade, v and s windows, T lit top edge, k chimney
CASTLE = {
    True: ['...........T.T.T........',
           '...........LLWSS........',
           '...........LLWSS........',
           '....k......LvWSS....k...',
           '...RRrr....LLWSSRRrrr...',
           'T..RRRrr.T.LLWSSrrrrr.T.',
           'LT.LLLLLTTTLLWSSWSSSSTSS',
           'LLLLvLLLLLLLLWSDWWSSSSSS',
           'LLLLLLLWLvLLWWSDWWSSSsSD',
           'LLLLLLWWLLLWWWDDWWSSSSDD',
           'LLL.LLWW..LWWW.DWW.SSD..',
           '.L...LW.....W......S....'],
    False: ['.......T.T.T....',
            '.......LLWSS....',
            '...k...LvWSS..k.',
            '..RRrr.LLWSSRRr.',
            'T.RRRrTLLWSSrrrT',
            'LTLLLLLLLWSDWSSS',
            'LLLvLLLLWWSDWWsS',
            'LLLLLWLLWWSDWSSD',
            'LL.LLW.LWW.DW.SD'],
}
STONE = {'T': ('uk_mount_wall', 8.6), 'L': ('uk_mount_wall', 7.4), 'W': ('uk_mount_wall', 5.4), 'S': ('uk_mount_wall', 3.0), 'D': ('uk_mount_wall', 2.0),
         'R': ('uk_stonetile', 5.0), 'r': ('uk_stonetile', 3.0), 'v': ('uk_mount_wall', 3.4), 's': ('uk_mount_wall', 1.0), 'k': ('uk_mount_wall', 5.0)}
# the row of cottages under the hill: R roof in the sun, r its shade, c white wall, n cream wall, s wall in shade, w window, d door, k chimney
COTTAGES = {
    True: ['..k.....k.....k..',
           '.RRRrRRRRrRRRRRr.',
           'RRRRrRRRRrRRRRRrr',
           'cwcdsnwndscwccdss',
           'cccdsnnndsccccdss'],
    False: ['.k...k...',
            'RRRrRRRr.',
            'cwcsndnss'],
}
HOUSE = {'R': ('uk_stonetile', 3.4), 'r': ('uk_stonetile', 2.0), 'c': ('uk_mount_wall', 8.8), 'n': ('uk_mount_wall', 7.4), 's': ('uk_mount_wall', 4.0), 'w': ('uk_iron', 4.6), 'd': ('uk_iron', 3.4),
         'k': ('uk_mount_wall', 6.0)}

PLAN = {
    True: dict(level=36, base=37, sky=[(0, 2.2), (12, 3.2), (24, 4.8), (32, 6.6), (36, 8.0)],
               line=[(1, 37), (3, 35), (7, 34), (9, 32), (12, 31), (14, 28), (17, 27), (18, 23), (20, 20), (22, 16), (45, 16), (46, 20), (48, 22), (49, 26), (52, 27), (53, 31), (56, 32), (58, 34), (62, 36), (63, 37)],
               castle=(22, 18), spine=[(14, 35), (24, 38), (37, 43)], woods=[(0, 27), (14, 27), (20, 26), (26, 30), (31, 27), (36, 25), (41, 29), (46, 28), (52, 31), (63, 35)],
               cottages=(10, 34), quay=(5, 28, 35), eye=4.0, wide=3.6,
               way=[(37, 29), (38, 31), (39, 34), (40, 38), (41, 43), (42, 48), (43, 52), (45, 54), (47, 51), (49, 44), (52, 35), (55, 26), (59, 16), (64, 7)],
               pools=[(17, 46.5, 21, 5.2), (54, 59, 15, 3.6), (30, 41, 9, 0.8), (62, 40, 4, 0.8), (33, 63, 8, 1.2)], squash=1.55,
               dip=(33, 12, 46), rock=dict(seed=79, x=54, foot=51, line=[(46, 51), (47, 48), (48, 45), (50, 43), (53, 42), (57, 43), (60, 44), (62, 47), (64, 49)]),
               walk=[(0, -7, 60.5), (9, 13, 57.5), (15, 13, 57.5), (24, 34, 53), (30, 50, 48.5), (32, 55, 47.5)], gap=7, fine=8, joint=5.0, blur=6, vary=0.8, bird=(51, 60)),
    False: dict(level=46, base=47, sky=[(0, 3.1), (5, 3.35), (24, 3.6), (34, 4.3), (42, 5.9), (46, 7.6)],
                line=[(5, 47), (8, 45), (12, 44), (14, 42), (17, 41), (19, 38), (22, 37), (23, 35), (38, 35), (39, 38), (42, 39), (44, 42), (48, 43), (51, 45), (55, 47)],
                castle=(23, 37), spine=[(34, 34), (40, 35), (47, 37)], woods=[(0, 40), (14, 40), (20, 41), (26, 39), (32, 39), (38, 41), (44, 42), (50, 44), (63, 46)],
                cottages=(13, 45), quay=(9, 25, 46), eye=3.0, wide=3.4,
                way=[(47, 26), (48, 30), (49, 35), (50, 41), (51, 45), (53, 47), (55, 41), (57, 33), (59, 24), (61, 17), (64, 9)],
                pools=[(17, 54, 20, 3.4), (57, 61, 12, 2.2), (30, 50, 8, 0.7), (62, 49, 4, 0.7)], squash=2.0,
                dip=(30, 11, 53), rock=dict(seed=86, x=47, foot=58, line=[(41, 58), (42, 55), (43, 52), (45, 49), (50, 49), (53, 51), (55, 54), (57, 58)]),
                walk=[(0, -6, 61.5), (9, 13, 60), (15, 13, 60), (24, 31, 57.5), (30, 45, 55), (32, 49, 54)], gap=6, fine=10, joint=5.7, blur=2, vary=2.6, bird=None),
}


def interp(pts, x):
    return np.interp(x, *zip(*pts))


def cells(px, py, wide, tall, seed, jitter=0.8):
    """For each point the nearest of a jittered grid of middles: (id, dx, dy) with dx and dy in cell widths."""
    gx, gy = np.floor(px / wide), np.floor(py / tall)
    best, who, bx, by = np.full(px.shape, 1e9), np.zeros(px.shape), np.zeros(px.shape), np.zeros(px.shape)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            cx, cy = gx + i, gy + j
            mx = cx + 0.5 + jitter * (_hash(cx, cy, seed) - 0.5)
            my = cy + 0.5 + jitter * (_hash(cx, cy, seed + 1) - 0.5)
            dx, dy = px / wide - mx, py / tall - my
            d = dx * dx + dy * dy
            m = d < best
            best, who, bx, by = np.where(m, d, best), np.where(m, cx * 91 + cy * 7, who), np.where(m, dx, bx), np.where(m, dy, by)
    return who, bx, by


def crag(T, on, axis, wide, tall, seed, slant, soft):
    """Granite in leaning blocks: each block a face toward the sun on the left, a face away from it, a lit upper edge and a crack at its foot."""
    lean = np.sign(XX - axis) * slant
    who, dx, dy = cells(XX - lean * YY + 200, YY + 200, wide, tall, seed)
    own = _hash(who, who * 0.37, 5) - 0.5
    side = (XX - axis) / soft
    lit = np.where(side < -0.4, 7.0, np.where(side < 0.5, 5.4, 3.4))
    turn = 0.1 * (own > 0) - 0.05
    s = lit + 1.0 * own + np.where(dx < turn, 0.6, -1.5) + np.where(dy < -0.30, 0.8, 0) - 1.2 * (dy > 0.40)
    T.put(on, 'uk_mount_rock', whole(np.clip(s, 1.4, 8.6), 1))


def island(T, P, art):
    """The Mount: a skyline by hand, granite crags in leaning blocks, honey toward the sun on the left and blue away from it, dark trees over the lower slopes, the castle on top."""
    top = np.round(interp(P['line'], XX) + 0.9 * (vn(XX, 0 * XX, 1.6, 3) - 0.5))
    on = (YY >= top) & (YY <= P['base']) & (XX >= P['line'][0][0]) & (XX <= P['line'][-1][0])
    crag(T, on, interp(P['spine'], YY), 5.6 if art else 4.2, 4.6 if art else 3.8, 11, 0.32, 6 if art else 4)
    # the trees: round crowns, each laid over the ones behind it
    rng = np.random.default_rng(8 if art else 4)
    crowns = []
    for _ in range(300 if art else 170):
        x, y = rng.uniform(P['line'][0][0] + 2, P['line'][-1][0] - 2), rng.uniform(P['base'] - 15, P['base'])
        crowns.append((y, x, rng.uniform(1.5, 2.9) * (1 if art else 0.75), rng.uniform(-0.5, 0.5)))
    for y, x, r, o in sorted(crowns):
        edge = interp(P['woods'], x) + 2.0 * (float(vn(x, 0.0, 4.0, 21)) - 0.5)
        if y - r < edge or y < interp(P['line'], x) + 0.5:
            continue
        ex, ey = (XX - x) / r, (YY - y) / (r * 0.95)
        m = (ex * ex + ey * ey < 1) & (YY <= P['base'])
        sun = 1.0 if x < interp(P['spine'], y) - 5 else 0.5 if x < interp(P['spine'], y) + 1 else 0
        up = -0.7 * ex - 0.75 * ey
        T.put(m, 'uk_mount_wood', whole(np.where(up > 0.5, 3.4 + 3.2 * sun, np.where(up > -0.25, 2.6 + 0.8 * sun, 1.4)) + o, 1))
    T.sprite(CASTLE[art], P['castle'][0], P['castle'][1], STONE)


def harbour(T, P, art):
    """The foot of the island on the near side: one row of cottages behind a stone quay."""
    x0, x1, y = P['quay']
    T.sprite(COTTAGES[art], *P['cottages'], HOUSE)
    T.put((XX >= x0) & (XX <= x1) & (YY >= y) & (YY <= P['base']), 'uk_mount_wall', np.where(YY == y, 7.0, 3.6))
    T.put((XX >= x0) & (XX <= x1) & (YY == P['base']), 'uk_mount_wall', whole(2.2 + 1.4 * vn(XX, YY, 2.0, 5), 1))


def scenery(art):
    """The still picture above the sand, as colour."""
    P = PLAN[art]
    T = Tones()
    T.put(YY <= P['level'], 'uk_dawn', whole(interp(P['sky'], YY), 4))
    T.put(YY >= P['level'], 'uk_sea', 6.4)
    T.put(YY == P['level'], 'uk_sea', 7.6)
    island(T, P, art)
    harbour(T, P, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def lane(P):
    """The causeway on the panel: for each pixel how far across it lies (-1 left edge, 1 right edge) and its half width in pixels. Where it runs sideways a row covers all it passes over."""
    half = np.maximum(1.4, 0.5 * P['wide'] * (YY - P['level']) / P['eye'])
    a, b = interp(P['way'], YY - 0.5), interp(P['way'], YY + 0.5)
    half = half + 0.5 * np.abs(b - a)
    return (XX - (a + b) / 2) / half, half


START = 15                                                 # the pose of the story that frame 0 shows


def tide(q):
    """How high the thin water stands over the low place, 0 to 1: the swell slides over, draws back sett by sett, and one small wavelet comes after it."""
    return float(np.interp(q % BEATS, [0, 2, 7, 10, 14, 22, 26, 28, 30, 32], [0.02, 0.05, 0.9, 1.0, 0.66, 0.0, 0.0, 0.30, 0.22, 0.02]))


def ground(P, q):
    """Everything below the island: wet sand, pools, the way, the water over its low place. Returns the colours and the mask of what shines: water and wet stone."""
    im = scenery(P['art'])
    h, b = P['level'], P['base']
    flat = YY > b
    far = np.maximum(YY - h, 0.5)
    sky = im.copy()
    G = Tones()
    r = vn(XX / (2 + far * 0.55), 7 * np.log(far), 1.0, 31)          # long flat ripples that draw together with distance
    G.put(flat, 'uk_mount_sand', whole(np.clip(3.7 + 2.4 * (r - 0.5) + 0.8 * (XX < 30) - 0.02 * far, 2.6, 8), 1))
    G.put(flat & (r > 0.74) & (XX < 44), 'uk_mount_sand', 6.8)                       # crests the sun touches
    d = np.full((N, N), 9.0)
    for x, y, rx, ry in P['pools']:
        d = np.minimum(d, np.hypot((XX - x) / rx, (YY - y) / ry))
    d = d + 0.4 * (vn(XX / 5.0, YY / 1.6, 1.0, 47) - 0.5)
    high = tide(q)
    near = np.exp(-((XX - P['dip'][0]) / 16) ** 2)
    pool = flat & (d < 1 + 0.35 * high * near)
    G.put(flat & ~pool & shifted(pool, 0, 1), 'uk_mount_sand', 3.0)
    G.lay(im)
    # the sky and the island in still water, drawn together in height and a little broken
    mir = np.clip(np.round(b - (YY - b - 1) * P['squash']), 0, N - 1).astype(int)
    shift = np.round(1.3 * np.sin(YY // 2 * 2.1)).astype(int)
    ref = sky[mir, np.clip(XX.astype(int) + shift, 0, N - 1)] * 0.63 + np.array([8, 20, 44])
    im[pool] = ref[pool]
    # the way: large flat setts, each its own tone, with dark joints and weed along the sides
    W = Tones()
    u, half = lane(P)
    way = flat & (np.abs(u) <= 1)
    who, dx, dy = cells(u * 1.9 + 40, 6.5 * np.log(far) + 40, 1.0, 1.0, 61, 0.5)
    other = (who != shifted(who, 1, 0)) | (who != shifted(who, 0, 1))
    own = _hash(who, who * 0.7, 3)
    edge = flat & ~way & (np.abs(u) <= 1 + 2.2 / half) & (far > 5)
    W.put(edge & (vn(XX / 1.6, YY, 2.2, 71) > 0.55), 'uk_mount_weed', whole(np.where(u < 0, 4.2, 2.8) + 1.6 * (vn(XX, YY, 1.3, 72) - 0.5), 1))
    W.put(way, 'uk_mount_sett', whole(7.7 + 2.0 * (own - 0.5), 2))
    W.put(way & other & (far > P['fine']), 'uk_mount_sett', whole(P['joint'] + P['vary'] * (own - 0.5) + 1.4 * (far < P['fine'] + P['blur']), 2))
    W.put(way & (far > 5) & ~shifted(way, 0, -1), 'uk_mount_sett', 2.4)             # the way stands a step above the sand: its near side is in shade
    W.put(way & (far <= 7), 'uk_mount_sett', whole(8.4 + 1.0 * (own - 0.5), 2))
    W.lay(im)
    # the thin sheet over the low place, one sett after another
    c, wide, first = P['dip']
    tall = 0.8 * np.abs((XX - c) / wide) ** 1.6 + 0.26 * own + 0.12 * (u + 1)
    reach = 1.25 * high
    sheet = way & (tall < reach) & (YY >= first)
    im[sheet] = 0.8 * ref[sheet] + 0.2 * im[sheet]
    bare = way & ~sheet
    rim = sheet & (shifted(bare, 1, 0) | shifted(bare, -1, 0) | shifted(bare, 0, 1) | shifted(bare, 0, -1))
    lit = rim & (shifted(rim, 1, 0) | shifted(rim, -1, 0)) & (tall > reach - 0.16)          # the lit crest at its edge, in short level runs
    for on, step in ((rim, 5.0), (lit, 8.4)):
        im[on] = colours('uk_foam', np.full((N, N), step))[on]
    return im, pool | way


# ---- the walkers, going right and away: side view, two steps
# h hat, H hair, s face, b rucksack, J jacket in the sun, j its shade, a hand, t trousers, k boots, o shoes carried by the laces
HEADS = {'a': ['hhh', 'Hss'], 'b': ['HHH', 'HHs']}
INK = {
    'a': dict(h=('uk_cloth_teal', 4.0), H=('uk_hair', 3.0), s=('uk_skin', 7.6), b=('uk_cloth_navy', 3.0), J=('uk_cloth_yellow', 6.2), j=('uk_cloth_yellow', 4.0), a=('uk_skin', 7.0), t=('uk_cloth_navy', 2.0),
              k=('uk_hair', 1.4)),
    'b': dict(H=('uk_hair', 1.0), s=('uk_skin', 4.4), b=('uk_cloth_red', 3.4), J=('uk_cloth_red', 6.0), j=('uk_cloth_red', 4.2), a=('uk_skin', 4.0), t=('uk_hair', 3.0), k=('uk_skin', 3.6), o=('uk_gull', 8.6)),
}


def person(who, tall, step):
    """A walker `tall` rows high as rows of letters: `step` 0 legs apart, 1 legs together, 2 standing."""
    if tall >= 7:
        coat = {7: 3, 8: 3, 9: 4, 10: 4}[min(tall, 10)]
        legs = min(tall, 10) - 2 - coat
        rows = ['.' + r + '.' for r in HEADS[who]]
        rows += (['bJJj.', 'bJJj.', 'bJjj.', '.JJja'] if coat == 4 else ['bJJj.', 'bJjj.', '.JJja'])
        if who == 'b':
            rows[-1] = 'oJJj.'
        if step == 0:
            rows += ['.ttt.', '.t.t.', 't...t', 'k...k'][-legs:] if legs == 4 else ['.ttt.', 't..t.', 'k..kk'] if legs == 3 else ['.ttt.', 'k..kk']
        else:
            rows += ['.tt..'] * (legs - 1) + ['.kk..'] if step == 1 else ['.tt..'] * (legs - 1) + ['.kkk.']
        return rows
    if tall >= 6:
        rows = {'a': ['.hh.', '.Hs.'], 'b': ['.HH.', '.Hs.']}[who] + ['bJj.', '.Jj.', '.Jj.'][:2]
        return rows + (['.tt.', 'k..k'] if step == 0 else ['.tt.', '.kk.'])
    return [{'a': '.h.', 'b': '.H.'}[who], '.Jj', '.Jj', '.tt', '.kk'][:1] + (['Jj.', 'Jj.', 'tt.', 'k.k'] if step == 0 else ['Jj.', 'Jj.', 'tt.', 'kk.'])


def party(P, q):
    """Where the two walkers are at pose q: (who, column, foot row, height, step)."""
    out = []
    ks, xs, ys = zip(*P['walk'])
    for n, who in enumerate('ab'):
        x, y = float(np.interp(q, ks, xs)), float(np.interp(q, ks, ys))
        tall = 1.7 * (y - P['level']) / P['eye']
        x -= n * P['gap'] * tall / 9
        still = ks[1] <= q <= ks[2]
        out.append((who, x, y + (0 if n == 0 else 0.6), int(round(tall)), 2 if still else (int(q) + n) % 2))
    return out


def walkers(im, P, q, wet):
    for who, x, y, tall, step in sorted(party(P, q), key=lambda w: w[2]):
        rows = person(who, tall, step)
        T = Tones()
        x0, foot = int(round(x)) - 2, int(round(y))
        T.sprite(rows, x0, foot, INK[who])
        # its own reflection in the wet stone, three rows, faint
        R = Tones()
        R.sprite(rows[::-1][:4], x0, foot + 4, INK[who])
        glass = im.copy()
        R.lay(glass)
        m = (R.step >= 0) & wet
        im[m] = 0.62 * im[m] + 0.38 * glass[m]
        T.lay(im)


def far_party(im, P, q):
    """The pair that went behind the rock a loop ago, small on the last of the way, going in to the harbour."""
    ys, xs = zip(*P['way'])
    top = [(x, y) for x, y in zip(xs, ys) if y <= P['base'] + 4]
    x0, x1 = P['rock']['line'][0][0] + 1, P['quay'][1] + 2
    for n, who in enumerate('ab'):
        x = x0 + (x1 - x0) * (q / BEATS) + 2 * n
        y = np.interp(x, *zip(*top))
        if n and x > x0:
            continue
        T = Tones()
        T.sprite(['J', 't'] if y > P['base'] + 1.4 else ['J'], x, y, {'J': INK[who]['J'], 't': INK[who]['t']})
        T.lay(im)


def rock(im, P):
    """The dark rock beside the way, weed over its lower half: whoever goes behind it is hidden."""
    R, W = P['rock'], Tones()
    top = np.round(interp(R['line'], XX) + 1.0 * (vn(XX, 0 * XX, 1.7, 77) - 0.5))
    on = (YY >= top) & (YY <= R['foot']) & (XX >= R['line'][0][0]) & (XX <= R['line'][-1][0])
    a = XX - R['x'] + 0.9 * (YY - R['foot']) + 3 * (vn(XX, YY, 3.0, 78) - 0.5)
    W.put(on, 'uk_mount_rock', np.where(a < -8, 6.0, np.where(a < -2, 4.6, 3.0)) + 0.8 * (vn(XX + 0.8 * YY, YY, 1.8, 82) > 0.6))
    W.put(on & (YY == top), 'uk_mount_rock', np.where(XX < R['x'] + 2, 7.0, 5.0))
    deep = R['foot'] - min(y for _, y in R['line'])
    weed = on & (YY > R['foot'] - 0.76 * deep + 0.68 * deep * vn(XX, 0 * XX, 2.6, R['seed']))
    W.put(weed, 'uk_mount_weed', whole(3.4 + 3.4 * (vn(XX, YY, 1.6, 80) - 0.5) + 1.2 * (XX < R['x'] - 2), 1))
    W.lay(im)


EGRET = {'up': ['.w...', 'ow...', '.w...', '.www.', '..wwg', '..l..', '..l..'], 'down': ['.....', '.....', '..ww.', '.wwww', 'w..wg', 'o.l..', '..l..']}


def frame_at(p, art):
    P = dict(PLAN[art], art=art)
    q = (p + START) % BEATS
    im, wet = ground(P, q)
    far_party(im, P, q)
    walkers(im, P, q, wet)
    rock(im, P)
    if P['bird']:
        T = Tones()
        T.sprite(EGRET['down' if 20 <= q < 24 else 'up'], *P['bird'], dict(w=('uk_gull', 9.0), g=('uk_gull', 6.0), o=('uk_cloth_yellow', 5.0), l=('uk_iron', 2.4)))
        T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tide')


if __name__ == '__main__':
    skies = {'low-tide morning': [(y, pk.shade('uk_dawn', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
