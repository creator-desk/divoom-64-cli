"""kilauea-lava: Kīlauea, a design of the Hawaii series.

The picture. Dusk from the rim of Kīlauea's summit caldera on the Big Island. The wide caldera floor stretches away below
us, flat and dark, layered grey-brown and black, its old lava flows cracked and glossy where they catch the last rose
light of the sky. Across it the far caldera walls stand as long, steep, banded cliffs with a level top. In the middle
distance a pit crater opens in the floor, and far down in it lies a lake of molten lava: a black crust broken into
plates, its cracks glowing orange and gold, its rim incandescent where it meets the pit's wall, which it lights orange
from below. A broad column of steam and gas rises out of the pit, lit orange-pink from beneath where it leaves the pit,
fading to violet-grey as it climbs and leans away on the wind into a deep violet dusk sky, rose and amber low on the
horizon, with the first stars. In front of us is the rim: a pale cinder path edged with low ʻōhiʻa shrubs, red
blossoms on them, and ferns, and two nēnē walking along it.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the lake glowing, the plume rising, the nēnē on the path. Then the
crust shifts: one crack opens and glows brighter over several poses, the glow under the plume swells with it, a burst
of spatter rises at the lake's edge and falls back, and the dusk deepens a little; the billows of steam climb slowly all
the while and fade. The nēnē walk a few steps, the second stops and stretches its neck up, and they walk on, turn and
come back. Then everything eases back to frame 0.

How it is drawn. The sky is steps of one ramp, deep violet to amber; the floor and the walls are basalt ramps lit by a
rose sheen from the sky and a warm halo from the pit; the lake is one ramp from black crust to white-hot, its plates the
cells of a few scattered seeds and its cracks their borders. The steam is a violet-grey ramp mixed towards a glow ramp
by how close it is to the lake. Every change rides one slow envelope over the poses, so each pixel brightens once and
dims once a loop.

The face. The clock and the date sit on the still violet sky in the light pair. The pit lies right of centre and the
plume leans away to the right into the right-hand column; nothing changes at x 10-54 above row 28.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'kilauea-lava'
FRAMES = pk.FRAMES
POSES = 32
META = {"title": "Kīlauea", "category": "nature",
        "description": "At dusk the lava lake glows deep in a pit in Kīlauea's wide caldera, lighting a great plume "
                       "of steam from below, as two nēnē walk the rim path among red ʻōhiʻa blossoms. "
                       "#kilauea #hawaii #pixelart"}
TEXT = ('#FFF8E0', '#FFDC7C')                                     # the light pair, for a deep dusk sky

pk.register_ramps({
    # the dusk sky: deep violet overhead, plum, rose, amber at the horizon
    'hi_kilauea_sky': pk.make_ramp(['#110C34', '#181046', '#221454', '#2E1860', '#3C1C6A', '#4C2072', '#5E2678',
                                    '#742C7C', '#8E347E', '#AA407C', '#C64E76', '#DE646E', '#F07E66', '#FBA066',
                                    '#FFC478'], 15),
    # basalt: near-black violet, grey-brown, dusty grey
    'hi_kilauea_rock': pk.make_ramp(['#0C0814', '#16101E', '#201828', '#2C2232', '#3A2E3C', '#4A3C46', '#5C4C52',
                                     '#72605E', '#8C766C', '#A8907E', '#C6AE96'], 11),
    # the caldera walls: violet-brown in shade, rose and orange where the glow reaches
    'hi_kilauea_wall': pk.make_ramp(['#140E22', '#22182E', '#32203A', '#442A42', '#5A3448', '#72404C', '#8E4E50',
                                     '#AC6054', '#C8785A', '#E09464', '#F4B478'], 11),
    # molten lava: black crust, dark red, red, orange, gold, white-hot
    'hi_kilauea_lava': pk.make_ramp(['#120810', '#260C12', '#441014', '#6C1814', '#982612', '#C43C12', '#E65E18',
                                     '#FA8622', '#FFB03A', '#FFD86A', '#FFF4B4'], 11),
    # steam high up: violet-grey
    'hi_kilauea_steam': pk.make_ramp(['#2A2246', '#3A3058', '#4C406A', '#5E507C', '#72628C', '#88749C', '#9E88AA',
                                      '#B49CB6', '#C8B0C0', '#DCC6CC', '#EEDCDA'], 11),
    # steam lit from below by the lake: plum, rose, coral, peach
    'hi_kilauea_plume': pk.make_ramp(['#4A2240', '#682C48', '#88384E', '#A84650', '#C65652', '#E06C56', '#F2865C',
                                      '#FCA268', '#FFBE80', '#FFD8A2', '#FFEECC'], 11),
    # ʻōhiʻa leaves at dusk
    'hi_kilauea_leaf': pk.make_ramp(['#08141A', '#0E1E20', '#142A28', '#1C362E', '#264434', '#30523A', '#3E6242',
                                     '#4E724A', '#628454', '#7A9660', '#94AA70'], 11),
    # ʻōhiʻa blossoms
    'hi_kilauea_bloom': pk.make_ramp(['#3A0A1C', '#560E22', '#741426', '#921A2A', '#B0222E', '#CC2C32', '#E23C3A',
                                      '#F25446', '#FC7258', '#FF946E', '#FFB890'], 11),
    # ferns, a little yellower
    'hi_kilauea_fern': pk.make_ramp(['#0C1A16', '#14281C', '#1E3822', '#2A4A28', '#385C2E', '#486E34', '#5A803A',
                                     '#6E9242', '#84A44C', '#9CB658', '#B6C866'], 11),
    # the cinder path: violet shade, grey-ochre, pale where the sky lights it
    'hi_kilauea_path': pk.make_ramp(['#1E1626', '#2C2234', '#3C3040', '#4E3E4C', '#624E58', '#786060', '#8E7268',
                                     '#A48670', '#B89A7E', '#CCB092', '#DEC6A8'], 11),
})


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


def env(P, up, down):
    """A slow envelope over the poses: up over (a, b), held, eased off over (c, d)."""
    (a, b), (c, d) = up, down
    return max(0.0, min(smoothstep((P - a) / (b - a)), 1.0 - smoothstep((P - c) / (d - c))))


def surge(P):
    """The story: the lake's surge, 0..1, up from pose 4 to 13, held, eased off from 19 to 29."""
    return env(P, (4, 13), (19, 29))


