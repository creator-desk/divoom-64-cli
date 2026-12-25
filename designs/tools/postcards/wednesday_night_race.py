"""wednesday-night-race: a fleet of white sails leans home into Annapolis on a gold evening, one coloured sail after another bursts open, and a family of ducks crosses the finish line first; for Wednesday 3 May 2028, on a 64x64 LED panel.

The picture. We sit behind three people on a low stone sea wall: a man with a grey beard in a navy jumper, a child with fair curls in green, a woman with a long black plait in coral, each with a sandwich. Before them the harbour under a slate sky that turns gold at the horizon; the sun is low, outside the picture at the left. From behind a wooded point come the boats, four on their way to us and half a dozen far out in uneven groups, all with white sails, all leaning the same way. Two orange buoys with a pale band, one near and one beyond, mark the line.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A dark breath of wind runs over the water from the point toward us, and where it has passed a coloured sail opens: yellow, violet, coral, and last the large teal one of the first boat. It is almost at the line when a mallard comes out from behind the block at the end of the wall with her ducklings in a row. The boat turns its bow up into the wind: it stands upright, the teal sail comes in, the trailing edges of the white ones shake; and the three behind do the same one after another. The ducks are only going home. They pass between the buoys, the last duckling far behind and then hurrying, and on the wall the hand that does not hold the sandwich goes up for the winner. When the last one is over the line the first boat leans again and sails across behind them.

How the loop closes. Every boat has moved on by one place: the first sails out of the picture past us, the second takes its place before the line, and a new one comes from behind the point. They can change places because all hulls are alike and all coloured sails are down by then; the next breath of wind opens them again. The row far out moves on by one place in the same way. The ducks leave at the right, round the corner, and swim back along the foot of the wall, which hides them from us, until they come out again from behind the block.

The face. The light text pair stands on the slate upper half of the sky. The horizon lies ten rows lower than in the art version and the fleet is two thirds of its size there, so that no masthead comes near the date; people, ducks and buoys are the same in both.

Facts, each from a page that was read. Scuttlebutt Sailing News: a midweek evening series at Annapolis that begins on the last Wednesday of April, the first gun at 6 p.m., 132 boats in 14 classes in that year, all finishing at the mouth of Spa Creek just short of its bridge, watched from the bridge and from the waterfront; the big boats are those of 40 feet and more. Soundings: about 120 boats start on an average evening. Old Town Crier: dozens of spectator boats, up to ten starts an evening, colourful spinnakers and asymmetrical sails. Maryland Department of Natural Resources, table of the sun for Baltimore: sunset at 8:02 p.m. on 3 May (the table of 2027). Boat-Specs: a common racing class of 34.5 feet (10.5 m) carries its mast 15.3 m above the water and an asymmetric spinnaker of 93 square metres. Missouri Department of Conservation: a mallard is 23 inches long, the hen brownish with an orange bill with dark markings; eggs in early spring, 23 to 30 days of brooding. Pennsylvania Game Commission: within 12 hours of hatching the hen leads her young to water. Southern Maryland News Net: a brood of twelve ducklings in the county of Annapolis on 14 April.

Sizes. The first boat at the line in the art version: masthead 28 rows above the water for 15.3 m, 1.8 px to the metre, hull 21 px for 10.5 m (2.0); on the face 18 rows and 14 px. People sitting: 12 rows above the wall, the child 10, about 13 px to the metre. The mallard is 9 px for 0.58 m, about a fifth too large beside the people, and a duckling 4 px, or nobody could tell them from flotsam. The sandwich is 4 px long, twice its size.

Where it departs from them. The place is not drawn from life: no bridge, no town, no steeple or dome, no club house, and the boats carry no number, letter or name. The slate and gold are pressed together closer than in a real evening sky. A real fleet would have hundreds of metres between the first boat and the duck.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wednesday-night-race'
FRAMES, SPEED = 48, 200
META = {"title": "Wednesday Night", "category": "nature",
        "description": "A gold Wednesday evening in May at Annapolis, and dozens of white sails lean home from the Chesapeake Bay. A dark breath of wind runs over the water, and where it passes one round coloured sail after another bursts open. The first boat is almost at the line between the two orange buoys when a duck sets out from behind the sea wall with her four ducklings. The boat stands up, its sails shaking, and so does everybody behind it. The ducks are only going home, but they cross first, and on the wall three hands go up for the winner. "
                       "#maryland #annapolis #sailing #ducklings #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'md_goldevening': pk.make_ramp(['#1E3658', '#4A5A78', '#9A8A8C', '#E2AE78', '#FFD98A', '#FFF8D8']),
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'md_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'md_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'md_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'md_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'md_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'md_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'md_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'md_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'md_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'md_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'md_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'md_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'md_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'md_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'md_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'md_orange': pk.make_ramp(['#5A1E24', '#A63E1E', '#E0681C', '#F89028', '#FFBE5C', '#FFECB8']),
    'md_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('md_goldevening', 'md_hollowshade',)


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


# ---- the plan: row of the horizon in each version; the sea wall and the ducks keep their place in both
HORIZON = {False: 34, True: 24}
WALL = 61
START = 13                                                                   # the loop is shown from here on: every coloured sail is out and the ducks have set off


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


SKY = {False: ((0, 0), (12, .2), (25, .9), (28, 2.6), (31, 5.4), (34, 7.4)), True: ((0, 0), (9, .5), (15, 1.7), (20, 4.3), (24, 7.4))}


def sky(T, art):
    h = HORIZON[art]
    T.put(YY < h, 'md_goldevening', whole(np.interp(YY, *zip(*SKY[art])), 4))
    # the low sun stands outside the picture at the left: that end of the horizon is a little lighter
    T.lift((YY < h) & (YY > h - 7), whole(np.clip(1.4 - .035 * XX - .2 * (h - YY), 0, 1.4), 4))


# ---- the breath of wind: a dark ruffled patch that runs over the water from the far left toward us; the coloured sails open where it has passed
def gust(p, art):
    """Middle of the patch and its half width at pose p, or nothing once it has gone out past us."""
    if p > 13:
        return None
    t = p / 13.0
    h = HORIZON[art]
    return 4 + 58 * t, h + 2 + (56 - h) * t ** 1.5, 9 + 11 * t


def water(T, p, art):
    h = HORIZON[art]
    d = YY - h
    wet = d >= 0
    slow = .35 * np.sin(d * 1.15 + 1.1 * np.sin(XX / 13.0 + d * .5))
    T.put(wet, 'md_goldevening', whole(np.interp(d, (0, 3, 9, 16, 24, 38), (6.2, 5.6, 4.8, 3.6, 2.4, 1.6)) + slow - .006 * XX, 4))
    # long low light on the swell: unlike lengths, more of it at the left
    glint = wet & (d > 2) & (d % 3 == 1) & (vn(XX / 5.0, d * 1.3, 1.0, 12) > .70 + .003 * XX)
    T.lift(glint, .8)
    # the far shore, a thread, and the wooded point at the left from behind which the fleet comes
    T.put((YY == h - 1) & (vn(XX / 7.0, 0 * XX, 1.0, 3) > .3), 'md_violetshade', 5.0)
    g = gust(p, art)
    if g:
        x, y, r = g
        far = np.hypot((XX - x) / r, (YY - y) / (r * .26))
        on = wet & (far < 1 + .3 * vn(XX / 3.0, YY * 1.7, 1.0, 5))
        T.lift(on, -1.4)
        T.lift(on & (YY % 2 == 0) & (vn(XX / 2.6 + 9, YY * 2.1, 1.0, 8) > .5), -.6)


POINT = (6, 7, 6, 6, 6, 5, 4, 2, 1)


def point(T, art):
    h = HORIZON[art]
    for x, n in enumerate(POINT):
        up = h + 1 - YY
        on = (XX == x) & (up >= 0) & (up < n)
        T.put(on, 'md_hollowshade', np.where(up >= n - 1, 3.6, np.where(up == 0, 1.0, 2.2)))


FAR_BUOY = {False: 45, True: 43}


# ---- the fleet. One way for all of them: slot 0 lies behind the point, slot 4 before the line, slot 5 out of the picture past us.
#      In one loop every boat moves on by one slot, so at the end each stands where the one before it stood
WAY = {False: ((1, 34, 4), (6, 36, 7), (12, 39, 10), (21, 42, 14), (34, 46, 18), (76, 50, 20)), True: ((1, 25, 5), (5, 28, 9), (11, 33, 13), (20, 39, 19), (35, 45, 28), (78, 49, 28))}
AHEAD = {0: (0, 0, 0.08, 0.08, 0.19, 0.19, 0.31, 0.31, 0.43, 0.43, 0.57, 0.57, 0.71, 0.71, 0.84, 0.84, 0.95, 0.95, 1),
         1: (0, 0.03, 0.03, 0.13, 0.13, 0.25, 0.25, 0.37, 0.37, 0.5, 0.5, 0.64, 0.64, 0.78, 0.78, 0.9, 0.9, 0.98, 1),
         2: (0, 0.09, 0.2, 0.29, 0.31, 0.34, 0.34, 0.48, 0.48, 0.48, 0.48, 0.6, 0.72, 0.72, 0.72, 0.83, 0.93, 0.93, 1),
         3: (0, 0, 0, 0.1, 0.17, 0.17, 0.17, 0.33, 0.45, 0.5, 0.53, 0.53, 0.55, 0.62, 0.73, 0.89, 0.89, 0.94, 1),
         4: (0.03, 0.08, 0.13, 0.17, 0.22, 0.31, 0.4, 0.43, 0.45, 0.51, 0.6, 0.65, 0.74, 0.82, 0.92, 1, 1, 1, 1)}
DOWN = {0: (0, 0, 0.08, 0.08, 0.19, 0.19, 0.31, 0.31, 0.43, 0.43, 0.57, 0.57, 0.71, 0.71, 0.84, 0.84, 0.95, 0.95, 1),
         1: (0, 0, 0.08, 0.18, 0.23, 0.23, 0.23, 0.33, 0.33, 0.55, 0.55, 0.63, 0.63, 0.85, 0.85, 0.86, 0.86, 1, 1),
         2: (0, 0, 0, 0.12, 0.12, 0.12, 0.2, 0.24, 0.51, 0.57, 0.57, 0.57, 0.66, 0.66, 0.66, 0.66, 0.66, 0.73, 1),
         3: (0, 0.03, 0.03, 0.15, 0.17, 0.17, 0.17, 0.17, 0.27, 0.39, 0.39, 0.55, 0.58, 0.58, 0.58, 0.72, 0.92, 0.97, 1),
         4: (0.03, 0.03, 0.03, 0.11, 0.23, 0.33, 0.33, 0.4, 0.6, 0.6, 0.68, 0.71, 0.76, 0.76, 0.92, 1, 1, 1, 1)}
GO = 27                                                                      # the pose in which the first boat sails on
#        for the boats bound for slots 1 to 4: the pose in which the wind reaches them, in which they turn up into it and in which they sail on; and the coloured sail
OPENS = {1: 2, 2: 4, 3: 6, 4: 8}
LUFFS = {1: 18, 2: 17, 3: 16, 4: 14}
AWAY = {1: 30, 2: 29, 3: 28, 4: 27}
COLOUR = {1: ('md_cloth_yellow', 5.0), 2: ('md_violetshade', 5.0), 3: ('md_coral', 5.0), 4: ('md_cloth_teal', 4.6)}


def sails(T, x, y, h, lean, spin, colour, shake, pale):
    """One boat, bow to the right: mast foot at column x, waterline on row y, h rows high. lean: columns to the right per row; spin 0 to 1: how far the coloured sail is open;
    shake: None, or the phase of sails that shake while the bow points into the wind: mast, boom and luff stay straight, the trailing edge goes in and out by one; pale: steps toward the haze."""
    n = 1 if h < 9 else 2 if h < 17 else 3
    long = (.72 if shake is None else .56) * h
    for j in range(n):
        a, b = x - .44 * long + .5 * j, x + .56 * long - .9 * j
        T.put((YY == y - n + 1 + j) & (XX >= np.round(a)) & (XX <= np.round(b)), 'md_wadsilver' if j == 0 and n > 1 else 'md_denim', 6.6 - pale if j == 0 and n > 1 else 1.6 + pale)
    top, foot = y - h, y - n - (h > 12)
    t = np.clip((YY - top) / max(1.0, foot - top), 0, 1)
    rows = (YY >= top) & (YY <= foot)
    mast = x + lean * (foot - YY)
    wide = .31 * h
    flap = np.zeros((N, N), int)
    if shake is not None:
        wide = .28 * h
        band = 4 if h > 20 else 3
        flap = ((YY - top - 2 * shake) // band % 2 == 0) & (t > .15) & (YY < foot)   # bands that travel down the edge, two rows a beat
    left = np.round(mast - wide * t ** .8) + flap
    if shake is not None:                                                    # no lone row sticks out of the edge or into it
        for k in range(max(top, 0) + 1, min(foot, N - 1)):
            a, b, c = left[k - 1:k + 2, 0]
            left[k] = np.clip(b, min(a, c), max(a, c))
    main = rows & (XX >= np.round(left)) & (XX <= np.round(mast))
    T.put(main, 'md_paint_cream', 7.8 - .6 * pale)
    T.put(main & (XX < left + .5 * wide * t), 'md_fencewhite', 7.6 - .5 * pale)
    if h > 9:                                                                # the low sun gilds the edge
        T.put(main & (XX == np.round(left)) & (t > .12), 'md_goldevening', 6.6)
    if spin < .5 and h > 5:                                                  # the small white sail before the mast, until the coloured one takes its place
        q = np.clip((t - .1) / .9, 0, 1)
        edge = np.round(mast + (.28 if shake is None else .25) * h * q)
        jib = (YY <= foot + (h > 12)) & (t > .1) & (XX > np.round(mast)) & (XX <= edge)
        T.put(jib, 'md_wadsilver', 6.0 - .6 * pale)
        if h > 12:                                                           # its trailing edge lies in the lee of the mast: there the bands are seen as shade
            T.put(jib & (flap > 0) & (XX <= np.round(mast) + 2), 'md_wadsilver', 5.0)
        if h > 9:
            T.put(jib & (XX == edge), 'md_wadsilver', 5.0)
    if h > 12:
        T.put(rows & (XX == np.round(mast)), 'md_steel', 8.0)
    if spin > 0:
        # head at the masthead, the belly forward of the bow, tack at the bow; the foot rises from there to the clew beside the mast
        q = np.clip((t - .03) / .97, 0, 1)
        tack = x + .5 * long
        near = mast + 1 + .05 * h * np.sin(np.pi * q)
        a = np.where(q < .72, near, near + (tack - near) * np.clip((q - .72) / .28, 0, 1) ** .65)
        b = mast + 1 + (tack - mast - 1) * q ** 1.6 + .3 * h * spin * np.sin(np.pi * q ** .85) ** .75
        name, s = colour
        on = rows & (t >= .03) & (XX >= np.round(a)) & (XX <= np.round(b))
        k = (XX - a) / np.maximum(b - a, 1)
        light = np.hypot((k - .3) / .5, (q - .34) / .42)                         # full on the shoulder that looks at the sun, falling off all round it
        T.put(on, name, whole(s + 1.2 * (light < .85) - .8 * (light > 1.25) * (h > 8) - .7 * (light > 1.6) * (h > 12) - .4 * pale))
    if h > 12:                                                               # the crew, dots along the rail at the back
        for i, (n2, s) in enumerate((('md_orange', 5.0), ('md_shirtblue', 4.0), ('md_cloth_yellow', 6.0))[:2 if h < 18 else 3]):
            u, v = int(round(x - .36 * long)) + i * (2 if h < 18 else 3), y - n
            T.dot(u, v, n2, s)
            if h >= 18:
                T.dot(u, v - 1, 'md_hair', (1.0, 3.4, 5.0)[i])
    # a dark line under the hull and the foam at the bow
    T.put((YY == y + 1) & (XX >= np.round(x - .4 * long)) & (XX <= np.round(x + .45 * long)), 'md_goldevening', 1.6 + pale)
    if shake is None and h > 9:
        T.put((YY == y) & (XX >= np.round(x + .56 * long - .9 * n) + 1) & (XX <= np.round(x + .56 * long - .9 * n) + 2), 'md_fencewhite', 7.0)


def fleet(T, p, art, near_row):
    P = np.array(WAY[art], float)
    for k in range(5):
        q = min((p - GO) % BEATS, 18)
        x, y, h = [P[k, i] + (P[k + 1, i] - P[k, i]) * t[k][q] for i, t in enumerate((AHEAD, DOWN, DOWN))]
        if k == 4 and q > 14:
            continue
        if (y > FAR_BUOY[art]) != near_row:
            continue
        near = min(k + 1, 4) if p < GO else k
        out = p < GO and k == 4                                              # this one crossed the line in the loop before and goes home past us
        spin, shake, lean = 0.0, None, .17
        if not out and near:
            if p < GO:
                q = p - OPENS[near]
                spin = 0 if q < 0 else (.3, .72, 1.0)[min(q, 2)]
            q = p - LUFFS[near]
            if q >= 0 and p < AWAY[near]:
                spin = max(0, .55 - .5 * q)
                lean = max(0.0, .09 - .09 * q)
                shake = q if q else None
            elif p >= AWAY[near]:
                spin = 0.0
                lean = (.06, .12, .17)[min(p - AWAY[near], 2)]
        sails(T, int(round(x)), int(round(y)), int(round(h)), lean, spin, COLOUR[max(1, near)], shake, max(0, (12 - h) * .14))


# ---- the rest of the evening's sails, far out: a few, in uneven groups with open water between, that also move on by one place a loop
FAR_X = (2, 14, 21, 33, 40, 52, 60, 73)
FAR_H = (4, 5, 3, 7, 4, 4, 6, 5)
FAR_Y = (0, 1, 0, 1, 0, 0, 1, 1)
FAR_SPIN = {3: ('md_coral', 5.0), 6: ('md_cloth_yellow', 5.2)}


def far(T, p, art):
    for i in range(len(FAR_X) - 1):
        q = min(1.0, max(0.0, (p - 13 - i % 3) / 12.0))
        x = int(round(FAR_X[i] + (FAR_X[i + 1] - FAR_X[i]) * q))
        n = int(round(FAR_H[i] + (FAR_H[i + 1] - FAR_H[i]) * q))
        y = HORIZON[art] + int(round(FAR_Y[i] + (FAR_Y[i + 1] - FAR_Y[i]) * q)) - 1
        if not art:
            n = min(n, y - 28)                                               # clear of the clock
        T.put((YY == y) & (XX >= x - 1) & (XX <= x + (n > 4)), 'md_violetshade', 4.2)
        for r in range(1, n + 1):
            lean = int(round((r - 1) * .25))
            wide = 1 if r > n * .55 else 2
            T.put((YY == y - r) & (XX > x + lean - wide) & (XX <= x + lean), 'md_paint_cream', 6.2)
        if i in FAR_SPIN and 4 <= p < 24:
            c, k = FAR_SPIN[i]
            for r in range(2, n):
                T.dot(x + int(round((r - 1) * .25)) + 1, y - r, c, k)


# ---- the line: two orange buoys with a pale band, one beyond the other
BUOY = {'l': ('md_tangerine', 7.2), 'o': ('md_tangerine', 6.0), 'd': ('md_tangerine', 3.8), 'w': ('md_paint_cream', 7.6), 'v': ('md_paint_cream', 6.0)}


def buoys(T, art, near):
    if near:
        T.sprite(['.oo.', 'looo', 'wwwv', 'looo', 'dddd'], 57, 60, BUOY)
    else:
        y = FAR_BUOY[art]
        T.sprite(['lo', 'wv', 'do'], 53, y, BUOY)
        T.put((YY == y + 1) & (XX >= 52) & (XX <= 55), 'md_goldevening', 1.8)


# ---- the ducks: out from behind the block of the wall, across the line, round the corner at the right and back along the foot of the wall, which hides them
HEN = {'b': ('md_orange', 6.0), 'k': ('md_hair', 1.0), 'h': ('md_dog', 5.0), 'm': ('md_dog', 4.2), 'n': ('md_dog', 2.4), 'l': ('md_dog', 7.2), 'y': ('md_cloth_yellow', 7.0), 'c': ('md_hair', 3.0), 'f': ('md_cloth_yellow', 5.0)}
MOTHER = ['.....nn..', '.....hkb.', '.....hhbb', 'm...hh...', 'nmnmnmml.', '.mmnmmll.']
CHICK = [['..c.', '..yb', 'fyy.', 'fff.'], ['..c.', '..yb', 'yyy.', '.ff.']]


PIER = 38, 46, 55                                                            # the block at the end of the wall, first and last column and top row: the ducks set out from behind it


def swim(p):
    """The column of each bird's tail at pose p: the mother, three behind her, and the last, late and then hurrying."""
    p += BEATS * (p < 8)
    m = PIER[0] + 2 * (p - 8)
    return [m, m - 7, m - 13, m - 19, m - 29 if p < 18 else min(m - 29 + p - 18, m - 25)]


