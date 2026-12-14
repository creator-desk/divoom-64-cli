"""cajun-dance-hall: Cajun Dance Hall, a design of the Louisiana series.

The picture. The inside of an old wooden dance hall at night, seen from the edge of the floor at a little height. The
long room recedes to a low stage at the far end. Its plank walls glow amber in the light of wall lamps and strings of
bulbs; the plank ceiling overhead is crossed by beams, darker on the face, where the clock sits on it. The polished wooden floor runs in long boards
toward the stage and holds the lamps as soft gold streaks. Tall windows in the side walls are dark blue-violet with the
night outside; a few plain frames hang on the walls (blank, no pictures), and a ceiling fan turns slowly. Small tables
and chairs stand at the sides of the floor. On the stage, lit warm against a plum curtain, a small band plays: an
accordion player in the middle, a fiddler beside him, a guitarist and a triangle player at the ends. The floor is full
of couples two-stepping round in a ring, anticlockwise as the dance goes. Everyone wears ordinary modern clothes in
muted colours (denim blue, rust, cream, sage, plum, mustard, slate): jeans, shirts, dresses, a hat or two. No signs,
names, flags, brands or lettering.

Something alive. Eight couples circle the floor, each pair two tiny figures close together, holding each other, the
leader facing the way they go and the follower facing him; each couple turns once a loop, at its own moment, the
partners swapping sides. The accordion's bellows open and close, the fiddle bow saws, the guitarist strums, the triangle
player taps; two people at a side table nod along; the fan turns slowly; the bulbs are steady. A couple sitting at a
table on the left gets up and joins the dance as a gap in the ring comes by, and another couple leaves the ring there
to sit down as the loop comes round.

The story, once a loop (48 frames at 200 ms), in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds, which is the two-step's own quick, quick, slow. Half the couples (and the
fan) step on the beat's first change, the other half (and the band and the nodding pair) on its second (`own_pose`),
so each mover changes once in three frames and the whole floor never jumps at once. Frame 0: the ring
mid-dance, three couples mid-turn, the band playing. The ring travels half way round the floor in a loop; the couples'
clothes repeat every four places, so at the join each couple stands in the frame-0 place of a couple dressed as it is,
turned as it was. The couple at the table rises and fills the gap at the start; the couple that dances into that place
at the end of the loop sits down in their chairs, and frame 0 finds them seated.

How it is drawn. One-point perspective: each pixel is traced to the surface it sees (back wall, side walls, floor,
ceiling, `surface`), painted in that material's ramp, and lit by the lamps (`light_at`) in room coordinates. The floor
mirrors each lamp below it as a soft streak. The figures are hand-drawn sprites at whole pixels, two pixels wide in
every row, in three sizes by their depth on the floor; a couple's two partners sit side by side, overlap, or swap sides
by the way the couple faces (`couple_layout`), never rotated. The nearer figure is drawn last.

The face. The clock and the date sit on the dark ceiling and the shaded top of the back wall, in cream and peach. The
bulb strings run along the tops of the side walls and across the top of the back wall under the date; the fan hangs
in the left column. Nothing changes at x 10-54 above row 28: the band's heads are below row 30. The art version adds
two bulb strings across the ceiling and hangs the fan over the middle of the room.

Ramps: the series' la_ ramps (from french_quarter_rain.py: la_gold, la_lamp, la_window, la_dusk, la_carnival_*), and
this picture's own la_dance_ ramps (plank walls, ceiling, polished floor, the night in the windows, the stage curtain,
the stage's boards).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc  # noqa: E402

SLUG = 'cajun-dance-hall'
FRAMES, SPEED = 48, 200
META = {"title": "Cajun Dance Hall", "category": "creative",
        "description": "Couples two-step round the polished floor of an old wooden dance hall at night, lamplight "
                       "glowing on the plank walls, while an accordion, a fiddle, a guitar and a triangle play on a "
                       "small stage. #louisiana #cajun #pixelart"}
# cream clock, peach date: on the dark ceiling
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Louisiana series' light (shared, as in french_quarter_rain.py), and this picture's own (la_dance_)

pk.register_ramps({
    'la_sky': pk.make_ramp(['#6E6890', '#948CB0', '#BCAEC4', '#E4C8BC', '#F8DCA8', '#FFF0CC']),
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    'la_dusk': pk.make_ramp(['#160F36', '#2E1C5A', '#58307A', '#8E4A88', '#C86C88', '#F09A80', '#FFC88C']),
    'la_cypress': pk.make_ramp(['#0C1A1A', '#183226', '#2C4C30', '#4E6C38', '#869A4C', '#C4C47C']),
    'la_river': pk.make_ramp(['#1E1418', '#3A2620', '#5E4030', '#8A6444', '#B8905E', '#E2C48C']),
    'la_carnival_purple': pk.make_ramp(['#1E0C34', '#3C1460', '#62228E', '#8A44B4', '#B880D8', '#E4C4F0']),
    'la_carnival_green': pk.make_ramp(['#082418', '#0E4426', '#1A6A34', '#3A9444', '#7CC064', '#C8E8A0']),
    'la_carnival_gold': pk.make_ramp(['#3C2010', '#7A4818', '#BC7E1E', '#E8B430', '#FFDC6A', '#FFF4C0']),
    'la_iron': pk.make_ramp(['#08080E', '#10141C', '#1A2028', '#283038', '#3E4648', '#5C6260']),
    'la_wet': pk.make_ramp(['#0E0C24', '#1A1838', '#2A2850', '#3E3C66', '#5E5A84', '#8E88A8']),
    'la_window': pk.make_ramp(['#4A1E3E', '#93364A', '#D8683E', '#FFA848', '#FFD478', '#FFF4C4']),
    'la_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
    # plank walls: deep brown in the shade, amber where the lamps reach, honey at their brightest
    'la_dance_plank': pk.make_ramp(['#1E0E14', '#3A1C1C', '#5E3024', '#8A4C2C', '#B87038', '#DC9A4C', '#F4C470']),
    # the plank ceiling, dark and warm
    'la_dance_ceiling': pk.make_ramp(['#120A12', '#1E1018', '#2C161C', '#3E2022', '#542C28', '#6E3C2E']),
    # the polished floor: honey boards, a gold sheen where the lamps lie on it
    'la_dance_floor': pk.make_ramp(['#2A1410', '#4E2618', '#7A4020', '#A85E2A', '#CE843A', '#EAAE56', '#FFDA8C']),
    # the night in the windows: deep blue-violet
    'la_dance_night': pk.make_ramp(['#0C0A24', '#16123A', '#221C52', '#30286A', '#443884', '#5C4C9C']),
    # the stage curtain: deep plum-burgundy folds
    'la_dance_curtain': pk.make_ramp(['#1A0818', '#34102A', '#521C3C', '#74304C', '#9A4A5C', '#C2706C']),
    # the stage's boards
    'la_dance_stage': pk.make_ramp(['#160A0E', '#2A1414', '#44201A', '#64321E', '#8A4A26', '#B46A32']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


POSES = beat(FRAMES - 1) + 1    # 32 poses a loop


def own_pose(b, group):
    """The pose a mover in `group` shows at pose b. Group 0 changes only on the beat's first change (into odd poses),
    group 1 only on its second (into even poses), so half the floor steps at a time: the whole floor at once would
    flash. Each mover changes once every three frames; pose -1 is the last pose of the loop before."""
    return b - (b % 2 == group)

# ---- the room in perspective

VPX, VPY = 32.0, 30.0           # the vanishing point
HALF_W = 20.0                   # half the room's width, in back-wall pixels
BELOW = 12.0                    # the floor below the eye
ABOVE = 13.0                    # the ceiling above the eye
LENGTH = 70.0                   # from the eye to the back wall


def surface(x, y):
    """What pixel (x, y) sees: (name, s, X, Y), s the scale there (1 at the back wall, larger nearer), X across the
    room from its middle, Y up from the eye's height, both in back-wall pixels."""
    u, v = x + 0.5 - VPX, y + 0.5 - VPY
    cands = (('wall', abs(u) / HALF_W), ('floor', v / BELOW), ('ceiling', -v / ABOVE))
    name, s = max(cands, key=lambda c: c[1])
    if s < 1.0:
        return 'back', 1.0, u, -v
    return name, s, u / s, -v / s