def crack_open(P):
    return env(P, (5, 12), (20, 28))


def dusk(P):
    """The dusk deepening a little and easing back."""
    return env(P, (6, 16), (20, 30))


# ---- the layout of each version

ART = dict(
    H=29,                                                          # the horizon row behind the far wall
    sky=[(0, 0.3), (6, 1.4), (12, 2.8), (17, 4.4), (21, 6.0), (23, 7.4), (25, 9.0), (27, 11.0), (29, 13.0)],
    stars=[(4, 3), (13, 9), (24, 2), (52, 5), (60, 12), (8, 16), (38, 7), (57, 1)],
    wall=[(-2, 27.0), (6, 27.4), (14, 28.2), (24, 28.8), (34, 29.2), (44, 29.0), (52, 28.8), (60, 28.2), (66, 28.0)],
    wall_foot=[(-2, 43.0), (5, 40.5), (12, 37.0), (20, 35.0), (30, 34.2), (42, 34.2), (52, 35.0), (60, 37.0),
               (66, 38.5)],
    pit=(32.0, 41.0, 13.0, 4.8),                                   # centre column, centre row, half width, half height
    lake=(32.5, 43.4, 10.0, 3.0), crack=-1.5,
    plume=dict(base=(32.5, 42.0), top=(46.0, -6.0), w0=6.0, w1=14.5, power=1.35),
    rim=[(-2, 51.0), (6, 51.4), (14, 52.0), (24, 52.4), (34, 52.6), (44, 52.2), (52, 51.6), (60, 51.0), (66, 50.6)],
    path_w=6.0,
    geese=(17, 58),
    shrubs=[dict(cx=3.0, cy=55.0, r=6.6, seed=1), dict(cx=11.0, cy=59.5, r=4.0, seed=2),
            dict(cx=60.5, cy=54.5, r=6.2, seed=3), dict(cx=53.0, cy=59.6, r=3.8, seed=4)],
    ferns=[(1, 63, 1, 6), (16, 63, 1, 4), (63, 63, -1, 6), (46, 63, -1, 4)],
)

