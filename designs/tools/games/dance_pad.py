"""dance-pad: Dance Machine, a dance machine of our own in a dark arcade, shaped like a giant
boombox: a chrome-trimmed teal cabinet with a round woofer either side of its screen, piano keys on
its top and an aerial up at the right, a magenta neon ring in the left woofer and a cyan one in the
right. In front of it stands a steel stage in nine plates, its four pads lit from inside: cyan for
left, magenta for down, amber for up, lime for right, each with a chevron of our own on it. On the
stage, seen from behind, dances a cheerful girl with two bouncing pigtails tied in yellow bands, a
coral tee, periwinkle shorts and white sneakers, lit along her outline by the screen she faces.

On the screen four lanes of chevrons rise to a row of dim ones waiting at the top, two lanes either
side of her head. Each one that reaches the top is struck white and throws four sparks as her foot
lands on its pad: the pad lights, its colour runs up her outline and across the steel, and both
woofers thump. She steps left, forward, right, and back (hand on her hip, an open hand up, turning
to grin at us over her shoulder), stands tall, and jumps, landing in the middle in a cheer on
straight legs, her arms up in a V, as two arrows strike at once and left and right light up
together; then she turns back to the screen for the next phrase. Every step lands on a beat of her
tune: one every four frames of 125 ms is 120 bpm, the jump on frame 0. Her pigtails swing the other
way from each move. A mirror ball hangs in the corner of the face, its tiles catching the light in
turn. The art version is the whole boombox: its carry handle over the top, tweeters over the
woofers, and a taller screen with the score line along its top, where the arrows climb from far
below."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import games_kit as gk  # noqa: E402
import paint_kit  # noqa: E402
from games_kit import M, C, N, mix, outlined  # noqa: E402

SLUG = 'dance-pad'
FRAMES = 20
SPEED = 125
META = {"title": "Dance Machine", "category": "gadget",
        "description": "A dance machine shaped like a giant boombox: arrows rise up its screen and a cheerful "
                       "dancer hits every step on the glowing floor pads. #dancegame #arcade #pixelart"}

INK = '#0A0614'
NEAR4 = ((1, 0), (-1, 0), (0, 1), (0, -1))

paint_kit.register_ramps({
    # the boombox's laminate: deep teal
    'boombox': ['#03080C', '#06121A', '#0A1C26', '#0E2834', '#123644', '#184656', '#20586A', '#2C6E80', '#40889A',
                '#5CA8B6'],
})


# ---- shapes (the figure rig after street_brawler's)

def along(a, b, x, y):
    """How far along a..b the point nearest (x, y) is (0..1), and how far off it is."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((x - a[0]) * dx + (y - a[1]) * dy) / ((dx * dx + dy * dy) or 1)))
    return t, math.hypot(x - a[0] - dx * t, y - a[1] - dy * t)


def capsule(a, b, r0, r1=None):
    """The pixels within r of the segment a..b (r going from r0 to r1 along it): {(x, y): (nx, ny)},
    n the pixel's offset from the axis over the radius."""
    r1 = r0 if r1 is None else r1
    rr = max(r0, r1)
    out = {}
    for y in range(int(math.floor(min(a[1], b[1]) - rr)) - 1, int(math.ceil(max(a[1], b[1]) + rr)) + 2):
        for x in range(int(math.floor(min(a[0], b[0]) - rr)) - 1, int(math.ceil(max(a[0], b[0]) + rr)) + 2):
            t, d = along(a, b, x, y)
            r = r0 + (r1 - r0) * t
            if d <= r:
                qx, qy = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
                out[(x, y)] = ((x - qx) / r, (y - qy) / r)
    return out


def blob(cx, cy, rx, ry=None):
    """An ellipse's pixels: {(x, y): (nx, ny)}."""
    ry = rx if ry is None else ry
    out = {}
    for y in range(int(math.floor(cy - ry)) - 1, int(math.ceil(cy + ry)) + 2):
        for x in range(int(math.floor(cx - rx)) - 1, int(math.ceil(cx + rx)) + 2):
            nx, ny = (x - cx) / rx, (y - cy) / ry
            if nx * nx + ny * ny <= 1.0:
                out[(x, y)] = (nx, ny)
    return out


def lit(n):
    """How squarely a surface with offset n faces the arcade's light, above and to the left behind us."""
    nx, ny = n
    z = math.sqrt(max(0.0, 1 - nx * nx - ny * ny))
    return -0.45 * nx - 0.7 * ny + 0.55 * z


def tone(n, ramp, cut=(0.62, 0.12)):
    s = lit(n)
    return ramp[0] if s > cut[0] else ramp[1] if s > cut[1] else ramp[2]


def shaded(ramp, cut=(0.62, 0.12)):
    return lambda n: tone(n, ramp, cut)


def put_part(px, part, colour_of, line=None):
    """Lay a part over a figure's pixels; where its edge lies over parts already drawn, the line colour
    (if any) separates it from them."""
    for p, n in part.items():
        edge = any((p[0] + dx, p[1] + dy) not in part for dx, dy in NEAR4)
        if edge and line and p in px:
            px[p] = line
        else:
            px[p] = colour_of(n)


# ---- the dancer

SKIN = ('#F8C89C', '#DC9468', '#A45E3C')
HAIR = ('#C8784A', '#8E4626', '#5A220E')
TEE = ('#FF9C84', '#F2504A', '#B0283A')
SHORTS = ('#A8B4FF', '#6C78E8', '#3E44A8')
SHOE = ('#FFFFFF', '#D2DAF0', '#8A92B8')
SOLE = '#38E4FF'
BAND = ('#FFF4A0', '#FFD23C')
RIM = '#B4C0FF'
EYE, MOUTH, BLUSH = '#2A1018', '#8A1C30', '#F48C8C'

