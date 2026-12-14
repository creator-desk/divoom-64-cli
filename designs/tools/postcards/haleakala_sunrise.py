"""haleakala-sunrise: Haleakalā Sunrise, a design of the Hawaii series.

The picture. Dawn on the rim of Haleakalā's summit crater on Maui. We stand high above a sea of cloud: it lies flat and
white to the horizon, its billows lit pink and peach, gold under the sun, with lilac shade between them. The sky goes
from deep indigo above, where the last stars fade, through violet and rose to molten gold at the horizon, and in the
middle the sun's first bright rim has broken over the cloud. Below us the vast crater falls away: its far rim is a low
dark wall with a gap where the cloud spills in, and its floor is a sweep of red, ochre and charcoal cinder, still in the
night's shade, with three smooth rounded cinder cones in rust and maroon, each with the dish of its crater on top. On
the near slope, in the first light, stand Haleakalā silverswords: round rosettes of curved silver leaves, the largest
with its tall flowering stalk of maroon heads; and a pair of nēnē walk the rim path between them.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the sun's rim just above the cloud, the first light on the
silverswords' tips. The sun rises a little; its light spreads out across the cloud sea and down into the crater,
reaching the cinder cones one after another, the farthest first, and each turns from maroon to glowing rust; the
silverswords light up from the tips of their leaves down. Meanwhile the nēnē walk a few steps along the path, and the
one in front stretches its neck up and calls. They turn and walk back, the cloud spilling through the gap drifts on,
and the light eases back to where the loop began: the loop is the moment of first light, held.

How it is drawn. The sky, the sun and its glow are steps of one ramp; the cloud sea is another, lilac in its shade,
pink and peach on its tops and gold and cream where the sun is. The cloud sea is rows of round billows on flat feet,
smaller and paler towards the horizon, each row painted over the one behind it. The cinder is one ramp from maroon to
glowing rust, with ochre and charcoal swaths. Every light is one envelope over the poses (`light`), delayed by how far
the place is from the sun, so each pixel brightens once and dims once a loop.

The face. The clock and the date sit on the still indigo-violet sky. The sun rises in the middle below row 28, and its
changing glow stays below row 28 there; the flowering silversword stands in the left-hand column.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'haleakala-sunrise'
FRAMES = pk.FRAMES
POSES = 32
META = {"title": "Haleakalā Sunrise", "category": "nature",
        "description": "The sun breaks over a sea of cloud below Haleakalā's summit on Maui, lighting the cinder "
                       "cones "
                       "in the crater and the silverswords on its rim, as a pair of nēnē walk by. "
                       "#maui #hawaii #pixelart"}
TEXT = ('#FFF8E0', '#FFDC7C')                                     # the light pair, for a deep dawn sky

pk.register_ramps({
    # the dawn sky, its glow and the sun: deep indigo, violet, rose, molten gold, the sun's white-gold
    'hi_haleakala_sky': pk.make_ramp(['#141650', '#1C1C5C', '#28226A', '#3A2876', '#522E80', '#703488', '#923C88',
                                      '#B84A84', '#DC5E78', '#F47E6A', '#FFA25C', '#FFC260', '#FFDC80', '#FFEEA8',
                                      '#FFF8D8'], 15),
    # the cloud sea: lilac shade, pink, peach, gold, cream
    'hi_haleakala_cloud': pk.make_ramp(['#3C3474', '#5A4C8C', '#7E66A2', '#A47EB0', '#CA92B4', '#EAA6AE',
                                        '#FFBAA2', '#FFCC98', '#FFDDA0', '#FFEDC0', '#FFF8E6'], 11),
    # red cinder: night maroon, rust, glowing rust, orange in full light
    'hi_haleakala_cinder': pk.make_ramp(['#1A0E26', '#2C1230', '#441834', '#5E2034', '#7A2A34', '#983834',
                                         '#B44A34', '#CC6036', '#E07A40', '#F09A52', '#FCC070'], 11),
    # ochre cinder
    'hi_haleakala_ochre': pk.make_ramp(['#24162C', '#3E2632', '#5E3A36', '#80543C', '#A27044', '#C08C50',
                                        '#D8A860', '#ECC47A', '#F8DC9C'], 11),
    # charcoal cinder
    'hi_haleakala_ash': pk.make_ramp(['#120E22', '#1C162C', '#281E36', '#342640', '#42304A', '#523C52',
                                      '#664A5C', '#7E5C64'], 11),
    # silversword leaves: blue-grey shade, silver, the first light's warm white and gold
    'hi_haleakala_silver': pk.make_ramp(['#1E2444', '#323C62', '#4E5C82', '#7282A4', '#98A8C2', '#BCC8DA',
                                         '#DCE2EA', '#F4F2EC', '#FFF0D0', '#FFE0A0'], 11),
    # the flowering stalk's heads: maroon and wine
    'hi_haleakala_bloom': pk.make_ramp(['#22102C', '#3E1638', '#5E1E44', '#80284E', '#A2385A', '#C24E66',
                                        '#DE7076', '#F4A08A'], 11),
})

GOLD = '#FFD27A'


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def interp(points, x):
    if x <= points[0][0]:
        return points[0][1]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return points[-1][1]


def light(P):
    """The story's light, 0..1 over the poses: up from pose 3 to 15, held, eased back from 21 to 31."""
    return min(smoothstep((P - 3) / 12.0), 1.0 - smoothstep((P - 21) / 10.0))


