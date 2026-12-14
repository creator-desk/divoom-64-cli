"""petit-champlain: Petit-Champlain, a design of the Québec series.

The picture. Dusk in Rue du Petit-Champlain, a narrow stone lane of our own in old Québec, seen at eye level from the
lane itself, looking along it as it rises gently to its end. Old stone houses in grey and honey stone stand close on
both sides: the nearest, cropped by the panel's edges, show a lit shop window, an upper window with painted shutters, a
snowy sill and a wrought-iron balcony, a blank sign on a scrolled iron bracket and an iron lantern; farther down the
lane the windows shrink to warm dots under snowy eaves and firewall gables. Snow lies on the lane, trodden down its
middle and banked against the walls, warm under the shop windows. A lit house closes the far end; above it a band of
dark rock and snow with thin broken strata and a lamplit rampart, and on top a great château of our own, floodlit
brick under steep green copper roofs, against the dusk (no name, no lettering). Three garlands of small warm bulbs sag
across the lane between the houses' upper floors, the bulbs smaller with distance.

Something alive. A small cat sits in the lit upper window of the near house on the left, a dark shape against the
amber, never a portrait. Two people in modern winter coats and toques come out of a side passage and walk up the lane
towards us. Snow falls.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`). Frame 0: the lane at dusk, the
snow falling, the cat in its window. The two step out of the passage on the left (frame 3) and walk side by side up the
lane, leaving footprints, to a door on the near house on the right. They wait at it while it opens (31-37) and its
light spreads in a warm fan over the snow; they go in (37), and it closes behind them over seven frames (39-46), so
nothing flashes. The cat turns its head to watch them (12), flicks its tail (19-22) and turns back (30). The garlands
sway a little in a breath of wind, each once a loop at its own time, their bulbs steady. The footprints fill with snow
again, and the lane is as it was at frame 0.

How it is drawn. The lane is modelled in metres and seen through one camera at head height: every subsample of the
panel (3 x 3 a pixel) casts a ray and finds what it meets first (`geometry`): the lane's floor, the two rows of house
fronts with a passage between two of them, their roofs, dormers and gable ends, the end house and the cliff, so the
perspective and the falling skyline come from one place. Each surface is shaded along a ramp from the dusk's blue
through rose to amber by the warmth of the windows near it (`lights`), so lamplight on snow and stone never goes grey.
The château is a sprite on the sky, drawn twice, for the face's size and the art version's. Moving things are drawn over
the still lane each frame: the garlands with their wire soft and their bulbs moving only by whole pixels
(`lay_strings`); the door's light as a step added to what it falls on, tinted gold; the footprints as dents in the snow;
the walkers (hidden by any nearer wall, so they come from behind the passage's corner), the cat and the flakes as
sprites. `calm_blinks` holds the few pixels whose light would peak twice within 0.8 s, so nothing blinks after the
colour fit.

The face. The face looks a little higher than the art version (its eye row is 45, the art's 41), and the clock and the
date sit on the still dusk sky. Its near houses, two and a half storeys, rise only in the side columns; the houses whose
fronts fall beside the clock are single-storey shops, and the far ones two storeys without chimneys, so no roof,
dormer or gable enters x 12-52 above row 26. The garlands hang below row 28, the snow falls only outside x 10-54 above
row 28, and the cat's window is in the left-hand column. The art version raises the houses and the château, and it
snows everywhere.

The qc_pc_ ramps are this picture's share of the Québec series' light: blue-white snow, pink-gold dusk, warm amber
windows (qc_pc_snow, qc_pc_dusk, qc_pc_window), and the grey and honey stone, painted wood, iron, copper, brick and rock
of the lane.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'petit-champlain'
FRAMES, SPEED = 48, 200
META = {"title": "Petit-Champlain", "category": "creative",
        "description": "A narrow stone lane in old Québec at dusk, warm lights strung overhead and snow falling, the "
                       "château's green roofs high above at its end and a cat in a lit window. #quebec #snow #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light, for this picture: blue-white snow, pink-gold dusk, warm amber windows

pk.register_ramps({
    # the dusk sky, overhead to the horizon: deep blue, violet, rose, pink, gold (the sky's stops below are its steps)
    'qc_pc_dusk': pk.make_ramp(['#101A56', '#262A7E', '#6A4A9E', '#B46AA4', '#EC8E98', '#FFB48A', '#FFD49C'], 7),
    # snow: deep blue shade, lilac, pink in the dusk light, cream, warm white
    'qc_pc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    # grey stone: blue-violet in the dusk shade, rose under lamplight, honey in full light
    'qc_pc_grey': pk.make_ramp(['#141638', '#262A58', '#3E3E72', '#5C5482', '#86687E', '#B88470', '#E8B888']),
    # honey stone: violet-brown shade, mauve, ochre-rose, honey
    'qc_pc_honey': pk.make_ramp(['#1C1434', '#342248', '#52345A', '#7A4A60', '#A86A60', '#D89A68', '#FCCC8C']),
    # a lit window: deep rose when dim, through amber to a pale gold core
    'qc_pc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    # painted wood for shutters and doors: deep red, green, blue
    'qc_pc_red': pk.make_ramp(['#2A0C2C', '#4E1236', '#7C1C3C', '#AA2C40', '#D85048', '#FF8A5C']),
    'qc_pc_green': pk.make_ramp(['#0A1A2C', '#103036', '#1A4A44', '#2A6A52', '#4C9060', '#90C078']),
    'qc_pc_blue': pk.make_ramp(['#0C1238', '#16205A', '#223682', '#3654A6', '#6080C0', '#A0B4D8']),
    # wrought iron, lantern brackets, the strings' wire
    'qc_pc_iron': pk.make_ramp(['#08081E', '#121230', '#1E1C40', '#342848', '#5A3C48', '#8A5A4C']),
    # the château's green copper roofs
    'qc_pc_copper': pk.make_ramp(['#0C2236', '#163C4C', '#24625E', '#3E8C78', '#7CC0A0', '#C4ECCC']),
    # the cliff's rock
    'qc_pc_rock': pk.make_ramp(['#0E1040', '#1E1E56', '#36306C', '#56467E', '#7E6288', '#AE8A94']),
    # the château's brick, floodlit
    'qc_pc_brick': pk.make_ramp(['#1E1438', '#3A2044', '#5E2E48', '#8A4450', '#B86A60', '#E4A07C']),
})
RAMPS = ['qc_pc_snow', 'qc_pc_grey', 'qc_pc_honey', 'qc_pc_window', 'qc_pc_red', 'qc_pc_green', 'qc_pc_blue',
         'qc_pc_iron', 'qc_pc_copper', 'qc_pc_rock', 'qc_pc_brick']
RID = {r: i for i, r in enumerate(RAMPS)}
SNOW, GREY, HONEY, WIN, RED, GREEN, BLUE, IRON, COPPER, ROCK, BRICK = range(len(RAMPS))
EMIT = -1
TABLE = np.array([[rgb(c) for c in pk.paint_kit.RAMPS[r]] for r in RAMPS], float)    # ramp x step x rgb

# the dusk sky, top to bottom; deep blue behind the clock, rose and gold low behind the château
DUSK = pk.paint_kit.RAMPS['qc_pc_dusk']
SKY = {False: [(0, DUSK[0]), (20, DUSK[1]), (25, '#33318A'), (28, DUSK[2]), (31, DUSK[3]), (34, DUSK[4]), (38, DUSK[5]),
               (44, DUSK[6])],
       True: [(0, DUSK[0]), (14, '#2E2E88'), (19, '#5A449C'), (23, '#9C62A8'), (27, '#E0849C'), (31, '#FFAE8A'),
              (38, DUSK[6])]}


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


# ---- the lane in perspective

F = 44.0            # pixels a metre at one metre away
CX = 32.0
CYS = {False: 45.0, True: 41.0}   # the row of our eye's level: the face looks a little higher, to keep its sky clear
CY = CYS[False]
E = 1.6             # our eye above the lane, standing in it
SLOPE = 0.02        # the lane rises 2 cm a metre towards its end
W2 = 2.6            # half the lane's width
ZEND = 30.0         # the house that closes the lane's end
ZCLIFF = 36.0       # the cliff's foot behind it
END_H = 5.6         # that house's eave above the lane
CLIFF_ROW = {False: 34, True: 24}  # the cliff's top, as a panel row
GAPS = {-1: [(12.5, 13.5)], 1: []}  # a passage between two houses
SS = 3              # subsamples a pixel, each way
ROOF_T = 1.25       # the roofs' pitch (rise over run)
ROOF_D = 3.2        # eave to ridge, across
RIM = 0.32          # the snow hanging over each eave


def floor_y(z):
    return SLOPE * z


def project(X, Y, Z):
    return CX + F * X / Z, CY - F * (Y - E) / Z


# Each house: z0, z1, eave above its foot, stone, paint, its bays (z of each window column) and what each storey has.
# ground: 's' a lit shop window, 'd' a door, 'w' a plain window, '.' stone; upper storeys: 'L' lit, 'D' dark, 'B' lit
# with a balcony, '.' none. Dormers: z of each.
def houses(art):
    """The houses along each side of the lane, nearest first. The face's are a storey lower than the art version's
    beside the clock, so that their roofs stay out of its sky; the nearest rise in the side columns."""
    def h(face, full):
        return full if art else face
    more = (lambda row: [row] if art else [])
    left = [
        dict(z0=0.0, z1=5.5, h=h(7.4, 9.8), stone=HONEY, paint=RED, bays=[4.5], floors=['s', 'C'] + more('L'),
             dormers=[]),
        dict(z0=5.5, z1=9.6, h=h(3.4, 7.0), stone=GREY, paint=GREEN, bays=[7.0, 8.6], floors=['ds'] + more('LL'),
             dormers=[] if not art else [7.8]),
        dict(z0=9.6, z1=12.5, h=h(2.9, 8.4), stone=HONEY, paint=BLUE, bays=[10.4, 11.7], floors=['sw'] + more('LL'),
             dormers=[11.0] if art else []),
        dict(z0=13.5, z1=21.0, h=h(2.8, 9.2), chimney=art, stone=GREY, paint=RED, bays=[14.8, 16.8, 18.8],
             floors=['sds'] + more('LDL'), dormers=[15.8, 18.0] if art else []),
        dict(z0=21.0, z1=ZEND, h=h(5.9, 9.4), chimney=art, stone=HONEY, paint=GREEN, bays=[22.6, 24.8, 27.4],
             floors=['ssd', 'LLD'] + more('DLL'), dormers=[24.0, 27.0]),
    ]
    right = [
        dict(z0=0.0, z1=5.4, h=h(7.0, 9.4), stone=GREY, paint=BLUE, bays=[4.4], floors=['w', 'B'] + more('L'),
             dormers=[]),
        dict(z0=5.4, z1=9.4, h=h(3.1, 7.2), stone=HONEY, paint=RED, bays=[7.2, 8.6], floors=['ds'] + more('LL'),
             dormers=[] if not art else [8.0]),
        dict(z0=9.4, z1=14.6, h=h(2.6, 8.6), stone=GREY, paint=GREEN, bays=[10.6, 12.6], floors=['sw'] + more('BL'),
             dormers=[11.6, 13.6] if art else []),
        dict(z0=14.6, z1=21.4, h=h(3.3, 9.4), chimney=art, stone=HONEY, paint=BLUE, bays=[16.0, 18.0, 20.0],
             floors=['dss'] + more('LLL'), dormers=[17.0, 19.4] if art else []),
        dict(z0=21.4, z1=ZEND, h=h(6.1, 9.8), chimney=art, stone=GREY, paint=RED, bays=[22.8, 25.0, 27.6],
             floors=['sds', 'LDL'] + more('LLD'), dormers=[24.0, 26.6]),
    ]
    return {-1: left, 1: right}


STOREY0, STOREY = 3.2, 2.7      # the ground floor's height, an upper storey's


def set_view(art):
    """Look at the lane as the face or as the art version (their eye rows differ)."""
    global CY
    CY = CYS[art]


def rays(art):
    """The direction of every subsample's ray: dx, dy (per metre of depth)."""
    set_view(art)
    s = (np.arange(N * SS) + 0.5) / SS
    PX, PY = np.meshgrid(s, s)
    return (PX - CX) / F, (CY - PY) / F, PX, PY