def to_screen(X, Y, s):
    """Where a point of the room (X, Y at scale s) falls on the panel, as continuous coordinates."""
    return VPX + X * s, VPY - Y * s


def depth(s):
    """The distance from the eye, in back-wall pixels."""
    return LENGTH / s


# lamps: (X, Y, s, strength). Sconces on the side walls between the windows, two by the stage, the stage light.
LAMPS = [(-19.4, -3.0, 2.15, 1.0), (19.4, -3.0, 2.15, 1.0),
         (-19.4, -3.0, 1.38, 0.9), (19.4, -3.0, 1.38, 0.9),
         (-15.0, -2.0, 1.01, 0.8), (15.0, -2.0, 1.01, 0.8),
         (0.0, 2.0, 1.06, 0.9)]


def light_at(X, Y, s, sharp=1.0):
    """How strongly the lamps light a point of the room, 0..~1.5."""
    z = depth(s)
    tot = 0.0
    for lx, ly, ls, st in LAMPS:
        d2 = (X - lx) ** 2 + (Y - ly) ** 2 * 1.2 + (z - depth(ls)) ** 2
        tot += st / (1.0 + d2 / (90.0 * sharp))
    # the general warmth of the bulbs under the ceiling
    tot += 0.28 * max(0.0, min(1.0, (Y + 6.0) / 18.0))
    return tot


def is_window(side_X, Y, s):
    """Windows in the side walls: two tall ones each side, between the sconces."""
    z = depth(s)
    for z0, z1 in ((40.0, 47.0), (55.5, 62.5)):
        if z0 <= z <= z1 and -7.5 <= Y <= 4.5:
            edge = min(z - z0, z1 - z, (Y + 7.5) * 1.6, (4.5 - Y) * 1.6)
            return True, edge, (z - z0) / (z1 - z0), (Y + 7.5) / 12.0
    return False, 0, 0, 0


def is_frame(side, X, Y, s):
    """Blank frames on the side walls: (inside, edge) for a small frame between window and lamp."""
    z = depth(s)
    frames = {-1: [(48.6, 53.4, 1.4, 5.6)], 1: [(47.4, 51.0, 0.8, 4.0)]}
    for z0, z1, y0, y1 in frames[side]:
        if z0 <= z <= z1 and y0 <= Y <= y1:
            edge = min(z - z0, z1 - z, (Y - y0) * 1.5, (y1 - Y) * 1.5)
            return True, edge
    return False, 0


STAGE = dict(s0=1.0, s1=1.16, top=-12.0 + 3.4, half=12.5)   # the stage: from the back wall to s1, its top's height


def stage_hit(x, y):
    """Whether pixel (x, y) sees the stage, and which face: 'top' or 'front'."""
    u, v = x + 0.5 - VPX, y + 0.5 - VPY
    st = STAGE
    # its front face: the plane s = s1, from the floor up to its top
    X, Y = u / st['s1'], -v / st['s1']
    if abs(X) <= st['half'] and -BELOW <= Y <= st['top']:
        return 'front', X, Y
    # its top: Y = top, s in s0..s1
    if v > 0:
        s = v / -st['top']
        if st['s0'] <= s <= st['s1'] and abs(u / s) <= st['half']:
            return 'top', u / s, s
    return None


def room(art):
    """The still room, before anything moves: a float image."""
    im = np.zeros((N, N, 3))
    for y in range(N):
        for x in range(N):
            name, s, X, Y = surface(x, y)
            L = light_at(X, Y, s)
            if name == 'back':
                im[y, x] = back_wall(x, y, X, Y, L, art)
            elif name == 'wall':
                im[y, x] = side_wall(x, y, X, Y, s, L, art)
            elif name == 'floor':
                im[y, x] = floor(x, y, X, s, L)
            else:
                im[y, x] = ceiling(x, y, X, Y, s, L, art)
            hit = stage_hit(x, y)
            if hit:
                im[y, x] = stage(x, y, hit, L)
    return im


