"""festival-main-stage: Main Stage, the first of Music III: Summer Festival. A field festival at dusk, seen from
far back in the crowd: one big stage of our own, a dark frame under a roof of light trusses with two tall side
screens glowing in soft colour, and three small players and a drummer in the middle under coloured light. Before
it the field is a sea of people in layered silhouette, hundreds of heads, with hands and a few shoulders raised.
Plain coloured flags on tall poles lean in the breeze over them. Near us on the left a couple in clear
silhouette: one sits on the other's shoulders with both arms up. On the right someone holds up a small
cardboard sign with a drawn heart. The sky runs from deep violet at the top through rose to a last orange band
behind the stage, and broad soft beams rise from the stage in a few colours that change slowly.

The story, once a loop: the song builds; the beams sweep slowly, the crowd sways in waves across the field and
the flags lean. On the last chorus the confetti cannons on top of both side screens fire: a soft swell of
light, then two broad fountains of coloured paper that drift down over the crowd for many frames, tumbling and
catching the light, while the hands go highest. Then the lights ease to a soft wash, the confetti settles into
the crowd (one piece lands right on the heart of the sign, and later slides off), and the beams rise again to
where the loop began.

How it keeps calm: everything moves on the shared beat of three frames (two that may change and one that holds),
the light and the paper included, so no pixel goes there, back and there again inside half a second. Beams and
screens change colour slowly, the burst swells over several beats, and each piece of paper is two pixels long
and blended between rows as it falls, so none blinks.

The face keeps the still violet sky behind the clock: the stage and the crowd lie below row 28, and only the side
screens' two beams, the two fountains and two tall flags rise in the side columns. The art version gives the stage
an arched roof of trusses; its beams rise into the sky and fan out (the screens' lamps are the fan's outer pair, so
no two beams ever cross), and the fountains arc over the roof."""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_kit as sk  # noqa: E402
from stage_kit import N, INK, rgb, hexc, mix, stops_colour  # noqa: E402

SLUG = 'festival-main-stage'
FRAMES = 48
SPEED = 200
STEPS = 32                          # the beat's distinct moments in a loop
META = {"title": "Main Stage", "category": "creative",
        "description": "A field festival at dusk: a big stage under coloured beams, flags over a sea of raised "
                       "hands, and confetti cannons on the last chorus. #music #festival #pixelart"}

# The dusk, top to bottom as (row, colour): deep violet behind the clock, rose under it, the last orange behind
# the stage.
SKY = [(0, '#1C1240'), (8, '#28185A'), (17, '#3A1E68'), (25, '#5A2A76'), (29, '#8E3C7E'), (33, '#C8547A'),
       (37, '#EE7860'), (41, '#FFA05A'), (46, '#FFC478')]
ART_SKY = [(0, '#1A1240'), (10, '#2C1A5E'), (19, '#4A2470'), (26, '#7A3478'), (31, '#B44C7C'), (36, '#E8705E'),
           (41, '#FFA05A'), (46, '#FFC478')]

# The beats of the story, on the 32 moments of a loop.
FIRE = 7                            # the cannons fire
CHORUS = (6, 8, 16, 19)             # the last chorus: up, full, down, gone
WASH = (17, 21, 25, 31)             # the soft wash after it, the beams lowered
LAND = 21                           # a piece lands on the sign
SLIDE = 28                          # and slides off


def tau(k):
    """The shared beat: two frames that may change, then one that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def swell(t, a, b, c, d):
    return sk.ease((t - a) / max(1, b - a)) - sk.ease((t - c) / max(1, d - c))


def col(h):
    return np.array(rgb(h), float) / 255.0


def hx(c):
    return hexc(np.clip(c, 0, 1) * 255)


YY, XX = np.mgrid[0:N, 0:N].astype(float)


# ---- light: the beams' colours, warm at the start and cooler on the chorus

WARM = ['#FFB24C', '#FF6E8E', '#F05ACB', '#FF8E5A', '#FFC86A', '#FF70A8']
COOL = ['#5CD6FF', '#A27CFF', '#5CF0C8', '#8E6CFF', '#5CC8FF', '#C07CFF']


def beam_colour(i, t):
    u = 0.5 - 0.5 * math.cos(2 * math.pi * t / STEPS)
    return col(mix(WARM[i % 6], COOL[i % 6], u))


def screen(im, c, a):
    """Light added as a screen: a colour c at strength a (an array or a number)."""
    a = np.clip(a, 0, 1)[..., None] if isinstance(a, np.ndarray) else a
    return 1 - (1 - im) * (1 - c * a)


def over(im, mask, c, a=1.0):
    """Paint colour c where mask is set, at opacity a."""
    m = (mask.astype(float) * a)[..., None]
    return im * (1 - m) + c * m


def beam(ox, oy, ang, length, width=0.7, spread=0.11, down=False):
    """A soft beam's strength at each pixel, from (ox, oy) at ang degrees from straight up (or down)."""
    r = math.radians(ang)
    dx, dy = math.sin(r), (math.cos(r) if down else -math.cos(r))
    vx, vy = XX + .5 - ox, YY + .5 - oy
    s = vx * dx + vy * dy
    d = np.abs(vx * dy - vy * dx)
    w = width + spread * np.maximum(s, 0)
    a = np.exp(-(d / w) ** 2) * np.clip(1 - s / length, 0, 1) ** .9 * np.clip(s / 2.0, 0, 1)
    return np.where(s > 0, a, 0.0)