FACE = dict(
    H=34,
    sky=[(0, 0.6), (8, 2.0), (16, 3.6), (22, 5.2), (25, 6.4), (28, 8.4), (31, 10.8), (34, 13.0)],
    stars=[(4, 4), (59, 3), (7, 15), (2, 23)],
    wall=[(-2, 32.6), (8, 33.0), (18, 33.8), (28, 34.0), (38, 34.4), (48, 34.2), (58, 34.0), (66, 33.6)],
    wall_foot=[(-2, 44.0), (6, 42.0), (14, 39.6), (26, 38.4), (40, 38.2), (52, 38.8), (66, 40.4)],
    pit=(42.0, 44.6, 11.0, 4.0),
    lake=(42.5, 46.8, 8.6, 2.5), crack=-1.0,
    plume=dict(base=(42.5, 45.6), top=(70.0, -6.0), w0=3.8, w1=9.0, power=0.7),
    clear=52.0,                                                    # above row 27 the plume keeps right of this column
    rim=[(-2, 53.0), (6, 53.2), (14, 53.6), (24, 54.0), (34, 54.2), (44, 54.0), (52, 53.6), (60, 53.2), (66, 53.0)],
    path_w=5.5,
    geese=(12, 61),
    shrubs=[dict(cx=2.5, cy=57.0, r=5.4, seed=1), dict(cx=61.0, cy=57.0, r=5.0, seed=3)],
    ferns=[(9, 63, 1, 4), (54, 63, -1, 4)],
)


# ---- the sky

def sky_step(L, x, y, P, art):
    s = interp(L['sky'], y)
    if art or y >= 28 or x < 9 or x > 55:
        s -= 0.7 * dusk(P) * smoothstep((y - 12) / 14.0)        # the dusk deepens low in the sky, and eases back
    return s


def sky(f, L, P, art):
    for y in range(L['H'] + 1):
        for x in range(N):
            s = sky_step(L, x, y, P, art)
            f[(x, y)] = shade('hi_kilauea_sky', round(s * 3) / 3)
    for (x, y) in L['stars']:
        f[(x, y)] = mix(f[(x, y)], '#ECE6FF', 0.6 - 0.015 * y)


# ---- the caldera walls

def wall_top(L, x):
    return interp(L['wall'], x + 0.5)


def wall_foot(L, x):
    return interp(L['wall_foot'], x + 0.5)


def pit_glow(L, x, y, P, reach=1.0):
    """The lake's warm light at (x, y): falls off with distance from the pit, swells with the surge."""
    cx, cy, hw, hh = L['pit']
    d = math.hypot((x + 0.5 - cx) / (hw * 1.15), (y + 0.5 - cy) / (hh * 1.5))
    return (0.8 + 0.2 * surge(P)) * math.exp(-max(0.0, d - 0.8) * 2.4 / reach)


def walls(f, L, P, art):
    """The caldera walls: long steep cliffs with a level top, in the shade of dusk: a rose-lit cap rock along the top,
    thin pale ledges of old flows across the face, dark gullies down it between buttresses, and a paler scree at the
    foot; the faces turned to the pit warm in the plume's glow."""
    for x in range(N):
        top, foot = wall_top(L, x), wall_foot(L, x)
        h = foot - top
        for y in range(int(math.ceil(top - 0.4)), int(foot) + 1):
            down = (y + 0.5 - top) / max(1.0, h)
            s = 3.0 - 0.9 * down
            ledge = (y + 0.5 - top + 0.8 * vnoise(x, 0, 7.0, 11)) % 3.0
            if ledge < 0.7 and y - top > 1.2:
                s += 1.3                                               # a pale ledge of an old flow
            g = vnoise(x * 0.9, y * 0.2, 1.6, 13)
            if g > 0.64 and y - top > 1.0:
                s -= 1.4                                               # a gully
            elif g < 0.3:
                s += 0.6                                               # a buttress catching light
            if y - top < 1.0:
                s = 6.6 + 0.6 * vnoise(x, 0, 3.0, 16)                  # the cap rock against the sky
            elif y - top < 2.0:
                s += 1.6
            if y + 0.5 > foot - 1.2 and h > 4:
                s = 3.6 + 0.6 * (vnoise(x, y, 1.5, 17) - 0.5)          # scree
            c = shade('hi_kilauea_wall', round(max(0.0, s) * 2) / 2)
            g = pit_glow(L, x, y, P, 3.0)
            if g > 0.05:
                c = mix(c, shade('hi_kilauea_plume', 3.6 + 2.4 * g), round(min(0.55, 0.6 * g) * 8) / 8)
            f[(x, y)] = c


