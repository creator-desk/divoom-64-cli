"""dempster-highway: Dempster Highway, a design of the Yukon series.

The picture. Noon in late winter on the Dempster Highway, high in the Tombstone range of the Ogilvie Mountains, when
the sun barely clears the southern ridges and the whole day is a long pink twilight. A lone gravel road, packed pale
with snow, winds away from the viewer through rolling tundra valleys: it comes in at the lower left, sweeps right
across the foreground, bends back to the left through the middle distance, then turns right again and narrows to a
thread that climbs over a low snowy pass between the mountains. It is a gravel road, not a paved one: its two wheel
ruts show broken patches of brown-mauve gravel through the snow, plowed berms run lumpy along its edges, and nothing
is painted on it. Thin dark snow poles stand along its edges, each throwing a long blue shadow across the snow. The
tundra rolls in broad hummocks, lilac and pink on the slopes that face the low sun and blue in the hollows, with
soft patches of willow scrub and a few clumps of bare willow twigs poking through the near snow, and a few stunted
black spruce stand thin and ragged by the road. Beyond the valley rise the jagged dark granite peaks: their upper
faces toward the sun glow pink, snow lies in their gullies, a farther range fades into violet behind them, and a
thin violet haze lies along their feet. Over everything hangs a huge sky, deep blue overhead, paling through
violet to rose and peach where the sun hides low behind the range on the right; a few thin streaks of cloud catch
the pink on the art version. A small pickup truck in deep teal, with a snow-dusted roof and box, no badge, lettering
or plate, drives up the road with its headlights on.

Something alive. The truck drives the S of the road from the near distance to the far pass, its headlights' glow
sweeping across the snow ahead of it at every bend, and a faint plume of snow dust rising behind it and lingering
before it fades. Near the road three willow ptarmigan in winter white, small white birds with black tails, flush
up as it passes, fly a low loop over the tundra and settle again where they sat. The pink on the peaks deepens and
eases back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the quiet valley with the truck near on the road, its
headlights on. The truck drives off up the road (DRIVE), shrinking as it goes through fixed hand-drawn sprites at
four sizes (TRUCK), never scaled per pose and never rotated: a side view facing the way it drives, mirrored at each
bend. Its speed along the road on the panel eases with distance (DRIVE), and it is over the pass by frame 34. Its
plume lingers and fades. The ptarmigan flush as it passes (FLUSH), each on its own pose, and fly a low loop out
and back to where they sat (BIRDS), hand-drawn sprites with wings raised, gliding and lowered. The pink on the
peaks deepens while the truck climbs and eases back (GLOW). The road lies empty for a while, and over the last
poses the truck comes back into the picture from below its lower edge at the same pace, so the loop's last frame
leads into frame 0.

How it is drawn. The valley floor is a ground plane seen from a low eye: each pixel's place on the ground is found
by projecting back from the panel (`ground_at`), so the road's width, its ruts and berms, the poles, the tundra's
hummocks and the headlights' glow all foreshorten together. The road is a smooth curve on that plane (ROAD), and
every pixel is measured against it in 4x4 samples; far off it keeps a width of about two pixels so the thread
still reads up to the pass. The black spruce are hand-drawn (SPRUCE_ART). The peaks are ranks of jagged summits
(RANKS): each face is dark granite with snow in its gullies, and the low sun reaches down the faces turned toward
it from their summits; the change of the glow is a blend between two finished pictures of the range (the quiet
glow and the deep one), stepped on the beat. Every material is a ramp: the Yukon series' yk_ ramps and
warm_snow() from aurora_tent.py, and this design's yk_dempster_dusk (the sky low over the range), yk_dempster_glow (the pink on the peaks),
yk_dempster_granite (the dark peaks), yk_dempster_gravel (the ruts' gravel), yk_dempster_scrub (willow scrub),
yk_dempster_cab (the truck's teal) and yk_dempster_bird (the ptarmigan's white).

The face. The clock and the date sit on the still deep-blue sky in the series' cream and pale gold pair. Across
the middle the range stays below row 28, and the big peaks rise only in the side columns; the glow changes only
outside the clock's space, so nothing at x 10-54 above row 28 changes. The road, the truck and the birds are the
same on both versions; the art version raises the peaks across the middle and adds the clouds' pink streaks.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'dempster-highway'
FRAMES, SPEED = 48, 200
META = {"title": "Dempster Highway", "category": "nature",
        "description": "A lone truck drives a winding snowy gravel road through the Tombstone Mountains on the "
                       "Dempster Highway, under a pink noon twilight. #yukon #roadtrip #pixelart"}
TEXT = ('#FFF6E2', '#FFD596')

# ---- the Yukon series' light (aurora_tent.py): blue polar twilight, pink low sun on snow, the aurora's green

pk.register_ramps({
    'yk_twilight': pk.make_ramp(['#050A26', '#0A1540', '#14245E', '#26387E', '#4A4C96', '#86609E', '#D48AA4',
                                 '#FFC0A6']),
    'yk_snow': pk.make_ramp(['#0E1648', '#1E2C72', '#3A50A0', '#6E80C6', '#A8AADC', '#DCC6E4', '#FFE6E8',
                             '#FFF8F4']),
    'yk_aurora': pk.make_ramp(['#071C34', '#0A3448', '#0E5A5A', '#16886A', '#2EB878', '#7CE89A', '#D8FFD0']),
    'yk_pink_sun': pk.make_ramp(['#3E2058', '#7A3A78', '#C0608E', '#F090A4', '#FFC4BC', '#FFEEDC']),
    'yk_spruce': pk.make_ramp(['#03070F', '#06101C', '#0A1A28', '#102634', '#1A3644', '#2C4E5A']),
    'yk_window': pk.make_ramp(['#3A1430', '#7A2836', '#BC4E34', '#E8823A', '#FFB452', '#FFDC8C', '#FFF6D4']),
    'yk_ice': pk.make_ramp(['#08183C', '#0E2E5C', '#1A507E', '#3A82A4', '#7EBCC8', '#D4F2EE']),
    'yk_rock': pk.make_ramp(['#060A22', '#0C1434', '#162048', '#222E5C', '#344274', '#4C5A8C']),
    'yk_wood': pk.make_ramp(['#140C1C', '#2E1A26', '#52302E', '#7E4E3C', '#AC7654', '#DCA87C']),
    'yk_smoke': pk.make_ramp(['#262C5C', '#464E84', '#7278AA', '#A4A6CA', '#D4D2E6', '#F2EEF4']),
})

# ---- this picture's materials

pk.register_ramps({
    # the sky low over the range: violet, rose, peach where the sun hides behind the ridges
    'yk_dempster_dusk': pk.make_ramp(['#3E4492', '#6A54A0', '#A2669E', '#D8839E', '#F6A8A0', '#FFCCA4',
                                      '#FFE4B2']),
    # the low sun on the peaks' upper faces: shaded lilac through rose to a pale peach at the lit summits
    'yk_dempster_glow': pk.make_ramp(['#3C3A84', '#663F92', '#9A4A92', '#CC5C90', '#EE7C92', '#FF9E9C',
                                      '#FFC4AA', '#FFE2C4']),
    # the Tombstone granite in the blue noon twilight: near-black blue-violet to a slate lilac
    'yk_dempster_granite': pk.make_ramp(['#080A22', '#121535', '#1C1E46', '#282A58', '#373668', '#4A4478',
                                         '#625A8C']),
    # gravel showing through the packed snow in the ruts: mauve-brown
    'yk_dempster_gravel': pk.make_ramp(['#221A30', '#3E2E44', '#5C4654', '#7C6066', '#A08484', '#C8B0AC',
                                        '#EAD8D0']),
    # willow and dwarf-birch scrub poking through the snow: plum-brown
    'yk_dempster_scrub': pk.make_ramp(['#120C22', '#22162E', '#36223C', '#4C3048', '#664256', '#82586A']),
    # the truck's paint: a deep teal of our own
    'yk_dempster_cab': pk.make_ramp(['#04121A', '#08222C', '#0E3640', '#164E58', '#22686E', '#348686',
                                     '#58AAA2']),
    # the ptarmigan's winter white: lilac shade to a pink-cream where the low light rims it
    'yk_dempster_bird': pk.make_ramp(['#5A5E9E', '#8486BE', '#B0B0DA', '#D8D4EE', '#F4EEF8', '#FFF8F6']),
})


def ramp(name, step):
    return pk.shade(name, step)


def vnoise(x, y, scale=4.0, seed=0):
    if isinstance(scale, tuple):
        return pk.vnoise(x / scale[0], y / scale[1], 1.0, seed)
    return pk.vnoise(x, y, scale, seed)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def warm_snow(level):
    """Snow in warm light (aurora_tent.py), from lilac through the low sun's rose to a pale amber: never olive."""
    if level < 0.5:
        return mix(ramp('yk_snow', 5.0), ramp('yk_pink_sun', 3.8), level * 2)
    return mix(ramp('yk_pink_sun', 3.8), ramp('yk_window', 5.6), (level - 0.5) * 2)


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around it."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 4.0)


