"""flared-bow: an open shed on Harkers Island, North Carolina, where a new wooden boat stands nearly finished; the builder sights along a plank, planes it, and a gull at the paint tin is startled into the paint; in the North Carolina series, for 8 April 2028.

The picture. The inside of the shed is dark. Out of it, from the left edge, rises the bow of a boat in new wood, seen from a little off the bow and from below the rail: a sharp stem, a rail that sweeps up to it in a point, a side that is narrow at the foot and bends outward toward the top like a petal. It rests on timbers and two slanted props. Under the flare stands the builder, about sixty, bald with a grey beard, in an ochre work shirt. The plank rests with its far end on a trestle in the doorway, where a gull stands by an open tin of bottle-green paint. Beyond lie a low marsh and the bright water of the sound.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He sights along the plank, draws back and is not content. He lowers it, takes the small plane from the keg behind him and pushes it along the edge twice. Curls of wood come off. A gust, which also swings the rope in the doorway, carries them out toward the water, straight at the gull, who has been leaning over the tin to look at the paint. It flinches, a wing up, and its beak goes in. It comes up green, with a spot on the chin, and looks at him as if nothing had happened. He sights again and nods.

How the loop closes. The gull lays its beak along the trestle and wipes it, which leaves a fresh green mark, and leans over the tin once more; the mark soaks into the wood while he planes. He turns the plank over and sights along its other edge. The plane is back on the keg, the curls are out of the door, and new ones come with new strokes.

The hull is a solid, not a stamp: rail, foot and stem are curves in metres, the side between them hollow, most of all near the stem; it is turned 40 degrees off the bow, projected for an eye below the rail and shaded. Nine strakes follow its curve in close tones of one wood. A sliver of the other side shows past the stem, and that is what makes the flare visible.

The face. Clock and date stand on the dark wall with the light text pair; nothing moves above row 28. Bow, builder, plank, gull and doorway all lie below. The art version keeps the people where they are, lifts the beam and the top of the door, lays stored planks on the beam and shows a larger boat.

Facts, each from a page that was read. The Federal Reserve Bank of Richmond's journal: on Harkers Island the bow of the Core Sounder was given a wider flare, so that it could go fast through rough water and keep the captain dry; its shape came down to sport fishing boats. Anglers Journal: such boats were 35 to 40 feet long, about four times as long as wide, with a sweeping sheer, of juniper and heart pine. Our State magazine: one of 44 feet, of heart pine and juniper, is kept in a boat shed at the Core Sound Waterfowl Museum. The Down East tour of the county: the builders work without written plans, by the rack of the eye. National Geographic on the herring gull: 22 to 27 inches long, grey above, black wing tips, yellow bill, pink legs. Wikipedia on the block plane: 3 to 7 inches long, small enough for one hand.

Sizes, at 11 px to the metre. The builder is 20 px, 1.8 m. The bow is 2.75 m high on the face and 3.5 m on the art version, 29 and 37 px; no page gives the height of a bow, so that figure is our own reckoning for boats of this length. The hull's greatest width is 2.9 m, for a length of about 11.

Where it departs from them. The gull is 10 to 11 px, about one and a half times life, or its joke would not be seen; the tin and the plane are two to three times life for the same reason. The plank is short, 1.4 m. Nine strakes stand for many more. A plank is not finished in two strokes. The boat, the shed and the builder are ours and copy nobody's; there is no name, number or lettering anywhere.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'flared-bow'
FRAMES, SPEED = 48, 200
META = {"title": "The Flared Bow", "category": "creative",
        "description": "An open shed on Harkers Island, North Carolina, with the bright sound beyond the door. A new wooden bow rises out of the dark, its side curving outward like a petal. The builder sights along a plank, is not quite content, and takes two strokes with the plane. A gust carries the curls out of the door, the gull ducks, and there is its beak in the paint. "
                       "#northcarolina #boatbuilding #woodwork #gull #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'nc_dunesky': pk.make_ramp(['#123674', '#1C549E', '#3C82C4', '#7EB6DC', '#BEDEE6', '#F4F8EE']),
    'nc_jockeysand': pk.make_ramp(['#64546C', '#987E7C', '#C6A88C', '#E6CCA4', '#F6E4C4', '#FFF8E8']),
    'nc_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'nc_shedshade': pk.make_ramp(['#16161E', '#302A32', '#584A4A', '#8E7864', '#CAB48E', '#F8ECCE']),
    'nc_boatplank': pk.make_ramp(['#4E2A24', '#8E5632', '#C88C4E', '#E8BC7C', '#F8E0B0', '#FFF8E2']),
    'nc_shavings': pk.make_ramp(['#8A5E3E', '#C09058', '#E6BE84', '#F8DEB0', '#FFF2D6', '#FFFEF6']),
    'nc_skinhoney': pk.make_ramp(['#38202A', '#7A4A38', '#BA7E50', '#E4B07A', '#FAD6A8', '#FFF2DA']),
    'nc_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'nc_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nc_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nc_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nc_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nc_rampleaf': pk.make_ramp(['#12402C', '#22703A', '#4CA04A', '#8CC86A', '#C8E8A4', '#F6FEE4']),
    'nc_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ('nc_dunesky', 'nc_jockeysand', 'nc_shedshade')


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, *legend[ch])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


# ---- the hull: a solid in metres, seen from a little off the bow by an eye below the rail
def sheer(a, top, side, fall):
    """How high the rail stands a metres behind the stem head: it sweeps up to a point."""
    return side + (top - side) * np.exp(-(np.maximum(a, 0) / fall) ** .8)


def hull(top, side, fall, rake, stem, foot, ppm=11.0, yaw=40.0, away=5.0, eye=.9, blocks=.22, beam=1.45, flare=5.0, entry=.7, strakes=9):
    """Which strake (-1: none; from 100 on the far side), how light, how far aft and how far up each pixel of the hull is. The side is narrow at the
    foot and bends outward the more the nearer it comes to the rail (`flare`, strongest at the stem): that is the petal."""
    M = N * 4
    c, s = np.cos(np.radians(yaw)), np.sin(np.radians(yaw))
    u, t = np.meshgrid(np.linspace(0, 1, 1100) ** 1.8 * 8, np.linspace(0, 1, 600))
    a = u + rake * (1 - t) ** 1.7                                              # metres behind the stem head; the stem itself rakes
    z = t * sheer(a, top, side, fall)
    low = beam * .8 * (1 - np.exp(-(u / 3.2) ** 1.5))
    wide = np.minimum(1, t / .26) * low + (beam * (1 - np.exp(-u / entry)) - low) * np.clip((t - .26) / .74, 0, 1) ** (1 + (flare - 1) * np.exp(-u / 3.5))
    near = np.full((M, M), 1e9)
    out = [np.full((M, M), -1.0) for _ in range(4)]
    for hand in (-1, 1):
        X, Y, Z = -a * s + hand * wide * c, a * c + hand * wide * s, z + blocks
        P = np.stack([X, Y, Z], -1)
        n = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))
        n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
        n *= -np.sign(n[..., 1:2] + 1e-9)
        k = ppm * away / (away + Y)
        i, j = np.floor((stem + X * k) * 4).astype(int), np.floor((foot - eye * ppm - (Z - eye) * k) * 4).astype(int)
        ok = (i >= 0) & (i < M) & (j >= 0) & (j < M) & (Y > .5 - away)
        o = np.argsort(-Y[ok], kind='stable')
        J, II = j[ok][o], i[ok][o]
        what = (np.minimum((t * strakes).astype(int), strakes - 1) + (100 if hand > 0 else 0), n @ np.array([.45, -.55, .70]), u, t)
        d, new = np.full((M, M), 1e9), [np.full((M, M), -1.0) for _ in range(4)]
        d[J, II] = Y[ok][o]
        for w, v in zip(new, what):
            w[J, II] = v[ok][o]
        m = d < near
        near[m] = d[m]
        for w, v in zip(out, new):
            w[m] = v[m]
    return [w[2::4, 2::4] for w in out]


HULL = {False: hull(2.75, 1.05, 2.4, 1.1, 24, 60), True: hull(3.5, 1.2, 2.4, 1.4, 26, 60)}


def boat(T, art):
    """The boat on its blocks: strakes of new wood in close tones with their seams, the lit rail, the stem, props that lean one way each."""
    k, light, u, t = HULL[art]
    on, far = k >= 0, k >= 100
    for x, w in ((0, 4), (13, 6)):                                            # two timbers on each other under the keel, which rests on them
        for y in (53, 58):
            T.put(box(x, y, x + w - 1, y + 4 - (y == 58)), 'nc_raftwood', 2.8)
            T.put(box(x, y, x + w - 1, y), 'nc_raftwood', 4.4)
    s = 3.5 + 2.5 * np.clip(light, -.4, 1) + (.5 * (k % 3 == 1) - .4 * (k % 3 == 2)) * np.clip(1.5 - u / 2.6, 0, 1) + 1.3 * np.clip((t - .55) / .45, 0, 1) - .22 * u - 1.3 * far
    below = np.vstack([k[1:], k[-1:]])
    seam = on & (below != k) & (below >= 0) & (u < 1.9)
    T.put(on, 'nc_boatplank', whole(s - .9 * seam, 2))
    above = np.vstack([np.full((1, N), -1.0), k[:-1]])
    T.put(on & (above < 0) & ~far, 'nc_boatplank', whole(6.8 - .3 * u, 2))    # daylight on the rail
    edge = on & ~far & ((np.hstack([k[:, 1:], np.full((N, 1), -1.0)]) >= 100) | (np.hstack([k[:, 1:], np.full((N, 1), -1.0)]) < 0))
    T.put(edge, 'nc_boatplank', 7.2)                                          # the stem
    for a, b in (((3, 61), (7, 51)), ((9, 61), (12, 52))):                   # props
        for q in stroke(a, b):
            T.dot(*q, 'nc_raftwood', 5.0)
            T.dot(q[0] + 1, q[1], 'nc_raftwood', 3.4)


# ---- the shed and what lies beyond
DOOR = 45                                                                     # the first column of the opening
LINTEL = {False: 28, True: 11}


def shed(T, p, art):
    """The dark wall of upright boards, the posts and the one beam; through the opening sky, a low marsh and the sound."""
    stops = ((0, .8), (12, 1.4), (25, 2.4), (31, 2.8), (50, 3.0))
    y0 = LINTEL[art]
    if art:
        stops = ((0, 1.2), (14, 1.8), (30, 2.6), (50, 3.0))
    T.put(YY >= 0, 'nc_shedshade', whole(np.interp(YY, *zip(*stops)) - .25 * (np.isin(XX, (6, 13, 19, 26, 34, 40))) + .9 * np.clip((XX - 34) / 12, 0, 1) * np.clip((YY - 29) / 8, 0, 1), 4))
    o = (XX >= DOOR) & (YY >= y0 + 2)
    T.put(o, 'nc_dunesky', whole(np.interp(YY, (y0, 40), (6.0, 8.8)), 4))
    T.put(o & (YY >= 40) & (YY <= 41), 'nc_livewoods', 5.0)                    # the far marsh, one low line
    T.put(box(53, 39, 63, 39), 'nc_livewoods', 6.4)
    T.put(o & (YY >= 42), 'nc_dunesky', whole(np.interp(YY, (42, 54), (6.0, 4.4)), 2))
    for y, x, n, f in ((43, 47, 6, 0), (43, 57, 7, 1), (45, 51, 5, 2), (45, 60, 4, 3), (47, 46, 5, 1), (47, 55, 4, 0), (49, 49, 5, 3)):
        on = (p // 4 + f) % 4
        T.put(box(max(DOOR, x - (on == 1)), y, x + n - 1 - (on == 3), y), 'nc_dunesky', 8.4 if y < 46 else 6.8)
    T.put(box(DOOR - 2, y0, DOOR - 1, 60), 'nc_raftwood', 3.0)                # the post and the beam
    T.put(box(DOOR - 1, y0 + 2, DOOR - 1, 60), 'nc_raftwood', 5.0)
    T.put(box(0, y0, 63, y0 + 1) if art else box(DOOR - 2, y0, 63, y0 + 1), 'nc_raftwood', 2.0)
    T.put(box(DOOR, y0 + 1, 63, y0 + 1), 'nc_raftwood', 4.0)


def stored(T):
    """Planks laid up on the beam to dry, for the art version: long, thin, their sawn ends at unlike places."""
    for y, x, n, s in ((10, 4, 38, 4.4), (9, 0, 33, 5.0), (9, 38, 26, 4.0), (8, 9, 40, 4.6)):
        T.put(box(x, y, min(63, x + n - 1), y), 'nc_boatplank', s - 1.2)
        T.dot(min(63, x + n - 1), y, 'nc_boatplank', s + 1.0)


def floor(T, art):
    """The floor of trodden sand and sawdust, lightest where the daylight falls in."""
    d = np.hypot((XX - 58) * .5, (YY - 57) * 1.6)
    T.put(YY >= 57, 'nc_jockeysand', whole(1.8 + 3.2 * np.clip(1 - d / 24, 0, 1) + .5 * (vn(XX / 6, YY / 1.3, 1.0, 5) > .6), 2))
    for x, y in ((35, 62), (36, 62), (39, 63), (43, 62), (44, 63), (51, 63), (52, 62)):    # curls from earlier planks
        T.dot(x, y, 'nc_shavings', 5.0)


def rope(T, p, art):
    """An end of rope on the beam: it hangs, and the gust swings it out toward the water."""
    y0 = LINTEL[art] + 2
    lean = at_pose({0: 0, 13: 1, 14: 2, 15: 3, 17: 2, 18: 1, 20: 0}, p)
    for i in range(8 if not art else 11):
        T.dot(61 + round(lean * (i / 10) ** 1.3), y0 + i, 'nc_haywood', 3.4)


def trestle(T, p):
    """The trestle: a bar with dabs of paint and a leg slanting out at each end."""
    for a, b in (((46, 57), (44, 62)), ((60, 57), (62, 62))):
        for q in stroke(a, b):
            T.dot(*q, 'nc_haywood', 3.4)
            T.dot(q[0] + 1, q[1], 'nc_haywood', 2.0)
    T.put(box(43, BAR, 63, BAR), 'nc_haywood', 6.4)
    T.put(box(43, BAR + 1, 63, BAR + 1), 'nc_haywood', 3.6)
    for x, y in ((54, BAR), (54, BAR + 1)):                                   # an old dab with its run
        T.dot(x, y, *PAINT)
    for (x, y), t in zip(((57, BAR), (58, BAR), (59, BAR)), (26, 26, 27)):    # the mark the beak leaves: wet, then soaking into the wood
        age = (p - t) % BEATS
        if age < 17:
            T.dot(x, y, *(PAINT if age < 12 else ('nc_livewoods', 3.0 if age < 15 else 4.0)))


PAINT = ('nc_rampleaf', 1.0)                                                  # bottle green: tin, splash, beak and dabs are all this one tone
BAR = 56                                                                      # the row of the trestle's top
TIN = ['PPPPP', 'sPssd', 'ssssd', 'ssssd']


def tin(T, p):
    """The paint tin: pale metal with one shaded side, full to the brim, one short run down the front."""
    if p == 15:                                                               # the splash when the beak goes in
        for x, y in ((50, BAR - 6), (49, BAR - 4), (52, BAR - 8)):
            T.dot(x, y, *PAINT)
    T.sprite(TIN, 51, BAR - 1, dict(P=PAINT, s=('nc_steel', 8.4), d=('nc_steel', 5.0)))


# ---- the gull, facing left: feet on the row above the bar; each state with the column its sprite starts at
GULL = {'peer': (52, ['..www......', '.wewwww....', 'ywwwwwww...', 'y....wwGG..', '.....wwGGG.', '.....wwGGGk', '......wwwkk', '.......p.p.', '.......p.p.']),
        'start': (52, ['......GG...', '......GGG..', '.....wGGGG.', '.....wwGGkk', '....wwwwwk.', '.wwwwwwww..', 'wewwwwwww..', 'wwww..wwww.', '.y.....ww..', '.......p.p.', '.......p.p.', '.......p.p.']),
        'dip': (52, ['......GGG..', '.....wGGGkk', '....wwwGGk.', '.wwwwwwww..', 'wewwwwwww..', 'wwww..wwww.', '.y.....ww..', '.......p.p.', '.......p.p.', '.......p.p.']),
        'look': (53, ['..www......', '.wewww.....', 'yywwwww....', '...wwwGGG..', '....wwGGGG.', '....wwwGGGk', '.....wwwwkk', '.......p.p.', '.......p.p.']),
        'paint': (52, ['...www......', '..wewww.....', 'TTywwwww....', '.T.wTwwGGG..', '.....wwGGGG.', '.....wwwGGGk', '......wwwwkk', '........p.p.', '........p.p.']),
        'wipe': (57, ['...GG..', '...GGGk', '..wGGGk', '..wwGG.', '..wwww.', '.wwwwww', '.wewwww', '.ww.p.p', 'TTy.p.p']),
        'wipe2': (57, ['...GG..', '...GGGk', '..wGGGk', '..wwGG.', '..wwww.', '..wwwww', '..wewww', '..wwp.p', '.TTyp.p'])}
ACTS = {0: 'peer', 15: 'start', 16: 'dip', 18: 'paint', 25: 'wipe', 26: 'wipe2', 27: 'wipe', 28: 'look', 30: 'peer'}


def gull(T, p):
    x, rows = GULL[at_pose(ACTS, p)]
    T.sprite(rows, x, BAR - 1, dict(w=('nc_cloth_white', 8.6), G=('nc_steel', 6.0), k=('nc_steel', 1.6), e=('nc_hair', 0), y=('nc_paint_yellow', 5.0), T=PAINT, p=('nc_skinhoney', 4.6)))


# ---- limbs: two bones of one length each, the joint found from both ends
ARM = 3.4


def joint(a, c, bone, side):
    """The elbow between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'{c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    d = d or 1
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))) or 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the builder, facing right, his middle column AT, his feet on row FEET
AT, FEET = 27, 61
SKIN, SHIRT, JEANS, BEARD = 'nc_skinhoney', 'nc_paint_yellow', 'nc_denim', 'nc_hair'
HEAD = ['..sSSs.', '.sssSSs', 'gssssSs', 'gshsses', 'gBssssSn', '.gBbBBB', '..bbbmm', '..bbbbb', '..Bbbb.']
BODY = ['.wwww.', 'vwwwW.', 'vwwwW.', 'vwwwW.', 'vwwwW.', '.jjjj.', '.jjjj.', '.jjJJ.', '.jj.J.', '.jj.J.', '.jj.J.', '.kkkKK']
ARMS = []