class G:
    """What each subsample sees: the surface kind, its depth, the house and side, and its own coordinates."""


KIND = {'sky': 0, 'floor': 1, 'wall': 2, 'roof': 3, 'gable': 4, 'dormer': 5, 'cliff': 6, 'end': 7}


def geometry(art):
    dx, dy, PX, PY = rays(art)
    H = houses(art)
    shape = dx.shape
    best = np.full(shape, np.inf)
    kind = np.zeros(shape, int)
    side = np.zeros(shape, int)
    hid = np.full(shape, -1)
    ua = np.zeros(shape)     # along: z on walls, X on gables and cliff
    ub = np.zeros(shape)     # up: metres above the house's foot (walls), or u across the roof
    extra = np.zeros(shape)

    def take(Z, ok, k, sd=0, h=-1, a=None, b=None, ex=None):
        ok = ok & (Z > 0.3) & (Z < best)
        best[ok] = Z[ok]
        kind[ok] = KIND[k]
        side[ok] = sd
        hid[ok] = h
        if a is not None:
            ua[ok] = a[ok]
        if b is not None:
            ub[ok] = b[ok]
        if ex is not None:
            extra[ok] = ex[ok]

    with np.errstate(divide='ignore', invalid='ignore'):
        # the lane's floor
        den = SLOPE - dy
        Z = np.where(den > 1e-6, E / den, np.inf)
        X = dx * Z
        inlane = np.abs(X) <= W2
        for sd, gaps in GAPS.items():
            for (g0, g1) in gaps:
                inlane |= (np.sign(X) == sd) & (Z >= g0) & (Z <= g1 + 3) & (np.abs(X) <= W2 + 6)
        take(Z, inlane & (Z <= ZEND), 'floor', a=X, b=Z)
        # the house that closes the lane's end, facing us, with two chimneys and a dormer on its roof
        Z = np.full(shape, ZEND)
        Y = E + dy * Z
        X = dx * Z
        b = Y - floor_y(ZEND)
        top = END_H + RIM + np.where(np.abs(np.abs(X - 0.3) - 2.3) < 0.35, 1.3, 0) \
            + np.where(np.abs(X - 0.3) < 0.55, 1.3 - 1.0 * np.abs(X - 0.3), 0)
        take(Z, (b >= -0.01) & (b <= top) & (np.abs(X) < 7), 'end', a=X, b=b, ex=top - b)
        # the cliff behind it
        Z = np.full(shape, ZCLIFF)
        Y = E + dy * Z
        X = dx * Z
        take(Z, Y <= cliff_top(X, art), 'cliff', a=X, b=Y)
        for sd in (-1, 1):
            hs = H[sd]
            ax = np.abs(dx)
            mine = np.sign(dx) == sd
            # the walls along the lane
            Z = np.where(mine, W2 / ax, np.inf)
            Y = E + dy * Z
            for i, h in enumerate(hs):
                base = floor_y(h['z0'])
                ok = mine & (Z >= h['z0']) & (Z < h['z1']) & (Y >= floor_y(Z)) & (Y <= base + h['h'] + RIM)
                take(Z, ok, 'wall', sd, i, a=Z, b=Y - base)
            for i, h in enumerate(hs):
                base = floor_y(h['z0'])
                eave = base + h['h']
                # the roof's lane-side slope
                den = dy - ax * ROOF_T
                Zr = np.where(mine & (np.abs(den) > 1e-6), (eave - E - W2 * ROOF_T) / den, np.inf)
                u = ax * Zr - W2
                ok = (Zr >= h['z0']) & (Zr < h['z1']) & (u >= 0) & (u <= ROOF_D)
                take(Zr, ok, 'roof', sd, i, a=Zr, b=u)
                # the dormers' fronts, set back on the roof, each with a little gable of its own
                for zc in h['dormers']:
                    ud, wd, hd = 0.9, 0.62, 1.25
                    Zd = np.where(mine, (W2 + ud) / ax, np.inf)
                    Yd = E + dy * Zd
                    r0 = eave + ud * ROOF_T
                    peak = r0 + hd + 0.55 * np.clip(1 - np.abs(Zd - zc) / wd, 0, 1)
                    ok = (np.abs(Zd - zc) <= wd) & (Yd >= r0 - 0.3) & (Yd <= peak)
                    take(Zd, ok, 'dormer', sd, i, a=Zd - zc, b=Yd - r0, ex=peak - Yd)
                # the gable end facing us, a firewall a little above the roof, with a chimney on its ridge
                if i == 0:
                    continue
                Zg = np.full(shape, h['z0'])
                Xg = dx * Zg
                u = np.abs(Xg) - W2
                Yg = E + dy * Zg
                roof = eave + ROOF_T * np.minimum(u, 2 * ROOF_D - u) + 0.25
                chim = (np.abs(u - ROOF_D + 0.4) <= 0.5) & (Yg <= eave + ROOF_T * ROOF_D + 1.1) & h.get('chimney', True)
                ok = mine & (u >= 0) & (u <= 2 * ROOF_D) & (Yg >= floor_y(h['z0']) - 0.01) & ((Yg <= roof) | chim)
                take(Zg, ok, 'gable', sd, i, a=u, b=Yg - base, ex=roof - Yg)
    g = G()
    g.Z, g.kind, g.side, g.hid, g.ua, g.ub, g.extra, g.dx, g.dy = best, kind, side, hid, ua, ub, extra, dx, dy
    g.PX, g.PY, g.H = PX, PY, H
    return g