# ---- the story, by pose

GLOW_RISE, GLOW_FALL = (4, 11), (18, 26)      # the pink on the peaks deepens, holds, and eases back
FLUSH = 3                                      # the pose on which the ptarmigan flush as the truck nears them


def env(p, rise, fall):
    return pk.hold(p, BEATS, rise, fall)


# ---- the ground plane, seen from a low eye

HORIZON = 29.5        # the row where the flat valley floor would meet the sky (hidden behind the range)
EYE = 30.0            # pixels a ground unit at depth 1 spans, down and across
CX = 32.0


def to_screen(X, Z):
    return CX + EYE * X / Z, HORIZON + EYE / Z


def ground_at(x, y):
    """The ground's (X, Z) under the panel point (x, y): x, y may be arrays (pixel centres at +0.5)."""
    Z = EYE / np.maximum(1e-3, y - HORIZON)
    X = (x - CX) * Z / EYE
    return X, Z


def foot(x):
    """The valley's far edge, where the tundra meets the mountains' feet: about row 34, rising to a broad low
    snowy pass at x 36-46 where the road goes over."""
    pass_ = math.exp(-((x - 41.0) / 8.0) ** 2)
    return 34.6 - 4.0 * pass_ + 0.8 * (vnoise(x, 3, 5.0, 71) - 0.5) * (1 - pass_)


# The road's centre line on the ground, (X, Z), near to far: in at the lower left, a sweep to the right across the
# foreground, a bend back to the left through the middle distance, and a turn to the right up to the pass.
ROAD_SCREEN = [(-18, 77.0), (-6, 69.5), (3, 64.5), (14, 59.6), (27, 55.4), (40, 51.6), (47.5, 48.4), (48.5, 45.6),
               (42, 43.2), (31, 41.4), (21, 39.6), (16.5, 37.8), (19, 36.4), (25, 35.4), (31, 34.4), (36, 33.2),
               (40, 32.0), (42.5, 31.0)]
ROAD_WIDTH = 0.34     # ground units


def _spline(pts, per=40):
    """A Catmull-Rom curve through pts, `per` samples a span."""
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = (np.array(P[j], float) for j in (i - 1, i, i + 1, i + 2))
        for s in range(per):
            t = s / per
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(P[-2], float))
    return np.array(out)


def _road_line():
    world = []
    for x, y in ROAD_SCREEN:
        Z = EYE / (y - HORIZON)
        world.append(((x - CX) * Z / EYE, Z))
    # spline in (X, log Z) so the far spans are not stretched
    pts = [(X, math.log(Z)) for X, Z in world]
    sp = _spline(pts, 60)
    line_ = np.stack([sp[:, 0], np.exp(sp[:, 1])], axis=1)
    seg = np.hypot(*np.diff(line_, axis=0).T)
    arc = np.concatenate([[0.0], np.cumsum(seg)])
    return line_, arc


ROAD, ROAD_ARC = _road_line()


def road_point(a):
    """The road's centre (X, Z) and its heading (dX, dZ) at arc length a."""
    a = float(np.clip(a, 0, ROAD_ARC[-1]))
    i = int(np.clip(np.searchsorted(ROAD_ARC, a) - 1, 0, len(ROAD) - 2))
    t = (a - ROAD_ARC[i]) / max(1e-9, ROAD_ARC[i + 1] - ROAD_ARC[i])
    p = ROAD[i] + (ROAD[i + 1] - ROAD[i]) * t
    d = ROAD[i + 1] - ROAD[i]
    return p, d / max(1e-9, np.hypot(*d))


_ROADMAP = {}


