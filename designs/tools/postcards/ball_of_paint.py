"""ball-of-paint: two visitors take turns at painting a ball that is made of nothing but coats of paint, in a shed near Alexandria, Indiana; one of the Indiana series, held for 17 May 2029, on a 64x64 LED panel.

The picture. A shed of upright grey-green boards with one tall window; its light falls in a slant on the far end of the wall and nowhere else. From a steel beam hangs, on a chain, a ball bigger than either of the people beside it, a little lumpy, with a drip set hard at its foot. Round the eye at its top nobody rolls: there the older coats show as thin bands of violet, mustard, blue and rose. On the left a woman of thirty with a black bob and white overalls with rolled sleeves, a spot of rose and one of mustard on it; on the right a tall man with short grey hair and a lilac shirt. At the front edge stand four paint trays, two for each of them.

The story (48 frames at 200 ms, on a three-frame beat). The ball is blue. She sets a wet orange roller to it, and with every stroke the ball turns one lane on its hook, so that the orange walks away from her round the front until there is no blue left. She steps back, a hand on her hip, her chest out and at last her eyes shut, she is that content. He has been ready with green for a while. When she looks again, a strip of green has come up on the other side. She looks at her roller, goes to the tray and comes back with rose, just as he steps back with his hand on his hip and shuts his eyes. Rose covers green, blue covers rose.

How the loop closes. Four coats, two each: orange, green, rose, blue. The last one is the blue the first one began on, and she stands there with orange. Her strokes turn the ball one way and his turn it back by as much, so the bands at the top are in their first place as well.

The face. The light text pair stands on the shaded upper wall above the beam, the window beside it at the edge; the ball hangs low on a short chain from a beam at row 25, and all that moves stays under row 28. The art version raises beam and window, and the ball is a little rounder, on a longer chain.

The paint. Four coats (and the two older ones) are ramps made for this picture, `in_coat*`, with the same lightness at every step (L* 18, 36, 52, 66, 80, 94), so that one coat over another is a change of hue only and the ball can change colour four times in ten seconds without a jump. The lanes run upright and follow the curve; the light lies on the ball in broad flat planes and there are no ribs.

Facts, each from a page that was read. Indiana Destination Development, the state's travel site: begun in 1977, more than thirty thousand coats, in a small building of its own, more an oval than a true ball; its two pages give nearly 12,000 and over 4,000 pounds. City of Alexandria, on the state's site: more than 24,000 coats, over four tons, begun as a baseball, visitors add a layer. Indiana Public Media, 2026: coat number 29,807, over 11,000 pounds, visitors choose a colour and roll it on. Reuters, 2015: heavy chains and an industrial hook, a coat takes eight minutes or less, about 1,200 visitors a year, about 5,000 pounds. It gives fourteen feet as the width, up from nine in 2004; nine feet was the girth in 2004 by a report in the Ball State Daily of which only a summary was seen, so fourteen feet is taken here as the girth, and that makes the ball 1.36 m across. National Center for Health Statistics: men 175 cm, women 161 cm on average.

Sizes. 12 px to the metre. She is 20 rows high, 1.67 m, he 22, 1.83 m. The ball is 27 px wide and 23 high on the face, 28 by 28 in the art version: 2.3 m wide and up to 2.3 m high, about 1.7 times as wide as the real one. A roller sleeve of 23 cm is 2.8 px and drawn as four; the tray is six.

Where it departs from them. The ball is taller than a person, as the plan wants it; the real one, stood on the floor, would come to about the chest. It turns easily; five tons would not. Real coats need to dry; these wait for nobody. The certificates and names on the wall are left out.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ball-of-paint'
FRAMES, SPEED = 48, 200
META = {"title": "One More Coat", "category": "creative",
        "description": "In a shed near Alexandria, Indiana, hangs a ball bigger than anybody who comes to see it, and it is made of nothing but paint, thousands of coats of it. A visitor in white overalls rolls on today's coat, orange over blue, and steps back with a hand on her hip. Behind the ball the next visitor is already waiting with green. She looks at her roller, and goes to fetch the rose. "
                       "#indiana #paint #roadside #colour #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_concrete': pk.make_ramp(['#2C2A3C', '#54505E', '#86807E', '#B8A894', '#E4CCA4', '#FFF2D0']),
    'in_coatblue': pk.make_ramp(['#002F4B', '#005A89', '#0883C3', '#04A9FB', '#97CBFF', '#E2EFFF']),
    'in_coatorange': pk.make_ramp(['#472307', '#844314', '#C0631D', '#EE853A', '#FEB78A', '#FFEADE']),
    'in_coatgreen': pk.make_ramp(['#043415', '#00632B', '#008F42', '#2BB75E', '#8FD79E', '#E1F2E3']),
    'in_coatrose': pk.make_ramp(['#4F182E', '#942F59', '#D74482', '#FF6FA6', '#FFB0CA', '#FDE9EF']),
    'in_coatplum': pk.make_ramp(['#37234A', '#69448C', '#9964CC', '#C286F9', '#DEB7FE', '#F5EAFC']),
    'in_coatmustard': pk.make_ramp(['#3A2A00', '#6D5000', '#9D7600', '#C8991A', '#E6C27C', '#F8ECDB']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_silverforenoon': pk.make_ramp(['#1C4468', '#3A6C94', '#7299B8', '#A9C3D2', '#D6E2E4', '#FAFCF6']),
    'in_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'in_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'in_shedwall': pk.make_ramp(['#0C1626', '#18303E', '#335052', '#747660', '#C6AA70', '#FBE8B8']),
    'in_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'in_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'in_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'in_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'in_whooper': pk.make_ramp(['#5C6888', '#8E9AB2', '#BEC6CE', '#E4E4DE', '#FAF6EA', '#FFFFFC']),
})
# drawn in quarter steps
FINE = ('in_concrete', 'in_silverforenoon', 'in_shedwall',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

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
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def at_pose(table, p):
    """What a table of (first frame: state) says at frame p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- the plan: middle and half axes of the ball, and the rows of the beam
