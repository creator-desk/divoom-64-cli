"""festival-main-stage: Main Stage, the first of Music III: Summer Festival. A field festival at dusk, seen from
far back in the crowd: one big stage of our own, a dark frame under a roof of light trusses with two tall side
screens glowing in soft colour, and three small players and a drummer in the middle under coloured light. Before
it the field is a sea of people in layered silhouette, hundreds of heads, with hands and a few shoulders raised.
Plain coloured flags on tall poles lean in the breeze over them. Near us on the left a woman in clear silhouette
stands in the crowd, seen from behind, with both arms up; two people nearer to us stand in front of her, their dark
heads and shoulders at the picture's lower edge. On the right someone holds up a small
cardboard sign with a drawn heart. The sky runs from deep violet at the top through rose to a last orange band
behind the stage, and broad soft beams rise from the stage in a few colours that change slowly.

The story, once a loop: the song builds; the beams sweep slowly, the crowd sways in waves across the field and
the flags lean. On the last chorus the confetti cannons on top of both side screens fire: a soft swell of
light, then two broad fountains of coloured paper that drift down over the crowd for many frames, tumbling and
catching the light, while the hands go highest. Then the lights ease to a soft wash, the confetti settles into
the crowd (one piece falls out of sight behind the sign with the heart), and the beams rise again to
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
LAND = 21                           # a piece falls behind the sign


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
    """Leave room for the woman with her arms up and the sign's holder in the near layers."""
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
        if 2 <= li <= 4 and up:                                    # the nearest row keeps its arms down: one stands alone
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


# ---- the woman near on the left, both arms up, and the two who stand in front of her

