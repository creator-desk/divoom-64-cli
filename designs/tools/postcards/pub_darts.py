"""Darts: a dart thuds into the bullseye in a cozy pub, a fire crackling, the scoreboard chalked.
Games IV: Game Night, 2027-09-17 18:00.

The room, in metres: x runs along the throwing line toward the board (the board's face at x = 0), y is up, z runs away from the
face's camera (the line itself at z = 0). The board hangs on the end wall with the bullseye 1.73 m above the floor; the oche, a
raised oak strip, lies on the floor 2.37 m from the board's face. On the long back wall (z = 1.7) is a stone fireplace with a
level oak mantel, its opening 0.8 m wide, a log fire in it; the room is panelled in oak and lit only by the fire and a small
brass lamp over the board. The board sits in an oak cabinet with its two doors open; the inside of each door is a slate, and
the scores are chalked there as plain tally strokes.

The board (World Darts Federation, dartboard specification; Western Australia's sports dimensions guide for darts): 451 mm
across, 20 segments alternating dark and light, a double ring at 162-170 mm and a treble ring at 99-107 mm from the centre,
red on the dark segments and green on the light ones, an outer bull 31.8 mm across in green and a bullseye 12.7 mm across in
red, a plain dark number ring with no numbers. At the art's scale (54 px a metre on the wall) the 8 mm rings are drawn 21 mm
wide and the bulls about three times their size, so each shows as a whole pixel; every other measure is true.

People: the thrower, a woman in her sixties with brown skin and short silver hair, in a teal jumper and charcoal trousers,
throws left-handed, standing side-on behind the oche with her left foot at it, so that the face's camera, which looks across
the throwing line, sees her front, her head turned to the board in profile and her throwing arm forward in the line of the
throw. A young man with fair skin and dark hair, in an oatmeal jumper and jeans, sits in a green leather armchair by the fire
with a mug of tea, watching.

Two cameras, both in true perspective. The face looks across the throwing line from 4 m in front of it, its eye 1.6 m up and
3 m back from the board wall, the picture plane parallel to the back wall, shifted so that the board sits at the right edge:
19 px a metre at the thrower (she is 30 px tall), 13.3 px a metre on the back wall. The end wall recedes, so the board is seen
from 37 degrees off its axis, 8.6 px tall and 6.4 px wide. The art stands 2.2 m from the board, 0.8 m to the right of the
line and 1.4 m up, looking square at the end wall, so the board stays round (54 px a metre on the wall, the board 24 px
across) and the darts show their barrels and flights at a slant. Below the cabinet is a small oak shelf with her mug of
tea and a stub of chalk; when she pulls the darts her left arm, in its teal sleeve, comes in from the lower left.

The story, 48 frames at 200 ms: frame 0 is the third dart of a visit thudding into the bullseye, beside a treble 20 and a
single 17 already in the board. She lowers her arm, walks up to the board, pulls the three darts out one by one, walks back,
turns side-on at the oche and throws the visit again: the first dart into the treble 20, the second into the single 17, the
third into the bull at frame 0. Each flight is slowed and moves every second frame, the three on unlike frames; her strides are
held two frames each. The fire's
tongues change shape slowly, each held at least three frames, and its light on the room swells and ebbs once a loop.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pub-darts'
FRAMES, SPEED = 48, 200
META = {"title": "Darts", "category": "creative",
        "description": "A dart thuds into the bullseye in a cozy oak-panelled pub, the fire crackling and the scores chalked "
                       "on the cabinet door. #darts #pub #pixelart"}
TEXT = ('#FFF2D6', '#F0CC86')

pk.register_ramps({
    # oak: panelling, cabinet, mantel, chair frame
    'gn_darts_oak': pk.make_ramp(['#0E0705', '#24120A', '#3E2212', '#5C361C', '#7E4E28', '#A46E38', '#CE9A5A']),
    # the ceiling and the deep shadows of the room
    'gn_darts_dusk': pk.make_ramp(['#080605', '#140E0B', '#221812', '#32241A', '#463224', '#5E4430']),
    # floorboards
    'gn_darts_floor': pk.make_ramp(['#080505', '#160D09', '#28170E', '#3E2414', '#5A361C', '#7C5028']),
    # the fireplace's sandstone, warm in the firelight
    'gn_darts_stone': pk.make_ramp(['#16100E', '#30241E', '#4E3C30', '#6E5844', '#93785A', '#BC9E76', '#E2C89C']),
    # flames: deep red to cream
    'gn_darts_fire': pk.make_ramp(['#3A0A04', '#6E1806', '#A8300A', '#D85410', '#F2861E', '#FCB848', '#FFE49A', '#FFF6D8']),
    # the firebox's soot and the logs
    'gn_darts_soot': pk.make_ramp(['#040303', '#0E0907', '#1C120C', '#2C1C12', '#442A18', '#643E22']),
    # the board: sisal from black to cream, then the red and green rings
    'gn_darts_sisal': pk.make_ramp(['#0A0908', '#161412', '#26221C', '#3E372C', '#5C5240', '#827258', '#A89676', '#CCBA96',
                                    '#E6D6B2']),
    'gn_darts_red': pk.make_ramp(['#1E0404', '#3E0808', '#6A0E0E', '#981816', '#C42A22', '#E85240']),
    'gn_darts_green': pk.make_ramp(['#031008', '#062414', '#0C3C20', '#16592E', '#257A40', '#44A05A']),
    # slate and chalk
    'gn_darts_slate': pk.make_ramp(['#08090A', '#121416', '#1E2124', '#2C3034', '#3E4348', '#575D62']),
    'gn_darts_chalk': pk.make_ramp(['#3A3C3C', '#5E605E', '#868884', '#AEAEA8', '#D2D0C8', '#F0EEE4']),
    # brass: the lamp, the oche's edge, the darts' barrels
    'gn_darts_brass': pk.make_ramp(['#1A1006', '#3A2810', '#6A4C1C', '#A07A30', '#D4AC56', '#FCE4A0']),
    # the darts' flights, plain cobalt
    'gn_darts_flight': pk.make_ramp(['#060A22', '#0E1A4A', '#1A2E7C', '#2C48B0', '#4A6ED8', '#86A6F2']),
    # people
    'gn_darts_skin_brown': pk.make_ramp(['#1E0F0A', '#3C1F14', '#5C321E', '#7C4A2C', '#9E6640', '#C08A60']),
    'gn_darts_skin_fair': pk.make_ramp(['#3A221C', '#764A3C', '#AA7660', '#D29E82', '#EEC2A4', '#FFE0C8']),
    'gn_darts_silver': pk.make_ramp(['#2A2A2C', '#4C4C50', '#76767A', '#A2A2A4', '#CACAC8', '#EEEEEA']),
    'gn_darts_hair': pk.make_ramp(['#0A0706', '#1A110C', '#2E1E14', '#46301E', '#62452A', '#84603C']),
    'gn_darts_teal': pk.make_ramp(['#04110F', '#082420', '#0E3A34', '#16564C', '#227468', '#3A9A8A']),
    'gn_darts_charcoal': pk.make_ramp(['#08080A', '#121216', '#1E1E24', '#2C2C34', '#3E3E48', '#56565E']),
    'gn_darts_oatmeal': pk.make_ramp(['#24201A', '#463E32', '#6C604C', '#968568', '#BEAC8A', '#E2D2B0']),
    'gn_darts_denim': pk.make_ramp(['#0C1220', '#182338', '#263652', '#384C70', '#506890', '#7088B0']),
    'gn_darts_leather': pk.make_ramp(['#040C08', '#0A1A12', '#12291C', '#1C3C28', '#285236', '#3A6C48']),
    'gn_darts_mug': pk.make_ramp(['#20201E', '#404440', '#687068', '#94A096', '#BCC8BC', '#E2ECE0']),
})
R = {w: 'gn_darts_' + w for w in ('oak', 'dusk', 'floor', 'stone', 'fire', 'soot', 'sisal', 'red', 'green', 'slate', 'chalk',
                                   'brass', 'flight', 'skin_brown', 'skin_fair', 'silver', 'hair', 'teal', 'charcoal',
                                   'oatmeal', 'denim', 'leather', 'mug')}
FINE = (R['oak'], R['dusk'], R['floor'], R['stone'], R['sisal'])     # laid in quarter steps; the rest in half steps


def colours(name, step):
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    return np.floor(np.asarray(step) * per + 0.5) / per


class Tones:
    """A painting kept as ramp and step for each pixel, so that light is laid along each material's own ramp."""

    def __init__(self):
        self.step = np.zeros((N, N))
        self.name = np.zeros((N, N), int)
        self.names = [R['dusk']]

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def dot(self, x, y, name, step):
        x, y = int(x), int(y)
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10.0, max(0.0, step)), self.index(name)

    def lift(self, x, y, by):
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x] = min(10.0, max(0.0, self.step[y, x] + by))

    def sprite(self, rows, x0, y0, legend, flip=False):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def rgb(self):
        im = np.zeros((N, N, 3))
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]
        return im