# ---- the caldera floor

def floor(f, L, P, art):
    """The caldera floor: flat, layered old flows sweeping across it, black glossy pahoehoe and grey-brown aa in long
    lobes, cracked; the glossy ones catch the sky's rose sheen along their upper edges, and the floor warms round the
    pit."""
    rim = L['rim']
    ytop = int(min(p[1] for p in L['wall_foot']))
    dk = dusk(P)
    for y in range(ytop, N):
        for x in range(N):
            if y <= wall_foot(L, x) or y >= rim_top(L, x) - 0.5:
                continue
            z = (y - ytop) / max(1.0, rim_top(L, x) - ytop)
            # flows: bands that run across the floor, warped into long lobes, wider towards us
            v = (y + 0.5) / (1.0 + 0.7 * z) + 2.2 * vnoise(x * 0.25, y * 0.6, 7.0, 21) + 0.03 * x
            band = (v / 2.4 + 0.5 * vnoise(x * 0.4, y * 0.4, 5.0, 24)) % 1.0
            glossy = band < 0.45
            s = (1.4 if glossy else 3.8) + 0.8 * z + 0.4 * (vnoise(x, y, 2.0, 22) - 0.5)
            cr = vnoise(x * 0.8, y * 1.6, 3.0, 23)                                       # cracks in the crust
            crack = abs(cr - 0.5) < 0.03 and not glossy
            if crack:
                s -= 1.6
            c = shade('hi_kilauea_rock', round(max(0.0, s) * 2) / 2)
            if glossy:                                            # sky sheen on the glossy flows, brightest at their top
                gloss = (0.55 - 0.25 * z) * (1 - band / 0.45) ** 1.5 * (1 - 0.3 * dk)
                c = mix(c, shade('hi_kilauea_sky', 11.0 - 1.5 * z - 0.6 * dk), round(min(0.7, gloss) * 6) / 6)
            g = pit_glow(L, x, y, P, 2.2)
            if g > 0.05:
                c = mix(c, shade('hi_kilauea_plume', 4.6 + 1.6 * g), round(min(0.5, 0.5 * g) * 8) / 8)
            f[(x, y)] = c


# ---- the pit and its lake

def in_ellipse(cx, cy, hw, hh, x, y):
    return ((x + 0.5 - cx) / hw) ** 2 + ((y + 0.5 - cy) / hh) ** 2


def crust_seeds(L):
    """The crust's plates, as seeds scattered over the lake on a jittered grid, two or three plates deep: each plate is
    the cells nearest its seed, 4-8 px across, flattened by the low view. Returns [(column, row)]."""
    lx, ly, lw, lh = L['lake']
    rnd = __import__('random').Random(11)
    out = []
    for j, yy in enumerate((ly - lh * 0.5, ly + lh * 0.6)):
        x = lx - lw - 3.0 + 3.8 * j
        while x < lx + lw + 5:
            out.append((x + rnd.uniform(-1.5, 1.5), yy + rnd.uniform(-0.6, 0.6)))
            x += rnd.uniform(6.4, 9.4)
    return out


_CRUST = {}


def lake_seeds(L, P):
    """The plates as they drift: those left of the story's seam move left, those right of it right, as it opens."""
    key = id(L)
    if key not in _CRUST:
        _CRUST[key] = crust_seeds(L)
    lx, ly = L['lake'][0], L['lake'][1]
    ccx = lx + L['crack']
    co = crack_open(P)
    return [(sx + (-1.0 if sx < ccx else 1.0) * co * smoothstep(1 - abs(sx - ccx) / 9.0), sy)
            for sx, sy in _CRUST[key]]