def road_map():
    """Each pixel's road measures from 4x4 samples: coverage (0..1), the mean signed offset across the road in half
    widths (u), the arc length along it (a), and the depth (Z)."""
    if _ROADMAP:
        return _ROADMAP
    S = 4
    ys, xs = np.mgrid[0:N * S, 0:N * S]
    sx, sy = (xs + 0.5) / S, (ys + 0.5) / S
    cov = np.zeros((N, N))
    usum = np.zeros((N, N))
    asum = np.zeros((N, N))
    zsum = np.zeros((N, N))
    valid = sy > HORIZON + 0.3
    X, Z = ground_at(sx, sy)
    flat_x, flat_z = X[valid], Z[valid]
    best = np.full(flat_x.shape, np.inf)
    bu = np.zeros(flat_x.shape)
    ba = np.zeros(flat_x.shape)
    for i in range(0, len(ROAD) - 1):
        p, q = ROAD[i], ROAD[i + 1]
        d = q - p
        L2 = max(1e-12, d @ d)
        t = np.clip(((flat_x - p[0]) * d[0] + (flat_z - p[1]) * d[1]) / L2, 0, 1)
        cx_, cz_ = p[0] + d[0] * t, p[1] + d[1] * t
        dist = np.hypot(flat_x - cx_, flat_z - cz_)
        better = dist < best
        if better.any():
            cross = d[0] * (flat_z - p[1]) - d[1] * (flat_x - p[0])
            best = np.where(better, dist, best)
            bu = np.where(better, np.sign(cross) * dist, bu)
            ba = np.where(better, ROAD_ARC[i] + t * math.sqrt(L2), ba)
    full_u = np.full(X.shape, 99.0)
    full_a = np.zeros(X.shape)
    # far off the road keeps at least about 1.6 px of width, so the thin ribbon still reads to the pass
    lim = np.maximum(1.0, 1.05 / ((ROAD_WIDTH / 2) * EYE / flat_z))
    full_u[valid] = bu / (ROAD_WIDTH / 2) / lim
    full_a[valid] = ba
    inside = (np.abs(full_u) <= 1.0)
    for py in range(N):
        for px_ in range(N):
            blk = inside[py * S:(py + 1) * S, px_ * S:(px_ + 1) * S]
            if not blk.any():
                continue
            fy = py + 0.5
            if fy < foot(px_ + 0.5) - 0.2:
                continue
            c = blk.mean()
            zf = smoothstep((ground_at(px_ + 0.5, py + 0.5)[1] - 2.5) / 2.0)
            cov[py, px_] = min(1.0, c ** (1 - 0.35 * zf))
            usum[py, px_] = full_u[py * S:(py + 1) * S, px_ * S:(px_ + 1) * S][blk].mean()
            asum[py, px_] = full_a[py * S:(py + 1) * S, px_ * S:(px_ + 1) * S][blk].mean()
            zsum[py, px_] = ground_at(px_ + 0.5, py + 0.5)[1]
    _ROADMAP.update(cov=cov, u=usum, a=asum, z=zsum)
    return _ROADMAP


# ---- sky