# ---- the room in metres

BULL_Y = 1.73
OCHE_X = -2.37
BACK_Z = 1.7
CEIL = 2.5
BOARD_R = 0.2255
# the rings' radii in metres as drawn (true values in the docstring): bullseye, outer bull, treble in and out, double in and
# out, the board's edge
RINGS = dict(bull=0.0208, obull=0.0396, t0=0.096, t1=0.117, d0=0.158, d1=0.179, edge=BOARD_R)
CAB = dict(z0=-0.31, z1=0.31, y0=1.40, y1=2.06)          # the cabinet's opening on the end wall
DOOR = 0.31                                               # each door's width, opened flat against the wall
CHIMNEY = (-2.3, -0.7)                                    # the chimney breast on the back wall
OPENING = (-1.9, -1.1, 0.75)                              # the firebox: from x, to x, height
MANTEL = (-2.42, -0.58, 1.25, 1.33, 0.2)                  # the mantel shelf: x from, to, y from, to, depth out of the wall
FIRE = np.array([-1.5, 0.3, BACK_Z - 0.15])               # the fire's heart


def segment(theta):
    """Which of the 20 segments an angle (from straight up, clockwise) falls in; segment 0 (the 20) is dark."""
    return int(math.floor((math.degrees(theta) + 9.0) / 18.0)) % 20


def board_part(dy, dz):
    """What the board shows at a point dy up and dz across (toward the art's left) from its centre, in metres."""
    r = math.hypot(dy, dz)
    if r > RINGS['edge']:
        return None
    if r <= RINGS['bull']:
        return 'bull'
    if r <= RINGS['obull']:
        return 'obull'
    if r > RINGS['d1']:
        return 'rim'
    seg = segment(math.atan2(-dz, dy))       # clockwise from the top as the art sees it (+z is the art's left)
    dark = seg % 2 == 0
    if RINGS['t0'] < r <= RINGS['t1'] or RINGS['d0'] < r <= RINGS['d1']:
        return 'red' if dark else 'green'
    return 'dark' if dark else 'light'


def board_tones(samples, light):
    """One pixel of the board from its samples [(dy, dz)]: (ramp, step), or None where the board does not cover it. Rings and
    bulls win a pixel they cover 40% of; the singles mix their dark and light along the sisal ramp, so segment edges stay soft."""
    parts = [board_part(dy, dz) for dy, dz in samples]
    n = len(parts)
    on = [p for p in parts if p is not None]
    if len(on) < n / 2:
        return None
    cnt = {}
    for p in on:
        cnt[p] = cnt.get(p, 0) + 1
    for p in ('bull', 'obull', 'red', 'green', 'rim'):
        if cnt.get(p, 0) >= 0.4 * len(on) and cnt[p] == max(cnt.values()) or cnt.get(p, 0) > 0.5 * len(on):
            base = {'bull': (R['red'], 3.6), 'obull': (R['green'], 3.4), 'red': (R['red'], 3.0), 'green': (R['green'], 2.8),
                    'rim': (R['sisal'], 0.6)}[p]
            return base[0], base[1] + light
    d, li = cnt.get('dark', 0), cnt.get('light', 0)
    if d + li == 0:
        return R['sisal'], 0.6 + light
    f = li / (d + li)
    return R['sisal'], 1.7 + 2.9 * f + light


