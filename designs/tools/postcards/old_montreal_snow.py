"""old-montreal-snow: Old Montréal, a design of the Québec series.

The picture. Early evening in a wide street of Old Montréal of our own, seen from across it at head height. A row of
grand grey-limestone commercial buildings of the 19th century runs across the panel: four tall fronts of unlike
height, each with an arcade of tall arched windows on its ground floor, upper storeys of arched and square-headed
windows under snowy hoods, iron balconies and a heavy cornice laden with snow, and a dark carriage arch in one of
them. Some windows glow warm, most hold the blue of the evening; no two lit side by side at one height. Iron lamp
posts with warm lanterns stand along the far kerb, each lighting a pool on the snowy pavement and the stone behind
it. The street is trodden snow with the cobbles showing through in the ruts; a bank of snow lies along our own kerb.
Above the cornices, a strip of deep evening blue with the last rose low over the roofs. No signs, no names, no
lettering, no flags, no church towers, no crosses.

Something alive. A dark bay horse, whole and seen from the side, with a pale blanket on its back, walks across the
street pulling a simple dark open sleigh with a warm lamp; on it sits a tiny modern driver in a teal parka and a
mustard toque. The horse's breath puffs in the cold. A pedestrian in a rust coat and a cream toque stands under a
lamp, watching, and walks on. Snow falls softly.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): every mover changes on two
frames of three and holds on the third. Frame 0: the horse's head and forelegs come in from the left; the pedestrian
stands under the right-hand lamp. The horse walks across, 3 px a step, its four-pose walk cycling and its breath
puffing with each stride; the sleigh's lamp swings on its hook and its light slides over the snow beside the
runners. As the horse nears, the pedestrian walks on to the right and out of the picture ahead of it. Behind the
sleigh a window in the arcade warms through rose to amber. The sleigh leaves on the right (frame 40); its runners'
tracks and hoof prints soften in the falling snow and are gone by the loop's end, the window dims again, and a
pedestrian steps out of the carriage arch and walks to the lamp, where frame 0 finds them.

How it is drawn. The façades are flat fronts across the panel, painted in ramp steps (stone, snow, glass, iron), with
a warmth field from the lanterns and the lit windows added to each surface's step, so lamplight on grey stone and
blue snow passes through rose to honey and never greys. Street, horse, sleigh and people stand in one perspective
(eye at 1.6 m, the fronts 20 m off at 2 px a metre, the horse 8 m off at 5 px a metre). The horse, the sleigh and the
walker are hand-drawn sprites placed at whole pixels. Everything that changes slowly (the window, the tracks) steps on
the beat as well, so a pixel holds still through each held frame and nothing peaks twice within 0.6 s; a flake is
left out wherever the street itself changes within three frames.

The face. The clock and the date sit on the still blue sky. The face's fronts stand lower (two storeys between
x 10 and 54, their snow caps at rows 25-26), with tall fronts only in the side columns; nothing changes at x 10-54
above row 28, and the snow falls only outside that space. The art version shows the full four-storey fronts and snows
everywhere.

The qc_oldmtl_ ramps are this picture's share of the Québec series' light (qc_dusk, qc_snow, qc_window, qc_lamp, from
dufferin_slide.py): grey limestone, blue-white street snow, dark glass, iron, cobbles.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'old-montreal-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Old Montréal", "category": "creative",
        "description": "A dark horse pulls an open sleigh past grand grey-stone fronts in Old Montréal on a snowy "
                       "evening, lamps glowing and snow falling. #montreal #snow #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light (as in dufferin_slide.py), and this picture's own materials

pk.register_ramps({
    # the dusk sky, overhead to the horizon: deep blue, violet, rose, gold
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    # snow: blue shade, lilac, pink in the dusk light, cream, warm white
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    # a lit window: deep rose when dim, through amber to a pale gold core
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    # lamplight: what a lamp's warmth tints toward, and its globe
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
    # grey limestone: blue in the evening shade, blue-grey, rose-grey, honey under the lamps
    'qc_oldmtl_stone': pk.make_ramp(['#15183C', '#272B58', '#3C4072', '#585C88', '#7C7A96', '#A68E96',
                                     '#D0A68E', '#F2CC9C']),
    # the street's snow: deep blue in the ruts, blue-white, pale, warm cream where a lamp falls
    'qc_oldmtl_snow': pk.make_ramp(['#1C2668', '#34489A', '#5C74C2', '#8EA6DE', '#BCCCEE', '#E2E6F6',
                                    '#FFE6CC']),
    # dark glass holding the evening's blue
    'qc_oldmtl_glass': pk.make_ramp(['#0C1036', '#141A4C', '#1E2866', '#2E3C82', '#4C5C9E', '#7C84B8']),
    # cobbles showing through the snow
    'qc_oldmtl_cobble': pk.make_ramp(['#10102C', '#1E1C3A', '#302A4A', '#46385A', '#62506A', '#8A6E76']),
    # wrought iron: lamp posts, balconies
    'qc_oldmtl_iron': pk.make_ramp(['#06061A', '#0E0E28', '#1A1838', '#2C2448', '#46344E', '#6E4C54']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


STEPS = beat(FRAMES - 1) + 1    # 32 beat steps a loop

# ---- layout: rows per version

FOOT = {True: 43, False: 48}     # the row the fronts stand on (the far pavement's back edge)


def ground(art):
    """The row the horse's hooves and the sleigh's runners stand on (8 m off)."""
    return FOOT[art] + 5


# Each front: x0, x1 inclusive, its upper storeys (art, face), its stone's base step, its ground-floor bays (a string:
# 'L' lit arch, 'D' dark arch, 'P' the carriage arch, 'S' the arch whose light comes on), and its upper windows a
# storey ('L' lit, 'D' dark, 'B' dark behind an iron balcony), from the lowest storey up.
FRONTS = {
    True: [
        dict(x0=-2, x1=15, ups=2, uh=8, tone=3.5, bays='DLD', arch='all',
             rows=['DLD', 'DDL']),
        dict(x0=16, x1=36, ups=3, uh=7, tone=4.5, bays='DLDD', arch='all', parapet=True,
             rows=['DBDD', 'DDLD', 'LDDD']),
        dict(x0=37, x1=50, ups=2, uh=7, tone=3.0, bays='PS', arch='top',
             rows=['LD', 'DB']),
        dict(x0=51, x1=65, ups=3, uh=6, tone=3.9, bays='DDL', arch=False,
             rows=['DDD', 'LDD', 'DDL']),
    ],
    False: [
        dict(x0=-2, x1=9, ups=4, uh=7, tone=3.5, bays='LD', arch='all',
             rows=['DL', 'DD', 'LD', 'DD']),
        dict(x0=10, x1=31, ups=1, uh=7, tone=4.5, bays='DLDDD', arch='all',
             rows=['DDDDD']),
        dict(x0=32, x1=44, ups=1, uh=6, tone=3.0, bays='PS', arch=False,
             rows=['LD']),
        dict(x0=45, x1=53, ups=1, uh=7, tone=3.9, bays='DD', arch=False,
             rows=['DD']),
        dict(x0=54, x1=65, ups=4, uh=6, tone=3.7, bays='DD', arch=False,
             rows=['LD', 'DD', 'DL', 'DD']),
    ],
}
GROUND_H = 13      # the ground storey with its string course
UP_H = 7           # an upper storey, unless the front gives its own (uh)
LAMPS_X = {True: [12, 33, 53], False: [11, 29, 46]}

# ---- the sky

DUSK = pk.paint_kit.RAMPS['qc_dusk']
SKY = {True: [(0, '#141C5C'), (4, '#1E2470'), (8, '#3A3290'), (11, '#7A50A4'), (14, '#C46CA4'), (17, '#EC8E98')],
       False: [(0, '#121A58'), (16, '#1C226E'), (24, '#262A80'), (26, '#4A3A96'), (28, '#9A5CA8'),
               (30, '#E07E9E')]}


def sky_image(art):
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = col(pk.sky_at(SKY[art], 0, y))
    return im


# ---- the fronts

def front_top(f, art):
    return FOOT[art] - GROUND_H - f.get('uh', UP_H) * f['ups'] - 3


def bays_of(f, art):
    """The ground-floor openings of a front: [(x, w, kind)]."""
    w_all = f['x1'] - f['x0'] + 1
    n = len(f['bays'])
    out = []
    widths = [5 if c == 'P' else 4 for c in f['bays']]
    gap = (w_all - sum(widths)) / (n + 0.0)
    x = f['x0'] + gap / 2
    for c, w in zip(f['bays'], widths):
        out.append((int(round(x)), w, c))
        x += w + gap
    return out


def windows_of(f, art):
    """The upper windows: [(x, y_top, w, h, kind, arched)]."""
    out = []
    w_all = f['x1'] - f['x0'] + 1
    for j, row in enumerate(f['rows'][:f['ups']]):
        uh = f.get('uh', UP_H)
        base = FOOT[art] - GROUND_H - 1 - uh * j           # the sill's row
        n = len(row)
        gap = (w_all - 3 * n) / n
        x = f['x0'] + gap / 2
        for c in row:
            arched = f['arch'] == 'all' or (f['arch'] == 'top' and j == f['ups'] - 1)
            out.append((int(round(x)), base - (uh - 3), 3, uh - 3, c, arched))
            x += 3 + gap
    return out


class Canvas:
    """A panel painted as ramp steps (so warmth can be added later) or as fixed colours (lights)."""

    def __init__(self):
        self.ramp = np.full((N, N), '', dtype=object)
        self.step = np.zeros((N, N))
        self.fixed = {}
        self.warm_k = np.ones((N, N))     # how strongly the warmth field lifts each pixel

    def put(self, x, y, r, s, warm=1.0):
        if 0 <= x < N and 0 <= y < N:
            self.ramp[y, x] = r
            self.step[y, x] = s
            self.warm_k[y, x] = warm
            self.fixed.pop((x, y), None)

    def fix(self, x, y, c):
        if 0 <= x < N and 0 <= y < N:
            self.fixed[(x, y)] = col(c) if isinstance(c, str) else np.array(c, float)


def paint_front(cv, f, art, lit_spots):
    foot = FOOT[art]
    top = front_top(f, art)
    x0, x1 = f['x0'], f['x1']
    t = f['tone']
    for y in range(top + 1, foot + 1):
        for x in range(x0, x1 + 1):
            s = t + 0.35 * (pk.vnoise(x, y, 3.0, x0 + 11) - 0.5)
            if y >= foot - GROUND_H + 2 and (y - foot) % 2 == 0:
                s -= 0.35                                   # the ground storey's rusticated courses
            if x == x1:
                s -= 1.4                                    # the shaded return where one front meets the next
            elif x == x0:
                s += 0.5                                    # quoins catching the light
            cv.put(x, y, 'qc_oldmtl_stone', s)
    # the cornice: a lit lip, a shadowed band, a thick snow cap that rounds over its ends
    for x in range(x0 - 1, x1 + 2):
        cv.put(x, top + 2, 'qc_oldmtl_stone', t - (1.8 if x % 2 else 0.5))      # dentils under the cornice
        cv.put(x, top + 1, 'qc_oldmtl_stone', t + 1.4)
        lump = pk.vnoise(x, top, 2.5, x0 + 5)
        cv.put(x, top, 'qc_snow', 4.6 + 1.2 * lump)
        if lump > 0.55 and x0 + 1 < x < x1 - 1 and (art or top - 1 >= 26 or not 10 <= x <= 54):
            cv.put(x, top - 1, 'qc_snow', 4.4 + 1.0 * lump)
    if f.get('parapet'):                                   # a raised parapet over the middle of the front
        mid = (x0 + x1) // 2
        for x in range(mid - 4, mid + 5):
            cv.put(x, top, 'qc_oldmtl_stone', t + 0.6 - (1.2 if x == mid + 4 else 0))
            cv.put(x, top - 1, 'qc_oldmtl_stone', t + 1.3)
            cv.put(x, top - 2, 'qc_snow', 4.8 + 1.0 * pk.vnoise(x, 3, 2.0, 9))
            if abs(x - mid) <= 2:
                cv.put(x, top - 3, 'qc_snow', 4.4 + 0.8 * pk.vnoise(x, 5, 2.0, 9))
    # the string course over the ground storey, with snow on it
    sc = foot - GROUND_H + 1
    for x in range(x0, x1 + 1):
        cv.put(x, sc, 'qc_oldmtl_stone', t + 1.2)
        cv.put(x, sc + 1, 'qc_oldmtl_stone', t - 1.2)
        cv.put(x, sc - 1, 'qc_snow', 4.3 + 0.9 * pk.vnoise(x, sc, 2.0, x0))
    # the ground storey's openings
    for (bx, bw, kind) in bays_of(f, art):
        h = 9 if kind != 'P' else 10
        ytop = foot - h
        for y in range(ytop, foot):
            for x in range(bx, bx + bw):
                corner = y == ytop and (x == bx or x == bx + bw - 1)
                if corner:
                    continue
                if kind == 'P':                          # the carriage arch: deep shadow, a faint warm light far in
                    d = 0.6 + 0.6 * (y - ytop) / h
                    cv.put(x, y, 'qc_oldmtl_glass', d, warm=0.15)
                elif kind in 'LS':
                    v = 7.2 if y <= ytop + 2 else 6.0 + 0.9 * pk.vnoise(x, y, 2.0, bx) - 0.4 * (y - ytop - 3) / 6
                    if y == ytop + 3:
                        v -= 2.2                             # the transom, level, no upright bar
                    if kind == 'S':
                        cv.put(x, y, 'qc_oldmtl_glass', 2.0 + (0.8 if y <= ytop + 2 else 0), warm=0.2)
                        lit_spots.append(('S', x, y, v))
                    else:
                        cv.put(x, y, 'qc_window', v, warm=0)
                else:
                    g = 2.0 + (0.9 if y <= ytop + 2 else 0) + (0.6 if x == bx else 0)
                    if y == ytop + 3:
                        g -= 0.8
                    cv.put(x, y, 'qc_oldmtl_glass', g, warm=0.3)
        for y in range(ytop + 1, foot):                    # the deep reveal on the opening's right
            cv.put(bx + bw, y, 'qc_oldmtl_stone', t - 1.3)
        cv.put(bx + bw // 2 - (1 if bw % 2 == 0 else 0), ytop - 1, 'qc_oldmtl_stone', t + 1.6)     # keystone
        if bw % 2 == 0:
            cv.put(bx + bw // 2, ytop - 1, 'qc_oldmtl_stone', t + 1.6)
        for x in range(bx, bx + bw):                      # snow on the sill
            cv.put(x, foot, 'qc_snow', 3.6)
        if kind in 'LS':
            spot = (bx + bw / 2, foot - 5, 1.0 if kind == 'L' else 0.0, kind)
            lit_spots.append(('glow',) + spot)
    # the upper windows
    for (wx, wy, ww, wh, kind, arched) in windows_of(f, art):
        lit = kind == 'L'
        for y in range(wy, wy + wh):
            for x in range(wx, wx + ww):
                if arched and y == wy and x != wx + 1:
                    continue
                if lit:
                    v = 6.6 + 0.8 * pk.vnoise(x, y, 1.6, wx) - (0.7 if y == wy + wh - 1 else 0)
                    cv.put(x, y, 'qc_window', v, warm=0)
                else:
                    cv.put(x, y, 'qc_oldmtl_glass', 2.2 + (0.9 if (x == wx and y < wy + 2) else 0), warm=0.3)
        for y in range(wy + (1 if arched else 0), wy + wh):
            cv.put(wx + ww, y, 'qc_oldmtl_stone', f['tone'] - 1.1)
        # the hood: a lit stone lip with snow on it, a pixel wider each side
        hy = wy - 1 if not arched else wy - 1
        if arched:
            cv.put(wx + 1, wy - 1, 'qc_snow', 4.8)
            cv.put(wx, wy - 1, 'qc_oldmtl_stone', f['tone'] + 1.0)
            cv.put(wx + 2, wy - 1, 'qc_oldmtl_stone', f['tone'] + 1.0)
        else:
            for x in range(wx - 1, wx + ww + 1):
                cv.put(x, hy, 'qc_snow', 4.4 + (0.6 if wx <= x < wx + ww else 0))
        # the sill: snow
        sy = wy + wh
        for x in range(wx - 1, wx + ww + 1):
            cv.put(x, sy, 'qc_snow', 4.0 + (0.5 if wx <= x < wx + ww else 0))
        if kind == 'B':                                    # an iron balcony before a dark window: a snowy rail and
            for x in range(wx - 2, wx + ww + 2):            # floor a pixel wider than the hood each side, its end bars
                cv.put(x, sy - 2, 'qc_snow', 4.2)          # dark against the stone
                cv.put(x, sy, 'qc_snow', 4.8)
                cv.put(x, sy + 1, 'qc_oldmtl_stone', f['tone'] - 1.6)
            for x in (wx - 2, wx - 1, wx + ww, wx + ww + 1):
                cv.put(x, sy - 1, 'qc_oldmtl_iron', 1.6 if (x - wx) % 2 == 0 else 3.2, warm=0.4)
        if lit:
            lit_spots.append(('glow', wx + 1.5, wy + 2, 0.8, 'U'))


def lamp_post(art, lx):
    """A lamp post on the far kerb: (lantern centre, post pixels, lantern pixels)."""
    kerb = FOOT[art] + 2
    top = kerb - 11
    return (lx + 0.5, top + 2.0), kerb, top


def paint_lamps(cv, art):
    for lx in LAMPS_X[art]:
        (cx, cy), kerb, top = lamp_post(art, lx)
        # the post: 1 px, a 2 px foot
        for y in range(top + 4, kerb + 1):
            cv.put(lx, y, 'qc_oldmtl_iron', 1.4 + (0.8 if y < top + 6 else 0), warm=0.6)
        cv.put(lx + 1, kerb, 'qc_oldmtl_iron', 1.0, warm=0.6)
        cv.put(lx + 1, kerb - 1, 'qc_oldmtl_iron', 1.0, warm=0.6)
        cv.put(lx, kerb, 'qc_oldmtl_iron', 1.0, warm=0.6)
        # the lantern: snow cap 2 wide, glass 2 wide x 3, a narrow foot; never a dark 3-wide cap
        cv.put(lx, top - 1, 'qc_snow', 5.6)
        cv.put(lx + 1, top - 1, 'qc_snow', 5.0)
        cv.put(lx, top, 'qc_oldmtl_iron', 2.4, warm=0.8)
        cv.put(lx + 1, top, 'qc_oldmtl_iron', 2.4, warm=0.8)
        for dy, (a, b) in enumerate((('#FFE9B0', '#FFC86A'), ('#FFF6D6', '#FFD27A'), ('#FFB858', '#F09A48'))):
            cv.fix(lx, top + 1 + dy, a)
            cv.fix(lx + 1, top + 1 + dy, b)


def paint_street(cv, art):
    foot = FOOT[art]
    g = ground(art)
    # the far pavement: snow, banked at the kerb
    for x in range(N):
        cv.put(x, foot + 1, 'qc_oldmtl_snow', 3.8 + 0.4 * pk.vnoise(x, 0, 3.0, 4))
        cv.put(x, foot + 2, 'qc_oldmtl_snow', 4.3 + 0.4 * pk.vnoise(x, 1, 3.0, 4))
        cv.put(x, foot + 3, 'qc_oldmtl_snow', 2.6)     # the kerb's shadow
    bank = 60 if art else 61
    cv.stones = {}
    # the street: trodden snow, two broad worn bands where the cobbles show through in patches
    for y in range(foot + 4, N):
        depth = (y - foot - 3) / (N - foot - 3)        # 0 far .. 1 near
        for x in range(N):
            s = 3.5 + 0.5 * pk.vnoise(x, y * 2.0, 6.0, 8) + 0.6 * depth
            band = max(math.exp(-((y - (g + 2.5)) / 1.6) ** 2), math.exp(-((y - (g + 8.5)) / 2.4) ** 2))
            s -= 0.7 * band
            cv.put(x, y, 'qc_oldmtl_snow', s)
            # cobbles where the band is worn through: soft-edged patches of small stones, mixed into the snow
            wear = band * pk.vnoise(x, y * 1.5, 4.0, 31) - 0.42
            if wear > 0 and y < bank - 1:
                h = 1 if depth < 0.4 else 2
                course = (y - foot) // h
                ln = 2 if depth < 0.4 else 3
                off = (course * 5 + int(3 * pk.noise(course, 1, 7))) % ln
                stone = (x + off) // ln
                lit = (y - foot) % h == 0 and h > 1
                v = 3.6 + 1.0 * pk.noise(stone, course, 17) + (0.6 if lit else 0) - \
                    (0.7 if (x + off) % ln == ln - 1 else 0)
                cv.stones[(x, y)] = (v, min(1.0, wear / 0.18))
        if y >= bank - 1:
            for x in range(N):
                edge = bank + 1.4 * pk.vnoise(x, 0, 4.0, 12)
                if y >= edge:
                    cv.put(x, y, 'qc_oldmtl_snow', 4.6 + 0.8 * (y - edge) / 3 + 0.4 * pk.vnoise(x, y, 3.0, 2))
                elif y >= edge - 1:
                    cv.put(x, y, 'qc_oldmtl_snow', 2.6)


def warmth(art, lit_spots, extra=()):
    """The warmth field: how many ramp steps each pixel is lifted by the lanterns and the lit windows."""
    W = np.zeros((N, N))
    yy, xx = np.mgrid[0:N, 0:N] + 0.5
    for lx in LAMPS_X[art]:
        (cx, cy), kerb, top = lamp_post(art, lx)
        d = np.hypot(xx - cx - 0.5, (yy - cy) * 1.1)
        W += 2.6 / (1 + (d / 3.2) ** 2)
        # the pool on the pavement and the street below it
        d2 = np.hypot((xx - cx - 0.5) / 2.6, (yy - kerb) * 1.0)
        W += 2.4 * np.exp(-(d2 / 2.4) ** 2) * (yy > FOOT[art])
    for sp in list(lit_spots) + list(extra):
        if sp[0] != 'glow':
            continue
        _, cx, cy, s, kind = sp
        if s <= 0:
            continue
        d = np.hypot(xx - cx, (yy - cy) * 0.9)
        W += s * (1.4 if kind in 'LS' else 0.8) / (1 + (d / (3.0 if kind in 'LS' else 2.0)) ** 2)
        if kind in 'LS':                                  # light thrown out across the pavement
            d2 = np.hypot((xx - cx) / 2.0, yy - FOOT[art] - 1.5)
            W += s * 1.6 * np.exp(-(d2 / 2.2) ** 2) * (yy > FOOT[art])
    return W


def compose(cv, W):
    im = np.zeros((N, N, 3))
    names = set(cv.ramp.flat) - {''}
    for r in names:
        m = cv.ramp == r
        table = np.array([rgb(c) for c in pk.paint_kit.RAMPS[r]], float)
        st = np.clip(cv.step + W * cv.warm_k, 0, len(table) - 1.0)
        st = st[m]
        i = np.minimum(len(table) - 2, np.floor(st).astype(int))
        t = (st - i)[:, None]
        im[m] = table[i] * (1 - t) + table[i + 1] * t
    for (x, y), (v, a) in getattr(cv, 'stones', {}).items():
        c = ramp('qc_oldmtl_cobble', v + 0.8 * W[y, x])
        im[y, x] = im[y, x] + (c - im[y, x]) * 0.75 * a
    for (x, y), c in cv.fixed.items():
        im[y, x] = c
    return im


_STATIC = {}


def static(art):
    """The still street: (canvas, lit spots, the sky image)."""
    if art in _STATIC:
        return _STATIC[art]
    cv = Canvas()
    lit = []
    for f in FRONTS[art]:
        paint_front(cv, f, art, lit)
    paint_lamps(cv, art)
    paint_street(cv, art)
    _STATIC[art] = (cv, lit, sky_image(art))
    return _STATIC[art]


# ---- the story's timing (in beat steps s = 0..31)

X0 = 8              # the horse's nose column at step 0
PACE = 3            # pixels a step


def head_x(s):
    return X0 + PACE * s


def window_level(k):
    """The arcade window's light: up through rose as the sleigh passes, held, eased off in the quiet; on the beat, so it
    changes only where the movers do."""
    return pk.hold(beat(k), STEPS, (14, 18), (25, 31))


# ---- sprites

# the horse, facing right, 14 x 11, its hooves on row 10; legs are drawn per pose
HORSE_BODY = [
    '..........k...',
    '.........kbh..',
    '........kbbhh.',
    '.khpppphkbbbbh',
    'kbbppppbbbb.dd',
    'kbbqqqqbbbb...',
    'k.dddddddd....',
]
HORSE_LEG = {
    # per pose: for each leg (near hind, far hind, near fore, far fore): its root column and its pixels' x offsets for
    # rows 7, 8, 9, 10 (None: no pixel, the hoof is lifted)
    0: [(3, (0, -1, -1, -2)), (2, (0, 0, 1, 1)), (9, (0, 1, 1, 2)), (8, (0, 0, -1, -1))],
    1: [(3, (0, -1, -2, None)), (2, (0, 0, 0, 0)), (9, (0, 0, 0, 0)), (8, (0, 1, 1, None))],
    2: [(3, (0, 0, 1, 1)), (2, (0, -1, -1, -2)), (9, (0, 0, -1, -1)), (8, (0, 1, 2, 2))],
    3: [(3, (0, 0, 0, 0)), (2, (0, -1, -2, None)), (9, (0, 1, 1, None)), (8, (0, 0, 0, 0))],
}
HORSE_COL = {'k': '#170C1A', 'd': '#35182A', 'b': '#57262C', 'h': '#8C4834',
             'p': '#DCD6E6', 'q': '#9E98BE', 'f': '#26142A'}


def horse_pixels(pose):
    """{(dx, dy): colour} of the horse in a pose, its nose at dx 13."""
    out = {}
    for j, row in enumerate(HORSE_BODY):
        for i, ch in enumerate(row):
            if ch in HORSE_COL:
                out[(i, j)] = HORSE_COL[ch]
    for n, (root, offs) in enumerate(HORSE_LEG[pose]):
        far = n in (1, 3)
        for r, o in enumerate(offs):
            if o is None:
                continue
            c = ('#1E1020' if far else HORSE_COL['d']) if r < 2 else ('#120814' if far else HORSE_COL['k'])
            out[(root + o, 7 + r)] = c
    return out


SLEIGH = [
    '...TT......',
    '...hF......',
    '.s.cc......',
    '.sscC......',
    '.sscC......',
    '.rrrrrrrrr.',
    '..bbbbbbbbb',
    '..bbbbbbbb.',
    '..i...i..iu',
    '.uuuuuuuuu.',
]
SLEIGH_COL = {'T': '#E8A83E', 'h': '#3A2028', 'F': '#E6A884', 'c': '#2C7A88', 'C': '#1D5866',
              's': '#3C2444', 'r': '#7A5A80', 'b': '#2A1A36', 'i': '#1A1026', 'u': '#55607E'}
SLEIGH_W = len(SLEIGH[0])
GAP = 1             # between the sleigh's front and the horse's tail


def sleigh_pixels():
    out = {}
    for j, row in enumerate(SLEIGH):
        for i, ch in enumerate(row):
            if ch in SLEIGH_COL:
                out[(i, j + 1)] = SLEIGH_COL[ch]
    return out


SWING = [0, 1, 0, -1]          # the lamp's offset on its hook, a pose each step


def carriage(s):
    """Everything of the carriage at step s: (pixels {(x, y_rel)}, lamp (x, y_rel), nose x)."""
    nose = head_x(s)
    hx = nose - 13
    sx = hx - GAP - SLEIGH_W
    pose = s % 4
    px = {}
    for (dx, dy), c in sleigh_pixels().items():
        px[(sx + dx, dy)] = c
    # the shafts, from the sleigh's dash to the horse's flank
    for x in range(sx + SLEIGH_W - 1, hx + 3):
        px[(x, 6)] = '#3E2A3A'
    for (dx, dy), c in horse_pixels(pose).items():
        px[(hx + dx, dy)] = c
    lamp = (sx + 9 + SWING[pose], 4)
    return px, lamp, nose, pose


def lay_carriage(im, s, art):
    g = ground(art)
    top = g - 10
    px, (lx, ly), nose, pose = carriage(s)
    for (x, y), c in px.items():
        if 0 <= x < N and 0 <= top + y < N:
            im[top + y, x] = col(c)
    # the lamp on its hook: the hook stays, the lantern swings under it
    hook_x = lx - SWING[pose]
    for (x, y, c) in ((hook_x, top + 3, '#2A1A36'), (lx, top + 4, '#FFF2C8'), (lx, top + 5, '#FFB858')):
        if 0 <= x < N:
            im[y, x] = col(c)
    # breath: a puff at the muzzle on poses 0 and 1, rising and thinning
    if pose in (0, 1):
        puff = [(nose + 1, top + 4, 0.6), (nose + 2, top + 4, 0.4)] if pose == 0 else \
               [(nose + 2, top + 3, 0.5), (nose + 3, top + 3, 0.35), (nose + 2, top + 4, 0.3)]
        for (x, y, a) in puff:
            if 0 <= x < N:
                im[y, x] += (col('#E4E6F4') - im[y, x]) * a


def lamp_pool(im, s, art):
    """The sleigh lamp's warm light on the snow beside and ahead of the runners."""
    g = ground(art)
    px, (lx, ly), nose, pose = carriage(s)
    top = g - 10
    yy, xx = np.mgrid[0:N, 0:N] + 0.5
    d = np.hypot((xx - lx - 0.5) / 4.0, (yy - (g + 0.5)) / 1.4)
    a = 0.42 * np.exp(-d ** 2) * (yy > g - 0.5)
    d2 = np.hypot((xx - lx - 0.5) / 2.2, (yy - top - 4.5) / 2.2)
    a = a + 0.3 * np.exp(-d2 ** 2)
    im += (col('#FFC27A') - im) * a[..., None]