def arm(T, a, c, far):
    b = joint(a, c, ARM, 1)
    ARMS.append((a, b, c, far))
    s = 2.8 if far else 4.4
    for q in stroke(a, b) + stroke(b, c):
        T.dot(q[0], q[1] + 1, SHIRT, s - 1.0)
    for q in stroke(a, b) + stroke(b, c):
        T.dot(*q, SHIRT, s)


def hand(T, c, far, thumb):
    x, y = (int(np.floor(v + .5)) for v in c)
    for i, j in ((0, 0), (1, 0), (0, 1), (1, 1), thumb):
        T.dot(x + i, y + j, SKIN, 4.6 if far else 5.4)


def plank(T, a, b, broad):
    """The plank from its near end a to its far end b on the trestle: a lit face and an edge in shade; `broad`: it is being turned over."""
    for x in range(round(a[0]), round(b[0]) + 1):
        y = round(a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]))
        for j in range(3 if broad else 2):
            T.dot(x, y + j - (1 if broad else 0), 'nc_boatplank', 7.6 if j < (2 if broad else 1) else 4.4)


FAR_END = (49, BAR - 2)
# lean of the shoulders, dx and dy of the head, near end of the plank, and where the far hand is: None at the keg
HOW = dict(sight=dict(lean=2, head=(-1, 0), near=(36, 46)), draw=dict(lean=0, near=(34, 48)), shake=dict(lean=0, head=(-1, 0), near=(34, 48)), nod=dict(lean=2, head=(-1, 1), near=(36, 47)),
           lower=dict(lean=0, near=(34, 50)), start=dict(lean=0, head=(0, 0), near=(34, 51), plane=34), mid=dict(lean=1, head=(0, 0), near=(34, 51), plane=35),
           end=dict(lean=3, head=(0, 0), near=(34, 51), plane=37), watch=dict(lean=0, near=(34, 49)), turn=dict(lean=0, near=(34, 48), broad=True))
