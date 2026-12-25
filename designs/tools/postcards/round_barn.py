"""round-barn: inside a big round barn in Fulton County a farmer sweeps the floor, looks for a corner to sweep into and arrives back at the hen where the sweeping began; for the Indiana series, 15 May 2028, on a 64x64 LED panel.

The picture. A round room from inside, seen a little from above: an oval floor of planks, a ring of posts with brackets, on them a beam that bends with the ring, behind them upright boards that stand closer together toward the sides, hay on the loft left and right. Three broad soft stripes of sun fall from the cupola, which lies above the picture, and lie wide on the floor. A farmer in denim dungarees with a long dark plait and a broom with a dark red handle, a small golden heap before the bristles, and in front, a little off the middle, a white hen, the brightest thing in the room.

The story (48 frames at 200 ms on a three-frame beat). The farmer starts beside the hen and sweeps to the left along the wall, gets smaller round the back, where the loose dust goes into the heap, and stops there: a look to the left, then one to the right with a scratch of the head, the hand coming from behind and above. There is no corner. On down the right side, larger again, the heap growing, until broom and dust arrive at the hen's feet. The hen looks at the heap and scratches, one stroke with one foot, turns round, one with the other, then takes a step back and looks at the result. The dust flies out and comes down along the wall all the way round.

How the loop closes. The hen has put every patch of dust back where it lay in the first frame, so there is a floor to sweep again. While she still looks, the farmer sets off with the broom upright, walks round behind her, always with floor between boots and comb, to the place where the sweeping began, and starts.

The face. The light text pair stands on the dark boards above the beam, where the stripes of sun are faint; nothing moves behind the clock. The art version raises the beam from 2.1 to 2.4 m, makes the sun on the boards stronger and shows the ribs of the roof with an upper ring that bends the other way, as rings above the eye do. The ribs run toward a hub that lies above the picture and is never shown.

Facts, each from a page or a form that was read. National Park Service, National Register form "Round and Polygonal Barns of Indiana": 219 such barns counted, built from 1874 to 1936, 152 of them true circles; many have a silo in the middle, others a drive through it and an open middle; the posts at the feed alley carry a ring beam laminated from thin boards, the hay lies on the loft above it; cupolas with windows for light and air were common; vertical boards were usual; builders in Fulton County put up the first in 1910 and at least 23 more. Fulton County Historical Society: once 17 round barns by its count, about 8 left; the count of 1971 found more there than in any other county of the state. Register texts for barns in the county give diameters of about 19 and 22 m. A preprint on how hens forage: four strokes in a fixed order, one side, the other side twice, the first side, then a step back and a look.

Sizes. The eye is 3.7 m above the floor. In front one metre is about 12 px, at the back about 7.3 px, so a farmer of 1.65 m would have 20 rows in front and 12 at the back; drawn are 20, 17 and 14, because at 12 the face cannot be read. The posts are 2.1 m high, on the art version 2.4 m. The hen has 10 rows for about 0.4 m and is twice life size, or nobody would see who scratches; the heap is too large in the same way.

Where it departs from them. The ring is 6.6 m across, about a third of a real barn, so that the bend can be seen and the farmer gets round in ten seconds. The posts in front are left out: they would stand before the story like a fence. Stalls, windows and doors are left out. The hen makes two strokes of the four, one with each foot. No barn is copied. The sun stands still while the farmer goes round.

Set here: `spot` and `rim`, which place a point and a level ring in the round room by one lens; `bend`, which finds the elbow between two equal bones and stops the build when a hand is out of reach.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'round-barn'
FRAMES, SPEED = 48, 200
META = {"title": "No Corners", "category": "creative",
        "description": "Inside a big round barn in Fulton County, Indiana, the sun falls in stripes onto the floor. A farmer in dungarees sweeps along the wall and looks for a corner to sweep into. She goes all the way round, stops at the back, looks left, looks right and scratches her head. Then she arrives with broom and dust at the white hen where the sweeping began, and the hen knows exactly what a heap of dust is for. "
                       "#indiana #barn #farm #chicken #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'in_barnstripe': pk.make_ramp(['#181210', '#38281E', '#684A30', '#A87C46', '#E6BC74', '#FFF4CC']),
    'in_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'in_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'in_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'in_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'in_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'in_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'in_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'in_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('in_barnstripe',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # poses a loop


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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the room, in metres before an eye 3.7 m above the floor: a ring of posts of radius RING round a middle MID metres away, the boards behind it at WALL
EYE, LENS, MID, HORIZON = 3.7, 100.0, 10.96, 17.0
RING, WALL = 3.3, 4.7
POSTS = [15 + 30 * k for k in range(-4, 4)]


def spot(angle, radius, high=0.0):
    """Column and row of a point `high` metres over the floor, `angle` degrees round from the back (right is plus)."""
    a = np.radians(angle)
    z = MID + radius * np.cos(a)
    return 31.5 + LENS * radius * np.sin(a) / z, HORIZON + LENS * (EYE - high) / z


def rim(radius, high=0.0, near=False):
    """The row of a level ring at every column: its far half, or its near one; not a number where the ring does not reach."""
    a = np.radians(np.arange(0, 180.01, .1))
    z = MID + radius * np.cos(a)
    x, y = LENS * radius * np.sin(a) / z, HORIZON + LENS * (EYE - high) / z
    k = int(np.argmax(x))
    u = np.abs(XX - 31.5)
    out = np.interp(u, x[k:][::-1], y[k:][::-1]) if near else np.interp(u, x[:k + 1], y[:k + 1])
    return np.where(u > x[k], np.nan, out)


FAR, NEAR, FOOT = rim(RING), rim(RING, near=True), rim(WALL)
with np.errstate(invalid='ignore'):
    FLOOR = (YY >= np.round(FAR)) & (YY <= np.round(NEAR))
#       the sun's stripes: column at row 0, half width, how strong; in the air they lean to the right, on the floor they run on toward us
SUN = ((-19.0, 5.0, 1.0), (7.0, 6.0, 1.0), (36.0, 4.6, 1.0))
LEAN, RUN = .42, .62


def stripe(c, half, soft, x):
    return np.clip((half + soft - np.abs(x - c)) / (2 * soft), 0, 1)


def light():
    """How much sun each pixel gets, in the air and on the floor, 0 to 1."""
    air, ground = np.zeros((N, N)), np.zeros((N, N))
    for x0, half, much in SUN:
        air = np.maximum(air, much * stripe(x0 + LEAN * YY, half, 1.4, XX))
        ground = np.maximum(ground, much * stripe(x0 + LEAN * 44 + RUN * (YY - 44), half * (.75 + .06 * (YY - 44)), 1.6, XX))
    return air, ground


AIR, GROUND = light()
HUB = (31.5, -30.0)
#       the boards' step by row; the sun in the air by row; height of the beam over the floor in metres
BOARDS = {False: ((0, 12, 25, 31, 41), (1.0, 1.5, 2.1, 2.7, 3.2)), True: ((0, 12, 25, 31, 41), (1.6, 2.0, 2.4, 2.8, 3.2))}
RAYS = {False: ((0, 22, 30, 44), (.8, 1.0, 2.2, 2.6)), True: ((0, 14, 30, 44), (3.0, 2.6, 2.4, 2.6))}
RAIL = {False: 2.1, True: 2.4}


def rafters(T, art):
    """The lower ends of the roof's ribs: they run up out of the picture toward a hub far above it, and stand between the posts, never on one."""
    k = .45 if not art else 1.2
    for a in range(-90, 91, 15):
        if a % 30 != 0:
            continue
        x, y = spot(a, WALL, 2.6)
        t = (YY - y) / (HUB[1] - y)
        on = (t >= 0) & (np.abs(XX - (x + (HUB[0] - x) * t)) < .9)
        T.lift(on, k)
    if art:
        ring = np.round(rim(WALL, 5.3))
        for j, s in ((0, 4.6), (1, 3.6), (2, 1.4)):
            T.put(YY == ring + j, 'in_barnstripe', s + 1.2 * AIR)