# ---- tracks in the snow: made as the sleigh passes, softening, gone by the loop's end

def tracks(art):
    g = ground(art)
    out = []
    rnd = random.Random(5)
    for x in range(N):
        # the step at which the runners first reach this column, and the hooves
        s_made = next((s for s in range(STEPS) if head_x(s) - 13 - GAP - SLEIGH_W + 9 >= x), None)
        s_hoof = next((s for s in range(STEPS) if head_x(s) - 2 >= x), None)
        if s_made is not None:
            out.append((x, g, 1.0, s_made))
            out.append((x, g - 1, 0.6, s_made))
        if s_hoof is not None and rnd.random() < 0.3:
            out.append((x, g + 1, 0.7, s_hoof))      # a hoof print
    return out


def track_strength(s_made, k):
    s = beat(k)
    if s < s_made:
        return 0.0
    age = (s - s_made) / 18.0
    return (1 - smoothstep(age)) * (1 - smoothstep((s - 24) / 7.0))


def lay_tracks(im, k, art):
    for (x, y, a0, s_made) in tracks(art):
        a = a0 * track_strength(s_made, k)
        if a > 0:
            im[y, x] += (col('#2C3A84') - im[y, x]) * 0.9 * a


# ---- the pedestrian: out of the carriage arch, to the lamp, waits, walks on out of the picture

