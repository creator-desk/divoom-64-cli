"""corolla-shade: wild horses doze in the shade under a beach house near Corolla, a breeze rings the wind chime on the deck, and somebody upstairs closes a hand round it until the wind has gone; for the North Carolina series, 2 April 2029, on a 64x64 LED panel.

The picture. A beach house on tall square posts seen from its shaded side at midday, so that the two floors lie one above the other. Upstairs, behind the rail of the deck, stand a woman in a straw sun hat and a white shirt, a small child in red whose shoulder she touches, and, on the open part of the deck against the sky, a man in a green shirt beside a wind chime. Downstairs three small stocky horses stand between the posts: a chestnut with a pale mane that rests a hind leg, a bay mare, and a dark bay that faces the other way. A new light-brown foal lies on its folded legs in front of the mare, head up. Behind them the sand is white with sun; then come dunes with sea oats, a level strip of sea with one line of foam, and the sky.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). All is quiet and the child leans over the rail to look down. A breeze comes: the sea oats bend, the towel on the rail lifts its hem, the tails blow, and the chime begins to swing. The foal's head goes up, then the mare's, then the dark horse's; the child draws back from the rail. The man takes a small step, reaches out and closes his hand round the tubes, so that they hang close together and upright. Now the wind still blows, as oats and towel show, but the chime hangs still. The dark horse dozes off again, the foal lowers its head, the mare hers. The chestnut has slept through all of it.

How the loop closes. The breeze dies down: oats and towel hang as before. Only then does the man let go, and his hand goes back to the rail beside a chime that no longer has a reason to ring. The child leans over again, until the next breeze.

The face. The shaded wall of the house carries clock and date with the light text pair; it is a plain gradient with faint boards, and family, chime and horses all lie below row 28 in the size they have on the art version. The art version is the same drawing six rows higher, with the roof, more sky and a strip of sunlit sand in front.

Facts. From pages that were read: the Corolla Wild Horse Fund says that it is illegal to come within 50 feet of the horses or to feed them, answers the question what to do when horses stand under the house and the cars cannot get out (they will move on in their own time, and the distance still holds), and names 21 March 2025 as the day it announced that year's first foal. Wikipedia on the Banker horse: 13.0 to 14.3 hands, 132 to 150 cm, at the withers, small and compact, mostly brown, bay, dun or chestnut. As a search engine quotes them, not read in full: the Spanish Mustang Foundation gives the Mid-Atlantic strains, Corolla among them, an average of about 13.2 hands; the Fund describes a chestnut mare with a flaxen mane and tail; PetMD and The Horse describe how a horse dozes on its feet with one hind leg at ease; the coastal building fact sheets of FEMA ask for timber piles of at least 8 by 8 inches and describe knee braces at 45 degrees. That the horses stand under the houses for the shade is said by a travel article only. No source was found for the height of the posts or of a foal at rest; both are estimates.

Sizes, at some 6.5 px to the metre. The horses are 9 px high at the withers, 1.38 m, and 13 to 14 px long from tail to nose. The deck is 19 px above the sand, 2.9 m; the front posts are 2 px wide, 0.3 m, a third thicker than a common pile. The grown-ups are 12 px high, the woman with her hat, 11 px without: 1.7 and 1.85 m.

Where it departs from them. The foal is 10 px long and 8 to 9 px high to the tips of its ears, about half as large again as it would be, so that ears, mane and folded legs can be seen. Four front posts and three of the row behind are in view; the fourth of that row stands exactly behind a front one. The child is 9 px, 1.4 m, tall for its age, so that its face clears the rail, and the rail is 5 px, 0.8 m, a little low, for the same reason. The chime is twice its size. The horses stand a few metres behind the front posts and are not drawn smaller for it. The stairs are out of the picture. Nobody goes down, feeds or touches a horse. House, people and horses are our own and copy no real one and no photograph.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'corolla-shade'
FRAMES, SPEED = 48, 200
META = {"title": "The Shade Downstairs", "category": "nature",
        "description": "Midday near Corolla on the northern Outer Banks of North Carolina. Wild horses doze in the cool shade under a beach house on tall posts, a new foal lying in the sand among them, the sea beyond the dunes. A breeze sets the wind chime ringing on the deck, and the foal looks up. Somebody upstairs closes a hand round the chime, and holds it until the wind has gone. "
                       "#northcarolina #wildhorses #foal #beachhouse #pixelart"}
# the series' text pair for shade
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_dunesky': pk.make_ramp(['#123674', '#1C549E', '#3C82C4', '#7EB6DC', '#BEDEE6', '#F4F8EE']),
    'nc_jockeysand': pk.make_ramp(['#64546C', '#987E7C', '#C6A88C', '#E6CCA4', '#F6E4C4', '#FFF8E8']),
    'nc_soundwater': pk.make_ramp(['#123A5C', '#1C6486', '#3E92AA', '#80BEC6', '#BEE0D8', '#F2FAEE']),
    'nc_duneoats': pk.make_ramp(['#2E3E30', '#566634', '#889044', '#BCB864', '#E6DC9C', '#FBF8DA']),
    'nc_ridgeshade': pk.make_ramp(['#10223C', '#20405E', '#3E667E', '#7898A4', '#B8CAC6', '#EEF0E2']),
    'nc_boatplank': pk.make_ramp(['#4E2A24', '#8E5632', '#C88C4E', '#E8BC7C', '#F8E0B0', '#FFF8E2']),
    'nc_underhouse': pk.make_ramp(['#181C2A', '#303448', '#545668', '#887F7C', '#CCB690', '#FAEED0']),
    'nc_horsebay': pk.make_ramp(['#1C1218', '#44241E', '#7A4028', '#B06A3C', '#DEA06A', '#FBE2BA']),
    'nc_horsechestnut': pk.make_ramp(['#3A1A1A', '#7A361E', '#B85E2C', '#E08E4A', '#F8C488', '#FFF0D2']),
    'nc_skinhoney': pk.make_ramp(['#38202A', '#7A4A38', '#BA7E50', '#E4B07A', '#FAD6A8', '#FFF2DA']),
    # ---- carried over through Thailand's opener from earlier series, colours unchanged
    'nc_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'nc_shingle': pk.make_ramp(['#1C2032', '#383E50', '#5E6672', '#8C9290', '#BEBCA8', '#F0E6C6']),
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nc_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nc_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nc_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'nc_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nc_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nc_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('nc_dunesky', 'nc_jockeysand', 'nc_ridgeshade', 'nc_underhouse',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


# ---- the plan of each version. Rows are those of the face; the art version is the same drawing UP rows higher
UP = {True: 6, False: 0}
HORIZON, SHADE, FLOOR = 46, 58, 62                                            # the sea's horizon; the far and the near edge of the shade under the house
FOOT, RAIL = 39, 35                                                           # the row the family's shoes stand on, and the top of the rail
SIDE = 48                                                                     # the last column of the house wall; right of it the deck is open


def at_pose(table, p):
    """The entry of a table {pose: value} that holds at pose p."""
    return table[max(k for k in table if k <= p)]


# ---- the story, by pose. The wind: 0 still, 1 a breath, 2 a breeze
WIND = {0: 0, 5: 1, 7: 2, 21: 1, 24: 0}
SWING = {0: 0, 6: 1, 7: 0, 8: -1, 9: 1, 10: -1, 11: 1, 12: -1, 13: 1, 14: 0}      # the chime's tubes, by columns to the right
HAND = {0: 'rail', 12: 'lift', 14: 'hold', 26: 'lift', 28: 'rail'}            # the man's hand
FOAL_IS = {0: 'rest', 9: 'up', 20: 'rest'}
MARE_IS = {0: 'level', 10: 'alert', 21: 'level'}
DARK_IS = {0: 'doze', 12: 'alert', 19: 'doze'}
LEANS = {0: 1, 9: 0, 29: 1}                                                   # the child leans over the rail to look down at the foal


def lay_down(T, R):
    """Everything painted in R over T."""
    for i, n in enumerate(R.names):
        T.put((R.step >= 0) & (R.name == i), n, R.step)


# ---- the place
def beyond(T, art):
    """Sky, sea, dunes and the hot sand on both sides of the shade."""
    y = YY + UP[art]
    T.put(YY >= 0, 'nc_dunesky', whole(np.interp(y, (0, 14, 30, 40, 46), (1.6, 2.4, 3.8, 5.2, 6.8)), 4))
    if art:
        for x0, x1, row, s in ((8, 25, 1, 1.4), (4, 33, 2, 2.4), (10, 29, 3, 1.4), (50, 60, 8, 1.6), (54, 63, 9, 2.4)):
            T.step[box(x0, row, x1, row)] += s
    T.put(y >= HORIZON, 'nc_soundwater', whole(np.interp(y, (HORIZON, HORIZON + 3), (1.6, 3.4)), 2))
    top = np.round(49.4 + 1.8 * np.sin(XX / 6.5 + 1.2) + 1.0 * np.sin(XX / 2.9))
    T.put(y >= top, 'nc_jockeysand', whole(5.6 - .9 * (vn(XX / 5, y / 1.5, 1.0, 5) > .55) + .8 * (y == top), 2))
    T.put(y >= np.round(53.4 + 1.6 * vn(XX / 7, 0 * XX, 1.0, 9)), 'nc_jockeysand', whole(7.4 - .6 * (vn(XX / 6, y / 1.2, 1.0, 6) > .6), 2))
    shade = (y >= SHADE + (vn(XX / 3, 0 * XX, 1.0, 8) > .6)) & (y <= FLOOR - (vn(XX / 4, 0 * XX, 1.0, 18) > .6))
    T.put(shade, 'nc_underhouse', whole(4.0 - .5 * (vn(XX / 5, y / 1.3, 1.0, 7) > .55), 2))


def foam(T, p, art):
    """One slow line of foam off the beach: it grows from a few pieces to a long level line and sinks again, once a loop."""
    much = .5 - .16 * np.cos(2 * np.pi * (p - 4) / BEATS)
    y = HORIZON + 2 - UP[art]
    on = (YY == y) & (T.name == T.index('nc_soundwater')) & (vn(XX / 5, 0 * XX, 1.0, 33) < much)
    T.put(on, 'nc_soundwater', 7.0)


# sea oats: column, foot, height; the last ones stand in the sun before the house and show on the art version only
OATS = ((12, 49, 3), (15, 49, 4), (17, 50, 3), (29, 48, 3), (32, 48, 4), (44, 51, 3), (56, 49, 3), (59, 49, 4),
        (2, 69, 5), (4, 70, 6), (7, 70, 4), (52, 70, 4), (55, 70, 6), (57, 69, 5))


def oats(T, wind, art, near):
    """Sea oats in tufts: a few blades and one stem with a drooping straw-coloured head, all bent the same way by the wind."""
    for x, y, h in OATS:
        if (y > FLOOR) != near:
            continue
        y -= UP[art]
        for dx, n in ((-1, 2), (1, 1), (2, 2)):
            for j in range(n):
                T.dot(x + dx - (wind > 1 and j > 0), y - j, 'nc_duneoats', 3.4)
        for j in range(h):
            T.dot(x - round((wind + .3) * (j / h) ** 2), y - j, 'nc_duneoats', 7.0 if j > h - 3 else 4.2)


POSTS = ((0, 2, 0), (20, 2, 0), (46, 2, 0), (63, 1, 0), (3, 1, 1), (23, 1, 1), (61, 1, 1))   # first column, width, far row


def posts(T, art, far):
    for x, w, back in POSTS:
        if back == far:
            on = box(x, 42 - UP[art], x + w - 1, (SHADE if back else FLOOR) - UP[art])
            T.put(on, 'nc_underhouse', 3.4 if back else np.where(XX == x, 1.4, 2.6))
    if not far:
        for x, d in ((19, -1), (48, 1)):                                      # short knee braces, each on one side of its post only
            for j in range(3):
                T.dot(x + d * j, 46 - j - UP[art], 'nc_underhouse', 2.0)


def house(T, art):
    y = YY + UP[art]
    wall = (XX <= SIDE) & (y <= FOOT) & (YY >= 16 * art)
    T.put(wall, 'nc_underhouse', whole(np.interp(YY, (0, 12, 25, 31, 39), (1.0, 1.6, 2.4, 3.0, 3.4)) - .25 * (y % 4 == 3), 4))
    T.put(box(SIDE, 16 * art, SIDE, FOOT - UP[art]), 'nc_underhouse', 4.8)
    door = (XX >= 3) & (XX <= 11) & (y >= 27) & (y <= FOOT)
    T.put(door, 'nc_underhouse', 4.4)
    T.put(door & (y > 27) & (XX != 3) & (XX != 8) & (XX != 11), 'nc_ridgeshade', np.where(XX + y * .7 > 32, 2.6, 1.6))
    if art:
        edge = 55 - np.maximum(0, 15 - YY) * .9                               # the roof: a long slope in shade, ridge and eave in the light
        T.put((YY < 16) & (YY >= 6) & (XX <= edge), 'nc_shingle', whole(3.6 + .5 * (YY % 3 == 0) - .5 * (vn(XX / 3, YY / 1.5, 1.0, 21) > .6), 2))
        T.put(((YY == 6) | (YY == 15)) & (XX <= edge), 'nc_shingle', 6.6)
        T.put((YY >= 16) & (YY <= 17) & (XX <= SIDE), 'nc_underhouse', 1.0)
    T.put(box(SIDE + 1, 23 - UP[art], 63, 23 - UP[art]), 'nc_shingle', 7.0)
    T.put(box(SIDE + 1, 24 - UP[art], 63, 25 - UP[art]), 'nc_underhouse', 3.0)
    T.put((y >= 40) & (y <= 43), 'nc_underhouse', np.select([y == 40, y == 41, y == 42], [6.8, 3.6, 2.0], 1.0))


def rail(T, art):
    u = UP[art]
    for x in range(1, 64, 3):
        T.put(box(x, RAIL + 1 - u, x, FOOT - u), 'nc_underhouse', 4.8)
    T.put(box(0, RAIL - u, 63, RAIL - u), 'nc_underhouse', 7.4)


def towel(T, wind, art):
    """A beach towel over the rail; its hem shows the wind."""
    u = UP[art]
    for x in range(14, 20):
        low = 39 - (wind == 2 and x < 17) - (wind > 0 and x < 15)
        T.put(box(x - (wind > 1), 36 - u, x - (wind > 1), low - u), 'nc_cloth_teal', 5.4 + .8 * (x % 3 == 0))
        T.dot(x, RAIL - u, 'nc_cloth_teal', 7.6)


# ---- the horses, facing right. o coat, O its light, d belly, f far legs, k black points, m mane, a ear, e eye, z muzzle
TRUNK = {'stand': ['.OOOOOOOO.',
                   'oooooooooo',
                   'oooooooooo',
                   'oddddddddo',
                   'oof....foo',
                   'k.f....f.k',
                   'k.f....f.k',
                   'k.f....f.k',
                   'k.f....f.k'],
         'rest': ['.OOOOOOOO.',                                                # one hind leg at ease, on the tip of its hoof
                  'oooooooooo',
                  'oooooooooo',
                  'oddddddddo',
                  'oo.f...foo',
                  'o..f...f.k',
                  'k..f...f.k',
                  '.k.f...f.k',
                  '.k.f...f.k']}
HEADS = {'alert': (-4, ['.........aO...',
                        '........mmoeo.',
                        '........mmoooz',
                        '.......mmoo.zz',
                        '.......mmoo...',
                        '.......mooo...']),
         'doze': (-2, ['..........a....',
                       '.........mmoo..',
                       '.......mmmooeo.',
                       '........oooooo.',
                       '........oo.ooz.',
                       '............zz.']),
         'level': (-2, ['..........aO..',
                        '........mmmoeo',
                        '.......mmmoooz',
                        '.......mmoo.zz',
                        '.......oooo...'])}
B, C = 'nc_horsebay', 'nc_horsechestnut'
COATS = {'bay': dict(o=(B, 5.0), O=(B, 6.4), d=(B, 3.6), f=(B, 1.8), k=(B, .4), m=(B, .4), a=(B, 3), e=(B, 0), z=(B, 1.4)),
         'chestnut': dict(o=(C, 3.6), O=(C, 5.0), d=(C, 2.4), f=(C, 1.0), k=(C, 2.0), m=(C, 7.4), a=(C, 3), e=(B, 0), z=(C, 2.0)),
         'dark': dict(o=(B, 3.0), O=(B, 4.2), d=(B, 2.0), f=(B, 1.0), k=(B, .2), m=(B, 0), a=(B, 2), e=(B, 0), z=(B, 5))}


def horse(T, coat, x, foot, head, trunk='stand', left=False, tail=0, slim=0):
    """x: the column of the rump, foot: the row of the hooves. Facing left everything is mirrored about the rump. tail: how far it blows to the left; slim: columns less of barrel."""
    ink, sheet = COATS[coat], TRUNK[trunk]
    top = foot - len(sheet) + 1

    def rows(sheet, first):
        for j, r in enumerate(sheet):
            r = r[:5] + r[5 + slim:]
            for i, ch in enumerate(r):
                if ch in ink:
                    T.dot(x - i if left else x + i, first + j, *ink[ch])
    rows(sheet, top)
    dy, sheet = HEADS[head]
    rows(sheet, top + dy)
    for j in range(6):
        T.dot((x + 1 if left else x - 1) - round(tail * (j / 5) ** .8), top + 1 + j, *ink['m'])


FOAL = {'rest': ['.....a....',
                 '....mmoo..',
                 '...mmooeo.',
                 '...moo.ooo',
                 '.OOooo..zz',
                 'tooooooo..',
                 'toodoookk.',
                 '..ddd.kkkk'],
        'up': ['.....a.a..',
               '.....moo..',
               '....mooeo.',
               '....mooooo',
               '...mmoo.zz',
               '.OOooo....',
               'tooooooo..',
               'toodoookk.',
               '..ddd.kkkk']}


def foal(T, x, foot, how):
    T.sprite(FOAL[how], x, foot, dict(o=(B, 7.0), O=(B, 8.2), d=(B, 5.4), k=(B, 6.0), m=(B, 2.6), t=(B, 2.6), a=(B, 5.0), e=(B, 0 if how == 'up' else 3.0), z=(B, 5.0)))


def herd(T, p, art):
    u, w = UP[art], at_pose(WIND, p)
    for x0, x1, y in ((3, 14, 61), (24, 34, 61), (51, 62, 60), (36, 45, 62)):  # the darkest shade, right under each
        on = box(x0, y - u, x1, y - u)
        T.step[on] = 2.6
    horse(T, 'dark', 61, 59 - u, at_pose(DARK_IS, p), left=True, slim=1, tail=0)
    horse(T, 'chestnut', 4, 60 - u, 'doze', 'rest', tail=min(w, 1))
    horse(T, 'bay', 25, 60 - u, at_pose(MARE_IS, p), slim=1, tail=w)
    foal(T, 35, 62 - u, at_pose(FOAL_IS, p))


# ---- the family. h hair, s skin, n nose, e eye, t T hat, r R D cloth, l legs
def ink(ramp, skin, hair, cloth, tone, dark):
    return dict(s=(ramp, skin), n=(ramp, skin + .4), H=(ramp, skin - 1.0), e=('nc_hair', 0), h=('nc_hair', hair), r=(cloth, tone), R=(cloth, tone + 1), D=(cloth, tone - 1.4), l=('nc_denim', dark), t=('nc_straw', 7.0), T=('nc_straw', 5.0))


WHO = {'woman': ink('nc_skintan', 5.8, 2.4, 'nc_cloth_white', 7.0, 4.0),
       'man': ink('nc_skinhoney', 6.0, .8, 'nc_cloth_green', 5.0, 3.0),
       'child': ink('nc_skinhoney', 6.4, 4.0, 'nc_cloth_red', 4.0, 5.0)}
BODY = {'woman': ['..ttt..',
                  '.TTTTT.',
                  '.hses..',
                  '.hsssn.',
                  '.hsss..',
                  '..rrR..',
                  '..rrR..',
                  '..rrR..',
                  '..rrR..',
                  '..lll..',
                  '..l.l..',
                  '..l.l..'],
        'man': ['.hhhh..',
                '.hsss..',
                '.hses..',
                '.hsssn.',
                '..sss..',
                '.rrrR..',
                '.rrrR..',
                '.rrrR..',
                '.rrrR..',
                '..lll..',
                '..l.l..',
                '..l.l..'],
        'child': ['.hhh..',
                  '.hses.',
                  '.hsss.',
                  '.rrR..',
                  '.rrR..',
                  '.rrR..',
                  '.lll..',
                  '.l.l..',
                  '.l.l..']}
BONE = {'woman': 2.3, 'man': 2.3, 'child': 1.8}
ARMS = {}


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2)) + 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def arm(T, who, a, c, side, hand, skin='H'):
    """An arm in a long sleeve from shoulder a to hand c: two bones, the elbow found, and the hand: pixels beside c."""
    k, b = WHO[who], elbow(a, c, BONE[who], side)
    ARMS.setdefault(who, set()).add((a, c, tuple(round(v, 2) for v in b)))
    for x, y in stroke(a, b) + stroke(b, c):
        T.dot(x, y, *k['D'])
    for dx, dy in ((0, 0),) + hand:
        T.dot(np.floor(c[0] + .5) + dx, np.floor(c[1] + .5) + dy, *k[skin])


def family(T, p, art):
    """All three behind the rail, shoes on the deck. Returns what lies over the rail and the chime: their near arms."""
    f, over, lean, how = FOOT - UP[art], Tones(), at_pose(LEANS, p), at_pose(HAND, p)
    T.sprite(BODY['woman'], 28, f, WHO['woman'])
    T.sprite(BODY['child'][3:], 36, f, WHO['child'])
    T.sprite(BODY['child'][:3], 36 + lean, f - 6, WHO['child'])
    x = 57 - (how == 'hold')                                                  # he takes a small step to the chime, his head stays back from it
    T.sprite(BODY['man'][5:], x, f, WHO['man'], True)
    T.sprite(BODY['man'][:5], 57, f - 7, WHO['man'], True)
    arm(over, 'child', (38, f - 5), (41, f - 4), 1, ((1, 0),))
    arm(over, 'woman', (32, f - 6), (36, f - 6), 1, ((0, 1), (1, 1)), 's')
    c, hand = {'rail': ((58, f - 4), ((-1, 0),)), 'lift': ((56, f - 5), ((0, -1),)), 'hold': ((55, f - 7.6), ((0, 1), (-1, 0), (-2, 0), (-1, -1)))}[how]
    arm(over, 'man', (x + 3, f - 6), c, -1, hand)
    return over


def chime(T, p, art):
    """A wind chime on a long cord: a small disc and three tubes, which swing together, and hang close together and upright when a hand is round them."""
    u, held, s = UP[art], at_pose(HAND, p) == 'hold', at_pose(SWING, p)
    T.put(box(53, 26 - u, 53, 27 - u), 'nc_underhouse', 6)
    T.put(box(51, 28 - u, 55, 28 - u), 'nc_boatplank', 4)
    for x, n in ((51, 4), (53, 5), (55, 3)):
        for j in range(x == 53, n):                                           # the middle one hangs a row lower on its thread
            T.dot((x + 53) // 2 if held else x + round(s * (j + 1) / n), 29 + j - u, 'nc_cloth_white', {51: 8.6, 53: 6.6, 55: 9.2}[x])


def scene(p, art):
    im, T = np.zeros((N, N, 3)), Tones()
    wind = at_pose(WIND, p)
    beyond(T, art)
    foam(T, p, art)
    oats(T, wind, art, False)
    posts(T, art, 1)
    herd(T, p, art)
    house(T, art)
    posts(T, art, 0)
    over = family(T, p, art)
    chime(T, p, art)
    rail(T, art)
    towel(T, wind, art)
    lay_down(T, over)
    oats(T, wind, art, True)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the shade downstairs')


if __name__ == '__main__':
    walls = {'the wall in shade': [(y, pk.shade('nc_underhouse', s)) for y, s in ((0, 1.0), (12, 1.6), (25, 2.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