def plank_tone(seed, i):
    return 0.45 * (pk.noise(i, seed, 3) - 0.5)


def back_wall(x, y, X, Y, L, art):
    # boards run across; the top of the wall is in shade, the lower part warm
    board = math.floor((Y + 40) / 2.2)
    seam = ((Y + 40) % 2.2) < 0.55
    step = 1.4 + 4.4 * min(1.1, L) + plank_tone(11, board)
    # the wall's top is in the shade under the ceiling, where the clock and the date sit on the face
    step -= max(0.0, (Y - 1.5) * (0.28 if art else 0.5))
    if seam:
        step -= 0.55
    # behind the band: a plum stage curtain in soft folds under a gathered valance
    top = 0.6 + 0.6 * math.cos((X + 40) * 2 * math.pi / 3.2)
    if abs(X) <= 12.5 + 0.4 * (Y + 10) / 13 and -10.0 <= Y <= top:
        fold = 0.5 + 0.5 * math.cos((X + 40) * 2 * math.pi / 2.6)
        st = 1.3 + 1.0 * fold + 1.2 * min(1.0, L) + (0.8 if Y > top - 0.9 else 0.0)
        return ramp('la_dance_curtain', st)
    # wainscot: darker boards below a rail
    if Y < -8.6:
        return ramp('la_dance_plank', step - 0.8)
    if -8.6 <= Y < -8.0:
        return ramp('la_dance_plank', step + 0.7)
    return ramp('la_dance_plank', step)


def side_wall(x, y, X, Y, s, L, art):
    side = -1 if X < 0 else 1
    win, edge, wz, wy = is_window(X, Y, s)
    if win:
        if edge < 0.8:
            return ramp('la_dance_plank', 4.6 + 1.4 * min(1.0, L))            # the frame catches the light
        # the night: deeper at the top, a little lighter low down, a faint reflection of the room
        st = 1.2 + 1.6 * wy + 0.6 * pk.noise(int(wz * 4), int(wy * 5), 9)
        return ramp('la_dance_night', st)
    fr, fedge = is_frame(side, X, Y, s)
    if fr:
        base = 1.4 + 4.8 * min(1.25, L)
        if fedge < 0.7:
            return ramp('la_dance_plank', base - 1.6)
        return mix_arr(ramp('la_dance_plank', base), col('#9A8C70'), 0.4)
    board = math.floor((Y + 40) / 2.0)
    seam = ((Y + 40) % 2.0) < 0.5
    step = 1.4 + 4.8 * min(1.25, L) + plank_tone(17 + side, board)
    step -= max(0.0, (Y - 1.5) * (0.2 if art else 0.32))
    if seam:
        step -= 0.6
    if Y < -8.6:
        step -= 0.8
    elif Y < -8.0:
        step += 0.7
    return ramp('la_dance_plank', step)


def mix_arr(a, b, t):
    return a + (b - a) * t


def floor(x, y, X, s, L):
    # boards run toward the stage, each its own tone; the sheen of each lamp lies under it as a soft streak
    board = math.floor((X + 40) / 2.6)
    seam = ((X + 40) % 2.6) < 0.35 * s
    step = 2.6 + 2.6 * min(1.2, L) + 0.8 * plank_tone(23, board)
    if seam:
        step -= 0.6
    step += 4.0 * floor_sheen(x, y)
    return ramp('la_dance_floor', min(8.8, step))


def floor_sheen(x, y):
    """The lamps mirrored in the polished floor: soft streaks, longer down the panel than across."""
    tot = 0.0
    for lx, ly, ls, st in LAMPS:
        mx, my = to_screen(lx * 0.97, -2 * BELOW - ly, ls)
        dx = (x + 0.5 - mx) / (0.9 + 0.5 * ls)
        dy = (y + 0.5 - my) / (3.0 + 2.2 * ls)
        tot += st * math.exp(-(dx * dx + dy * dy))
    return min(1.0, tot)


def ceiling(x, y, X, Y, s, L, art):
    z = depth(s)
    step = 2.9 + 1.4 * min(1.0, L) + 0.6 * plank_tone(41, math.floor(z / 2.4))
    # boards across the room, and heavier beams at intervals
    if (z % 2.4) < 0.55:
        step -= 0.5
    for zb in (24.0, 34.0, 46.0, 60.0):
        if abs(z - zb) < 1.1:
            step = 1.4 + 0.6 * min(1.0, L)
            if z - zb > 0.5:
                step += 2.0           # its lit lower edge, toward us
    if art:
        # no clock to keep clear: the boards catch the bulbs' warm light
        return ramp('la_dance_plank', step * 0.8)
    return ramp('la_dance_ceiling', step)


def stage(x, y, hit, L):
    face = hit[0]
    if face == 'front':
        X, Y = hit[1], hit[2]
        if Y > STAGE['top'] - 0.5:
            return ramp('la_dance_stage', 4.6)                   # the lit nosing of the boards
        return ramp('la_dance_stage', 1.6 + 0.6 * (pk.noise(int((X + 20) / 2.5), 0, 31)))
    X = hit[1]
    return ramp('la_dance_floor', 3.6 + 0.5 * plank_tone(29, math.floor((X + 40) / 3.0)))


# ---- lamps and bulbs

def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        c = col(c) if isinstance(c, str) else c
        im[y, x] = im[y, x] + (c - im[y, x]) * min(1.0, a)


def add_glow(im, cx, cy, r, colour, strength, keep=None):
    """A soft round glow added over what is there (light, not paint)."""
    c = col(colour)
    for y in range(int(cy - r - 1), int(cy + r + 2)):
        for x in range(int(cx - r - 1), int(cx + r + 2)):
            if 0 <= x < N and 0 <= y < N and (keep is None or keep(x, y)):
                d = math.hypot(x + 0.5 - cx, (y + 0.5 - cy) * 1.1)
                if d < r:
                    w = strength * (1 - d / r) ** 2
                    im[y, x] = im[y, x] + (c - im[y, x]) * w