PED = {0: ['TT', 'hF', 'cc', 'cC', 'cC', 'kk'],
       1: ['TT', 'hF', 'cc', 'cC', 'cC', '.k']}
PED_COL = {'T': '#F0E4CE', 'h': '#3A2028', 'F': '#E6A884', 'c': '#C8643E', 'C': '#8E3C36', 'k': '#1C1428'}


def ped_state(s, art):
    """(x, alpha, pose) of the pedestrian at step s, or None."""
    lamp = LAMPS_X[art][2]
    stand = lamp - 2
    arch = [b for f in FRONTS[art] for b in bays_of(f, art) if b[2] == 'P'][0]
    ax = arch[0] + 1
    if s >= 26:                                   # out of the arch and along to the lamp
        x = min(stand, ax + 2 * (s - 26))
        a = (0.35, 0.7, 1.0, 1.0, 1.0, 1.0)[s - 26]
        return x, a, (s % 2 if x < stand else 0)
    if s <= 6:
        return stand, 1.0, 0
    x = stand + 2 * (s - 6)
    if x > N + 1:
        return None
    return x, 1.0, s % 2


def lay_ped(im, s, art):
    st = ped_state(s, art)
    if not st:
        return
    x0, a, pose = st
    y0 = FOOT[art] + 2 - 6
    for j, row in enumerate(PED[pose]):
        for i, ch in enumerate(row):
            if ch in PED_COL and 0 <= x0 + i < N:
                c = col(PED_COL[ch])
                im[y0 + j, x0 + i] += (c - im[y0 + j, x0 + i]) * a