def cliff_top(X, art):
    """The cliff's top at the lane's end, in metres: nearly level, a little higher to the left."""
    base = E + (CYS[art] - CLIFF_ROW[art]) * ZCLIFF / F
    return base + 0.3 * np.sin(X * 0.7 + 0.4) - 0.04 * X


def cliff_row(x, art):
    """The panel row of the cliff's top at column x."""
    X = (x + 0.5 - CX) * ZCLIFF / F
    return CYS[art] - F * (cliff_top(X, art) - E) / ZCLIFF


# ---- light

def lights(H):
    """The warm lights along the lane: (x, y, z, strength, reach)."""
    out = []
    for sd, hs in H.items():
        for h in hs:
            base = floor_y(h['z0'])
            for j, ch in enumerate(h['floors'][0]):
                z = h['bays'][j]
                if ch == 's':
                    out.append((sd * (W2 - 0.7), base + 1.1, z, 0.6, 1.4))
                elif ch == 'w':
                    out.append((sd * (W2 - 0.6), base + 1.4, z, 0.3, 1.1))
            for f, row in enumerate(h['floors'][1:]):
                for j, ch in enumerate(row):
                    if ch in 'LBC':
                        out.append((sd * (W2 - 0.25), base + STOREY0 + f * STOREY + 1.45, h['bays'][j], 0.3, 0.9))
    return out


def warmth(P, L):
    X, Y, Z = P
    total = np.zeros_like(X)
    for (lx, ly, lz, s, r) in L:
        d2 = (X - lx) ** 2 + (Y - ly) ** 2 + (Z - lz) ** 2
        total += s / (1 + d2 / r ** 2) ** 1.4
    return total


# ---- shading: every subsample a ramp and a step, or a colour of its own