def sconces(im):
    """The wall lamps: a small shade glowing amber, its halo on the planks."""
    for lx, ly, ls, st in LAMPS[:6]:
        x, y = to_screen(lx, ly, ls)
        add_glow(im, x, y, 3.0 + 2.2 * ls, '#FFB050', 0.4)
        add_glow(im, x, y, 1.4 + 0.8 * ls, '#FFE0A0', 0.45)
    for lx, ly, ls, st in LAMPS[:6]:
        x, y = to_screen(lx, ly, ls)
        xi, yi = int(math.floor(x)), int(math.floor(y))
        if ls > 1.8:                    # the nearest: a shade two pixels wide over a bright mouth
            put(im, xi, yi - 1, ramp('la_lamp', 5.4))
            put(im, xi + (1 if lx < 0 else -1), yi - 1, ramp('la_lamp', 3.6))
            put(im, xi, yi, ramp('la_lamp', 9.6))
            put(im, xi + (1 if lx < 0 else -1), yi, ramp('la_lamp', 7.8))
        else:
            put(im, xi, yi - 1, ramp('la_lamp', 5.0))
            put(im, xi, yi, ramp('la_lamp', 9.2))


def catenary(a, b, sag, n=200):
    """Points of a hanging string from room point a to b (X, Y, s), sagging `sag` at its middle: [(x, y, t)]."""
    out = []
    for i in range(n + 1):
        t = i / n
        X = a[0] + (b[0] - a[0]) * t
        Y = a[1] + (b[1] - a[1]) * t - sag * 4 * t * (1 - t)
        z = depth(a[2]) + (depth(b[2]) - depth(a[2])) * t
        s = LENGTH / z
        x, y = to_screen(X, Y, s)
        out.append((x, y, t, s))
    return out


def festoon(a, b, hooks, sag):
    """A string looped between `hooks` evenly spaced hooks from a to b."""
    pts = []
    for i in range(hooks):
        t0, t1 = i / hooks, (i + 1) / hooks
        p = tuple(a[j] + (b[j] - a[j]) * t0 if j < 2 else None for j in range(3))
        q = tuple(a[j] + (b[j] - a[j]) * t1 if j < 2 else None for j in range(3))
        z0 = depth(a[2]) + (depth(b[2]) - depth(a[2])) * t0
        z1 = depth(a[2]) + (depth(b[2]) - depth(a[2])) * t1
        pts += catenary((p[0], p[1], LENGTH / z0), (q[0], q[1], LENGTH / z1), sag)
    return pts


def strings(art):
    """The bulb strings: [(points, bulb spacing in px)]."""
    out = []
    # along the tops of the side walls, looped from hook to hook
    for side in (-1, 1):
        out.append((festoon((side * 19.6, 12.6, 3.2), (side * 19.6, 12.6, 1.02), 5, 1.6), 4.4))
    # across the top of the back wall, under the date
    out.append((catenary((-19.6, 5.0, 1.03), (19.6, 5.0, 1.03), 2.8), 4.6))
    if art:
        out.append((catenary((-19.6, 12.6, 1.5), (19.6, 12.6, 1.5), 6.0), 6.0))
        out.append((catenary((-19.6, 12.6, 2.3), (19.6, 12.6, 2.3), 5.2), 8.4))
    return out


def bulbs(im, art):
    """Strings of bulbs, steady: a thin dark wire and warm bulbs, each with a faint glow."""
    spots = []
    for pts, gap in strings(art):
        seen = set()
        for x, y, t, s in pts:
            q = (int(math.floor(x)), int(math.floor(y)))
            if q not in seen:
                seen.add(q)
                put(im, q[0], q[1], '#24141A', 0.55)
        # bulbs every `gap` pixels along the string
        run, last = 0.0, None
        for x, y, t, s in pts:
            if last is not None:
                run += math.hypot(x - last[0], y - last[1])
            last = (x, y)
            if run >= gap:
                run = 0.0
                spots.append((x, y + 0.6, s))
    for x, y, s in spots:
        add_glow(im, x, y, 1.6 + 0.9 * s, '#FFB060', 0.28)
    for x, y, s in spots:
        q = (int(math.floor(x)), int(math.floor(y)))
        put(im, q[0], q[1], '#FFE6A8')
        if s > 1.9:
            put(im, q[0], q[1] + 1, '#F8B45C', 0.8)
    return spots


# ---- the fan

