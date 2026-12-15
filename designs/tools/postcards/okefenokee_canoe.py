"""okefenokee-canoe: Okefenokee, in the Georgia series.

The picture. Early morning in the Okefenokee Swamp. The water is black with tea from the cypresses, and so still that it
holds everything twice: grey trunks with flared, fluted feet, feathery new green crowns, a little moss, and the peach
sky between them, each a shade darker and browner, fading to black near us. The trees stand in the water in unlike
groups, a big one close by, a few farther off and the rest pale in peach and lilac mist, with some low knees. Flat lily
pads lie loose in the near corners with yellow spatterdock flowers.

Something alive. A plain red canoe crosses with two small paddlers in hats. Ahead of it, nearer to us and well clear of
its way, an alligator floats: two eye bumps, a brow and the low line of a snout.

The story, once a loop (48 frames at 200 ms) on the series' three-frame beat (32 poses). Frame 0: the canoe in the open
water, the alligator watching. Stroke by stroke (four hand-drawn poses, 16 px a stroke) the canoe glides by; its wake
shears the mirror into level slips that slide back into place behind it. As it passes, the alligator sinks: snout, then
eyes, then a thin ring. The canoe leaves at the right, the mirror heals and the swamp is still for two seconds. Then the
eyes come up again, and the canoe comes in from the left, from behind the big trunk.

The mirror. Every tree is a layer with its own foot in the water, and its reflection is that layer turned over about
that foot, so near and far trees reflect from their own rows (`mirror`). `tea` sinks a reflection into black water with
each row nearer to us, the pale sky sooner than the trees: far trunks stand dark on a peach shine, near ones pale on
black. Peach sunk into black goes brown like mud, so its reflection is cast toward rose.

The face. The same swamp drawn again from a little farther off: the near trees keep to the side columns, the clock and
the date sit on open morning sky, and the water and all that moves lie below row 30.

Ramps: the Georgia ramps and helpers follow `savannah_azaleas.py`; ga_okefenokee_bark is the cypresses' grey.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'okefenokee-canoe'
FRAMES, SPEED = 48, 200
META = {"title": "Okefenokee", "category": "nature",
        "description": "A red canoe glides over the black water of the Okefenokee Swamp, cypresses mirrored around it, "
                       "yellow flowers on the lily pads and an alligator's eyes ahead. #georgia #swamp #pixelart"}
TEXT = ('#17103C', '#4A0A38')          # the series' pair

pk.register_ramps({
    'ga_sky': pk.make_ramp(['#38489A', '#5C7CC6', '#8CB2E4', '#C2C6E4', '#F4C2BE', '#FFD0A6', '#FFEBC6']),
    'ga_leaf': pk.make_ramp(['#0C2A3A', '#14483E', '#2A7040', '#5CA044', '#A6CE56', '#E8F2A0']),
    'ga_moss': pk.make_ramp(['#2A3C46', '#48605F', '#70887A', '#9CB098', '#CCD6B8', '#F4F0D4']),
    'ga_haze': pk.make_ramp(['#586898', '#7A8AB0', '#A2AAC4', '#CCBECC', '#EFCEC4', '#FFE4CC']),
    # cypress bark: plum-grey shade to a peach-lit edge
    'ga_okefenokee_bark': pk.make_ramp(['#221C30', '#443E50', '#716A76', '#A0969A', '#D2C2B6', '#FBE6CC']),
})


# ---- helpers (as savannah_azaleas.py's)

def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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
    return np.round(np.asarray(step) * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def dot(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[int(y), int(x)] += (arr(c) - im[int(y), int(x)]) * a


def blank():
    return np.full((N, N, 3), -1.0)


def over(im, top):
    """Lay a layer (its empty pixels are -1) over a picture."""
    on = top[..., 0] >= 0
    im[on] = top[on]


def hazed(im, amount, step=7.0):
    on = im[..., 0] >= 0
    im[on] += (arr(ramp('ga_haze', step)) - im[on]) * amount


# ---- cypresses

def trunk(im, x, top, foot, wide, flare, lean=0.0, seed=0, tall=9.0):
    """A cypress trunk from row top down to its foot: straight and slim, then spreading into a fluted skirt `flare`
    px wide on each side over the last `tall` rows. Sunlit on the right. lean: px to the right at its top."""
    for y in range(max(0, int(top)), min(N - 1, int(foot)) + 1):
        up = foot - y
        skirt = flare * math.exp(-(up / tall) * 2.6)
        half_l = wide / 2 + skirt * (1.0 + 0.12 * math.sin(seed))
        half_r = wide / 2 + skirt * (1.0 - 0.18 * math.sin(seed))
        mid = x + lean * up / max(1.0, foot - top)
        for px in range(int(round(mid - half_l)), int(round(mid + half_r))):
            u = (px + 0.5 - mid) / (half_r if px + 0.5 > mid else half_l)
            s = 4.0 + 2.7 * u
            # flutes: they spread from the trunk into the skirt, so they follow u and not the column
            if wide + 2 * skirt > 4.5:
                flute = math.sin(u * (3.6 + 0.5 * (seed % 3)) * math.pi / 1.25 + seed)
                s += (0.5 + 1.1 * min(1.0, skirt / 2.0)) * flute
            s += 1.7 * (float(vn(px, y * 0.22, 1.5, seed)) - 0.5)
            if px == int(round(mid + half_r)) - 1 and wide > 2:
                s += 0.8
            dot(im, px, y, ramp('ga_okefenokee_bark', float(whole(min(8.6, max(0.8, s))))))


def limb(im, x0, y0, x1, y1, step=3.0):
    for px, py in pk.line(x0, y0, x1, y1):
        dot(im, px, py, ramp('ga_okefenokee_bark', step))


def feathers(im, sprays, seed=0, base=4.4):
    """Cypress leaves: flat, open sprays (middle x, row, half width, depth, brighter by), each lit on top, darker under,
    its lower edge combed into short hanging tips."""
    for i, (cx, cy, rx, ry, more) in enumerate(sprays):
        for px in range(int(cx - rx), int(cx + rx) + 1):
            u = (px - cx) / rx
            if abs(u) > 1:
                continue
            arc = math.sqrt(1 - u * u)
            h0, h1 = float(_hash(px, i, seed)), float(_hash(px, i, seed + 5))
            up = int(round(ry * 0.55 * arc + 0.9 * (h0 - 0.5)))
            down = int(round(ry * 0.6 * arc + 1.8 * (h1 - 0.45)))
            for py in range(int(round(cy + 0.9 * u * u)) - up, int(round(cy + 0.9 * u * u)) + down + 1):
                v = (py - cy) / max(1.0, ry)
                s = base + more - 2.1 * v + 0.9 * u + 1.2 * (float(_hash(px // 2, py, seed + i)) - 0.5)
                dot(im, px, py, ramp('ga_leaf', float(whole(min(8.6, max(1.4, s))))))


def beard(im, x, y, long, wide, seed=0, light=0.0):
    """A little Spanish moss: a soft drape that narrows to one ragged end."""
    for i in range(wide):
        n = max(2, int(round(long * (1 - 0.34 * abs(i - (wide - 1) / 2.0 + 0.3) - 0.2 * float(_hash(i, 1, seed))))))
        for j in range(n):
            s = 3.6 + 1.2 * (i - wide / 2) + light - 1.4 * j / long + 0.8 * (float(_hash(i, j // 2, seed)) - 0.5)
            dot(im, x + i, y + j, ramp('ga_moss', float(whole(min(7, max(1, s))))))


def knee(im, x, foot, tall):
    """A cypress knee: a low blunt cone, lit on the right."""
    for j in range(tall):
        half = 1 if j < tall - 1 and tall > 2 else 0
        for px in range(x - half, x + half + 1):
            dot(im, px, foot - j, ramp('ga_okefenokee_bark', 2.6 + 2.0 * (px - x + half)))


def mist_trees(im, line, foot, step, seed):
    """A far row of cypresses in mist: round unlike heads of leaves over thin pale trunks, melting toward the water."""
    xs = [p[0] for p in line]
    top = np.interp(XX, xs, [p[1] for p in line])
    body = np.zeros((N, N), bool)
    x, i = -2.0, 0
    while x < N + 3:
        r = 2.2 + 2.2 * float(_hash(i, 1, seed))
        y = float(np.interp(x, xs, [p[1] for p in line])) + 2.6 * float(_hash(i, 2, seed))
        body |= np.hypot(XX - x, (YY - y - r) * 1.15) < r
        x += 1.5 + r * (0.7 + 0.5 * float(_hash(i, 3, seed)))
        i += 1
    body |= YY > top + 5
    body &= YY <= foot
    s = step + 2.4 * np.clip((YY - top - 2) / np.maximum(1, foot - top - 2), 0, 1) ** 1.3
    s = s - 0.7 * (vn(XX, YY, 2.6, seed + 2) > 0.6) * (YY < top + 6)
    im[body] = colours('ga_haze', whole(s, 2))[body]
    x, i = 1, 0
    while x < N:
        for y in range(int(top[0, x]) + 5, int(foot) + 1):
            dot(im, x, y, ramp('ga_haze', max(0, float(whole(s[y, x], 2)) - 1.0)))
        x += 3 + int(5 * float(_hash(i, 7, seed)))
        i += 1


# ---- the plan of both versions

PLAN = {
    True: dict(
        water=31, sky=[(0, 3.6), (9, 4.8), (18, 6.6), (27, 8.2), (31, 9.2), (63, 9.2)],
        mist=[([(0, 22), (12, 21), (24, 24), (34, 26), (44, 24), (54, 21), (64, 22)], 5.2, 3),
              ([(0, 26), (14, 25), (28, 28), (40, 28), (52, 25), (64, 26)], 3.8, 8)],
        lane=46, start=17, gator=(44, 57)),
    False: dict(
        water=34, sky=[(0, 4.0), (10, 5.2), (20, 6.8), (29, 8.4), (34, 9.4), (63, 9.4)],
        mist=[([(0, 24), (10, 25), (22, 29), (34, 30), (46, 28), (56, 25), (64, 24)], 5.4, 3),
              ([(0, 29), (14, 30), (28, 32), (40, 32), (52, 30), (64, 29)], 4.0, 8)],
        lane=47, start=17, gator=(44, 57)),
}


def trees(art):
    """The cypresses, far to near: (row of the foot, layer)."""
    out = []

    def tree(foot, haze, draw):
        im = blank()
        draw(im)
        hazed(im, haze)
        out.append((foot, im))
    if art:
        def far(im):
            for x, t, w, fl, ln, sd in ((20, 11, 1.6, 1.4, 1, 2), (25, 15, 1.2, 1.0, -1, 4), (37, 14, 1.6, 1.2, 0, 5)):
                trunk(im, x, t, 33, w, fl, ln, sd, 6)
            feathers(im, [(21, 12, 4, 2, 0), (18, 15, 3, 1.4, -.6), (24, 17, 3, 1.4, -.4), (37, 13, 3.4, 2, 0),
                          (35, 17, 2.6, 1.2, -.6), (39.6, 19, 2.2, 1.2, -.4), (26, 14, 2.6, 1.6, .2)], 11, 5.0)
        tree(33, .52, far)

        def mid(im):
            trunk(im, 45, 4, 36, 2.6, 2.4, 1, 1, 8)
            limb(im, 46, 12, 42, 9)
            feathers(im, [(46, 2, 3, 2, .6), (43.6, 5, 3.6, 1.6, .2), (48.6, 6.4, 3.4, 1.6, 0), (42, 9.6, 3.6, 1.6, 0),
                          (48.6, 11.6, 2.6, 1.3, -.4), (43.4, 15, 2.6, 1.2, -.6)], 21, 5.0)
            knee(im, 41, 36, 2)
        tree(36, .24, mid)

        def right(im):
            trunk(im, 55, -2, 40, 4, 3.0, -2, 4, 10)
            limb(im, 54, 14, 49, 12)
            limb(im, 55, 19, 60, 16)
            feathers(im, [(53, 1, 8, 3, .2), (58, 6, 5, 2, 0), (49, 12, 3.4, 1.6, -.2), (61, 15, 3.6, 2, -.2)], 31, 4.6)
            beard(im, 48, 13, 6, 3, 3, .6)
            beard(im, 59, 17, 8, 3, 5)
            knee(im, 49, 40, 3)
            knee(im, 61, 40, 2)
        tree(40, .08, right)

        def near(im):
            trunk(im, 7, -2, 50, 7, 6.4, 1, 2, 11)
            limb(im, 10, 12, 17, 8, 2.6)
            limb(im, 4, 20, 0, 17, 2.6)
            feathers(im, [(8, 0, 12, 3.4, -.4), (19, 3, 6, 2.4, .2), (17, 8, 5, 2, .2), (1, 6, 4, 2.4, -.8), (1, 16, 3, 2, -.6)],
                     41, 4.2)
            beard(im, 14, 9, 11, 4, 7, .4)
            beard(im, 20, 8, 6, 3, 9, .8)
            beard(im, 0, 18, 9, 3, 2)
            knee(im, 17, 50, 4)
            knee(im, 20, 50, 2)
        tree(50, 0, near)
    else:
        def far(im):
            for x, t, w, fl, ln, sd in ((17, 27, 1.4, 1.0, 0, 2), (21, 30, 1.0, .8, 0, 4), (39, 28, 1.4, 1.0, 0, 5)):
                trunk(im, x, t, 36, w, fl, ln, sd, 4)
            feathers(im, [(17, 26, 2, 1.4, .4), (15.6, 28.4, 2.4, 1.1, 0), (18.4, 29.6, 1.8, 1, -.3), (21.4, 30, 2, 1.1, 0),
                          (39, 27, 1.8, 1.3, .4), (40.4, 29.4, 2.2, 1, 0), (37.4, 30.6, 2, 1, -.4)], 11, 5.0)
        tree(36, .5, far)

        def mid(im):
            trunk(im, 48, 24, 39, 2, 1.6, 1, 1, 6)
            feathers(im, [(49, 24, 2, 1.4, .6), (47.4, 26, 3, 1.3, .2), (50.8, 28, 2.8, 1.2, 0), (46.4, 30, 2.6, 1.1, -.4)], 21, 5.0)
            knee(im, 44, 39, 2)
        tree(39, .24, mid)

        def right(im):
            trunk(im, 59, -2, 42, 4, 3.2, 0, 4, 8)
            limb(im, 60, 22, 63, 19)
            limb(im, 58, 31, 55, 29)
            feathers(im, [(61, 1, 6, 3, .2), (62, 8, 4, 2.2, 0), (62, 18, 3, 1.8, -.2), (59, 4, 4, 1.6, .2), (55, 29, 2.6, 1.4, 0)],
                     31, 4.6)
            beard(im, 61, 20, 8, 3, 5)
            beard(im, 56, 5, 5, 2, 3, .6)
            knee(im, 53, 42, 3)
        tree(42, .08, right)

        def near(im):
            trunk(im, 4, -2, 51, 6, 5.4, 0, 2, 10)
            limb(im, 6, 33, 11, 30, 2.6)
            feathers(im, [(3, 0, 8, 3.2, -.2), (7, 4, 3.6, 1.8, .2), (0, 8, 3, 2.2, -.6), (11, 30, 3.6, 1.6, .2)], 41, 4.2)
            beard(im, 7, 6, 9, 2, 7, .4)
            beard(im, 10, 31, 7, 3, 9, .6)
            beard(im, 0, 10, 9, 2, 2)
            knee(im, 13, 51, 3)
        tree(51, 0, near)
    return out


# ---- the mirror

BLACK = '#0B0812'                     # the water itself
SHINE = '#E8BCB4'                     # the morning on a ripple
SKY_KEEP = ([0, 2, 5, 8, 12, 17, 32], [0.90, 0.84, 0.73, 0.53, 0.28, 0.15, 0.07])
TREE_KEEP = ([0, 6, 12, 20, 32], [0.58, 0.54, 0.56, 0.52, 0.36])


def tea(im, art, cast=(1.0, 0.89, 0.92), keep=TREE_KEEP):
    """A reflection's own colours in black water, darker with each row nearer to us. The pale sky sinks to black sooner
    than the trees, so far trunks stand dark on a peach shine and near ones pale on black."""
    k = np.interp(YY - PLAN[art]['water'], *keep)[..., None]
    return im * np.array(cast) * k + arr(BLACK) * (1 - k)


def mirror(layer, foot):
    """A layer turned over about its foot in the water."""
    out = blank()
    for y in range(int(foot) + 1, N):
        sy = 2 * int(foot) + 1 - y
        if 0 <= sy < N:
            out[y] = layer[sy]
    return out


def pad(im, x, y, half, deep, seed=0, cut=1):
    """A lily pad lying flat: a ragged olive-green oval, a pale sky shine on its far edge, a notch, a dark edge below."""
    for j in range(deep + 1):
        w = half * math.sqrt(max(0.0, 1 - ((j - deep * 0.5) / (deep * 0.62 + 0.5)) ** 2))
        for px in range(int(round(x - w)), int(round(x + w)) + 1):
            if cut and j == deep // 2 + (deep > 1) and px in (int(x + cut), int(x + cut) + 1):
                continue
            s = 5.0 - 0.9 * j + 1.0 * (px - x) / half + 1.2 * (float(_hash(px // 2, j, seed)) - 0.5)
            dot(im, px, y + j, ramp('ga_leaf', float(whole(min(7.4, max(2, s + (1.2 if j == 0 else 0)))))))
    for px in range(int(x - half * 0.7), int(x + half * 0.7) + 1):
        dot(im, px, y + deep + 1, '#08060E', 0.7)


def flower(im, x, y, big=True):
    """Spatterdock: a yellow cup, wider than tall, on a short stem to one side."""
    g = {'y': '#FFEC84', 'Y': '#FFCB30', 'o': '#D98A1C'}
    for j, row in enumerate(['yyY', 'YYo'] if big else ['yY', 'Yo']):
        for i, ch in enumerate(row):
            dot(im, x + i, y + j, g[ch])
    dot(im, x + 1, y + 2, ramp('ga_leaf', 4))


PADS = {True: [(4, 55, 5, 2, 1), (14, 57, 5, 2, 2), (24, 61, 5, 2, -2), (3, 60, 5, 2, 2), (13, 62, 5, 2, 1),
               (33, 59, 3, 1, 0), (62, 61, 4, 1, -2), (52, 62, 4, 1, 1)],
        False: [(3, 56, 4, 2, 1), (12, 58, 5, 2, 2), (21, 62, 5, 1, -2), (3, 61, 5, 2, 2), (30, 59, 3, 1, 0),
                (61, 61, 4, 2, -2), (51, 63, 4, 1, 1)]}
FLOWERS = {True: [(9, 52, 1), (19, 56, 1), (27, 58, 0), (59, 60, 1)],
           False: [(8, 54, 1), (17, 58, 0), (58, 60, 1), (24, 59, 0)]}

_STILL = {}
SLIPS = (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, -1)


def still(art):
    """What never changes: the water with every reflection in it, what stands behind the canoe, and what is nearer."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    w0 = P['water']
    stand = trees(art)
    air = np.stack([np.tile(arr(ramp('ga_sky', float(np.interp(y, *zip(*P['sky']))))), (N, 1)) for y in range(N)])
    mist = blank()
    for i, (line, step, seed) in enumerate(P['mist']):
        mist_trees(mist, line, w0, step, seed)
    water = tea(np.maximum(mirror(air, w0), 0), art, (1.0, 0.79, 0.95), SKY_KEEP)
    m = mirror(mist, w0)
    water[m[..., 0] >= 0] = tea(m, art, (0.88, 0.78, 0.90), SKY_KEEP)[m[..., 0] >= 0]
    for foot, im in stand:
        m = mirror(im, foot)
        on = m[..., 0] >= 0
        water[on] = tea(m, art)[on]
    gx, gy = P['gator']                            # plain black water round the alligator, so that it shows
    clear = np.clip(1.7 - np.hypot((XX - gx - 9) / 13, (YY - gy + 1) / 6), 0, 1)
    water += (arr('#0E0A14') - water) * (0.8 * clear)[..., None]
    for y in range(w0 + 5, N):                     # a few rows slip a pixel: level breaks in the mirror
        slip = SLIPS[(y - w0) % len(SLIPS)]
        if slip:
            water[y] = np.roll(water[y], slip, axis=0)
    back = air.copy()
    over(back, mist)
    behind, front, cover = blank(), blank(), np.zeros((N, N), bool)
    for foot, im in stand:
        over(front if foot > P['lane'] else behind, im)
        if foot > P['lane']:                       # a nearer tree's reflection hides the canoe's
            cover |= mirror(im, foot)[..., 0] >= 0
    near = blank()
    for i, (x, y, h, d, cut) in enumerate(PADS[art]):
        pad(near, x, y, h, d, i, cut)
    for x, y, big in FLOWERS[art]:
        flower(near, x, y, big)
    _STILL[art] = dict(air=back, water=water, behind=behind, front=front, near=near, cover=cover)
    return _STILL[art]