def late(P, delay, span=6.0):
    """The light at a place it reaches `delay` poses later than the sun, and leaves as much earlier."""
    up = smoothstep((P - 3 - delay) / span)
    down = 1.0 - smoothstep((P - 21 - (9 - delay) * 0.6) / 8.0)
    return max(0.0, min(up, down))


# ---- the layout of each version

ART = dict(
    H=30, sun=(32, 6.2, 34.2),                                  # the horizon row; the sun's column, radius, lowest row
    sky=[(0, 0.2), (6, 1.4), (12, 3.0), (17, 4.6), (21, 6.0), (24, 7.3), (27, 8.8), (29, 10.0), (30, 10.6)],
    bands=[(31, 1.0, 3), (32, 1.4, 4), (34, 2.0, 5), (36, 2.6, 6), (39, 3.2, 7), (42, 4.0, 9), (45, 4.6, 10)],
    rim=[(-2, 43), (4, 42.5), (8, 44), (11, 46), (15, 47), (19, 46.6), (22, 44.6), (27, 43.6), (33, 44), (39, 43.2),
         (45, 43.6), (51, 42.6), (57, 43), (66, 42)],
    gap=(10, 22),
    floor=47,
    cones=[(53, 48.2, 4.5, 2.6, 0), (19, 49.6, 6.5, 4.0, 1), (39, 51.4, 9.5, 5.8, 2)],
    near=[(-2, 49), (4, 50.5), (10, 51.5), (18, 51.6), (28, 51.8), (38, 52), (46, 52), (54, 51.5), (60, 50.5),
          (66, 49)],
    path=[(-2, 62), (8, 61.4), (18, 61.2), (30, 61.2), (42, 61), (52, 59.6), (60, 57.4), (66, 56.5)],
    geese=(20, 62), stars=[(6, 3), (19, 7), (47, 4), (58, 10), (36, 2), (27, 12)],
    swords=[dict(x=8, base=59, size='big', stalk=19, seed=1),
            dict(x=55, base=60, size='mid', stalk=0, seed=2),
            dict(x=17, base=54, size='small', stalk=0, seed=3)],
    wisp=True)

