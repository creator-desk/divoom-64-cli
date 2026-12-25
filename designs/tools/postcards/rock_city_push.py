"""rock-city-push: one of the Kansas series, held for the week of 11 June 2029. Three people push the biggest of a meadow full of round sandstone boulders, it does not give a hair, and the lightest round thing in Kansas rolls out from behind it by itself. For a 64x64 LED panel.

The picture. A clear morning in the second week of June. About half the width of the panel is one round boulder of pale sandstone, layered in level beds that bend with the round, with a few cracks and some grey-green lichen, its lower side in cool shade and its foot flat in the grass. Smaller ones lie about in the short grass as far as a low line of trees, like marbles. A small girl with black curls and a yellow shirt, a fair boy in a blue shirt and a grandmother with short white hair and a coral shirt.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The girl leans on the stone with both hands, feet well back, and pushes. A boy comes over the grass, has a look and leans in beside her, a step farther along the round. A grandmother comes from the other side and puts her back to it, heels dug in. Three heads strain in time, a foot slips and is set again, and nothing moves. Then a small tumbleweed bounces out from behind the stone and rolls away over the meadow, turning evenly. The grandmother, who faces that way, sees it first and throws up her arms, the girl looks round, and then all three cheer: something round did roll.

How the loop closes. The boy goes off after the tumbleweed, waving, the grandmother goes back the way she came, and the girl is left alone with her hands on her hips. She looks at the stone, and leans on it again.

The stone is the same in every frame, every hand that pushes touches it and every arm keeps its length: `keep` stops the build if not. Nobody climbs on a rock.

The face. The light text pair stands on the deep morning blue. The stone rises to row 21 at the left edge, where no digit stands, and passes under the date with clear rows and columns round it; nothing moves above row 28. In the art version the sky is pale and the stone rises to row 12; below row 45 both versions have the same stone, so all hands meet it in the same places.

Facts, each from a page that was read. Kansas Geological Survey, The Geologic Record, 2003: about two hundred of these rocks a few miles south of Minneapolis, some up to 27 feet across. GeoKansas, University of Kansas: spheres up to 20 feet across in an area of about two football fields, weathered out of the sandstone of the Dakota Formation, sand laid down at the edge of a sea about 100 million years ago; a limy cement from the water in the ground made them harder than the rock round them, which wore away. Kansas Wildflowers and Grasses: Russian thistle grows throughout Kansas, 6 to 40 inches high, a rounded bush whose stems break at ground level and roll in the wind. University of California pest management pages: plants from 18 inches to 6 feet across, which break off in fall and early winter. Lawrence Journal-World, 23 June 2003, on tumbleweeds in southwest Kansas: they break loose and start tumbling in spring, as small as a soccer ball or nearly as big as a small car.

Sizes. About 10 px to the metre for the people: the grandmother 17 px or 1.7 m, the boy 13, the girl 11. The stone is 48 rows high in the art version, about 4.8 m, and would be about 6.4 m across if the edge of the panel did not cut it, inside the 20 to 27 feet of the sources; on the face it is 39 rows. The tumbleweed is 7 px, 0.7 m.

Where it departs from life. The sources let tumbleweeds break loose in autumn or in spring; this one is still on its way in June. A tumbleweed bounces low, this one clears a boy's head on its first hop so that it can be seen. The place is told by its stones only: no sign, no path, no name. Nobody is a real person.

New here: the ramp `ks_marblestone`; `stone`, a boulder with beds that bend with the eye's height; `strain`, a head that shivers toward the stone while the arms keep their length.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rock-city-push'
FRAMES, SPEED = 48, 200
META = {"title": "Almost", "category": "cartoon",
        "description": "About two hundred round sandstone boulders lie in a meadow near Minneapolis, Kansas, some as big as a cottage, like marbles a giant forgot. A girl leans on the biggest with both hands and pushes. A boy comes to help, then a grandmother puts her back into it. Nothing. Then something round rolls out from behind: a small tumbleweed, all on its own. Hooray! "
                       "#kansas #boulders #tumbleweed #june #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'ks_fluffnoon': pk.make_ramp(['#12343C', '#2C5C54', '#5C8A70', '#9AB89A', '#D6E0CC', '#FFFFFA']),
    'ks_cloudhill': pk.make_ramp(['#16404A', '#2A6458', '#4E8C56', '#8CB85C', '#C6DC80', '#F4F8C8']),
    'ks_marblestone': pk.make_ramp(['#2C2838', '#5A5060', '#8E7A74', '#BFA184', '#E4CCA4', '#FBF2DC']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_aegeansky': pk.make_ramp(['#102660', '#1A4A96', '#2E78C6', '#62A8E2', '#A6D4F0', '#E8F6F6']),
    'ks_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ks_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'ks_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'ks_maplebark': pk.make_ramp(['#1E1A2A', '#443C44', '#70665F', '#A0948A', '#CEC2AC', '#F4ECD6']),
    'ks_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ks_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'ks_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ks_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ks_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('ks_fluffnoon', 'ks_cloudhill', 'ks_aegeansky', 'ks_icemorning',)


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


ROCK, GRASS = 'ks_marblestone', 'ks_shortgrass'
FAR = 38
FOOT = 59


def ground(T, art):
    if art:
        T.put(YY < FAR, 'ks_icemorning', whole(np.interp(YY, (0, 14, 30, 37), (1.2, 2.2, 4.6, 6.6)), 4))
    else:
        T.put(YY < FAR, 'ks_aegeansky', whole(np.interp(YY, (0, 12, 25, 31, 37), (0, .3, 1.0, 2.4, 4.4)), 4))
    hill = 35.4 + 1.3 * np.sin(XX * .11 + 1.2) + .7 * np.sin(XX * .31)
    T.put((YY >= hill) & (YY < FAR), 'ks_cloudhill', 3.4)
    g = 4.7 - .9 * np.interp(YY, (FAR, 63), (0, 1)) + 1.1 * (vn(XX, YY * 2.2, 4.0, 12) - .5)
    T.put(YY >= FAR, GRASS, whole(g, 2))


# ---- the stones: middle, half width, half height above and below the middle, foot row
def stone(T, cx, cy, rx, up, low, foot, beds, dim=0.0, lean=None):
    u, v = (XX + .5 - cx) / rx, (YY + .5 - cy) / np.where(YY + .5 < cy, up, low)
    r = np.abs(u) ** (2.2 if rx > 5 else 2 if rx > 4 else 2.8) + np.abs(v) ** (2.2 if rx > 5 else 2 if rx > 4 else 2.8)
    if lean:    # above the middle an outline of its own, (middle, exponent), that meets the lower half at the widest row
        c, e = lean
        edge = c + (cx + rx - c) * np.clip(1 - np.clip(-v, 0, 1) ** e, 0, 1) ** (1 / e)
        round_ = np.clip((XX + .5 - np.minimum(cx, edge - 14)) / (edge - np.minimum(cx, edge - 14)), -1, 1) * np.sqrt(np.clip(1 - v * v, 0, 1))
        inside = (XX + .5 < edge) & (v > -1)
        r = np.where(v < 0, np.where(inside, np.minimum(1, round_ ** 2 + v * v), 2), r)
        u = np.where(v < 0, round_, u)
    on = (r <= 1) & (YY <= foot)
    z = np.sqrt(np.clip(1 - r, 0, 1))
    s = 4.3 + 2.9 * (-.4 * u - .55 * v + .6 * z)
    h = YY + .5 - .2 * z * (YY + .5 - FAR) * (low / 16) + .5 * (vn(XX, 0 * XX, 7, 3) - .5)   # beds: level all round, so they bend with the eye's height
    for i, b in enumerate(beds):
        s = np.where(h > b, s + (.5 if i % 2 else -.5), s)
        s = np.where(np.abs(h - b) < .5, s - 1.3, s)
    T.put(on, ROCK, whole(np.clip(s + .8 * (vn(XX, YY, 2.0, 7) - .5) - dim, 1.4, 8.2), 2))
    return on


CRACKS = ((18, 38), (18, 39), (17, 40), (17, 41)), ((27, 49), (26, 50), (26, 51)), ((6, 43), (7, 44), (7, 45), (6, 46))
LICHEN = (9, 34), (10, 34), (10, 35), (12, 35), (23, 43), (24, 44), (3, 50), (4, 51)


def big(T, art):
    """The biggest. Below row 45 it is the same in both versions; on the face its top stops under the date."""
    T.lift(((XX - 8) / 38) ** 2 + ((YY - 59.4) / 2.4) ** 2 < 1, -1.7)
    if art:
        on = stone(T, 3, 45, 32, 33, 16, FOOT, (19, 25.5, 30, 37, 41, 47.5, 52, 56), .3)
    else:
        on = stone(T, 3, 45, 32, 26, 16, FOOT, (24, 29, 33.5, 37, 41.5, 47.5, 52, 56), 0, (-17, 2))
    for c in CRACKS:
        for x, y in c:
            T.lift((XX == x) & (YY == y) & on, -1.8)
    bright = on & (np.abs(XX - 24) <= 3) & (np.abs(YY - 55.5) <= 2)     # light thrown back from the grass, behind the girl's hands
    T.lift(bright, np.where(np.abs(XX - 24) == 3, 1, 2))
    for x, y in LICHEN:
        T.dot(x, y, 'ks_fluffnoon', 5.6 - (x > 20))
    return on


#      the others: far ones on the horizon, one half way
MARBLES = (59.6, 38, 3.4, 3.3, 3, 40, .3), (50.6, 37.4, 2.4, 1.3, 1.9, 38, .6), (41, 37.4, 2, 1.3, 1.8, 38, .8)
NEAR = 58.5, 59.6, 4.5, 3.4, 3.4, 62, 0


def marbles(T, some):
    for cx, cy, rx, up, low, foot, dim in some:
        T.lift(((XX - cx - 1) / (rx + 1)) ** 2 + ((YY - foot) / 1.2) ** 2 < 1, -1.5)
        stone(T, cx, cy, rx, up, low, foot, (cy - .4, cy + 1.8) if rx > 4 else (cy + .3,) if rx > 3 else (), dim)


# ---- the three. Letters: h hair, i its shade, s skin, n nose, e eye, o shirt, t trousers, T far leg, l bare leg, L the far one, k shoe, K far shoe;
# arms are read by the build: A sleeve, a bare, H hand, and G the hand's second pixel
def who(skin, step, hair, tone, shirt, st, legs, lt):
    return dict(s=(skin, step), n=(skin, step - .3), e=('ks_hair', .2), h=(hair, tone), i=(hair, tone - 1.2), o=(shirt, st), t=(legs, lt), T=(legs, lt - 1), l=(skin, step - .3), L=(skin, step - 1.1),
                k=('ks_hair', 2.2), K=('ks_hair', 3.0), A=(shirt, st - 1.3), a=(skin, step), H=(skin, step + .4), G=(skin, step + .4))


GIRL = who('ks_skincoffee', 4.7, 'ks_hair', .6, 'ks_cloth_yellow', 6.2, 'ks_denim', 4)
BOY = who('ks_skinlight', 5.4, 'ks_straw', 5.4, 'ks_shirtblue', 4, 'ks_dog', 3)
GRAN = who('ks_skincoffee', 4.7, 'ks_hair', 9.6, 'ks_coral', 5, 'ks_denim', 3)

G_PUSH = ['.....hhhhhh..', '....hhhhhhhh.', '.....seshhh..', '....nssshhhh.', 'G....ssshhh..', 'HaaAAooooo...', '.....ooooo...', '......ooott..', '......tttttl.', '......ll...ll', '.....kk....KK']
G_SLIP = G_PUSH[:9] + ['......ll....ll', '.....kk.....KK']
G_HEAD = ['.hhhhhh...', 'hhhhhhhh..', '.hhhses...', 'hhhhsssn..', '.hhssss...']
G_LOOK = ['.' + r for r in G_HEAD[:4]] + ['G' + G_HEAD[4]] + G_PUSH[5:]
G_CHEER = ['...hhhhhh.....', '..hhhhhhhh....', 'GH.hhhses...HG', '.a.hhhsssn..a.', '..a.hssss..a..', '...AAooooAA...', '.....oooo.....', '.....oooo.....', '.....tttt.....', '.....l..L.....', '.....kk.KK....']
G_HIPS = G_HEAD + ['.AAooooAA.', '.a.oooo.a.', '.aHooooHa.', '...tttt...', '...l..L...', '...kk.KK..']

B_PUSH = ['.....hhhh.....', '....hhhhhh....', '.....sshhh....', '.....seshh....', 'G...nssshi....', 'Ha...ssss.....', '.aaAAooooo....', '.....oooooo...', '......ooooo...', '.......ttttt..', '.......tt.ttt.', '.......l....ll', '......kk....KK']
B_SLIP = B_PUSH[:11] + ['.......l.....ll', '......kk.....KK']
B_HEAD = ['....hhhh....', '...hhhhhh...', '...hhhss....', '...hhses....', '...ihsssn...', '....ssss....']
B_CHEER = ['......hhhh......', '.....hhhhhh.....', '.....hhhss......', 'GH...hhses....HG', '..a..ihsssn..a..', '..a...ssss...a..', '...aAAooooAAa...', '......oooo......', '......oooo......', '......tttt......', '......tttt......', '......l..L......', '......kk.KK.....']
B_ARM = ['....Aooo....', '....Aooo....', '...aaooo....', '...atttt....', '...Htttt....']
B_LEGS = ['...ll..LL...', '..kk....KK..'], ['....lL......', '....kkK.....']
B_WAVE = ['....hhhh......', '...hhhhhh.....', '...hhhss......', '...hhses....HG', '...ihsssn..a..', '....ssss...a..', '....AoooAAa...'] + B_ARM[1:]

N_HEAD = ['....hhhh....', '...hhhhhh...', '...hhhsss...', '...hhsses...', '...ihssssn..', '....sssss...', '.....ss.....']
N_PUSH = ['...hhhh......', '..hhhhhh.....', '..hhhsss.....', '..hhsses.....', '..ihssssn....', '...sssss.....', '..Aooo.......', '..Aoooo......', '.aaoooo......', '.a..oooo.....', '.a..oooo.....', '.HG..tttt....', '.....tttttt..', '......TT.ttt.', '.......TT..tt', '.......KK..kk']
N_CHEER = ['......hhhh......', '.....hhhhhh.....', '.....hhhsss.....', 'GH...hhsses...HG', '.a...ihssssn..a.', '..a...sssss..a..', '..a....ss....a..', '...aAAooooAAa...', '......oooo......', '......oooo......', '......oooo......', '......oooo......', '......tttt......', '......tttt......', '......tt.TT.....', '......tt.TT.....', '......kk.KKK....']
N_ARM = ['...Aoooo....', '...Aoooo....', '..aaoooo....', '..a.oooo....', '..a.oooo....', '..HGtttt....', '....tttt....']
N_LEGS = ['...ttt.TT...', '...tt...TT..', '..kkk...KKK.'], ['....ttT.....', '....ttT.....', '....kkkK....']
N_WAVE = ['....hhhh......', '...hhhhhh.....', '...hhhsss.....', '...hhsses...HG', '...ihssssn..a.', '....sssss..a..', '.....ss....a..', '...AooooAAa...'] + N_ARM[1:]


def strain(rows, head):
    """The shiver of somebody who pushes with all their might: the head goes one column toward the stone, the arms stay."""
    out = []
    for r in rows[:head]:
        k = max((i for i, c in enumerate(r) if c in 'GHaA'), default=-1) + 1 if r[0] in 'GH.' and set(r[:3]) & set('GHaA') else 0
        out.append(r[:k] + (r[k + 1:] if r[k] == '.' else r[k:-1]) + '.')
    return out + rows[head:]


# ---- the tumbleweed: an open tangle of bent twigs, turned a quarter a pose; the light stays at its upper left
WEED = ['..xxxx.', '.x..x.x', 'x.xxx.x', 'xx..xx.', 'x.xx..x', '.x.x.xx', '..xxxx.']
TWIG = {'b': ('ks_hair', 6.2), 'c': ('ks_dog', 5.8), 'd': ('ks_hair', 4.8)}
OUT, PACE, TRACK = 13, 3.4, 46
HOPS = 4, 6, 6, 6, 5, 4, 4, 0, 1, 0, 1       # it is in the air over the boy's head when it comes out


def weed(T, p):
    """It comes out from behind the big stone at pose OUT and rolls off to the right in small hops."""
    x = 30 + PACE * (p - OUT)
    if not 0 <= p - OUT <= 10:
        return
    hop = HOPS[p - OUT]
    T.lift((np.abs(XX - x - 3) < 3) & (YY == TRACK + 1) & (x + 0 * XX > 30), -1.2)
    turned = np.rot90(np.array([list(r) for r in WEED]), -(p - OUT) % 4)
    rows = [''.join('.' if c == '.' else 'c' if i + j < 5 else 'b' if i + j < 9 else 'd' for j, c in enumerate(row)) for i, row in enumerate(turned)]
    T.sprite(rows, x, TRACK - hop, TWIG)


# ---- the story, pose by pose (32 poses)
SLIP = 4, 11, 14, 30       # a foot slides back a column and is set again
GIRL_AT = 24, 62
BOY_IN = {1: 58, 2: 54, 3: 49, 4: 44, 5: 40, 6: 39}
BOY_OUT = {23: 43, 24: 47, 25: 50, 26: 54, 27: 58}
GRAN_IN = {6: -6, 7: -2, 8: 2, 9: 6}
GRAN_OUT = {24: 3, 25: -2, 26: -6}


def girl(T, p):
    x, y = GIRL_AT
    if p >= 28 or p <= 16:
        T.sprite(G_SLIP if p in SLIP else strain(G_PUSH, 5) if p % 2 else G_PUSH, x, y, GIRL)
    elif p == 17:
        T.sprite(G_LOOK, x, y, GIRL)
    elif p <= 24:
        T.sprite(G_CHEER, x, y - (p in (19, 21)), GIRL)
    else:
        T.sprite(G_HIPS, x + 2, y, GIRL, flip=p >= 26)


def boy(T, p):
    if p in BOY_IN:
        T.sprite(B_HEAD + B_ARM + B_LEGS[p % 2], BOY_IN[p], 55, BOY, flip=True)
    elif 7 <= p <= 17:
        T.sprite(B_SLIP if p in SLIP else strain(B_PUSH, 6) if p % 2 == 0 else B_PUSH, 34, 55, BOY)
    elif 18 <= p <= 22:
        T.sprite(B_CHEER, 37, 55 - (p in (20, 22)), BOY)
    elif p in BOY_OUT:
        T.sprite((B_WAVE if p < 26 else B_HEAD + B_ARM) + B_LEGS[p % 2], BOY_OUT[p], 55, BOY)


def gran(T, p):
    if p in GRAN_IN:
        T.sprite(N_HEAD + N_ARM + N_LEGS[p % 2], GRAN_IN[p], 62, GRAN)
    elif 10 <= p <= 15:
        T.sprite(strain(N_PUSH, 6) if p % 2 else N_PUSH, 7, 62, GRAN)
    elif 16 <= p <= 21:
        T.sprite(N_CHEER, 5, 62, GRAN)
    elif p in (22, 23):
        T.sprite(N_WAVE + N_LEGS[1], 7, 62, GRAN)
    elif p in GRAN_OUT:
        T.sprite(N_HEAD + N_ARM + N_LEGS[p % 2], GRAN_OUT[p], 62, GRAN, flip=True)


def people(p, art):
    T = Tones()
    ground(T, art)
    marbles(T, MARBLES)
    weed(T, p)
    big(T, art)
    boy(T, p)
    marbles(T, (NEAR,))
    girl(T, p)
    gran(T, p)
    return T


def scene(p, art):
    im = np.zeros((N, N, 3))
    people(p, art).lay(im)
    return im


# ---- what this picture must keep, or the build stops
def keep():
    for name, long, arms in (('girl', 5, ((G_PUSH, 1), (G_SLIP, 1), (G_LOOK, 1), (G_CHEER, 2), (G_HIPS, 2), (strain(G_PUSH, 5), 1))),
                             ('boy', 6, ((B_PUSH, 1), (B_SLIP, 1), (B_CHEER, 2), (B_ARM, 1), (B_WAVE, 2), (strain(B_PUSH, 6), 1))),
                             ('grandmother', 7, ((N_PUSH, 1), (N_CHEER, 2), (N_ARM, 1), (N_WAVE, 2), (strain(N_PUSH, 6), 1)))):
        for i, (rows, k) in enumerate(arms):
            n = sum(c in 'AaH' for r in rows for c in r)
            if n != long * k:
                raise ValueError(f'{name}, drawing {i}: {k} arm(s) of {long} px wanted, {n} px drawn')
    for art in (False, True):
        bare = Tones()
        rock = big(bare, art)
        for p in range(BEATS):
            T = people(p, art)
            seen = rock & (T.name == T.index(ROCK))
            if (T.step != bare.step)[seen].any() or (rock & ~seen & (XX > 26) & (YY < 48)).sum() > 3:
                raise ValueError(f'pose {p}: the big stone is not the same')
            for on, x, y in ((p <= 17 or p >= 28, GIRL_AT[0], GIRL_AT[1] - 5), (7 <= p <= 17, 34, 47)):
                if on and not rock[y - 1:y + 2, x - 1:x + 1].any():
                    raise ValueError(f'pose {p}: a hand at {x}, {y} is off the stone')


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'almost')


if __name__ == '__main__':
    keep()
    skies = {'the deep morning sky': [(y, pk.shade('ks_aegeansky', s)) for y, s in ((0, 0), (12, .3), (24, 1.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
