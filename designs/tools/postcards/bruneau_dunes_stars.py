"""bruneau-dunes-stars: a tall sand dune under a sky full of stars, a small observatory dome open, red torches, a kangaroo rat's tracks; the last of Idaho's seven on a 64x64 LED panel.

The picture. A clear September night at Bruneau Dunes, the series' only night. The great dune, the tallest single dune in North America, rises from the small lake at its foot: a broad heavy mound,
about three times as wide as it is tall, with a rounded summit. A sharp crest curves in an S from the summit across its face and ends before the ground, splitting it into a windward flank lit softly by
starlight and the skyglow low in the west and a slip face in deep shade. Its foot is mirrored in the lake, with bulrushes along the near shore. Over it the sky is full of stars and the Milky Way climbs soft and faint. On the flat ground this side of the lake stands a small
public observatory: a pale drum and dome, the dome's slit open with a telescope's tube just showing in dim red light. Two stargazers wait by its door with red torches, and a third comes along the sandy
path, the red light of the torch held low on the sand ahead. In the near sand runs a kangaroo rat's fine line of paired prints with the drag of its tail between them.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Quiet first: stars twinkle slowly. The walker's red pool of light slides along the prints and back. A kangaroo rat comes out of the
sage on the left and hops across the near sand in long bounds, big hind feet and tufted tail, into the sage on the right. A meteor crosses the sky once and one of the stargazers points to it; then quiet again.

The face. The dune lies low under the date, its rounded summit below row 26; the sky behind the clock and date is the night's deep blue, dark enough for the series' light pair; nothing at
x 10-54 above row 28 changes, so the stars there hold still and the meteor crosses the right column.

Scale (a person is 1.7 m). The eye is 1.8 m above the flat; a point lies 1.8 x (its px a metre) rows below the horizon. Art, horizon row 36: the dune 140 m high at about 1.3 km, 0.16 px a metre, 22 px from
its foot on the lake to the summit (row 14), about 66 px across; the lake from the dune's foot to about 110 m away (2.2 px a metre), the near shore at row 40; the observatory about 50 m away at 3.5 px a metre, its foot 6 rows
below the horizon (row 42): a 5 m drum and dome, 17 px across, the drum 2.5 m (9 px) and the dome 8.5 px high; the two stargazers by it 6 px (1.7 m); the walker on the path 10 rows below the horizon at
5.3 px a metre, 9 px; the prints 15 to 22 rows below (8 to 12 px a metre), each bound 2-4 px long; the kangaroo rat on them, about 30 cm with its tail, drawn 7 x 4 px,
about 1.6 times its size, so that its round body, big head, hind feet and tufted tail show. The face keeps the same sizes with the horizon at row 40.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bruneau-dunes-stars'
FRAMES, SPEED = 48, 200
META = {"title": "Bruneau Dunes", "category": "nature",
        "description": "The tallest single sand dune in North America rises over a small lake at Bruneau Dunes, Idaho, under a sky full of stars, while stargazers with red torches wait by a small "
                       "observatory with its dome open and a kangaroo rat hops across its own tracks. #idaho #nightsky #pixelart"}
# the series' light pair, for dusk and night: a clock in frost cream and a date in aspen gold (from the opener)
TEXT_LIGHT = ('#FFF8EC', '#FFD266')
# the highest step of each ramp safe behind TEXT_LIGHT (4.55:1 or more); checked in __main__
SAFE_LIGHT = {'id_night': 6.2, 'id_bruneau_sand': 5.0, 'id_bruneau_red': 3.6}

# The opener's ramps this design uses, and its own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # starry night: ink (0-1), deep blue (2-3), night blue (4-5), blue (6-7), silver (8-9), star cream (10)
    'id_night': pk.make_ramp(['#04081E', '#0A1640', '#16306A', '#2E5494', '#7894C8', '#F2F2E0']),
    # river and lake blue: deep (0-1), blue (2-3), lake blue (4-5), sky blue (6-7), silver (8-9), shine (10)
    'id_river': pk.make_ramp(['#0A1C48', '#183A76', '#2A60A0', '#5A8EC6', '#A2C4E2', '#EAF2F8']),
    # sagebrush: slate (0-1), grey green (2-3), sage (4-5), silver sage (6-7), pale (8-9), silver (10)
    'id_sage': pk.make_ramp(['#2A3440', '#4A5C5A', '#768A78', '#A2B096', '#CED6BC', '#F2F4E4']),
    # fieldstone, walls: ink (0-1), slate (2-3), grey (4-5), warm grey (6-7), pale (8-9), sunlit (10)
    'id_stone': pk.make_ramp(['#1E1E30', '#3E3E52', '#666478', '#928C98', '#C2BAB8', '#EEE6DC']),
    # wool, grey and white coats; here the observatory's pale dome: slate (0-1), grey violet (2-3), grey (4-5), silver (6-7), pale (8-9), cream (10)
    'id_wool': pk.make_ramp(['#2C2C48', '#545470', '#86849A', '#B4B0BC', '#DEDAD8', '#FFFCF4']),
    # steel, black paint; the telescope's tube: ink (0-1), blue black (2-3), slate (4-5), blue grey (6-7), sheen (8-9), pale (10)
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # hair, bark, dark animals: ink (0-1), dark brown (2-3), chestnut (4-5), russet (6-7), tan (8-9), pale (10)
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-9), white (10)
    'id_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    # aqua cloth: navy teal (0-1), teal (2-3), aqua (4-5), pale aqua (6-7), mint (8-9), shine (10)
    'id_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    # ---- Bruneau's own
    # dune sand by starlight: ink (0-1), deep blue violet (2-3), slate lilac (4-5), dusky taupe (6-7), pale sand (8-9), cream (10)
    'id_bruneau_sand': pk.make_ramp(['#0C0E26', '#22213E', '#433D5A', '#6C6074', '#A08E88', '#D8C6AC']),
    # red torchlight, the dome's red glow: ink (0-1), wine (2-3), deep red (4-5), red (6-7), coral (8-9), pale (10)
    'id_bruneau_red': pk.make_ramp(['#120818', '#3A0E24', '#741628', '#B82428', '#F25234', '#FFA078']),
})
FINE = ('id_night', 'id_bruneau_sand')      # ramps laid in quarter steps; the others in half steps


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, ramp='id_night'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the night sky

def milky_way(T, spine, wide, lift, keep_dark=None, seed=11):
    """The Milky Way as a soft lift of the night sky along a band: spine (x, row) points, wide its half width, lift its most; mottled by large soft noise, with a darker rift along one side.
    keep_dark: a mask where the lift is held under the text pair's limit."""
    sky_ = T.name == T.index('id_night')
    xs = np.array([p[0] for p in spine], float)
    mid = curve(spine, XX)
    d = (YY - mid) / wide
    glow = np.exp(-d ** 2 * 1.6) * (0.55 + 0.65 * vn(XX * 0.8 + YY * 0.5, YY - XX * 0.3, 5.0, seed))
    rift = np.exp(-((d - 0.25) / 0.22) ** 2) * (vn(XX, YY, 3.0, seed + 1) > 0.45) * 0.45
    add = lift * np.clip(glow - rift, 0, None) * ((XX >= xs[0]) & (XX <= xs[-1]))
    s = T.step + whole(add, 4)
    if keep_dark is not None:
        s = np.where(keep_dark, np.minimum(s, SAFE_LIGHT['id_night'] - 0.5), s)
    T.step = np.where(sky_, s, T.step)