FACE = dict(
    H=36, sun=(32, 5.4, 39.6),
    sky=[(0, 0.0), (10, 1.0), (18, 2.0), (24, 3.0), (27, 4.0), (30, 5.6), (33, 7.6), (35, 9.4), (36, 10.4)],
    bands=[(37, 1.0, 4), (38, 1.2, 5), (40, 1.8, 7), (42, 2.4, 9), (45, 3.0, 11), (48, 3.6, 13)],
    rim=[(-2, 45), (4, 44.6), (8, 45.6), (11, 47), (15, 47.6), (19, 47.4), (22, 46.2), (27, 45.6), (33, 46),
         (39, 45.4), (45, 45.8), (51, 45), (57, 45.4), (66, 44.6)],
    gap=(10, 22),
    floor=48,
    cones=[(51, 49.5, 3.6, 2.0, 0), (19, 52, 6.0, 3.4, 1), (41, 54.5, 8.5, 4.8, 2)],
    near=[(-2, 53), (4, 54), (10, 55.6), (18, 56.8), (28, 57.4), (38, 57.6), (46, 57), (54, 55.6), (60, 54), (66, 53)],
    path=[(-2, 62), (8, 61.4), (18, 61), (30, 61), (42, 60.6), (52, 59.6), (60, 58.4), (66, 57.5)],
    geese=(20, 62), stars=[(4, 4), (59, 6), (7, 15)],
    swords=[dict(x=6, base=61, size='big', stalk=17, seed=1),
            dict(x=58, base=62, size='mid', stalk=0, seed=2),
            dict(x=17, base=58, size='small', stalk=0, seed=3)],
    wisp=False)


# ---- the sky and the sun

def sky_step(L, x, y, P, art):
    s = interp(L['sky'], y)
    sx, r, low = L['sun']
    cy = low - 3.0 * light(P)
    d = math.hypot(x + 0.5 - sx, (y + 0.5 - cy) * 1.5)
    d0 = math.hypot(x + 0.5 - sx, (y + 0.5 - low) * 1.5)
    base = 2.2 * max(0.0, 1 - d0 / 30.0) ** 1.8                  # the dawn's glow round the sun, always there
    more = 1.6 * light(P) * max(0.0, 1 - d / 22.0) ** 1.6       # and its swell as the sun comes up
    if not art:
        base *= smoothstep((y - 22) / 10.0)
        more *= smoothstep((y - 28.5) / 4.0) if 9 <= x <= 55 else smoothstep((y - 20) / 8.0)
    return s + base + more


def sun_cover(L, x, y, P):
    """How much of pixel (x, y) the sun's disc covers (0..1), in quarters, above the horizon only."""
    sx, r, low = L['sun']
    cy = low - 3.0 * light(P)
    if y >= L['H']:
        return 0.0
    n = 0
    for i in range(4):
        for j in range(4):
            if math.hypot(x + (i + 0.5) / 4 - sx, y + (j + 0.5) / 4 - cy) < r:
                n += 1
    return round(n / 16 * 4) / 4


def sky(f, L, P, art):
    for y in range(L['H']):
        for x in range(N):
            s = sky_step(L, x, y, P, art)
            c = shade('hi_haleakala_sky', round(s * 3) / 3)
            a = sun_cover(L, x, y, P)
            if a > 0:
                c = mix(c, shade('hi_haleakala_sky', 13.4 + 0.6 * a), min(1.0, 0.35 + a))
            f[(x, y)] = c
    for (x, y) in L['stars']:
        f[(x, y)] = mix(f[(x, y)], '#E8E4FF', 0.55 - 0.03 * y)
    if art:                                                    # one small cloud high in the sky, still: round
        foot = 14.5                                            # billows on a flat foot, violet above, rose and gold
        for x in range(4, 26):                                 # underneath where the dawn lights it
            high = 0.0
            for bx, r in ((7.5, 1.4), (10.5, 2.4), (14.5, 3.3), (18.5, 2.5), (21.5, 1.6), (24, 1.0)):
                d = (x + 0.5 - bx) / (r * 1.15)
                if abs(d) < 1:
                    high = max(high, r * math.sqrt(1 - d * d))
            for y in range(int(foot - high), int(foot) + 1):
                up = foot - y
                if up > high:
                    continue
                c = '#F6A274' if up < 0.9 else '#C8708E' if up < 1.9 else '#7E4C8E'
                f[(x, y)] = mix(f[(x, y)], c, 0.85)