# Joints of each pose, facing away from us toward the screen, from the middle between the feet
# (y up is negative). l: her left (our left), r: her right. PAD: how far the side pads are.
# bend: how far each knee turns aside, of all it could (the rest of its bend is toward the screen);
# below 0 it turns inward. leg_knee() puts the knee where thigh and shin keep their length.
PAD = 8.0
POSES = {
    'lift_l': dict(foot_l=(-5.0, -2.2), hip_l=(-2.2, -9.0), foot_r=(2.8, 0), hip_r=(1.2, -9.0), bend=(1.0, 0.5),
                   neck=(-0.6, -16.0), head=(-0.7, -19.8), sh_l=(-3.9, -15.4), elbow_l=(-6.6, -13.4),
                   hand_l=(-8.2, -11.0), sh_r=(2.7, -15.4), elbow_r=(5.0, -13.6), hand_r=(5.6, -16.6)),
    'step_l': dict(foot_l=(-PAD, 0), hip_l=(-5.4, -8.6), foot_r=(0.8, 0), hip_r=(-2.0, -8.6), bend=(0.6, 0.3),
                   neck=(-3.4, -15.6), head=(-3.5, -19.4), sh_l=(-6.7, -15.0), elbow_l=(-9.8, -13.6),
                   hand_l=(-12.2, -12.4), sh_r=(-0.1, -15.0), elbow_r=(2.0, -18.2), hand_r=(2.4, -21.6)),
    # she steps onto the pad farthest from us: her right foot flat on it, that leg one line from hip to
    # shoe, the other straight on the floor, her back leaning away from us a little
    'step_u': dict(foot_l=(-6.8, -2.73), hip_l=(-6.5, -11.8), foot_r=(-0.3, -5.45), hip_r=(-3.4, -13.35), bend=(0, 0),
                   neck=(-5.0, -17.4), head=(-5.0, -21.2), sh_l=(-8.3, -16.8), elbow_l=(-12.0, -17.8),
                   hand_l=(-13.2, -21.0), sh_r=(-1.7, -16.8), elbow_r=(2.0, -17.8), hand_r=(3.2, -21.0)),
    # her front foot lands on the pad before her, in its field: she sinks onto the other leg, its knee out
    'step_d': dict(foot_l=(-1.8, 2.2), hip_l=(-1.8, -6.9), foot_r=(2.8, 0), hip_r=(1.8, -6.9), bend=(0.4, 0.8),
                   neck=(0, -13.9), head=(0, -17.7), sh_l=(-3.3, -13.3), elbow_l=(-5.8, -10.7),
                   hand_l=(-3.6, -8.5), sh_r=(3.3, -13.3), elbow_r=(6.0, -15.9), hand_r=(8.4, -18.7)),
    # up again before the jump: standing tall, her arms going up
    'ready': dict(foot_l=(-2.4, 0), hip_l=(-1.8, -9.1), foot_r=(2.4, 0), hip_r=(1.8, -9.1), bend=(0, 0),
                  neck=(0, -16.0), head=(0, -19.8), sh_l=(-3.3, -15.4), elbow_l=(-7.4, -17.6),
                  hand_l=(-10.1, -21.1), sh_r=(3.3, -15.4), elbow_r=(7.4, -17.6), hand_r=(10.1, -21.1)),
    # the jump: both legs hanging straight down side by side, her feet together
    'air': dict(foot_l=(-2.0, -2.4), hip_l=(-1.7, -11.4), foot_r=(2.0, -2.4), hip_r=(1.7, -11.4), bend=(0, 0),
                neck=(0, -18.0), head=(0, -21.8), sh_l=(-3.3, -17.4), elbow_l=(-6.9, -19.8), hand_l=(-9.2, -23.4),
                sh_r=(3.3, -17.4), elbow_r=(6.9, -19.8), hand_r=(9.2, -23.4)),
    # and the cheer she lands in: standing tall on straight legs, her arms up in a V clear of her hair
    'cheer': dict(foot_l=(-2.4, 0), hip_l=(-1.8, -9.1), foot_r=(2.4, 0), hip_r=(1.8, -9.1), bend=(0, 0),
                  neck=(0, -16.0), head=(0, -19.8), sh_l=(-3.6, -16.0), elbow_l=(-7.5, -18.6),
                  hand_l=(-10.2, -22.2), sh_r=(3.6, -16.0), elbow_r=(7.5, -18.6), hand_r=(10.2, -22.2)),
    # rests between steps: weight in the middle, one fist pumped up by her shoulder
    'groove': dict(foot_l=(-2.8, 0), hip_l=(-1.6, -8.8), foot_r=(2.8, 0), hip_r=(2.0, -8.7), bend=(0.4, 0.4),
                   neck=(0.3, -15.8), head=(0.4, -19.6), sh_l=(-3.0, -15.2), elbow_l=(-5.8, -12.6),
                   hand_l=(-6.4, -9.6), sh_r=(3.6, -15.2), elbow_r=(6.4, -14.0), hand_r=(5.8, -17.6)),
    # on her way to the pad behind: both feet down, her weight going over to the left
    'lift_u': dict(foot_l=(-5.2, 0), hip_l=(-4.2, -9.0), foot_r=(0.8, -0.9), hip_r=(-0.6, -9.7), bend=(0, 0),
                   neck=(-2.4, -16.2), head=(-2.4, -20.0), sh_l=(-5.7, -15.6), elbow_l=(-8.4, -14.6),
                   hand_l=(-9.0, -17.4), sh_r=(0.9, -15.6), elbow_r=(3.6, -14.6), hand_r=(4.2, -17.4)),
    # the foot coming back before she steps back
    'lift_d': dict(foot_l=(-2.8, -2.4), hip_l=(-1.8, -8.8), foot_r=(2.6, 0), hip_r=(1.8, -8.8), bend=(0.9, 0.4),
                   neck=(0, -15.8), head=(0, -19.6), sh_l=(-3.3, -15.2), elbow_l=(-5.8, -12.4),
                   hand_l=(-4.2, -10.0), sh_r=(3.3, -15.2), elbow_r=(5.8, -15.0), hand_r=(7.2, -17.2)),
}
for name, a in (('lift_r', 'lift_l'), ('step_r', 'step_l'), ('groove_l', 'groove')):
    POSES[name] = {k.replace('_l', '_R').replace('_r', '_l').replace('_R', '_r'):
                   v[::-1] if k == 'bend' else (-v[0], v[1]) for k, v in POSES[a].items()}