def star_list(count, avoid, seed=9):
    """Stars at least 3 px apart, none on `avoid` (a mask): (x, row, strength 0..1)."""
    put = []
    for i in range(count * 6):
        x, y = int(64 * _hash(float(i), 1.0, seed)), int(64 * _hash(float(i), 2.0, seed))
        if avoid[y, x] or any(abs(x - a) < 3 and abs(y - b) < 3 for a, b, _ in put):
            continue
        put.append((x, y, _hash(float(i), 3.0, seed)))
        if len(put) >= count:
            break
    return put


# ---- the dune, the lake and the flat

def dune(T, P):
    """The great dune in screen space: a broad heavy mound about three times as wide as it is tall, with a rounded summit. A sharp crest curves in an S from the summit across its face and ends before the
    ground: left of it the windward flank, softly lit, growing lighter toward the crest in three steps; right of it the slip face, one darker broad face with a clean edge; below the crest's end the two
    flanks meet in a soft apron at the lake."""
    top = curve(P['skyline'], XX)
    H = P['horizon']
    rows = [r for r, _ in P['crest']]
    start, end = rows[0], rows[-1]
    cx = curve(P['crest'], np.clip(YY, start, end))     # the crest's column at each row (row -> column), held at its ends
    on = (YY >= np.round(top)) & (YY <= H)
    down = np.clip((YY - top) / 14.0, 0, 1)                # how far below the skyline
    # the windward flank: three soft bands toward the crest, a little lighter high up
    d = cx - XX
    band = np.select([d < 2.5, d < 7.5], [1.0, 0.5], 0.0)
    s_lit = P['lit'] + band + 0.4 * (1 - down) - 0.6 * ease((YY - end + 4) / 8.0)
    # the slip face: one darker face, darkest along the crest's clean edge, a little skyglow toward its foot
    s_dark = P['dark'] + 0.5 * ease((YY - start) / (H - start)) - 0.4 * (XX - cx < 2)
    # below the crest's end the flanks blend over a widening soft edge
    soft = 1.5 + 1.2 * np.clip(YY - end, 0, None)
    mixw = np.clip(0.5 + (XX - cx) / (2 * soft), 0, 1)
    mixw = np.where(YY <= end, (XX >= cx).astype(float), mixw)
    s = s_lit * (1 - mixw) + s_dark * mixw
    if not P.get('art'):
        s = np.where(TEXT_BOX, np.minimum(s, SAFE_LIGHT['id_bruneau_sand']), s)
    T.put(on, 'id_bruneau_sand', whole(s, 4))
    # the foot: a darker damp band at the water
    T.put(on & (YY >= H - 1), 'id_bruneau_sand', whole(s - 1.4, 4))
    return on