def room(T, art):
    """Boards, rafters, the ring of beams on its posts and the floor. Nothing in here moves."""
    side = np.abs(XX - 31.5) / 32
    T.put(YY >= 0, 'in_barnstripe', np.interp(YY, *BOARDS[art]) - .7 * side ** 2)
    # the boards stand upright and follow the round: narrower toward the sides
    turn = np.degrees(np.arcsin(np.clip((XX - 31.5) / 52, -1, 1)))
    seam = np.floor((turn + 90) / 6.5)
    T.lift((YY < FOOT) & (seam != np.roll(seam, 1, 1)), -.5)
    T.lift((YY < FOOT) & (seam % 3 == 0), .25)
    rafters(T, art)
    # the way round outside the posts, in the shade
    T.put((YY >= np.round(FOOT)) | np.isnan(FOOT) & (YY > 50), 'in_barnstripe', 2.2)
    T.put(YY == np.round(FOOT), 'in_barnstripe', 1.2)
    T.lift(YY < 60, AIR * np.interp(YY, *RAYS[art]))
    # the floor: planks, a sill all round
    T.put(FLOOR, 'in_barnstripe', whole(5.2 + .5 * (vn(XX / 5, YY * 1.7, 1.0, 3) > .55), 2) + 2.8 * GROUND)
    T.lift(FLOOR & np.isin(YY, (46, 49, 53, 58)), -.5)
    T.lift(FLOOR & ((YY == np.round(FAR)) | (YY == np.round(NEAR))), .9)
    T.put(YY == np.round(NEAR) + 1, 'in_barnstripe', 1.0)
    # posts with a bracket to each side, then the beam that lies on them and bends with the ring
    beam = np.round(rim(RING, RAIL[art]))
    for k, s in ((-2, 6.0), (-1, 5.2), (0, 4.6), (1, 4.0), (2, 2.0)):
        T.put(YY == beam + k, 'in_barnstripe', s + 1.6 * AIR)
    for a in POSTS:
        x, y = spot(a, RING)
        x0 = int(np.floor(x))
        for wide, down in ((3, 2), (2, 3), (1, 4), (0, N)):
            T.put((XX >= x0 - wide) & (XX <= x0 + 1 + wide) & (YY > beam + 1) & (YY <= beam + down) & (YY <= round(y)), 'in_barnstripe', np.where(XX <= x0, 5.4, 3.8) + 1.4 * AIR)
    # the hay of the loft lies on the beam at both sides, a few stalks hang over
    for x0, rows in HAY:
        for i, (up, down) in enumerate(rows):
            x = x0 + i
            for j in range(-up, down):
                r = int(beam[0, x]) - 2 + j
                T.dot(x, r, 'in_straw', 3.6 + (.8 if j == -up else 0) - .5 * max(0, j) + 1.2 * AIR[r, x])