# ---- the canoe: hand-drawn, bow to the right

HULL = {True: ['r.........................r',
               'rR.......................rr',
               'RrggggggggggggggggggggggrrR',
               '.RrrrrrrrrrrrrrrrrrrrrrrrR.',
               '..DRRRRRRRRRRRRRRRRRRRRRD..'],
        False: ['r...................r',
                'rgggggggggggggggggggr',
                'RrrrrrrrrrrrrrrrrrrrR',
                '.DRRRRRRRRRRRRRRRRRD.']}
# paddlers, by pose of the stroke: reach, catch, pull, lift. Each stands on the gunwale's row.
CREW = {True: [['...hh.....',
                '..HHHHh...',
                '...hsn....',
                '..ttts....',
                '.tttttaa..',
                '.ttTt..pa.',
                '.tTTt...p.'],
               ['..hh......',
                '.HHHHh....',
                '..hsn.....',
                '.ttts.....',
                '.ttttaaa..',
                '.tTtt.p...',
                '.TTtt.ap..'],
               ['..hh......',
                '.HHHHh....',
                '..hsn.....',
                '.ttts.....',
                '.tttaap...',
                '.tTtt.p...',
                '.TTttap...'],
               ['..hh......',
                '.HHHHh....',
                '..hsn.....',
                '.ttts...p.',
                '.ttttaap..',
                '.tTtt.p...',
                '.TTttp....']],
        False: [['..hh....',
                 '.HHHHh..',
                 '..ssn...',
                 '.tttaa..',
                 '.ttT..p.',
                 '.tTT...p'],
                ['..hh....',
                 '.HHHHh..',
                 '..ssn...',
                 '.tttaa..',
                 '.tTt.p..',
                 '.TTt..p.'],
                ['..hh....',
                 '.HHHHh..',
                 '..ssn...',
                 '.tttap..',
                 '.tTt.p..',
                 '.TTtap..'],
                ['..hh....',
                 '.HHHHh..',
                 '..ssn...',
                 '.ttt..p.',
                 '.tTtap..',
                 '.TTtp...']]}
