"""white-crane-stubble: one tall white whooping crane walks among hundreds of grey sandhill cranes in the corn stubble; a young grey one throws a bit of cob and misses it, and she sends it back with one slow flick; far off a car has stopped with its window down; the eighth design of Nebraska, held for 19 March 2029, on a 64x64 LED panel.

The picture. A wide pale clear morning. Bare cottonwoods stand hazy violet along the river; before them runs a pale gravel strip with one small plain green car; in its open window someone in a yellow sleeve holds binoculars to the eyes. The stubble is straw gold, in rows that run to one point on the horizon. The field is grey with cranes: a far carpet of backs and necks, then one bird of seven pixels and one of ten, then the near ones, each placed and drawn by hand and there in every frame. Among them walks the white one, taller than any by a third, with a black mask, a dull-red crown, a dark bill, long black legs and the loose feathers of the bustle over her tail.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The grey ones feed, hop and toss bits of cob. She takes two slow steps: one leg stands, its foot on one spot, while the other is drawn past it with the joint high and the foot folded. The young one with the brown head throws its cob up, jumps too late, and the cob flies past it and lands at her feet. All heads go up and turn to her; the young one pulls in its neck. She looks at the cob, looks at the young one, bends, takes the cob, draws her head back and sends it over in one clean flick. The young one jumps and has it. In the car the binoculars come down to the sill and the bare eye looks.

How the loop closes. The cob ends where it began, in the young one's bill, because she gave it back. She looks over her shoulder, turns round on the spot, walks the same two steps back, looks round and turns: she stands where she started. The others lower their heads and go on. The bird at the right edge picks up its own bit of cob, throws it straight up, catches it and lays it down on the same spot. The binoculars go up again.

The face. The clock and the date stand on plain pale blue with the dark text pair. The horizon lies at row 31, and nothing above row 28 moves between columns 10 and 54; on the art version the horizon lies at row 25, there are two soft bands of high cloud, and one more crane feeds in front.

Facts, each from a page that was read. The National Wildlife Federation's magazine: on a field trip in March a whooping crane stood in a flock of sandhill cranes that fed in a cornfield near Grand Island, seen from the vehicle. The Fish and Wildlife Service: a whooping crane stands about 1.5 m tall, the wings span more than 2.1 m, bill stout and straight, legs grey-black, crown crimson, the largest wing feathers black; it is sometimes in flocks with sandhill cranes. The International Crane Foundation: sandhill crane 80 to 120 cm, whooping crane about 152 cm; both with black legs. Wikipedia: whooping crane's bill 11.7 to 16 cm. The Duluth Reader on cranes in a stubbly cornfield: they flap, bow low to grab a scrap and leap straight up while tossing leaves, stalks or corncobs, watched with the car window down. The University of Nebraska's extension service: stalks of 12 to 18 inches are to be left standing; the average row spacing in the state was 31.3 inches, mostly 30. Wikipedia: a common saloon car is 4.6 m long and 1.45 m high.

Sizes. One eye, 1.5 m above the field, so whatever is s px to the metre has its feet 1.5 s rows below the horizon. The white crane: 16 px to the metre, 24 px with her crown for 1.5 m. The near grey ones: 16 px for about 1 m. The car stands 5 rows below the horizon, 3.3 px to the metre, five times as far from us as she is: 4.6 m by 1.45 m would be 15 px by 5.

Where it departs from them. The car is 17 px by 8, two longer and three higher than life, so that the face, the eye and the binoculars have room in the window. Her bill would be 2 to 3 px and is 3. The cob is 3 px, some 20 cm. The stalks would be 5 to 7 px near us and are 2 or 3, so that they are not taken for legs; where a cob flies or lies there are none. The road's distance is shortened: the International Crane Foundation asks watchers to stay in the vehicle and at least 300 feet from a whooping crane, and at a true scale for a view this wide the car would be far smaller. That a whooping crane throws a cob back to a young sandhill crane is our joke; that cranes throw such things is not. The grey birds' rust is on the back and drawn in one patch.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'white-crane-stubble'
FRAMES, SPEED = 48, 200
META = {"title": "The White One", "category": "nature",
        "description": "A pale clear March morning in central Nebraska: one tall white whooping crane walks among hundreds of grey sandhill cranes in the corn stubble. The grey ones hop, bow and throw bits of cob in the air. A young one misses its catch and the cob lands at her feet. She looks at it, looks at him, and sends it back with one slow, perfect flick. Far off, a car has stopped with its window down. "
                       "#whoopingcrane #nebraska #pixelart"}
# the series' text pair for this light
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ne_cranegrey': pk.make_ramp(['#1C2034', '#3E465C', '#686E80', '#9896A0', '#C8C0BE', '#F6EADE']),
    'ne_farbank': pk.make_ramp(['#26284A', '#444668', '#686684', '#9486A0', '#C6A8B2', '#F2D8CC']),
    'ne_strawgrass': pk.make_ramp(['#33243A', '#664638', '#9E7440', '#D2A852', '#F2D586', '#FFF6CE']),
    'ne_busyellow': pk.make_ramp(['#4A2420', '#8C5018', '#D08C18', '#F4B830', '#FFDC74', '#FFF6CA']),
    'ne_henbrown': pk.make_ramp(['#22162A', '#503428', '#865C3A', '#BC9060', '#E6C89C', '#FEF2DA']),
    'ne_sourcherry': pk.make_ramp(['#2C0A1E', '#641430', '#A02440', '#CC5264', '#F09CA0', '#FFE4DE']),
    'ne_stubbledawn': pk.make_ramp(['#4E78AC', '#82A6CA', '#B2CAD8', '#DADFD6', '#F4ECD2', '#FFFBEC']),
    'ne_cornstubble': pk.make_ramp(['#3C2C36', '#705646', '#A6865C', '#D0B47E', '#EEDCAC', '#FFF8E0']),
    'ne_whooper': pk.make_ramp(['#5C6888', '#8E9AB2', '#BEC6CE', '#E4E4DE', '#FAF6EA', '#FFFFFC']),
    'ne_blowoutsand': pk.make_ramp(['#523E48', '#8A6A5A', '#BC9672', '#DEBE92', '#F4DEB8', '#FFF8E4']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'ne_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
})
# drawn in quarter steps
FINE = ('ne_stubbledawn',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


# ---- the plan. One eye, 1.5 m above the field, so every head stands near the horizon: what is s px to the metre has its feet 1.5 * s rows below it
HZ = {True: 25, False: 31}                                                    # the row of the horizon
VX = 37.0                                                                     # the column to which all rows of stubble run


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the still picture
SKY = {True: ((0, 10, 19, 25), (1.6, 2.2, 3.2, 4.2)), False: ((0, 12, 25, 31), (2.8, 2.85, 3.0, 3.4))}
VEILS = ((3, 30, 9), (27, 58, 15))                                            # two long soft bands of high cloud, art version only: first and last column, first row


def sky(T, art):
    s = np.interp(YY, *SKY[art])
    T.put(YY >= 0, 'ne_stubbledawn', whole(s, 4))
    if art:
        for x0, x1, y in VEILS:
            T.put(box(x0, y, x1, y + 1), 'ne_stubbledawn', whole(s + .3, 4))


def trees(T, h):
    """The bare cottonwoods along the river, far behind the field, in morning haze."""
    top = h - np.round(2.2 + 1.8 * vn(XX / 4.6, 0 * XX, 1.0, 3) + 1.0 * vn(XX / 1.7, 0 * XX, 1.0, 8))
    T.put((YY >= top) & (YY <= h), 'ne_farbank', whole(5.0 + .9 * (vn(XX / 2.2, YY, 1.0, 5) - .5) - .5 * (YY >= h - 1), 2))


def field(T, h):
    """Corn stubble: rows of cut stalks that run to one point on the horizon, husks and bare soil between them."""
    d = np.maximum(YY + .5 - h, .5)
    side = (XX + .5 - VX) / d * 1.5 / .76                                     # how many rows of corn to the side of the one under the eye
    near = np.clip((d - 3) / 9, 0, 1)
    row = np.cos(2 * np.pi * side) > .1 + .5 * (vn(XX / 2.0, YY, 1.0, 22) - .5)
    husk = vn(XX / 3.2, YY, 1.0, 21) - .5
    T.put(YY > h, 'ne_cornstubble', whole(4.0 - .4 * near + .5 * husk, 2))
    T.put((YY > h) & row & (d > 5), 'ne_strawgrass', whole(4.6 - .2 * near + .5 * husk, 2))
    T.put((YY > h) & (d < 5), 'ne_cornstubble', whole(4.4 + .5 * husk, 2))


def stalks(T, h, bare, still):
    """The cut stalks, two or three px high along every row, each with a little shade at its foot; paler and calmer where `bare` wants quiet ground, none in `still`, where a cob flies or lies."""
    for i in range(-16, 17):
        z = 40.0
        for j in range(60):
            z *= .925 + .04 * _hash(i, j, 4)
            c, v = int(round(VX + i * .76 / 1.5 * z + 1.6 * (_hash(i, j, 5) - .5))), int(round(h + z))
            if z < 9 or _hash(i, j, 6) < .18 or not (0 <= c < N - 1 and v < N):
                continue
            tall = 1 + (z > 13) + (_hash(i, j, 7) > .6) * (z > 20)
            quiet = bare[max(0, v - tall):v + 1, c].any()
            if still[max(0, v - tall):v + 1, c].any():
                continue
            for k in range(tall):
                T.dot(c, v - k, 'ne_strawgrass', (5.0 if quiet else 5.8) - .6 * (k < tall - 1))
            T.dot(c + 1, v, 'ne_cornstubble', 2.8 if quiet else 2.2)


def road(T, h):
    """The gravel road: a pale strip with a darker verge before it."""
    T.put(box(0, h + 5, 63, h + 5), 'ne_blowoutsand', 5.2)
    T.put(box(0, h + 6, 63, h + 6), 'ne_blowoutsand', 4.2)


CAR = ['......LLLLLLL....',                                                     # the watcher in the open window: h hair, f face, x what is seen through the car
       '....qxxhhhqggL...',
       '...qxx123hqgggL..',
       '..Lqxx456hqgggq..',
       'LLLL789aaLLLLLLLL',
       'qqqqqqqqqqqqqqqqD',
       'DDkkDDDDDDDDkkDDD',
       '..kk........kk...']
CARC = dict(q=('ne_hemlock', 4.6), L=('ne_hemlock', 6.0), D=('ne_hemlock', 2.6), x=('ne_farbank', 6.8), g=('ne_stubbledawn', 3.0), h=('ne_hair', 2.6), k=('ne_hair', .6), f=('ne_skin', 6.4), a=('ne_busyellow', 5.0), A=('ne_skin', 5.4))
# the binoculars before the eyes, the hand under them; or down on the sill, and the bare eye. The arm is as long in both: two px of sleeve and the hand
WATCH = {0: 'kffAffLLL', 18: 'fkfxffkkA', 29: 'kffAffLLL'}


def car(T, h, p):
    ink = dict(CARC, **{str(i + 1): CARC[c] for i, c in enumerate(at_pose(WATCH, p))})
    T.sprite(CAR, 46, h + 5, ink)
    if at_pose(WATCH, p)[0] == 'k':
        T.dot(51, h, *CARC['k'])                                              # the far end of the binoculars


# ---- the birds. A bird is put together from a body, a neck with its head, and legs; columns are counted from its hips, forward is right
HER = dict(W=('ne_whooper', 9.4), w=('ne_whooper', 6.4), s=('ne_whooper', 4.2), S=('ne_whooper', 2.4), r=('ne_sourcherry', 3.6), k=('ne_cranegrey', .6), e=('ne_busyellow', 6.4), y=('ne_elmbark', 2.6), l=('ne_cranegrey', .6))
HERBODY = (-8, ['....WWWWWWW..',
                '..sWWWWWWWWW.',
                '.SswWWWWWWww.',
                'SSs.swwwws...',
                'S...ssss.....'])                                              # (first column, rows); the last row stands on the legs
# necks: (first column, the row of the body on which the last row lies, rows), and where the tip of the bill is in the rows
HERNECK = {'tall': (2, 1, ['..rr....', '.WWekyyy', '.WWkk...', '.Ww.....', '.Ww.....', '.Ww.....', '.WW.....', '..Ww....', '..Ww....', '..WW....', '.WWw....', 'WWWw....'], (7, 1)),
           'fwd': (2, 1, ['...rr....', '..WWekyyy', '..WWkk...', '..Ww.....', '..Ww.....', '..Ww.....', '..WW.....', '..Ww.....', '..Ww.....', '..WW.....', '.WWw.....', 'WWWw.....'], (8, 1)),
           'look': (2, 1, ['....rr.....', '...WWWk....', '...WWekk...', '..WWw.kyy..', '..WWw...yy.', '..Ww......y', '..Ww.......', '..WWw......', '..WWw......', '.WWWw......', 'WWWw.......'], (10, 5)),
           'pick': (3, 11, ['WWw.......', '.WWw......', '..WWw.....', '...WWw....', '...WWw....', '....WWw...', '....WWw...', '....WWrr..', '.....Wekr.', '......kkk.', '.......yy.', '........y.'], (8, 11)),
           'back': (1, 1, ['........y', '..rr...y.', '.WWekyy..', '.WWkk....', '.WWw.....', '.WW......', '.WWw.....', '..WWw....', '...WW....', '...WWw...', '..WWWw...', '.WWWw....'], (8, 0)),
           'flick': (2, 1, ['.......rr....', '......WWekyyy', '......WWkk...', '.....WWw.....', '.....WWw.....', '....WWw......', '....WWw......', '...WWw.......', '..WWw........', 'WWWw.........'], (12, 1)),
           'behind': (-2, 1, ['....rr..', 'yyykeWW.', '...kkWW.', '.....wW.', '.....wW.', '.....wW.', '.....WW.', '.....WWw', '.....WWw', '.....WWw', '....WWWw', '....WWWw'], (0, 1))}
GREY = dict(g=('ne_cranegrey', 4.6), G=('ne_cranegrey', 6.4), d=('ne_cranegrey', 2.8), b=('ne_cranegrey', 2.4), R=('ne_henbrown', 5.2), r=('ne_sourcherry', 3.4), w=('ne_cranegrey', 7.6), e=('ne_cranegrey', .4), k=('ne_cranegrey', 1.0), l=('ne_cranegrey', .8), P=('ne_cranegrey', 7.0), p=('ne_cranegrey', 5.4))
YOUNG = dict(GREY, r=('ne_henbrown', 3.6), R=('ne_henbrown', 4.4), G=('ne_cranegrey', 6.0))     # last year's young: a brown head without red
GREYBODY = (-6, ['...gGGGGG.',
                 '.bGRRGGGGg',
                 'bbgRRRGgg.',
                 'b.bddddd..'])
GREYNECK = {'tall': (2, 1, ['.rr...', '.Gekkk', '.ww...', '.G....', '.G....', '.G....', '.Gg...', 'GGg...'], (5, 1)),
            'up': (2, 1, ['....k', '...k.', '.rkk.', '.rew.', '.Gw..', '.G...', '.G...', '.Gg..', 'GGg..'], (4, 0)),
            'shy': (2, 1, ['.rr...', '.Gekkk', 'gGww..', 'GGg...'], (5, 1)),
            'bow': (3, 5, ['GGg....', '.GGg...', '..gGg..', '...Grr.', '...wekk', '....w..'], (6, 4)),
            'feed': (3, 9, ['GGg....', '.GGg...', '..Gg...', '..gGg..', '...Gg..', '...Grr.', '...wer.', '....kk.', '.....k.', '.....k.'], (5, 9)),
            'level': (3, 2, ['....rr..', 'GGgwGekk', '.gg.....'], (7, 1))}
# a hop: both feet off the ground, both wings open to the sides and bent at the joint, the far one paler
HALF = (-9, ['...........rr......',
             '..........GGekkk...',
             '...........ww......',
             '...........Gg......',
             '...gGGg....Gg..Pp..',
             '.ggGGGGGg.gGgPPPPp.',
             'dggggGGGGGGGgPPppPd',
             'dd.dggGGRRGGggpp.dd',
             'd....gGRRGGGg.....d',
             '....bbgGGGgg.......',
             '....b.bddd.........',
             '........l.l........',
             '........l.l........',
             '.......l.l.........'], (15, 1))
HIGH = (-9, ['..............k...',
             '.............k....',
             '...........rkk....',
             '..dgg......rew....',
             '.dgGGg.....Gw.Ppd.',
             'ddgGGGg....GgPPPpd',
             'd.dgGGGg..gGgPPppd',
             '...dgGGGgGGGPPp.d.',
             '.....gGGRRGGgp....',
             '......gRRGGGg.....',
             '.....bbgGGgg......',
             '.....b.bddd.......',
             '.........l.l......',
             '.........l.l......',
             '........l.l.......'], (14, 0))
# the birds farther off, whole: nine px and seven
MID = {'up': ['...rr..', '...Gekk', '...G...', '...Gg..', '.gGGGg.', 'bGRRGg.', 'bbgdd..', '...l.l.', '...l.l.', '...l.l.'],
       'feed': ['.gGGg...', 'bGRRGGg.', 'bbgdd.G.', '..l.l.Gr', '..l.l.we', '..l.l..k'],
       'bow': ['..gGg...', '.GRRGGg.', 'bbggd.Gr', 'b.l.l.ek', '..l.l...', '..l.l...'],
       'hop': ['.........rr..', '..gg.....Gekk', '.gGGg....G...', 'dggGGg..gG.PP', 'd.dgGGGGGGPPp', '....gRRGGgp.d', '....bgGgg....', '...bb.l.l....', '......l.l....', '.....l.l.....'],
       'small': ['....rk', '....G.', '....G.', '.GGGg.', 'bgRg..', '.l.l..', '.l.l..'],
       'small feed': ['.GGg...', 'bgRgG..', '.l.l.G.', '.l.l.rk']}
FARB = (['...k', '...g', 'gGG.', 'dgg.', '.l..'], ['k....', 'g....', '.GGg.', '.ggd.', '..l..'], ['.GGg.', 'dgg.g', '.l..k'], ['.gGG.', 'g.ggd', 'k..l.'], ['..k.', '..g.', 'gGG.', 'dg..'], ['gGGg', 'dgg.', '..l.'])


def place(T, rows, first, foot, x, ink, left):
    """Rows of letters whose first column lies `first` columns from the hips at column x, its last row on row `foot`; mirrored when the bird faces left."""
    wide = max(map(len, rows))
    if left:
        return T.sprite([r.ljust(wide, '.') for r in rows], x - first - wide + 1, foot, ink, flip=True)
    return T.sprite(rows, x + first, foot, ink)


def clear(T, B, on):
    """One clear pixel of the still picture round a near bird, so that birds behind it never join its outline."""
    ring = shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, 1) | shifted(on, 0, -1)
    ring &= ~on
    T.step[ring], T.name[ring] = B.step[ring], np.array([T.index(n) for n in B.names])[B.name[ring]]


def shade(T, x, foot, wide):
    """The soft shade on the ground right under a bird; it stays there when the bird hops."""
    T.put(box(x - wide, foot, x + wide, foot) & T.isa('ne_cornstubble', 'ne_strawgrass'), 'ne_cornstubble', 1.8)


def straight(x, attach, foot, last):
    """A leg on the ground: from the hips at column x + attach straight to its foot, down to row `last` of the nine."""
    return {(int(np.floor(x + attach + (foot - x - attach) * i / 8 + .5)), i) for i in range(last + 1)}


def stand(T, B, x, foot, body, neck, legs, high, ink, left):
    """A standing or walking bird: its legs (pixels as column and row of the leg; none given: standing still), then the body on them, then the neck. Returns the pixel at the tip of its bill."""
    S = Tones()
    m = -1 if left else 1
    if legs is None:                                                          # two upright legs with a clear gap, the far one half a step back
        legs = {(x + m, i) for i in range(high)} | {(x - 2 * m, i) for i in range(high - 1)}
    for c, i in sorted(legs):
        S.dot(c, foot - high + 1 + i, *ink['l'])
    last = foot - high
    place(S, body[1], body[0], last, x, ink, left)
    first, row, rows, tip = neck
    place(S, rows, first, last - len(body[1]) + 1 + row, x, ink, left)
    on = S.step >= 0
    clear(T, B, on)
    for i, n in enumerate(S.names):
        T.put(S.name == i, n, S.step)
    return (x - first - tip[0] if left else x + first + tip[0]), last - len(body[1]) + 1 + row - len(rows) + 1 + tip[1]


def aloft(T, B, x, foot, wings, ink, left):
    S = Tones()
    place(S, wings[1], wings[0], foot, x, ink, left)
    clear(T, B, S.step >= 0)
    for i, n in enumerate(S.names):
        T.put(S.name == i, n, S.step)
    first, rows, tip = wings
    return (x - first - tip[0] if left else x + first + tip[0]), foot - len(rows) + 1 + tip[1]


# ---- the story, by pose
# her walk to the right: the column of her hips, the feet on the ground, and the leg in the air. A foot on the ground keeps its column until it is lifted.
# Leg in the air, columns from the hips and rows from the top of the leg: drawn past the other with its joint high and the foot folded back; reaching out; and set down beside the other
FOLD = ((2, 0), (3, 1), (4, 2), (5, 3), (4, 4), (4, 5), (3, 6))
REACH = ((2, 0), (3, 1), (4, 2), (4, 3), (4, 4), (3, 5), (3, 6), (4, 7))
CLOSE = ((-2, 0), (-2, 1), (-3, 2), (-4, 3), (-3, 4), (-3, 5), (-2, 6))
WALK = ((10, (8, 11), ()), (12, (11,), FOLD), (14, (11,), REACH), (16, (11, 17), ()), (18, (17,), FOLD), (20, (17,), REACH), (22, (17, 23), ()), (22, (23,), CLOSE), (22, (20, 23), ()))
HERS = {0: 'tall', 1: 'fwd', 2: 'tall', 3: 'tall', 4: 'fwd', 5: 'tall', 6: 'tall', 7: 'tall', 8: 'look', 11: 'tall', 14: 'look', 15: 'pick', 17: 'look', 18: 'tall', 19: 'back', 20: 'flick', 21: 'tall', 23: 'behind', 24: 'tall', 25: 'fwd', 26: 'tall', 27: 'fwd', 28: 'tall', 29: 'fwd', 30: 'tall', 31: 'behind'}
HIS = {0: 'tall', 1: 'bow', 2: 'up', 4: 'half', 5: 'high', 6: 'half', 7: 'tall', 12: 'shy', 15: 'tall', 20: 'up', 21: 'half', 22: 'high', 24: 'half', 25: 'tall', 27: 'up', 29: 'tall'}
RISE = {'half': 2, 'high': 4}
CX = 44                                                                       # his hips
HOLD = {'her': range(16, 20), 'his': (0, 1, *range(23, 32))}                  # the poses in which the cob is in a bill
# the cob between: column, rows below the horizon, how it lies
FLY = {2: (38, 1, 2), 3: (37, -1, 1), 4: (35, 0, 0), 5: (34, 5, 3), 6: (33, 12, 2), 7: (32, 19, 1), 8: (32, 21, 0), 20: (37, 2, 1), 21: (38, 0, 2), 22: (39, -1, 3)}
BIT = {26: (53, 31, 2), 27: (55, 13, 2), 28: (54, 12, 1), 29: (55, 13, 2), 30: (53, 31, 2)}                 # the bit of cob the bird at the right throws straight up; it lies at its feet all the rest of the time
COBS = (['Ccc'], ['..c', '.C.', 'C..'], ['C', 'C', 'c'], ['C..', '.C.', '..c'])
COB = dict(C=('ne_busyellow', 7.0), c=('ne_busyellow', 4.4))


def cob(T, x, y, how):
    rows = COBS[how]
    T.sprite(rows, x - len(rows[0]) // 2, y + len(rows) // 2, COB)


def hips(p):
    """The column of her hips. On the way back all columns are mirrored about 15.5, so that she turns on the spot with both feet where they were."""
    return WALK[min(p, 8)][0] if p < 24 else 31 - WALK[p - 24][0]


def her_legs(p):
    left = p >= 24
    _, down, air = WALK[p - 24 if left else min(p, 8)]
    x, out = hips(p), set()
    for f in down:
        c = 31 - f if left else f
        r = (c - x) * (-1 if left else 1)
        attach = r if r in (1, -2) else -1 if r < -4 else 0
        out |= straight(x, attach * (-1 if left else 1), c, 8 if (f in (11, 23)) != left else 7)      # the far foot stands one row higher
    return out | {(x - c if left else x + c, i) for c, i in air}


def crane(T, B, p, h):
    """The white one: she walks two slow steps, meets a cob, and walks back."""
    foot, x = h + 22, hips(p)
    shade(T, x, foot, 5)
    return stand(T, B, x, foot, HERBODY, HERNECK[at_pose(HERS, p)], her_legs(p), 9, HER, 24 <= p)


def young(T, B, p, h):
    foot, how = h + 22, at_pose(HIS, p)
    shade(T, CX, foot, 4)
    if how in RISE:
        return aloft(T, B, CX, foot - RISE[how], HALF if how == 'half' else HIGH, YOUNG, True)
    return stand(T, B, CX, foot, GREYBODY, GREYNECK[how], None, 6, YOUNG, True)


# the other near ones: hips, rows below the horizon, faces left, what it does by pose
NEAR = ((61, 32, True, {0: 'tall', 3: 'feed', 7: 'tall', 25: 'feed', 27: 'up', 30: 'feed', 31: 'tall'}),
        (4, 31, False, {0: 'feed', 5: 'bow', 7: 'feed', 10: 'tall', 25: 'feed'}),
        (44, 32, True, {0: 'bow', 2: 'feed', 9: 'bow', 11: 'level', 24: 'bow', 26: 'feed', 30: 'bow'}))
MIDS = ((4, 13, False, {0: 'bow', 3: 'up', 5: 'hop', 7: 'up', 29: 'bow'}),
        (59, 14, True, {0: 'small feed', 2: 'small', 4: 'small feed', 7: 'small', 31: 'small feed'}))
HOPS = {5: 2, 6: 2}


def _crowd():
    """The birds beyond, in two depths: (size, column, rows below the horizon, faces left, seed), the far ones first."""
    out = []
    for k, y, gap in ((0, 2, 2.6), (0, 3, 3.0), (1, 5, 4.6), (1, 7, 5.2)):
        x, s = -2 + 3 * _hash(k, y, 1), 100 * y
        while x < 64:
            s += 1
            if _hash(s, 1, 3) > .12:
                out.append((k, int(x), y, _hash(s, 2, 3) > .5, s))
            x += gap * (.8 + .5 * _hash(s, 3, 3))
    return out


CROWD = _crowd()


def carbox(h):
    """The car and one clear pixel round it."""
    return box(45, h - 3, 63, h + 6)


def stage(h):
    """The ground kept free for the cob's way, the young one's head and the birds at both edges."""
    return box(0, h + 7, 11, h + 17) | box(51, h + 8, 63, h + 18) | box(30, h + 10, 50, h + 24) | box(35, h + 6, 42, h + 24)


def crowd(T, B, p, h):
    """The rows beyond: pale backs and necks, always all there; when the white one has a cob before her they stand otherwise."""
    for k, x, y, left, s in CROWD:
        busy = not 5 + int(6 * _hash(s, 5, 3)) <= p < 23 + int(5 * _hash(s, 7, 3))
        if k:
            rows, ink = FARB[int(6 * _hash(s, 0 if busy else 9, 5))], dict(g=('ne_cranegrey', 5.2), G=('ne_cranegrey', 6.2), d=('ne_cranegrey', 4.4), l=('ne_cranegrey', 4.0), k=('ne_cranegrey', 4.2))
        else:
            rows, ink = (['g.', 'gg'], ['gg'], ['.g', 'gg'])[s % 3], dict(g=('ne_cranegrey', 4.8))
        S = Tones()
        on = S.sprite(rows, x, h + y, ink, flip=left)
        if ((carbox(h) | (k > 0) & stage(h)) & on).any():
            continue
        if k:
            m = (shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, -1)) & ~on    # a line of ground, so that one bird before another stays one bird
            T.step[m], T.name[m] = B.step[m], np.array([T.index(n) for n in B.names])[B.name[m]]
        for i, n in enumerate(S.names):
            T.put(S.name == i, n, S.step)


_STILL = {}


def still(art):
    if art not in _STILL:
        T, h = Tones(), HZ[art]
        sky(T, art)
        trees(T, h)
        field(T, h)
        bare = np.zeros((N, N), bool)
        for x0, x1, y0, y1 in ((2, 38, 12, 23), (36, 54, 4, 23), (51, 63, 8, 32), (0, 13, 27, 31), (36, 50, 24, 32)):
            bare |= box(x0, h + y0, x1, h + y1)
        stalks(T, h, bare, box(27, h, 44, h + 25) | box(49, h + 8, 58, h + 38))
        road(T, h)
        _STILL[art] = T
    return _STILL[art]


EXTRA = ((21, 37, False, {0: 'feed', 4: 'bow', 6: 'feed', 9: 'level', 26: 'bow', 28: 'feed'}),)          # one more in front where the art version has room


GROUND = ('ne_cornstubble', 'ne_strawgrass', 'ne_blowoutsand')


def uncross(T, h):
    """Where stalks, husks and far birds happen to meet as a small plus, one arm that is ground, or else a far bird, takes the tone of the corner beside it."""
    ground = T.isa(*GROUND)
    far = T.isa('ne_cranegrey') & (YY < h + 9)
    for _ in range(3):
        im = np.zeros((N, N, 3))
        T.lay(im)
        a = im.round() @ [.299, .587, .114]
        for y in range(HZ[True], N - 1):
            for x in range(1, N - 1):
                arms, corners = ((y, x), (y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)), ((y - 1, x - 1), (y - 1, x + 1), (y + 1, x - 1), (y + 1, x + 1))
                u, v = [a[q] for q in arms], [a[q] for q in corners]
                if min(u) > max(v) + 3 or max(u) < min(v) - 3:
                    free, like = [q for q in arms if ground[q]] or [q for q in arms if far[q]], [q for q in corners if ground[q]] or list(corners)
                    if free and like:
                        T.step[free[0]], T.name[free[0]] = T.step[like[0]], T.name[like[0]]


def scene(p, art):
    p %= BEATS
    B, h = still(art), HZ[art]
    T = B.copy()
    crowd(T, B, p, h)
    car(T, h, p)
    for x, y, left, does in MIDS:
        how = at_pose(does, p)
        up = HOPS.get(p, 0) if how == 'hop' else 0
        shade(T, x, h + y, 2)
        S = Tones()
        place(S, MID[how], -6 if how == 'hop' else -3, h + y - up, x, GREY, left)
        clear(T, B, S.step >= 0)
        for i, n in enumerate(S.names):
            T.put(S.name == i, n, S.step)
    tips = {'her': crane(T, B, p, h), 'his': young(T, B, p, h)}
    for x, y, left, does in NEAR + EXTRA * art:
        shade(T, x, h + y, 4)
        stand(T, B, x, h + y, GREYBODY, GREYNECK[at_pose(does, p)], None, 6, GREY, left)
    for who, when in HOLD.items():
        if p in when:
            cob(T, *tips[who], 0 if p == 16 else 2)
    if p in FLY or 8 <= p < 16:
        x, y, how = at_pose(FLY, p)
        cob(T, x, h + y, how)
    x, y, how = BIT.get(p, (53, 32, 0))
    cob(T, x, h + y, how)
    uncross(T, h)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the white one')


if __name__ == '__main__':
    morning = {'pale clear morning': [(y, pk.shade('ne_stubbledawn', s)) for y, s in zip(*SKY[False])]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=morning)
    pk.finish(problems, code)