def rise(x):
    """The row of the water under a bird at column x: low while it is behind the block, then out past the buoy."""
    return int(round(np.interp(x, (43, 51), (60, 53))))


def ducks(T, p):
    for i, x in reversed(list(enumerate(swim(p)))):
        if not PIER[0] <= x < 64:
            continue
        y = rise(x)
        rows = CHICK[(p + i) % 2] if i else MOTHER
        w = 8 if i == 0 else 3
        T.put((YY == y + 1) & (XX >= x + 1) & (XX < x + w - 1), 'md_goldevening', 1.4)
        T.put((YY == y + 1) & ((XX == x - 1) | ((XX == x - 2) | (XX == x - 4)) & (i == 0)), 'md_goldevening', 4.4)
        T.sprite(rows, x, y, HEN)


# ---- the people on the wall, seen from behind, their heads turned to the line. The right arm, on our side, holds the sandwich level; the left hand is hidden until it goes up.
#      Hands are given from their shoulder; both bones are 2.7 long in every pose and the elbow follows
LEGEND = {'man': {'h': ('md_steel', 6.0), 's': ('md_skinolive', 5.0), 'm': ('md_skinolive', 3.8), 'b': ('md_hair', 9.0), 'e': ('md_hair', .8), 'c': ('md_shirtblue', 1.4), 'a': ('md_shirtblue', 2.6), 'k': ('md_driftsand', 3.4)},
          'child': {'h': ('md_straw', 5.4), 'g': ('md_straw', 4.0), 's': ('md_skinlight', 5.4), 'm': ('md_skinlight', 4.0), 'e': ('md_hair', .8), 'c': ('md_cloth_green', 4.0), 'a': ('md_cloth_green', 5.2), 'k': ('md_denim', 3.0)},
          'woman': {'h': ('md_hair', .8), 'g': ('md_hair', 2.4), 's': ('md_skincoffee', 4.8), 'm': ('md_skincoffee', 3.6), 'e': ('md_hair', .2), 'c': ('md_coral', 4.6), 'a': ('md_coral', 5.8), 'k': ('md_denim', 1.0)}}
