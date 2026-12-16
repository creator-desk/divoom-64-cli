"""perseid-campfire-prairie: friends on a blanket by a prairie lake watch the Perseids, for the night of the shower's peak, in the Alberta series on a 64x64 LED panel.

The picture. A clear August night on the flat prairie. The Milky Way leans down the right side of the sky, blue and silver, with two dark lanes, over a still lake that holds the paler horizon and a few of the stars. On our shore three friends
share a pale wool blanket: two lie on their backs with their knees up and their heads together, and one is propped on an elbow behind them. Beside them a low bed of embers glows in a ring of stones, farther back a small ridge tent is dimly lit
from inside, and on the left an owl sits on a fence post among the reeds. People, owl, post and ring are drawn at about 8 px to the metre (the owl a little larger); the tent stands farther off.

The meteors. Perseids seem to stream from one point, the radiant, so every path starts on a line from P['radiant'] and runs straight away from it: (first pose, (column, row, length)). Each streak grows behind its head for three poses and then fades
for five, its oldest end first. Their slopes and lengths are all unlike, and at most two show at once, one of them nearly gone.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Quiet. A long meteor crosses the sky, and the friend on one elbow points at it. A steep short one falls on the right. A third comes on the left, and the friend in yellow
lifts an arm; the owl turns its head towards the fourth; two sparks leave the embers, which breathe once a loop. Quiet again. The loop opens at pose TURN of the story, so that frame 0, the still picture, has the long meteor and the pointing hand.

The face. The horizon is two rows lower, the Milky Way keeps to the right of the clock, and the meteors fall beside the text and in the band under it. Nothing at x 10-54 above row 28 changes, and the sky within 2 px of the digits is plain.

Ramps: ab_night, _skin, _fur, _yellow, _teal, _denim, _plum, _red, _white, _orange and _timber are the series'; the ab_perseid_ ones are this design's. Helpers to copy: night, meteor (with path), lake, ember_light, fire, owl, reeds, blanket."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'perseid-campfire-prairie'
FRAMES, SPEED = 48, 200
META = {"title": "Perseids", "category": "nature",
        "description": "Friends lie on a blanket beside a prairie lake in Alberta on the night of the Perseids, pointing at the shooting stars, while the embers glow and an owl looks on from a fence post. "
                       "#perseids #alberta #pixelart"}
# the series' light pair, for dusk and night: a clock in cream and a date in canola gold
TEXT_LIGHT = ('#FFF4DC', '#FFD68C')

pk.register_ramps({
    # prairie night and the Milky Way: ink (0-1), deep blue (2-4), blue (5-6), lilac blue (7-8), star cream (9-10)
    'ab_night': pk.make_ramp(['#040A28', '#081B4C', '#133876', '#3456A4', '#8C96D2', '#FFF4DE']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ab_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # brown fur, bark, hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'ab_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
    # yellow: life jackets, raincoats, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'ab_yellow': pk.make_ramp(['#68304C', '#B86A3C', '#F0A834', '#FFD64A', '#FFEE96', '#FFFCDE']),
    # aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'ab_teal': pk.make_ramp(['#10325E', '#127088', '#22A8A4', '#60D6C2', '#B2F0DC', '#F4FEF0']),
    # blue cloth and denim: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'ab_denim': pk.make_ramp(['#101E58', '#22468C', '#3C74C0', '#70A8E2', '#B0D6F4', '#F2F8F8']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'ab_plum': pk.make_ramp(['#26145A', '#542C88', '#8A52B8', '#BC8CD8', '#E4C4EE', '#FCF2FA']),
    # bright red: the canoes, a footbridge, a jacket: plum (0-1), deep red (2-3), red (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'ab_red': pk.make_ramp(['#400C3C', '#82103E', '#C61C38', '#F24436', '#FF8E6A', '#FFDCBE']),
    # white and cream paint, aprons, hulls: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'ab_white': pk.make_ramp(['#4C6AB4', '#8AA4DA', '#C4D0EC', '#F0EAE4', '#FFF6E0', '#FFFFFA']),
    # orange: life jackets, tents, coals: wine (0-1), red (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'ab_orange': pk.make_ramp(['#4A1640', '#A02E3E', '#EC5E30', '#FF9440', '#FFC482', '#FFEED2']),
    # weathered grey timber: ink violet (0-1), slate (2-3), silver mauve (4-5), warm silver (6-7), sunlit (8-10)
    'ab_timber': pk.make_ramp(['#22224E', '#4A4672', '#7E7292', '#B2A0A2', '#DECAB2', '#FFF0D6']),
    # ---- this design's own
    # night grass, bare to the embers' light: ink blue (0-1), blue green (2-3), moss (4-5), amber straw (6-8), gold (9-10)
    'ab_perseid_grass': pk.make_ramp(['#08142E', '#0E2E46', '#1E4C4C', '#6A6444', '#C88A4A', '#FFCE7C']),
    # the embers: char (0-1), deep red (2-3), red orange (4-5), orange (6-7), gold (8), pale gold (9-10)
    'ab_perseid_ember': pk.make_ramp(['#1E1028', '#6A1830', '#D03A28', '#FF7A2E', '#FFC04E', '#FFF0B4']),
    # ring stones: ink violet (0-1), slate (2-4), rose brown (5-6), amber (7-8), pale (9-10)
    'ab_perseid_stone': pk.make_ramp(['#14143A', '#34365E', '#5E587E', '#A06A62', '#E49A5C', '#FFD696']),
    # the blanket, pale wool at night: indigo (0-1), slate lilac (2-3), mauve (4-5), dusty rose (6), warm cream (7-10)
    'ab_perseid_blanket': pk.make_ramp(['#2A2658', '#545088', '#8880AE', '#C2A8B4', '#F2D0AE', '#FFF0D0']),
    # a meteor's light over the night: the night's own blue (0-2), teal blue (3-4), glacial turquoise (5-6), mint (7-8), white (9-10)
    'ab_perseid_trail': pk.make_ramp(['#102A5C', '#1E4C88', '#3484B4', '#70C8D0', '#C4F0E0', '#FFFFF4']),
})
FINE = ('ab_night',)                    # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)
TURN = 8                              # the pose of the story the loop opens on, so that frame 0 has the long meteor and the pointing hand


# ---- the sky

def night(T, P):
    """The night sky, the soft Milky Way and the stars. P['river']: the spine as (column, row) points, the half width, and clouds and dark lanes as (row, columns off the spine, rows of reach, columns of reach, steps)."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    V = P['river']
    d = XX - np.interp(YY, [q[1] for q in V['spine']], [q[0] for q in V['spine']]) + 3.0 * (vn(XX, YY, 7.0, 3) - 0.5)
    up = V['lift'] * np.exp(-(np.abs(d) / V['half']) ** 2.4)
    for a, b, rs, rd, much in V['clouds']:
        up = up + much * np.exp(-((YY - a) / rs) ** 2 - ((d - b) / rd) ** 2)
    up = up * (0.72 + 0.56 * vn(XX + 0.4 * YY, YY * 0.6, 2.6, 5)) * ease((P['shore'] + 1 - YY) / 12.0)      # it sinks into the haze over the horizon
    if 'clear' in V:
        x, low = V['clear']
        up = up * np.where(YY < low, ease((XX - x) / 3.0), ease((XX - x + 2.2 * (YY - low)) / 3.0))
    T.put(YY < P['shore'], 'ab_night', np.clip(s + np.round(up * 2) / 2, 0, 8.2))
    for x, y, v in P['stars']:
        T.dot(x, y, 'ab_night', v)