def shade_static(g, art):
    """Returns (ramp index or EMIT, step, emitted rgb, warmth) per subsample."""
    shape = g.Z.shape
    ramp = np.full(shape, EMIT)
    step = np.zeros(shape)
    emit = np.zeros(shape + (3,))
    Z = np.where(np.isfinite(g.Z), g.Z, 1e3)
    P = (g.dx * Z, E + g.dy * Z, Z)
    warm = warmth(P, lights(g.H))
    sky = g.kind == KIND['sky']
    emit[sky] = sky_image(art)[sky]
    # the lane: snow, trodden down the middle to the cobbles, banked against the walls, warm under the windows
    m = g.kind == KIND['floor']
    X, Zf = g.ua[m], g.ub[m]
    n1 = noise2(X * 2.4, Zf * 1.1, 11)
    wig = X - 0.3 * np.sin(Zf * 0.38 + 0.6)
    path = np.clip(1.0 - np.abs(wig) / 0.95, 0, 1)
    bank = np.clip((np.abs(X) - (W2 - 0.55 - 0.3 * noise2(Zf * 0.9, 1.0, 3))) / 0.25, 0, 1)
    st = 2.9 + 0.5 * n1 - 0.6 * path + 1.4 * bank
    r = np.full(X.shape, SNOW)
    cob = np.zeros(X.shape, bool)                       # trodden snow, no stones showing: they read as a ladder
    r[cob] = GREY
    st[cob] = 3.0 + 0.5 * n1[cob]
    ramp[m] = r
    step[m] = st + np.where(cob, 2.4, 3.4) * warm[m]
    for sd in (-1, 1):
        for i, h in enumerate(g.H[sd]):
            mine = (g.side == sd) & (g.hid == i)
            m = (g.kind == KIND['wall']) & mine
            if m.any():
                facade(m, g.ua[m], g.ub[m], h, i, ramp, step, emit, warm)
            m = (g.kind == KIND['roof']) & mine
            if m.any():
                ramp[m] = SNOW
                step[m] = 5.0 + 0.6 * noise2(g.ua[m] * 1.5, g.ub[m] * 3.0, 7 + i) + 1.5 * warm[m]
            m = (g.kind == KIND['dormer']) & mine
            if m.any():
                dormer(m, g.ua[m], g.ub[m], g.extra[m], h, i, ramp, step, emit)
            m = (g.kind == KIND['gable']) & mine
            if m.any():
                u, b, below = g.ua[m], g.ub[m], g.extra[m]
                r = np.full(u.shape, h['stone'])
                st = 2.0 + 0.4 * noise2(u * 3, b * 3, 5 + i)
                cope = (below >= 0) & (below < 0.3)
                capt = (below < 0) & (b > h['h'] + ROOF_T * ROOF_D + 0.8)
                r[cope | capt] = SNOW
                st[cope | capt] = 5.2
                ramp[m] = r
                step[m] = st + 1.2 * warm[m]
    cliff(g, art, ramp, step, emit)
    return ramp, step, emit, warm


def cobbles(X, Z):
    """Rounded setts in uneven courses: 1 in the middle of a stone, 0 at its joints."""
    row = np.floor(Z / 0.42)
    off = noise2(row * 3.1, 0.5, 41) * 0.9
    u = (X + off) / (0.36 + 0.12 * noise2(row * 1.7, 2.0, 42))
    fu = u - np.floor(u)
    fz = Z / 0.42 - row
    return np.minimum(np.minimum(fu, 1 - fu), np.minimum(fz, 1 - fz)) * 3.2


def glass(a, v, cols, rows, seed, level=1.0):
    """A lit window's glass: a pale core, amber round it, soft mullions between cols x rows panes. a in -1..1 across,
    v in 0..1 up. The mullions are only a step or two darker than the glass, never dark bars."""
    core = np.clip(1 - np.hypot(a * 0.75, (v - 0.42) * 1.25), 0, 1)
    st = 6.0 + 3.4 * core + 0.35 * math.sin(seed * 2.3)
    pa = (a + 1) / 2 * cols
    pv = v * rows
    mull = (np.abs(pa - np.round(pa)) < 0.13 * cols / 2) & (np.round(pa) > 0) & (np.round(pa) < cols)
    mull |= (np.abs(pv - np.round(pv)) < 0.1 * rows / 2) & (np.round(pv) > 0) & (np.round(pv) < rows)
    st = st - 1.7 * mull
    st = st * level + 1.5 * (1 - level)
    return ramp_rgb(np.full(a.shape, WIN), st)


def facade(m, z, b, h, idx, ramp, step, emit, warm):
    """The stone front of one house on the lane: windows with shutters and snowy sills, shop windows, doors."""
    course = np.floor(b / 0.34)
    blk = z / (0.5 + 0.2 * noise2(course * 2.3, 0.3, 30 + idx)) + course * 0.47
    nb = noise2(np.floor(blk) * 1.7, course * 1.3, 31 + idx)
    st = 2.5 + 0.5 * nb - 0.3 * (((blk % 1) < 0.07) | ((b / 0.34) % 1 < 0.09))
    edge = np.minimum(z - h['z0'], h['z1'] - z) < 0.5
    st = st + 0.55 * (edge & ((np.floor(b / 0.5) % 2) == 0))
    r = np.full(z.shape, h['stone'])
    e = np.zeros(z.shape + (3,))
    em = np.zeros(z.shape, bool)
    paint = h['paint']
    rim = b > h['h']
    for f, row in enumerate(h['floors']):
        y0 = 0.0 if f == 0 else STOREY0 + (f - 1) * STOREY
        for j, ch in enumerate(row):
            if ch == '.':
                continue
            zc = h['bays'][j]
            shop = f == 0 and ch == 's'
            if shop:
                w, lo, hi = 0.78, 0.5, 2.4
            elif f == 0 and ch == 'd':
                w, lo, hi = 0.5, 0.0, 2.3
            else:
                w, lo, hi = 0.42, y0 + 0.75, y0 + 2.2
            a = (z - zc) / w
            v = (b - lo) / (hi - lo)
            inside = (np.abs(a) <= 1) & (v >= 0) & (v <= 1)
            frame = (np.abs(a) <= 1.2) & (v >= -0.05) & (v <= 1.07) & ~inside
            if ch == 'd':
                r[frame] = paint
                st[frame] = 1.4
                fan = inside & (v > 0.85)
                door = inside & ~fan
                r[door] = paint
                st[door] = (2.5 + 0.7 * ((np.abs(a) < 0.7) & ((v * 2.4) % 1 > 0.2)))[door]
                em[fan] = True
                e[fan] = ramp_rgb(np.full(int(fan.sum()), WIN), np.full(int(fan.sum()), 6.5))
                # an iron lantern beside the door
                lant = (np.abs(z - zc - 0.95 * (1 if j % 2 == 0 else -1)) < 0.17) & (np.abs(b - 2.55) < 0.24)
                em[lant] = True
                e[lant] = ramp_rgb(np.full(int(lant.sum()), WIN), np.full(int(lant.sum()), 9.0))
                continue
            r[frame] = SNOW
            st[frame] = 3.0
            lit = ch in 'sLBC'
            if lit:
                em[inside] = True
                e[inside] = glass(a[inside], v[inside], 3 if shop else 2, 2 if shop else 3, idx * 7 + j + f * 3)
            else:
                r[inside] = BLUE
                st[inside] = 1.0 + 1.8 * v[inside] + 0.6 * (np.abs(a[inside] + v[inside] - 0.9) < 0.25)
            sill = (np.abs(a) <= 1.3) & (v < -0.05) & (v > -0.05 - 0.18 / (hi - lo))
            r[sill] = SNOW
            st[sill] = 6.0 + (1.2 if lit else 0)
            if not shop:
                sh = (np.abs(a) > 1.2) & (np.abs(a) <= 2.25) & (v >= 0) & (v <= 1)
                r[sh] = paint
                st[sh] = 2.5 + 0.6 * ((v[sh] * 5) % 1 > 0.55)
            if ch == 'B':
                band = (np.abs(a) <= 2.5) & (v >= -0.12) & (v <= 0.42)
                bars = band & ((((z - zc) / 0.15) % 1 < 0.4) | (v < -0.04) | (v > 0.36))
                r[bars] = IRON
                st[bars] = 1.3
                top = (np.abs(a) <= 2.5) & (v > 0.42) & (v <= 0.5)
                r[top] = SNOW
                st[top] = 6.0
    r[rim] = SNOW
    st[rim] = 4.6 + 0.8 * ((b[rim] - h['h']) / RIM)
    ramp[m] = np.where(em, EMIT, r)
    step[m] = st + 3.2 * warm[m]
    emit[m] = e