def sky_stops(art):
    """Top to bottom: deep blue overhead, blue and violet, then rose and peach low behind the range. The art version,
    with no clock to read, turns violet higher up."""
    if art:
        return [(0, ramp('yk_twilight', 2.3)), (8, ramp('yk_twilight', 3.0)), (16, ramp('yk_twilight', 3.9)),
                (22, ramp('yk_dempster_dusk', 0.6)), (27, ramp('yk_dempster_dusk', 2.0)),
                (31, ramp('yk_dempster_dusk', 3.6)), (35, ramp('yk_dempster_dusk', 5.0)),
                (40, ramp('yk_dempster_dusk', 6.5)), (63, ramp('yk_dempster_dusk', 7.0))]
    return [(0, ramp('yk_twilight', 2.1)), (10, ramp('yk_twilight', 2.9)), (20, ramp('yk_twilight', 3.7)),
            (25, ramp('yk_twilight', 4.2)), (28, ramp('yk_dempster_dusk', 1.2)), (31, ramp('yk_dempster_dusk', 3.2)),
            (34, ramp('yk_dempster_dusk', 5.0)), (40, ramp('yk_dempster_dusk', 6.5)),
            (63, ramp('yk_dempster_dusk', 7.0))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# thin streaks of high cloud catching the pink, on the art version: (centre x, row, half length, strength)
STREAKS = [(18, 9.4, 15, 0.55), (44, 13.2, 19, 0.6), (8, 17.8, 10, 0.4), (36, 20.6, 13, 0.45), (57, 22.5, 9, 0.4)]


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    # the sun is down behind the ridges off the right edge: its rose and peach linger low on that side, no disc
    for y in range(18, 40):
        for x in range(N):
            g = math.exp(-((x - 70) / 26.0) ** 2 - ((y - 33) / 6.5) ** 2)
            if not art and y < 28 and 10 <= x <= 54:
                g *= smoothstep((y - 23) / 5.0)
            put(im, x, y, ramp('yk_dempster_dusk', 6.4), 0.75 * g)
    if art:
        for cx, cy, half, s in STREAKS:
            for x in range(int(cx - half - 2), int(cx + half + 3)):
                u = (x + 0.5 - cx) / half
                if abs(u) >= 1:
                    continue
                wob = 0.5 * math.sin(u * 2.2 + cx) + 0.35 * (vnoise(x, cy, 3.0, 5) - 0.5)
                yc = cy + wob + 0.6 * u
                a = s * (1 - u * u) ** 1.4 * (0.6 + 0.6 * vnoise(x, cy, 2.5, 9))
                for y in range(int(yc) - 1, int(yc) + 2):
                    w = max(0.0, 1 - abs(y + 0.5 - yc) / 0.9)
                    tone = ramp('yk_dempster_glow', 4.0 + 1.6 * (x / N))
                    put(im, x, y, tone, a * w)


# ---- the range: jagged dark granite, its sunward (right) faces lit pink near the summits

# Each rank: its peaks (summit column, summit row, left slope, right slope, rows the sun reaches down), the row
# where it ends, how much of the evening air lies over it, and a seed. Back to front.
RANKS = {
    True: [
        dict(peaks=[(4, 22, 0.7, 0.8, 6), (17, 19.5, 0.9, 0.7, 7), (33, 23, 0.8, 0.8, 5), (52, 18, 0.7, 0.9, 7),
                    (64, 21, 0.8, 0.8, 6)],
             base=38, haze=0.45, seed=11, tone=0.6),
        dict(peaks=[(9, 17, 1.25, 0.9, 10), (24, 11, 1.35, 1.0, 12), (31, 18.5, 1.1, 1.4, 6),
                    (50, 14, 1.0, 1.25, 11), (61, 22, 1.2, 1.0, 6)],
             base=38, haze=0.08, seed=23, tone=0.0),
        dict(peaks=[(2, 27.5, 0.6, 0.7, 3), (15, 29.0, 0.55, 0.65, 3), (29, 30.3, 0.6, 0.6, 2),
                    (56, 28.2, 0.6, 0.6, 3)],
             base=38, haze=0.0, seed=37, tone=-0.3, low=True),
    ],
    False: [
        dict(peaks=[(1, 18, 0.7, 1.9, 7), (17, 29.2, 0.6, 0.7, 4), (31, 28.6, 0.7, 0.6, 4), (51, 29.0, 0.6, 0.7, 4),
                    (64, 17, 1.9, 0.8, 7)],
             base=38, haze=0.45, seed=11, tone=0.6),
        dict(peaks=[(4, 10, 1.1, 2.5, 12), (24, 29.6, 0.6, 0.65, 4), (34, 30.4, 0.7, 0.6, 3),
                    (50, 30.0, 0.65, 0.6, 3), (60, 12, 2.4, 1.0, 11)],
             base=38, haze=0.08, seed=23, tone=0.0),
        dict(peaks=[(2, 27.5, 0.6, 0.7, 3), (15, 31.0, 0.55, 0.65, 2), (29, 31.6, 0.6, 0.6, 2),
                    (56, 30.8, 0.6, 0.6, 2)],
             base=38, haze=0.0, seed=37, tone=-0.3, low=True),
    ],
}


def rank_layer(rank, art):
    """One rank of peaks: {(x, y): (colour at the quiet glow, colour at the deep glow, coverage)}. Each peak has a
    shaded face (left) and a sunward one (right), parted by a ridge that wanders down from the summit; buttresses of
    dark granite fan down each face with snowy gullies between them; the sun reaches only the upper sunward faces."""
    out = {}
    P, base, haze, seed, low, tone = (rank['peaks'], rank['base'], rank['haze'], rank['seed'],
                                      rank.get('low', False), rank['tone'])

    def top(pk_, x):
        sx, sy, sl, sr, _ = pk_
        s = sl if x < sx else sr
        d = abs(x - sx)
        jag = 2.2 * (vnoise(x, sx, 1.7, seed) - 0.45) * min(1.0, d / 1.5)
        notch = 1.4 * max(0.0, vnoise(x, sx, 4.0, seed + 1) - 0.55) * min(1.0, d / 3.0)
        return sy + d * s + jag + notch
    for x in range(N):
        own = min(P, key=lambda q: top(q, x))
        sx, sy, sl, sr, reach = own
        t0 = top(own, x)
        y0 = max(0, int(math.floor(t0)))
        for y in range(y0, base + 1):
            cov = min(1.0, y + 1 - t0)
            down = max(0.0, y + 0.5 - sy)
            ridge = sx + (vnoise(down, sx, 3.0, seed + 3) - 0.5) * min(3.0, 0.45 * down)
            lit = x + 0.5 >= ridge
            half = max(1.0, down / (sr if lit else sl))
            u = min(1.0, abs(x + 0.5 - ridge) / half)
            f = u * 2.1 + 1.0 * vnoise(down * 0.3, u * 2 + (0 if lit else 9), 1.2, seed + 5)
            part = f - math.floor(f)
            buttress = smoothstep(part / 0.45) * (1 - smoothstep((part - 0.75) / 0.25))
            mass = vnoise(x * 0.8 + (0.5 if lit else -0.5) * y, y * 0.45, 2.6, seed + 9)
            snow = (buttress < 0.32 and mass < 0.7) or (mass < 0.16 and down > 4)
            if low:
                snow = True
            edge = vnoise(x, y, 2.0, seed + 13)
            pair = []
            for deep in (0.0, 1.0):
                r = reach + 2.5 * deep + 2.0 * (edge - 0.5)
                sun = 0.0 if (low or not lit) else max(0.0, 1 - down / max(1.0, r)) ** 0.9
                if snow:
                    c = ramp('yk_snow', 2.5 + 0.9 * buttress + 0.6 * tone + (0.7 if lit else 0.0))
                    c = mix(c, ramp('yk_dempster_glow', 4.2 + 2.4 * sun + 0.6 * deep), smoothstep(sun * 2.2))
                else:
                    c = ramp('yk_dempster_granite', 1.6 + 1.6 * buttress + tone + (0.9 if lit else 0.0))
                    c = mix(c, ramp('yk_dempster_glow', 2.4 + 1.8 * sun + 0.7 * deep), 0.8 * smoothstep(sun * 2.0))
                if y == y0 and lit and not low:
                    c = mix(c, ramp('yk_dempster_glow', 4.2 + 1.5 * sun + deep * sun), 0.45)
                fade = smoothstep((y - (base - 9)) / 9.0)        # the range's foot fades into the valley's blue
                c = mix(c, ramp('yk_snow', 2.0), 0.5 * fade)
                c = mix(c, sky_colour(art, min(y, 34)), haze)
                pair.append(c)
            out[(x, y)] = (pair[0], pair[1], cov)
    return out


_RANGE = {}


def far_range(art):
    """Sky and range as two images (quiet glow, deep glow) and the weight of the change per pixel."""
    if art in _RANGE:
        return _RANGE[art]
    lo = np.zeros((N, N, 3))
    sky(lo, art)
    hi = lo.copy()
    for rank in RANKS[art]:
        for (x, y), (c0, c1, cov) in rank_layer(rank, art).items():
            lo[y, x] += (arr(c0) - lo[y, x]) * cov
            hi[y, x] += (arr(c1) - hi[y, x]) * cov
    # a thin violet haze lies along the range's feet, over the valley's far edge
    for y in range(24, 38):
        a = 0.5 * math.exp(-((y - 33.5) / 3.2) ** 2)
        for x in range(N):
            hz = mix(ramp('yk_dempster_dusk', 2.6), ramp('yk_snow', 4.8), 0.5)
            for im_ in (lo, hi):
                put(im_, x, y, hz, a * (0.8 + 0.4 * vnoise(x, y, 7.0, 77)))
    w = np.ones((N, N))
    if not art:
        for y in range(N):
            for x in range(N):
                w[y, x] = 1 - calm_zone(x, y)
    _RANGE[art] = (lo, hi, w)
    return _RANGE[art]


# ---- the valley floor: rolling tundra

def tundra_colour(x, y):
    """Rolling snowy tundra at the pixel (x, y): broad hummocks lit pink-lilac on the slopes toward the sun (right)
    and blue in the hollows, bluer and deeper toward the viewer, paler and hazier toward the range."""
    X, Z = ground_at(x + 0.5, y + 0.5)
    X, Z = float(X), float(Z)

    near = smoothstep((y - 42) / 20.0)

    def height(X_):
        return vnoise(X_ * 2.2, Z * 1.6, 1.0, 61) + 0.35 * (1 - near) * vnoise(X_ * 4.4, Z * 3.2, 1.0, 62)
    h = height(X)
    slope = (height(X + 0.05) - h) / 0.05       # rising to the right: facing away from the sun
    lit = max(-1.0, min(1.0, -slope * (0.3 - 0.24 * near)))
    soft = vnoise(x, y, 9.0, 66) - 0.5           # near: broad soft swells in screen space, not stretched bands
    s = 4.3 + 0.8 * lit - 0.8 * near + 0.4 * (h - 0.65) * (1 - near) + 0.5 * soft * near
    c = ramp('yk_snow', s)
    if lit > 0.15:
        c = mix(c, ramp('yk_pink_sun', 3.2), 0.4 * smoothstep((lit - 0.15) / 0.6) * (1 - 0.5 * near))
    far = smoothstep((41 - y) / 6.0)
    c = mix(c, ramp('yk_snow', 3.3), 0.55 * far)
    return c, h, lit


def scrub_amount(x, y):
    """Willow scrub poking through the snow, in patches that thin out toward the range."""
    X, Z = ground_at(x + 0.5, y + 0.5)
    v = vnoise(float(X) * 4.0, float(Z) * 3.0, 1.0, 83)
    w = vnoise(float(X) * 10.0, float(Z) * 8.0, 1.0, 84)
    return smoothstep((v - 0.66) / 0.1) * (0.5 + 0.5 * smoothstep((w - 0.3) / 0.4))


def ground(im, art):
    rm = road_map()
    for y in range(28, N):
        for x in range(N):
            f = foot(x + 0.5)
            if y + 1 <= f:
                continue
            cov = min(1.0, y + 1 - f)
            c, h, lit = tundra_colour(x, y)
            # the pass: a broad snow saddle catching the light
            pass_ = math.exp(-((x + 0.5 - 41.5) / 5.5) ** 2) * smoothstep((36 - y) / 4.0)
            c = mix(c, ramp('yk_snow', 5.2), 0.5 * pass_)
            if y == int(f) and pass_ < 0.3:
                c = mix(c, ramp('yk_snow', 5.4), 0.5)          # a soft lit rim where the valley meets the feet
            sc = scrub_amount(x, y) * smoothstep((y - 36) / 6.0) * (1 - rm['cov'][y, x])
            if sc > 0.05:
                c = mix(c, ramp('yk_dempster_scrub', 2.6 + 1.4 * lit + 1.0 * h), min(0.4, 0.5 * sc))
            put(im, x, y, c, cov)


def road(im, art):
    """The gravel road under packed snow: pale and pinkish in the open light, two broken ruts where gravel shows
    through, lumpy plowed berms along its edges with a blue shadow on the side away from the sun."""
    rm = road_map()
    cov, U, A, Zm = rm['cov'], rm['u'], rm['a'], rm['z']
    for y in range(N):
        for x in range(N):
            c0 = cov[y, x]
            if c0 <= 0.02:
                continue
            u, a, Z = U[y, x], A[y, x], Zm[y, x]
            near = smoothstep((2.6 - Z) / 1.6)
            far = smoothstep((Z - 3.0) / 4.0)
            s = 6.15 + 0.2 * (vnoise(a * 6.0, u * 2.0, 1.0, 91) - 0.5) - 0.25 * near + 0.5 * far
            c = ramp('yk_snow', s)
            c = mix(c, ramp('yk_pink_sun', 4.2), 0.18 * (1 - near))
            # the two wheel ruts: long soft strips where gravel shows through the snow, broken now and then
            for rc, sd in ((-0.42, 93), (0.42, 97)):
                d = abs(u - rc)
                wid = 0.16 + 0.1 * near
                r = 1 - smoothstep((d - wid) / 0.16)
                run = smoothstep((vnoise(a * 4.0, 0.5, 1.0, sd) - 0.25) / 0.35)
                k = r * run * (0.18 + 0.32 * near) * smoothstep((4.0 - Z) / 2.0)
                if k > 0.02:
                    c = mix(c, ramp('yk_dempster_gravel', 4.0 + 0.8 * (1 - near)), k)
            # the berms: lumpy snow banks along the edges
            berm = smoothstep((abs(u) - 0.72) / 0.22)
            lump = vnoise(a * 14.0, 1 if u > 0 else 7, 1.0, 95)
            if berm > 0:
                c = mix(c, ramp('yk_snow', 6.3 + 0.6 * (lump - 0.5)), berm * (0.4 + 0.5 * lump) * (0.4 + 0.6 * near))
            put(im, x, y, c, c0)
    # far off, a faint blue line under the road's near edge keeps the thin ribbon apart from the snow
    for y in range(31, 42):
        for x in range(N):
            if cov[y, x] < 0.25 and cov[y - 1, x] > 0.5 and Zm[y - 1, x] > 3.0 and y > foot(x + 0.5) + 1:
                put(im, x, y, ramp('yk_snow', 2.8), 0.35)
    # the berms' shadow: a broken blue line just outside the edge on the side away from the sun (left of the road)
    for y in range(N):
        for x in range(1, N):
            if cov[y, x] > 0.6 and cov[y, x - 1] < 0.3 and y > foot(x) + 1:
                lump = vnoise(A[y, x] * 14.0, 3, 1.0, 96)
                Z = Zm[y, x]
                if lump > 0.3 and Z < 4.5:
                    put(im, x - 1, y, ramp('yk_snow', 2.6), 0.45 * smoothstep((4.5 - Z) / 2.0))


# ---- willow twigs poking through the near snow: two uneven strokes leaning the same way, never a fan or a V

TWIGS = [(29, 63, [(0, 3, 1), (2, 2, 1)]), (36, 62, [(0, 2, 0), (1, 3, 1)]),
         (44, 63, [(0, 3, -1), (-2, 2, -1)]), (9, 64, [(0, 2, 1), (-1, 3, 0)]),
         (47, 58, [(0, 2, 1), (2, 1, 0)])]


def twigs(im):
    for bx, by, strokes in TWIGS:
        put(im, bx - 1, by - 1, ramp('yk_snow', 2.6), 0.35)
        put(im, bx, by - 1, ramp('yk_snow', 2.6), 0.35)
        for dx, h, lean in strokes:
            for j in range(h):
                x = bx + dx + (lean if j == h - 1 else 0)
                put(im, x, by - 1 - j, ramp('yk_dempster_scrub', 2.4 + 0.5 * j), 0.9 - 0.15 * j)


# ---- snow poles and their long shadows

def poles():
    """Snow poles along the road's edges, every so far along it, on alternating sides where the road is near, and
    only on the outer side where it is far. Returns [(x, foot row, height in px, Z)]."""
    out = []
    a = 0.25
    side = 1
    while a < ROAD_ARC[-1] - 0.4:
        p, d = road_point(a)
        Z = p[1]
        if Z > 9:
            break
        nx, nz = d[1], -d[0]
        off = ROAD_WIDTH * 0.5 + 0.06
        X, Zp = p[0] + side * nx * off, p[1] + side * nz * off
        sx, sy = to_screen(X, Zp)
        h = 0.17 * EYE / Zp
        if sy > foot(sx) + 0.5 and h >= 1.0:
            out.append((sx, sy, h, Zp))
        a += 0.55 * max(1.0, Z ** 0.85)
        side = -side
    return out


POLES = poles()
SHADOW = (-2.1, 0.32)       # a pole's shadow per pixel of its height: long and low, away from the sun


def pole_shadows(im):
    for sx, sy, h, Z in POLES:
        L = h * math.hypot(*SHADOW)
        steps = int(L * 3) + 1
        for i in range(1, steps):
            t = i / steps
            x, y = sx + SHADOW[0] * h * t, sy + SHADOW[1] * h * t
            put(im, int(math.floor(x)), int(math.floor(y)), ramp('yk_snow', 2.0), 0.5 * (1 - 0.6 * t))


def draw_poles(im):
    for sx, sy, h, Z in POLES:
        x = int(math.floor(sx))
        top = sy - h
        for y in range(int(math.floor(top)), int(math.floor(sy))):
            a = min(1.0, y + 1 - top)
            put(im, x, y, ramp('yk_dempster_gravel', 1.2), a * (0.95 if Z < 4 else 0.7))
        # a small reflector near the top catches the sky, a little lighter than the pole
        if h >= 3:
            put(im, x, int(math.floor(top)) + 1, ramp('yk_smoke', 2.6), 0.6)


# ---- stunted black spruce

SPRUCE = [  # (x, foot row, height, seed)
    (59.5, 64, 15, 2), (54.5, 64, 8, 4), (3.5, 51, 11, 4), (8.5, 48, 6, 5), (57.5, 45.5, 6, 6),
    (10.5, 39.8, 3, 8), (52.5, 39.6, 4, 10), (63.5, 49, 8, 3),
]


# hand-drawn black spruce by height: d needles, l needles lit from the right, s snow caught on a tuft. Tufts stick out
# to one side or the other, never both on one row, around a thin crooked spire with a small club at its top.
SPRUCE_ART = {
    15: ['...d...',
         '..dd...',
         '..ddd..',
         '...d...',
         '...dd..',
         '..ddl..',
         '...dl..',
         '..sddl.',
         '...ddl.',
         '.sddl..',
         '...dddl',
         '..dddl.',
         '.sddddl',
         '..dddl.',
         '...d...'],
    11: ['..d...',
         '.dd...',
         '..dd..',
         '..d...',
         '..ddl.',
         '.sdl..',
         '..ddl.',
         '.sddl.',
         '..dddl',
         '.dddl.',
         '...d..'],
    8: ['..d..',
        '.dd..',
        '..d..',
        '..dl.',
        '.sdl.',
        '..ddl',
        '.ddl.',
        '..d..'],
    6: ['.d.',
        '.d.',
        '.dd',
        'dd.',
        '.dl',
        'ddl'],
    4: ['.d',
        '.d',
        'dd',
        'dl'],
    3: ['.d',
        'dd',
        'dd'],
}


def spruce(im, cx, foot_y, height, seed):
    """A stunted black spruce from SPRUCE_ART, mirrored for some, with a blue shadow on the snow at its foot, away
    from the sun."""
    rows = SPRUCE_ART[height]
    if seed % 2:
        rows = [r[::-1] for r in rows]
    fy = int(foot_y)
    for i in range(1, int(0.6 * height) + 2):
        put(im, int(cx) - i, fy - 1 + (i > 2), ramp('yk_snow', 2.2), 0.4 * (1 - i / (0.65 * height + 3)))
    w = len(rows[0])
    x0 = int(cx) - w // 2
    y0 = fy - len(rows)
    leg = {'d': ramp('yk_spruce', 1.2), 'l': ramp('yk_spruce', 3.2), 's': ramp('yk_snow', 5.2)}
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in leg:
                c = leg[ch]
                if ch == 'l' and seed % 2:
                    c = leg['d']            # mirrored: the lit side is now away from the sun
                put(im, x0 + i, y0 + j, c)


# ---- the truck: fixed hand-drawn sprites at four sizes, facing right; mirrored to face left

#  S snow on roof and box, B body, b body shade, L lit body edge, W window glass, H headlight, T tail light,
#  K tyre, k hub, D bumper and underside
TRUCK = {
    'L': [
        '......SSSS......',
        '.....BWWWWb.....',
        '.....BWWWWWb....',
        'SSSS.BWWWWWWbLL.',
        'LLLLLBBBBBBBBBLL',
        'TBBBbBBBBBBBBBBH',
        'bbbbbbbbbbbbbbbD',
        'DbKKKbDDDDbKKKbD',
        '..KkK......KkK..',
        '...K........K...',
    ],
    'M': [
        '....SS...',
        '...BWWb..',
        'SS.BWWWL.',
        'LLLBBBBBL',
        'TBBBBBBBH',
        '.KK...KK.',
    ],
    'S': [
        '...S..',
        'SS.BW.',
        'TBBBBH',
        '.K..K.',
    ],
    'X': [
        '.SB.',
        'TBBH',
    ],
}


def truck_legend():
    return {'S': ramp('yk_snow', 6.4), 'B': ramp('yk_dempster_cab', 4.0), 'b': ramp('yk_dempster_cab', 2.4),
            'L': ramp('yk_dempster_cab', 6.0), 'W': ramp('yk_twilight', 3.4), 'H': ramp('yk_window', 6.2),
            'T': '#E0484C', 'K': ramp('yk_dempster_granite', 0.5), 'k': ramp('yk_dempster_granite', 3.6),
            'D': ramp('yk_dempster_granite', 1.4)}


def sprite_rows(size, facing):
    """A size's sprite facing the way the truck drives: mirrored, never rotated."""
    rows = TRUCK[size]
    return rows if facing > 0 else [r[::-1] for r in rows]


# ---- the drive, measured in pixels along the road as the panel shows it

def _screen_arc():
    pts = np.array([to_screen(X, Z) for X, Z in ROAD])
    return np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])