def lake(im_src, P):
    """The lake from the dune's foot to the near shore: the dune and sky mirrored about the foot, mixed toward deep lake blue, in broad bands with ragged breaks."""
    H, shore = P['horizon'], P['shore']
    out = {}
    for y in range(H + 1, shore):
        d = y - H
        src = H - 1 - int(round(d * 2.2))
        for x in range(N):
            out[(x, y)] = im_src[max(src, 0), x]
    return out


def flat(T, P):
    """The flat between the lake and us: sand by starlight, a little paler toward us, broad soft ripples; the path to the observatory's door, paler and smoother."""
    shore = P['shore']
    on = YY >= shore
    s = P['ground'][0] + (P['ground'][1] - P['ground'][0]) * (YY - shore) / (N - shore)
    s = s + 0.35 * (vn(XX * 0.6, YY * 2.2, 5.0, 7) - 0.5)
    T.put(on, 'id_bruneau_sand', whole(s, 4))
    path = P['path']
    cx = curve([(y, x) for x, y, _ in path], YY)
    half = np.interp(YY, [y for _, y, _ in path], [w for _, _, w in path])
    lane = on & (np.abs(XX - cx) <= half) & (YY >= path[0][1])
    T.put(lane, 'id_bruneau_sand', whole(s + 0.55, 4))
    # bulrushes along the near shore: a ragged dark band, its tips uneven
    for x in range(N):
        h = int(1 + 2.2 * vn(x * 1.0, 0.0, 2.3, 13))
        if P['reeds'][0] <= x <= P['reeds'][1] or P['reeds'][2] <= x <= P['reeds'][3]:
            for j in range(h):
                T.dot(x, shore - j, 'id_sage', 0.6 + 0.4 * (j == 0) + 0.3 * ((x * 7) % 3 == 0))
        T.dot(x, shore, 'id_sage', 0.4)


SAGE = {
    'wide': ['...k.k...', '.kkllkk.k', 'kjkllkjkk', 'jjjkkjjj.'],
    'low': ['.k.k..', 'kklkk.', 'jjkjjj'],
}


def sage(T, x, foot, kind='wide', light=0.0):
    """A sagebrush clump by night: a solid rounded blob wider than tall, its top a little lit."""
    T.sprite(SAGE[kind], x, foot, inks('id_sage', light))


# ---- the observatory