# ---- the cloud sea

def puffs(L):
    """The cloud sea's heads, far to near: (foot row, centre column, half width, height), scattered unevenly, larger
    towards us, so that the sea is a crowd of round heads and not a set of stripes."""
    H = L['H']
    bottom = max(p[1] for p in L['rim']) + 3
    out = []
    y = H + 1.0
    row = 0
    while y < bottom:
        z = y - H
        w = 2.4 + 0.75 * z                                         # half width
        hgt = 0.8 + 0.34 * z
        x = -w + 2.0 * (noise(row, 1, 71) - 0.5) * w
        i = 0
        while x < N + w:
            ww = w * (0.75 + 0.5 * noise(row, i, 72))
            lift = 0.8 * (noise(row, i, 73) - 0.5) * (z > 3)
            out.append((y + lift, x + ww, ww, hgt * (0.7 + 0.6 * noise(row, i, 74))))
            x += ww * (1.6 + 0.9 * noise(row, i, 75))
            i += 1
        y += 1.0 + 0.16 * z
        row += 1
    return sorted(out)


_PUFFS = {}


def cloud_sea(f, L, P, art):
    """The cloud sea's heads, far to near, each over the ones behind: lilac in the shade at their feet, pink and peach
    on their heads with a bright rim on top, gold and cream down the sun's path; whole heads glow together."""
    H = L['H']
    sx = L['sun'][0]
    lt = light(P)
    bottom = int(max(p[1] for p in L['rim'])) + 1
    key = id(L)
    if key not in _PUFFS:
        own = {}
        for n, (foot, cx, hw, hgt) in enumerate(puffs(L)):
            for x in range(int(cx - hw), int(cx + hw) + 2):
                d = (x + 0.5 - cx) / hw
                if abs(d) >= 1 or not 0 <= x < N:
                    continue
                top = hgt * (1 - d * d) ** 0.55
                for y in range(int(math.floor(foot - top)), int(foot) + 1):
                    up = foot - y + 0.5
                    if H <= y <= bottom and 0 < up <= top + 0.35:
                        own[(x, y)] = (up / (top + 0.35), up > top - 0.65, cx, hw, (foot - H) / (bottom - H))
        _PUFFS[key] = own
    own = _PUFFS[key]
    for y in range(H, bottom + 1):
        for x in range(N):
            depth = (y - H) / max(1, bottom - H)
            frac, edge, hx, hw, near = own.get((x, y), (0.0, False, x + 0.5, 1.0, depth))
            cx = 0.7 * hx + 0.3 * (x + 0.5)                     # light by the head's centre more than the pixel's
            dx = cx - sx
            sunward = math.exp(-(dx / (9 + 18 * near)) ** 2) * (1 - 0.5 * near)   # the sun's broad gold on the tops
            s = 1.5 + 3.6 * frac ** 1.2 + (1.3 if edge else 0.0)  # lilac feet, pink heads, a bright rim on top
            haze = (1 - near) ** 2
            s = s * (1 - 0.6 * haze) + 5.4 * 0.6 * haze            # far off the heads flatten into a pale haze
            s += (1.0 + 1.8 * frac) * sunward
            dist = math.hypot(dx, (y - H) * 3.0)
            s += 1.3 * smoothstep((lt * 46 - dist + 4) / 12.0) * (0.3 + 0.7 * frac)
            s += 0.3 * math.cos(2 * math.pi * (P / POSES - x / 64.0 + 0.6 * depth)) * (1 - frac)
            s = min(10.0, s)
            if y == H:
                s = max(s, 7.6 + 2.0 * sunward + 0.6 * lt * sunward)   # the sea's far edge, bright against the sky
            f[(x, y)] = shade('hi_haleakala_cloud', round(s * 2) / 2)


# ---- the crater

def rim_top(L, x):
    return interp(L['rim'], x + 0.5)