def dormer(m, a, b, top, h, idx, ramp, step, emit):
    """A dormer's front: painted boards, a small lit window, a cap of snow on its little gable."""
    r = np.full(a.shape, h['paint'])
    st = np.full(a.shape, 2.2)
    cap = top < 0.34
    r[cap] = SNOW
    st[cap] = 5.6
    win = (np.abs(a) < 0.36) & (b > 0.12) & (b < 1.0)
    e = np.zeros(a.shape + (3,))
    e[win] = glass(a[win] / 0.36, (b[win] - 0.12) / 0.88, 2, 2, idx + 11)
    ramp[m] = np.where(win, EMIT, r)
    step[m] = st
    emit[m] = e


def cliff(g, art, ramp, step, emit):
    """The cliff above the lane's end: dark rock, a crest of snow, a few long ledges of snow; and the house that
    closes the lane, facing us with its lit windows and a door."""
    m = g.kind == KIND['cliff']
    X, Y = g.ua[m], g.ub[m]
    top = cliff_top(X, art)
    n1 = noise2(X * 0.9, Y * 0.7, 21)
    n2 = noise2(X * 2.6, Y * 1.6, 23)
    # a snowy slope, blue in the dusk, crossed by a few thin broken strata of dark rock that slant down to the right
    rock = np.zeros(X.shape, bool)
    for k, (y0, tilt, x0, x1) in enumerate(((0.30, -0.22, -9.0, 1.5), (0.52, -0.16, -3.0, 9.0), (0.74, -0.25, -9.0, -1.0),
                                            (0.12, -0.12, 0.5, 9.0))):
        yl = floor_y(ZCLIFF) + (top - floor_y(ZCLIFF)) * y0 + tilt * X
        rock |= (np.abs(Y - yl) < 0.22 + 0.18 * n2) & (X > x0) & (X < x1) & (noise2(X * 0.9, k * 7.0, 26) > 0.28)
    r = np.where(rock, ROCK, SNOW)
    st = np.where(rock, 1.4 + 0.8 * n2, 2.7 + 0.8 * n1 + 0.3 * n2)
    # the rampart along its top, stone, with snow on its coping and lamps along it
    wall = Y > top - 0.9
    r[wall] = GREY
    st[wall] = 2.6 + 0.5 * n2[wall]
    cope = Y > top - 0.22
    r[cope] = SNOW
    st[cope] = 5.6
    lamp = (np.abs(((X + 0.9) / 2.6) % 1 - 0.5) < 0.09) & (np.abs(Y - (top - 1.25)) < 0.22)
    e = np.zeros(X.shape + (3,))
    e[lamp] = ramp_rgb(np.full(int(lamp.sum()), WIN), np.full(int(lamp.sum()), 8.6))
    # lamplight pooled on the snow under each lamp
    pool = np.clip(1 - np.hypot(((X + 0.9) / 2.6 % 1 - 0.5) * 2.6, (Y - (top - 2.0)) * 0.9) / 1.4, 0, 1)
    st = st + 2.0 * pool * ~wall
    ramp[m] = np.where(lamp, EMIT, r)
    step[m] = st
    emit[m] = e
    m = g.kind == KIND['end']
    X, b, below = g.ua[m], g.ub[m], g.extra[m]
    h = dict(z0=-99, z1=99, h=END_H, stone=HONEY, paint=RED, bays=[-1.6, 0.3, 2.2], floors=['sds', 'LLL', 'LDL'])
    r = np.full(X.shape, HONEY)
    st = np.zeros(X.shape)
    e = np.zeros(X.shape + (3,))
    sub_r, sub_s, sub_e = r.copy(), st.copy(), e.copy()
    facade(np.ones(X.shape, bool), X, b, h, 9, sub_r, sub_s, sub_e, np.full(X.shape, 0.15))
    chim = b > END_H + RIM
    sub_r[chim] = HONEY
    sub_s[chim] = 2.2
    cap = chim & (below < 0.3)
    sub_r[cap] = SNOW
    sub_s[cap] = 5.4
    ramp[m] = sub_r
    step[m] = sub_s
    emit[m] = sub_e