def tone(T):
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im @ np.array([0.299, 0.587, 0.114])


def path(P, at):
    """The line of one meteor: from its first point on, straight away from the radiant. at: (first column, first row, length in px)."""
    (rx, ry), (x, y, long) = P['radiant'], at
    r = math.hypot(x - rx, y - ry)
    return x, y, (x - rx) / r, (y - ry) / r, long


GROW = (0.42, 0.76, 1.0, 1.0)                                             # how far along its path the head is, pose by pose
HEAD = (1.0, 1.0, 1.0, 0.72, 0.36, 0.0)                                   # how bright the head is
WORN = (0.0, 0.0, 0.0, 0.10, 0.28, 0.46, 0.64, 0.82)                      # how much of the tail is gone, its oldest part first


def meteor(T, P, at, n):
    """One Perseid at its pose n: a slim streak that grows for three poses behind a bright head, and then fades for five from its oldest end on."""
    if not 0 <= n < len(WORN):
        return
    x, y, dx, dy, long = path(P, at)
    far = GROW[min(n, 3)] * long
    along = (XX - x) * dx + (YY - y) * dy
    off = np.abs((XX - x) * dy - (YY - y) * dx)
    u = along / long
    body = np.clip(u, 0, 1) ** 0.75 * 8.6 * (1 - WORN[n]) - 5.0 * np.clip(WORN[n] * 1.5 - u, 0, 1) + 0.6
    wide = np.where(off < 0.5, 0.0, np.where((u > 0.5) & (off < 0.8) & (long > 16), 4.4, 10.0))                    # a crisp line: the pixel beside it only where the line passes between two
    s = body - wide - (1.0 if long < 16 else 0.0)
    here = (along >= -0.5) & (along <= far + 0.5)
    h = HEAD[n] if n < len(HEAD) else 0.0
    s = np.where((along > far - (2.2 if long > 16 else 1.2)) & (off < (0.95 if long > 16 else 0.5)), np.maximum(s, 10.0 * h - 3.0 * (off > 0.6)), s)
    lum = colours('ab_perseid_trail', whole(np.clip(s, 0, 10), 2)) @ np.array([0.299, 0.587, 0.114])
    sky_ = T.name == T.index('ab_night')
    T.put(here & sky_ & (s > 1) & (lum > tone(T) + 5), 'ab_perseid_trail', whole(np.clip(s, 0, 10), 2))