ROAD_PX = _screen_arc()


def a_of_px(s):
    """The arc length on the ground at s pixels along the road on the panel."""
    return float(np.interp(s, ROAD_PX, ROAD_ARC))


def px_at_row(y):
    """Pixels along the road where its centre first rises past panel row y."""
    for i, (X, Z) in enumerate(ROAD):
        if to_screen(X, Z)[1] <= y:
            return float(ROAD_PX[i])
    return float(ROAD_PX[-1])


S_START = px_at_row(57.6)           # frame 0: near on the road, low in the foreground
VANISH = 23                         # the first pose with the truck over the pass, out of sight
ENTER = 27                          # the first pose of its return from below the lower edge


def size_at(Z):
    return 'L' if Z < 1.40 else 'M' if Z < 2.6 else 'S' if Z < 5.2 else 'X'


def _speed(s):
    """How many pixels a pose the truck covers at s pixels along the road: brisk near, slowing with distance."""
    Z = float(np.interp(a_of_px(s), ROAD_ARC, ROAD[:, 1]))
    return max(1.4, 5.6 / Z ** 0.55)


def _drive():
    """Pixels along the road at each pose: up the road from frame 0's spot until it is over the pass, then gone,
    then in again from below the panel's lower edge, so that the step into frame 0 is like every other."""
    out = [None] * BEATS
    s = S_START
    for p in range(BEATS):
        if p < VANISH:
            out[p] = s
            s += _speed(s)
    end = float(ROAD_PX[-1])
    # stretch the drive so it reaches the crest of the pass on the last pose before VANISH
    span = out[VANISH - 1] - S_START
    for p in range(VANISH):
        out[p] = S_START + (out[p] - S_START) * (end - 0.6 - S_START) / span
    step0 = out[1] - out[0]
    for p in range(ENTER, BEATS):
        out[p] = S_START - step0 * (BEATS - p)
    return out