DOES = {0: 'sight', 5: 'draw', 6: 'shake', 7: 'lower', 8: 'start', 9: 'mid', 10: 'end', 11: 'start', 12: 'mid', 13: 'end', 14: 'lower', 15: 'watch', 18: 'draw', 19: 'sight', 23: 'nod', 24: 'sight', 25: 'watch', 27: 'turn', 28: 'draw', 29: 'sight'}
KEG = (22, 55)


def builder(T, lean=0, head=(0, 0), near=(36, 47), plane=None, broad=False):
    """The builder: bald, a rim of grey hair, a grey beard. One hand always holds the plank's near end from below; the other hangs by the keg or pushes the plane."""
    C = dict(s=(SKIN, 5.6), S=(SKIN, 6.4), h=(SKIN, 4.4), n=(SKIN, 6.4), e=(BEARD, 0), g=(BEARD, 7.6), b=(BEARD, 8.6), B=(BEARD, 9.4), m=(SKIN, 4.8), w=(SHIRT, 3.4), W=(SHIRT, 4.2), v=(SHIRT, 2.4),
             j=(JEANS, 3.6), J=(JEANS, 2.4), k=('nc_haywood', 2.2), K=('nc_haywood', 1.4))
    y0 = FEET - 11
    far, sh = (AT + lean + 1.6, y0 + 1.0), (AT + lean + 1.2, y0 + 1.0)
    if plane is None:
        a = (AT + lean - 1.6, y0 + 1.0)
        c = (KEG[0], KEG[1] - 3.0)
        arm(T, a, c, True)
        hand(T, c, True, (-1, 1))
    for j, row in enumerate(BODY):
        T.sprite([row], AT - 2 + int(round(lean * max(0, 5 - j) / 5)), y0 + j, C)
    T.sprite(HEAD, AT + lean - 2 + head[0], y0 - 1 + head[1], C)
    if plane is not None:
        y = round(near[1] + (FAR_END[1] - near[1]) * (plane + 1 - near[0]) / (FAR_END[0] - near[0]))
        c = (plane, y - 3.0)
        arm(T, far, c, True)
    plank(T, near, FAR_END, broad)
    if plane is not None:
        for i in range(5):
            T.dot(plane + i, y - 1, 'nc_steel', 7.4 if i in (0, 4) else 5.6)
        hand(T, (plane, y - 3), True, (2, 1))
    c = (near[0] + .1, near[1] + 2.0)
    arm(T, sh, c, False)
    hand(T, c, False, (2, 0))