def observatory(T, x0, foot, light=0.0):
    """A small public observatory: a round drum 17 px across and 9 high, a darker rim band, a hemispherical dome lit from the left by the skyglow, its slit open right of the middle with the telescope's
    tube just showing in dim red light; a door in the drum's left side, open, red inside. No signs or letters."""
    W, Hd = 17, 9
    r = W / 2.0
    cx = x0 + r - 0.5
    top_drum = foot - Hd + 1
    drum = (XX >= x0) & (XX < x0 + W) & (YY >= top_drum) & (YY <= foot)
    u = (XX - cx) / r                                   # -1 at the left edge, 1 at the right
    T.put(drum, 'id_stone', whole(2.5 - 1.2 * u + 0.25 * (YY == top_drum + 1) + light, 2))
    T.put(drum & (YY == top_drum), 'id_stone', whole(1.4 - 0.6 * u + light, 2))        # the rim band under the dome
    d = np.hypot((XX - cx) / r, (YY - top_drum + 0.5) / (r - 0.3))
    dome = (d < 1.0) & (YY < top_drum)
    s = 4.4 - 2.2 * ease((u + 0.8) / 1.6) + 0.5 * (YY < top_drum - 5) * (u < 0)
    T.put(dome, 'id_wool', whole(s + light, 2))
    # the slit: a band 3 px wide from the dome's top down to the rim, right of the middle; red inside, the tube across it
    sx = int(round(cx + 2))
    slit = dome & (XX >= sx) & (XX <= sx + 2) & (YY >= top_drum - 8)
    T.put(slit, 'id_bruneau_red', whole(1.6 + 1.6 * ease((YY - top_drum + 8) / 8.0) + light, 2))
    # the tube: its upper end just showing in the slit, a grey barrel 2 px wide standing in the right of it, lit red along its left, no line across the slit
    T.put(slit & (XX >= sx + 1) & (YY >= top_drum - 6) & (YY <= top_drum - 4), 'id_steel', whole(1.4 + light, 2))
    T.dot(sx + 2, top_drum - 6, 'id_steel', 3.8 + light)
    T.dot(sx + 1, top_drum - 6, 'id_steel', 2.6 + light)
    # the door, open: dark red inside, a pale frame edge
    dx = x0 + 2
    door = (XX >= dx) & (XX <= dx + 2) & (YY >= foot - 5) & (YY <= foot)
    T.put(door, 'id_bruneau_red', whole(2.2 + 0.8 * (YY >= foot - 2) + light, 2))
    T.put((XX == dx + 3) & (YY >= foot - 5) & (YY <= foot), 'id_stone', 4.2 + light)
    # a step at the door
    T.put((XX >= dx - 1) & (XX <= dx + 3) & (YY == foot + 1), 'id_stone', 2.0 + light)


# ---- people and the kangaroo rat

# Night figures lit only by red: dark hair (h), skin barely seen (s, z: red lit), a dim coloured top (c, d), dark trousers (t), the torch (L) and its red rim on the figure (r).
PEOPLE = {
    6: {'torch': ['hh..', 'hs..', 'cr..', 'cdrL', 'tq..', 't.q.'],
        'stand': ['hh..', 'hs..', 'cd..', 'cd..', 'tq..', 'tq..'],
        'point': ['hh.z', 'hsz.', 'cd..', 'cd..', 'tq..', 'tq..']},
    9: {'torch': ['.hh..', 'hhks.', '.hks.', '..n..', '.ccr.', 'cccrr', '.cd.L', '.tq..', '.t.q.']},
}
LOOKS = [dict(h=('id_fur', 0.6), s=('id_bruneau_red', 3.8), z=('id_bruneau_red', 3.0), n=('id_bruneau_red', 2.6), c=('id_teal', 1.6), d=('id_teal', 0.9), t=('id_steel', 1.4), q=('id_steel', 0.8)),
         dict(h=('id_fur', 2.0), s=('id_bruneau_red', 4.2), z=('id_bruneau_red', 3.2), n=('id_bruneau_red', 2.8), c=('id_plum', 1.8), d=('id_plum', 0.9), t=('id_denim', 0.9), q=('id_denim', 0.4)),
         dict(h=('id_steel', 0.4), s=('id_bruneau_red', 3.4), z=('id_bruneau_red', 2.6), n=('id_bruneau_red', 2.2), c=('id_plum', 1.2), d=('id_plum', 0.6), t=('id_steel', 1.8), q=('id_steel', 1.0))]


def person(T, x, foot, tall, pose, look, flip=False):
    ink = dict(LOOKS[look], r=('id_bruneau_red', 5.0), L=('id_bruneau_red', 8.6), k=('id_fur', 1.8))
    T.sprite(PEOPLE[tall][pose], x, foot, ink, flip=flip)