BODY = {'man': ['.hhhh..', 'hhsss..', 'hssses.', 'hssssss', 'hbbsms.', '.bbbb..', '..bb...', 'accccc.', 'accccc.', 'accccc.', 'accccc.', 'accccc.', 'kkkkkk.'],
        'child': ['.hhhh..', 'hghhs..', 'hhsses.', 'ghsssss', '.sssm..', '..sss..', '.acccc.', '.acccc.', '.acccc.', '.acccc.', '.kkkkk.'],
        'woman': ['.hhhh..', 'hhhss..', 'hhsses.', 'hhsssss', 'hhssms.', 'hhsss..', 'g..ss..', 'hacccc.', 'hacccc.', 'gacccc.', 'hacccc.', 'accccc.', 'kkkkkk.']}
SEAT = {'man': 1, 'child': 13, 'woman': 25}
NECK = {'man': 7, 'child': 6, 'woman': 7}                                     # rows of the head above the shoulders
BONE = 2.7
NEAR, FAR = (3, 1), (6, 0)                                                  # the shoulders, from the first column and the first row of the back
HAND = {'chest': (3.8, 3.0), 'half': (4.2, 1.0), 'bite': (4.0, -1.0), 'cheer': (2.0, -5.0)}
#        who, from which pose on: how the sandwich is held, and whether the empty hand is up
HOLDS = {'man': {0: 'chest', 4: 'half', 5: 'bite', 7: 'half', 8: 'chest'},
         'child': {0: 'chest', 8: 'half', 9: 'bite', 11: 'half', 12: 'chest'},
         'woman': {0: 'chest', 12: 'half', 13: 'bite', 15: 'half', 16: 'chest'}}