def fan(im, art, b):
    """A three-bladed ceiling fan seen from below at a slant, turning slowly: a quarter of a blade's spacing (22.5
    degrees) each time it changes, once a beat, so one turn a loop. Each blade is a paddle, found by tracing every
    pixel back onto the blades' plane, its edge mixed by how much of the pixel it covers."""
    if art:
        X, z, hang, r = 0.0, 32.0, 9.2, 4.6
    else:
        X, z, hang, r = -10.2, 27.0, 8.2, 2.9
    s = LENGTH / z
    top = to_screen(X, ABOVE, s)
    hub = to_screen(X, hang, s)
    clip = (lambda x, y: x <= 9) if not art else (lambda x, y: True)
    rod = col('#4A2E26')
    for y in range(max(0, int(top[1])), int(hub[1])):
        if clip(int(hub[0]), y):
            put(im, int(math.floor(hub[0])), y, rod)
    if art:
        add_glow(im, hub[0], hub[1] + 1.2, 6.0, '#FFB868', 0.3)
    ang = math.radians(22.5 * (own_pose(b, 0) // 2))
    axes = [ang + i * 2 * math.pi / 3 for i in range(3)]
    if art:     # dark paddles against the lit boards
        top_c, under_c = ramp('la_dance_plank', 1.4), ramp('la_dance_plank', 0.6)
    else:       # paddles catching the light against the dark ceiling
        top_c, under_c = ramp('la_dance_plank', 5.6), ramp('la_dance_plank', 3.0)
    x0, x1 = int(hub[0] - r * s * 1.3) - 1, int(hub[0] + r * s * 1.3) + 2
    y0, y1 = int(hub[1] - 3), int(hub[1] + 4)
    for y in range(max(0, y0), y1):
        for x in range(max(0, x0), min(N, x1)):
            if not clip(x, y):
                continue
            cover = 0.0
            for sy in range(4):
                for sx in range(4):
                    u, v = x + (sx + 0.5) / 4, y + (sy + 0.5) / 4
                    ss = (VPY - v) / hang
                    if ss <= 0:
                        continue
                    dx, dz = (u - VPX) / ss - X, LENGTH / ss - z
                    rr = math.hypot(dx, dz)
                    if not 0.18 * r < rr < r:
                        continue
                    a = math.atan2(dz, dx)
                    for ax in axes:
                        d = abs((a - ax + math.pi) % (2 * math.pi) - math.pi)
                        if d * rr < 0.55 + 0.25 * rr / r:
                            cover += 1 / 16
                            break
            if cover > 0.05:
                # the lit underside toward the lamps below, the far half a little darker
                c = top_c if y >= hub[1] - 0.5 else under_c
                put(im, x, y, c, min(1.0, cover * 1.25))
    hx, hy = int(math.floor(hub[0])), int(math.floor(hub[1]))
    for dx in (-1, 0, 1):
        if clip(hx + dx, hy):
            put(im, hx + dx, hy, '#3A2420')
    if art:
        put(im, hx, hy + 1, '#FFE6B0')
        put(im, hx - 1, hy + 1, '#F8C47A', 0.7)
    elif clip(hx, hy + 1):
        put(im, hx, hy + 1, '#F0B868')


# ---- people

SKIN = ['#E8B890', '#A86C48', '#D49A74', '#7A4C34', '#F0C8A4', '#C08660']
HAIR = {'dark': '#2A1A18', 'brown': '#5A3424', 'grey': '#9A8C84', 'blond': '#C8A060', 'black': '#141016',
        'auburn': '#7A3A24'}
# muted clothes: denim, rust, cream, sage, plum, mustard, slate, and jeans
DENIM, RUST, CREAM, SAGE, PLUM, MUSTARD, SLATE = '#4A6896', '#A0503A', '#DCC8A4', '#7A9070', '#7A4A6E', '#B08C3C', '#5A6478'
JEANS, KHAKI, BROWN = '#2C3858', '#8A7A5A', '#4A3430'
HAT_STRAW, HAT_DARK = '#C8A868', '#3A2A24'

# A person: (hair or hat, hat?, skin, top, bottom, kind) where kind is 'trousers' or 'dress'.
# Four couples' looks, each a leader and a follower; the ring's eight couples wear them twice round.
LOOKS = [
    (('dark', HAT_STRAW, SKIN[1], DENIM, JEANS, 'trousers'), ('black', None, SKIN[1], RUST, RUST, 'dress')),
    (('brown', None, SKIN[0], CREAM, BROWN, 'trousers'), ('blond', None, SKIN[4], SAGE, JEANS, 'trousers')),
    (('grey', None, SKIN[2], PLUM, JEANS, 'trousers'), ('auburn', None, SKIN[5], CREAM, DENIM, 'dress')),
    (('black', HAT_DARK, SKIN[3], SLATE, KHAKI, 'trousers'), ('brown', None, SKIN[2], MUSTARD, MUSTARD, 'dress')),
]


def tone(c, f):
    """A colour darkened (f < 0) or lightened (f > 0)."""
    return mix(c, '#140A10', -f) if f < 0 else mix(c, '#FFF0D8', f)


def figure_rows(size, kind, facing, step):
    """A standing person's character rows, two pixels wide in every row, feet on the last row.
    size: 'S' 7 rows, 'M' 8, 'L' 10. facing: 'R', 'L', 'D' (toward us), 'U' (away). step: 0 or 1, the feet.
    H the crown (hair or a hat), h hair, s skin, T top, t top in shade, B bottom (trousers or skirt), b its shade,
    l bare legs, o shoes."""
    head = {'R': 'hs', 'L': 'sh', 'D': 'ss', 'U': 'hh'}[facing]
    top = 'tT' if facing in 'RD' else 'Tt'
    if kind == 'dress':
        body = {'S': [top, 'TT', 'BB', 'bB', 'l.' if step else '.l'],
                'M': [top, 'TT', 'BB', 'bB', 'BB', 'l.' if step else '.l'],
                'L': [top, 'TT', 'TT', 'BB', 'bB', 'BB', 'll', 'o.' if step else '.o']}[size]
    else:
        body = {'S': [top, 'TT', 'BB', 'bB', 'B.' if step else '.B'],
                'M': [top, 'TT', 'tT', 'BB', 'bB', 'B.' if step else '.B'],
                'L': [top, 'TT', 'TT', 'tT', 'BB', 'bB', 'BB', 'o.' if step else '.o']}[size]
    hair = 'HH'
    rows = [hair, head] + body
    if size == 'L':
        rows = [hair, head if facing != 'U' else 'hh', head] + body
    return rows


def legend(person, lit):
    hair, hat, skin, top, bottom, kind = person
    h = hat or HAIR[hair]
    L = {'H': h, 'h': HAIR[hair], 's': skin, 'T': top, 't': tone(top, -0.22), 'B': bottom, 'b': tone(bottom, -0.2),
         'l': skin, 'o': '#2A1A18'}
    return {k: lit_colour(v, lit) for k, v in L.items()}


def lit_colour(c, lit):
    """A colour in the lamplight: warmed toward amber by how lit it stands, a little shaded when not."""
    c = col(c) if isinstance(c, str) else c
    warm = c * np.array([1.06, 0.95, 0.78]) + np.array([14, 6, -4])
    out = c * 0.78 + (warm - c * 0.78) * min(1.0, 0.35 + 0.65 * lit)
    return np.clip(out, 0, 255)


def size_at(s):
    return 'S' if s < 1.4 else ('M' if s < 1.9 else 'L')


def draw_rows(im, rows, x0, foot, leg):
    h = len(rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in leg:
                put(im, x0 + i, foot - h + 1 + j, leg[ch])


def shadow_under(im, x0, x1, foot, a=0.35):
    for x in range(x0, x1 + 1):
        put(im, x, foot + 1, '#2A1208', a * (0.6 if x in (x0, x1) else 1.0))


def reflect(im, rows, x0, foot, leg, rows_shown=3, a=0.22):
    """The polished floor's faint mirror of a figure's lower rows."""
    h = len(rows)
    for j in range(rows_shown):
        row = rows[h - 1 - j]
        for i, ch in enumerate(row):
            if ch in leg:
                put(im, x0 + i, foot + 2 + j, leg[ch], a * (1 - j / (rows_shown + 1)))


# ---- the ring of couples

RING_Z, RING_RZ, RING_RX = 40.0, 12.5, 11.0
SLOTS = 8
TRAVEL = 0.5                    # the share of the ring the dance moves in a loop
TURN_START = [28, 30, 10, 18]   # the pose at which each look's couples begin their turn (looks 0 and 1 span the join)
TURN_LEN = 6


def lane(phi):
    """The ring's floor point at angle phi (anticlockwise from above, 0 at the right): (X, z)."""
    return RING_RX * math.cos(phi), RING_Z + RING_RZ * math.sin(phi)


def _arc():
    phis = np.linspace(-math.pi, math.pi, 4001)
    pts = np.array([lane(p) for p in phis])
    steps = np.hypot(np.diff(pts[:, 0]), np.diff(pts[:, 1]))
    s = np.concatenate([[0.0], np.cumsum(steps)])
    return s / s[-1], phis


_S, _PHI = _arc()


def angle_at(u):
    """The ring's angle a share u of the way round from its left end (pi), anticlockwise."""
    return float(np.interp(u % 1.0, _S, _PHI))


def slot_phi(i, b):
    """Slot i's angle at pose b: slot 0 is at the left end at pose 0, and the ring moves TRAVEL a loop."""
    return angle_at(i / SLOTS + TRAVEL * b / POSES)


def turn_at(look, b):
    """How far round a couple's turn is at pose b, 0..1 (one turn a loop, at its look's moment)."""
    d = (b - TURN_START[look]) % POSES
    if d >= TURN_LEN:
        return 0.0
    return (d + 1) / TURN_LEN if d < TURN_LEN - 1 else 0.0


def couple_layout(X, z, axis, turn):
    """The two partners' places: the couple's axis (leader to follower) turned by `turn` of a circle, clockwise seen
    from above. Returns [(dx, dz-order, facing)] for the leader and the follower, the farther first."""
    a = axis - 2 * math.pi * turn
    ax, az = math.cos(a), math.sin(a)
    out = []
    for role, sgn in (('lead', -1), ('follow', 1)):
        # the leader faces along the axis toward the follower; she faces back toward him
        fx, fz = -sgn * ax, -sgn * az
        if abs(fx) >= 0.45:
            facing = 'R' if fx > 0 else 'L'
        else:
            facing = 'U' if fz > 0 else 'D'
        out.append((role, sgn * ax, sgn * az, facing))
    return out


def tangent(phi):
    """The direction of travel at phi, anticlockwise from above, as an angle in the floor (X right, z away)."""
    return math.atan2(RING_RZ * math.cos(phi), -RING_RX * math.sin(phi))


def draw_couple(im, look, X, z, axis, turn, step, art, front=None):
    s = LENGTH / z
    x, y = to_screen(X, -BELOW, s)
    size = size_at(s)
    lit = min(1.0, light_at(X, -BELOW + 4, s))
    parts = couple_layout(X, z, axis, turn)
    foot = int(math.floor(y))
    cx = x
    items = []
    for role, ox, oz, facing in parts:
        person = LOOKS[look][0 if role == 'lead' else 1]
        # side by side: a one-pixel gap between them, their joined hands in it; turned along the line of sight: one
        # stands a pixel to the side of the other, so both show
        side = math.copysign(1, ox if abs(ox) > 1e-6 else (1 if role == 'follow' else -1))
        left = int(math.floor(cx - 2.0))
        if abs(ox) > 0.55:
            x0 = left if side < 0 else left + 3
        else:
            x0 = left + 1 if side < 0 else left + 2
        pf = foot - (1 if oz > 0.6 else 0)
        rows = figure_rows(size, person[5], facing, (step + (role == 'lead')) % 2)
        if role == 'follow' and size != 'S':
            rows = rows[1:]            # she stands a row shorter
        items.append((oz, x0, pf, rows, legend(person, lit), role, ox))
    xs = [it[1] for it in items]
    shadow_under(im, min(xs) - 1, max(xs) + 2, foot)
    for oz, x0, pf, rows, leg, role, ox in sorted(items, key=lambda it: -it[0]):
        reflect(im, rows, x0, pf, leg)
    for oz, x0, pf, rows, leg, role, ox in sorted(items, key=lambda it: -it[0]):
        draw_rows(im, rows, x0, pf, leg)
    # their joined hands between them, at shoulder height, when they stand apart
    (o1, x1, f1, r1, l1, ro1, ox1), (o2, x2, f2, r2, l2, ro2, ox2) = items
    if abs(x1 - x2) >= 3:
        hx = min(x1, x2) + 2
        lead = items[0] if items[0][5] == 'lead' else items[1]
        put(im, hx, foot - len(lead[3]) + 3, lead[4]['T'])


# ---- the couple at the table: seated, rising, walking to the ring; and the couple that leaves to sit there

TABLE_L = (-17.6, 48.5)        # the left table: X, z
JOIN = dict(rise=(0, 2), walk=(2, 5))       # poses: standing up, walking out to the gap
LEAVE = dict(walk=(25, 30), sit=(30, 32))   # poses: walking from the ring to the table, sitting down


def seat_spots():
    """The two chairs at the left table, either side of it: (X, z) and which way the sitter faces."""
    X, z = TABLE_L
    return [((X - 2.9, z + 0.2), 'R'), ((X + 2.9, z + 0.4), 'L')]


SEATED = {
    'S': ['HH', 'hs', 'tT', 'TT', 'BBB', '..B'],
    'M': ['HH', 'hs', 'tT', 'TT', 'TT', 'BBB', '..B'],
}


def draw_seated(im, person, X, z, facing, nod, art):
    s = LENGTH / z
    x, y = to_screen(X, -BELOW, s)
    size = 'S' if s < 1.4 else 'M'
    rows = SEATED[size]
    if facing == 'L':
        rows = [r[::-1] for r in rows]
    lit = min(1.0, light_at(X, -BELOW + 4, s))
    leg = legend(person, lit)
    foot = int(math.floor(y))
    x0 = int(math.floor(x)) - (0 if facing == 'R' else 1)
    h = len(rows)
    # the chair: a dark back beside the sitter and its seat
    chair = lit_colour('#4A2A1E', lit)
    bx = x0 - 1 if facing == 'R' else x0 + 2
    for j in range(3, h):
        put(im, bx, foot - h + 1 + j, chair)
    for j, row in enumerate(rows):
        yy = foot - h + 1 + j + (1 if nod and j < 2 else 0)
        for i, ch in enumerate(row):
            if ch in leg:
                put(im, x0 + i, yy, leg[ch])


def draw_table(im, X, z, art):
    s = LENGTH / z
    x, y = to_screen(X, -BELOW, s)
    lit = min(1.0, light_at(X, -BELOW + 4, s))
    foot = int(math.floor(y))
    w = 4
    x0 = int(round(x - w / 2))
    top_y = foot - 3 if s < 1.4 else foot - 4
    for i in range(w):
        put(im, x0 + i, top_y, lit_colour('#C88A50', lit))
        put(im, x0 + i, top_y + 1, lit_colour('#5A3220', lit))
    for j in range(top_y + 2, foot + 1):
        put(im, x0 + w // 2, j, lit_colour('#3A2018', lit))
    shadow_under(im, x0, x0 + w - 1, foot, 0.3)
    return x0, top_y


# ---- the band on the stage

BAND_S = 1.08
BAND_FOOT = 38
BAND_X = {'guitar': 22, 'accordion': 28, 'fiddle': 34, 'triangle': 40}     # each sprite's left column
# H hair or hat, s skin, T top, t its shade, B trousers or skirt, o shoes; instruments: k the accordion's keys,
# r R its bellows' pleats, e its end board, f the fiddle, w the bow, g the guitar's body, n its neck, m a hand,
# i the triangle
BAND = {
    'accordion': [['..HH..', '..ss..', '.krRe.', '.kRre.', '..BB..', '..BB..', '..oo..'],
                  ['..HH..', '..ss..', '.krRre', '.kRrRe', '..BB..', '..BB..', '..oo..'],
                  ['..HH..', '..ss..', 'krRrRe', 'kRrRre', '..BB..', '..BB..', '..oo..']],
    'fiddle': [['..HH..', '..ssf.', '.mTff.', '..TTw.', '..BB.w', '..BB..', '..oo..'],
               ['..HH..', '..ssf.', '..Tff.', '.mTT..', 'w.BB..', '..BB..', '..oo..']],
    'guitar': [['.HH...', '.sH...', 'nTT...', '.ngg..', '.gggm.', '.BB...', '.oo...'],
               ['.HH...', '.sH...', 'nTT...', '.nggm.', '.ggg..', '.BB...', '.oo...']],
    'triangle': [['..HH.i', '..Hsii', '..TTm.', '..TT..', '..BB..', '..BB..', '..l...'],
                 ['..HH.i', '..Hsmi', '..TT..', '..TT..', '..BB..', '..BB..', '...l..']],
}
BAND_LOOK = {
    'accordion': dict(H=HAT_STRAW, s=SKIN[0], T=DENIM, B=JEANS),
    'fiddle': dict(H=HAIR['dark'], s=SKIN[3], T=SLATE, B=JEANS),
    'guitar': dict(H=HAIR['brown'], s=SKIN[2], T=CREAM, B=BROWN),
    'triangle': dict(H=HAIR['dark'], s=SKIN[4], T=RUST, B=DENIM),
}
INSTR = {'k': '#EEE2C8', 'r': '#A82C34', 'R': '#5A1420', 'e': '#2A1612', 'f': '#C86A2C', 'w': '#F0E2C0',
         'g': '#D08A3C', 'n': '#9A6A40', 'i': '#D8D8E0', 'o': '#1E1214'}


def band_pose(name, b):
    b = own_pose(b, 1) // 2                            # the band changes on the beat's second change
    if name == 'accordion':
        return BAND[name][(0, 1, 2, 1)[b % 4]]          # the bellows open and close
    return BAND[name][b % 2]                           # bow, strum and tap on each step


def draw_band(im, b):
    lit = 1.1
    for name, x0 in BAND_X.items():
        look = BAND_LOOK[name]
        leg = {'H': look['H'], 's': look['s'], 'm': look['s'], 'l': look['s'], 'T': look['T'],
               't': tone(look['T'], -0.2), 'B': look['B']}
        leg.update(INSTR)
        leg = {k: lit_colour(v, lit) for k, v in leg.items()}
        rows = band_pose(name, b)
        draw_rows(im, rows, x0, BAND_FOOT, leg)


# ---- a frame

_STATIC = {}


def static(art):
    if art not in _STATIC:
        im = room(art)
        sconces(im)
        # the stage light: a warm pool on the band and the boards
        add_glow(im, 32.0, 37.5, 13.0, '#FFB060', 0.35)
        bulbs(im, art)
        _STATIC[art] = im
    return _STATIC[art].copy()


RIGHT_TABLE = (17.6, 48.5)
# the two at the right table, not in the ring, in their own clothes, nodding along by turns
RIGHT_SITTERS = [(('brown', None, SKIN[5], SAGE, KHAKI, 'trousers'), (RIGHT_TABLE[0] - 2.9, RIGHT_TABLE[1] + 0.4), 'R', 0),
                 (('blond', None, SKIN[3], DENIM, JEANS, 'trousers'), (RIGHT_TABLE[0] + 2.9, RIGHT_TABLE[1] + 0.2), 'L', 1)]


def ring_people(b):
    """Every couple on the floor at pose b: [(z, kind, args)]."""
    out = []
    for i in range(SLOTS):
        look = i % 4
        own = own_pose(b, 1 - i % 2)
        phi = slot_phi(i, own)
        X, z = lane(phi)
        axis = tangent(phi)
        if i == 0 and b < JOIN['walk'][1]:
            continue                                   # the gap the table's couple is coming to fill
        if i == 4 and b >= LEAVE['walk'][0]:
            continue                                   # this couple has left the ring for the table
        out.append((z, 'couple', (look, X, z, axis, turn_at(look, own), (own // 2) % 2)))
    return out


def table_couple(b):
    """The couple at the left table: seated, standing, walking out (joining), or walking in and sitting (leaving)."""
    lead, follow = LOOKS[0]
    (pa, fa), (pb, fb) = seat_spots()
    if b == 0 or b >= LEAVE['sit'][0] + 1:
        return [(pa[1], 'seated', (lead, pa[0], pa[1], fa, False)), (pb[1], 'seated', (follow, pb[0], pb[1], fb, False))]
    mid = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2 - 1.5)
    if b < JOIN['walk'][1]:
        X0, z0 = mid
        X1, z1 = lane(slot_phi(0, own_pose(JOIN['walk'][1], 1)))
        t = (b - 1) / (JOIN['walk'][1] - 1)
    elif b >= LEAVE['walk'][0]:
        X0, z0 = lane(slot_phi(4, own_pose(LEAVE['walk'][0] - 1, 1)))
        X1, z1 = mid
        t = min(1.0, (b - LEAVE['walk'][0] + 1) / (LEAVE['sit'][0] - LEAVE['walk'][0] + 1))
    else:
        return []
    X, z = X0 + (X1 - X0) * t, z0 + (z1 - z0) * t
    heading = math.atan2(z1 - z0, X1 - X0)
    return [(z, 'walk', (0, X, z, heading, b % 2))]


def draw_walkers(im, look, X, z, heading, step, art):
    """A couple walking hand in hand, side by side, both facing the way they go."""
    s = LENGTH / z
    x, y = to_screen(X, -BELOW, s)
    size = size_at(s)
    lit = min(1.0, light_at(X, -BELOW + 4, s))
    hx = math.cos(heading)
    facing = 'R' if hx > 0.4 else ('L' if hx < -0.4 else ('U' if math.sin(heading) > 0 else 'D'))
    foot = int(math.floor(y))
    xs = []
    for k, (role, dx) in enumerate((('lead', -1.5), ('follow', 1.5))):
        person = LOOKS[look][0 if role == 'lead' else 1]
        rows = figure_rows(size, person[5], facing, (step + k) % 2)
        if role == 'follow' and size != 'S':
            rows = rows[1:]
        x0 = int(math.floor(x + dx - 1 + 0.5))
        xs.append((x0, rows, legend(person, lit)))
    shadow_under(im, xs[0][0] - 1, xs[1][0] + 2, foot)
    for x0, rows, leg in xs:
        reflect(im, rows, x0, foot, leg)
        draw_rows(im, rows, x0, foot, leg)
    put(im, xs[0][0] + 2, foot - len(xs[0][1]) + 4, xs[0][2]['s'])


def frame_at(b, art):
    im = static(art)
    fan(im, art, b)
    draw_band(im, b)
    items = ring_people(b) + table_couple(b)
    for person, (X, z), facing, phase in RIGHT_SITTERS:
        items.append((z, 'seated', (person, X, z, facing, (b // 2 + phase) % 2 == 1)))
    items.append((TABLE_L[1] - 0.01, 'table', TABLE_L))
    items.append((RIGHT_TABLE[1] - 0.01, 'table', RIGHT_TABLE))
    for z, kind, args in sorted(items, key=lambda it: -it[0]):
        if kind == 'couple':
            draw_couple(im, *args, art)
        elif kind == 'seated':
            draw_seated(im, *args, art)
        elif kind == 'walk':
            draw_walkers(im, *args, art)
        else:
            draw_table(im, args[0], args[1], art)
    return np.clip(im, 0, 255)


_CACHE = {}


def film(art):
    """The 32 poses, painted once each, laid out over 48 frames by the beat."""
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            b = beat(k)
            if b not in poses:
                poses[b] = frame_at(b, art).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'dancers')


# ---- review without building

def look_static():
    from PIL import Image
    d = os.path.join(pk.DESIGNS, SLUG)
    os.makedirs(d, exist_ok=True)
    out = Image.new('RGB', (2 * 520, 520), (30, 30, 30))
    for i, art in enumerate((False, True)):
        im = np.clip(room(art), 0, 255).round().astype('uint8')
        out.paste(Image.fromarray(im).resize((512, 512), 0), (i * 520, 0))
    out.save(os.path.join(d, 'look-room.png'))


def look(keys=(0, 4, 8, 12, 16, 20, 26, 30), tag=''):
    """A quick review without building: poses (not frames) of both versions at 8x, and at 1x and 2x."""
    from PIL import Image
    d = os.path.join(pk.DESIGNS, SLUG)
    os.makedirs(d, exist_ok=True)
    for art in (False, True):
        name = 'art' if art else 'face'
        fr = [frame_at(b, art).round().astype('uint8') for b in keys]
        im = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        for i, f in enumerate(fr):
            im.paste(Image.fromarray(f).resize((512, 512), 0), (i % 4 * 516, i // 4 * 516))
        im.save(os.path.join(d, f'look-{name}{tag}.png'))
        im = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, f in enumerate(fr):
            f = Image.fromarray(f)
            im.paste(f, (8 + i * 136, 8))
            im.paste(f.resize((128, 128), 0), (8 + i * 136, 80))
        im.save(os.path.join(d, f'look-panel-{name}{tag}.png'))


if __name__ == '__main__':
    if '--room' in sys.argv:
        look_static()
        sys.exit(0)
    if '--look' in sys.argv:
        look()
        sys.exit(0)
    ceiling_col = static(False)
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'ceiling': [(y, hexc(ceiling_col[y, 32])) for y in range(0, 28, 2)]})
    pk.finish(problems, code)