DRIVE = _drive()


def truck_a(p):
    """The truck's arc length at pose p, or None when it is out of sight."""
    s = DRIVE[p % BEATS]
    return None if s is None else a_of_px(s)


def truck_state(p):
    """Where the truck is at pose p: (screen x of its wheels' centre, screen row of its wheels' foot, size, facing,
    Z, heading on the ground) or None. At each bend it turns from one side view to the other in a single pose."""
    a = truck_a(p)
    if a is None:
        return None
    pos, d = road_point(a)
    X, Z = pos
    sx, sy = to_screen(X, Z)
    # the heading on the panel: where a short step ahead lands
    ax, _ = to_screen(X + d[0] * 0.05, Z + d[1] * 0.05)
    hx = ax - sx
    size = size_at(Z)
    facing = 1 if hx >= 0 else -1
    return sx, sy, size, facing, Z, d


def truck_cells(p):
    """The truck's pixels at pose p, {(x, y): colour}, snapped to whole pixels."""
    st = truck_state(p)
    if st is None:
        return {}
    sx, sy, size, facing, Z, d = st
    rows = sprite_rows(size, facing)
    leg = truck_legend()
    h, w = len(rows), len(rows[0])
    x0 = int(round(sx - w / 2))
    y0 = int(round(sy - h + 0.5))
    out = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in leg:
                out[(x0 + i, y0 + j)] = leg[ch]
            if ch == 'H':
                LAMPS.append((x0 + i, y0 + j, facing, size))
    return out