CHEERS = {'man': (18, 27), 'child': (17, 28), 'woman': (19, 29)}


def elbow(hand):
    """Where the elbow is, measured from the shoulder like the hand: always on the lower side."""
    d = np.hypot(*hand)
    if d > 2 * BONE:
        raise ValueError(f'a hand out of reach: {hand}')
    out = np.sqrt(BONE ** 2 - d * d / 4) / d
    return hand[0] / 2 - hand[1] * out, hand[1] / 2 + hand[0] * out


def stroke(T, a, b, ramp, step):
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2) + 1
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, ramp, step)


def people(T, p):
    for who, x in SEAT.items():
        L = LEGEND[who]
        sy = WALL + 2 - len(BODY[who]) + NECK[who]
        up = CHEERS[who][0] <= p < CHEERS[who][1]
        if up:
            a, h = (x + FAR[0], sy + FAR[1]), (HAND['cheer'][0], HAND['cheer'][1] + 7 - NECK[who])
            e = elbow(h)
            E, H = (a[0] + e[0], a[1] + e[1]), (a[0] + h[0], a[1] + h[1])
            for d in (0, 1):
                stroke(T, (a[0] + d, a[1]), (E[0] + d, E[1]), *L['c' if d else 'a'])
                stroke(T, (E[0] + d, E[1]), (H[0] + d, H[1] + 1), *L['c' if d else 'a'])
            T.sprite(['.ss', 'sss', '.ss'], x + 7, int(round(H[1])), L)
        T.sprite(BODY[who], x, WALL + 1, L)
        h = HAND[at_pose(HOLDS[who], p)]
        if who == 'child' and h[1] > 0:                                      # the smaller back
            h = h[0], h[1] - 1
        e = elbow(h)
        a = (x + NEAR[0], sy + NEAR[1])
        E, H = (a[0] + e[0], a[1] + e[1]), (a[0] + h[0], a[1] + h[1])
        stroke(T, a, E, *L['a'])
        stroke(T, E, H, *L['a'])
        u, v = x + 6, int(round(H[1]))
        T.sprite(['cccc', 'wggw', 'cccc'], u, v - 1, {'w': ('md_paint_cream', 7.6), 'c': ('md_dog', 6.4), 'g': ('md_cloth_green', 5.2)})
        T.dot(u + 1, v, *L['s'])
        T.dot(u + 2, v, *L['s'])


def wall(T):
    x0, x1, y0 = PIER
    block = (XX >= x0) & (XX <= x1) & (YY >= y0)
    on = (YY >= WALL) | block
    top = np.where(block, y0, WALL)
    joint = ((XX + 5 * (YY > WALL + 1)) % 13 == 9) & (YY > WALL) & ~block | block & ((YY == y0 + 3) | (YY > y0) & (YY < y0 + 3) & (XX == x0 + 5) | (YY > y0 + 3) & (XX == x0 + 2))
    T.put(on, 'md_limestone', np.where(YY == top, 6.4, np.where(joint, 2.6, 3.6)))


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    sky(T, art)
    water(T, p, art)
    far(T, p, art)
    fleet(T, p, art, False)
    point(T, art)
    buoys(T, art, False)
    fleet(T, p, art, True)
    ducks(T, p)
    buoys(T, art, True)
    wall(T)
    people(T, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'wednesday night')


if __name__ == '__main__':
    skies = {'the evening sky': [(y, pk.shade('md_goldevening', s)) for y, s in ((0, 0), (24, .9))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