# The steps: the frame each lands, the pads it lands on. Arrows reach the top of the screen then. A step
# every 4 frames of 125 ms is one beat at 120 bpm, and frame 0 is the tune's first beat, so every step
# lands on a beat: left, up, right, down, and left and right together on frame 0, as she lands.
STEPS = [(4, 'L'), (8, 'U'), (12, 'R'), (16, 'D'), (0, 'L'), (0, 'R')]
TOES = -1            # a bob upward: she goes up on her toes
# (pose, bob) each frame; LOOK: the frames she looks back at us over her shoulder, grinning
PLAN = [('cheer', 0), ('cheer', TOES), ('cheer', 0), ('lift_l', 0), ('step_l', 1), ('step_l', 0), ('groove', 1),
        ('lift_u', 0), ('step_u', 0), ('step_u', 0), ('groove_l', 1), ('lift_r', 0), ('step_r', 1), ('step_r', 0),
        ('groove', 1), ('lift_d', 0), ('step_d', 1), ('step_d', 0), ('ready', 0), ('air', 0)]
LOOK = {16, 17, 18, 19, 0, 1, 2}


SCALE = 1.1         # the poses are drawn for a dancer 25 px tall; she stands a little taller


THIGH = SHIN = 5.1  # px, the same in every pose: with the shoe, 11 to 12 px from hip to sole


def leg_knee(hip, foot, side, bend):
    """Where the knee is, half way along the leg and out to `side` (-1 left, 1 right) by `bend` of what
    thigh and shin leave over; no foot is ever farther from its hip than the leg is long."""
    dx, dy = foot[0] - hip[0], foot[1] - hip[1]
    d = math.hypot(dx, dy)
    if d > THIGH + SHIN:
        raise ValueError(f'the leg from {hip} to {foot} is {d:.1f} px, too long')
    out = side * bend * math.sqrt(THIGH ** 2 - (d / 2) ** 2)
    return hip[0] + dx / 2 + out * dy / d, hip[1] + dy / 2 - out * dx / d


def joints(pose, x0, y0, bob):
    p = POSES[pose]
    j = {k: (x0 + SCALE * v[0], y0 + SCALE * v[1] + (min(0, bob) if k.startswith('foot') else bob))
         for k, v in p.items() if k != 'bend'}
    for s, side, bend in (('l', -1, p['bend'][0]), ('r', 1, p['bend'][1])):
        j['knee_' + s] = leg_knee(j['hip_' + s], j['foot_' + s], side, bend)
    return j


def leg(px, hip, knee, foot, glow, line, toes=False):
    """A leg: the shorts to just above the knee, a bare knee and shin, a white sock and a sneaker, its
    heel to us."""
    put_part(px, capsule(knee, foot, 1.3, 1.1), shaded(SKIN), line)
    for p, n in capsule(hip, knee, 1.8, 1.5).items():
        px[p] = SHORTS[1] if along(hip, knee, *p)[0] < 0.8 else tone(n, SKIN)
    fx, fy = foot
    sock = capsule((fx, fy - 2.0), (fx, fy - 1.0), 1.2)
    for p, n in sock.items():
        px[p] = SHOE[0] if lit(n) > 0.3 else SHOE[1]
    shoe = blob(fx, fy, 1.9, 1.3)
    for p, n in shoe.items():
        c = SHOE[2] if n[1] > 0.45 else SHOE[0] if lit(n) > 0.5 else SHOE[1]
        if n[1] > 0.75:
            c = SOLE
        px[p] = c
    if toes:
        px.update({(int(round(fx)) + d, int(round(fy)) + 2): SOLE for d in (0, 1)})
    if glow:
        colour, a = glow
        for p in list(shoe) + list(sock):
            px[p] = mix(px[p], colour, a)


def arm(px, sh, elbow, hand, line, flat=False):
    put_part(px, capsule(sh, elbow, 1.2, 1.05), lambda n: tone(n, SKIN), line)
    sleeve = capsule(sh, (sh[0] + 0.45 * (elbow[0] - sh[0]), sh[1] + 0.45 * (elbow[1] - sh[1])), 1.5)
    for p, n in sleeve.items():
        px[p] = tone(n, TEE)
    put_part(px, capsule(elbow, hand, 1.0, 1.0), shaded(SKIN), line)
    wx, wy = elbow[0] + 0.78 * (hand[0] - elbow[0]), elbow[1] + 0.78 * (hand[1] - elbow[1])
    for p, n in blob(wx, wy, 1.1).items():
        px[p] = BAND[0] if lit(n) > 0.3 else BAND[1]
    for p, n in blob(*hand, 1.3).items():
        px[p] = tone(n, SKIN)
    if flat:                             # an open hand, as wide at its fingertips as at its palm
        x, y = int(round(hand[0])), int(round(hand[1]))
        px.update({(x + i, y + j): SKIN[0 if i < 1 else 1] for i in (-1, 0, 1) for j in (-1, 0, 1)})


# Her head, 7 x 7 from its top left: from behind, hair parted down the middle; looking back over her
# left shoulder, her face turned to us with a closed, happy eye and a grin.
HEAD_BACK = ['.HHdhh.',
             'HHHdhhd',
             'HHhdhhd',
             'Hhhdhhd',
             'hhhdhdd',
             'hhhhhdd',
             '.Shhdd.']
HEAD_LOOK = ['.HHHhh.',
             'HHHHhhd',
             'Hssshhd',
             'kskkhhd',
             'ssssshd',
             'bswwshd',
             '.smmsd.']
HEAD_COLOURS = {'H': HAIR[0], 'h': HAIR[1], 'd': HAIR[2], 's': SKIN[0], 'S': SKIN[1], 'k': EYE, 'b': BLUSH,
                'm': MOUTH, 'w': '#FFFFFF'}


def head(px, c, look, swing):
    """Her head, with a pigtail either side tied with a yellow band; swing (dx, dy) throws them."""
    cx, cy = c
    x0, y0 = int(round(cx - 3)), int(round(cy - 3.5))
    sx_, sy_ = swing
    for side in (-1, 1):
        root = (x0 + 3 + side * 3.6, y0 + 3.6)
        tip = (root[0] + side * 2.6 + sx_, root[1] + 3.2 + sy_)
        mid = ((root[0] + tip[0]) / 2 + side * 0.6, (root[1] + tip[1]) / 2 - 0.4)
        for a, b, r0, r1 in ((root, mid, 1.5, 1.4), (mid, tip, 1.4, 0.9)):
            for p, n in capsule(a, b, r0, r1).items():
                px[p] = tone(n, HAIR)
        px[(int(round(root[0])), int(round(root[1])))] = BAND[1]
        px[(int(round(root[0])), int(round(root[1])) + 1)] = BAND[1]
    rows = HEAD_LOOK if look else HEAD_BACK
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in HEAD_COLOURS:
                px[(x0 + i, y0 + j)] = HEAD_COLOURS[ch]