# The kangaroo rat, side on, facing right: a round body (b, lit top B), a big head (h) with a dark eye (e), big hind feet (f, F), the long thin tail held up behind (t) with a dark tuft (K).
RAT = {
    'crouch': ['K......', '.t..Bhh', '..tbbeh', '...fF..'],
    'leap': ['.K..Bhh', 't..bbeh', '.tbb...', '.Ff....'],
}
RAT_INK = dict(b=('id_bruneau_sand', 6.6), B=('id_bruneau_sand', 8.0), h=('id_bruneau_sand', 7.4), e=('id_fur', 0.6), f=('id_bruneau_sand', 7.0), F=('id_bruneau_sand', 5.4), t=('id_bruneau_sand', 6.2), K=('id_fur', 1.0))


def tracks(T, pts, step):
    """A kangaroo rat's prints: a pair of dots (the big hind feet side by side, one above the other on the panel) at each landing, pressed half a step into the sand with a faint lit lip, and the drag of
    its tail between some of them."""
    for i, (x, y) in enumerate(pts):
        T.dot(x, y, 'id_bruneau_sand', step - 0.6)
        T.dot(x, y + 1, 'id_bruneau_sand', step - 0.5)
        T.dot(x + 1, y + (i % 2), 'id_bruneau_sand', step + 0.35)
        if i + 1 < len(pts) and i % 3 != 2:
            nx, ny = pts[i + 1]
            T.dot(x + (nx - x) * 0.55, y + 0.6 + (ny - y) * 0.55, 'id_bruneau_sand', step - 0.3)


# ---- the red light

def red_glow(im, x, y, rx, ry, strength):
    """A pool of red torchlight on the ground: the ground's colour mixed toward red, in five fixed levels."""
    d = np.hypot((XX - x) / rx, (YY - y) / ry)
    a = np.round(np.clip(1 - d, 0, 1) ** 1.3 * 5) / 5 * strength
    red = colours('id_bruneau_red', np.full((N, N), 5.6))
    lift = im + (red - im * 0.55) * a[..., None] * 0.75
    return np.where(a[..., None] > 0, np.maximum(im, lift), im)


def beam(im, hand, pool, strength):
    """The faint cone of a torch pointed down, from the hand to the pool on the ground."""
    (hx, hy), (px, py) = hand, pool
    out = im.copy()
    for t in np.linspace(0.1, 0.45, 4):
        cx, cy = hx + (px - hx) * t, hy + (py - hy) * t
        w = 0.4 + 1.6 * t
        d = np.hypot((XX - cx) / w, (YY - cy) / 0.8)
        a = np.round(np.clip(1 - d, 0, 1) * 3) / 3 * strength * 0.35
        red = colours('id_bruneau_red', np.full((N, N), 5.0))
        out = np.where(a[..., None] > 0, np.maximum(out, out * (1 - a[..., None]) + red * a[..., None]), out)
    return out


# ---- the picture