BALL = {False: (32, 46.0, 13.4, 11.4), True: (31.4, 42.4, 13.8, 13.7)}
CHAIN = 32
EDGES = 18, 45                          # the columns the visitors and trays are placed from
BEAM = {False: (25, 26), True: (2, 5)}
FLOOR, FEET = 55, 60


# ---- what happens. Four coats of eight poses each; COATS: (colour, the side it is rolled on from)
COATS = (('in_coatorange', -1), ('in_coatgreen', 1), ('in_coatrose', -1), ('in_coatblue', 1))
LANES = 5
#        one visitor's 24 frames for a coat, the other one's come twelve frames later: the arms' state
DOES = {0: 'high', 1: 'low', 3: 'high', 4: 'low', 6: 'high', 7: 'low', 9: 'proud', 10: 'smug', 13: 'look', 15: 'walk', 16: 'dip', 18: 'walk', 19: 'ready'}
#        and the way: columns back from the ball for the body, the near foot and the far foot, and the foot whose heel is up. A step: one foot goes ahead and stays there, then the body is over it and the other foot closes.
#        In the first of the two coats the next colour stands nearer the ball; in the second it is in reach from where the visitor stands, so nobody walks
WAY = ({0: (0, 0, 0, ''), 9: (2, 4, 0, 'far'), 10: (4, 4, 4, ''), 15: (1, 4, -2, 'near'), 16: (-2, -2, -2, ''), 18: (1, 4, -2, 'far'), 19: (4, 4, 4, ''), 22: (2, 4, 0, 'near')},
       {0: (0, 0, 0, ''), 9: (2, 4, 0, 'far'), 10: (4, 4, 4, ''), 22: (2, 4, 0, 'near')})
TRAYS = {'in_coatorange': -9, 'in_coatrose': -2, 'in_coatblue': -3, 'in_coatgreen': 4}      # first column, from the ball's edge on that side