def calm_mask(art):
    """1 where light may fall on the face's sky: fading over 3 px towards the clock's columns, 0 within them."""
    if art:
        return np.ones((N, N))
    m = np.clip(np.maximum((9.5 - XX) / 3, (XX - 54.5) / 3), 0, 1)
    return np.where(YY >= 28, 1.0, m)


# ---- the beams' story: up and fanned at the start, a slow sweep, wider on the chorus, lowered in the wash

def beam_state(t):
    chorus = swell(t, *CHORUS)
    wash = swell(t, *WASH)
    sweep = 11 * math.sin(2 * math.pi * t / STEPS) * (1 - wash)
    spread = 1 + .3 * chorus + 1.0 * wash
    level = (.78 + .22 * chorus) * (1 - .62 * wash)
    return sweep, spread, level, chorus, wash


ART_HEADS = [(17, 26), (24, 23), (30, 22), (34, 22), (40, 23), (47, 26)]   # moving heads on the arched roof
ART_BASE = [-36, -21, -7, 7, 21, 36]
FACE_HEADS = [(6, 29), (57, 29)]                                           # lamps on the side screens


def beams(t, art):
    """Every sky beam at step t: (x, y, angle, colour index, strength). On the art version the side screens'
    lamps are the fan's outermost pair, so that no two beams ever cross."""
    sweep, spread, level, chorus, wash = beam_state(t)
    out = []
    if art:
        out += [(x, y, base * spread + sweep, i, .62 * level) for i, ((x, y), base) in enumerate(zip(ART_HEADS, ART_BASE))]
        out += [(x, y, max(-86, min(86, way * 46 * spread + sweep)), 2 + 3 * j, .58 * level)
                for j, ((x, y), way) in enumerate(zip(FACE_HEADS, (-1, 1)))]
    else:
        out += [(x, y, way * (7 + 3 * chorus + 22 * wash) + .4 * sweep, 2 + 3 * j, .7 * level)
                for j, ((x, y), way) in enumerate(zip(FACE_HEADS, (-1, 1)))]
    return out


def crossings(t, art):
    """Pairs of beams whose middle lines meet over the panel at step t (there should be none)."""
    found = []
    bs = beams(t, art)
    for i, (xa, ya, aa, _, _) in enumerate(bs):
        for xb, yb, ab, _, _ in bs[i + 1:]:
            da = (math.sin(math.radians(aa)), -math.cos(math.radians(aa)))
            db = (math.sin(math.radians(ab)), -math.cos(math.radians(ab)))
            det = da[0] * -db[1] + db[0] * da[1]
            if abs(det) < 1e-9:
                continue
            u = ((xb - xa) * -db[1] + db[0] * (yb - ya)) / det
            v = (da[0] * (yb - ya) - da[1] * (xb - xa)) / det
            px, py = xa + u * da[0], ya + u * da[1]
            if u > 0 and v > 0 and -4 <= px <= N + 4 and py >= -4:
                found.append(((xa, ya), (xb, yb), round(px), round(py)))
    return found


def sky_beams(im, t, art):
    total = np.zeros((N, N, 3))
    for x, y, ang, ci, strength in beams(t, art):
        a = beam(x, y, ang, 70 if art else 60, .8 if art else .7, .10 if (art and ci in range(6) and (x, y) in ART_HEADS) else .075) * strength
        total = 1 - (1 - total) * (1 - beam_colour(ci, t) * a[..., None])
    total *= calm_mask(art)[..., None]
    return 1 - (1 - im) * (1 - total)


# ---- the field

def sky(art):
    stops = ART_SKY if art else SKY
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = col(stops_colour(stops, y))
    if art:
        for x, y, b in ((5, 4, .5), (27, 2, .35), (49, 7, .45), (60, 15, .3), (14, 13, .3)):
            im[y, x] = im[y, x] * (1 - b) + col('#FFF0E0') * b
    return im


def treeline(im):
    """A far line of trees and a few tent tops either side of the stage, against the orange."""
    rng = np.random.RandomState(4)
    h = np.zeros(N)
    for x in range(N):
        h[x] = 38.5 + 1.6 * math.sin(x * .55) + .9 * math.sin(x * 1.7 + 1) + rng.rand() * .8
    for x0, w, top in ((1, 5, 36), (56, 6, 35)):            # tent tops: low peaks
        for x in range(x0, x0 + w):
            h[x] = min(h[x], top + abs(x - x0 - (w - 1) / 2) * .9)
    far = col('#5A2C58')
    for x in range(N):
        for y in range(int(math.ceil(h[x])), N):
            im[y, x] = far
        y = int(math.ceil(h[x]))
        im[y, x] = col('#7A3A60')
    return im