# ---- snow falling: slow, sparse flakes at two depths, never over the clock's sky on the face

def flakes(depth):
    rnd = random.Random(71 + depth)
    period, count = ((24, 14), (48, 6))[depth]
    return [((i + .8 * rnd.random()) * N / count, rnd.random(), rnd.uniform(.8, 2.0), rnd.random(), period)
            for i in range(count)]


FLAKES = [flakes(0), flakes(1)]


def still_fade(x, y, art):
    if art:
        return 1.0
    side = max(0, 9 - x, x - 55)
    return min(1.0, max(side / 4, (y - 28) / 4 if y > 28 else 0))


def lay_snow(im, k, depth, art, busy=None):
    for x0, ph, sway, sp, period in FLAKES[depth]:
        y = (ph + k / FRAMES) * period - period
        while y < N + 2:
            x = x0 + sway * math.sin(2 * math.pi * (y / 40 + sp))
            rows = ['o'] if depth == 0 else (['oo', 'o.'], ['o', 'o'], ['oo'])[int(x0) % 3]
            for (qx, qy), (_, a) in pk.part_cover(rows, {'o': '#FFFFFF'}, x % N, y).items():
                c = col('#9AA8E0' if depth == 0 else '#E8ECFA')
                a = a * (.5 if depth == 0 else .8) * still_fade(qx, qy, art)
                if busy is not None:
                    a *= 1.0 - busy[qy, qx]
                if a > 0:
                    im[qy, qx] += (c - im[qy, qx]) * a
            y += period