LAMPS = []


def lamp_halo(im):
    """A small warm halo round each headlight, ahead of the truck."""
    for x, y, facing, size in LAMPS:
        r = 2.2 if size == 'L' else 1.6 if size == 'M' else 1.1
        for dy in range(-2, 3):
            for dx in range(-3, 4):
                d = math.hypot(dx, dy * 1.3)
                if d == 0 or d > r or dx * facing < 0:
                    continue
                put(im, x + dx, y + dy, ramp('yk_window', 5.4), 0.55 * (1 - d / (r + 0.4)))


def truck_shadow(im, p):
    """A soft blue shadow on the road under and beside the truck, away from the sun."""
    st = truck_state(p)
    if st is None:
        return
    sx, sy, size, facing, Z, d = st
    w = len(sprite_rows(size, facing)[0])
    for x in range(int(sx - w / 2 - 2), int(sx + w / 2 + 1)):
        for y in (int(round(sy)), int(round(sy)) + (1 if size == 'L' else 0)):
            put(im, x, y, ramp('yk_snow', 2.4), 0.45)


def headlights(im, p):
    """The headlights' glow on the snow ahead of the truck: a soft fan on the ground along its heading, so it sweeps
    across the snow as the road bends. Quantized, so it steps with the truck."""
    st = truck_state(p)
    if st is None:
        return
    sx, sy, size, facing, Z, d = st
    a = truck_a(p)
    pos = road_point(a)[0]
    front = pos + d * 0.09
    reach = 0.55
    ys, xs = np.mgrid[0:N, 0:N]
    X, Zg = ground_at(xs + 0.5, ys + 0.5)
    vx, vz = X - front[0], Zg - front[1]
    along = vx * d[0] + vz * d[1]
    across = np.abs(-vx * d[1] + vz * d[0])
    spread = 0.06 + 0.42 * np.clip(along, 0, None)
    g = np.clip(along / 0.06, 0, 1) * np.clip(1 - along / reach, 0, 1) ** 1.3 \
        * np.clip(1 - across / spread, 0, 1) ** 1.2
    for y in range(int(HORIZON) + 1, N):
        for x in range(N):
            v = g[y, x]
            if v > 0.04 and y + 0.5 > foot(x + 0.5):
                put(im, x, y, warm_snow(0.65 + 0.35 * v), round(min(1.0, 1.1 * v) * 10) / 10)