def lake_px(L, x, y, el, P):
    """A pixel of the lake: mostly dark crust, black and dark red-brown plates with ragged edges, parted by a connected
    network of thin glowing seams, brightest where three meet; the seam between the two plates either side of the
    story's crack widens and glows white-gold as they drift apart; an incandescent rim where it meets the wall."""
    lx, ly, lw, lh = L['lake']
    sg, co = surge(P), crack_open(P)
    seeds = lake_seeds(L, P)
    ccx = lx + L['crack']
    px, py = x + 0.5, y + 0.5
    # ragged plate edges: the distance is taken from a point nudged by fine noise
    qx = px + 0.9 * (vnoise(x, y, 1.3, 36) - 0.5)
    ds = sorted((math.hypot(qx - sx, (py - sy) * 2.0), sx) for sx, sy in seeds)
    gap = ds[1][0] - ds[0][0]
    tri = ds[2][0] - ds[0][0]
    story = (ds[0][1] - ccx) * (ds[1][1] - ccx) < 0 and abs(px - ccx) < 4.0     # the seam across the crack line
    width = 0.75 + (1.5 * co if story else 0.0)
    if gap < width:
        t = 1 - gap / width
        w = 0.35 + 0.65 * smoothstep((vnoise(x * 0.8, y * 1.5, 2.2, 37) - 0.3) / 0.4)   # seams glow unevenly
        s = 4.0 + (2.6 + 1.6 * t) * w + 1.6 * smoothstep((1.8 - tri) / 1.2) + 0.5 * sg
        if story:
            s += 2.2 * co
    else:
        n = vnoise(x, y * 2, 1.4, 35)
        s = 0.6 + 1.6 * n + 0.8 * smoothstep((width + 0.9 - gap) / 0.9) + 0.3 * sg   # dark plates, warmer at edges
    c = shade('hi_kilauea_lava', max(0.0, min(10.0, round(s * 2) / 2)))
    if el > 0.8:                                                 # the incandescent rim, 1-2 px
        c = mix(c, shade('hi_kilauea_lava', 8.0 + 0.8 * sg), 0.9 * smoothstep((el - 0.8) / 0.12))
    return c


def pit(f, L, P, art):
    """The pit crater: its far inner wall, lit orange from below and banded, then the lake far down in it, a black crust
    broken into plates with glowing cracks, its rim incandescent against the wall; and the dark lip on our side."""
    cx, cy, hw, hh = L['pit']
    lx, ly, lw, lh = L['lake']
    sg = surge(P)
    co = crack_open(P)
    for y in range(int(cy - hh - 1), int(cy + hh + 2)):
        for x in range(int(cx - hw - 1), int(cx + hw + 2)):
            e = in_ellipse(cx, cy, hw, hh, x, y)
            el = in_ellipse(lx, ly, lw, lh, x, y)
            if y + 0.5 >= ly:                                     # below the lake's middle the pit is only the lake
                e = in_ellipse(lx, ly, lw + 0.8, lh + 0.9, x, y)        # and a thin near lip: we look down over it
            if e >= 1.0 or not 0 <= x < N:
                continue
            if el < 1.0:
                f[(x, y)] = lake_px(L, x, y, el, P)
            elif y + 0.5 < ly:
                # the far inner wall, facing us, lit from the lake below it
                below = min(1.0, (math.sqrt(el) - 1.0) / max(0.3, math.sqrt(e and el / e) - 1.0))   # 0 at the lake, 1 at the rim
                streak = vnoise(x * 1.0, y * 0.3, 1.3, 33) - 0.5
                s = 7.0 - 7.0 * below ** 0.55 + 1.2 * streak + 0.8 * sg * (1 - below)
                c = shade('hi_kilauea_lava', round(max(1.6, min(8.0, s)) * 2) / 2)
                if below > 0.55 and (x, y) in f:                  # the wall's top melts into the floor at the rim
                    c = mix(c, f[(x, y)], round(0.6 * smoothstep((below - 0.55) / 0.45) * 4) / 4)
                f[(x, y)] = c
            else:
                # the near lip, seen edge-on: dark, warmer where it meets the lake
                f[(x, y)] = mix(f.get((x, y), shade('hi_kilauea_wall', 2.4)), shade('hi_kilauea_wall', 1.6), 0.6)
        # the far rim's edge, a thin rose line where the floor breaks off
    for x in range(int(cx - hw), int(cx + hw) + 1):
        u = (x + 0.5 - cx) / hw
        if abs(u) < 1:
            y = int(round(cy - hh * math.sqrt(1 - u * u) - 0.2))
            f[(x, y)] = mix(f.get((x, y), '#000000'), shade('hi_kilauea_wall', 1.8), 0.35)