SEATS = {True: (4, 14), False: (3, 11)}
# the near paddle below the gunwale: (column from the paddler's left, row below the gunwale's, shaft or blade)
BLADE = {True: [[(9, 0, 'p'), (9, 1, 'p'), (10, 2, 'b'), (10, 3, 'b')],
                [(7, 0, 'p'), (8, 1, 'p'), (8, 2, 'b'), (9, 3, 'b')],
                [(5, 0, 'p'), (5, 1, 'p'), (4, 2, 'b'), (3, 3, 'b')],
                []],
         False: [[(8, 0, 'p'), (8, 1, 'b'), (8, 2, 'b')],
                 [(6, 0, 'p'), (7, 1, 'b'), (7, 2, 'b')],
                 [(4, 0, 'p'), (4, 1, 'b'), (3, 2, 'b')],
                 []]}
PAINT = {'r': '#F04A3C', 'R': '#C42A38', 'D': '#7C1A34', 'g': '#FFC89A', 'p': '#DDA062', 'b': '#FFE9B4',
         's': '#C88460', 'n': '#E0A078', 'a': '#C88460'}
WEAR = [{'h': '#F0D08C', 'H': '#D8AC62', 't': '#58B8C4', 'T': '#2E7C98'},       # astern: a straw hat, a blue shirt
        {'h': '#EDE6DC', 'H': '#C0B4BC', 't': '#F8B040', 'T': '#CC7430'}]       # in the bow: a white hat, an orange vest