def dancer(pose, x0, y0, bob, look, glows, swing=(0, 0)):
    """The dancer in a pose at (x0, y0) (the middle between her feet, on the stage): {(x, y): colour},
    outlined, lit along her top and sides by the screen she faces."""
    j = joints(pose, x0, y0, bob)
    px = {}
    seam = SHORTS[2]
    order = sorted(('l', 'r'), key=lambda s: j['foot_' + s][1])     # the farther foot first
    for s in order:
        leg(px, j['hip_' + s], j['knee_' + s], j['foot_' + s], glows.get(s), seam, bob == TOES)
    for s in order:                                           # the shorts over both shins
        a, b = j['hip_' + s], j['knee_' + s]
        px.update({p: SHORTS[1] for p in capsule(a, b, 1.8, 1.5) if along(a, b, *p)[0] < 0.8})
    hipc = ((j['hip_l'][0] + j['hip_r'][0]) / 2, (j['hip_l'][1] + j['hip_r'][1]) / 2)
    for p, n in capsule((hipc[0] - 1.6, hipc[1] + 0.4), (hipc[0] + 1.6, hipc[1] + 0.4), 2.1).items():
        px[p] = SHORTS[1]
    closed = 6 if POSES[pose]['bend'] == (0, 0) else 4
    for y in range(int(hipc[1]), int(hipc[1]) + closed):      # the shorts are closed between the legs
        row = [x for (x, yy), c in px.items() if yy == y and c == SHORTS[1]]
        px.update({(x, y): SHORTS[1] for x in range(min(row), max(row) + 1)} if row else {})
    hx, hy = j['head']
    for p, n in capsule((hx, hy + 2.5), (hx, hy + 4.5), 1.2).items():
        px[p] = tone(n, SKIN)
    body = capsule(hipc, (j['neck'][0], j['neck'][1] + 1.0), 3.0, 3.5)
    for p, n in body.items():
        px[p] = tone(n, TEE, (0.55, 0.05)) if p[1] < hipc[1] - 0.6 else SHORTS[1]
    for s in ('l', 'r'):
        up = pose.startswith('step') and j['hand_' + s][1] < j['sh_' + s][1]
        arm(px, j['sh_' + s], j['elbow_' + s], j['hand_' + s], TEE[2], flat=up)
    head(px, j['head'], look, swing)
    plain = {(x, y) for (x, y), c in px.items() if c == SHORTS[1]
             and all(any((x + d * i, y) in px for i in range(1, 20)) for d in (-1, 1))}
    for side, a in (((0, -1), 0.45), ((-1, 0), 0.3), ((1, 0), 0.3)):
        px = gk.rimmed(px, RIM, side=side, amount=a)
    px.update({p: SHORTS[1] for p in plain})                  # one colour across, lit only at its sides
    return outlined(px, INK)


def figure_at(k, lay, glows=None):
    """The dancer in frame k, her pigtails thrown the other way from where her head just went."""
    fx, fy = lay.feet
    pose, bob = PLAN[k]
    ppose, pbob = PLAN[k - 1]
    hx, hy = joints(pose, fx, fy, bob)['head']
    px_, py_ = joints(ppose, fx, fy, pbob)['head']
    swing = (max(-2.0, min(2.0, -0.7 * (hx - px_))), max(-2.0, min(1.5, -0.8 * (hy - py_))))
    return dancer(pose, fx, fy, bob, k in LOOK, glows or {}, swing)


# ---- where everything is

class Layout:
    def __init__(self, art):
        self.art = art
        self.top = 8 if art else 26                  # the boombox's top row
        self.base = 46                               # its last row
        self.screen = (14, 10 if art else 28, 49, 43)  # inside the bezel: x0, y0, x1, y1
        self.target = 19 if art else 29              # the row the arrows' tops reach
        self.hud = 12                                # the art version's score line, at the screen's top
        self.tweeters = [(6.5, 20.0), (56.5, 20.0)] if art else []
        self.lanes = {'L': 17, 'D': 25, 'U': 38, 'R': 46}   # each lane's middle column
        self.speakers = [(6.5, 37.0), (56.5, 37.0)]
        self.woofer = 6.2
        self.feet = (31.5, 56)                       # the middle between her feet, standing in the middle
        # the stage's top: its back row, the rows its pads split at, its front, and its lip
        self.rows = (47, 51, 57, 62)
        self.half = (13.0, 17.5)                     # half its width at the back and the front


LANE = {'L': '#38E4FF', 'D': '#FF46C0', 'U': '#FFB22C', 'R': '#86F44A'}
PAD_AT = {'U': (1, 0), 'L': (0, 1), 'R': (2, 1), 'D': (1, 2)}


# ---- arrows: our own, a thick chevron in each lane's colour

CHEVRON = ['...#...',
           '..###..',
           '.##.##.',
           '##...##']


def chevron(way):
    """The arrow's pixels pointing `way`, in a box 7 across its lane: {(i, j): shade}, 0 its lit
    edge, 1 its body, 2 its tips. Up and down are 7 x 4, left and right 4 x 7."""
    px = {(i, j) for j, row in enumerate(CHEVRON) for i, ch in enumerate(row) if ch == '#'}
    turn = {'U': lambda i, j: (i, j), 'D': lambda i, j: (i, 3 - j), 'L': lambda i, j: (j, i),
            'R': lambda i, j: (3 - j, i)}[way]
    px = {turn(i, j) for i, j in px}
    tip = {'U': lambda i, j: j == 3, 'D': lambda i, j: j == 0, 'L': lambda i, j: i == 3,
           'R': lambda i, j: i == 0}[way]
    out = {}
    for (i, j) in px:
        top = (i, j - 1) not in px
        left = (i - 1, j) not in px
        out[(i, j)] = 2 if tip(i, j) and not (top and left) else 0 if top and left else 0 if top and i < 3 else 1
    return out


def arrow_box(way, cx, y):
    """Where an arrow's box goes so that it sits in the lane at column cx with its top at row y."""
    return (cx - 3, y) if way in 'UD' else (cx - 1, y - 1)