def far_rim(f, L, P, art):
    """The crater's far wall: a low dark ridge against the cloud, its crest touched with light as the sun climbs."""
    lt = light(P)
    for x in range(N):
        top = rim_top(L, x)
        for y in range(int(math.ceil(top)), L['floor'] + 3):
            down = y - top
            s = 2.2 - 0.25 * down + 0.6 * (vnoise(x, y, 2.5, 41) - 0.5)
            g = vnoise(x * 0.6, y, 3.0, 42)                       # gullies down the wall
            s -= 0.7 * smoothstep((g - 0.55) / 0.2)
            if down < 1.0:
                s += 1.4 + 2.2 * lt                               # the crest catches the light
            f[(x, y)] = shade('hi_haleakala_cinder', round(max(0.0, s) * 2) / 2)


def floor(f, L, P, art):
    """The crater floor: broad swaths of red, ochre and charcoal cinder sweeping across it, still in the night's
    shade, a little lighter towards us."""
    for y in range(L['floor'], N):
        for x in range(N):
            if y < rim_top(L, x) + 2:
                continue
            z = (y - L['floor']) / (N - L['floor'])
            sw = math.sin(0.11 * x - 0.42 * y + 2.4 * vnoise(x * 0.4, y, 8.0, 43))
            s = 2.4 + 1.0 * z + 0.4 * (vnoise(x, y, 2.5, 44) - 0.5)
            ramp = 'hi_haleakala_cinder'
            if sw > 0.6:
                ramp, s = 'hi_haleakala_ochre', s + 0.5
            elif sw < -0.7:
                ramp, s = 'hi_haleakala_ash', s + 2.2
            f[(x, y)] = shade(ramp, round(s * 2) / 2)


def cones(f, L, P, art):
    """The cinder cones, far to near: smooth rounded cones, each with the dish of its crater on top and its long shadow
    falling towards us. The flank turned to the sun lights from maroon to glowing rust as the light reaches it, the
    farthest cone first."""
    sx = L['sun'][0]
    for cx, base, hw, ht, order in sorted(L['cones'], key=lambda c: c[1]):
        lit = late(P, 2.5 + 2.2 * order)
        for x in range(int(cx - hw * 0.8), int(cx + hw * 0.8) + 1):  # the shadow on the floor below it
            for y in (int(base) + 1, int(base) + 2):
                if 0 <= x < N and y < N and abs(x + 0.5 - cx) < hw * (0.75 - 0.2 * (y - base - 1)):
                    f[(x, y)] = mix(f[(x, y)], '#1A0E26', 0.45)
        for x in range(int(cx - hw - 1), int(cx + hw + 2)):
            u = (x + 0.5 - cx) / hw
            if abs(u) >= 1 or not 0 <= x < N:
                continue
            top = base - ht * (1 - abs(u) ** 2.2) ** 0.75
            for y in range(int(math.ceil(top - 0.3)), int(base) + 1):
                down = (y + 0.5 - top) / max(1.0, base - top)
                side = u * (1 if cx < sx else -1)                # + on the flank turned to the sun
                s = 2.6 + 0.9 * side - 0.5 * down
                s += lit * (1.4 + 3.0 * smoothstep((side + 0.6) / 1.4)) * (1 - 0.45 * down)
                if y + 0.5 - top < 1.0:
                    s += 0.6 + 1.0 * lit                          # the round shoulder catches the light first
                f[(x, y)] = shade('hi_haleakala_cinder', round(s * 2) / 2)
        cw = hw * 0.4                                             # the summit crater, a dark dish
        ty = int(math.ceil(base - ht - 0.3))
        for x in range(int(cx - cw), int(cx + cw) + 1):
            if 0 <= x < N and abs(x + 0.5 - cx) < cw:
                f[(x, ty + 1)] = shade('hi_haleakala_cinder', round((2.0 + 1.4 * lit) * 2) / 2)