GLIDE = (0, 3, 7, 12)                 # px into each 16 px stroke at its four poses


def place(art, p):
    """The canoe's left column at pose p, or None while it is off the panel."""
    q = p if p < 16 else p - BEATS
    x = PLAN[art]['start'] + 16 * (q // 4) + GLIDE[q % 4]
    return x if -len(HULL[art][0]) < x < N else None


def canoe(art, p):
    """The canoe at pose p, as {(x, rows above the waterline): colour}; row 0 is the hull's lowest."""
    x0 = place(art, p)
    if x0 is None:
        return {}
    out, hull = {}, HULL[art]
    rail = len(hull) - (3 if art else 3)          # the gunwale's row
    for who, sx in enumerate(SEATS[art]):
        rows = CREW[art][p % 4]
        wear = dict(PAINT, **WEAR[who])
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    out[(x0 + sx + i, len(hull) - 1 - rail + len(rows) - j)] = wear[ch]
    for j, row in enumerate(hull):
        for i, ch in enumerate(row):
            if ch != '.':
                out[(x0 + i, len(hull) - 1 - j)] = PAINT[ch]
    for dx, dy, ch in BLADE[art][p % 4]:          # only the bow's paddle is on our side
        out[(x0 + SEATS[art][1] + dx, len(hull) - 1 - rail - dy)] = PAINT[ch]
    return out


# ---- the alligator: hand-drawn, its snout to the left

GATOR = {True: [['.........oo..oo...',
                 '.........ml.olll..',
                 '.ol.....lmmmlykm..',
                 'lmmmllllmmmmmkmmm.',
                 '.ddmmmmmmddmmmmd..'],
                ['.........oo..oo...',
                 '.........ml.olll..',
                 '.ol.....lmmmlykm..',
                 'lmm..lmm.ddmmkmm..'],
                ['.........oo..oo...',
                 '.........mm.lykm..']],
         False: [['.......oo.oo..',
                  '.......ml.oll.',
                  '.ol...lmmmykm.',
                  'lmmllllmmmkmm.',
                  '.dmmmmddmmmd..'],
                 ['.......oo.oo..',
                  '.......ml.oll.',
                  '.ol...lmmmykm.',
                  'lm..lm.ddmkm..'],
                 ['.......oo.oo..',
                  '.......mm.ykm.']]}
HIDE = {'o': '#C4C48A', 'l': '#92A05E', 'm': '#5C6E48', 'd': '#2E3A32', 'y': '#FFD24A', 'k': '#0C0A10'}
# how deep it lies at each pose: 0 all of it, 1 the snout going under, 2 the eyes alone, None gone
DEEP = {**{p: 0 for p in range(5)}, 5: 1, 6: 1, 7: 2, 8: 2, 23: 2, 24: 2, 25: 1, 26: 1, **{p: 0 for p in range(27, 32)}}


def alligator(im, art, p):
    x, y = PLAN[art]['gator']
    d = DEEP.get(p)
    wide = len(GATOR[art][0][0])
    ring = {0: (1, wide - 1, .34), 1: (0, wide - 1, .42), 2: (4, wide, .42)}.get(d)
    if p in (9, 10):
        ring = (5, wide - 1, .34)
    if p in (11, 12):
        ring = (3, wide + 1, .2)
    if p == 22:
        ring = (5, wide - 1, .3)
    if ring:                                       # a thin ripple, open in the middle
        a, b, s = ring
        for px in range(a, b):
            if not (a + b) // 2 - 1 <= px <= (a + b) // 2:
                dot(im, x + px, y + 1, SHINE, s)
    if d is None:
        return
    rows = GATOR[art][d]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                dot(im, x + i, y - len(rows) + 1 + j + (d == 0), HIDE[ch], 1.0 if ch != 'd' else 0.85)


# ---- the wake

def stern_passed(art, p, x):
    """How many poses ago the canoe's stern passed column x; a large number before it has."""
    best = 99.0
    for back in range(0, 14):
        a, b = place_free(art, p - back), place_free(art, p - back - 1)
        if b <= x + 1 < a:
            best = back + (a - x - 1) / (a - b)
            break
    return best


def place_free(art, p):
    """The canoe's place without the panel's edges, following one crossing at a time."""
    q = p if p < 16 else p - BEATS
    if q < -16:
        q += BEATS
    return PLAN[art]['start'] + 16 * (q // 4) + GLIDE[q % 4]


WAKE = 9.0                            # poses until the mirror has healed


def shear(art, p):
    """How far each water pixel's reflection is pushed aside by the wake at pose p, whole pixels, and the light on it."""
    lane = PLAN[art]['lane']
    push, light = np.zeros((N, N), int), np.zeros((N, N))
    for x in range(N):
        age = stern_passed(art, p, x)
        if age > WAKE:
            continue
        for y in range(lane - 2, min(N, lane + 9)):
            d = y - lane
            out = 0.4 + 0.75 * age                                  # the wake opens as it ages
            if not -out * 0.5 <= d <= out + 1:
                continue
            fall = (1 - age / WAKE)
            side = 1 if (y // 2) % 2 else -1
            push[y, x] = side * int(round(2.2 * fall * (1 - 0.06 * abs(d))))
            if abs(d - 2 * round(out / 2)) < 0.6 and age < 7 and _hash(x // 5, y, 3) < 0.62:
                light[y, x] = 0.42 * fall
            elif d == 1 and age < 3:
                light[y, x] = 0.36 * fall
    return push, light


def frame_at(p, art):
    P, L = PLAN[art], still(art)
    lane, w0 = P['lane'], P['water']
    im = L['air'].copy()
    push, light = shear(art, p)
    col = np.clip(XX.astype(int) + push, 0, N - 1)
    water = L['water'][YY.astype(int), col]
    water = water + (arr(SHINE) - water) * light[..., None]
    im[w0 + 1:] = water[w0 + 1:]
    # level ripples that are always there, few and thin
    for y, x0, x1, s in RIPPLES[art]:
        for x in range(x0, x1):
            dot(im, x, y, SHINE, s)
    over(im, L['behind'])
    boat = canoe(art, p)
    x0 = place(art, p)
    if boat:                                                         # its reflection: shorter, darker, sheared in pairs
        for (x, up), c in sorted(boat.items(), key=lambda i: -i[0][1]):
            down = up if up < 3 else 2 + int(round((up - 2) * 0.55))
            y = lane + 2 + down
            slip = (0, 1, 1, -1, -1, 1, 1, 0, 0, -1, -1, 0)[min(11, down)]
            if not (0 <= x + slip < N and y < N) or L['cover'][y, x + slip]:
                continue
            dot(im, x + slip, y, arr(c) * np.array([.44, .37, .41]) + arr(BLACK) * .4, 0.86 if down % 3 != 2 else 0.5)
        n = len(HULL[art][0])
        for x in range(x0 + 2, x0 + n - 2):                          # its dark waterline
            dot(im, x, lane + 1, '#0A0610', 0.9)
        for x in (x0 + n - 1, x0 + n, x0 + n + 1):                   # the bow's small ripple
            dot(im, x, lane + 1, SHINE, 0.5)
        for (x, up), c in boat.items():
            dot(im, x, lane - up, c)
        if p % 4 in (1, 2):                                          # where the blade goes in
            bx = x0 + SEATS[art][1] + BLADE[art][p % 4][-1][0]
            for x in (bx - 3, bx - 2):
                dot(im, x, lane + 1, '#FFE4C4', 0.6)
    over(im, L['front'])
    alligator(im, art, p)
    over(im, L['near'])
    return im


RIPPLES = {True: [(39, 24, 35, .30), (42, 30, 37, .18), (51, 36, 43, .16), (35, 8, 16, .2)],
           False: [(41, 22, 32, .30), (44, 33, 40, .18), (52, 34, 41, .16)]}

_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'swamp')


if __name__ == '__main__':
    stops = [(y, ramp('ga_sky', s)) for y, s in PLAN[False]['sky']]
    keep = {pk.stops_colour(stops, y) for y in range(0, 28, 2)} | {PAINT['r'], PAINT['R'], HIDE['y']}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': stops[:4]}, keep=keep)
    pk.finish(problems, code)