def dancer(im, t, chorus, wash, rimc):
    """Her arms: up and open, highest on the chorus, a little lower in the wash; she sways on the beat."""
    lift = 1.2 if chorus > .5 else (-1.0 if wash > .5 else 0)
    sw = (1 if (t // 4) % 2 else 0)
    # a torso, a head, two arms; her top goes on down behind the people in front of her
    bx = 8.2 + sw
    torso = poly([(4.6 + sw * .5, 48.5), (5.0 + sw, 40.6), (6.2 + sw, 39.0), (10.2 + sw, 39.0), (11.4 + sw, 40.6),
                  (11.8 + sw * .5, 48.5)]) | ((CY > 48) & (CX > 5) & (CX < 12))
    head = disc(bx, 35.6, 2.8, 1.0)
    tail = seg(bx - 1.6, 35.5, bx - 3.4, 39.5, 1.6)                       # a ponytail
    l_hand, r_hand = (2.4 + sw, 27.6 - lift), (14.0 + sw, 29.6 - lift * .6)
    arms = (seg(bx - 2.6, 40.2, bx - 4.6, 34.0, 2.3) | seg(bx - 4.6, 34.0, l_hand[0], l_hand[1], 2.0) |
            seg(bx + 2.6, 40.2, bx + 4.4, 34.6, 2.3) | seg(bx + 4.4, 34.6, r_hand[0], r_hand[1], 2.0))
    hands = disc(l_hand[0], l_hand[1] - .5, 1.3) | disc(r_hand[0], r_hand[1] - .5, 1.3)
    hands &= ~((CX > 10) & (CY < 28))
    arms &= ~((CX > 10) & (CY < 28))
    parts = [(torso, '#185060'), (tail, '#2A1418'), (head, '#2A161C'), (arms, '#40242C'), (hands, '#4A2A30')]
    whole = np.zeros((N, N), bool)
    for m, c in parts:
        im = over(im, m, col(c))
        whole |= m
    # the stage's light: on every top edge, and down her right-hand side
    lefts = whole & ~np.roll(whole, 1, axis=1)
    lit = tops(whole) | (rights(whole) & (CY < 47)) | (lefts & (arms | hands))
    im = im * (1 - (lit * .6)[..., None]) + rimc * (lit * .6)[..., None]
    return im


# those in front of her, far first: the head's middle, its top row, the colour
NEARER = [(14, 49, '#22102C'), (3, 51, '#170A20')]
# half the width of one of them on each row from the crown down: a round head, a neck, sloping shoulders
FROM_BEHIND = (1, 2, 3, 3, 3, 2, 1, 4, 6, 7, 8)


def from_behind(x, top, widest=8):
    """One of them, and where the stage's light lies: the upper right edge of head and shoulder."""
    me = np.zeros((N, N), bool)
    for y in range(top, N):
        half = min(widest, FROM_BEHIND[min(y - top, len(FROM_BEHIND) - 1)])
        me[y, max(0, x - half):x + half + 1] = True
    return me, (tops(me) | (rights(me) & (YY < top + 5))) & (XX >= x)


def in_front(im, t, rimc):
    """The heads and shoulders nearest to us at the left. They bob a pixel as the wave passes, like the
    crowd, and between the big changes of light."""
    for x, top, body in NEARER:
        ph = 2 * math.pi * (x / 44 - t / 16)
        top = top - (1 if math.sin(ph + 2.4) > .55 else 0)
        me, lit = from_behind(x, top)
        im = over(im, me, col(body))
        im = im * (1 - (lit * .42)[..., None]) + rimc * (lit * .42)[..., None]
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
    # the holder, from behind: head and shoulders below, an arm up either side of the head, the elbows out, and
    # both hands on the sign's lower corners
    w = len(SIGN[0])
    mid = sx + w // 2
    me, lit = from_behind(mid, 50, 6)
    for y in range(sy + 8, 58):                                  # each arm two wide, reach px from the middle
        reach = 5 if y < 51 else 7 if y in (53, 54) else 6
        me[y, mid - reach:mid - reach + 2] = me[y, mid + reach - 1:mid + reach + 1] = True
    me[sy + 7, [sx - 1, sx + w]] = True                          # the wrists, beside the sign's edge
    hands = disc(sx + .3, sy + 6.6, 1.1) | disc(sx + w - .3, sy + 6.6, 1.1)
    im = over(im, me, col('#22122C'))
    im = over(im, hands, col('#4A2A36'))
    lit = lit * .42 + tops(hands) * .5
    return im * (1 - lit[..., None]) + rimc * lit[..., None]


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


# the piece that falls behind the sign
HERO_COLOUR = '#7CF0FF'


def hero(t):
    """Where the piece that falls behind the sign is at step t: (x, y, show). It rises with the right-hand
    fountain, drifts down in the side columns, then leftwards until the sign hides it."""
    tx, ty = SIGN_X + 5, SIGN_Y + 2
    x0, y0, _ = CANNONS[1]
    t0, rise, top = FIRE + .5, 3.2, 12.0
    if t < t0:
        return None
    if t < t0 + rise:
        u = (t - t0) / rise
        return x0 - 2 * (1 - (1 - u) ** 2), y0 + (top - y0) * (1 - (1 - u) ** 2), .2 + .8 * u * u
    if t <= LAND:
        u = (t - t0 - rise) / (LAND - t0 - rise)
        y = top + (ty - top) * u
        x = 58.5 - (58.5 - tx) * sk.ease((y - 27) / (ty - 27)) + (.6 * math.sin(u * 9) if y > 30 else 0)
        return x, y, 1.0
    return None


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
    h = hero(t)
    if h:
        x, y, show = h
        draw_piece(im, x, y, HERO_COLOUR, show, t, 0, beam_colour(0, t))
    im = sign(im, t, chorus, wash, rimc)
    for i, (x, top, bottom, w, hh, c, layer) in enumerate(FLAGS):
        if layer == 5:
            flag(im, x, top, bottom, w, hh, c, t, art, flag_sway(t, i))
    im = dancer(im, t, chorus, wash, rimc)
    im = in_front(im, t, rimc)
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


# The colours the picture had when it was approved, each as whole.fraction (RRGGBB.rrggbb, the fraction in 256ths).
# The kit fits a palette at every build, so a figure drawn again would shift sky and light by a level; with these the
# scenery keeps the approved colours to the last pixel. ODD: three colours halfway between two of them.
PALETTE = """
331A30.C93995 C6BAD4.FB0FF2 E8344C.000000 2EC4B0.000000 6E6472.A3B96F FFB43C.000000 24387A.000000
A092B5.0FE2D7 99693C.DEF124 D7A868.F41213 FEEFD8.889B1C 120A1C.D1D001 602F74.50507D 2D8583.000000
184F60.06FE00 B7A7C0.CCA680 91407B.F575E8 5C4A79.C69944 3A2D4C.89144B B78F40.C7FA4B 22112C.3EFC20
3F2369.9E5388 A26B84.24C71C D86668.8F2AE7 4A2A31.2CBAAE 84BD6A.C59176 91FEFF.AB0000 709CD4.D608F5
473F56.1EE313 24184E.BF8720 8D7EA6.728702 E8DCC9.1AC4F4 2A181D.264E8F C4EBF8.0810C2 FBE579.921E14
753478.9499D1 C88BA8.0C57D2 B1507C.B294EE 2E1E3E.98F632 9271D7.1B5AF8 71455F.68DA53 F4C5E9.151C83
597DA8.ECEC87 AEF489.C9B123 B27550.DA0EBE E0A153.F27981 B47B38.000000 734EA2.CE1CC1 69B7AE.6E2DB6
87616A.74D92D 2F1E5D.F227FC 1A1025.925AD7 584F68.E84DDE 4D2A73.EDE6CE AD6E6D.CE127B DEC8FA.378445
F86BBA.443A30 4D2D48.F10159 3F232B.40A6F7 B47D90.1D5A60 B497F6.62CFDD F08762.E3BD19 99BFD5.FAE8F1
EBC29E.32AD74 A459A0.92ADA3 B9BA8E.3FAD20 BCB0CC.7958CA 7D7EC3.F1AAD3 DFACBF.20C955 6BDAFC.DF464F
93607D.B2375F 1E1445.8DEB55 426280.C754CB 81516B.53C494 472843.483F33 51B8D1.AB6344 B184C8.C2D879
D9E6E4.DAB92C AF8371.0EBE36 C8B660.3F248A 6B679C.616F2E 67347B.DDAF53 C65796.646B9A 573F40.EDACCC
D9A8AA.44D768 AB99BB.3D774A 72856B.1BDA71 80A4B4.2199F9 5F3956.AED24D E97661.0F18EB 956F91.4B4FAC
BBD99E.E46891 CB5975.C1E735 8D707C.10E0F2 81448F.FAFAD3 556091.25AFAC 816CA2.E27D8A F7E695.F73CF7
BD8F86.625F35 90D4AB.360DAF F9C6D8.C99F98 9192A0.641045 823A7C.01F77F A56EC4.57C6C9 89A7D2.537B3C
FBE4C0.00E5E9 D9BC83.6AEC96 CBC0B8.9554AE 573983.2D8243 C2F2E8.1DA192 E6CDE7.7D3A85 9B7983.D7A533
9A6BB2.650C84 6E95AF.F9E1BA 7BC5F4.060C65 E5987D.6986A3 C798BD.020082 736B7F.22C424 A67F9B.C8D031
5D9CC9.7E3C61 755687.004244 964D95.92AC40 A27474.46D261 A15978.EED5C3 C87749.CEBF94 927DCC.494AC1
BD8892.C2417B 7F5B57.0A31B6 180B21.267195 AD748C.014178 774B67.B41D44 8D655C.E95902 8F7B91.39E127
3C213D.8593CC 517A93.87231D 7F85A7.7EBB7C AA9EA5.E31B6A 9CCB80.EFA8E4 78E8FA.4058A0 6BBFDC.F9FC07
241420.2890A2 2A1B56.3EE019 47256E.2EF8E6 494F82.0CE176 DB6CA7.470018 99A5BE.047339 8659B0.87D878
9B6877.A48C9E 605D74.9057B2 886AC5.60665E 5F5158.9573B1 372064.9E3C22 95AF8B.17C2BF A0755C.22B1ED
634867.4653DC 291630.71B981 EF7BBE.197DCE 8389D6.55E1A9 A7673E.8D6BF8 BA90A7.AFCD9F 6A517A.AEF10F
3E4073.D0171E E0C671.B89153 C58F9B.595F19 BC79B3.3B3477 CCACC7.0881A9 9BD0F1.1FF666 6C7BAF.72F276
D9B1D2.46778F 945369.B5170A AA7EB5.492247 FDF5ED.C8452C E1F3C2.2FA38C CAA4F9.08F8CE CC846F.111861
693F5C.85D67A 3B4A3B.AFBD5E CC9893.64BB67 4F3265.D08B76 5BACD8.0B4D7A 572C75.1AA72C 717D97.105CBE
83728A.2FAA44 966C6A.C7493A 634493.7B17AE E4A85F.6A4380 714B46.4102CD A686DB.084BB4 B2BDB0.D8D83E
15091D.B857B1 9B8F7F.ECD07B 55324E.16F49F F9D0C2.1C5BA2 80A172.6D7C3C 703E85.7B4517 B3A36A.97B7BE
6AA8CA.33E082 AFBFD8.A2A269 8891BA.9D9E7E BC7F9B.CF43C7 875675.93D544 F89767.C33D45 C292DA.7A2411
533147.A69E78 353162.07E7E4 875C97.C14A9A 6F8DC5.F73DD7
"""
ODD = {'#512F4D': '#4E2D48', '#734990': '#703E85', '#7B3B85': '#823B7C'}


def fitted(seen):
    """Frames in the approved colours, each pixel in the nearest one (KEEP stays exact)."""
    parts = [[bytes.fromhex(h) for h in c.split('.')] for c in PALETTE.split()]
    pal = np.array([[a + b / 256 for a, b in zip(*p)] for p in parts])
    to = {c: c for c in KEEP} | ODD
    new = sorted({c.upper() for f in seen for c in f.values()} - set(to))
    for i in range(0, len(new), 4000):
        some = np.array([rgb(c) for c in new[i:i + 4000]], float)
        near = np.argmin(((some[:, None] - pal[None]) ** 2).sum(-1), axis=1)
        to.update(zip(new[i:i + 4000], (hexc(pal[j]) for j in near)))
    return [{q: to[c.upper()] for q, c in f.items()} for f in seen]


@functools.lru_cache(maxsize=None)
def prepare():
    return sk.settle({art: fitted(frames(art)) for art in (False, True)}, KEEP)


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