def keg(T, p):
    """The keg behind him, where the plane lies when it is not at work."""
    T.sprite(['WWWWW', 'wwwwv', 'hhhhH', 'wwwwv', 'wwwwv', 'hhhhH', 'wwwwv'], KEG[0] - 2, FEET, dict(W=('nc_haywood', 5.6), w=('nc_haywood', 3.6), v=('nc_haywood', 2.4), h=('nc_haywood', 2.0), H=('nc_haywood', 1.4)))
    if HOW[at_pose(DOES, p)].get('plane') is None:
        for i in range(4):
            T.dot(KEG[0] - 1 + i, KEG[1] - 1, 'nc_steel', 7.4 if i == 3 else 5.6)


# ---- the shavings: each curl by pose, its column, its row and which way it is rolled
ROLL = (((0, 0), (1, 0), (1, 1)), ((0, 0), (0, 1), (1, 1)), ((1, 0), (0, 1), (1, 1)), ((0, 0), (1, 0), (0, 1)))
CURLS = ({9: (40, 48), 10: (42, 47), 11: (44, 50), 12: (45, 53), 13: (45, 53), 14: (50, 50), 15: (55, 47), 16: (60, 45), 17: (62, 46)},
         {12: (40, 48), 13: (43, 46), 14: (48, 45), 15: (53, 44), 16: (58, 43), 17: (62, 44)},
         {10: (41, 53), 11: (41, 57), 12: (41, 59), 13: (41, 59), 14: (43, 58), 15: (47, 59), 16: (52, 58), 17: (57, 59), 18: (61, 59)},
         {13: (42, 50), 14: (44, 50), 15: (48, 48), 16: (53, 46), 17: (59, 47), 18: (62, 48)})


def curls(T, p):
    for k, way in enumerate(CURLS):
        if p in way:
            for i, (dx, dy) in enumerate(ROLL[(p + k) % 4]):
                T.dot(way[p][0] + dx, way[p][1] + dy, 'nc_shavings', 7.0 if i else 4.6)


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    T = Tones()
    shed(T, p, art)
    if art:
        stored(T)
    rope(T, p, art)
    floor(T, art)
    boat(T, art)
    keg(T, p)
    trestle(T, p)
    builder(T, **HOW[at_pose(DOES, p)])
    if at_pose(ACTS, p) in ('start', 'dip'):
        gull(T, p)
        tin(T, p)
    else:
        tin(T, p)
        gull(T, p)
    curls(T, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'day')


if __name__ == '__main__':
    walls = {'the wall behind the clock': [(0, pk.shade('nc_shedshade', .8)), (12, pk.shade('nc_shedshade', 1.4)), (25, pk.shade('nc_shedshade', 2.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