#       column, then for each column on: rows above the beam, rows hanging over it
HAY = ((0, ((3, 1), (3, 2), (3, 1), (2, 3), (2, 1), (2, 1), (1, 2), (1, 0))), (55, ((1, 0), (1, 1), (2, 1), (2, 3), (3, 1), (3, 1), (3, 2), (3, 1), (3, 1))))


# ---- the farmer, in profile and facing right, at three sizes. Hair h H, skin s, its shade a, eye e, nose n, mouth m, collar c, shirt y, its shade and far sleeve Y, straps k and bib d, far side D, plait p P with its tie t, boots b B
WHO = {'h': ('in_hair', 2.4), 'H': ('in_hair', 3.4), 's': ('in_skinwheat', 6.0), 'a': ('in_skinwheat', 4.2), 'e': ('in_hair', 0.0), 'n': ('in_skinwheat', 5.6), 'm': ('in_skinwheat', 5.0),
       'c': ('in_cloth_white', 7.0), 'y': ('in_mustard', 5.4), 'Y': ('in_mustard', 3.4), 'd': ('in_denim', 4.0), 'D': ('in_denim', 2.6), 'k': ('in_denim', 5.4), 'p': ('in_hair', 1.2), 'P': ('in_hair', 2.8), 't': ('in_coral', 5.0),
       'b': ('in_hair', 3.4), 'B': ('in_hair', 1.6)}
HEADS = {20: ['...hhhh...', '..hhHHhh..', '..hhhhsss.', '..hhhsses.', '..hhsssssn', '..Phssmms.', '.pP.ssss..'],
         17: ['..hhhh..', '.hhHsss.', '.hhsses.', '.hhssssn', '.Phsmms.', 'pP.sss..'],
         14: ['.hhhh.', '.hHhss', '.hsses', '.Pssss', 'pP.sss']}