def arrow(way, cx, y, colour, state='fly'):
    """An arrow in the lane at column cx, its top at row y: flying up, waiting at the top (dim), or
    struck."""
    x, y = arrow_box(way, cx, y)
    tones = {'fly': (mix(colour, '#FFFFFF', 0.5), colour, mix(colour, '#000000', 0.3)),
             'wait': (mix(colour, SCREEN[0], 0.45), mix(colour, SCREEN[0], 0.6), mix(colour, SCREEN[0], 0.7)),
             'hit': ('#FFFFFF', '#FFFFFF', mix(colour, '#FFFFFF', 0.5)),
             'glow': (mix(colour, '#FFFFFF', 0.4), mix(colour, '#FFFFFF', 0.15), colour)}[state]
    return {(x + i, y + j): tones[sh] for (i, j), sh in chevron(way).items()}


def since(k, frame):
    """How many frames ago `frame` was, round the loop."""
    return (k - frame) % FRAMES


SCREEN = ('#0A1240', '#160E52')      # the screen's own dark, top and foot
RISE = 2                             # how many rows an arrow climbs each frame


def screen(lay, k):
    """What the screen shows in frame k: four lanes, each with its arrow waiting at the top and arrows
    rising to it; one that reaches it is struck white, throwing sparks, as her foot lands."""
    x0, y0, x1, y1 = lay.screen
    d = {}
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            d[(x, y)] = mix(SCREEN[0], SCREEN[1], (y - y0) / max(1, y1 - y0))
    for way, cx in lay.lanes.items():
        for y in range(y0, y1 + 1):
            for x in range(cx - 3, cx + 4):
                d[(x, y)] = mix(d[(x, y)], '#2A3C9C', 0.16)
    for way, cx in lay.lanes.items():
        hit = [f for f, w in STEPS if w == way]
        col = LANE[way]
        age = min(since(k, f) for f in hit)
        d.update(arrow(way, cx, lay.target, col, 'hit' if age == 0 else 'glow' if age == 1 else 'wait'))
        for f in hit:
            dt = (f - k) % FRAMES
            y = lay.target + RISE * dt
            if 0 < dt and y <= y1:
                d.update({p: c for p, c in arrow(way, cx, y, col).items() if p[1] <= y1})
        ty = lay.target
        if age == 0:
            for dx, dy in ((-4, -1), (4, -1), (-4, 4), (4, 4)):
                d[(cx + dx, ty + dy)] = '#FFFFFF'
        if age == 1:
            for dx, dy in ((-5, -1), (5, -1), (-5, 5), (5, 5)):
                d[(cx + dx, ty + dy)] = mix(col, '#FFFFFF', 0.3)
    if lay.art:
        glad = since(k, STEPS[-1][0]) < 3
        for y in range(y0, lay.hud + 6):
            for x in range(x0, x1 + 1):
                d[(x, y)] = '#05081E'
        for x in range(x0, x1 + 1):
            d[(x, lay.hud + 6)] = '#2A3C9C'
        d.update(gk.hud(48250, lives=0, y=lay.hud, x0=x0 + 2, x1=x1 - 2, colours=('o', 'y' if glad else 'w')))
    return {p: c for p, c in d.items() if x0 <= p[0] <= x1 and y0 <= p[1] <= y1}


# ---- the stage

def stage_cell(lay, x, y):
    """Which cell of the stage's 3 x 3 (col, row) a pixel of its top is in, and where in it (0..1 across,
    0..1 down); None off the stage."""
    r = lay.rows
    if not r[0] <= y < r[3]:
        return None
    t = (y + 0.5 - r[0]) / (r[3] - r[0])
    half = lay.half[0] + (lay.half[1] - lay.half[0]) * t
    u = (x + 0.5 - 32) / half * 1.5 + 1.5
    if not 0 <= u < 3:
        return None
    row = 0 if y < r[1] else 1 if y < r[2] else 2
    lo, hi = (r[0], r[1]) if row == 0 else (r[1], r[2]) if row == 1 else (r[2], r[3])
    return int(u), row, u - int(u), (y + 0.5 - lo) / (hi - lo)


MARKS = {'U': ['.#.', '#.#'], 'D': ['##...##', '.##.##.', '..###..'], 'L': ['.##', '##.', '.##'],
         'R': ['##.', '.##', '##.']}