# ---- spatter at the lake's edge

SPATTER = [(-1.2, 5.4, 0.0), (0.6, 7.0, 0.8), (2.0, 4.6, 1.6), (-0.4, 3.6, 2.4), (2.8, 3.0, 3.2)]


def spatter(f, L, P, art):
    """A burst of spatter at the lake's right edge, poses 9-19: a few drops thrown up and out in slow arcs, each
    falling back to one side of where it rose, so no pixel is passed twice in quick order."""
    lx, ly, lw, lh = L['lake']
    ex, ey = lx + 0.62 * lw, ly - 0.3
    for vx, h, start in SPATTER:
        t = (P - 9 - start) / 8.0
        if not 0 < t < 1:
            continue
        x = ex + vx * t * 2.2
        y = ey - h * 4 * t * (1 - t)
        q = (int(math.floor(x)), int(math.floor(y)))
        heat = 10.0 - 2.0 * t
        f[q] = mix(f.get(q, '#000000'), shade('hi_kilauea_lava', heat), 0.9)


# ---- the plume

def plume_axis(L, y):
    p = L['plume']
    (bx, by), (tx, ty) = p['base'], p['top']
    u = max(0.0, min(1.2, (by - y) / (by - ty)))
    return bx + (tx - bx) * u ** p['power'], p['w0'] + (p['w1'] - p['w0']) * u ** 0.85, u


TRAVEL = 24.0                                                    # how far the billows climb in a loop


def plume(f, L, P, art):
    """The plume: a broad column of steam rising out of the pit and leaning away on the wind, its edges broken into
    billows that climb slowly and fade; lit orange-pink from beneath where it leaves the pit, violet-grey above,
    thinning as it climbs so the sky shows through it."""
    (bx, by) = L['plume']['base']
    rise = TRAVEL * P / POSES
    sg = surge(P)
    for y in range(-2, int(by) + 1):
        cx, w, u = plume_axis(L, y)
        yy = y + rise                                             # the billows' own row, climbing with the loop
        for x in range(int(cx - w - 4), int(cx + w + 5)):
            if not 0 <= x < N or not 0 <= y < N:
                continue
            side = 1 if x + 0.5 > cx else -1
            wob = (1.3 * math.sin(2 * math.pi * yy / 12.0 + 1.7 * side + 0.9)
                   + 0.8 * math.sin(2 * math.pi * yy / 8.0 + 2.9 * side)) * (0.5 + 0.7 * u)
            edge = w + wob
            d = abs(x + 0.5 - cx)
            if d > edge + 1.2:
                continue
            a = smoothstep((edge + 1.2 - d) / 2.4)
            dens = 0.92 - 0.5 * u ** 1.3                         # thinner as it climbs
            dens *= 0.25 + 0.75 * smoothstep((by - 1.5 - y) / 7.0)  # it gathers as it leaves the pit: the lit wall shows
            a *= dens
            if 'clear' in L and y < 28:
                a *= smoothstep((x + 0.5 - L['clear']) / 4.0)
            if a < 0.05:
                continue
            bil = (0.5 * math.sin(2 * math.pi * (yy / 12.0 + 0.12 * math.sin(2 * math.pi * x / 9.0)))
                   + 0.35 * math.sin(2 * math.pi * (yy / 8.0 + 0.3 + 0.18 * math.cos(2 * math.pi * x / 7.0))))
            lit_side = -0.5 * (x + 0.5 - cx) / max(1.0, w)        # the side towards the sky's afterglow
            s = 4.4 + 1.4 * bil + 0.6 * lit_side - 1.2 * u
            steam = shade('hi_kilauea_steam', max(0.0, min(10.0, round(s * 2) / 2)))
            g = math.exp(-max(0.0, by - 3.0 - y) / (11.0 + 3.0 * sg)) * (0.85 + 0.15 * sg)
            if g > 0.03:
                warm = shade('hi_kilauea_plume', max(0.0, min(10.0, round((4.4 + 3.4 * g + 1.0 * bil) * 2) / 2)))
                steam = mix(steam, warm, min(1.0, 1.3 * g))
                a = min(1.0, a * (1.0 + 0.35 * g))
            under = f.get((x, y))
            if under is not None:
                f[(x, y)] = mix(under, steam, round(min(1.0, a) * 8) / 8)