# ---- the face's camera: across the throwing line, picture plane parallel to the back wall

FC = dict(f=76.0, cx=-3.0, cy=1.6, D=4.0, u0=2.0, v0=32.34)


def face_at(x, y, z):
    c = FC
    return c['u0'] + c['f'] * (x - c['cx']) / (z + c['D']), c['v0'] - c['f'] * (y - c['cy']) / (z + c['D'])


def face_ray(u, v):
    c = FC
    return np.array([c['cx'], c['cy'], -c['D']]), np.array([(u - c['u0']) / c['f'], -(v - c['v0']) / c['f'], 1.0])


# ---- the art's camera: square to the end wall

AC = dict(f=118.8, cx=-2.2, cy=1.40, cz=-0.8, u0=81.2, v0=44.82)


def art_at(x, y, z):
    c = AC
    d = x - c['cx']
    return c['u0'] - c['f'] * (z - c['cz']) / d, c['v0'] - c['f'] * (y - c['cy']) / d


def art_wall(u, v):
    """The point on the end wall (y, z) behind an art pixel position."""
    c = AC
    d = -c['cx']
    return c['cy'] - (v - c['v0']) * d / c['f'], c['cz'] - (u - c['u0']) * d / c['f']


# ---- light: the fire (a warm swell once a loop) and the board's lamp

LAMP = np.array([-0.16, 2.14, 0.0])          # the bulb under the brass shade over the cabinet


def fire_light(p, n=None):
    """The fire's light at a point in metres, 0..~3 ramp steps, with a facing factor when a normal is given."""
    d = p - FIRE
    dist2 = float(d @ d)
    face = 1.0
    if n is not None:
        face = 0.35 + 0.65 * max(0.0, float(-(d / math.sqrt(dist2)) @ n))
    return 3.0 * face / (0.6 + 0.45 * dist2)


def lamp_light(p):
    """The lamp's pool on the end wall round the board, 0..~2.4 steps."""
    d = p - LAMP
    down = max(0.0, -d[1])
    spread = math.hypot(d[2], d[0])
    return 2.4 * math.exp(-(spread / (0.30 + 0.55 * down)) ** 2) * min(1.0, down / 0.12) / (1.0 + 1.6 * down)


def swell(k):
    """The fire's breathing over the loop: 0.9 .. 1.1, smooth, once and twice a loop."""
    return 1.0 + 0.06 * math.sin(2 * math.pi * k / FRAMES) + 0.04 * math.sin(4 * math.pi * k / FRAMES + 1.3)


def panelling(across, y, seams, ramp_step, light):
    """Oak boarding: boards of unlike width, a darker groove at each seam, a dado rail at 0.95 m and a darker wainscot below."""
    if 0.90 <= y <= 0.97:
        return R['oak'], 3.6 + light
    base = ramp_step - (0.7 if y < 0.90 else 0.0)
    for s in seams:
        if abs(across - s) < 0.011:
            return R['oak'], base - 1.1 + 0.6 * light
    return R['oak'], base + light


BACK_SEAMS = [-3.62, -3.45, -3.31, -3.12, -2.98, -2.80, -2.66, -0.58, -0.43, -0.27, -0.12]
END_SEAMS = [0.66, 0.79, 0.95, 1.08, 1.26, 1.40, -0.66, -0.80, -0.97, -1.10, 0.12, 0.27, 0.40, 0.53, -0.15, -0.29, -0.42, -0.54]


# ---- the face's room: each sample of a pixel traced to the nearest surface

def face_hit(u, v):
    """(part, point, normal) for the face's ray through panel position (u, v)."""
    o, d = face_ray(u, v)
    best = (math.inf, None, None, None)
    cands = []
    if d[1] < 0:
        cands.append((-o[1] / d[1], 'floor', np.array([0.0, 1.0, 0.0])))
    if d[1] > 0:
        cands.append(((CEIL - o[1]) / d[1], 'ceiling', np.array([0.0, -1.0, 0.0])))
    cands.append(((BACK_Z - o[2]) / d[2], 'back', np.array([0.0, 0.0, -1.0])))
    if d[0] > 0:
        cands.append((-o[0] / d[0], 'end', np.array([-1.0, 0.0, 0.0])))
    # the mantel shelf, a box standing out of the back wall: its front and its top
    x0, x1, y0, y1, dep = MANTEL
    t = (BACK_Z - dep - o[2]) / d[2]
    p = o + d * t
    if x0 <= p[0] <= x1 and y0 <= p[1] <= y1:
        cands.append((t, 'mantel', np.array([0.0, 0.0, -1.0])))
    if d[1] < 0:
        t = (y1 - o[1]) / d[1]
        p = o + d * t
        if x0 <= p[0] <= x1 and BACK_Z - dep <= p[2] <= BACK_Z:
            cands.append((t, 'mantel_top', np.array([0.0, 1.0, 0.0])))
    for t, part, n in cands:
        if t <= 0:
            continue
        p = o + d * t
        if part in ('floor', 'ceiling') and not (p[0] <= 0 and p[2] <= BACK_Z):
            continue
        if part == 'back' and not (p[0] <= 0 and 0 <= p[1] <= CEIL):
            continue
        if part == 'end' and not (p[2] <= BACK_Z and 0 <= p[1] <= CEIL):
            continue
        if t < best[0]:
            best = (t, part, p, n)
    return best[1], best[2], best[3]