#       neck and trunk: the bib is one blue area with a strap over the shoulder;
TRUNK = {20: ['.Pp.aaa..', '.pPykcc..', '.Ppykddd.', '.pPddddd.', '..tddddd.', '...ddddd.', '...ddddd.', '...ddddd.'],
         17: ['Pp.aa..', 'pPycck.', 'Ppyddd.', '.tdddd.', '..dddd.', '..dddd.', '..dddd.'],
         14: ['Pp.a..', 'pPyck.', 'Ppyddd', 't.dddd', '..ddd.', '..ddd.']}
#       the legs: rows from the hips to the boots, the hips' columns (near, far), how wide a leg and how wide a boot, the column between the feet, how far apart the feet are in a step
LEGS = {20: (4, (3, 5), (3, 2), 3, 5, 6), 17: (3, (2, 4), (3, 2), 2, 4, 5), 14: (2, (2, 3), (2, 2), 2, 3, 5)}
#       shoulders (near, far) and the length of each of the two bones; a hand of one pixel comes on top of them
SHOULDER = {20: ((3.1, 9.2), (5.6, 9.4)), 17: ((2.4, 8.0), (4.8, 8.0)), 14: ((2.3, 6.8), (3.8, 6.8))}
BONE = {20: 3.7, 17: 3.1, 14: 2.8}
#       the broom, its handle at half a right angle: where the upper hand holds it, how many rows farther down the lower hand
GRIP = {20: (9, 10, 2), 17: (7, 9, 2), 14: (6, 7, 2)}
WOOD = ('in_paint_red', 3.4)


def bend(s, h, bone, back=True):
    """The elbow between shoulder and hand, on the side of the back."""
    dx, dy = h[0] - s[0], h[1] - s[1]
    d = np.hypot(dx, dy)
    if d > 2 * bone + .01 or d < .5:
        raise ValueError(f'a hand {d:.2f} from its shoulder, the arm is {2 * bone:.2f}')
    k = np.sqrt(max(0, bone ** 2 - d * d / 4)) / d
    return (s[0] + h[0]) / 2 - dy * k * (1 if back else -1), (s[1] + h[1]) / 2 + dx * k * (1 if back else -1)


def arm(T, s, h, bone, tone, under=None, wide=1, back=True):
    """A sleeve from the shoulder over the elbow to the wrist, its underside darker."""
    e = bend(s, h, bone, back)
    on = {(int(np.floor(a[0] + (b[0] - a[0]) * t)) + i, int(np.floor(a[1] + (b[1] - a[1]) * t))) for a, b, w in ((s, e, wide), (e, h, 1)) for t in np.linspace(0, 1, 17) for i in range(w)}
    for x, y in on:
        T.dot(x, y, *tone)
        if under and (x, y + 1) not in on:
            T.dot(x, y + 1, *under)


def binding(size, hold):
    """Where the bristles are bound to the handle: column and row in the figure's own box."""
    row = size - 3
    if hold == 'carry':
        return round(size / 2), row - (2 if size > 14 else 1)
    x, y, _ = GRIP[size]
    return x + (hold == 'push') + row - y, row


def stride(T, size, how, x0):
    """The legs on row 39 and above. 'near' and 'far': a step with that foot ahead; with 'pass' behind it the hind foot is on its way past the other leg, lifted; 'stand': both down."""
    n, hips, wide, boot, mid, step = LEGS[size]
    ahead, passing = how.split()[0], how.endswith('pass')
    for name, hip, w, ink, sole in (('far', hips[1], wide[1], 'D', 'B'), ('near', hips[0], wide[0], 'd', 'b')):
        up = passing and name != ahead
        if how == 'stand':
            foot = mid - boot + 1 if name == 'near' else mid + 1
        elif up:
            foot = mid - boot // 2 - 1
        else:
            foot = mid - boot // 2 + (step // 2 if name == ahead else step // 2 - step)
        for q in range(n - up):
            t = (q + 1) / n if not up else q == n - 2
            x = hip + (min(foot, foot + boot - w) - hip) * t
            for i in range(w):
                T.dot(x0 + int(np.floor(x + .5)) + i, 39 - n + q, *WHO[ink])
        for i in range(boot):
            T.dot(x0 + foot + i, 39 - up, *WHO[sole])