PLAN = {
    True: dict(
        art=True,
        sky=[(0, 1.4), (8, 2.0), (18, 2.8), (28, 3.6), (36, 4.3)],
        glow=(4, 36, 18, 0.9),
        milky=dict(spine=[(-2, 40), (12, 26), (24, 15), (36, 6), (50, -2), (66, -8)], wide=5.5, lift=2.5),
        horizon=36, shore=40, summit=(28, 14),
        skyline=[(-2, 31.6), (5, 28.4), (11, 23.6), (17, 18.8), (22, 15.6), (26, 14.3), (30, 14.2), (34, 15.2), (39, 17.4), (45, 20.4), (52, 23.4), (59, 25.6), (66, 26.8)],
        crest=[(14.4, 29.0), (17, 31.6), (20, 32.4), (23, 31.2), (26, 31.0), (28.5, 33.2), (31, 36.4)],
        lit=6.2, dark=1.9, ground=(3.2, 4.3),
        path=[(31, 43, 0.6), (26, 47, 1.2), (19, 53, 2.0), (12, 59, 3.0), (7, 64, 4.0)],
        reeds=(0, 23, 34, 63),
        observatory=(40, 42),
        sage=[(0, 58, 'wide'), (56, 60, 'wide'), (22, 41, 'low'), (61, 43, 'low')],
        people=[(36, 43, 6, 'torch', 0, False), (30, 43, 6, 'stand', 1, False)],
        walker=(16, 46), walker_look=2,
        prints=[(6, 57), (10, 56), (13, 55), (18, 54), (21, 53), (25, 52), (29, 52), (32, 52), (37, 53), (40, 54), (44, 55), (49, 56), (52, 57), (56, 58)],
        meteor=dict(start=(58, 3), end=(30, 19), poses=(20, 25)),
        stars=44,
    ),
    False: dict(
        art=False,
        sky=[(0, 1.5), (10, 2.2), (22, 3.0), (32, 3.7), (40, 4.3)],
        glow=(4, 40, 16, 0.8),
        milky=dict(spine=[(-2, 36), (8, 22), (14, 10), (20, -2)], wide=4.5, lift=1.6),
        horizon=40, shore=44, summit=(25, 27),
        skyline=[(-2, 36.0), (4, 33.6), (10, 30.6), (16, 28.2), (21, 26.9), (25, 26.6), (29, 26.8), (34, 28.0), (40, 29.8), (47, 31.8), (55, 33.8), (66, 35.6)],
        crest=[(26.8, 26.0), (28.5, 28.0), (30.5, 28.6), (32.5, 27.8), (34.5, 28.6), (36.5, 31.4)],
        lit=5.8, dark=1.9, ground=(3.2, 4.3),
        path=[(43, 47, 0.6), (38, 51, 1.2), (31, 56, 2.0), (24, 61, 3.0), (20, 64, 3.6)],
        reeds=(0, 28, 38, 63),
        observatory=(44, 46),
        sage=[(0, 60, 'wide'), (57, 62, 'low'), (25, 45, 'low')],
        people=[(40, 47, 6, 'torch', 0, False), (34, 47, 6, 'stand', 1, False)],
        walker=(22, 51), walker_look=2,
        prints=[(6, 59), (10, 58), (13, 57), (18, 56), (21, 56), (25, 56), (30, 57), (33, 57), (37, 58), (41, 59), (44, 60), (49, 61), (53, 62)],
        meteor=dict(start=(64, 0), end=(56, 6), poses=(20, 25)),
        stars=40,
    ),
}
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)
NEAR_CALM = (YY <= 27) & (XX >= 10) & (XX <= 54)
TEXT_BOX = (XX >= 16) & (XX <= 46) & (YY >= 3) & (YY <= 25)     # every pixel the clock and date may light, and a pixel round


def walker_pool(art, p):
    """Where the walker's torch pool lies at pose p: on the prints ahead, sliding right along them and back once a loop."""
    x, foot = PLAN[art]['walker']
    t = (1 - np.cos(2 * np.pi * p / BEATS)) / 2
    return x + 7 + 7 * t, foot + 5.2 + 0.6 * t