# ---- the rim in front of us

def rim_top(L, x):
    return interp(L['rim'], x + 0.5)


def rim(f, L, P, art):
    """The rim we stand on: a dark lip where the ground breaks off into the caldera, then a broad pale cinder path
    seen from above, warm in the glow and the sky's last light, and below it the near slope of dark cinder."""
    for x in range(N):
        top = rim_top(L, x)
        low = top + L['path_w']
        for y in range(int(math.ceil(top - 0.5)), N):
            down = y + 0.5 - top
            if down < 1.0:
                s = 1.6                                           # the lip
            elif y + 0.5 < low:                                   # the path, lightest at its far side
                t = (y + 0.5 - top) / L['path_w']
                s = 8.2 - 1.2 * t + 0.8 * (vnoise(x, y, 2.2, 42) - 0.5)
                if noise(x, y, 44) > 0.9:
                    s -= 1.5                                      # loose cinders
            elif y + 0.5 < low + 1.0:
                s = 3.4                                           # the path's lower edge
            else:
                s = 2.0 + 0.1 * (y - low) + 1.0 * (vnoise(x, y, 2.0, 41) - 0.5)
                if vnoise(x * 0.7, y, 1.4, 43) > 0.78:
                    s += 1.2                                      # clinkers catching the sky
            f[(x, y)] = shade('hi_kilauea_path', round(max(0.0, s) * 2) / 2)


def shrub(f, sh):
    """A low ʻōhiʻa shrub: a rounded clump of small dark leaves, lit along its top by the sky, with red pompom
    blossoms standing on its upper side."""
    cx, cy, r, seed = sh['cx'], sh['cy'], sh['r'], sh['seed']
    for y in range(int(cy - r - 1), N):
        for x in range(int(cx - r * 1.4 - 1), int(cx + r * 1.4 + 2)):
            if not 0 <= x < N:
                continue
            dx, dy = (x + 0.5 - cx) / 1.35, y + 0.5 - cy
            lump = 1.0 + 0.9 * (vnoise(x, y, 1.6, 50 + seed) - 0.5)
            d = math.hypot(dx, min(dy, 0) * 1.1)
            if d > r * lump * 0.95 + 0.2:
                continue
            up = -dy / r
            s = 2.6 + 2.2 * max(0.0, up) + 1.2 * (vnoise(x, y, 1.2, 60 + seed) - 0.5)
            if d > r * lump * 0.95 - 1.0 and dy < 0:
                s += 1.2                                          # the top edge in the sky's light
            f[(x, y)] = shade('hi_kilauea_leaf', round(max(0.0, s) * 2) / 2)
    # blossoms: small red pompoms over the upper side, unevenly spaced: a bright pixel, a deeper one below it
    n, placed = 0, []
    for i in range(14):
        ang = math.pi * (0.12 + 0.76 * noise(i, seed, 71))
        rr = r * (0.55 + 0.4 * noise(i, seed, 72))
        bx = int(round(cx - math.cos(ang) * rr * 1.35))
        by = int(round(cy - math.sin(ang) * rr * 0.95))
        if not 0 <= bx < N or noise(i, seed, 73) < 0.3 or n >= max(2, int(r * 0.7)):
            continue
        if any(abs(bx - ox) + abs(by - oy) < 3 for ox, oy in placed):
            continue
        placed.append((bx, by))
        n += 1
        f[(bx, by)] = shade('hi_kilauea_bloom', 8.0)
        f[(bx, by + 1)] = shade('hi_kilauea_bloom', 4.6)
        if noise(i, seed, 74) > 0.5 and bx + 1 < N:
            f[(bx + 1, by + 1)] = shade('hi_kilauea_bloom', 6.0)