def farmer(size, legs, hold, turn=False, scratch=0, nod=False):
    """Her own sheet, feet on row 39, the middle of her feet on column 25, facing right."""
    T = Tones()
    x0, y0 = 20 + round(5 - size / 4), 40 - size
    lean = int(hold == 'push')                                              # she puts her back into the stroke
    head, trunk, bone = HEADS[size], TRUNK[size], BONE[size]
    near, far = ((x0 + lean + x, y0 + y) for x, y in SHOULDER[size])
    bx, by = binding(size, hold)
    bx, by = x0 + bx, y0 + by
    ux, uy = (bx, y0 + round(.5 * size)) if hold == 'carry' else (x0 + lean + GRIP[size][0], y0 + GRIP[size][1])
    low = GRIP[size][2]

    def skin(x, y):
        for i in range(2):
            T.dot(x + i, y, *WHO['s'])
    if hold != 'carry':                                                     # the far arm, seen only where it comes out before her
        arm(T, far, (ux + low + .5, uy + low + .5), bone, WHO['Y'])
    for j, row in enumerate(trunk):
        T.sprite([row], x0 + (lean if j < len(trunk) // 2 else 0), y0 + len(head) + j, WHO)
    stride(T, size, legs, x0)
    # the broom: one straight handle, from one pixel above the upper hand to the binding; both hands lie on it
    for y in range(uy - (2 if hold == 'carry' else 1), by + 1):
        T.dot(bx if hold == 'carry' else bx - (by - y), y, *WOOD)
    for j in range(size - 1 - binding(size, hold)[1] + (hold != 'carry')):
        w, c = (.5 + .5 * j, 0) if hold == 'carry' else ((1.0 + .85 * j) * size / 20 + .3, round(.4 * j))
        for x in range(int(np.floor(bx + .5 - w)), int(np.ceil(bx + .5 + w))):
            T.dot(x + c, by + j, *(('in_straw', 5.4) if j == 0 else ('in_hair', 4.8 - 1.2 * ((x + c) % 2))))
    if hold != 'carry':
        skin(ux + low, uy + low)
    if turn:                                                                # the plait stays behind her back when only the head turns
        head = [row.replace('p', '.').replace('P', '.') for row in head]
    down = int(scratch > 0)                                                 # she bows her head, down and forward, to the hand that scratches it
    T.sprite(head, x0 + lean + (1 if nod or scratch else -1 if turn else 0), y0 + len(head) - 1 + down, WHO, flip=turn)
    if scratch:                                                             # from behind and above: the hand lies on top of the hair
        top = y0 + down - scratch
        arm(T, (x0 + 1.4, y0 + 5.4), (x0 + 1.9, top + 1.0), bone, WHO['y'], back=False)
        skin(x0 + 2, top)
    else:
        arm(T, near, (ux + .3, uy + .5), bone, WHO['y'], WHO['Y'], 2 if size > 17 else 1)
        if hold == 'carry':                                                 # no shade of the sleeve on the handle
            for y in range(uy + 1, by):
                T.dot(bx, y, *WOOD)
        skin(ux, uy)
    return T


def over(T, S, dx, dy, flip=False, lift=0.0, keep=None):
    """Lay a sheet over the picture: its column 25 on column dx, its row 39 on row dy."""
    ys, xs = np.nonzero(S.step >= 0)
    for y, x in zip(ys, xs):
        T.dot(dx + (25 - x if flip else x - 25), dy + y - 39, S.names[S.name[y, x]], S.step[y, x] + lift)


# ---- what happens, frame by frame. The farmer: column and row of the middle of her feet, size, facing right, legs, hold of the broom, and what her head does.
#      A step is as long as her feet are apart, and the foot that was ahead stays where it is; in the frames of PASSING only the hind foot moves and passes the other leg.
L, R = False, True
PASSING = (5, 8, 11, 23, 38, 41, 44, 47)
WAY = {0: (20, 61, 20, L, 'stand', 'pull', ''), 1: (18, 60, 20, L, 'near', 'push', ''), 3: (16, 56, 17, L, 'far', 'pull', ''), 4: (12, 53, 17, L, 'near', 'push', ''),
       6: (12, 50, 14, R, 'stand', 'pull', ''), 7: (16, 48, 14, R, 'near', 'push', ''), 9: (21, 47, 14, R, 'far', 'pull', ''), 10: (26, 46, 14, R, 'near', 'push', ''),
       12: (28, 46, 14, R, 'stand', 'pull', 'turn'), 15: (28, 46, 14, R, 'stand', 'pull', 'scratch'), 16: (28, 46, 14, R, 'stand', 'pull', 'lift'), 18: (28, 46, 14, R, 'stand', 'pull', 'scratch'),
       19: (31, 46, 14, R, 'near', 'push', ''), 21: (36, 46, 14, R, 'far', 'pull', ''), 22: (41, 47, 14, R, 'near', 'push', ''), 24: (46, 49, 14, R, 'far', 'pull', ''), 25: (54, 54, 17, L, 'near', 'push', ''),
       27: (55, 59, 20, L, 'far', 'push', ''), 28: (54, 61, 20, L, 'stand', 'pull', ''), 30: (55, 62, 20, L, 'stand', 'pull', 'nod'),
       37: (50, 59, 20, L, 'near', 'carry', ''), 39: (45, 54, 17, L, 'far', 'carry', ''), 40: (40, 51, 14, L, 'near', 'carry', ''), 42: (35, 50, 14, L, 'far', 'carry', ''), 43: (30, 51, 14, L, 'near', 'carry', ''),
       45: (24, 52, 17, L, 'far', 'carry', ''), 46: (22, 57, 20, L, 'near', 'carry', '')}
#       the hen: column of her feet, facing right, pose
HERS = {0: (33, L, 'up'), 5: (33, L, 'down'), 7: (33, R, 'up'), 19: (33, R, 'down'), 21: (37, R, 'near'), 22: (38, L, 'down'), 23: (40, L, 'far'), 24: (35, R, 'down'), 25: (34, R, 'up'), 30: (33, L, 'up')}
#       how much has come together: half the width of the heap
HEAP = {0: 0, 1: 2.2, 6: 2.0, 9: 2.2, 21: 2.4, 24: 3.0, 25: 3.4, 27: 3.8, 28: 4.2, 31: 3.0, 33: 2.4, 34: 1.6, 36: 0}
#       the loose dust along the wall: column, row, width; the frame that sweeps it up, the frame in which it has come down again
LOOSE = ((9, 60, 7, 1, 33), (5, 56, 5, 3, 34), (4, 52, 4, 4, 34), (13, 49, 6, 6, 36), (24, 46, 5, 7, 37), (35, 45, 6, 19, 39), (44, 47, 5, 21, 37), (57, 51, 5, 24, 36), (52, 58, 7, 25, 38), (42, 61, 6, 28, 34))


HEN = {'w': ('in_cloth_white', 9.4), 'l': ('in_cloth_white', 6.0), 'r': ('in_paint_red', 5.0), 'e': ('in_hair', 0.0), 'o': ('in_tangerine', 6.0), 'f': ('in_tangerine', 3.6), 'F': ('in_tangerine', 2.4)}
HENS = {'up': ['......rr..', 'w.....wwr.', 'ww....wewo', 'wwl..wwwr.', '.wwwwwwww.', '.wwllwwww.', '..wwwwww..', '...lwwl...', '...f..F...', '...ff.FF..'],
        'down': ['w.........', 'ww....rr..', 'wwl..wwwr.', '.wwwwwwewo', '.wwllwwwwr', '..wwwwww..', '...lwwl...', '...f..F...', '...ff.FF..'],
        'near': ['ww........', 'www.......', '.wwwww.rr.', '.wwllwwwwr', '..wwwwwwewo', '..lwwww..r', '.f..lF....', 'ff...F....', '.....FF...'],
        'far': ['w.........', 'ww........', 'wwwwww....', '.wwllwwrr.', '..wwwwwwwr', '..Fwwwwwewo', 'FF...f...r', '.....f....', '.....ff...']}


def hen(T, p):
    x, right, how = at_pose(HERS, p)
    rows = HENS[how]
    T.lift((YY == 62) & (np.abs(XX - x) <= 3), -1.6)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in HEN:
                T.dot(x + (i - 5 if right else 5 - i), 62 - len(rows) + j, *HEN[ch])


def dust(T, f):
    """The loose dust on the floor and the heap before the broom."""
    for i, (x, y, w, gone, back) in enumerate(LOOSE):
        if gone <= f < back:
            continue
        for k in range(w):
            if k != w // 2 - 1:
                T.dot(x - w // 2 + k, y + (k < w // 2 - 1), 'in_straw', 6.2)


def heap(T, f):
    half = at_pose(HEAP, f)
    if not half:
        return
    x, y, size, right, _, hold, _ = at_pose(WAY, min(f, 29))
    c = x + (1 if right else -1) * (binding(size, hold)[0] + round(5 - size / 4) - 5 + half + 1.6 * size / 20)
    c = min(c, 60.6)
    high = max(2, round(half * 1.05))
    for j in range(high):
        w = half * np.sqrt(1 - (j / (high + .3)) ** 2)
        for i in range(int(np.floor(c - w + .5)), int(np.floor(c + w + .5))):
            u = (i + .5 - c) / max(w, 1)
            T.dot(i, y - j, 'in_cloth_yellow', 4.0 + 2.4 * (j == high - 1) + 1.0 * (u < .1) + .6 * (_hash(i, j, 3) > .7) - 1.4 * (u > .55) - 1.6 * (j == 0))


def motes(T, p, art):
    """A few grains of dust that sink slowly through the sun; each comes and goes softly."""
    for i, (x, y) in enumerate(MOTES):
        if y < 30 and not art:
            continue
        t = (p / BEATS + i * .37) % 1
        a, b = int(round(x + 4 * t)), int(round(y + 9 * t))
        T.lift((XX == a) & (YY == b), round(2 * 1.7 * np.sin(np.pi * t)) / 2)


MOTES = ((4, 8), (35, 4), (13, 20), (41, 18), (18, 30), (47, 33))


def fling(T, p):
    """What the hen's feet throw: behind her first, then, once she has turned round, to the other side; it flies on along the wall."""
    for x, y, n, s in FLING.get(p, ()):
        for q in range(n):
            a, r = 6.28 * _hash(q, 1, x), (.5 + _hash(q, 2, y)) * s
            T.dot(x + r * np.cos(a), y + .6 * r * np.sin(a), 'in_straw', 7.4)


FLING = {21: ((29, 57, 9, 2.6), (25, 55, 5, 2.0)), 22: ((22, 55, 7, 3.0), (14, 55, 6, 2.6), (29, 58, 5, 2.0)), 23: ((9, 52, 6, 2.4), (48, 57, 9, 2.6), (6, 55, 3, 1.6)), 24: ((13, 48, 5, 2.2), (55, 53, 6, 2.6), (50, 57, 4, 2.0)), 25: ((25, 44, 4, 2.0), (43, 46, 4, 2.0)), 26: ((35, 43, 3, 1.6),)}


HEAD_DOES = {'': {}, 'turn': dict(turn=True), 'nod': dict(nod=True), 'scratch': dict(scratch=1), 'lift': dict(scratch=2)}


def scene(f, art):
    """Frame f. The hen, the grains in the sun and what flies keep the beat of three frames; the farmer walks in every frame."""
    p = beat(f)
    T = Tones()
    room(T, art)
    motes(T, p, art)
    dust(T, f)
    fling(T, p)
    x, y, size, right, legs, hold, head = at_pose(WAY, f)
    if f in PASSING:
        legs += ' pass'
    sheet = farmer(size, legs, hold, **HEAD_DOES[head])
    sun = round(2 * GROUND[min(63, y), min(63, x)]) / 2
    if y >= 61:
        hen(T, p)
    T.lift((YY == y + 1) & (np.abs(XX - x) <= size / 5) & FLOOR, -1.6)
    over(T, sheet, x, y, flip=not right, lift=.8 * sun)
    heap(T, f)
    if y < 61:
        hen(T, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'no corners')


if __name__ == '__main__':
    skies = {'barn boards': [(y, pk.shade('in_barnstripe', s)) for y, s in ((0, 1.0), (24, 3.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