def noise2(x, y, seed):
    """Smooth value noise in 0..1 over arrays."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)

    def h(i, j):
        v = np.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    a, b, c, d = h(x0, y0), h(x0 + 1, y0), h(x0, y0 + 1), h(x0 + 1, y0 + 1)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def ramp_rgb(r, st):
    st = np.clip(st, 0, 10)
    i = np.minimum(np.floor(st).astype(int), 9)
    t = (st - i)[..., None]
    return TABLE[r, i] * (1 - t) + TABLE[r, i + 1] * t


# ---- the sky and the château above the cliff

def sky_image(art):
    """The sky at subsample size, with the château standing on the cliff."""
    rows = np.array([rgb(pk.sky_at(SKY[art], 0, y)) for y in range(N)], float)
    im = np.repeat(rows[:, None, :], N, axis=1)
    chateau(im, art)
    return np.repeat(np.repeat(im, SS, axis=0), SS, axis=1)


def rc(r, st):
    return ramp_rgb(np.array(RID[r]), np.array(float(st)))


def chateau(im, art):
    """A great hotel-château of our own on the clifftop, floodlit: brick wings under steep green copper roofs dusted
    with snow, a tall central tower with a pyramid roof to a fine tip, pointed turrets, rows of gold windows."""
    rows = CHATEAU[art]
    x0 = 32 - len(rows[0]) // 2 + (0 if art else -1)
    base = int(round(cliff_row(32, art))) + 1
    y0 = base - len(rows)
    legend = {'k': rc('qc_pc_copper', 1.6), 'c': rc('qc_pc_copper', 3.6), 'C': rc('qc_pc_copper', 6.2),
              's': rc('qc_pc_snow', 6.0), 'S': rc('qc_pc_snow', 8.4), 'b': rc('qc_pc_brick', 3.0),
              'B': rc('qc_pc_brick', 5.2), 'w': rc('qc_pc_window', 6.8), 'W': rc('qc_pc_window', 8.8),
              't': rc('qc_pc_copper', 2.6)}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend and 0 <= y0 + j < N:
                im[y0 + j, x0 + i] = legend[ch]


CHATEAU = {
    False: ['..........k..........',
            '.........kC..........',
            '..k......kCc......k..',
            '.kC.....kCCcc....kC..',
            '.kC.....bWBWb....kC..',
            'sSssssssbBbBbsssssSs.',
            'cCccccCcbBbBbcCcccCck',
            'BwBwBwbBbBbBbBwbwBwbB',
            'bBbbBbbbbbbbbbbbBbbbb'],
    True: ['...............k...............',
           '..............kC...............',
           '..............kCc..............',
           '.............kCCc..............',
           '.............kCCcc.............',
           '...k........kCSCcc........k....',
           '..kC........kCCCcc.......kC....',
           '..kCc......kCCCcccc......kCc...',
           '..kCc......bWbWbWbb......kCc...',
           '..bBb......bBbBbBbb......bBb...',
           '..bWb.ssssSbWbWbWbbSssss.bWb...',
           '.sSssSCCCCCbBbBbBbbCCCCcSssSs..',
           'kCCcCCCcccCbWbWbWbbCcccCCcCCck.',
           'kCCcccCcccCbBbBbBbbCcccCcccCck.',
           'bBwBwBwBwBwbWbWbWbbBwBwBwBwBwbb',
           'bBBbBBbBBbBbBbBbBbbBBbBBbBBbBbb',
           'bBwBwBwBwBwbWbWbWbbBwBwBwBwBwbb',
           'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'],
}


def compose(ramp, step, emit):
    out = emit.copy()
    m = ramp >= 0
    out[m] = ramp_rgb(ramp[m], step[m])
    return out


def down(im):
    return im.reshape(N, SS, N, SS, 3).mean(axis=(1, 3))


# ---- the strings of lights across the lane

# (side, z, height above the lane there) of each fixing, in order: the strings zigzag from wall to wall
# three garlands across the lane between the houses' upper floors, below the clock's sky on the face; the art
# version's hang a little higher and nearer
FIXINGS = {False: [((-1, 10.8, 4.6), (1, 11.6, 4.6)), ((-1, 14.6, 4.6), (1, 15.4, 4.6)), ((-1, 19.6, 4.6), (1, 20.4, 4.6))],
           True: [((-1, 6.4, 6.2), (1, 7.2, 6.2)), ((-1, 10.8, 5.6), (1, 11.6, 5.6)), ((-1, 15.6, 5.2), (1, 16.4, 5.2))]}
SAG = 0.75
BULB_GAP = 0.72


def strings(k, art):
    """Each string as a list of world points, swaying a little in a breath of wind: the middle of each swings up the
    lane and back once a loop, at its own time."""
    out = []
    for i, ((s0, z0, h0), (s1, z1, h1)) in enumerate(FIXINGS[art]):
        sw = math.sin(2 * math.pi * (beat(k) / 32 + i * 0.27))
        pts = []
        n = 40
        for j in range(n + 1):
            t = j / n
            bow = 4 * t * (1 - t)
            x = s0 * W2 + (s1 - s0) * W2 * t
            z = z0 + (z1 - z0) * t + 0.3 * sw * bow
            y = floor_y(z0) + h0 + (floor_y(z1) + h1 - floor_y(z0) - h0) * t - SAG * bow - 0.06 * sw * sw * bow
            pts.append((x, y, z))
        out.append(pts)
    return out


def bulbs_of(pts):
    """Bulbs every BULB_GAP metres along a string."""
    out, acc = [], BULB_GAP / 2
    for p0, p1 in zip(pts, pts[1:]):
        d = math.dist(p0, p1)
        while acc <= d:
            t = acc / d
            out.append(tuple(p0[q] + (p1[q] - p0[q]) * t for q in range(3)))
            acc += BULB_GAP
        acc -= d
    return out


WIRE = np.array(rgb('#2A1C3A'), float)
BULB = np.array(rgb('#FFE6A0'), float)
BULB_HOT = np.array(rgb('#FFF8DC'), float)
HALO = np.array(rgb('#FFB060'), float)


def lay_strings(im, k, art):
    """Draw the strings into a subsample image: the wire thin and soft, the bulbs steady. A bulb keeps its place at
    rest and moves only by whole pixels as the wire swings, so it never dims or flickers."""
    S = SS
    for pts, pts0 in zip(strings(k, art), strings(0, art)):
        scr = [project(*p) for p in pts]
        for (x0, y0), (x1, y1) in zip(scr, scr[1:]):
            for t in np.linspace(0, 1, 6, endpoint=False):
                x, y = (x0 + (x1 - x0) * t) * S, (y0 + (y1 - y0) * t) * S
                xi, yi = int(x), int(y)
                for yy in (yi, yi + 1):
                    if 0 <= xi < N * S and 0 <= yy < N * S:
                        im[yy, xi] += (WIRE - im[yy, xi]) * 0.6
        b_now, b_rest = bulbs_of(pts), bulbs_of(pts0)
        for p, p0 in zip(b_now, b_rest):
            bx0, by0 = project(*p0)
            bx, by = project(*p)
            sx, sy = bx0 + round(bx - bx0), by0 + round(by - by0)
            rad = min(1.15, max(0.45, 0.14 * F / p[2]))      # smaller with distance
            halo_r = rad * 2.6
            for yy in range(int((sy - halo_r) * S), int((sy + halo_r) * S) + 1):
                for xx in range(int((sx - halo_r) * S), int((sx + halo_r) * S) + 1):
                    if not (0 <= xx < N * S and 0 <= yy < N * S):
                        continue
                    d = math.hypot((xx + 0.5) / S - sx, (yy + 0.5) / S - sy)
                    if d < rad:
                        im[yy, xx] = BULB_HOT if d < rad * 0.5 else BULB
                    elif d < halo_r:
                        im[yy, xx] += (HALO - im[yy, xx]) * 0.22 * (1 - (d - rad) / (halo_r - rad)) ** 1.5


_STATIC = {}


def static(art):
    if art not in _STATIC:
        g = geometry(art)
        _STATIC[art] = (g,) + shade_static(g, art)
    return _STATIC[art]


# ---- the story: two people come out of a side passage, walk up the lane towards us and go in at a door on a near
# house, which opens with a wash of warm light and closes behind them; the cat watches

DOOR_SIDE, DOOR_HOUSE, DOOR_Z = 1, 1, 7.2
IN_AT = 37         # the frame they step in through the door


def door_level(k):
    """The door: 0 shut, 1 wide open. It opens over six frames while the two wait in front of it, and closes over seven
    once they are in, so its light never flashes."""
    return pk.hold(k, FRAMES, (31, 37), (39, 46))


# the two walkers: (frame they come out of the passage, path as (x, z) points from it to the door)
WALKERS = [
    dict(start=3, path=[(-3.4, 13.0), (-1.9, 12.4), (0.8, 8.6), (2.1, 7.4)], coat='red', hat='gold'),
    dict(start=3, path=[(-3.4, 13.9), (-0.4, 13.2), (2.2, 9.6), (2.45, 8.5)], coat='teal', hat='cream'),
]
STEP = 0.4         # metres a step: one step each changing frame of the beat


def along_path(path, d):
    for (x0, z0), (x1, z1) in zip(path, path[1:]):
        L = math.hypot(x1 - x0, z1 - z0)
        if d <= L:
            t = d / L
            return x0 + (x1 - x0) * t, z0 + (z1 - z0) * t
        d -= L
    return None


def walker_at(w, k):
    """(x, z, pose) of a walker at frame k, or None while it is out of sight. It moves on the beat: one step on each of
    the two frames that change, none on the third; at the door it waits, standing, until it goes in."""
    if k < w['start'] or k >= IN_AT:
        return None
    n = beat(k) - beat(w['start'])
    p = along_path(w['path'], n * STEP)
    if p is None:
        return w['path'][-1][0], w['path'][-1][1], 'b'
    return p[0], p[1], 'ab'[n // 2 % 2]                  # a stride lasts two steps


def prints(art):
    """Every footprint the walkers leave: (x, z, frame made)."""
    out = []
    for w in WALKERS:
        for k in range(w['start'], IN_AT):
            if k % 3 == 2:
                continue
            n = beat(k) - beat(w['start'])
            p = along_path(w['path'], n * STEP)
            if p is None:
                break
            out.append((p[0] + (0.1 if n % 2 else -0.1), p[1], k))
    return out


def print_strength(made, k):
    """A footprint is sharp when made and fills with snow again before the loop ends."""
    if k < made:
        return 0.0
    a, b = made + 8, min(FRAMES - 2, made + 20)
    return 1.0 - smoothstep((k - a) / max(1, b - a))


COATS = {'red': ('#C83848', '#8A2240'), 'teal': ('#2E8C8C', '#1C5C68')}
HATS = {'cream': '#F4E6D0', 'gold': '#F0B040'}
SKIN, HAIR, DENIM, BOOT = '#E8A888', '#3A2430', '#2A2C58', '#1A1630'

# people walking toward us, by height in pixels; T hat, f face, h hair, C coat, c its shade, L trousers, s boots
PEOPLE = {
    6: {'a': ['.T.', '.f.', 'CCc', 'fCc', 'L.L', 's..'],
        'b': ['.T.', '.f.', 'CCc', 'CCf', 'L.L', '..s']},
    8: {'a': ['.TT.', '.ff.', 'cCCc', 'cCCc', 'fCCc', '.LL.', '.LL.', '.s..'],
        'b': ['.TT.', '.ff.', 'cCCc', 'cCCc', 'cCCf', '.LL.', '.LL.', '..s.']},
    10: {'a': ['.TT.', 'TTTT', '.hf.', '.ff.', 'cCCc', 'cCCc', 'fCCc', '.CC.', '.LL.', '.s.L'],
         'b': ['.TT.', 'TTTT', '.hf.', '.ff.', 'cCCc', 'cCCc', 'cCCf', '.CC.', '.LL.', '.L.s']},
    12: {'a': ['..T..', '.TTT.', '.TTT.', '.hff.', '.fff.', 'cCCCc', 'cCCCc', 'fCCCc', '.CCC.', '.L.L.', '.L.s.', '.s...'],
         'b': ['..T..', '.TTT.', '.TTT.', '.hff.', '.fff.', 'cCCCc', 'cCCCc', 'cCCCf', '.CCC.', '.L.L.', '.s.L.', '...s.']},
}


def lay_walkers(im, k, art):
    """Draw the walkers, the farther first, each standing on the snow where its feet are, hidden by any wall nearer
    than it (so they come out from behind the corner of the passage)."""
    depth = static(art)[0].Z[SS // 2::SS, SS // 2::SS]
    found = []
    for w in WALKERS:
        p = walker_at(w, k)
        if p is not None:
            found.append((p, w))
    for (x, z, pose), w in sorted(found, key=lambda q: -q[0][1]):
        fx, fy = project(x, floor_y(z), z)
        hpx = 1.7 * F / z
        size = min(PEOPLE, key=lambda q: abs(q - hpx))
        rows = PEOPLE[size][pose]
        coat, shade = COATS[w['coat']]
        legend = {'T': HATS[w['hat']], 'f': SKIN, 'h': HAIR, 'C': coat, 'c': shade, 'L': DENIM, 's': BOOT}
        x0 = int(round(fx - len(rows[0]) / 2))
        y0 = int(round(fy)) - len(rows)
        lit = 0.35 * door_level(k) * max(0.0, 1 - math.hypot(x - W2, z - DOOR_Z) / 3)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend and 0 <= x0 + i < N and 0 <= y0 + j < N and depth[y0 + j, x0 + i] > z - 0.4:
                    im[y0 + j, x0 + i] = np.array(rgb(mix(legend[ch], '#FFC070', lit)), float)
        # a soft shadow on the snow at its feet
        for i in range(len(rows[0]) + 1):
            q = (x0 + i, y0 + len(rows))
            if 0 <= q[0] < N and 0 <= q[1] < N and depth[q[1], q[0]] > z - 0.4:
                im[q[1], q[0]] = im[q[1], q[0]] * 0.86


# the cat: a dark shape against the amber of its window, sitting on the sill; k body, e an ear
CAT = {'side': ['.k...', 'kkk..', 'kkk..', '.kk..', '.kkk.', 'kkkkk'],
       'turn': ['k.k..', 'kkk..', 'kkk..', '.kk..', '.kkk.', 'kkkkk'],
       'flick': ['.k...', 'kkk..', 'kkk..', '.kk.k', '.kkkk', 'kkkk.']}
CAT_Z = 4.5        # in the left-hand near house's upper window, facing into the lane


def cat_pose(k):
    if 12 <= k < 30:
        return 'flick' if 19 <= k < 23 else 'turn'
    return 'side'


def lay_cat(im, k):
    x, y = project(-W2, floor_y(0) + STOREY0 + 0.75, CAT_Z)
    rows = [r[::-1] for r in CAT[cat_pose(k)]]
    x0, y0 = int(round(x)) - 2, int(round(y)) - len(rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 'k':
                im[y0 + j, x0 + i] = np.array(rgb('#3A1A3A'), float)


# ---- iron on the near walls: a blank hanging sign on its bracket, and a lantern

def lay_iron(im):
    """A blank board hanging from a scrolled iron bracket on the right-hand near house, snow on its top edge, and an
    iron lantern on the left-hand one, its light warm on the stone round it."""
    iron, board, edge, snow = (np.array(rgb(c), float) for c in ('#1C1630', '#5A2A3C', '#3A1A30', '#D8D0F0'))
    z, y_arm = 5.0, 3.15
    xa, ya = project(W2, y_arm, z)
    xb, _ = project(W2 - 0.8, y_arm, z)
    for x in range(int(round(xb)), int(round(xa)) + 1):
        im[int(round(ya)), x] = iron
    im[int(round(ya)) + 1, int(round(xa)) - 1] = iron                   # the scroll under the arm
    x0, top = project(W2 - 0.72, y_arm - 0.12, z)
    x1, bot = project(W2 - 0.2, y_arm - 0.7, z)
    t, b, l, r = (int(round(v)) for v in (top, bot, x0, x1))
    for y in range(t, b + 1):
        for x in range(l, r + 1):
            if y in (t, b) and x in (l, r):
                continue
            im[y, x] = snow if y == t else (edge if x in (l, r) else board)
    lx, ly = project(-W2 + 0.25, 2.75, 5.3)
    lx, ly = int(round(lx)), int(round(ly))
    for y in range(ly - 4, ly + 5):
        for x in range(lx - 3, lx + 5):
            d = math.hypot(x - lx - 0.5, (y - ly + 0.5) * 0.8)
            if 1.6 < d < 4.5 and 0 <= x < N:
                im[y, x] += (np.array(rgb('#FFB060'), float) - im[y, x]) * 0.18 * (1 - (d - 1.6) / 2.9)
    for (dx_, dy_), c in (((0, -2), '#1C1630'), ((1, -2), '#1C1630'), ((0, -1), '#FFE6A0'), ((1, -1), '#FFC060'),
                          ((0, 0), '#FFB050'), ((1, 0), '#F09040'), ((0, 1), '#1C1630'), ((1, 1), '#1C1630')):
        im[ly + dy_, lx + dx_] = np.array(rgb(c), float)


# ---- snow falling: slow, sparse flakes at two depths, never over the clock's sky on the face

def flakes(depth):
    rnd = random.Random(61 + depth)
    period, count = ((24, 15), (40, 7))[depth]
    return [((i + .8 * rnd.random()) * N / count, rnd.random(), rnd.uniform(.8, 2.0), rnd.random(), period)
            for i in range(count)]


FLAKES = [flakes(0), flakes(1)]


def still_fade(x, y, art):
    """1, or on the face fading to 0 over four pixels towards the clock's still space (x 10-54 above row 28)."""
    if art:
        return 1.0
    side = max(0, 9 - x, x - 55)
    return min(1.0, max(side / 4, (y - 27) / 4 if y > 27 else 0))