def fern(f, x0, y0, d, ln):
    """A fern frond: a stalk arching up and over, leaflets on both sides growing shorter to the tip."""
    pts = []
    for i in range(ln + 1):
        t = i / ln
        pts.append((x0 + d * (2.6 * t * t * ln / 4), y0 - ln * math.sin(t * 1.3) / 1.3 * 0.95))
    for i, (px, py) in enumerate(pts):
        q = (int(round(px)), int(round(py)))
        f[q] = shade('hi_kilauea_fern', 4.0 + 2.0 * i / ln)
        if 0 < i < ln - 1 and i % 2 == 0:
            leaf = max(1, int((ln - i) / 3))
            for k in range(1, leaf + 1):
                for sd in (-1, 1):
                    qq = (q[0] + sd * k, q[1] + (1 if k > 1 else 0))
                    if 0 <= qq[0] < N and 0 <= qq[1] < N:
                        f[qq] = shade('hi_kilauea_fern', 3.0 + 1.6 * i / ln + (0.8 if sd == -d else 0))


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
    'stretch': ["...........k",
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
GCOL = {'K': '#0E0A14', 'C': '#F0C890', 'N': '#E2BC8C', 'n': '#2E2228', 'B': '#3A2E36', 'D': '#1C1420',
        'W': '#8E7A74', 'G': '#584850', 'P': '#A8968C', 'T': '#0E0A14', 'L': '#120C18', 'k': '#0E0A14'}


def goose_plan(P, who):
    """(column offset, facing right?, pose) for goose `who` (0 the front one) at pose P: two steps on, the second
    stops and stretches its neck up, one step more, turn, back three, turn."""
    q = P - (1 if who else 0)                                     # the second follows a pose behind
    if q < 3:
        return 0, True, 'stand'
    if q < 7:                                                     # two steps right, one every two poses
        return (q - 3) // 2 + 1, True, 'step' if q % 2 == 1 else 'stand'
    if q < 13:
        if who == 1 and 8 <= P <= 12:
            return 2, True, 'stretch'
        return 2, True, 'stand'
    if q < 15:
        return 3, True, 'step' if q == 13 else 'stand'
    if q < 17:
        return 3, True, 'turn'
    if q < 23:                                                    # and back
        return 3 - ((q - 17) // 2 + 1), False, 'step' if q % 2 == 0 else 'stand'
    if q < 26:
        return 0, False, 'stand'
    if q < 28:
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

_STILL = {}


def frame(k, art):
    P = pose(k)
    L = ART if art else FACE
    f = {}
    sky(f, L, P, art)
    walls(f, L, P, art)
    floor(f, L, P, art)
    pit(f, L, P, art)
    plume(f, L, P, art)
    spatter(f, L, P, art)
    rim(f, L, P, art)
    for sh in L['shrubs']:
        shrub(f, sh)
    for (x0, y0, d, ln) in L['ferns']:
        fern(f, x0, y0, d, ln)
    geese(f, L, P)
    f = {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}
    if not art:                                                   # beside the clock the face holds its first pose
        if 'face0' not in _STILL:
            _STILL['face0'] = f if P == 0 else frame(0, False)
        f0 = _STILL['face0']
        for p in f:
            if pk.near_calm(*p):
                f[p] = f0[p]
    return f


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'lava')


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
        sheet = Image.new('RGB', (8 * 132, 6 * 132), (36, 36, 36))
        for k, im in enumerate(fr):
            sheet.paste(Image.fromarray(im.astype('uint8')).resize((128, 128), Image.NEAREST),
                        (k % 8 * 132, k // 8 * 132))
        sheet.save(os.path.join(folder, f'sheet2x-{version}.png'))


def face_sky():
    return [(y, shade('hi_kilauea_sky', round(interp(FACE['sky'], y) * 3) / 3)) for y in range(29)]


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
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'dusk violet': face_sky()},
                                 background={'gradient': [face_sky()[0][1], face_sky()[-1][1]]})
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