def face_material(part, p, n):
    """(ramp, step in the dark, the fire's lift, the lamp's lift) for one traced sample."""
    lf = fire_light(p, n)
    if part == 'ceiling':
        beam = any(abs(p[2] - zb) < 0.11 for zb in (-1.85, -0.18, 1.0))
        far = min(1.0, max(0.0, (p[2] + 1.9) / 3.6))
        return (R['oak'], 2.0, 0.3 * lf, 0.0) if beam else (R['dusk'], 3.6 + 1.2 * far, 0.4 * lf, 0.0)
    if part == 'floor':
        if OCHE_X - 0.06 <= p[0] <= OCHE_X and -0.45 <= p[2] <= 0.6:
            return R['brass'], 4.2, 0.5 * lf, 0.0
        if -2.15 <= p[0] <= -0.85 and BACK_Z - 0.45 <= p[2]:
            return R['stone'], 2.0, 0.9 * lf, 0.0
        seam = (p[2] % 0.16) < 0.018
        return R['floor'], (2.7 if seam else 3.4), 0.9 * lf, 0.0
    if part in ('mantel', 'mantel_top'):
        return R['oak'], (3.4 if part == 'mantel_top' else 2.2), 0.55 * lf, 0.0
    if part == 'back':
        x, y = p[0], p[1]
        if OPENING[0] <= x <= OPENING[1] and y <= OPENING[2]:
            return R['soot'], 0.8, 0.9 * lf, 0.0
        if CHIMNEY[0] <= x <= CHIMNEY[1]:
            # sandstone blocks: courses 0.2 m, joints a little darker
            row = int(y // 0.2)
            joint = (y % 0.2) < 0.03 or ((x + 0.17 * (row % 2)) % 0.34) < 0.03
            return R['stone'], (1.4 if joint else 2.0), 0.75 * lf, 0.0
        r, s = panelling(x, y, BACK_SEAMS, 3.5, 0.0)
        return r, s, 0.9 * lf, 0.0
    if part == 'end':
        z, y = p[2], p[1]
        ll = lamp_light(p)
        if CAB['z0'] - 0.035 <= z <= CAB['z1'] + 0.035 and CAB['y0'] - 0.035 <= y <= CAB['y1'] + 0.035:
            inside = CAB['z0'] <= z <= CAB['z1'] and CAB['y0'] <= y <= CAB['y1']
            return (R['oak'], 1.3, 0.3 * lf, 1.0 * ll) if inside else (R['oak'], 3.8, 0.5 * lf, 0.9 * ll)
        for z0 in (CAB['z1'] + 0.035, CAB['z0'] - 0.035 - DOOR):
            if z0 <= z <= z0 + DOOR and CAB['y0'] - 0.035 <= y <= CAB['y1'] + 0.035:
                inner = z0 + 0.03 <= z <= z0 + DOOR - 0.03 and CAB['y0'] <= y <= CAB['y1']
                return (R['slate'], 1.9, 0.4 * lf, 0.6 * ll) if inner else (R['oak'], 3.6, 0.5 * lf, 0.8 * ll)
        r, s = panelling(z, y, END_SEAMS, 3.0, 0.0)
        return r, s, 0.9 * lf, 1.0 * ll
    return R['dusk'], 1.0, 0.0, 0.0


def still_layer(art):
    """Per pixel: ramp index list, base step, fire gain and lamp gain, traced at 3 x 3 samples a pixel."""
    out = {}
    offs = [(i + 0.5) / 3 for i in range(3)]
    for py in range(N):
        for px in range(N):
            votes = {}
            for oy in offs:
                for ox in offs:
                    m = art_material(px + ox, py + oy) if art else face_material(*face_hit(px + ox, py + oy))
                    if m is None:
                        continue
                    votes.setdefault(m[0], []).append(m[1:])
            ramp = max(sorted(votes), key=lambda q: len(votes[q]))
            a = np.array(votes[ramp])
            out[px, py] = (ramp, *a.mean(axis=0))
    return out


def art_material(u, v):
    """The end wall as the art sees it: (ramp, step, fire gain, lamp gain); the board is laid over it separately."""
    y, z = art_wall(u, v)
    return face_material('end', np.array([0.0, y, z]), np.array([-1.0, 0.0, 0.0]))


STILL = {}


def still(art):
    if art not in STILL:
        STILL[art] = still_layer(art)
    return STILL[art]


def board_pixels(art):
    """{(x, y): (ramp, step)} for the board, from 5 x 5 samples a pixel, lit by the lamp from above."""
    out = {}
    offs = [(i + 0.5) / 5 for i in range(5)]
    for py in range(N):
        for px in range(N):
            if art:
                yc, zc = art_wall(px + 0.5, py + 0.5)
                if math.hypot(yc - BULL_Y, zc) > BOARD_R + 0.03:
                    continue
                pts = [art_wall(px + ox, py + oy) for oy in offs for ox in offs]
            else:
                if not (50 <= px <= 63 and 20 <= py <= 40):
                    continue
                pts = []
                for oy in offs:
                    for ox in offs:
                        o, d = face_ray(px + ox, py + oy)
                        t = -o[0] / d[0]
                        q = o + d * t
                        pts.append((q[1], q[2]))
            samples = [(yy - BULL_Y, zz) for yy, zz in pts]
            yc = np.mean([q[0] for q in samples])
            light = 0.8 * lamp_light(np.array([0.0, BULL_Y + yc, 0.0])) + 0.3
            t = board_tones(samples, light)
            if t is not None:
                out[px, py] = t
    return out


BOARDS = {}


def board(art):
    if art not in BOARDS:
        BOARDS[art] = board_pixels(art)
    return BOARDS[art]


def room(art, k):
    """The still room at frame k as Tones: the fire's light swells; on the face it is held still beside the clock."""
    T = Tones()
    g = swell(k)
    for (px, py), (ramp, base, gf, gl) in still(art).items():
        calm = (not art) and 9 <= px <= 55 and py <= 29
        T.dot(px, py, ramp, base + gf * (1.0 if calm else g) + gl)
    for (px, py), (ramp, st) in board(art).items():
        T.dot(px, py, ramp, st)
    return T


# ---- the fire on the face: logs on a grate and five tongues, each changing shape every third frame at least

FIRE_BOX = (17, 44, 27, 53)          # the opening's pixels on the face: x0, y0, x1, y1
# each tongue: centre column, half width at its foot, and its heights (rows) in turn, each held for `hold` frames
TONGUES = [(19.0, 1.5, -0.8, (3, 4, 5, 4, 3, 4, 5, 4), 3, 0), (21.0, 1.9, -0.4, (6, 7, 6, 5, 6, 7, 7, 6), 4, 2),
           (22.6, 2.2, 0.3, (8, 7, 8, 9, 8, 7, 8, 9), 3, 1), (24.6, 1.8, 0.9, (5, 6, 5, 4, 6, 5, 4, 5), 4, 3),
           (26.0, 1.3, 1.2, (3, 3, 4, 3, 2, 3, 4, 3), 3, 2)]
LOGS = ['.kkkkkkkkk.', 'kmmkkkkmmmk', 'jjjjjjjjjjj']


def tongue_heights(k):
    """Every tongue changes together, every third frame (at most 1.7 changes a second at any pixel); each runs its own
    sequence from its own place, 16 changes a loop."""
    return [hs[(k // 3 + off) % len(hs)] for _, _, _, hs, _, off in TONGUES]


def fire(T, k):
    """Leaning tongues, each a soft teardrop whose height changes every three or four frames; hottest low in the middle."""
    x0, y0, x1, y1 = FIRE_BOX
    foot = y1 - 1.5
    hs = tongue_heights(k)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            best = 0.0
            for (cx, hw, lean, _, _, _), h in zip(TONGUES, hs):
                up = (foot - (y + 0.5)) / h
                if up > 1.0 or up < -0.3:
                    continue
                u = max(up, 0.0)
                c = cx + lean * u ** 1.5
                half = hw * (1.0 - u) ** 0.65 + 0.3
                v = 1.0 - abs(x + 0.5 - c) / half
                if v > 0:
                    best = max(best, min(1.0, v * 1.6) * (1.1 - 0.6 * u) + 0.25 * (1 - u))
            if best > 0.12:
                T.dot(x, y, R['fire'], 1.2 + 6.2 * min(1.0, best))
    T.sprite(LOGS, x0, y1 - 2, {'k': (R['soot'], 3.4), 'm': (R['fire'], 2.4), 'j': (R['soot'], 1.6)})


def lamp(T, art):
    """The brass shade over the cabinet, on a short arm from the wall."""
    if art:
        T.sprite(['nnnnnnnnn....', '.......n.....', '.....ppqq....', '...ppqqqqqp..', '..pppqqqqqpp.', 'rrrrrrrrrrrrr', '.sssssssssss.'],
                 31, 0, {'n': (R['brass'], 2.0), 'p': (R['brass'], 3.2), 'q': (R['brass'], 4.2), 'r': (R['brass'], 6.4),
                         's': (R['brass'], 8.6)})
    else:
        T.sprite(['.pp', 'ppq', 'rrs'], 56, 22, {'p': (R['brass'], 3.0), 'q': (R['brass'], 4.0), 'r': (R['brass'], 6.0),
                                                 's': (R['brass'], 8.0)})


# ---- the thrower on the face, drawn by hand: front view, head turned to the board in profile, throwing left-handed.
# h silver hair, H its shade, s skin, d skin in shade, e eye, t teal jumper, T its lit side, u its shade,
# c charcoal trousers, C their lit side, k shoes, w hand, b brass barrel, f flight. 16 columns, 30 rows, feet on the last.

STAND = ['.....hhh........',
         '....hhhhs.......',
         '....Hhdes.......',
         '....Hdssss......',
         '.....ddss.......',
         '......dd........',
         '...utttttTT.....',
         '..uuttttttT.....',
         '..uutttttTT.....',
         '..uutttttTT.....',
         '..uutttttT......',
         '..uutttttT......',
         '..uutttttT......',
         '..u.tttttT......',
         '..w.ccccCC......',
         '...ccccccCC.....',
         '...ccc..cCC.....',
         '...cc....cC.....',
         '...cc....cC.....',
         '...cc....cCC....',
         '...cc.....cC....',
         '..ccc.....cC....',
         '..cc......cC....',
         '..cc......cC....',
         '..cc......cCC...',
         '..cc.......cC...',
         '..cc.......cC...',
         '..cc.......cC...',
         '..cc.......cC...',
         '.kkk.......kkk..']
# the throwing arm per pose, as (column, row, letter) over the stance
ARMS = {
    'aim': [(10, 2, 'f'), (11, 2, 'w'), (12, 2, 'w'), (13, 2, 'b'), (14, 2, 'b'), (11, 3, 'w'), (12, 3, 'w'),
            (12, 4, 'u'), (12, 5, 'u'), (13, 5, 'u'), (13, 6, 'u'), (11, 6, 'T'), (12, 6, 'T'), (11, 7, 'u'), (12, 7, 'u')],
    'back': [(9, 2, 'f'), (10, 2, 'w'), (11, 2, 'w'), (12, 2, 'b'), (13, 2, 'b'), (10, 3, 'w'), (11, 3, 'w'),
             (11, 4, 'u'), (12, 4, 'u'), (12, 5, 'u'), (13, 5, 'u'), (13, 6, 'u'), (11, 6, 'T'), (12, 6, 'T'), (11, 7, 'u'),
             (12, 7, 'u')],
    'throw': [(14, 2, 'w'), (15, 2, 'w'), (14, 3, 'w'), (13, 3, 'u'), (13, 4, 'u'), (12, 4, 'u'), (12, 5, 'u'),
              (11, 5, 'u'), (11, 6, 'T'), (12, 6, 'u'), (11, 7, 'u')],
    'follow': [(15, 4, 'w'), (15, 5, 'w'), (14, 5, 'u'), (13, 5, 'u'), (12, 5, 'u'), (12, 6, 'u'), (11, 6, 'T'), (11, 7, 'u')],
    'down': [(11, 7, 'T'), (11, 8, 'u'), (11, 9, 'u'), (11, 10, 'u'), (11, 11, 'u'), (11, 12, 'u'), (11, 13, 'w')],
}
# walking in profile, facing right: a stride and a passing pose
WALK = [['................', '.....hhh........', '....hhhhs.......', '....Hhdes.......', '....Hdssss......', '.....ddss.......',
         '......dd........', '.....uttT.......', '....uutttT......', '....uutttT......', '....uutttT......',
         '...uuuttT.......', '...uu.ttT.......', '..uu..ttT.......', '..w...ttT.......', '.....cccC.......',
         '.....cccCC......', '....ccc.cC......', '....cc...cC.....', '...cc....cC.....', '...cc.....cC....',
         '..cc......cC....', '..cc......cC....', '.cc........cC...', '.cc........cC...', 'cc.........cC...',
         'cc..........cC..', 'cc..........cC..', 'cc..........cC..', 'kkk.........kkk.'],
        ['................', '.....hhh........', '....hhhhs.......', '....Hhdes.......', '....Hdssss......', '.....ddss.......',
         '......dd........', '.....uttT.......', '.....utttT......', '.....utttT......', '.....utttT......',
         '.....uttTT......', '.....uttT.......', '.....uttT.......', '.....wttT.......', '.....cccC.......',
         '.....cccCC......', '.....cccC.......', '.....ccCC.......', '.....ccC........', '.....ccC........',
         '.....ccCC.......', '.....cc.C.......', '.....cc.C.......', '....cc..CC......', '....cc...C......',
         '....cc...C......', '....cc...C......', '....cc...C......', '...kkk..kkk.....']]
# up at the board: the throwing arm reaching for a dart above her head, and pulling it out; rows counted from the passing
# pose's top, with three rows added above it
REACH = {'reach': [(9, 7, 'T'), (10, 6, 'u'), (10, 5, 'u'), (11, 4, 'u'), (11, 3, 'u'), (11, 2, 'u'), (12, 1, 'u'), (12, 0, 'w'),
                   (13, 0, 'w'), (13, -1, 'w'), (12, -1, 'w')],
         'pull': [(9, 7, 'T'), (10, 6, 'u'), (10, 5, 'u'), (10, 4, 'u'), (10, 3, 'u'), (11, 2, 'u'), (11, 1, 'w'), (12, 1, 'w'),
                  (11, 0, 'w'), (12, 0, 'w'), (13, 0, 'b'), (10, 0, 'f')]}


def thrower_rows(pose):
    """The figure's rows for a pose, its feet on the last row: the stance with an arm, a stride, or a reach at the board."""
    if pose.startswith('walk'):
        return list(WALK[int(pose[4:])])
    if pose in REACH:
        grid = [['.'] * 16 for _ in range(3)] + [list(r) for r in WALK[1]]
        for x, y, ch in REACH[pose]:
            grid[y + 3][x] = ch
        return [''.join(r) for r in grid]
    grid = [list(r) for r in STAND]
    for x, y, ch in ARMS[pose]:
        grid[y][x] = ch
    return [''.join(r) for r in grid]


def thrower_ink(lit=0.0):
    sk, hr, tl, ch = R['skin_brown'], R['silver'], R['teal'], R['charcoal']
    return dict(h=(hr, 6.4 + lit), H=(hr, 5.2 + lit), s=(sk, 5.4 + lit), S=(sk, 6.6 + lit), d=(sk, 3.8 + lit), e=(R['hair'], 0.4),
                t=(tl, 4.4 + lit), T=(tl, 6.2 + lit), u=(tl, 3.0 + lit), c=(ch, 3.4 + lit), C=(ch, 5.0 + lit),
                k=(R['dusk'], 0.6), w=(sk, 6.0 + lit), b=(R['brass'], 6.4), f=(R['flight'], 4.8))


# the onlooker in his armchair, in profile facing the board. a dark hair, A its lit edge, p fair skin, q its shade, e eye,
# o oatmeal jumper, O its lit side, n jeans, N their lit side, k shoes, g green leather, G its lit edge, m mug, M its lit side
ONLOOKER = ['.ggg.........',
            'gggg.aaa.....',
            'gggg.aaaA....',
            'gggg.aaepp...',
            'gggg.aqpppp..',
            'gggg..qqp....',
            'gggg.oooO....',
            'gggg.ooooO...',
            'gggg.ooopMMm.',
            'gggg.oooOMM..',
            'GGGGGGGGGnnN.',
            'ggggggggg.nN.',
            'ggggggggg.nN.',
            'ggggggggg.nN.',
            '.gg....gg.nN.',
            '..........nN.',
            '.........kkkk']


def onlooker_ink(lit=0.0):
    sk = R['skin_fair']
    return dict(a=(R['hair'], 2.2 + lit), A=(R['hair'], 4.0 + lit), p=(sk, 4.6 + lit), q=(sk, 3.2 + lit), e=(R['hair'], 0.6),
                o=(R['oatmeal'], 4.4 + lit), O=(R['oatmeal'], 6.0 + lit), n=(R['denim'], 3.2 + lit), N=(R['denim'], 4.6 + lit),
                k=(R['dusk'], 0.8), g=(R['leather'], 3.0 + lit), G=(R['leather'], 5.0 + lit), m=(R['mug'], 5.4), M=(R['mug'], 7.4))


# ---- the story

# where the three darts land: (dy, dz) from the bull in metres; +dz is the art's left. Thrown in this order; the third is
# the bullseye at frame 0. No two flights at one height beside the bull (they would be eyes).
DARTS = [(0.103, 0.0), (-0.128, -0.042), (0.0, 0.0)]        # treble 20, single 17, bullseye
LAND = [34, 41, 48]                                         # the frame each dart thuds in (48 is frame 0)
RELEASE = [30, 37, 44]
PULL = [13, 15, 17]                                         # the frame each dart leaves the board, in her hand
TIP_LEN, TILT = 0.128, math.radians(10)                     # a dart stands 12.8 cm out of the board, its tail raised 10 deg


def dart_in(i, k):
    """Whether dart i stands in the board at frame k: from its landing round the loop to its pulling."""
    return (k - LAND[i]) % FRAMES < (PULL[i] - LAND[i]) % FRAMES


def flying(i, k):
    """The fraction of dart i's flight shown at frame k (it moves every second frame), or None."""
    j = (k - RELEASE[i]) % FRAMES
    return {1: 0.38, 2: 0.38, 3: 0.74}.get(j)


def thrower_pose(k):
    """(pose, the sprite's left column, its foot row, flipped)."""
    stand_x, board_x = STAND_X, BOARD_X
    if k <= 2:
        return 'follow', stand_x, FOOT, False
    if k == 3:
        return 'down', stand_x, FOOT, False
    if 4 <= k <= 11:                       # each stride is held two frames, so no pixel blinks faster than 2.5 a second
        f = (k - k % 2 - 2) / 10.0
        return 'walk%d' % ((k // 2) % 2), int(round(stand_x + 2 + (board_x - stand_x - 2) * f)), FOOT, False
    if 12 <= k <= 17:
        return ('reach' if k % 2 == 0 else 'pull'), board_x, FOOT, False
    if k == 18:
        return 'walk1', board_x, FOOT, True
    if 19 <= k <= 26:
        f = (k - (k - 1) % 2 - 17) / 10.0
        return 'walk%d' % (((k - 1) // 2) % 2), int(round(board_x + (stand_x + 2 - board_x) * f)), FOOT, True
    if k == 27:
        return 'down', stand_x, FOOT, False
    for r in RELEASE:
        if k == r - 2 or k == r - 3:
            return 'aim', stand_x, FOOT, False
        if k == r - 1:
            return 'back', stand_x, FOOT, False
        if k == r:
            return 'throw', stand_x, FOOT, False
        if k in (r + 1, r + 2):
            return 'follow', stand_x, FOOT, False
    return 'aim', stand_x, FOOT, False


STAND_X, BOARD_X, FOOT = -1, 43, 61


def face_people(T, k):
    T.sprite(ONLOOKER, 31, 39, onlooker_ink())
    pose, x0, foot, flip = thrower_pose(k)
    rows = thrower_rows(pose)
    T.sprite(rows, x0, foot - len(rows) + 1, thrower_ink(), flip=flip)


def dart_sprite(T, tx, ty, art):
    """A dart standing in the board, its tip at panel pixel (tx, ty), barrel and flight rising to the upper left."""
    if art:
        # stuck in at a slant: the point, one pixel of brass barrel, the shaft, and the flights seen edge-on as a 3 x 2
        # block above and to the left of the shaft
        pts = [(0, 0, R['charcoal'], 1.0), (-1, -1, R['brass'], 7.0), (-2, -2, R['charcoal'], 3.0),
               (-3, -3, R['flight'], 5.6), (-4, -3, R['flight'], 4.6), (-5, -3, R['flight'], 3.8),
               (-3, -4, R['flight'], 4.4), (-4, -4, R['flight'], 3.6), (-5, -4, R['flight'], 2.8)]
    else:
        pts = [(-1, 0, R['brass'], 6.0), (-2, 0, R['flight'], 5.0)]
    for dx, dy, ramp, st in pts:
        T.dot(tx + dx, ty + dy, ramp, st)


def board_darts(T, art, k):
    for i, (dy, dz) in enumerate(DARTS):
        if not dart_in(i, k):
            continue
        if art:
            u, v = art_at(0.0, BULL_Y + dy, dz)
        else:
            u, v = face_at(0.0, BULL_Y + dy, dz)
        dart_sprite(T, int(math.floor(u)), int(math.floor(v)), art)


def flights(T, art, k):
    for i, (dy, dz) in enumerate(DARTS):
        f = flying(i, k)
        if f is None:
            continue
        if art:
            d = 0.85 + (2.2 - 0.85) * f                      # metres from the art's camera along the line
            x = AC['cx'] + d
            y = 1.68 + (BULL_Y + dy - 1.68) * f + 0.10 * math.sin(math.pi * f)
            z = dz * f
            tip = art_at(x, y, z)
            tail = art_at(x - 0.15, y - 0.01, z)
            n = 8
            for j in range(n + 1):
                q = j / n
                u = tip[0] * (1 - q) + tail[0] * q
                v = tip[1] * (1 - q) + tail[1] * q
                ramp, st = (R['brass'], 6.0) if q < 0.55 else (R['flight'], 4.6)
                T.dot(int(math.floor(u)), int(math.floor(v)), ramp, st)
        else:
            x = OCHE_X + 0.2 + (-OCHE_X - 0.2) * f
            y = 1.66 + (BULL_Y + dy - 1.66) * f ** 1.6 + 0.03 * math.sin(math.pi * f)
            u, v = face_at(x, y, dz)
            T.dot(int(math.floor(u)), int(math.floor(v)), R['brass'], 6.4)
            T.dot(int(math.floor(u)) - 1, int(math.floor(v)), R['brass'], 5.0)
            T.dot(int(math.floor(u)) - 2, int(math.floor(v)), R['flight'], 5.0)


# ---- the art's details: the chalked tallies, the ledge with a mug of tea, and her hand pulling the darts

# tally strokes on the left door's slate, (column, top row, length): plain upright strokes, three to a group, two players
TALLY = [(6, 13, 3), (8, 13, 3), (10, 12, 4), (6, 19, 3), (8, 18, 3), (10, 19, 3), (6, 24, 3),
         (13, 13, 3), (15, 12, 3), (13, 18, 4), (15, 19, 3), (59, 14, 3), (61, 13, 3), (59, 19, 3)]
LEDGE = ['ppppppppppppppppp', 'qqqqqqqqqqqqqqqqq', '.r.............r.']
MUG = ['.MMMm..', 'MMMMmmm', 'MMMMm.m', 'MMMMmmm', 'MMMMm..', '.MMm...']


def art_details(T, k):
    for x, y0, n in TALLY:
        for j in range(n):
            T.dot(x, y0 + j, R['chalk'], 3.6 + 0.5 * ((x + j) % 2))
    T.sprite(LEDGE, 3, 53, {'p': (R['oak'], 5.0), 'q': (R['oak'], 2.6), 'r': (R['oak'], 1.6)})
    T.sprite(MUG, 13, 47, {'M': (R['mug'], 6.4), 'm': (R['mug'], 4.4)})
    T.sprite(['cc', 'Cc'], 6, 51, {'c': (R['chalk'], 6.0), 'C': (R['chalk'], 7.6)})


# her left hand, seen from behind and to its left: the back of the hand at the wrist, three fingers reaching to the
# right with a gap between each, and the thumb beneath. Letters: w skin, W lit skin, d its shade
HAND_OPEN = ['..WWWW.....',
             '.WWWWWWWWW.',
             'wwwwwwdddd.',
             'wwwwwwwwwW.',
             'wwwwwwdddd.',
             'wwwwwwwwwd.',
             '.wwwddddd..',
             '..dWwwwW...']
HAND_GRIP = ['..WWWW...',
             '.WWWWWWWW',
             'wwwwwwddd',
             'wwwwwwwwW',
             'wwwwwwddd',
             'wwwwwwwwd',
             '.wwwdddd.',
             '..dWwwW..']


def art_arm(T, k):
    """Frames 11-17: her arm comes in from the lower left and takes each dart in turn, closing her fingers on it."""
    seq = {11: ('open', 0, 0), 12: ('open', 0, 0), 13: ('grip', 0, 0), 14: ('open', 1, 0), 15: ('grip', 1, 0),
           16: ('open', 2, 0), 17: ('grip', 2, 0)}     # the arm holds each place two frames
    if k not in seq:
        return
    kind, i, back = seq[k]
    if i is None:
        u, v = art_at(0.0, BULL_Y + 0.02, 0.0)
        u, v = u + back, v + 6
    else:
        dy, dz = DARTS[i]
        u, v = art_at(0.0, BULL_Y + dy, dz)
        u, v = u - 3 + back, v - 1
    hx, hy = int(math.floor(u)) - 6, int(math.floor(v)) - 2
    # the arm in its sleeve: a forearm of 15 px reaching up from the elbow to the wrist, then the upper arm dropping steeply
    # from the elbow out of the panel's bottom edge toward her shoulder. Each part is shaded across: lit along its upper
    # side, darker underneath; a light cuff at the wrist
    wx, wy = hx + 0.5, hy + 3.5
    ex, ey = wx - 14.0, wy + 5.4                     # the elbow, 15 px from the wrist
    parts = [((wx, wy), (ex, ey), 2.2, True), ((ex, ey), (ex - 9.0, ey + 34.0), 3.0, False)]
    for y in range(N):
        for x in range(N):
            best = None
            for (ax, ay), (bx, by), half, fore in parts:
                L = math.hypot(bx - ax, by - ay)
                dx, dy = (bx - ax) / L, (by - ay) / L
                t = (x + 0.5 - ax) * dx + (y + 0.5 - ay) * dy
                tc = min(max(t, 0.0), L)
                px, py = ax + dx * tc, ay + dy * tc
                d = math.hypot(x + 0.5 - px, y + 0.5 - py)
                if d <= half and (best is None or d < best[0]):
                    # the normal toward the lower side of the limb: positive offsets are its underside
                    nx, ny = (-dy, dx) if dx < 0 else (dy, -dx)
                    if ny < 0:
                        nx, ny = -nx, -ny
                    off = ((x + 0.5 - px) * nx + (y + 0.5 - py) * ny) / half
                    best = (d, off, t, fore)
            if best is None:
                continue
            _, off, t, fore = best
            st = 4.8 if off < -0.4 else (2.2 if off > 0.35 else 3.4)
            if fore and 1.2 <= t <= 3.0:
                st = 6.2 if off < 0.35 else 4.6
            T.dot(x, y, R['teal'], st)
    ink = {'w': (R['skin_brown'], 4.6), 'W': (R['skin_brown'], 6.2), 'd': (R['skin_brown'], 2.4)}
    T.sprite(HAND_OPEN if kind == 'open' else HAND_GRIP, hx, hy, ink)
    if kind == 'grip':
        held = [j for j in range(3) if PULL[j] <= k] if i is not None or True else []
        # the darts she holds, bundled: their barrels one brass stroke past her fingertips, their flights a block above
        # it, one pixel wider for each dart
        T.dot(hx + 9, hy + 1, R['brass'], 6.4)
        T.dot(hx + 9, hy + 2, R['brass'], 5.0)
        for n in range(len(held)):
            for r in (-1, 0):
                T.dot(hx + 8 - n, hy + r, R['flight'], 4.8 - 0.8 * n + 0.6 * r)


def picture(art, k=0):
    T = room(art, k)
    if not art:
        fire(T, k)
        face_people(T, k)
    lamp(T, art)
    if art:
        art_details(T, k)
    board_darts(T, art, k)
    flights(T, art, k)
    if art:
        art_arm(T, k)
    return T.rgb()




def paint_version(v):
    frames = []
    for k in range(FRAMES):
        im = picture(v.art, k)
        frames.append({(x, y): hexc(tuple(int(c + 0.5) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'darts')


def ground():
    """The face's ground behind the clock and the date as (row, colour) stops, for the check of the text."""
    im = picture(False)
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 31]))) for y in range(4, 26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'pub': ground()})
    pk.finish(problems, code)