# ---- a frame

def street_frame(k, art):
    """A frame of the street without the falling snow."""
    cv, lit, sky = static(art)
    s = beat(k)
    lv = window_level(k)
    extra = []
    if lv > 0:
        for sp in lit:
            if sp[0] == 'glow' and sp[4] == 'S':
                extra.append(('glow', sp[1], sp[2], lv, 'S'))
    W = warmth(art, lit, extra)
    if not art:                       # nothing changes beside the clock: the window's warmth stops short of it
        W0 = warmth(art, lit)
        W[:29, 9:56] = W0[:29, 9:56]
    im = compose(cv, W)
    sky_px = (cv.ramp == '') & np.array([[(x, y) not in cv.fixed for x in range(N)] for y in range(N)])
    im[sky_px] = sky[sky_px]
    # the window whose light comes on: dark glass, through a dark rose, to amber
    for sp in lit:
        if sp[0] == 'S':
            _, x, y, v = sp
            dark = im[y, x].copy()
            if lv > 0:
                c = ramp('qc_window', v * (0.5 + 0.5 * lv))
                im[y, x] = dark + (c - dark) * min(1.0, lv * 1.6)
    lay_tracks(im, k, art)
    lamp_pool(im, s, art)
    lay_ped(im, s, art)
    lay_carriage(im, s, art)
    return im