def wisps(f, L, P, art):
    """Cloud spilling through the gap in the far rim and down into the crater, drifting slowly on."""
    if not L['wisp']:
        return
    g0, g1 = L['gap']
    t = P / POSES
    for x in range(g0 - 2, g1 + 3):
        top = rim_top(L, x)
        for y in range(int(top) - 1, int(top) + 5):
            d = y - top
            a = 0.75 * smoothstep((x - g0 + 2) / 4) * smoothstep((g1 + 2 - x) / 4) * (1 - smoothstep((d - 1) / 3.5))
            ph = pk.bump(t - x / 16.0 - 0.1 * d, 1.0)
            a *= 0.5 + 0.5 * ph
            if a > 0.05:
                f[(x, y)] = mix(f[(x, y)], '#E6A6B4', round(a * 4) / 4)


# ---- the near slope

def near_top(L, x):
    return interp(L['near'], x + 0.5)


def near_slope(f, L, P, art):
    """The rim we stand on: warm red cinder already in the sun, with a pale path across it."""
    lt = light(P)
    for x in range(N):
        top = near_top(L, x)
        for y in range(int(math.ceil(top)), N):
            down = y - top
            s = 5.6 - 0.18 * down + 0.5 * (vnoise(x, y, 3.0, 51) - 0.5) + 0.6 * lt
            if down < 1:
                s += 1.0 + 0.6 * lt
            ramp = 'hi_haleakala_cinder'
            if vnoise(x * 0.5, y, 4.0, 52) > 0.8 and not 16 <= x <= 46:
                ramp, s = 'hi_haleakala_ochre', s + 0.4
            p = interp(L['path'], x + 0.5)
            if abs(y - p) < 1.3:
                ramp, s = 'hi_haleakala_ochre', 6.4 + 0.6 * lt + (0.5 if y < p else 0)
            elif y == int(p) + 2:
                s -= 0.8                                          # the path's lower edge
            f[(x, y)] = shade(ramp, round(s * 2) / 2)
        # loose clinkers on the slope
        for i in range(3):
            y = int(top) + 3 + int(6 * noise(x, i, 53))
            if noise(x, i, 54) > 0.93 and y < N and abs(y - interp(L['path'], x)) > 2 and not 18 <= x <= 46:
                f[(x, y)] = shade('hi_haleakala_cinder', 2.2)


# ---- the silverswords

# silversword rosettes, drawn by hand as leaves: each leaf a list of (column, row) from the heart to its tip, the heart
# at (0, 0) on the ground row. The inner leaves rise straight, the outer ones curve out and droop at their tips, and the
# red ground shows between them.
ROSETTE = {
    'big': [[(0, -1), (0, -2), (0, -3), (0, -4), (0, -5), (0, -6), (0, -7), (0, -8)],
            [(-1, -1), (-1, -2), (-2, -3), (-2, -4), (-2, -5), (-3, -6), (-3, -7)],
            [(1, -1), (1, -2), (2, -3), (2, -4), (2, -5), (3, -6), (3, -7)],
            [(-2, -1), (-3, -2), (-4, -3), (-5, -4), (-6, -3)],
            [(2, -1), (3, -2), (4, -3), (5, -4), (6, -3)]],
    'mid': [[(0, -1), (0, -2), (0, -3), (0, -4), (0, -5), (0, -6)],
            [(-1, -1), (-1, -2), (-2, -3), (-2, -4), (-3, -5)],
            [(1, -1), (1, -2), (2, -3), (2, -4), (3, -5)],
            [(-2, -1), (-3, -2), (-4, -3), (-5, -2)],
            [(2, -1), (3, -2), (4, -3), (5, -2)]],
    'small': [[(0, -1), (0, -2), (0, -3), (0, -4)],
              [(-1, -1), (-2, -2), (-2, -3)],
              [(1, -1), (2, -2), (2, -3)],
              [(-2, -1), (-3, -1)],
              [(2, -1), (3, -1)]],
}


