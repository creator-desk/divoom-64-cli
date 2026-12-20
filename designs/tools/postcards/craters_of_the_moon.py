"""craters-of-the-moon: small hikers climb a black cinder cone over a sea of lava, gold rabbitbrush in the cracks, a huge pale sky; for the Idaho series on a 64x64 LED panel.

The picture. A clear September afternoon at Craters of the Moon, seen from the lava at the foot of a black cinder cone. The cone's near flank is one long straight slope of fine purple-black
cinder rising from the lower left, over the lava, to a shoulder at the upper right; beyond the shoulder the summit, a broad, low cone paler with distance, rises at the same 30 degrees to a wide crater rim
with a shallow notch, a pale line of trail running straight up its fall line. Three hikers in plain outdoor clothes climb the flank's skyline against the sky, each at a different height on the slope; one
of them stops to look back at the view. Below the slope and to its left a wide sea of broken, blocky lava in dark grey-brown runs to the horizon: blocks of every size and angle, larger toward us, with
sunlit tops, shaded cracks and one ropy slab, clumps of gold rabbitbrush and a little grey sage gathered in some cracks, two far cinder cones low on it and the Pioneer Mountains faint and blue at its
edge. A huge pale sky takes the top of the panel.

The place. The trail up Inferno Cone climbs 50 m straight up the cone's fall line on loose cinder, with no switchbacks, and from the top the Great Rift's line of cones and the Pioneer Mountains show across the
plain; that is drawn here, not a switchback trail.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The three climbers step up the slope a place a pose; each comes up into view over the skyline, where the trail climbs its far
side, and goes over the shoulder toward the summit, so the line of climbers is the same at the join. At the join the second climber has stopped at the top of that rise to look back over the lava, shading
their eyes, and then walks on, making up the distance a little at a time. On the art version a raven glides across the sky once.

The face. The same view set lower, the summit in the right side column; the climbers' heads stay below row 28. Nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). The climbers walk the flank's skyline about 13 m from the eye, a stretch of slope seen broadside: 5.3 px a metre, so a person is 9 px and the 30-degree slope rises 0.58 px a
pixel; the raven, 1.3 m across, is 11 px about 8 m off. The summit is about 60 m off, 1.2 px a metre there, and shows 10 rows (8 m) above the shoulder and more than twice as wide. The eye is on the lava
a few metres above the plain's low ground, so the lava sea lies wholly below the horizon, its blocks of a few metres up to 14 px across at the panel's foot and shrinking into a haze at the horizon; a
rabbitbrush clump is 2-4 px. The climbers cover 8 m a loop (thirty-two places), 0.8 m a second.

The id_ ramps and the first helpers (Tones to sky) are the series opener's (sawtooth_stanley_dawn.py). New here: id_crater_cinder (purple-black cinder), id_crater_lava (dark grey-brown lava), id_crater_haze
(the lava sea in haze), id_crater_far (far mountains); far_range, far_cones, lava_sea (blocks in perspective), CLUMPS and plants (rabbitbrush and sage), summit, flank, GAITS and LOOK (hikers), climb_at, RAVEN."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'craters-of-the-moon'
FRAMES, SPEED = 48, 200
META = {"title": "Craters of the Moon", "category": "nature",
        "description": "Small hikers climb a black cinder cone at Craters of the Moon, Idaho, above a sea of broken lava with gold rabbitbrush in its cracks, under a huge pale sky. "
                       "#idaho #volcano #pixelart"}
# the series' dark pair, for pale skies (the opener's): a clock in deep lake blue and a date in huckleberry
TEXT = ('#0A1E4C', '#4E1248')

# The series' ramps used here (the opener's), and this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # high clear day: deep blue (0-1), blue (2-3), azure (4-5), pale blue (6-7), pearl (8-9), warm haze (10)
    'id_day': pk.make_ramp(['#123C96', '#1E5CBC', '#3E84D6', '#7CB0E8', '#BEDAF0', '#F4F0E0']),
    # dark loam, turned soil: ink (0-1), dark brown (2-3), umber (4-5), brown (6-7), tan (8-9), dust (10)
    'id_loam': pk.make_ramp(['#140E14', '#2E2024', '#4C3632', '#725444', '#A08068', '#D8C0A4']),
    # sagebrush: slate (0-1), grey green (2-3), sage (4-5), silver sage (6-7), pale (8-9), silver (10)
    'id_sage': pk.make_ramp(['#2A3440', '#4A5C5A', '#768A78', '#A2B096', '#CED6BC', '#F2F4E4']),
    # rabbitbrush in flower: umber (0-1), olive gold (2-3), ochre (4-5), gold (6-7), butter (8-9), pale (10)
    'id_rabbitbrush': pk.make_ramp(['#3E3A2A', '#7A6A2A', '#BE9A26', '#EEC232', '#FFE070', '#FFF6C8']),
    # steel, tyres, black paint: ink (0-1), blue black (2-3), slate (4-5), blue grey (6-7), sheen (8-9), pale (10)
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # bay and chestnut coats, hair, bark: ink (0-1), dark brown (2-3), chestnut (4-5), russet (6-7), tan (8-9), pale (10)
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    # aqua cloth: navy teal (0-1), teal (2-3), aqua (4-5), pale aqua (6-7), mint (8-9), shine (10)
    'id_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    # yellow cloth, helmets: plum brown (0-1), amber (2-3), yellow (4-5), sun (6-7), butter (8-9), pale (10)
    'id_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    # orange cloth, life jackets: wine (0-1), red (2-3), orange (4-5), apricot (6-7), pale apricot (8-9), pale (10)
    'id_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-9), white (10)
    'id_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # ---- this design's own
    # cinder of the cone, black with a purple cast: ink (0-1), purple black (2-3), aubergine (4-5), mauve grey (6-7), sheen (8-9), pale ash (10)
    'id_crater_cinder': pk.make_ramp(['#0C0814', '#1C1426', '#30223C', '#4A3854', '#6E5C76', '#A89AAA']),
    # lava of the flows, dark grey-brown: ink (0-1), coal (2-3), dark grey-brown (4-5), grey-brown (6-7), sunlit grey (8-9), pale (10)
    'id_crater_lava': pk.make_ramp(['#0C0A0E', '#1E1A1C', '#362E2C', '#524844', '#7A6E68', '#ACA098']),
    # the lava sea in haze, far off: violet black (0-1), slate violet (2-3), grey lilac (4-5), pale lilac (6-7), haze (8-9), white haze (10)
    'id_crater_haze': pk.make_ramp(['#1E1A28', '#3A3446', '#5E5668', '#8A8292', '#B6B2C2', '#E2E2EC']),
    # far mountains in haze: deep blue (0-1), slate blue (2-3), blue (4-5), pale blue (6-7), haze (8-9), white (10)
    'id_crater_far': pk.make_ramp(['#3A4C88', '#5A6EA8', '#7A8EC2', '#A0B2D8', '#C6D4EA', '#EAF0F8']),
})
FINE = ('id_day', 'id_crater_haze', 'id_crater_far')      # ramps laid in quarter steps; the others in half steps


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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0, hide=None):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}; hide: a mask of pixels it stays behind."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = x0 + i, foot - len(rows) + 1 + j
                    if hide is not None and 0 <= x < N and 0 <= y < N and hide[y, x]:
                        continue
                    self.dot(x, y, legend[ch][0], legend[ch][1] + light)

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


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


def sky(T, stops, ramp='id_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- far off: mountains, cones and the lava sea

def far_range(T, horizon, ridge, step=5.6):
    """The Pioneer Mountains on the horizon, low and blue in the haze: (column, rows above the horizon) points, a little paler along the top."""
    top = horizon - curve(ridge, XX) - 0.6 * (vn(XX, 0 * XX, 2.0, 7) - 0.5)
    on = (YY >= np.round(top)) & (YY < horizon)
    T.put(on, 'id_crater_far', whole(step - 0.6 * np.clip((YY - top) / 3, 0, 1), 4))


def far_cones(T, horizon, cones):
    """Cinder cones out on the lava sea: (column, width, height), each a smooth blunt cone in the haze with a slightly flattened top, lit a little on the left, its foot spreading into the plain."""
    for x, w, h in cones:
        u = np.abs(XX - x) / (w / 2)
        top = horizon - h * np.clip(1 - u, 0, 1) ** 0.85 * np.clip(1.15 - 0.15 * (u < 0.18), 0, 1)
        on = (u < 1) & (YY >= np.round(top)) & (YY <= horizon)
        T.put(on, 'id_crater_haze', whole(3.4 + 0.8 * (XX < x - 0.5) - 0.4 * (XX > x + w / 4), 4))


def lava_sea(T, horizon, seed=11):
    """The lava sea from the horizon to the foot of the panel: broken blocks of every size and angle, in perspective (a block's width grows with its distance below the horizon, about 14 px at the panel's
    foot). Each block is a cell round a scattered seed point with an angle and a stretch of its own; dark grey-brown, its sunlit top two to three steps lighter, its shaded foot and a 1 px dark crack under
    and beside it. One near slab of ropy pahoehoe carries a few folds where it flowed. Fades into the haze toward the horizon. Returns the cracks, for the plants."""
    pts = []
    y, k = horizon + 0.6, 0
    while y < N + 6:
        w = 1.4 + 0.46 * (y - horizon)
        x = -w * _hash(float(k), y, seed)
        while x < N + w:
            k += 1
            pts.append((x, y + 0.55 * w * (_hash(x, y, seed + 1) - 0.5) * 1.1, w * (0.6 + 0.8 * _hash(y, x, seed + 2)),
                        (_hash(x + 3, y, seed + 3) - 0.5) * 2.0, 0.35 + 0.5 * _hash(x, y + 5, seed + 4), _hash(x + 7, y + 1, seed + 5)))
            x += w * (0.6 + 0.8 * _hash(x, y + 9, seed + 6))
        y += 0.5 * w * (0.7 + 0.6 * _hash(y, 2.0, seed + 7))
    best, cid, tone = np.full((N, N), 1e9), np.full((N, N), -1), np.zeros((N, N))
    for i, (px, py, w, ang, asp, t) in enumerate(pts):
        dx, dy = XX - px, YY - py
        u = (dx * np.cos(ang) + dy * np.sin(ang)) / (w / 2)
        v = (-dx * np.sin(ang) + dy * np.cos(ang)) / (w * asp / 2)
        d = u * u + v * v
        closer = d < best
        best, cid, tone = np.where(closer, d, best), np.where(closer, i, cid), np.where(closer, t, tone)
    on = YY > horizon
    below = np.roll(cid, -1, axis=0) != cid
    right = np.roll(cid, -1, axis=1) != cid
    crack = on & (below | right)
    above1 = np.roll(cid, 1, axis=0) != cid
    above2 = (np.roll(cid, 2, axis=0) != cid) & ~above1 & (YY - horizon > 14)
    left = np.roll(cid, 1, axis=1) != cid
    foot = ~crack & np.roll(crack, -1, axis=0)
    st = 5.3 + 1.2 * tone + 2.6 * above1 + 1.4 * above2 + 0.8 * left - 1.0 * foot
    # the ropy slab: the nearest block on the left, with folds bowed the way it flowed
    near = [i for i, q in enumerate(pts) if q[1] > horizon + 20 and 6 < q[0] < 24]
    if near:
        i = max(near, key=lambda j: pts[j][2])
        px, py, w = pts[i][:3]
        fold = (cid == i) & (np.abs(XX - px) < 0.32 * w) & (((YY - py) - 0.09 * (XX - px) ** 2 + 0.6) % 2.6 < 1) & ~above1 & ~foot
        st = st + 1.4 * fold
    st = np.where(crack, 1.6, st)
    T.put(on, 'id_crater_lava', whole(st, 2))
    haze = np.clip(1 - (YY - horizon - 0.5) / 7.0, 0, 1)
    far = on & (haze > 0.3)
    T.put(far, 'id_crater_haze', whole(np.clip(2.8 + 3.4 * haze + 0.6 * (tone - 0.5) + 0.8 * above1 * (1 - haze) - 1.2 * crack * (1 - haze), 0, 9), 4))
    return crack & on & (haze < 0.3)


# rabbitbrush and sage clumps by size (near, middle, far): g, G gold, o, O olive base; a, A sage
CLUMPS = {3: ['.gG.', 'gGgG', 'oOoo'], 2: ['gG.', 'Ggg', 'ooO'], 1: ['gG', 'oO']}
BRUSH_INKS = dict(g=('id_rabbitbrush', 6.6), G=('id_rabbitbrush', 5.2), o=('id_rabbitbrush', 2.4), O=('id_rabbitbrush', 3.2))
SAGE_INKS = dict(g=('id_sage', 6.0), G=('id_sage', 5.0), o=('id_sage', 2.6), O=('id_sage', 3.4))


def plants(T, cracks, horizon, keep_out, seed=31):
    """Rabbitbrush in flower and a little sage in the lava's cracks: small rounded clumps with an olive base, larger toward us, clustered along some cracks and absent from others, 3 px apart at least,
    never a single gold pixel."""
    group = vn(XX, YY, 10.0, seed)
    placed = []
    order = sorted(zip(*np.where(cracks)), key=lambda q: _hash(float(q[1]), float(q[0]), seed + 1))
    for y, x in order:
        if group[y, x] < 0.6 or keep_out[y, x] or y - horizon < 7:          # none out in the haze, where they would stand in a row
            continue
        size = 3 if y - horizon > 17 else 2 if y - horizon > 9 else 1
        if any(abs(x - a) < 3 + size and abs(y - b) < 2 + size or abs(y - b) < 2 and abs(x - a) < 12 for a, b in placed):
            continue
        rows = CLUMPS[size]
        if keep_out[max(0, y - len(rows) + 1):y + 1, max(0, x - 1):x + len(rows[0])].any():
            continue
        placed.append((x, y))
        T.sprite(rows, x - 1, y, SAGE_INKS if _hash(float(x), float(y), seed + 2) < 0.2 else BRUSH_INKS)
        if len(placed) >= 26:
            break


# ---- the cone

def summit(T, outline, trail, low):
    """The summit cone beyond, broad and low: straight 30-degree slopes up to a wide crater rim with a shallow notch, through (column, row) points; its foot is behind the near flank. Smooth
    purple-black cinder lit from the left, a pale lip along the rim and a darker dip in the notch; the trail, a broken line of paler cinder, straight up its fall line through (column, row) points."""
    xs, ys = [p[0] for p in outline], [p[1] for p in outline]
    top = np.interp(XX, xs, ys)
    on = (YY >= np.round(top)) & (YY <= low) & (XX >= xs[0])
    rim_x = xs[1]
    streak = vn(XX * 2.0, YY * 0.1, 1.0, 21) - 0.5
    T.put(on, 'id_crater_cinder', whole(5.7 - 0.8 * np.clip((XX - rim_x) / 10, 0, 1) - 0.4 * np.clip((YY - top) / 10, 0, 1) + 0.5 * streak, 2))
    lip = on & ~np.roll(on, 1, axis=0)
    T.put(lip, 'id_crater_cinder', np.where(XX <= rim_x + 1, 6.4, 7.0))
    T.put(lip & (YY > np.interp(XX, xs, ys).min() + 0.5) & (XX > rim_x + 1), 'id_crater_cinder', 3.6)    # the notch, in shade
    for (xa, ya), (xb, yb) in zip(trail, trail[1:]):
        for t in np.linspace(0, 1, 40):
            ix, iy = int(round(xa + (xb - xa) * t)), int(round(ya + (yb - ya) * t))
            if 0 <= iy < N and 0 <= ix < N and on[iy, ix] and not lip[iy, ix] and (iy * 7 + ix) % 9 != 0:
                T.dot(ix, iy, 'id_loam', 4.6)


def flank(T, edge, foot, path_x, seed=23):
    """The near flank of the cone: one long straight slope rising from the lower left, over the lava, to the upper right, its skyline through (column, row) points `edge` and its foot on the lava along
    `foot`. Fine cinder: purple-black, scattered lighter and darker grains at low contrast, long soft streaks down the slope, a sunlit rim and a worn trail of paler brown cinder just under the skyline
    between columns `path_x`."""
    top = np.interp(XX, [p[0] for p in edge], [p[1] for p in edge])
    bot = np.interp(XX, [p[0] for p in foot], [p[1] for p in foot])
    on = (YY >= np.round(top)) & (YY <= np.round(bot))
    q = np.clip((YY - top) / 22, 0, 1)
    grain = _hash(XX, YY, seed)
    sheen = vn(XX * 0.25 + YY * 0.5, YY * 0.12, 1.0, seed + 4) - 0.5
    T.put(on, 'id_crater_cinder', whole(5.3 - 1.4 * q + 0.8 * sheen + 1.0 * (grain > 0.86) - 1.0 * (grain < 0.12), 2))
    rim = on & ~np.roll(on, 1, axis=0)
    T.put(rim, 'id_crater_cinder', 6.6)
    path = on & ~rim & np.roll(rim, 1, axis=0) & (XX >= path_x[0]) & (XX <= path_x[1])
    T.put(path, 'id_loam', whole(4.4 + 0.8 * (grain > 0.6), 2))
    return on


# ---- the hikers, 9 px (1.7 m at 5.3 px a metre), side views climbing to the right, each in two steps and a walk of their own: h hair, s skin, z skin shade (neck), e soft eye, c top, d top shade and sleeve,
# p pack, P pack shade, t near leg, q far leg, b boots. The front foot stands a row higher, as the slope rises.
GAITS = [
    # leaning into the slope, arms low
    [['....kk.',
      '...hhes',
      '....zs.',
      '.Ppcc..',
      '.ppcdd.',
      '.Ppcdds',
      '..tqq..',
      '..t..qb',
      '.bb....'],
     ['....kk.',
      '...hhes',
      '....zs.',
      '.Ppcc..',
      '.ppcdd.',
      '.Ppcds.',
      '..tq...',
      '..tq...',
      '..bbb..']],
    # upright, the near arm swinging
    [['...hh..',
      '..hhes.',
      '...zs..',
      '.Ppcc..',
      '.ppcdd.',
      '.Ppcd.s',
      '..tqq..',
      '..t..qb',
      '.bb....'],
     ['...hh..',
      '..hhes.',
      '...zs..',
      '.Ppcc..',
      '.ppddc.',
      '.Psdcc.',
      '..tq...',
      '..tq...',
      '..bbb..']],
    # thumbs in the pack's straps
    [['...hh..',
      '..hhes.',
      '...zs..',
      '.Ppdc..',
      '.ppsc..',
      '.Ppcc..',
      '..tqq..',
      '..t..qb',
      '.bb....'],
     ['...hh..',
      '..hhes.',
      '...zs..',
      '.Ppdc..',
      '.ppsc..',
      '.Ppcc..',
      '..tq...',
      '..tq...',
      '..bbb..']]]
# the hiker who has stopped, seen from the side facing left over the lava: looking ahead up the trail, turned out to the view, then shading the eyes
LOOK = {'ahead': ['...hh..',
                  '..hhes.',
                  '...zs..',
                  '.Ppcc..',
                  '.ppcd..',
                  '.Ppcds.',
                  '..tq...',
                  '..tq...',
                  '.bbqb..'],
        'turn': ['..hh...',
                 '.sehh..',
                 '..sz...',
                 '..ccpP.',
                 '..dcpp.',
                 '.sdcpP.',
                 '...qt..',
                 '...qt..',
                 '..bqbb.'],
        'shade': ['ss.....',
                  '.dhh...',
                  '.sehh..',
                  '.dsz...',
                  '..ccpP.',
                  '..ccpp.',
                  '...qt..',
                  '...qt..',
                  '..bqbb.']}
# four looks: plain modern outdoor clothes of different colours, different skin tones and hair
LOOKS = [dict(h=('id_fur', 0.8), k=('id_teal', 3.0), s=('id_skin', 3.2), z=('id_skin', 2.2), e=('id_skin', 1.0), c=('id_orange', 5.2), d=('id_orange', 3.8), p=('id_steel', 4.6), P=('id_steel', 3.0),
              t=('id_steel', 2.2), q=('id_steel', 1.0), b=('id_loam', 2.0)),
         dict(h=('id_fur', 6.0), s=('id_skin', 8.4), z=('id_skin', 7.0), e=('id_fur', 3.0), c=('id_teal', 4.8), d=('id_teal', 3.2), p=('id_yellow', 5.0), P=('id_yellow', 3.2),
              t=('id_denim', 2.6), q=('id_denim', 1.4), b=('id_loam', 2.0)),
         dict(h=('id_fur', 0.8), s=('id_skin', 4.8), z=('id_skin', 3.8), e=('id_skin', 2.2), c=('id_yellow', 6.2), d=('id_yellow', 4.4), p=('id_plum', 3.6), P=('id_plum', 2.2),
              t=('id_loam', 3.6), q=('id_loam', 2.4), b=('id_steel', 1.4)),
         dict(h=('id_wool', 6.4), s=('id_skin', 6.6), z=('id_skin', 5.4), e=('id_skin', 4.0), c=('id_plum', 6.4), d=('id_plum', 4.6), p=('id_teal', 3.4), P=('id_teal', 2.0),
              t=('id_steel', 3.0), q=('id_steel', 1.8), b=('id_loam', 2.0))]


def trail_points(pts):
    """BEATS whole-pixel places about a pixel apart along a line through (column, row) points: the climbers' feet, standing on the flank's rim."""
    P = np.array(pts, float)
    fine = np.vstack([P[i] + (P[i + 1] - P[i]) * t for i in range(len(P) - 1) for t in np.linspace(0, 1, 200, endpoint=False)] + [P[-1:]])
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(fine, axis=0).T))])
    at = np.interp(np.arange(BEATS) * s[-1] / BEATS, s, np.arange(len(fine)))
    return [(int(round(fine[int(i)][0])), int(np.floor(fine[int(i)][1]))) for i in at]


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 7.0), (12, 7.6), (22, 8.1), (30, 8.5), (34, 8.8)],
        horizon=34, ridge=[(-2, 1.4), (5, 2.6), (11, 1.6), (17, 2.4), (24, 1.2), (32, 0.4), (66, 0.4)], cones=((9, 8, 1.6), (21, 5, 1.0)),
        edge=[(-1, 53), (42, 28.2), (45, 28.6), (66, 36.5)], foot=[(-1, 53), (66, 44)],
        summit=[(34, 33), (55, 19), (59, 19), (60, 20.6), (61.5, 20.6), (62.5, 19), (70, 19)], summit_trail=[(48, 30), (51.5, 25), (55.5, 19.8)],
        path=(28, 43), climb=[(25, 48), (28.5, 36.4), (42, 28.1), (44.5, 28.5), (46.5, 40.5)],
    ),
}
PLAN[False] = dict(
    sky=[(0, 5.4), (4, 5.6), (25, 6.4), (36, 7.6), (44, 8.4)],
    horizon=44, ridge=[(-2, 1.0), (5, 2.0), (11, 1.2), (17, 1.8), (24, 0.9), (32, 0.4), (66, 0.4)], cones=((9, 7, 1.3), (21, 4, 0.8)),
    edge=[(-1, 63), (42, 38.2), (45, 38.6), (66, 46.5)], foot=[(-1, 63), (66, 55)],
    summit=[(34, 43), (55, 29), (59, 29), (60, 30.6), (61.5, 30.6), (62.5, 29), (70, 29)], summit_trail=[(48, 40), (51.5, 35), (55.5, 29.8)],
    path=(28, 43), climb=[(25, 58), (28.5, 46.4), (42, 38.1), (44.5, 38.5), (46.5, 50.5)],
)
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)

# a raven gliding, 11 px across (1.3 m at 8.5 px a metre: about 8 m off, high over the flank), flying left: wings in a slight shallow V with fingered tips, the body a thin line no lower than the wings,
# the head just forward and a small wedge of tail behind; the wings level out for a slow flap now and then. It crosses the art's sky once a loop.
RAVEN = {'glide': ['kk.......kk',
                   '..kk...kk..',
                   '...kkkl....'],
         'flap': ['k.........k',
                  '.kk.....kk.',
                  '...kkkl....']}
RAVEN_INKS = dict(k=('id_steel', 0.8), l=('id_steel', 2.4))


def raven_at(p):
    """The raven's place (column of its sprite's middle, foot row) and drawing at pose p: from beyond the right edge to beyond the left one, 2.5 px a pose, rising a little."""
    return 70 - int(round(2.5 * p)), 10 - int(round(p / 12)), 'flap' if p % 8 in (4, 5) else 'glide'


# the climbers' places on the trail at pose 0, in pixels along it; each climbs the whole 32 px a loop. The second stops at the top of the rise for five poses round the join (turning out to the view,
# shading the eyes, turning back) and makes up the distance a little at a time; the first is then still behind the skyline, and no two climbers in sight come within 3 px of each other.
CLIMBERS = (0, 12, 23)
STOP = {30: 'turn', 31: 'shade', 0: 'shade', 1: 'shade', 2: 'turn'}


def climb_at(i, p):
    """Climber i's place on the trail (0..31) and drawing at pose p."""
    if i != 1:
        s = (CLIMBERS[i] + p) % BEATS
        return s, GAITS[i][(s + i) % 2]
    if p in STOP:
        return CLIMBERS[1], LOOK[STOP[p]]
    walk = [q for q in range(BEATS) if q not in STOP]
    k = (p - 3) % BEATS + 1                       # poses walked since the stop ended, 1..27
    s = CLIMBERS[1] + int(round(k * BEATS / len(walk)))
    return s % BEATS, GAITS[1][s % 2]


def scene(art, p=0):
    P = PLAN[art]
    H = P['horizon']
    T = Tones()
    sky(T, P['sky'])
    far_range(T, H, P['ridge'])
    far_cones(T, H, P['cones'])
    cracks = lava_sea(T, H)
    summit(T, P['summit'], P['summit_trail'], H + 10)
    near_on = flank(T, P['edge'], P['foot'], P['path'])
    plants(T, cracks, H, near_on | np.roll(near_on, -1, axis=1) | np.roll(near_on, -2, axis=1))
    uncross(T)                               # no small crosses where the cracks meet
    # the climbers: each comes up over the skyline from the trail on its far side, climbs the slope and goes over the shoulder, one place a pose, thirty-two places a loop
    hide = near_on
    feet = trail_points(P['climb'])
    for i in range(len(CLIMBERS)):
        at, rows = climb_at(i, p)
        fx, fy = feet[at]
        T.sprite(rows, fx - 3, fy, LOOKS[i], hide=hide)
    if art:
        rx, ry, pose = raven_at(p)
        T.sprite(RAVEN[pose], rx - 5, ry, RAVEN_INKS)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'climbers')


if __name__ == '__main__':
    skies = {'craters afternoon': [(y, pk.shade('id_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