def plume(im, p):
    """Snow dust raised behind the truck: a soft trail from its rear wheels along where it has been over the last
    poses, rising a little and drifting with the air as it ages, and thinning until it is gone."""
    acc = np.zeros((N, N))
    ages = np.arange(0.0, 6.01, 0.25)
    for age in ages:
        q0 = int(math.floor(age))
        s0 = truck_state((p - q0) % BEATS)
        s1 = truck_state((p - q0 - 1) % BEATS)
        if s0 is None or s1 is None:
            continue
        f = age - q0
        sx = s0[0] + (s1[0] - s0[0]) * f
        sy = s0[1] + (s1[1] - s0[1]) * f
        size, facing, Z = s0[2], s0[3], s0[4]
        w = len(TRUCK[size][0])
        k = max(0.5, min(1.8, 0.7 * 30.0 / max(1.0, Z * 9.0)))
        r = (0.7 + 0.45 * age) * k
        cx = sx - facing * (w / 2 - 1) - 0.5 * age * k
        cy = sy - 1.2 * k - 0.6 * age * k
        strength = 0.9 * (1 - age / 6.4) ** 1.1 * (1.0 if size in 'LM' else 0.75)
        x0, x1 = max(0, int(cx - 1.5 * r - 1)), min(N, int(cx + 1.5 * r + 2))
        y0, y1 = max(int(HORIZON) + 1, int(cy - r - 1)), min(N, int(cy + r + 2))
        for y in range(y0, y1):
            for x in range(x0, x1):
                dd = math.hypot((x + 0.5 - cx) / 1.5, y + 0.5 - cy) / r
                if dd < 1:
                    acc[y, x] = max(acc[y, x], strength * (1 - dd * dd) ** 1.5)
    tone = mix(ramp('yk_smoke', 9.0), ramp('yk_pink_sun', 8.0), 0.25)
    ys, xs = np.nonzero(acc > 0.03)
    for y, x in zip(ys, xs):
        put(im, x, y, tone, round(min(0.8, acc[y, x]) * 12) / 12)


# ---- the ptarmigan: three small white birds by the road that flush as the truck passes and settle again

# sitting, wings raised, gliding, wings down; facing right. W white, w shade, k the black tail
BIRD = {
    'sit': ['.WW', 'kWW'],
    'up': ['.W..', 'kWWW'],
    'glide': ['.WW.', 'kWWw'],
    'down': ['kWWW', '.W..'],
}


def bird_legend():
    return {'W': ramp('yk_dempster_bird', 8.0), 'w': ramp('yk_dempster_bird', 5.5),
            'k': ramp('yk_dempster_granite', 0.6)}


# each bird: where it sits by the road, the far end of its flight, its own delay, the way it flies out. A bird flies
# a low loop out over the tundra and back, and settles where it sat, so the loop closes.
BIRDS = [((36, 46.5), (20, 42.5), 0, -1), ((42, 48.5), (28, 45), 1, -1), ((31, 49.5), (14, 46), 2, -1)]
FLIGHT = 12     # poses in the air
WINGS = ['up', 'glide', 'down', 'glide', 'glide', 'up', 'glide', 'down', 'glide', 'glide', 'up', 'glide']


def bird_place(i, p):
    (x0, y0), (x1, y1), delay, dirn = BIRDS[i]
    t = p - FLUSH - delay
    if t <= 0 or t >= FLIGHT:
        return x0, y0, 'sit', dirn if t <= 0 else -dirn
    u = t / FLIGHT
    out = math.sin(math.pi * u)
    x = x0 + (x1 - x0) * out
    y = y0 + (y1 - y0) * out - 2.5 * math.sin(2 * math.pi * u) ** 2
    return x, y, WINGS[t], dirn if u < 0.5 else -dirn


def birds(im, p, cells):
    leg = bird_legend()
    for i in range(len(BIRDS)):
        x, y, pose, dirn = bird_place(i, p)
        rows = BIRD[pose]
        if dirn < 0:
            rows = [r[::-1] for r in rows]
        x0, y0 = int(round(x)), int(round(y)) - len(rows) + 1
        if pose == 'sit':
            for dx in range(-1, len(rows[0]) + 1):
                put(im, x0 + dx, y0 + len(rows), ramp('yk_snow', 2.6), 0.5)
            put(im, x0 + (len(rows[0]) if dirn > 0 else -1), y0, ramp('yk_snow', 2.8), 0.5)
        else:
            gy = int(round(bird_ground(i, x)))
            for dx in range(len(rows[0])):
                put(im, x0 + dx, gy, ramp('yk_snow', 2.6), 0.3)
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch in leg:
                    cells[(x0 + k, y0 + j)] = leg[ch]


def bird_ground(i, x):
    """The snow's row under a flying bird, for its faint shadow."""
    (x0, y0), (x1, y1), _, _ = BIRDS[i]
    t = (x - x0) / (x1 - x0) if x1 != x0 else 0
    return y0 + (y1 - y0) * t + 1


# ---- frames

_STILL = {}


def still(art):
    if art not in _STILL:
        lo, hi, w = far_range(art)
        _STILL[art] = lo
    return _STILL[art]


_BASE = {}


def base_ground(art):
    """The valley floor, the road, the pole shadows and the spruce: still, the same every pose."""
    if art not in _BASE:
        im = np.zeros((N, N, 3))
        ground(im, art)
        road(im, art)
        pole_shadows(im)
        twigs(im)
        _BASE[art] = im
    return _BASE[art]


def glow_level(p):
    return env(p, GLOW_RISE, GLOW_FALL)


def frame_at(p, art):
    lo, hi, w = far_range(art)
    g = round(glow_level(p) * 6) / 6
    im = lo + (hi - lo) * (g * w)[..., None]
    gim = base_ground(art)
    # the valley floor covers the range below its feet (coverage was laid over black, so re-lay it over the range)
    for y in range(28, N):
        for x in range(N):
            f = foot(x + 0.5)
            if y + 1 <= f:
                continue
            cov = min(1.0, y + 1 - f)
            if cov >= 1.0:
                im[y, x] = gim[y, x]
            else:
                im[y, x] = im[y, x] * (1 - cov) + gim[y, x]  # gim holds colour * cov over black
    headlights(im, p)
    truck_shadow(im, p)
    plume(im, p)
    draw_poles(im)
    for cx, fy, h, s in sorted(SPRUCE, key=lambda t: t[1]):
        if fy < 52:
            spruce(im, cx, fy, h, s)
    cells = {}
    birds(im, p, cells)
    LAMPS.clear()
    for q, c in truck_cells(p).items():
        cells[q] = c
    lamp_halo(im)
    for (x, y), c in cells.items():
        put(im, x, y, c)
    for cx, fy, h, s in sorted(SPRUCE, key=lambda t: t[1]):
        if fy >= 52:
            spruce(im, cx, fy, h, s)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'road')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'twilight': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