def pad_pixels(lay):
    """Each pad's pixels: {way: {(x, y): 'edge' | 'face' | 'mark'}}, and its middle."""
    out = {w: {} for w in PAD_AT}
    for y in range(N):
        for x in range(N):
            c = stage_cell(lay, x, y)
            if not c:
                continue
            col, row, s, t = c
            for way, at_ in PAD_AT.items():
                if at_ == (col, row) and 0.08 < s < 0.92 and 0.1 < t < 0.95:
                    out[way][(x, y)] = 'face'
    mids = {}
    for way, px in out.items():
        xs = [p[0] for p in px]
        ys = [p[1] for p in px]
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        mids[way] = (cx, cy, (max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2)
        for p in px:
            if any((p[0] + dx, p[1] + dy) not in px for dx, dy in NEAR4):
                px[p] = 'edge'
        mark = MARKS[way]
        h, w = len(mark), len(mark[0])
        for j, row in enumerate(mark):
            for i, ch in enumerate(row):
                if ch == '#':
                    p = (int(round(cx - (w - 1) / 2)) + i, int(round(cy - (h - 1) / 2)) + j)
                    if p in px:
                        px[p] = 'mark'
    return out, mids


def pad_level(way, k):
    """How lit a pad is in frame k: full when a foot lands on it and while it stays, then fading."""
    best = 0.0
    for f, w in STEPS:
        if w == way and since(k, f) < 4:
            best = max(best, (1.0, 1.0, 0.55, 0.25)[since(k, f)])
    return best


def paint_stage(v, lay):
    """The stage: a steel top in nine plates, chrome round its edge, its lip toward us with a row of little
    lamps in the pads' colours. Returns its pixels, and those of its plates."""
    stage, plates = set(), set()
    r = lay.rows
    for y in range(r[0], N):
        for x in range(N):
            c = stage_cell(lay, x, min(y, r[3] - 1))
            if not c:
                continue
            if y >= r[3]:
                gk.put(v, x, y, M('trim', 6.5, 1.0) if y == r[3] else M('cabinet', 2.2, 0.4))
                if y == r[3] + 1 and x % 3 == 1:
                    gk.put(v, x, y, C(mix(LANE['LDUR'[(x // 3) % 4]], '#000000', 0.25)))
            else:
                col, row, s, t = c
                seam = s < 0.07 or s > 0.93 or t < 0.12
                edge = y == r[0] or stage_cell(lay, x - 1, y) is None or stage_cell(lay, x + 1, y) is None
                gk.put(v, x, y, M('trim', 5.0, 1.0) if edge else M('cabinet', 1.4 if seam else 2.8, 1.0))
                if not edge:
                    plates.add((x, y))
            stage.add((x, y))
    return stage, plates


def carpet(v, lay, stage):
    """The arcade's carpet either side of the stage, its swirls."""
    floor = set()
    for y in range(lay.base + 1, N):
        for x in range(N):
            if (x, y) in stage:
                continue
            gk.put(v, x, y, M('carpet', 1.3 + 0.06 * (y - lay.base), 0.8))
            floor.add((x, y))
    ring = ['.##.', '#..#', '.##.']
    swirls = ((1, 50, 'weave_teal', ['##']), (6, 54, 'weave_pink', ring), (1, 58, 'weave_gold', ['#']),
              (3, 61, 'weave_teal', ring), (9, 60, 'weave_gold', ['##']), (60, 50, 'weave_gold', ['##']),
              (54, 54, 'weave_teal', ring), (62, 58, 'weave_pink', ['#']), (57, 61, 'weave_pink', ring),
              (53, 60, 'weave_gold', ['##']))
    for x0, y0, ramp, rows in swirls:
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == '#' and (x0 + i, y0 + j) in floor:
                    gk.put(v, x0 + i, y0 + j, M(ramp, 2.6, 0.8))
    return floor


# ---- the boombox

def paint_boombox(v, lay):
    """The cabinet: a giant boombox, its two woofers either side of the screen, keys on its top at the
    left and an aerial up at the right."""
    x0, y0, x1, y1 = lay.screen
    for y in range(lay.top, lay.base + 1):
        for x in range(N):
            if x in (0, N - 1) and y in (lay.top, lay.base):
                continue
            if y == lay.top:
                p = M('trim', 6.0, 1.0)
            elif y == lay.top + 1:
                p = M('trim', 3.0, 0.8)
            elif y == lay.base:
                p = M('trim', 3.0, 0.5)
            elif y == lay.base - 1:
                p = M('trim', 5.0, 0.8)
            elif x in (0, N - 1):
                p = M('trim', 3.5, 0.6)
            else:
                p = M('boombox', 3.4 - 0.8 * (y - lay.top) / (lay.base - lay.top), 1.0)
            gk.put(v, x, y, p)
    # a stripe along each side under the top, in its woofer's colour
    for x in range(1, N - 1):
        if not x0 - 1 <= x <= x1 + 1:
            colour = '#FF46C0' if x < 32 else '#38E4FF'
            gk.put(v, x, lay.top + 2, C(mix(colour, '#000000', 0.35)))
    # the bezel round the screen
    for y in range(y0 - 1, y1 + 2):
        for x in range(x0 - 1, x1 + 2):
            if x in (x0 - 1, x1 + 1) or y in (y0 - 1, y1 + 1):
                gk.put(v, x, y, M('trim', 6.5 if y == y0 - 1 or x == x0 - 1 else 3.6, 1.0))
            else:
                gk.put(v, x, y, C(SCREEN[0]))
    # the woofers: a chrome ring, a dark surround, a cone lit from the upper left
    for cx, cy in lay.speakers:
        for p, n in blob(cx, cy, lay.woofer + 0.5).items():
            d = math.hypot(*n) * (lay.woofer + 0.5)
            if d > lay.woofer - 0.5:
                q = M('trim', 7.5 if lit(n) > 0.4 else 5.0 if lit(n) > 0 else 3.0, 1.0)
            elif d > lay.woofer - 1.5:
                q = C('#120820')
            else:
                q = M('crt', 2.6 + 2.6 * max(0.0, lit(n)), 1.0)
            gk.put(v, *p, q)
    # the tweeters above the woofers (art version)
    for cx, cy in lay.tweeters:
        for p, n in blob(cx, cy, 3.6).items():
            d = math.hypot(*n) * 3.6
            q = M('trim', 7.5 if lit(n) > 0.4 else 4.5, 1.0) if d > 2.6 else C('#120820') if d > 1.8 else \
                M('crt', 3.0 + 4.0 * max(0.0, lit(n)), 1.0)
            gk.put(v, *p, q)
        gk.put(v, int(cx) - 1, int(cy) - 1, C('#E8EEFF'))
    if lay.art:
        handle(v, lay)
    # the keys along the top at the left, one pressed down: play
    ky = lay.top - 2
    for i in range(4):
        kx = 2 + 3 * i
        down = i == 1
        for x in (kx, kx + 1):
            gk.put(v, x, ky + 1, M('trim', 4.0 if down else 7.0, 1.0))
            if not down:
                gk.put(v, x, ky, M('trim', 8.5, 1.0))
    # the aerial, out of its socket at the right, slanting up and out
    for y in range(3, lay.top):
        t = (lay.top - y) / (lay.top - 3)
        x = int(round(56 + 5 * t))
        gk.put(v, x, y, M('trim', 7.0, 1.0))
    gk.put(v, 61, 2, M('trim', 9.0, 1.0))
    gk.put(v, 62, 2, M('trim', 6.0, 1.0))
    gk.put(v, 61, 1, M('trim', 7.0, 1.0))
    gk.put(v, 55, lay.top - 1, M('trim', 4.0, 1.0))
    gk.put(v, 56, lay.top - 1, M('trim', 6.0, 1.0))
    gk.put(v, 57, lay.top - 1, M('trim', 4.0, 1.0))


def handle(v, lay):
    """The art version's carry handle: a chrome bar on two posts, over the screen."""
    for y in range(1, lay.top):
        for x in range(15, 49):
            post = x in (15, 16, 47, 48) and y >= 3
            bar = y in (1, 2) and 17 <= x <= 46
            corner = (x, y) in ((16, 2), (47, 2), (15, 3), (48, 3))
            if bar or post or corner:
                lit_ = y == 1 or x in (15, 47) or (x, y) in ((16, 2), (15, 3))
                gk.put(v, x, y, M('trim', 8.0 if lit_ else 4.5, 1.0))


BALL = (5.5, 9.0, 4.4)          # the mirror ball over the face's top left corner: its middle and radius


def mirror_ball(v):
    """A mirror ball hanging in the corner: tiles two pixels square, lit from the upper left, on a chain."""
    cx, cy, r = BALL
    for y in range(0, int(cy - r) + 1):
        gk.put(v, int(cx), y, M('trim', 3.0 if y % 2 else 4.5, 1.0))
    for p, n in blob(cx, cy, r).items():
        tile = (p[0] // 2 + p[1] // 2) % 2
        s_ = lit(n)
        step = 8.6 if s_ > 0.75 else 6.6 if s_ > 0.45 else 4.6 if s_ > 0.1 else 2.8
        gk.put(v, *p, M('trim', step - (1.4 if tile else 0), 1.0))


def ball_glints():
    """Three tiles of the ball catching the light in turn, as it turns."""
    out = [dict() for _ in range(FRAMES)]
    for (x, y, start, c) in ((3, 7, 3, '#FFFFFF'), (6, 11, 10, '#FFC8EC'), (7, 6, 16, '#C8F8FF')):
        for k, f in enumerate(gk.glint(FRAMES, x, y, start, colour=c, dim=mix(c, '#8890B0', 0.4))):
            out[k].update(f)
    return out


def thump(k):
    """How hard the woofers push in frame k: on every step, hardest on the jump, gone in two frames."""
    out = 0.0
    for f, _ in STEPS:
        a = since(k, f)
        if a < 3:
            out = max(out, (1.0, 0.45, 0.15)[a])
    return out


def woofer_lights(lay):
    """The neon ring inside each woofer's chrome, magenta and cyan, brighter as it thumps, and the dust
    cap pushing out a pixel."""
    out = []
    for k in range(FRAMES):
        a = thump(k)
        d = {}
        for (cx, cy), colour in zip(lay.speakers, ('#FF46C0', '#38E4FF')):
            for p, n in blob(cx, cy, lay.woofer - 0.5).items():
                if math.hypot(*n) * (lay.woofer - 0.5) > lay.woofer - 1.5:
                    d[p] = mix(mix(colour, '#000000', 0.5), mix(colour, '#FFFFFF', 0.2 * lit(n) + 0.1), 0.4 + 0.6 * a)
            for p, n in blob(cx, cy, 1.5 + (1.0 if a > 0.9 else 0.0)).items():
                d[p] = mix('#3A4262', '#D4DCF0', max(0.0, lit(n)))
        out.append(d)
    return out


# ---- the picture

PADS = {}


def glow_above(v, lay):
    """The machine's light on the dark wall over its top: an even band fading in a few rows, so no
    edge round the clock (after claw_machine's)."""
    for y in range(max(0, lay.top - 5), lay.top):
        a = 0.2 * ((y - lay.top + 6) / 6) ** 2
        for x in range(N):
            p = v.back.get(x, y)
            v.back.put(x, y, C(mix(p[1], '#7A3CB4', a)))


def paint(v):
    lay = Layout(v.art)
    gk.backdrop(v, [(0, '#05050C'), (26, '#0A0916'), (46, '#120E24'), (63, '#120E24')])
    glow_above(v, lay)
    paint_boombox(v, lay)
    stage, plates = paint_stage(v, lay)
    floor = carpet(v, lay, stage)
    pads, mids = pad_pixels(lay)
    PADS.clear()
    PADS.update(pads)
    # the screen's cool light down on the stage, and each pad's light round it when a foot lands
    x0, y0, x1, y1 = lay.screen
    gk.shine(v, gk.spill(x0, y0, x1, y1 + 3, reach=12, spread=0.6), 'violet', steps=1.6, tint=0.25,
             only=stage | floor)
    for way, (cx, cy, rx, ry) in mids.items():
        lv = [pad_level(way, k) for k in range(FRAMES)]
        big = 1.4 if way == 'U' else 1.0
        gk.shine(v, gk.pool(cx, cy, (rx + 5) * big, (ry + 3) * big), LANE[way], lv, steps=1.4, tint=0.7,
                 only=(plates | floor) - set(pads[way]))
    v.anim('woofers', woofer_lights(lay), role='light', lit=False)
    if not v.art:
        mirror_ball(v)
        v.anim('glints', ball_glints(), role='light', lit=False)
    pad_frames = []
    for k in range(FRAMES):
        d = {}
        for way, px in pads.items():
            a = pad_level(way, k)
            col = LANE[way]
            for p, what in px.items():
                if what == 'mark':
                    c = mix(mix(col, '#000000', 0.12), '#FFFFFF', a)
                elif what == 'edge':
                    c = mix(mix(col, '#000000', 0.55), mix(col, '#FFFFFF', 0.2), a)
                else:
                    c = mix(mix(col, '#06040E', 0.84), mix(col, '#FFFFFF', 0.1), a)
                d[p] = c
        pad_frames.append(d)
    v.anim('pads', pad_frames, role='light', lit=False)
    v.anim('action', action(v, lay, mids, pad_frames), lit=False)
    layers = v.layers()
    v.layers = lambda: [(name, role, [fitted(f) for f in frames], sky) for name, role, frames, sky in layers]


def pad_light(fig, cx, cy, rx, colour, a, foot=None):
    """A lit pad's colour on the dancer: along her outline and the edge inside it, strongest low down
    and over the pad; with foot, only on the outline close to that foot."""
    out = dict(fig)
    for p, c in fig.items():
        up = cy - p[1]
        side = abs(p[0] - cx) - rx
        if not (-3 <= up <= 10 and side < 3) or foot and math.dist(p, foot) > 3:
            continue
        s = a * (1 - max(0, up) / 11) * (1.0 if side < 0 else 0.5)
        if c == SHORTS[1]:
            continue
        if c == INK:
            out[p] = mix(INK, colour, 0.8 * s)
        elif not foot and any(fig.get((p[0] + dx, p[1] + dy)) == INK for dx, dy in NEAR4):
            out[p] = mix(c, colour, 0.4 * s)
    return out


def shadow(k, lay):
    """Her shadow on the stage, cast toward us by the screen's light: a soft dark oval under each foot
    on the stage (not on a lit pad), and one under her as she jumps. {(x, y): how dark}."""
    fx, fy = lay.feet
    pose, bob = PLAN[k]
    j = joints(pose, fx, fy, bob)
    out = {}
    feet = [j['foot_l'], j['foot_r']] if pose != 'air' else [(fx, fy)]
    for x, y in feet:
        y = fy + (y - fy if pose != 'air' else 0)
        for (px, py), n in blob(x + 0.3, y + 1.4, *((2.6, 1.0) if pose != 'air' else (4.5, 1.9))).items():
            out[(px, py)] = max(out.get((px, py), 0.0), 0.5 if abs(n[0]) < 0.6 else 0.3)
    return out


def action(v, lay, mids, pad_frames):
    """The screen and the dancer in front of it, her shadow under her, lit from below by the pads she
    lands on."""
    out = []
    for k in range(FRAMES):
        d = dict(screen(lay, k))
        for p, a in shadow(k, lay).items():
            if any(p in pad_pixels_of and pad_level(w, k) > 0.3 for w, pad_pixels_of in PADS.items()):
                continue
            d[p] = mix(pad_frames[k].get(p) or gk.under(v, *p, k), '#000000', a)
        glows = {}
        for s, way in (('l', 'L'), ('r', 'R')):
            if pad_level(way, k) and PLAN[k][0] == 'step_' + s:
                glows[s] = (LANE[way], 0.3 * pad_level(way, k))
        fig = figure_at(k, lay, glows)
        for way, (cx, cy, rx, ry) in mids.items():
            a = pad_level(way, k)
            if a:
                # the pad behind her lights the foot she puts on it, not her back
                foot = joints(PLAN[k][0], *lay.feet, PLAN[k][1])['foot_r'] if way == 'U' else None
                fig = pad_light(fig, cx, cy, rx, LANE[way], a, foot)
        d.update(fig)
        out.append(d)
    return out


# The picture's palette. Every colour goes to the nearest of these (those in TIES, which lie between
# two, to the one named) instead of to a palette fitted anew at each build, so that a change to one
# pose leaves the machine, its lights and every other pose exactly as they are.
PALETTE = """
#05081E #06050D #080711 #090814 #0A1240 #0B0A18 #0E0C1D #0E2834 #100B20 #101049 #101420 #111851 #120E24 #13465A
#141756 #17102C #18165B #181830 #18202E #194863 #196773 #1A2918 #1A2D46 #1B1236 #1C5379 #1D1B3A #1D678C #1F576A
#201640 #213254 #221D43 #2386A9 #241747 #251317 #2594A6 #272E3F #294223 #2A3C9C #2AA0B3 #2B8897 #2C393B #2CAABE
#2E2014 #2F0F2B #2F295A #30BCD3 #311F5E #31C9E0 #324276 #335340 #362C67 #372245 #374D85 #375C28 #38669C #39E4FF
#3A2F6E #3A4163 #3A4258 #3BA2B3 #3C6E21 #3D6A43 #3E2A19 #3E44A8 #40ADBF #42C1D5 #433358 #43515B #444A6B #49163D
#497F2F #4E3C6B #4E4DA2 #4E8E46 #4EE6FF #516963 #525C76 #52745E #52C3D5 #54423A #549034 #552362 #568DD4 #575E80
#5A220E #5A3812 #5B455A #5C1A4C #5C9A3D #5CD9FF #5EAA34 #60E9FF #611C54 #614B67 #6269C2 #64B738 #64D6E8 #67481E
#68708C #6A5889 #6B77B2 #6C2771 #6C5238 #6C78E8 #6D949D #6DC43F #6DE0C7 #707C98 #71EBFF #7265C2 #72B94B #732056
#735014 #74375F #745157 #74A3E5 #75576D #76D741 #77E6A0 #79C0F4 #7B80AA #8083B7 #8087A2 #80A4AF #82677B #848DEE
#85DBFC #8690DD #86F44A #8786C3 #88ECFF #8A1C30 #8E4626 #8F6F89 #912F86 #916A35 #9184A1 #92F55C #965DC1 #966B65
#96A2BC #96A3CF #96A7ED #973074 #98E170 #996F26 #9CF2FF #9EC0FF #9EF66E #A1808A #A2ABC3 #A3B396 #A3C7AB #A3E4F5
#A45F3D #A62E7D #A793AD #A8E897 #A97C76 #AAB7FF #ABCDE0 #AC7B67 #ADE1B0 #B0283A #B15675 #B1AEF0 #B27D1F #B33488
#B3438D #B385B3 #B3C178 #B56F90 #B5F695 #B7BDD6 #BDA4B8 #BE3790 #BE4A97 #BE6669 #BF8621 #BF989B #C08E38 #C0B385
#C0CAE0 #C1CBF7 #C28E81 #C2F9A5 #C3AFC5 #C4F7FF #C8784A #CB9158 #CE9027 #CEC6DA #D0A195 #D0D7FE #D0D8EF #D1B2D0
#D2B8F0 #D43CA1 #D54CA6 #D55BAB #D8C5C9 #D9829D #D9FBC9 #DC9568 #DEACBB #DF7280 #E03EA9 #E09CE5 #E09D27 #E4C6B9
#E7E4BC #E7ECFF #E86EBE #E8A7A9 #E8B65D #E8CD76 #EBFDE1 #ECA992 #F0F6FF #F1A9DD #F1CCF1 #F2504A #F48C8C #F7C89C
#FF48C1 #FF5BC7 #FF6BCD #FF7AD2 #FF9024 #FF9C84 #FF9FDF #FFB22C #FFBA41 #FFC156 #FFD180 #FFD23C #FFD896 #FFE23C
#FFF4A0 #FFFFFF
""".split()
TIES = {'#07060F': '#080711', '#1A1B35': '#181830', '#1D163C': '#1D1B3A', '#20183C': '#1D1B3A',
        '#21152F': '#1B1236', '#23233B': '#221D43', '#261C47': '#221D43', '#2C2343': '#221D43',
        '#3A3367': '#3A2F6E', '#4AC2D5': '#52C3D5', '#555D7B': '#525C76', '#8479A1': '#8087A2',
        '#A0713E': '#916A35', '#B3BBF5': '#B1AEF0', '#C0D9FF': '#D0D7FE'}


def fitted(f, seen={}):
    """A frame {(x, y): colour} in the palette's colours."""
    for c in f.values():
        if c not in seen:
            seen[c] = TIES.get(c) or min(PALETTE, key=lambda q: sum((a - b) ** 2 for a, b in zip(gk.rgb(c), gk.rgb(q))))
    return {p: seen[c] for p, c in f.items()}


if __name__ == '__main__':
    gk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED)