def rat_at(art, p):
    """The kangaroo rat's place and drawing at pose p, or None while it is hidden in the sage: it comes out on pose 9 and bounds along its own line of prints, landing on every second pair, a crouch on
    each landing and a leap half-way between, into the far sage."""
    pts = PLAN[art]['prints'][::2]
    k = p - 9
    if not 0 <= k <= 2 * (len(pts) - 1):
        return None
    if k % 2 == 0:
        x, y = pts[k // 2]
        return x - 3, y + 1, 'crouch'
    (x0, y0), (x1, y1) = pts[k // 2], pts[k // 2 + 1]
    return int(round((x0 + x1) / 2)) - 3, int(round((y0 + y1) / 2)) - 1, 'leap'


def twinkle(i, p):
    """A star's slow twinkle: its own period of 8 to 16 poses (2.4 to 4.8 s), a soft swing of under a step."""
    period = (8, 16, 10.667, 16, 32)[i % 5]
    return 0.7 * np.sin(2 * np.pi * (p / period + 0.37 * i))


def meteor(im, art, p):
    """One soft meteor a loop, over five poses: a short tapering streak, blended into the sky, brightest in the middle pose."""
    M = PLAN[art]['meteor']
    a, b = M['poses']
    if not a <= p <= b:
        return im
    (x0, y0), (x1, y1) = M['start'], M['end']
    t = (p - a) / (b - a)
    head = np.array([x0 + (x1 - x0) * t, y0 + (y1 - y0) * t])
    back = np.array([x1 - x0, y1 - y0], float)
    back /= np.hypot(*back)
    bright = np.sin(np.pi * (p - a + 0.5) / (b - a + 1))
    out = im.copy()
    for j in range(6):
        q = head - back * j * 1.1
        x, y = int(round(q[0])), int(round(q[1]))
        if 0 <= x < N and 0 <= y < N:
            a_ = bright * (1 - j / 6.0) * 0.8
            out[y, x] = out[y, x] * (1 - a_) + np.array(rgb('#E8ECF4'), float) * a_
    return out


_STILL = {}


def still(art):
    """The still picture as tones, and the stars."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    gx, gy, gr, gl = P['glow']
    T.step = np.where(T.name == T.index('id_night'), T.step + whole(gl * np.exp(-((XX - gx) / gr) ** 2 - ((YY - gy) / (0.5 * gr)) ** 2), 4), T.step)
    milky_way(T, keep_dark=None if art else TEXT_BOX, **P['milky'])
    on = dune(T, P)
    avoid = on | (YY >= P['horizon'] - 1) | (YY < 1) | (XX < 1) | (XX > 62)
    if not art:
        avoid = avoid | TEXT_BOX
    S = star_list(P['stars'], avoid)
    im = np.zeros((N, N, 3))
    T.lay(im)
    flat(T, P)
    mirror = lake(im, P)
    obs = P['observatory']
    observatory(T, *obs)
    for x, foot, kind in P['sage']:
        sage(T, x, foot, kind)
    tracks(T, P['prints'], (P['ground'][0] + P['ground'][1]) / 2 + 0.2)
    uncross(T)
    _STILL[art] = (T, S, mirror)
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    T, S, mirror = still(art)
    T = _copy(T)
    for i, (x, y, s) in enumerate(S):
        calm = (not art) and NEAR_CALM[y, x]
        base = 5.6 + 3.8 * s ** 1.6
        tw = 0.0 if calm else twinkle(i, p)
        T.dot(x, y, 'id_night', base + tw)
    im = np.zeros((N, N, 3))
    T.lay(im)
    # the lake: the dune and sky mirrored, mixed toward deep lake blue, with ragged pale breaks
    deep = np.array(rgb('#08143A'), float)
    for (x, y), c in mirror.items():
        d = y - P['horizon']
        brk = vn(x * 0.35, y * 3.0, 3.0, 21) > 0.72
        mix = 0.55 + 0.08 * d
        col = c * (1 - mix) + deep * mix
        if brk:
            col = col * 0.8 + np.array(rgb('#3A4E7E'), float) * 0.2
        if T.step[y, x] < 0 or T.name[y, x] == T.index('id_bruneau_sand'):
            if y < P['shore'] - 0 and not (T.name[y, x] == T.index('id_sage')):
                im[y, x] = col
    # the open door spilling a little red on the step and the sand
    ox, of = P['observatory']
    im = red_glow(im, ox + 3, of + 1.5, 4.0, 1.6, 0.55)
    # the torches: the pools on the ground and the faint cones down to them
    F = Tones()
    for x, foot, tall, pose, look, flip in P['people']:
        if look == 1 and 22 <= p <= 27:
            pose = 'point'
        person(F, x, foot, tall, pose, look, flip)
    hx = P['people'][0][0] + 3
    im = beam(im, (hx, P['people'][0][1] - 2), (hx + 1, P['people'][0][1] + 1), 1.0)
    im = red_glow(im, hx + 1, P['people'][0][1] + 1.5, 3.5, 1.4, 0.7)
    wx, wf = P['walker']
    px_, py_ = walker_pool(art, p)
    im = beam(im, (wx + 4, wf - 2), (px_, py_), 0.6)
    im = red_glow(im, px_, py_, 3.6, 1.5, 0.9)
    person(F, wx, wf, 9, 'torch', P['walker_look'])
    r = rat_at(art, p)
    if r:
        x, foot, pose = r
        F.sprite(RAT[pose], x, foot, RAT_INK)
    # the sage in front of the rat's way in and out
    for x, foot, kind in P['sage']:
        if foot >= P['shore'] + 12:
            sage(F, x, foot, kind)
    fig = np.zeros((N, N, 3))
    F.lay(fig)
    im = np.where((F.step >= 0)[..., None], fig, im)
    im = meteor(im, art, p)
    return im


def _copy(T):
    U = Tones()
    U.step, U.name, U.names = T.step.copy(), T.name.copy(), list(T.names)
    return U


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'starlight')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT_LIGHT for n, v in SAFE_LIGHT.items() for i in range(round(v * 10) + 1)) >= 4.55
    skies = {'bruneau night': [(y, pk.shade('id_night', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