def top_row(art):
    """The first row of the ball."""
    return int(BALL[art][1] - BALL[art][3]) + 1


def shed(T, art):
    """The wall of upright boards, the window with its one bar, the floor and the light that lies on it."""
    stops = ((0, 4.0), (16, 4.7), (30, 5.5), (54, 6.0)) if art else ((0, 2.6), (12, 3.0), (25, 3.3), (31, 5.0), (54, 6.0))
    T.put(YY < FLOOR, 'in_shedwall', whole(np.interp(YY, *zip(*stops)) + np.where(XX < 22, .3, np.where(XX > 48, -.3, 0)), 2))
    T.lift((XX % 9 == 4) & (YY < FLOOR), -.5)
    T.put(YY >= FLOOR, 'in_concrete', whole(4.4 + .1 * (YY - FLOOR), 2))
    T.put(YY == FLOOR, 'in_shedwall', 1.6)
    x0, y0, x1, y1 = (2, 9, 14, 30) if art else (1, 5, 9, 20)
    T.put(box(x0 - 1, y0 - 1, x1 + 1, y1 + 1), 'in_shedwall', 6.4)
    T.put(box(x0, y0, x1, y1), 'in_silverforenoon', whole(np.interp(YY, (y0, y1), (6.4, 7.6)), 2))
    T.put(box((x0 + x1) // 2, y0, (x0 + x1) // 2, y1), 'in_shedwall', 5.0)
    T.put(box(x0 - 2, y1 + 2, x1 + 2, y1 + 2), 'in_shedwall', 7.4)
    # the light of the window on the far end of the wall
    top = 30 if art else 31
    T.lift(poly([(46, top), (64, top + 7), (64, 54), (46, 49)]) & (YY < 54), 2.6)


def hung(T, art):
    """The steel beam, the chain and the hook."""
    y0, y1 = BEAM[art]
    cx = CHAIN
    T.put((YY >= y0) & (YY <= y1), 'in_steel', 2.0)
    T.put(YY == y0, 'in_steel', 3.0)
    T.put(YY == y1, 'in_steel', 1.0)
    y1 += 1
    end = top_row(art) - 2
    # rings seen from the front and links seen edge-on by turns; counted from below, so that the last ring always hangs whole in the eye
    for y in range(y1, end):
        k = (end - y) % 4
        if k != 3:
            T.put(box(cx - 1, y, cx - 1, y), 'in_steel', 8.4)
            T.put(box(cx + 1, y, cx + 1, y), 'in_steel', 7.0)
        T.put(box(cx, y, cx, y), 'in_steel', 1.0 if k == 1 else 5.0)


def eye(T, art):
    """The eye the ball hangs by, five wide; its legs go into the paint."""
    cx, y = CHAIN, top_row(art) - 2
    T.sprite(['.lll.', 'l...k', 'l...k'], cx - 2, y + 2, {'l': ('in_steel', 7.6), 'k': ('in_steel', 5.6)})


def ball(T, art, p):
    """The ball: hundreds of flat old coats at the top round the hook, today's coat and the one it covers, in upright lanes. It turns a lane on its hook with every stroke."""
    cx, cy, a, b = BALL[art]
    c, k = p // 8, p % 8
    new, side = COATS[c]
    old = COATS[c - 1][0]
    n = min(k, LANES)
    X, Y = (XX - cx) / a, (YY - cy) / b
    ang = np.arctan2(Y, X)
    r = (np.abs(X) ** 2.3 + np.abs(Y) ** 2.3) ** (1 / 2.3) / (1 + .006 * np.cos(3 * ang + .6) + .010 * np.cos(5 * ang - 1.0))
    on = r <= 1
    drip = box(CHAIN - 5, cy + b - 3, CHAIN - 5, cy + b + 1)
    lit = .62 * np.sqrt(np.clip(1 - r * r, 0, 1)) - .5 * X - .55 * Y
    wide = np.sqrt(np.clip(1 - Y * Y, .05, 1)) ** .7
    u = np.clip(X / wide, -1, 1)
    # how far the ball has turned, in lanes: away from the one who rolls
    turned = {0: n, 1: LANES - n, 2: n, 3: LANES - n}[c]
    lane = (np.degrees(np.arcsin(u)) + 90) / 36.0 - turned
    step = whole(3.7 + 2.4 * lit + 1.5 * (vn(lane + 10, Y * 2.2 + 5, 1.0, 3) - .5) * (1 - u ** 4), 1)
    T.put(on | drip, old, np.clip(step, 2.6, 6.6))
    fresh = (u * side > np.cos(np.pi * n / LANES) - 1e-9) if n else np.zeros_like(on)
    T.put((on | drip) & fresh, new, np.clip(step, 2.6, 6.6))
    T.lift(on & fresh & (u * side > np.cos(np.pi / LANES)) & (k < 7) & (r < .93) & (np.abs(Y) < .55), .8)
    # the older coats
    jag = np.array([0, 1, 0, 2, 1, 0, 2, 0, 1, 1])[np.floor(lane).astype(int) % 10]
    edge = np.floor(cy - .70 * b) + jag
    top = on & (YY < edge)
    chip = _hash(np.floor(lane * .8 + .37 * np.floor(YY - cy + .5)), np.floor(YY - cy + .5), 5)
    for q, name in ((0, 'in_coatplum'), (.3, 'in_coatmustard'), (.55, 'in_coatblue'), (.78, 'in_coatrose')):
        T.put(top & (chip >= q), name, np.clip(step, 3, 6))


# ---- the visitors. Both are drawn on a sheet of their own looking right, the nose on column 20 and the shoes on row 40
WHO = {'she': dict(s=('in_skinwheat', 5.6), m=('in_skinwheat', 4.8), n=('in_skinwheat', 5.8), e=('in_hair', 0), q=('in_skinwheat', 2.6), h=('in_hair', .8), H=('in_hair', 2.0), c=('in_whooper', 6.8), C=('in_whooper', 4.8), a=('in_whooper', 7.6), k=('in_whooper', 8.6),
                   j=('in_whooper', 6.8), J=('in_whooper', 4.4), f=('in_denim', 2.4), F=('in_denim', 1.6), v=('in_coatrose', 5), z=('in_coatmustard', 5)),
       'he': dict(s=('in_skincoffee', 4.7), m=('in_skincoffee', 4.0), n=('in_skincoffee', 5.0), e=('in_hair', 0), q=('in_skincoffee', 2.0), h=('in_greystone', 6.0), H=('in_greystone', 7.0), E=('in_skincoffee', 3.8), c=('in_violetshade', 7.0), C=('in_violetshade', 6.0), a=('in_violetshade', 8.2), k=('in_violetshade', 8.4),
                  j=('in_denim', 3.0), J=('in_denim', 2.0), f=('in_darkwood', 2.6), F=('in_darkwood', 1.8))}
HEAD = {'she': ['..hhhh..', '.hHHhhh.', 'hhhhsss.', 'hhhsses.', 'hhhssssn', 'hhhssss.', 'hhhsmms.', '.hhsss..'],
        'he': ['..hhhh..', '.hHHhhh.', 'hhhhsss.', 'hhssses.', 'hsEssssn', '.sEssss.', '.sssmms.', '..ssss..']}
BODY = {'she': ['...ss...', '.ckkkC..', '.cCCccC.', '.cccccC.', '.cccvcC.', '.cccCCC.', '.ccccCC.', '.jj.JJ..', '.jj.JJ..', '.jj.JJ..', '.jz.JJ..', '.fffFFF.'],
        'he': ['...ss...', '.kccck..', '.cccccC.', '.cccccC.', '.cccccC.', '.cccccC.', '.cccccC.', '.jj.JJ..', '.jj.JJ..', '.jj.JJ..', '.jj.JJ..', '.jj.JJ..', '.jj.JJ..', '.fffFFF.']}
SHOULDER = {'she': (16.4, 30.6), 'he': (16.4, 28.6)}
BONE = {'she': 3.1, 'he': 3.3}
#        far arm with the roller, near arm: wrist from the shoulder; then how the roller is held and the head's shift
HIP, SIDE = (-.4, 4.0), (0, 6.0)
#        the bent arm's columns on the sheet, from the shoulder down to the wrist: the elbow three behind the back
AKIMBO = ((12, 13), (11, 12), (11, 12), (12,), (13,))
HOLD = {'high': ((5.4, -2.6), SIDE, 'on', (0, 0)), 'low': ((5.6, 1.6), SIDE, 'on', (0, 0)),
        'proud': ((4.7, 1.8), HIP, 'up', (-1, 0)), 'smug': ((4.7, 1.8), HIP, 'up', (-1, 0)), 'look': ((4.6, 2.4), SIDE, 'down', (1, 1)),
        'walk': ((4.6, 2.4), SIDE, 'down', (1, 1)),
        'dip': ((3.0, 5.3), SIDE, 'down', (1, 1)), 'ready': ((4.7, 1.8), SIDE, 'up', (0, 0))}
#        the roller from the fist: a handle, a bent wire and the sleeve
ROLLER = {'up': [(1, -1, 'g'), (1, -2, 'g'), (2, -3, 'w'), (3, -3, 'w'), (4, -3, 'w'), (5, -4, 'w'), (5, -5, 'w'), *((i, -6, 'r') for i in range(1, 5)), *((i, -5, 'R') for i in range(1, 5))],
          'on': [(2, -1, 'g'), (3, -2, 'g'), (4, -3, 'w'), (5, -3, 'w'), (6, -3, 'w'), (7, -4, 'w'), *((i, -5, 'r') for i in range(3, 7)), *((i, -4, 'R') for i in range(3, 7))],
          'down': [(1, 2, 'g'), (1, 3, 'g'), (2, 4, 'w'), (3, 4, 'w'), (4, 4, 'w'), (5, 5, 'w'), *((i, 6, 'R') for i in range(1, 5)), *((i, 5, 'r') for i in range(1, 5))]}
ARMS = []


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


def legs(L, who, near, far, up, sink):
    """Two legs in a step: how far each foot is ahead of its place under the hip, and which one has its heel up. Hip to sole is as long as standing: where the feet are wide apart the body sinks."""
    C = WHO[who]
    top = 41 - sum('j' in row for row in BODY[who]) - 1
    for name, hip, off, ink, shoe in (('far', 17, far, 'J', 'F'), ('near', 14, near, 'j', 'f')):
        heel = up == name
        end = 38 if heel else 39
        n = end - top - sink + 1
        for q in range(n):
            col = hip + int(np.floor(off * (q + 1) / n + .5))
            for i in (0, 1):
                L.dot(col + i, top + sink + q, *C[ink])
        for i in range(3):
            L.dot(hip + off + i, 40 - (heel and i == 0), *C[shoe])
        if heel:
            L.dot(hip + off + 1, 39, *C[shoe])


def visitor(T, who, state, x, paint, turn=False, near_foot=0, far_foot=0, up=''):
    """One visitor with the nose on column x, the roller wet with `paint`; the feet as in legs()."""
    C, S, L = WHO[who], Tones(), Tones()
    stands, sink = not (near_foot or far_foot or up), int(abs(near_foot - far_foot) > 4)
    far, near, how, (hx, hy) = HOLD[state]
    a = SHOULDER[who]
    tool = {'g': ('in_whooper', 8.6), 'w': ('in_steel', 6.4), 'r': (paint, 7.0), 'R': (paint, 3.6)}

    def reach(name, shoulder, wrist):
        e = joint(shoulder, wrist, 1, BONE[who])
        ARMS.append((who, state, name, shoulder, e, wrist))
        return e, int(np.floor(wrist[0] + .5)), int(np.floor(wrist[1] + .5))

    # the far arm with the roller
    s, w = (a[0] + 1, a[1]), (a[0] + 1 + far[0], a[1] + far[1])
    e, i, j = reach('far', s, w)
    S.put(along(e, (e[0] + .8 * (w[0] - e[0]), e[1] + .8 * (w[1] - e[1])), .7), *C['s' if who == 'she' else 'C'])
    S.put(along(s, e, .8), *C['C'])
    for u, v, t in ROLLER[how]:
        S.dot(i + u, j + v, *tool[t])
    S.put(box(i, j, i + 1, j + 1), *C['s'])
    if stands:
        S.sprite(BODY[who], 13, 40, C)
    else:
        legs(L, who, near_foot, far_foot, up, sink)
        S.sprite(BODY[who][:7], 13, 46 - len(BODY[who]) + 1, C)
    top = 40 - len(BODY[who])
    proud = near is HIP
    if proud:                                                                # the chest out
        S.put(box(19, top + 3, 19, top + 5), *C['c'])
        S.put(box(20, top + 3, 20, top + 4), *C['C'])
    # the near arm: at the side, two wide with a line of shade in front, or the hand on the hip and the wall in the triangle behind the back
    s = (a[0] - 2.3, a[1] + .4) if proud else (a[0] - .45, a[1] - (.5 if who == 'she' else 0))
    w = s[0] + near[0], s[1] + near[1] + (.4 if who == 'he' and not proud else 0)
    e, i, j = reach('near', s, w)
    i = int(w[0] + .4 * proud)
    for y in range(top + 3, j + proud):
        bare = who == 'she' and y > e[1] + (.5 if proud else 0)
        for col, ink in zip(AKIMBO[y - top - 3] if proud else (15, 16), 'sm' if bare else 'aC'):
            S.dot(col, y, *C[ink])
    S.put(box(i, j, i + 1, j + 1), *C['s'])
    head = [row.replace('e', 'q') for row in HEAD[who]] if state == 'smug' else HEAD[who]      # eyes shut, quite content
    S.sprite(head, 13 + hx, top + hy, C)
    for sheet, down in ((L, 0), (S, sink)):
        for v, h in zip(*np.nonzero(sheet.step >= 0)):
            T.dot(x + (20 - h if turn else h - 20), FEET + v - 40 + down, sheet.names[sheet.name[v, h]], sheet.step[v, h])


def tray(T, x, paint):
    """A flat paint tray: a pale rim and paint in it."""
    T.put(box(x, 61, x + 5, 63), 'in_steel', 7.4)
    T.put(box(x + 1, 62, x + 4, 62), paint, 5.0)
    T.put(box(x, 63, x + 5, 63), 'in_steel', 5.4)


def scene(f, art):
    """Frame f. The ball keeps the beat of three frames; the visitors walk in every frame."""
    p = beat(f)
    T = Tones()
    shed(T, art)
    cx, cy, a, b = BALL[art]
    T.lift((((XX - cx - 2) / a) ** 2 + ((YY - 59.5) / 2.2) ** 2 < 1) & (YY > FLOOR), -1.5)
    hung(T, art)
    ball(T, art, p)
    eye(T, art)
    left, right = EDGES
    for paint, x in TRAYS.items():
        tray(T, x + (left if paint in (COATS[0][0], COATS[2][0]) else right), paint)
    for who, first, near, turn in (('she', 0, left - 4, False), ('he', 12, right + 4, True)):
        t, coat = (f - first) % 24, (f - first) // 24 % 2
        back, n, r, up = at_pose(WAY[coat], t)
        paint = COATS[((coat + (t >= 16)) * 2 + turn) % 4][0]
        visitor(T, who, at_pose(DOES, t), near + (back if turn else -back), paint, turn, back - n, back - r, up)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the ball of paint')


if __name__ == '__main__':
    skies = {'the shed wall': [(y, pk.shade('in_shedwall', s)) for y, s in ((0, .8), (24, 2.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