def lay_snow(im, k, depth, art):
    for x0, ph, sway, sp, period in FLAKES[depth]:
        y = (ph + k / FRAMES) * period - period
        while y < N + 2:
            x = x0 + sway * math.sin(2 * math.pi * (y / 40 + sp))
            rows = ['o'] if depth == 0 else (['oo', 'o.'], ['o', 'o'], ['oo'])[int(x0) % 3]
            for (qx, qy), (_, a) in pk.part_cover(rows, {'o': '#FFFFFF'}, x % N, y).items():
                c = np.array(rgb('#A8B0E8' if depth == 0 else '#E4E4F8'), float)
                a = a * (.55 if depth == 0 else .85) * still_fade(qx, qy, art)
                if a > 0:
                    im[qy, qx] += (c - im[qy, qx]) * a
            y += period


# ---- a frame

_DOOR = {}
GOLD = np.array(rgb('#FFC878'), float)


def door_fields(art):
    """Where the story door's opening is, which way it opens, and how its light falls on the snow and walls."""
    if art in _DOOR:
        return _DOOR[art]
    g = static(art)[0]
    Z = np.where(np.isfinite(g.Z), g.Z, 1e3)
    X = g.dx * Z
    base = floor_y(g.H[DOOR_SIDE][DOOR_HOUSE]['z0'])
    opening = (g.kind == KIND['wall']) & (g.side == DOOR_SIDE) & (g.hid == DOOR_HOUSE) & \
        (np.abs(g.ua - DOOR_Z) <= 0.5) & (g.ub - base <= 0.85 * 2.3)
    across = -(g.ua - DOOR_Z) / 0.5
    # the wash: a fan of light thrown across the lane from the doorway, strongest straight out of it
    dxl, dzl = DOOR_SIDE * W2 - X, Z - DOOR_Z
    d = np.hypot(dxl, dzl)
    fan = np.clip(1 - np.abs(dzl) / (0.9 + 0.8 * np.abs(dxl)), 0, 1) ** 0.7
    wash = 6.0 * fan / (1 + (d / 3.0) ** 2) ** 1.2
    wash = np.where(g.kind == KIND['floor'], wash, 0.35 * wash * (g.kind == KIND['wall'])) * (d < 6)
    if not art:                                         # nothing changes beside the clock
        px, py = np.floor(g.PX).astype(int), np.floor(g.PY).astype(int)
        wash = np.where((px >= 10) & (px <= 54) & (py <= 27), 0.0, wash)
    _DOOR[art] = (opening, across, wash)
    return _DOOR[art]