# ---- the stage

STAGE = (11, 52)                    # the frame's outer columns
DECK = 43                           # the deck's front edge
TRUSS = 28                          # the roof truss's top row
INNER = (15, 48)


def truss_row(im, x0, x1, y, lit):
    """A light truss two chords and a zigzag between, rows y..y+3."""
    metal, dark = col(mix('#7A6C96', '#E8DCF0', lit)), col('#3A2E4C')
    for x in range(x0, x1 + 1):
        im[y, x] = metal
        im[y + 3, x] = metal
        im[y + 1, x] = im[y + 2, x] = col('#120A1C')
    for x in range(x0, x1 + 1):                              # a zigzag of 3 columns: never an X
        p = (x - x0) % 6
        if p in (0, 1):
            im[y + 1 + (p == 1), x] = dark * 1.6
        elif p in (3, 4):
            im[y + 2 - (p == 4), x] = dark * 1.6


def tower(im, x, y0, y1):
    """A truss leg, two columns wide with rungs."""
    for y in range(y0, y1 + 1):
        im[y, x] = col('#2C2240')
        im[y, x + 1] = col('#5C4E76') if (y - y0) % 3 else col('#8C7EA6')


def side_screen(im, x0, t, chorus, wash, which):
    """A tall screen in a dark frame, showing soft colour that changes slowly."""
    y0, y1, w = 30, 41, 8
    im[y0 - 1:y1 + 2, x0 - 1:x0 + w + 1] = col('#140C1C')
    a = beam_colour(1 + 3 * which, t + 4)
    b = beam_colour(4 - 3 * which, t + 10)
    for y in range(y0, y1 + 1):
        for x in range(x0, x0 + w):
            u = (y - y0) / (y1 - y0)
            c = a * (1 - u) + b * u
            cx = 1 - abs(x - (x0 + (w - 1) / 2)) / w
            v = .45 + .25 * cx + .18 * chorus - .12 * wash
            im[y, x] = c * v + col('#2A1838') * (1 - v)
    # the screen's lamp on top
    lamp = x0 + (w - 1) // 2 + (0 if which == 0 else 1)
    im[y0 - 2, lamp - 1:lamp + 1] = col('#3A2E4C')
    im[y0 - 3, lamp - 1:lamp + 1] = col('#FFF0D8')


GUITAR = {
    0: ['....hh..', '....hh..', 'g..dddd.', '.g.dddd.', '..gdddd.', '...gGGd.', '...GGGd.', '....dd..', '....dd..',
        '...d..d.'],
    1: ['...hh...', '...hh...', '.g.dddd.', '..gdddd.', '...gddd.', '...gGGd.', '...GGGd.', '....dd..', '....dd..',
        '...d..d.'],
}
SINGER = {
    0: ['..hh.', '..hh.', '.dddd', 'd.dd.', 'd.ddd', '..dd.', '..dd.', '..dd.', '..dd.', '.d..d'],
    1: ['.....d', '..hhd.', '..hhd.', '.ddd..', 'd.dd..', 'd.dd..', '..dd..', '..dd..', '..dd..', '.d..d.'],
}
DRUMMER = ['.hh.', '.hh.', 'dddd', 'dddd']
KIT = ['yy.....yy', '.m.....m.', '.m.www.m.', '.m.wKw.m.', '...www...']


