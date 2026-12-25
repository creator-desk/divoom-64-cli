"""skipjack-breeze: a wide low wooden skipjack slides out of the Choptank under one huge sail, and the river reaches up for the one who lies along the bowsprit with a hand in the water; the Maryland series, for 5 May 2029, on a 64x64 LED panel.

The picture. A fresh blue afternoon. A long low white hull with a clipper bow, a low rail and a square stern leans with the breeze; the mast stands well forward and rakes aft, the cream mainsail hangs between it and a boom that reaches out past the stern, and a smaller jib has its own small boom. A teenager in a white T-shirt lies on the belly along the bowsprit, chin on the spar, one leg flat along the bow and the other shin raised, the near arm hanging down in front of the bow so that the fingers draw a small white line in the water. A man in a tan hat and a blue shirt has both hands on the wheel. Behind lies a green point: a thin edge of sand, low marsh and a few loblolly pines.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A dark ruffled patch runs over the water to the boat: the breeze freshens. The belly of the sail fills, the masthead leans over by two columns, the bow dips two rows and the hand that only touched is in past the wrist. She digs in, a low blue shoulder of water rises under the spar, and from her stem the spray goes up, over the head and down again in drops. After it the curls lie flat, with one strand on the cheek, and drip. The bow rises on the back of the wave and lifts the hand clear of the river, the teenager looks back over the shoulder and laughs, and the man laughs too with his head back, and does not let go of the wheel.

How the loop closes. The gust has passed, the boat comes upright, the bow settles by its two rows, and that alone brings the fingers back to the water: a small ring, and the white line starts again at the fingertips, first two pixels long, then four, then nine. The curls spring up in two steps. The water runs aft in bands that each repeat a whole number of times in a loop; boat and point stay, because in ten seconds a boat like this makes no visible way against a shore a kilometre off.

The face. The clock and the date stand on the deep blue sky in the light text pair. The boat is turned a little more toward us, so her hull is shorter and her mast stands to the right of the digits: the masthead at column 54, the mast at column 50 beside the date, seven columns clear of it. The sail goes out of the picture at the right and takes the boom's end with it. Above row 28 nothing moves: the breeze shows in the shade of her lower half, in the jib and in the bow. Two other layouts were tried: a whole small boat below the date, in which nobody is seen, and the sail behind the digits with its upper part darkened, in which the sail is cut in two.

Facts, each from a page that was read. Maryland State Archives, Maryland Manual: the skipjack has been the State Boat since 1985, because nothing better represents the way of life of the watermen; it began on the Eastern Shore in the 1890s, is 25 to 50 feet long with a shallow draught, a centreboard and a single mast, and dredged oysters. Maryland Historical Trust, National Register pages of several skipjacks: 39 to 54 feet long, most of them 14 to 18 feet wide, 3 to 5 feet deep; a mainsail laced to a long boom, a single jib with a club along its foot; a longhead or clipper bow, a square transom, a low rail, a trunk cabin aft, a white hull, copper paint below the waterline on one; one mast raked aft about 15 degrees; a bowsprit of 18 feet 11 inches on a hull of 40 feet, and one of 22 feet on a hull of 50 with a mast of 64, both bowsprits white with the outer third or quarter in bare wood. Maryland Sea Grant, Chesapeake Quarterly: by one formula the bowsprit is as long as the boat is wide, the boom as long as the deck, the raked mast as tall as length and beam together; dredging was allowed only from a moving sailboat, and skipjacks worked the lower Choptank. Chesapeake Bay Program: the boom has the length of the deck. NOAA, Coast Pilot 3: the Choptank enters the bay between Blackwalnut Point and Hills Point, its channel 19 to 25 feet deep up to Cambridge, 15 miles above the mouth. Maryland Department of Natural Resources, birding brochure for Dorchester County: loblolly pine, marsh and open water along the county's shores.

Sizes. Art version, 2.6 px to the metre: hull 36 px for 13.8 m (45 feet), mast 47 px along its rake for 18 m, raked 15 degrees, boom 35 px in the picture for 13.8 m, its end eight columns past the stern, bowsprit 18 px for 7 m. The two people are not to that scale: the teenager is 20 px from nose to toes and the man 8 px above the rail, the one a little over four times life and the other between three and four, or nobody could see a hand.

Where it departs from them. The pages say the boom is as long as the deck; the plan says longer than the boat, and it is shown reaching past the stern. The bowsprit lies lower than life so that a hanging arm reaches the river. Shrouds, chains, dredges, trailboards and the pushboat are left out. The jib of the face is lower than life, to stay under the date. No page that was read gives the width of the river's mouth.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'skipjack-breeze'
FRAMES, SPEED = 48, 200
META = {"title": "Under Sail", "category": "nature",
        "description": "A wide low wooden skipjack, the state boat of Maryland, slides out of the Choptank River past a green point under one huge white sail, its boom longer than the boat. Somebody lies along the bowsprit with the fingers of one hand drawing a small white line in the water. Then the breeze freshens, the bow dips, and the river reaches up and wets the whole face. A look back, a laugh from the man at the wheel, and the hand goes down to the water again. "
                       "#maryland #chesapeake #skipjack #sailing #pixelart"}
# the light text pair of the series, for a deep sky
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'md_marshgreen': pk.make_ramp(['#1E2E2C', '#3E5A40', '#6C8C4C', '#9CB45E', '#CCD48C', '#F2F0C8']),
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'md_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'md_limewhite': pk.make_ramp(['#5A6E90', '#90A2B8', '#C4CED4', '#E6E8E0', '#F8F6EA', '#FFFFFA']),
    'md_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'md_strawgrass': pk.make_ramp(['#33243A', '#664638', '#9E7440', '#D2A852', '#F2D586', '#FFF6CE']),
    'md_islandlake': pk.make_ramp(['#10386C', '#2464A0', '#4A96C4', '#88C2D6', '#C6E4E2', '#FAFEF4']),
    'md_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'md_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'md_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'md_marigold': pk.make_ramp(['#5A1E34', '#A8441E', '#E8820E', '#FFB220', '#FFD860', '#FFF4B8']),
    'md_umbrellapine': pk.make_ramp(['#0E1E2C', '#1A3A3A', '#34583A', '#64803E', '#AAA650', '#F0D488']),
    'md_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'md_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_copper': pk.make_ramp(['#2A1420', '#64281E', '#A44C28', '#D67C40', '#F4B478', '#FFECCC']),
})
# drawn in quarter steps
FINE = ('md_foam', 'md_islandlake',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan of each version, in panel pixels. land: the row where water begins; tip: the end of the bowsprit; stem, mast, stern: columns of the hull; deck: the row of the
# lowest part of the rail; wl: her waterline; peak: the masthead; boom: its two ends; jib: its three corners; teen: the row of the chest and the column of the nose; man: his head
PLAN = {True: dict(land=33, tip=(.5, 45.5), stem=19, mast=26.8, stern=55, deck=47, wl=52, peak=(39.5, 1.5), boom=((28.9, 38.6), (63.5, 33.6)), jib=((7.5, 35.6), (24.8, 38.4), (34.6, 13)), teen=(2, 44), man=(47, 40), cabin=(34, 41), point=17),
        False: dict(land=37, tip=(12.5, 49.5), stem=31, mast=43.8, stern=62, deck=51, wl=56, peak=(54.6, 2.5), boom=((46.1, 42.8), (80, 36.8)), jib=((20, 40), (41.6, 42.8), (47.4, 28.4)), teen=(14, 48), man=(55, 44), cabin=(46, 49), point=30)}
SKY = {True: ((0, .2), (12, .6), (24, 1.7), (33, 3.8)), False: ((0, 0), (12, 0), (25, .3), (31, 1.0), (37, 2.7))}

# ---- the story, pose by pose
DIP = {0: 0, 9: 1, 11: 2, 15: 1, 16: 0, 17: -1, 18: -2, 26: -1, 27: 0}         # rows the bow goes down; below nought it rises on the back of the wave
LEAN = {0: 0, 8: 1, 10: 2, 19: 1, 22: 0}                                       # columns the masthead leans over to the lee side, our right
HEAD = {0: 'fore', 14: 'shut', 18: 'wet', 20: 'back', 25: 'wet', 27: 'half', 29: 'fore'}
FEET = {0: 0, 3: 1, 6: 0, 11: 1, 20: 0, 23: 1, 26: 0}
LINE = {0: 9, 8: 7, 9: 5, 11: 0, 27: 2, 28: 4, 29: 6, 30: 8, 31: 9}            # how long the line is that the fingers draw
LAUGH = {0: 0, 21: 1, 22: 2, 23: 1, 24: 2, 25: 1, 26: 0}                      # the man: 1 laughs, 2 laughs with the head back


def dipped(p, x, art):
    """How far down the hull goes at column x when the bow dips: nothing aft of the mast."""
    P = PLAN[art]
    return at_pose(DIP, p) * np.clip((P['mast'] + 6 - x) / (P['mast'] - 6 - P['tip'][0]), 0, 1)


def sky(T, art):
    T.put(YY < PLAN[art]['land'], 'md_islandlake', sky_steps(SKY[art], YY))


def water(T, p, art):
    w = PLAN[art]['land']
    d = YY - w
    wet = d >= 0
    T.put(wet, 'md_islandlake', np.interp(d, (0, 3, 9, 16, 30), (2.6, 2.1, 1.5, 1.1, .5)) - (0 if art else .5))
    # everything on the water goes aft as she sails: slowly far away, faster near us; each band runs a whole number of its own repeats in a loop
    speed = np.where(d < 4, 0, np.where(d < 10, 1, np.where(d < 18, 2, 3)))
    x = (XX - speed * p) % (32 * np.maximum(speed, 1))
    n = vn(x / 5.0, YY * 1.9, 1.0, 21)
    T.put(wet & (d > 1) & (n > .74), 'md_islandlake', np.where(d < 9, 3.4, 2.8))
    T.put(wet & (d > 1) & (n < .22), 'md_islandlake', np.where(d < 9, 1.6, .7))
    # a few small whitecaps far off
    T.put((XX > PLAN[art]['teen'][0] + 8) & (np.abs(XX - PLAN[art]['man'][0] - 2) > 6) & ((d == 6) & ((XX - p) % 32 < 2) | (d == 8) & ((XX - p - 19) % 32 < 3)), 'md_islandlake', 5.6)
    # the sail in the water under her, broken
    P = PLAN[art]
    e = YY - P['wl']
    T.put((e > 1) & (e < 11) & (XX > P['mast'] - 2 + e) & (XX < P['stern'] - e) & (vn((XX - 3 * p) % 96 / 4.0, YY * 2.1, 1.0, 44) > .55), 'md_islandlake', 3.6 - .1 * e)
    # the breeze that freshens is seen coming: a dark ruffled patch that runs over the water to the boat
    if 2 <= p <= 12:
        c = PLAN[art]['tip'][0] - 16 + 5.0 * (p - 2)
        gust = wet & (d > 4) & (((XX - c) / 13) ** 2 + ((d - 10) / 5.0) ** 2 < 1 + .5 * (vn(XX / 3.0, YY * 1.5, 1.0, 8) - .5))
        T.lift(gust, -1.0)
        T.lift(gust & ((XX + 2 * YY) % 5 < 2) & (YY % 2 == 0), .75)


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    water(T, p, art)
    land(T, art)
    boat(T, p, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


# ---- the point: a thin edge of sand, low marsh, loblolly pines with bare trunks and a broken crown
PINE = [['...G..', '..gG..', '..dgG.', '.gGg..', 'dggdG.', '.dgGgg', '.gdgd.', '..t...', '..t...'],
        ['..G..', '.gG..', '.dgG.', 'gGgg.', 'dgdgG', '.dt..', '..t..'],
        ['.G..', '.gG.', 'dgg.', 'gGgG', '.dgd', '.t..']]
STAND = {True: ((-2, 0), (4, 2), (9, 1)), False: ((-2, 1), (3, 0), (9, 2), (18, 1))}


def land(T, art):
    w, e = PLAN[art]['land'], PLAN[art]['point']
    T.put((YY == w - 1) & (XX < e), 'md_driftsand', 6.0)
    T.put((YY == w - 2) & (XX < e - 3), 'md_marshgreen', 4.6)
    T.put((YY == w - 3) & (XX < e - 8) & (vn(XX / 4.0, 0 * XX, 1.0, 5) > .3), 'md_marshgreen', 3.2)
    T.put((YY == w) & (XX < e - 1), 'md_islandlake', 1.8)
    for x, k in STAND[art]:
        T.sprite(PINE[k], x, w - 3, dict(g=('md_umbrellapine', 4.4), G=('md_umbrellapine', 5.8), d=('md_umbrellapine', 2.8), t=('md_darkwood', 3.0)))


# ---- the boat
def sail(T, p, art):
    P = PLAN[art]
    lean = at_pose(LEAN, p)
    full = lean / 2
    if not art:                                                                # nothing moves beside the clock: only her lower half shows the breeze
        lean = 0
    top = (P['peak'][0] + lean, P['peak'][1])
    foot, end = P['boom']
    end = (end[0] + lean * .5, end[1])
    # the jib, a step darker, on its own small boom
    a, b, c = P['jib']
    a = (a[0], a[1] + at_pose(DIP, p) * .5)
    c = (c[0] + lean * .7, c[1])
    jib = poly([a, b, c])
    T.put(jib, 'md_hullwhite', 5.2)
    T.put(jib & (XX > np.interp(YY, (c[1], a[1]), (c[0] - 1, b[0] - 5 + 2 * full))), 'md_hullwhite', 4.2)
    T.put(along(a, b, .5), 'md_varnish', 5.0)
    # the mainsail: luff on the mast, foot on the boom, the free edge a slight curve
    s = np.linspace(0, 1, 24)
    bow = 1.6 + .8 * full * art
    edge = [(top[0] + (end[0] - top[0]) * t + bow * np.sin(np.pi * t), top[1] + (end[1] - top[1]) * t) for t in s]
    on = poly([foot, (top[0] - .3, top[1])] + edge)
    v = np.clip((YY - top[1]) / (foot[1] - top[1]), 0, 1)                     # 0 at the masthead, 1 at the boom
    x0 = top[0] + (foot[0] - top[0]) * v
    x1 = np.interp(YY, [q[1] for q in edge], [q[0] for q in edge])
    u = np.clip((XX - x0) / np.maximum(x1 - x0, 1), 0, 1)                     # 0 at the mast, 1 at the free edge
    deep = np.where((YY < 28) & (not art), 0, .1 * full)                       # the belly fills: the shade by the mast grows
    tone = np.where(u < .30 + .1 * v + deep, 5.4, 7.6)
    T.put(on, 'md_hullwhite', tone)
    low = np.interp(XX, (foot[0], end[0]), (foot[1], end[1])) - YY             # rows above the boom
    T.put(on & (low < 2.6), 'md_hullwhite', 6.2)
    for k in (.27, .52, .77):
        T.put(on & (np.abs(x1 - XX - (end[0] - foot[0]) * k) < .5), 'md_hullwhite', tone - np.where(tone > 7, 1.0, .5))
    T.put(on & (np.floor(low) == 8) & (XX % 4 == 0) & (u > .08) & (u < .94), 'md_hullwhite', 4.6)         # one row of reef points
    # spars
    T.put(along((P['mast'], P['deck'] + 1), top, .62), 'md_varnish', 5.0)
    T.put(along((foot[0] + .3, foot[1] + .5), (end[0], end[1] + .5), .6), 'md_varnish', 5.0)


def boat(T, p, art):
    P = PLAN[art]
    sail(T, p, art)
    wl, deck, stem, stern = P['wl'], P['deck'], P['stem'], P['stern']
    (cx, cx1), (tx, ty), t = P['cabin'], P['tip'], at_pose(DIP, p)
    # a low trunk cabin with one long window
    T.put(box(cx, deck - 2, cx1, deck), 'md_wadsilver', 6.8)
    T.put(box(cx, deck - 3, cx1, deck - 3), 'md_wadsilver', 9.0)
    T.put(box(cx + 1, deck - 1, cx1 - 1, deck - 1), 'md_steel', 1.6)
    man(T, p, art)
    # the bowsprit, its outer third bright wood, over the longhead with its rail
    T.put(along((tx, ty + t), (stem + 2, deck - 1.4 + t * .8), .6), 'md_wadsilver', 7.4)
    T.put(along((tx, ty + t), (tx + 5, ty + t), .6), 'md_varnish', 5.8)
    # the hull: a clipper bow, the rail high there, lowest amidships, a little up again at the square stern
    y = YY - np.round(dipped(p, XX, art))
    rail = np.round(np.interp(XX, (stem - 6, stem, stem + 6, P['mast'] + 8, stern - 6, stern), (deck - 1.6, deck - 1.6, deck - .8, deck + .4, deck + .2, deck - .6)))
    fore = np.interp(YY - np.round(t * .8), (deck - 1.6, deck - .6, deck + .6, deck + 2, wl), (stem - 6, stem - 3.4, stem - .8, stem + 1, stem + 2.2))
    hull = (y >= rail) & (YY <= wl) & (XX >= np.round(fore)) & (XX <= stern)
    T.put(hull, 'md_wadsilver', 8.4)
    T.put(hull & (YY >= wl - 2), 'md_wadsilver', 5.8)
    T.put(hull & (YY == wl), 'md_copper', 3.4)
    T.put(hull & (y == rail) & (XX > stem - 2), 'md_varnish', 4.2)
    T.put(hull & (XX == stern), 'md_wadsilver', 5.4)
    teen(T, p, art)
    foam(T, p, art)


# ---- white water. W bright, w soft, q and z the blue of the wave that comes over the bow
BOW = {'a': ['.wW...', 'wWWWw.', 'WWWWWWww'], 'b': ['......', '.wWWw.', 'WWWWwWWw'], 'big': ['.w.W....', '..WWw.w.', 'wWWWWWw.', 'WWWWWWWWw']}
SPLASH = {12: ['....................', '....................', '...........p........', '............W.......', '.............WW.....', 'p.............WW....', '.W.........w...WW...', '..WW............WW..', '..............wWWw..', '....wWWqqqqqqqWWWW..', '..wWqqqqqqqqqqqqqWW.', '..qqqqzzzzzzzzzzqq..'],
          13: ['...p..WW............', '.......WWw...p......', 'W..........WW.......', '.w..........WWw.....', '.................p..', 'pw......w......WW...', '.WW.............WW..', '..WW............WW..', '...........w...WWWw.', '....wWWqqqqqqqWWWW..', '.wWWqqqqqqqqqqqqqWW.', '..qqqzzzzzzzzzzzqq..'],
          14: ['....................', '..W.................', '..........p.........', '....................', 'W...........W.......', '....................', '.p..................', '..W...........W.....', '....................', '...........WWqqWw...', '..wWWqqqWWqqqqqqWW..', '..qqqzzzzzzzzzzqqq..'],
          15: ['..wW......wWWw......', '..zqqqqqqqqqqqqWw...']}


def foam(T, p, art):
    P = PLAN[art]
    x, y = P['teen']
    lg = dict(W=('md_foam', 9.0), w=('md_foam', 6.4), p=('md_islandlake', 6.6), q=('md_islandlake', 4.4), z=('md_islandlake', 3.2))
    T.sprite(BOW['big' if 10 <= p <= 15 else 'ab'[p // 2 % 2]], P['stem'] - 1, P['wl'], lg)
    # white water along her side and the short wake she leaves
    run = (XX - 3 * p) % 96
    T.put((YY == P['wl']) & (XX > P['stem'] + 6) & (XX < P['stern'] + 2) & (vn(run / 3.2, 0 * XX, 1.0, 33) > .56), 'md_foam', 7.6)
    T.put((np.abs(YY - P['wl'] - .5) < 1) & (XX > P['stern']) & (vn(run / 4.0, YY * 2.3, 1.0, 35) > .42), 'md_foam', 7.0)
    # the line the fingers draw
    s = P['wl'] - 2
    n = at_pose(LINE, p)
    for i in range(n):
        T.dot(x + 6 + i, s + (i + p // 2) % 7 // 5 + (i > 5), 'md_foam', 8.6 - .3 * i)
    if at_pose(DIP, p) > 0 or p == 27:                                         # the hand goes in: a ring of white round the wrist
        T.sprite(['w...w', 'WWWWW'], x + 1, s, lg)
    if p in SPLASH:
        T.sprite(SPLASH[p], x - 3, s + 1, lg)
    if 16 <= p <= 25:                                                          # what runs off chin and fingers
        k = (p - 16) % 4
        T.dot(x + 1, y + 1 + at_pose(DIP, p) + 2 * k if k < 3 else 99, 'md_foam', 8.4)
        if p > 16:
            T.dot(x + 3, y + 7 + at_pose(DIP, p) + (p % 2), 'md_foam', 8.4)


# ---- the one on the bowsprit, on the belly, chin on the spar. h hair, H the glint on wet hair, s skin, m mouth, M the laugh, w T-shirt, W its shade, o shorts, l and A the legs, f foot
SKIN, HAIR = 'md_skincoffee', 'md_hair'
INK = dict(h=(HAIR, .8), H=('md_steel', 2.2), s=(SKIN, 5.2), n=(SKIN, 5.6), m=(SKIN, 4.2), M=(SKIN, 3.6), e=(HAIR, 0), w=('md_limewhite', 8.4), W=('md_limewhite', 5.0), o=('md_marigold', 5.4), O=('md_marigold', 4.2), l=(SKIN, 5.2), f=(SKIN, 5.8), A=(SKIN, 4.6))
HEADS = {'fore': ['..hhhh.', '.hhhhhh', '.seshhh', 'nssshh.', '.mss...'],
         'half': ['.......', '..hhhh.', '.seshhh', 'nssshh.', '.mss...'],
         'wet': ['.......', '..hhHh.', '.seshhh', 'nsshhh.', '.msh...'],
         'shut': ['.......', '..hhHh.', '.smshhh', 'nsshhh.', '.msh...'],
         'back': ['.hhHh..', 'hhhses.', 'hhssssn', '.hsMMs.', '..sss..']}
BODY = ['.......ww..oo.', '......wwwwwoo.', '....WWwwwwwOOO']
LEGS = [['...ff', '...l.', '...l.', 'llll.', 'AAAAAAf'], ['.....', '...ff', '...l.', 'llll.', 'AAAAAAf']]
# the near arm, one piece in every pose: the sleeve at the shoulder and over the spar, upper arm, elbow, forearm, hand
REACH = ['.WWW', '..WW', '.ll.', '.ll.', 'll..', 'll..', 'fff.']


def teen(T, p, art):
    x, y0 = PLAN[art]['teen']
    y = y0 + at_pose(DIP, p)
    T.sprite(LEGS[at_pose(FEET, p)], x + 13, y0 + int(np.round(dipped(p, x + 16, art))), INK)
    T.sprite(BODY, x, y, INK)
    T.sprite(HEADS[at_pose(HEAD, p)], x, y, INK)
    deep = max(0, y + 6 - PLAN[art]['wl'] + 2)                                 # the river closes over what is lower
    T.sprite(REACH[:len(REACH) - deep], x + 3, y + 6 - deep, INK)


# ---- the one at the wheel, looking forward, both hands on it. o hat, O brim
MAN = {0: ['..ooo..', 'OOOOOO.', '.sessh.', 'nssssh.', '.msss..'], 1: ['..ooo..', 'OOOOOO.', '.sessh.', 'nssssh.', '.sMMs..'], 2: ['...ooo.', '.OOOOOO', '.sessh.', 'nssssh.', '.sMMs..']}
HIS = {'far': ((1.8, 4.4), (-1.6, 3.0), 1), 'near': ((4.0, 4.6), (-1.0, 5.0), 1)}         # his arms, from the shoulder to the wrist


def elbow(a, b, bone, side):
    """The elbow of an arm of two bones of one length between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = float(np.hypot(dx, dy))
    if not .1 < far <= 2 * bone:
        raise ValueError(f'out of reach: {a} {b} {far:.1f}')
    out = side * np.sqrt(bone ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 + dy * out, (a[1] + b[1]) / 2 - dx * out


def man(T, p, art):
    P = PLAN[art]
    x, y = P['man']
    lg = dict(o=('md_strawgrass', 7.6), O=('md_strawgrass', 6.2), s=('md_skinolive', 5.4), n=('md_skinolive', 6.8), e=(HAIR, 0), m=('md_skinolive', 3.4), M=('md_skinolive', 3.6), h=(HAIR, 3.0))
    T.put(box(x - 5, P['deck'] - 1, x - 3, P['deck']), 'md_wadsilver', 8.8)                          # the steering box, and on it the wheel, half from the side
    for who, tone in (('far', 3.4), ('near', 3.8)):
        a, c = (tuple(q + o for q, o in zip(v, (x, y))) for v in HIS[who][:2])
        e = elbow(a, c, 2.8, HIS[who][2])
        if who == 'far':
            T.put(box(x + 1, y + 3, x + 5, P['deck'] + 1), 'md_shirtblue', 5.4)
            T.sprite(['..v.', 'kv.v', '.v.v', '.v.v', 'kv.v', '..v.'], x - 6, P['deck'] - 2, dict(v=('md_varnish', 3.0), k=('md_varnish', 5.0)))
        T.put(along(a, e, .6) | along(e, c, .6), 'md_shirtblue', tone)
        T.put(box(x - 3, int(y + (2 if who == 'far' else 4)), x - 2, int(y + (2 if who == 'far' else 4))), 'md_skinolive', 5.8)
    T.sprite(MAN[at_pose(LAUGH, p)], x, y + 2, lg)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'under sail')


if __name__ == '__main__':
    skies = {'fresh blue': [(y, pk.shade('md_islandlake', s)) for y, s in SKY[False] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