# ---- the lake and its shores

def lake(T, P):
    """The still lake: the sky turned over about the far shore on its own ramp, a step and a half darker, a level streak here and there, then the mirrored stars by hand."""
    top, shore = P['water'], P['shore']
    q = YY - top
    sky_row = np.clip(shore - 1 - q * 1.6, 0, N - 1).astype(int)
    s = T.step[sky_row, XX.astype(int)]
    base = np.interp(sky_row, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    s = base + 0.5 * np.clip(np.where(s <= 8.2, s, 0) - base, 0, 2.0) - 1.1 - 0.5 * (vn(XX / 8.0, YY, 1.0, 6) > 0.66) + 0.5 * (vn(XX / 8.0, YY, 1.0, 9) > 0.74)
    T.put(q >= 0, 'ab_night', whole(np.clip(s, 0.5, 8), 2))
    for x, y, v in P['glints']:
        T.dot(x, y, 'ab_night', v)


def far_shore(T, P):
    """The flat prairie beyond the lake: one level dark line."""
    crest = np.round(np.interp(XX, *zip(*P['far'])))
    T.put((YY >= crest) & (YY < P['water']), 'ab_perseid_grass', np.where(YY == crest, 1.6, 0.8))


def ember_light(P, p):
    """The steps the embers add to the ground at each pixel: a pool broken by the grass, strongest beside the ring, breathing slowly."""
    x, y = P['fire']
    d = np.hypot((XX - x) / P['reach'], (YY - y) / (0.52 * P['reach'])) + 0.16 * (vn(XX, YY, 3.0, 8) - 0.5)
    return np.round((4.6 + 0.4 * math.sin(2 * math.pi * p / BEATS)) * np.exp(-(d * 1.25) ** 2) * 2) / 2


def bank(T, P, p):
    """Our shore: short dark prairie grass with a ragged edge at the water, upright tufts, the embers' light on it."""
    edge = np.interp(XX, *zip(*P['bank'])) - 1.4 * (vn(XX, 0 * XX, 1.3, 12) > 0.62)
    on = YY >= np.round(edge)
    n = vn(XX, YY * 0.45, 1.5, 14)
    lit = ember_light(P, p)
    s = 1.9 + (0.7 * (n > 0.64) - 0.7 * (n < 0.30)) * np.where(lit > 1, 0.75, 1.0) - 0.5 * np.clip((YY - 54) / 10, 0, 1) + 0.6 * (YY - np.round(edge) < 1)
    T.put(on, 'ab_perseid_grass', np.clip(s + lit, 0, 9))


def reeds(T, P):
    """Reeds at the water's edge: separate stiff blades, unlike heights and slants, a few heads, over a low dark heart."""
    for x, foot, tall, lean, head in P['reeds']:
        for j in range(tall):
            T.dot(math.floor(x + lean * j * j / tall + 0.5), foot - j, 'ab_perseid_grass', 1.0 + 1.6 * j / tall)
        if head:
            at = math.floor(x + lean * tall + 0.5)
            for j in range(3):
                T.dot(at, foot - tall + 3 - j, 'ab_fur', 2.2)


# ---- the owl on its post

# k dark plumage, m the bars on the breast, e an eye, b the bill, r the edge lit by the embers, f feet
OWL = {
    'front': ['.k...k.', '.kkkkk.', '.ekkek.', 'kkkbkkr', 'kmkmkkr', 'kkmkmkr', '.kmkkr.', '..fkf..'],
    'right': ['..k..k.', '.kkkkk.', '.kkekke', 'kkkkkbr', 'kmkmkkr', 'kkmkmkr', '.kmkkr.', '..fkf..'],
}


def owl(T, P, pose):
    x, top, foot = P['post']
    W = 'ab_timber'
    for y in range(top, foot + 1):
        T.dot(x, y, W, 1.2)
        T.dot(x + 1, y, W, 3.4 if y > top else 4.0)
    T.dot(x, top, W, 2.6)
    for x0, y0, x1, y1 in P['wires']:                                     # the wire leaves on one side only, so it makes no cross with the post
        for a, b in pk.line(x0, y0, x1, y1):
            T.dot(a, b, W, 1.4)
    T.sprite(OWL[pose], x - 2, top - 1, dict(k=('ab_fur', 0.7), m=('ab_fur', 4.2), e=('ab_yellow', 5.4), b=('ab_fur', 7.0), r=('ab_fur', 4.6), f=('ab_fur', 3.0)))


# ---- the blanket and the three on it

def blanket(T, P, p):
    """A pale wool blanket on the grass, seen from standing height: one violet stripe near each end, its near edge in shade, the side by the embers warmer."""
    B = P['blanket']
    (x0, top), (x1, _), (x2, low), (x3, _) = B['pts']
    on = poly(B['pts'])
    v = (YY + 0.5 - top) / (low - top)
    across = (XX - x0 - (x3 - x0) * v) / (x1 - x0 + (x2 - x3 - x1 + x0) * v)
    a, b, c, d = B['ends']
    s = 3.4 + 0.6 * ember_light(P, p) + 0.8 * (YY == np.floor(top + 1)) - 1.2 * (YY >= low - 1)
    T.put(on, 'ab_perseid_blanket', np.clip(s, 0, 9))
    T.put(on & (((across > a) & (across < b)) | ((across > c) & (across < d))), 'ab_plum', 2.6 + 0.5 * ember_light(P, p))


# on one elbow behind the others, the far arm free to point: h hair, s S skin, c C top, t T trousers, u shoes; capitals face the embers
PROPPED = {
    'rest': ['...hsS..........', '..hheS..........', '..hhss..........', '...hs...........', '..cccC..........', '.ccccCC....tT...', '.cc.cccCttttTT..', 'cc...cccttttttT.', 'ss....ccttt..tuu'],
    'half': ['...hsS..........', '..hheS..........', '..hhss..sS......', '...hs.cC........', '..cccCC.........', '.ccccC.....tT...', '.cc.cccCttttTT..', 'cc...cccttttttT.', 'ss....ccttt..tuu'],
    'point': ['..........SS....', '..........s.....', '...hsS...cC.....', '..hheS..cC......', '..hhss.cC.......', '...hs.cC........', '..cccCC.........', '.ccccC.....tT...', '.cc.cccCttttTT..', 'cc...cccttttttT.', 'ss....ccttt..tuu'],
}
# on their backs, faces up, knees bent; the one on the left has the head to the right and an elbow out behind it, the other lifts an arm to point later
FLAT = {
    'right': ['..........TT.....', '.........tTTT....', '..ss....ttttTT...', '.hseS..cttt.tTT..', 'hhssSsccCCt..tTT.', 'hhhsscccccc...TT.', '.hh.cccccc....uuu'],
    'raise': ['...SS............', '....s............', '....cC....TT.....', '.....cC..tTTT....', '..ss..cCttttTT...', '.hseS..cttt.tTT..', 'hhssSsccCCt..tTT.', 'hhhsscccccc...TT.', '.hh.cccccc....uuu'],
    'lift': ['..........TT.....', '....sS...tTTT....', '..ss.cCcttttTT...', '.hseS..cttt.tTT..', 'hhssSsccCCt..tTT.', 'hhhsscccccc...TT.', '.hh.cccccc....uuu'],
    'left': ['.....TT..........', '....TTTt.........', '...TTtttt....ss..', '..TTt.tttCC.Sesh.', '.TTt..tCCCCsSsshh', '.TT...ccccccsshhh', 'uuu....cccccc.hh.'],
}
WEAR = {
    'back': dict(h=('ab_fur', 1.0), s=('ab_skin', 4.4), S=('ab_skin', 6.0), e=('ab_skin', 1.4), c=('ab_teal', 3.6), C=('ab_teal', 5.6), t=('ab_plum', 1.6), T=('ab_plum', 3.6), u=('ab_white', 6.0)),
    'right': dict(h=('ab_fur', 4.4), s=('ab_skin', 7.6), S=('ab_skin', 8.8), e=('ab_skin', 5.0), c=('ab_yellow', 4.8), C=('ab_yellow', 6.6), t=('ab_denim', 1.6), T=('ab_denim', 4.0), u=('ab_white', 5.6)),
    'left': dict(h=('ab_fur', 0.4), s=('ab_skin', 2.6), S=('ab_skin', 4.0), e=('ab_skin', 1.2), c=('ab_red', 4.2), C=('ab_red', 6.0), t=('ab_denim', 1.0), T=('ab_denim', 2.8), u=('ab_white', 4.6)),
}


def pose_at(q):
    for last, pose in ((6, 'rest'), (7, 'half'), (14, 'point'), (15, 'half')):
        if q <= last:
            return pose
    return 'rest'


# ---- the tent, small and farther off: a level ridge, a dim lamp inside, a dark door flap, a dark foot

TENT = ['...rnnnnnnn..', '..oOrnnnnnn..', '..oOOrnnnnnn.', '.oOdOOrnnnnn.', '.oOdOOrnnnnnn', 'oOddOOOrnnnnn', 'xxxxxxxxxxxxx']


def tent(T, P):
    T.sprite(TENT, *P['tent'], dict(o=('ab_orange', 2.4), O=('ab_orange', 4.0), r=('ab_orange', 5.0), d=('ab_orange', 1.0), n=('ab_orange', 1.6), x=('ab_perseid_grass', 0.2)))


# ---- the embers

# the ring of stones and the bed: far stones first, then the coals, then the near stones; capital letters catch the light
RING = ['..aBB.aBBb...', '.aBb.......b.', '.aa........Ab', '.............', 'aAb.......aa.', 'aaaBB.bAA.aaa', '...aaaaaaaa..']
LOGS = ['............ll.', '..........llk..', '........llk....', '..............', '..............']      # one half-burnt stick leans out of the ring
COALS = ['..pqrrqp..', '.qrsutsrq.', 'qrstuvvsrq', '.rstuuksq.', '..ktsrqp..']      # k: charred wood; p to v: how hot


def fire(T, P, p):
    x, y = P['fire']
    b = math.sin(2 * math.pi * p / BEATS)
    for j, row in enumerate(COALS):
        for i, ch in enumerate(row):
            if ch != '.':
                hot = 0.4 if ch == 'k' else 0.9 + ('pqrstuv'.index(ch) + 1) + 0.8 * b * (1 if (i * 3 + j) % 4 < 2 else 0.3) - 1.5 * ((i * 5 + j * 3) % 7 == 0)
                T.dot(x - 4 + i, y - 2 + j, 'ab_perseid_ember', hot)
    T.sprite(LOGS, x - 7, y + 2, dict(l=('ab_fur', 4.6), k=('ab_fur', 1.0)))
    T.sprite(RING, x - 6, y + 4, dict(a=('ab_perseid_stone', 2.4), b=('ab_perseid_stone', 4.0), A=('ab_perseid_stone', 6.6), B=('ab_perseid_stone', 7.4)))


def sparks(T, P, q):
    x, y = P['fire']
    for first, dx in ((24, -5), (27, -6)):                                # they drift off to the left of the tent and go out over the water
        n = q - first
        if 0 <= n < 5:
            T.dot(x + dx - (n + 1) // 2 - n // 2, y - 5 - 3 * n, 'ab_perseid_ember', (8.0, 7.4, 6.4, 5.2, 4.0)[n])


# ---- the two versions

PLAN = {
    True: dict(
        sky=[(0, 1.6), (12, 2.6), (22, 4.3), (30, 6.2), (36, 7.8)], shore=36, water=38, radiant=(68, -4),
        far=((0, 36), (63, 36)),
        river=dict(spine=[(64, -4), (58, 8), (52, 22), (47, 36)], half=7.5, lift=1.7, clouds=((3, -2, 4, 2.4, 1.6), (11, 2.5, 4, 2.2, 1.3), (17, -2.5, 4, 2.2, 1.6), (25, 2, 4, 2.4, 1.3), (7, 0.8, 7, 1.0, -2.2), (19, 0.2, 7, 1.0, -2.4), (28, -1.5, 5, 1.0, -1.6))),
        stars=((3, 5, 9.4), (8, 11, 5.8), (14, 2, 7.4), (20, 7, 5.6), (26, 3, 8.4), (2, 18, 7.4), (6, 25, 5.8), (10, 17, 6.4), (17, 22, 5.6), (15, 29, 7.6), (32, 1, 5.8), (33, 11, 9.8), (29, 27, 8.2), (39, 8, 6.2), (24, 14, 5.6),
               (36, 20, 6.6), (22, 33, 7.4), (41, 26, 9.0), (34, 32, 7.2), (45, 2, 8.6), (45, 15, 6.6), (61, 12, 9.2), (62, 21, 7.2), (60, 29, 8.4), (55, 34, 7.6), (1, 31, 7.4), (38, 14, 5.8), (12, 8, 6.0),
               (52, 13, 8.4), (55, 19, 7.8), (49, 22, 8.8), (58, 5, 8.6), (61, 2, 7.8), (52, 28, 8.4), (47, 30, 8.2), (57, 25, 7.8), (53, 7, 7.8), (50, 17, 7.6)),
        glints=((20, 41, 7.4), (39, 42, 8), (46, 40, 7.2), (34, 44, 6.4), (30, 40, 6.6)),
        bank=((0, 43), (8, 44), (16, 47), (30, 49), (48, 48), (63, 46)), fire=(56, 56), reach=26.0,
        tent=(50, 47),
        reeds=((11, 46, 12, 0.25, 1), (13, 47, 14, 0.12, 1), (15, 47, 10, 0.3, 0), (12, 47, 9, -0.1, 0), (17, 48, 7, 0.4, 0), (14, 47, 8, 0.5, 0), (16, 47, 11, 0.1, 1), (10, 46, 7, -0.2, 0)),
        post=(7, 33, 47), wires=((6, 36, 0, 38), (6, 41, 0, 43)),
        blanket=dict(pts=((14, 51), (49, 51), (47, 63), (6, 63)), ends=(0.03, 0.07, 0.93, 0.97)),
        back=(23, 54), left=(11, 61), right=(29, 61),
        meteors=((5, (50, 6, 34)), (14, (62, 12, 11)), (19, (25, 9.6, 15)), (24, (50, 21, 8)))),
    False: dict(
        sky=[(0, 1.6), (12, 2.4), (24, 4.0), (32, 6.0), (38, 7.8)], shore=38, water=40, radiant=(67, 8),
        far=((0, 38), (63, 38)),
        river=dict(spine=[(66, -4), (61, 8), (56, 22), (50, 38)], half=6.5, lift=1.7, clear=(50, 25), clouds=((4, -2, 4, 2.4, 1.6), (12, 2.5, 4, 2.2, 1.3), (19, -1.5, 4, 2.2, 1.6), (27, 2, 4, 2.4, 1.2), (8, 0.8, 7, 1.0, -2.2), (21, 0.4, 7, 1.0, -2.4), (30, -1.5, 5, 1.0, -1.6))),
        stars=((3, 4, 9.4), (8, 9, 6.2), (1, 12, 7.4), (6, 16, 8.4), (10, 1, 5.8), (2, 21, 6.6), (9, 24, 7.4), (18, 2, 7.4), (27, 1, 5.6), (36, 3, 8.4), (47, 1, 7.0), (56, 2, 9.0), (62, 5, 8.0), (59, 10, 8.4), (62, 16, 9.4), (57, 17, 7.8),
               (61, 23, 7.8), (52, 24, 7.6), (56, 28, 8.4), (62, 31, 8.8), (51, 32, 8.0), (46, 29, 7.8), (43, 34, 8.4), (14, 27, 8.0), (24, 35, 7.8), (36, 31, 7.6), (1, 30, 7.8)),
        glints=((20, 43, 7.4), (39, 44, 8), (46, 42, 7.2), (35, 46, 6.4), (30, 42, 6.6)),
        bank=((0, 45), (8, 46), (16, 49), (30, 51), (48, 50), (63, 48)), fire=(56, 58), reach=26.0,
        tent=(50, 49),
        reeds=((11, 48, 11, 0.25, 1), (13, 49, 12, 0.12, 1), (15, 49, 9, 0.3, 0), (12, 49, 8, -0.1, 0), (17, 50, 7, 0.4, 0), (14, 49, 8, 0.5, 0), (16, 49, 10, 0.1, 0), (10, 48, 7, -0.2, 0)),
        post=(5, 35, 49), wires=((4, 38, 0, 40), (4, 43, 0, 45)),
        blanket=dict(pts=((14, 52), (49, 52), (47, 64), (6, 64)), ends=(0.03, 0.07, 0.93, 0.97)),
        back=(22, 55), left=(11, 62), right=(29, 62),
        meteors=((5, (31, 27.6, 18)), (14, (61, 15, 8)), (19, (22, 28, 10)), (24, (53, 27.6, 9)))),
}


def scene(art, p=0):
    P, q = PLAN[art], (p + TURN) % BEATS
    T = Tones()
    night(T, P)
    for first, at in P['meteors']:
        meteor(T, P, at, q - first)
    far_shore(T, P)
    lake(T, P)
    reeds(T, P)
    bank(T, P, p)
    tent(T, P)
    fire(T, P, p)
    blanket(T, P, p)
    owl(T, P, 'right' if 22 <= q < 28 else 'front')
    T.sprite(PROPPED[pose_at(q)], *P['back'], WEAR['back'])
    for who in ('left', 'right'):
        T.sprite(FLAT[who if who == 'left' or not 18 <= q <= 28 else 'lift' if q in (18, 28) else 'raise'], *P[who], WEAR[who])
    sparks(T, P, q)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'meteors')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('ab_night', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