def frame(k, art):
    set_view(art)
    g, ramp, step, emit, warm = static(art)
    opening, across, wash = door_fields(art)
    lv = door_level(k)
    st = step + lv * wash
    fl = g.kind == KIND['floor']
    for (x, z, made) in prints(art):
        a = print_strength(made, k)
        if a <= 0:
            continue
        near = fl & (np.abs(g.ua - x) < 0.25) & (np.abs(g.ub - z) < 0.4)
        if near.any():
            d = np.hypot((g.ua[near] - x) / 0.13, (g.ub[near] - z) / 0.3)
            st[near] -= 1.5 * a * np.clip(1.2 - d, 0, 1)
    im = compose(ramp, st, emit)
    if lv > 0:
        im += (GOLD - im) * np.clip(lv * wash * 0.14, 0, 0.72)[..., None]
        inside = opening & (across < -1 + 2 * lv)
        glow = ramp_rgb(np.full(int(inside.sum()), WIN), np.full(int(inside.sum()), 6.0 + 3.5 * lv))
        im[inside] = glow
    lay_strings(im, k, art)
    im = down(im)
    lay_iron(im)
    lay_cat(im, k)
    lay_snow(im, k, 0, art)
    lay_walkers(im, k, art)
    lay_snow(im, k, 1, art)
    return im


def calm_blinks(film):
    """Hold the few pixels whose light peaks again within 0.8 s (a walker's edge in front of the lit doorway, a bulb's
    halo as its wire swings): through the dip between two such peaks the pixel keeps the first peak's colour, so it
    lights once instead of twice, and nothing turns to a blur. The margin is wide because the colour fit can flatten a
    rising plateau and move a peak. Returns the pixels it held."""
    L = pk.lightness(film)
    held = set()
    for y, x in zip(*np.nonzero(np.ptp(L, axis=0) >= 8)):
        for _ in range(12):
            pairs = []
            for seq in (L[:, y, x], np.round(L[:, y, x] / 3) * 3):
                i0 = int(np.argmin(seq))
                peaks = sorted((i0 + s) % FRAMES for s in pk._peaks(seq, 6.0))
                if len(peaks) >= 2:
                    pairs += [(a, b) for a, b in zip(peaks, peaks[1:] + [peaks[0] + FRAMES]) if b - a < 5]
            if not pairs:
                break
            a, b = pairs[0]
            for k in range(a + 1, b + 1):
                film[k % FRAMES, y, x] = film[a % FRAMES, y, x]
            L[:, y, x] = pk.lightness(film[:, y:y + 1, x:x + 1])[:, 0, 0]
            held.add((int(x), int(y)))
    return held


def paint(v):
    film = np.stack([np.clip(frame(k, v.art), 0, 255) for k in range(FRAMES)])
    print('art' if v.art else 'face', 'held:', len(calm_blinks(film)), 'px')
    film = film.round()
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film], 'lane')


if __name__ == '__main__':
    keep = {pk.sky_at(SKY[False], 0, y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': SKY[False][:5]}, keep=keep)
    pk.finish(problems, code)