def rosette(f, sw, P, art):
    """A silversword rosette: narrow silver leaves fanning from a low heart, each one pixel wide, lit silver on the
    side towards the light with a blue-grey shaded side at its foot, the red ground between them. When the dawn
    reaches it, the light runs down each leaf from its tip, warm silver-pink."""
    lit = 0.25 + 0.6 * late(P, 0.0, 9.0)
    hx, hy = sw['x'], sw['base']
    leaves = ROSETTE[sw['size']]
    for leaf in leaves:
        n = len(leaf)
        out = -1 if leaf[-1][0] < 0 else 1
        for i, (dx, dy) in enumerate(leaf):
            t = (i + 1) / n                                         # 1 at the tip
            if t > 1 - lit:
                c = mix(shade('hi_haleakala_silver', 7.4 + 1.2 * t), '#F8C4BC', 0.4)
            else:
                c = shade('hi_haleakala_silver', round((4.8 + 1.6 * t) * 2) / 2)
            f[(hx + dx, hy + dy)] = c
            if i < 2 and dx != 0:                                   # the shaded side of the leaf's broad foot
                q = (hx + dx + out, hy + dy)
                if q not in [(hx + a, hy + b) for lf in leaves for a, b in lf]:
                    f[q] = shade('hi_haleakala_silver', 2.6)
    for dx in (-1, 0, 1):                                          # the heart, low and dark
        f[(hx + dx, hy)] = shade('hi_haleakala_silver', 2.2 if dx else 3.0)


def stalk(f, sw, P, art):
    """The flowering stalk: a tall spike, three pixels wide at its foot, two in the middle and one at the tip, leaning
    a little as it rises. Small wine-red flower heads stand out on alternate sides every two or three rows, so its
    outline is knobbly; a few silver bracts stand at its foot. Its sun side lights from the top down."""
    if not sw['stalk']:
        return
    cx, base, seed = sw['x'], sw['base'], sw['seed']
    bottom = base - 3
    top = bottom - sw['stalk']
    lit = late(P, 0.0, 9.0)
    heads, side, y = set(), 1, top + 2
    while y < bottom - 2:
        heads.add((y, side))
        side = -side
        y += 2 if (y - top) % 5 else 3
    for y in range(top, bottom + 1):
        u = (y - top) / (bottom - top)                             # 0 at the tip
        mid = cx + int(round(1.4 * (1 - u) ** 2))                  # leaning a little to the right as it rises
        cols = [mid] if u < 0.3 else [mid, mid + 1] if u < 0.65 else [mid - 1, mid, mid + 1]
        on = smoothstep(((0.15 + 0.85 * lit) - u) / 0.2)
        for x in cols:
            st = 3.6 + 1.2 * (x - mid) + 0.8 * (noise(x, y, seed + 61) - 0.5) + 0.6 * (1 - u) + on * 1.4
            f[(x, y)] = shade('hi_haleakala_bloom', round(st * 2) / 2)
        for (hy, sd) in heads:
            if hy == y:
                x = (cols[-1] + 1) if sd > 0 else (cols[0] - 1)
                f[(x, y)] = shade('hi_haleakala_bloom', round((5.2 + 1.6 * on) * 2) / 2)
        if y >= bottom - 2:                                        # silver bracts at its foot, turned up and out
            k = y - (bottom - 2)
            for x in (cols[0] - 1 - k, cols[-1] + 1 + k):
                f[(x, y)] = shade('hi_haleakala_silver', 5.6 - 0.6 * k)


# ---- the nēnē

# facing right; K black head and face, C buff cheek, N buff neck, n its dark furrows, B grey-brown body, D dark bars,
# W pale edges, P pale belly, T black tail, L legs, k bill
_HEAD = ["........KK..",
         "........CKk.",
         ".......nN...",
         "........nN..",
         "........nN.."]
_BODY = ["..TBBBBBBnN.",
         ".TBDBBDBBBN.",
         "WWBBDBBDBGG.",
         ".WGGPPPPGG.."]