_FILM = {}


def film(art):
    """The loop: the street's frames, then the snow over them. A flake is left out wherever the street itself changes
    within three frames (the horse, the walker, the lamps, the warming window), so a flake never adds a turn to a
    pixel that is already turning, and nothing blinks."""
    if art in _FILM:
        return _FILM[art]
    base = np.stack([street_frame(k, art) for k in range(FRAMES)])
    lum = base @ np.array([0.299, 0.587, 0.114])
    moving = np.abs(np.roll(lum, -1, axis=0) - lum) > 3          # frame k -> k + 1
    busy = np.zeros_like(moving, dtype=float)
    for d in range(-3, 4):
        busy = np.maximum(busy, np.roll(moving, d, axis=0))
    out = []
    for k in range(FRAMES):
        im = base[k].copy()
        lay_snow(im, k, 0, art, busy[k])
        lay_snow(im, k, 1, art, busy[k])
        out.append(np.clip(im, 0, 255))
    out = np.stack(out)
    held = calm_blinks(out)
    print('art' if art else 'face', 'held:', len(held), 'px')
    _FILM[art] = out
    return out


def calm_blinks(film):
    """Hold the few pixels whose light peaks again within 0.8 s (a 1 px leg or runner strut seen for one frame of the
    beat): through the dip between two such peaks the pixel keeps the first peak's colour, so it changes once instead
    of twice (as in petit_champlain.py). The margin is wide because the colour fit can move a peak. Returns them."""
    L = pk.lightness(film)
    held = set()
    L = pk.lightness(film)
    for y, x in zip(*np.nonzero(np.ptp(L, axis=0) >= 8)):
        for _ in range(12):
            pairs = []
            for seq in [L[:, y, x]] + [np.round(L[:, y, x] / q) * q for q in (3, 6, 10)]:
                i0 = int(np.argmin(seq))
                peaks = sorted((i0 + s) % FRAMES for s in pk._peaks(seq, 6.0))
                if len(peaks) >= 2:
                    pairs += [(a, b) for a, b in zip(peaks, peaks[1:] + [peaks[0] + FRAMES]) if b - a < 3]
            if not pairs:
                break
            a, b = pairs[0]
            for k in range(a + 1, b + 1):
                film[k % FRAMES, y, x] = film[a % FRAMES, y, x]
            L[:, y, x] = pk.lightness(film[:, y:y + 1, x:x + 1])[:, 0, 0]
            held.add((int(x), int(y)))
    return held


def frame(k, art):
    return film(art)[k]


def paint(v):
    frames = film(v.art).round()
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in frames], 'street')


if __name__ == '__main__':
    keep = {pk.sky_at(SKY[False], 0, y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': SKY[False][:4]}, keep=keep)
    pk.finish(problems, code)