def performers(t, chorus):
    """Three players and a drummer behind: {(x, y): kind}: d body, h hair, g/G guitar, m mic, y cymbal, w drum,
    K drum head."""
    b = (t // 2) % 2
    up = chorus > .5
    out = {}

    def spr(rows, x0, y0):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    out[(x0 + i, y0 + j)] = ch
    spr(DRUMMER, 32, DECK - 12 + b)
    spr(KIT, 30, DECK - 10)
    spr(GUITAR[b], 18, DECK - 9)
    spr([row[::-1] for row in GUITAR[1 - b]], 39, DECK - 9)
    spr(SINGER[1 if up else 0], 27, DECK - 9)
    for y in range(DECK - 7, DECK + 1):                          # the mic stand
        out.setdefault((26, y), 'm')
    out[(27, DECK - 7)] = 'm'
    return out


def stage(im, t, art):
    sweep, spread, level, chorus, wash = beam_state(t)
    x0, x1 = STAGE
    i0, i1 = INNER
    # the back wall, dark, taking the wash's colour in the wash
    washc = col(mix('#FF8A6A', '#B07CFF', .5 - .5 * math.cos(2 * math.pi * t / STEPS)))
    for y in range(TRUSS + 4, DECK + 1):
        v = (.06 + .12 * (y - TRUSS) / 15) * (1 + .3 * chorus + 3.2 * wash)
        im[y, i0:i1 + 1] = col('#120A1C') * (1 - v) + washc * v
    # down light from six lamps under the truss
    lamps = [17, 22, 28, 35, 41, 46]
    total = np.zeros((N, N, 3))
    for i, x in enumerate(lamps):
        a = beam(x + 1, TRUSS + 4, 0, 16, .9, .3, down=True) * (.85 + .15 * chorus) * (1 - .55 * wash)
        total = 1 - (1 - total) * (1 - beam_colour(i, t + 2) * a[..., None])
    box = np.zeros((N, N))
    box[TRUSS + 4:DECK + 1, i0:i1 + 1] = 1
    im[:] = 1 - (1 - im) * (1 - total * box[..., None])
    # a low riser for the drums
    im[DECK - 4:DECK + 1, 29:40] = col('#1E1428')
    im[DECK - 4, 29:40] = col('#4A3A58')
    # the players, dark against the light, lit from above
    who = performers(t, chorus)
    lit = beam_colour(3, t + 2) * .6 + .4
    for (x, y), ch in who.items():
        c = {'d': '#1A1024', 'h': '#24141E', 'g': '#E0A050', 'G': '#9A5A2C', 'm': '#5A5068', 'y': '#B89040',
             'w': '#3A2C48', 'K': '#C8B8C8'}[ch]
        im[y, x] = col(c)
    for (x, y), ch in who.items():
        if ch in 'dh' and (x, y - 1) not in who:
            im[y, x] = im[y, x] * .4 + lit * .6
    # the deck's lit front and the dark skirt under it
    im[DECK + 1, x0:x1 + 1] = col('#C89AA8')
    im[DECK + 2:DECK + 5, x0:x1 + 1] = col('#1A1022')
    # the frame: legs either side and the truss roof
    for x in (x0, x0 + 2, x1 - 3, x1 - 1):
        tower(im, x, TRUSS, DECK + 4)
    truss_row(im, x0, x1, TRUSS, .35 + .35 * chorus)
    for i, x in enumerate(lamps):                           # the lamps under the truss
        im[TRUSS + 4, x:x + 2] = beam_colour(i, t + 2) * .4 + .6
    # the side screens
    side_screen(im, 2, t, chorus, wash, 0)
    side_screen(im, 54, t, chorus, wash, 1)
    # the confetti cannons, short tubes on the screens' outer corners
    for cx in (2, 60):
        im[26:29, cx:cx + 2] = col('#3A3448')
        im[26, cx:cx + 2] = col('#8A82A0')
    if art:
        arch(im, chorus)


def arch(im, chorus):
    """The art version's arched roof: a dark canopy edged with light truss, with its moving heads on top."""
    x0, x1 = STAGE
    metal = col(mix('#7A6C96', '#E8DCF0', .35 + .35 * chorus))
    for x in range(x0, x1 + 1):
        u = (x - (x0 + x1) / 2) / ((x1 - x0) / 2)
        top = int(round(TRUSS - 7 * (1 - u * u) ** .7))
        for y in range(top, TRUSS):
            im[y, x] = col('#1A1026') if y > top + 1 else (metal if y == top else col('#3A2E4C'))
    for x, y in ART_HEADS:
        im[y, x - 1:x + 1] = col('#FFF0D8')
        im[y + 1, x - 1:x + 1] = col('#4A3E5C')


# ---- shapes, as masks of the pixels whose centres they cover

CX, CY = XX + .5, YY + .5


def disc(x, y, r, squash=1.0):
    return np.hypot(CX - x, (CY - y) * squash) <= r


def seg(x0, y0, x1, y1, w):
    """A thick line from (x0, y0) to (x1, y1), w wide."""
    vx, vy = x1 - x0, y1 - y0
    u = np.clip(((CX - x0) * vx + (CY - y0) * vy) / max(1e-6, vx * vx + vy * vy), 0, 1)
    return np.hypot(CX - x0 - u * vx, CY - y0 - u * vy) <= w / 2


def poly(points):
    """A filled polygon (even-odd rule)."""
    inside = np.zeros((N, N), bool)
    for (xa, ya), (xb, yb) in zip(points, points[1:] + points[:1]):
        cross = ((ya > CY) != (yb > CY))
        xs = xa + (CY - ya) * (xb - xa) / np.where(yb == ya, 1e-6, yb - ya)
        inside ^= cross & (CX < xs)
    return inside


def tops(m):
    """The pixels of a mask with nothing of it above them."""
    up = np.zeros_like(m)
    up[1:] = m[:-1]
    return m & ~up


def rights(m):
    nb = np.zeros_like(m)
    nb[:, :-1] = m[:, 1:]
    return m & ~nb


# ---- the crowd: layers of heads, far to near

LAYERS = [  # head row, radius, spacing, body colour, rim strength, arm length
    (45.0, 1.0, 2.0, '#5A2E54', .3, 2.2),
    (47.2, 1.25, 2.6, '#48264A', .3, 3.0),
    (49.8, 1.55, 3.2, '#3A1E40', .35, 4.0),
    (53.2, 1.95, 4.0, '#2C1636', .4, 5.0),
    (57.2, 2.45, 5.0, '#22102C', .42, 6.5),
    (63.0, 3.2, 6.8, '#170A20', .3, 9.0),
]


@functools.lru_cache(maxsize=None)
def people():
    """Everyone in the field, far first: (layer, x, hands, keen, tone)."""
    rng = np.random.RandomState(12)
    out = []
    for li, (y, r, gap, _, _, _) in enumerate(LAYERS):
        x = -rng.rand() * gap
        while x < N + gap:
            hands = rng.choice(4, p=[.52, .18, .18, .12])
            out.append((li, x, int(hands), rng.rand(), rng.rand()))
            x += gap * (.8 + .4 * rng.rand())
    return out


def keep_clear(li, x):
    """Leave room for the couple and the sign's holder in the near layers."""
    return (li == 5 and (x < 19 or 41 < x < 56)) or (li == 4 and (x < 14 or 43 < x < 54))


def rim_colour(t):
    """The stage's light on the crowd's edges, by column: the screens' colours at the sides, the beams' between."""
    left, mid, right = beam_colour(1, t + 4), beam_colour(0, t + 2), beam_colour(4, t + 4)
    u = np.clip(XX / 63, 0, 1)[..., None]
    c = np.where(u < .5, left * (1 - 2 * u) + mid * 2 * u, mid * (2 - 2 * u) + right * (2 * u - 1))
    return c * .55 + col('#FFC8B0') * .45


HAZE = '#E07888'


def crowd_layer(im, li, t, chorus, wash, rimc):
    y, r, gap, body, rs, arm = LAYERS[li]
    bodyc = col(body)
    # the stage's light in the haze over the field, just behind this row's heads
    d = (CY - (y - r - .5)) / (2.2 + 1.2 * r)
    haze = np.exp(-d * d) * (.42 - .04 * li) * (1 + .25 * chorus + .2 * wash)
    im = screen(im, col(HAZE) * .8 + rimc * .2, haze)
    for lj, x, hands, keen, tone in people():
        if lj != li or keep_clear(li, x):
            continue
        # the wave rolls across the field, two passes a loop
        ph = 2 * math.pi * (x / 44 - t / 16)
        cx = x + (round(.9 * math.sin(ph)) if li >= 2 else 0)
        hy = y + (-1 if li >= 3 and math.sin(ph + 1.2) > .55 else 0)
        head = disc(cx, hy, r + .3)
        shoulders = disc(cx, hy + 2.1 * r + .4, 1.75 * r + .3, 1.15) | ((CY > hy + 2.1 * r + .4) & (np.abs(CX - cx) <= 1.75 * r + .3))
        arms = np.zeros((N, N), bool)
        up = hands > 0 and (keen > .3 or chorus > .5) or (chorus > .5 and keen > .2)
        if li >= 2 and up:
            lift = arm * (.7 + .3 * keen + .3 * chorus - .45 * wash + .15 * math.sin(ph + 2))
            sides = {1: (-1,), 2: (1,), 3: (-1, 1)}.get(hands, (1,) if keen > .5 else (-1,))
            for s in sides:
                sx, sy = cx + s * 1.25 * r, hy + 1.6 * r
                ex, ey = cx + s * (1.45 * r + .4), hy - r - lift
                arms |= seg(sx, sy, ex, ey, max(1.0, .62 * r))
                if r >= 1.7:
                    arms |= disc(ex, ey - .3, .52 * r + .2)
        hand = np.zeros((N, N), bool)
        if arms.any() and r >= 1.7:
            hand = arms & (CY < hy - r - lift + .6 * r + .8)
        me = head | shoulders | arms
        if r >= 2:                                                 # ears
            me |= disc(cx - r - .1, hy + .3, .75) | disc(cx + r + .1, hy + .3, .75)
        im = over(im, me, bodyc * (.92 + .16 * tone))
        crown = tops(head) & ~arms & (np.abs(CX - cx) <= .75 * r + .4)
        lit = crown | tops(hand)
        im = im * (1 - (lit * rs)[..., None]) + rimc * (lit * rs)[..., None]
    return im


# ---- the couple, near on the left: one on the other's shoulders, arms up

def couple(im, t, chorus, wash, rimc):
    """Their arms: up and open, highest on the chorus, a little lower in the wash; the rider sways on the beat."""
    lift = 1.2 if chorus > .5 else (-1.0 if wash > .5 else 0)
    sw = (1 if (t // 4) % 2 else 0)
    # below: broad shoulders, a head between the rider's knees, hands on the rider's shins
    a_body = poly([(-2, 64), (-2, 58.5), (1, 56.4), (5.5, 55.4), (11, 55.4), (15.5, 56.4), (18.5, 58.5), (18.5, 64)])
    a_head = disc(8.2, 52.4, 3.2, 1.05)
    a_ears = disc(4.9, 53.0, .9) | disc(11.5, 53.0, .9)
    a_arms = seg(-.2, 59, -.4, 55.0, 2.6) | seg(-.4, 55.0, 2.6, 53.4, 2.2) | seg(16.6, 59, 16.8, 55.0, 2.6) | seg(16.8, 55.0, 13.8, 53.4, 2.2)
    # the rider: thighs over the shoulders, shins hanging down in front, a torso, a head, two arms up
    legs = (seg(5.4, 47.6, 3.8, 49.6, 2.8) | seg(11.0, 47.6, 12.6, 49.6, 2.8) |
            seg(3.6, 49.6, 3.4, 57.4, 2.5) | seg(12.8, 49.6, 13.0, 57.4, 2.5))
    hands_a = disc(3.0, 53.4, 1.4) | disc(13.4, 53.4, 1.4)
    bx = 8.2 + sw
    torso = poly([(4.6 + sw * .5, 48.5), (5.0 + sw, 40.6), (6.2 + sw, 39.0), (10.2 + sw, 39.0), (11.4 + sw, 40.6),
                  (11.8 + sw * .5, 48.5)])
    head = disc(bx, 35.6, 2.8, 1.0)
    tail = seg(bx - 1.6, 35.5, bx - 3.4, 39.5, 1.6)                       # a ponytail
    l_hand, r_hand = (2.4 + sw, 27.6 - lift), (14.0 + sw, 29.6 - lift * .6)
    arms = (seg(bx - 2.6, 40.2, bx - 4.6, 34.0, 2.3) | seg(bx - 4.6, 34.0, l_hand[0], l_hand[1], 2.0) |
            seg(bx + 2.6, 40.2, bx + 4.4, 34.6, 2.3) | seg(bx + 4.4, 34.6, r_hand[0], r_hand[1], 2.0))
    hands = disc(l_hand[0], l_hand[1] - .5, 1.3) | disc(r_hand[0], r_hand[1] - .5, 1.3)
    hands &= ~((CX > 10) & (CY < 28))
    arms &= ~((CX > 10) & (CY < 28))
    parts = [(a_body, '#341A30'), (a_ears, '#3A2028'), (a_head, '#2A1A1E'), (legs, '#24387A'), (a_arms, '#341A30'),
             (hands_a, '#4A2A30'), (torso, '#185060'), (tail, '#2A1418'), (head, '#2A161C'), (arms, '#40242C'),
             (hands, '#4A2A30')]
    whole = np.zeros((N, N), bool)
    for m, c in parts:
        im = over(im, m, col(c))
        whole |= m
    # the stage's light: on every top edge, and down the right-hand side of the rider
    rider = torso | head | arms | hands | tail
    lefts = rider & ~np.roll(rider, 1, axis=1)
    lit = (tops(whole) | (tops(a_head) & ~legs) | (rights(rider) & (CY < 47)) | (rights(a_head) & (CY < 52)) |
           (lefts & (arms | hands)))
    im = im * (1 - (lit * .6)[..., None]) + rimc * (lit * .6)[..., None]
    return im


# ---- the sign and its holder, in the near crowd on the right

SIGN_X, SIGN_Y = 44, 40
SIGN = ['ccccccccc',
        'cCCCCCCCc',
        'cCrrCrrCc',
        'cCrrrrrCc',
        'cCCrrrCCc',
        'cCCCrCCCc',
        'cCCCCCCCc',
        'ccccccccc']
SIGN_KEY = {'c': '#9A6A3C', 'C': '#D8A868', 'r': '#E8344C'}


def sign(im, t, chorus, wash, rimc):
    hop = 1 if chorus > .5 and t % 4 < 2 else 0
    sx, sy = SIGN_X, SIGN_Y - hop
    for j, row in enumerate(SIGN):
        for i, ch in enumerate(row):
            im[sy + j, sx + i] = col(SIGN_KEY[ch])
    # the holder: head and shoulders below, both hands on the sign's lower corners
    w = len(SIGN[0])
    hx_, hy_ = sx + w / 2, 55.0
    head = disc(hx_, hy_, 2.7)
    body = disc(hx_, hy_ + 6, 4.6, 1.1) | ((CY > hy_ + 6) & (np.abs(CX - hx_) <= 4.6))
    ears = disc(hx_ - 2.8, hy_ + .3, .75) | disc(hx_ + 2.8, hy_ + .3, .75)
    arms = (seg(hx_ - 3.6, hy_ + 3.5, sx - .2, sy + 7.5, 1.9) | seg(hx_ + 3.6, hy_ + 3.5, sx + w + .2, sy + 7.5, 1.9))
    hands = disc(sx + .3, sy + 6.6, 1.1) | disc(sx + w - .3, sy + 6.6, 1.1)
    me = head | body | ears | arms
    im = over(im, me, col('#22122C'))
    im = over(im, hands, col('#4A2A36'))
    lit = (tops(head) & (np.abs(CX - hx_) <= 2.2)) | tops(hands)
    im = im * (1 - (lit * .5)[..., None]) + rimc * (lit * .5)[..., None]
    return im


# ---- the flags: plain colours on tall poles, leaning in the breeze (it blows to the right)

FLAGS = [  # pole x, top row, bottom row, width, height, colour, which layer it stands in
    (56, 11, 63, 6, 4, '#2EC4B0', 5),
    (0, 9, 63, 6, 4, '#FFB43C', 5),
]
FLAG_SHAPES = {  # a flag's rows at each lean, right of its pole: a fold that runs out along it
    0: ['ffffff', 'ffFfff', 'ffFfff', 'ffFff.'],
    1: ['ffffff', 'fffFff', 'fffFff', 'fffFf.'],
    2: ['fffff.', 'ffffFf', 'ffffFf', 'ffffF.'],
}


def flag(im, x, top, bottom, w, h, c, t, art, sway):
    pole = col('#B8A8C0')
    for y in range(top, bottom + 1):
        im[y, x] = pole if y < top + 16 else pole * .6
    light, dark = col(c), col(mix(c, '#2A1030', .35))
    for j, row in enumerate(FLAG_SHAPES[sway][:h]):
        for i, ch in enumerate(row[:w]):
            if ch != '.':
                im[top + j, x + 1 + i] = light if ch == 'f' else dark
    im[top - 1, x] = col('#E8DCC8')


def flag_sway(t, i):
    """Each flag's lean, a step every two beats, the breeze passing from right to left."""
    return (0, 1, 2, 1)[(t // 2 + i) % 4]


# ---- the paper

PAPER = ['#FF5CA8', '#FFE45C', '#5CE0FF', '#FFF4DC', '#9CF06A', '#FF8A3C', '#B48CFF']
CANNONS = ((3.5, 27.5, 1), (60.5, 27.5, -1))        # on the side screens' outer corners: x, row, inwards


@functools.lru_cache(maxsize=None)
def paper(art):
    """Each piece: (cannon, launch, rise, apex x, apex y, landing step, landing row, drift in, flutter, period,
    phase, colour). On the face each stays in its side columns until it is below row 28."""
    rng = np.random.RandomState(31 if art else 7)
    out = []
    count = 84 if art else 64
    tries = 0
    while len(out) < count and tries < 40000:
        tries += 1
        side = len(out) % 2
        x0, y0, way = CANNONS[side]
        t0 = FIRE + rng.rand() * 1.8
        rise = 2.6 + rng.rand() * 1.6
        if art:
            ax = x0 + way * (-2 + 30 * rng.rand() ** 1.3)
            ay = 3 + 22 * rng.rand() ** .8
            drift = .15 + .35 * rng.rand()
        else:
            ax = x0 + way * (-2.5 + 7.5 * rng.rand())
            ay = 5 + 17 * rng.rand() ** .8
            drift = .25 + 1.0 * rng.rand() ** .7
        end = 20 + rng.rand() * 8.5
        ly = 40 + rng.rand() * 14
        flut = .5 + rng.rand() * .8
        per = 5 + rng.rand() * 5
        pha = rng.rand() * 2 * math.pi
        p = (side, t0, rise, ax, ay, end, ly, drift, flut, per, pha, PAPER[int(rng.randint(len(PAPER)))])
        if art or all(clear(*q) for q in path(p)):
            out.append(p)
    return out


def clear(x, y):
    """Paper on the face stays out of the clock's columns above row 28, with a pixel to spare (it is two wide)."""
    return y >= 28.6 or x < 7.6 or x > 55.6


def where(p, t):
    """A piece's place and how much of it shows at step t, or None."""
    side, t0, rise, ax, ay, end, ly, drift, flut, per, pha, c = p
    x0, y0, way = CANNONS[side]
    if t < t0:
        return None
    if t < t0 + rise:                                         # the burst: fast, faint, slowing to the top
        u = (t - t0) / rise
        return x0 + (ax - x0) * (1 - (1 - u) ** 2), y0 + (ay - y0) * (1 - (1 - u) ** 2), .2 + .8 * u * u
    s = t - t0 - rise
    fall = end - t0 - rise
    v = min(1, s / fall)
    y = ay + (ly - ay) * (v * v * .35 + v * .65)              # a slow start from the top, then a steady drift
    wob = flut * min(1, s / 2) * math.sin(2 * math.pi * s / per + pha)
    x = ax + way * drift * max(0, y - 28) + wob
    show = 1 - sk.ease((s - fall) / 2.5)
    return (x, y, show) if show > 0 else None


def path(p):
    return [(x, y) for x, y, _ in filter(None, (where(p, t) for t in np.arange(0, STEPS, .25)))]


# the piece that lands on the sign's heart, and slides off later
HERO_COLOUR = '#7CF0FF'


def hero(t):
    """Where the piece that lands on the sign is at step t: (x, y, show, whether it is on the sign). It rises
    with the right-hand fountain, drifts down in the side columns, then leftwards onto the heart."""
    tx, ty = SIGN_X + 5, SIGN_Y + 2
    x0, y0, _ = CANNONS[1]
    t0, rise, top = FIRE + .5, 3.2, 12.0
    if t < t0:
        return None
    if t < t0 + rise:
        u = (t - t0) / rise
        return x0 - 2 * (1 - (1 - u) ** 2), y0 + (top - y0) * (1 - (1 - u) ** 2), .2 + .8 * u * u, False
    if t <= LAND:
        u = (t - t0 - rise) / (LAND - t0 - rise)
        y = top + (ty - top) * u
        x = 58.5 - (58.5 - tx) * sk.ease((y - 27) / (ty - 27)) + (.6 * math.sin(u * 9) if y > 30 else 0)
        return x, y, 1.0, False
    if t < SLIDE:
        return tx, ty, 1.0, True
    u = (t - SLIDE) / 3
    return tx + u * .7, ty + 5 * u, 1 - sk.ease((t - SLIDE - 1.5) / 1.5), True


def draw_piece(im, x, y, c, show, t, flip, lit):
    """A piece of paper two pixels long, blended between rows as it falls; it tumbles every three steps."""
    on = (int(t + flip) // 3) % 2
    face = col(c) * (1.0 if on else .72) + lit * .12
    xi = int(round(x))
    if not 0 <= xi < N:
        return
    fy = y - math.floor(y)
    yi = int(math.floor(y))
    cells = [(yi, 1 - fy), (yi + 1, 1.0), (yi + 2, fy)] if not on else [(yi, 1 - fy), (yi + 1, fy)]
    for yy, a in cells:
        if 0 <= yy < N and a > .05:
            im[yy, xi] = im[yy, xi] * (1 - a * show) + face * a * show
    if on and 0 <= xi + 1 < N:                                 # lying flat it is two pixels wide
        for yy, a in cells:
            if 0 <= yy < N and a > .05:
                im[yy, xi + 1] = im[yy, xi + 1] * (1 - a * show * .8) + face * .9 * a * show * .8


def plume(im, t, art):
    """The burst: a soft swell of light over each cannon, rising and fading over a few beats."""
    a = swell(t, FIRE - 1, FIRE + 1, FIRE + 2, FIRE + 6)
    if a <= 0:
        return im
    for x0, y0, way in CANNONS:
        cx, cy = x0 + way * .5, y0 - 3 - 4 * a
        r = 5 + 3 * a
        g = np.clip(1 - np.hypot(XX - cx, (YY - cy) * .8) / r, 0, 1) ** 1.5 * .5 * a
        g *= calm_mask(art)
        im = screen(im, col('#FFE8D0'), g)
    return im


# ---- a frame

def frame(k, art):
    t = tau(k)
    sweep, spread, level, chorus, wash = beam_state(t)
    im = sky(art)
    im = sky_beams(im, t, art)
    im = treeline(im)
    stage(im, t, art)
    rimc = rim_colour(t)
    for li in range(3):
        im = crowd_layer(im, li, t, chorus, wash, rimc)
    for i, (x, top, bottom, w, h, c, layer) in enumerate(FLAGS):
        if layer == 2:
            flag(im, x, top, bottom, w, h, c, t, art, flag_sway(t, i))
    im = plume(im, t, art)
    for i, p in enumerate(paper(art)):
        q = where(p, t)
        if q:
            x, y, show = q
            if not art and not clear(x, y):
                continue
            draw_piece(im, x, y, p[-1], show, t, i % 3, beam_colour(i % 6, t))
    for li in (3, 4, 5):
        im = crowd_layer(im, li, t, chorus, wash, rimc)
    im = sign(im, t, chorus, wash, rimc)
    h = hero(t)
    if h:
        x, y, show, on = h
        draw_piece(im, x, y, HERO_COLOUR, show, t if not on else 3, 0, beam_colour(0, t))
    for i, (x, top, bottom, w, hh, c, layer) in enumerate(FLAGS):
        if layer == 5:
            flag(im, x, top, bottom, w, hh, c, t, art, flag_sway(t, i))
    im = couple(im, t, chorus, wash, rimc)
    out = {(x, y): hx(im[y, x]) for y in range(N) for x in range(N)}
    if not art:                                                # nothing beside the clock may change
        still = sky(False)
        for y in range(28):
            for x in range(10, 55):
                out[(x, y)] = hx(still[y, x])
    return out


def frames(art):
    return [frame(k, art) for k in range(FRAMES)]


KEEP = {INK} | {stops_colour(SKY, y).upper() for y in range(28)}


@functools.lru_cache(maxsize=None)
def prepare():
    return sk.settle({art: frames(art) for art in (False, True)}, KEEP)


def paint(v):
    sk.press(v, prepare()[v.art])


MOMENTS = (0, 6, 11, 14, 20, 28, 35, 42)

if __name__ == '__main__':
    _, problems, code = sk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, keep=KEEP, skies={'the dusk': SKY})
    for version in ('face', 'art'):
        sk.key_frames(SLUG, MOMENTS, version)
        sk.every_frame(SLUG, version)
    sk.panel_view(SLUG, MOMENTS)
    sk.finish(problems, code)