GOOSE = {
    'stand': _HEAD + _BODY + ["....L...L..."],
    'step': _HEAD + _BODY + ["...L.....L.."],
    'call': ["...........k",
             ".........KK.",
             ".........CKk",
             "........nN..",
             "........nN..",
             "........nN.."] + _BODY + ["....L...L..."],
    'turn': [".....KK...",
             ".....CK...",
             "....nN....",
             ".....nN...",
             ".....nN...",
             "..TBBnNB..",
             ".TBDBBDBN.",
             "WWBBDBDGG.",
             ".WGPPPPG..",
             "....L.L..."],
}
GCOL = {'K': '#16121C', 'C': '#E8C48C', 'N': '#DCC294', 'n': '#7E6252', 'B': '#7A6A62', 'D': '#3E323A',
        'W': '#C4B09A', 'G': '#A89888', 'P': '#DCD0BE', 'T': '#1E1824', 'L': '#241C24', 'k': '#16121C'}


def goose_plan(P, who):
    """(column offset, facing right?, pose) for goose `who` (0 the front one) at pose P."""
    lag = 1 if who else 0                                          # the second follows a pose behind
    q = P - lag
    if q < 3:
        return 0, True, 'stand'
    if q < 9:                                                      # three steps right, one every two poses
        return (q - 3) // 2 + 1, True, 'step' if q % 2 == 1 else 'stand'
    if q < 17:
        if who == 0 and 11 <= P <= 15:
            return 3, True, 'call'
        return 3, True, 'stand'
    if q < 19:
        return 3, True, 'turn'
    if q < 25:                                                     # and back
        return 3 - ((q - 19) // 2 + 1), False, 'step' if q % 2 == 0 else 'stand'
    if q < 27:
        return 0, False, 'stand'
    if q < 29:
        return 0, False, 'turn'
    return 0, True, 'stand'


def geese(f, L, P):
    gx, gy = L['geese']
    for who, dx0 in ((1, 0), (0, 14)):
        dx, right, kind = goose_plan(P, who)
        rows = GOOSE[kind]
        if not right:
            rows = [r[::-1] for r in rows]
        x0 = gx + dx0 + dx + (1 if kind == 'turn' else 0)
        y0 = gy - len(rows) + 1
        pk.sprite(f, x0, y0, rows, GCOL)


# ---- composing

def frame(k, art):
    P = pose(k)
    L = ART if art else FACE
    f = {}
    sky(f, L, P, art)
    cloud_sea(f, L, P, art)
    far_rim(f, L, P, art)
    floor(f, L, P, art)
    wisps(f, L, P, art)
    cones(f, L, P, art)
    near_slope(f, L, P, art)
    for sw in L['swords']:
        stalk(f, sw, P, art)
        rosette(f, sw, P, art)
    geese(f, L, P)
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'dawn')


KEYS = [0, 9, 16, 21, 27, 33, 39, 45]


def moments():
    """Eight moments of each version, at 8x, and at 1x and 2x together."""
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        folder = os.path.join(pk.DESIGNS, SLUG)
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))


def face_sky():
    return [(y, shade('hi_haleakala_sky', round(interp(FACE['sky'], y) * 3) / 3)) for y in range(30)]


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
        ks = [int(a) for a in sys.argv[2:]] or KEYS[:4]
        sheet = Image.new('RGB', (len(ks) * 520 + len(ks) * 140, 520 * 2), (30, 30, 30))
        for col, k in enumerate(ks):
            for row, art in enumerate((True, False)):
                im = Image.new('RGB', (N, N))
                for p, c in frame(k, art).items():
                    im.putpixel(p, tuple(int(v) for v in pk.rgb(c)))
                sheet.paste(im.resize((512, 512), Image.NEAREST), (col * 520, row * 520))
                sheet.paste(im, (len(ks) * 520 + col * 140, row * 520))
                sheet.paste(im.resize((128, 128), Image.NEAREST), (len(ks) * 520 + col * 140, row * 520 + 80))
        sheet.save(os.path.join(pk.DESIGNS, SLUG, 'quick.png'))
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'dawn indigo': face_sky()},
                                 background={'gradient': [face_sky()[0][1], face_sky()[-1][1]]})
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
