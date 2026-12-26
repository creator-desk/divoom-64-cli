"""lunch-break-fishing: one of the Sweden series, for 24 June 2028. Noon in the middle of Stockholm: an office worker fishes from the quay in the lunch break with two square tins beside her on the wall, a sandwich in one and worms in the other; eyes on the float, she lifts a worm to her open mouth, stops just in time, and very slowly puts the lid back on. For a 64x64 LED panel.

The picture. High summer sun. Green water rushes across the picture in long pale streaks, under a low bridge of grey stone with two unlike arches, one of them cut by the edge. Behind it stands a row of plain house fronts in ochre and rust, unlike in height, with small dark windows. In front, on a deep sunny stone wall, sits a woman of thirty-five: a copper red bob to the chin, tan, a white shirt with the sleeves rolled to the elbow, a loose blue scarf, dark trousers. Her feet stand almost on the paving; the river runs past the end of the wall, not under her. The rod goes from her far hand up and out, the line down to a red and white float. Beside her stand two flat square tins of one make, steel blue with a small clasp, each with its lid leaning at its side: a sandwich cut in two triangles in the far one, brown soil level with the rim in the near one and two pink worms that hang out over its blue front. A gull stands at the far end.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She watches the float; one worm wriggles. The near hand leaves the rod and goes into the nearer tin while her eyes stay on the water. It comes out with a worm and carries it to her mouth, which opens for the bite, her chin a little up. Just short of it the hand stops, for nine frames, with the worm hanging from finger and thumb and curling its end; for the last six of them she looks at it. The worm never touches her. Eyes on the water again she lays it back, then turns to the tins and lowers the lid, step by step, until it is on; the worms draw in under it. Her hand stays on it. She looks at us with wide eyes and a straight mouth, and then with a small smile. The gull looks from the worm to her and back.

How the loop closes. Her eyes go back to the float, and the same hand lifts the lid off and leans it at the tin's side again, because the next bait has to come from there. The hand goes back to the rod, and both tins are open side by side as at the start. Nothing is eaten, nothing is lost.

The face. Clock and date stand on one even noon sky, a deep teal blue; roofs begin under row 25, and nothing moves above row 28 between columns 10 and 54. In the art version houses, bridge and far quay stand eight rows higher, so that the houses get their four floors and the river its width.

Facts, each from a page or document that was read. City of Stockholm, page on fishing: the law on fishing with hand gear holds in Lake Mälaren, Stockholms ström and Saltsjön; everybody may fish there with spinning rod, jig or angling rod, foreign citizens too; in summer it is mostly bream and other whitefish that are found in the current; there are quays suited to it in several places. Visit Stockholm: anglers stand in rows along the quays in the centre. City of Stockholm, local action programme for Riddarfjärden and Norrström: almost all the outflow of Mälaren passes here into Saltsjön, let through by sluice gates, and angling is popular; one could see 4.1 m down in Riddarfjärden in 2020. City of Stockholm, quay strategy of 2022: the draining of Mälaren gives running water in this area, and quays differ in height. Naturkartan, page on Norrström: no permit is needed, fishing is forbidden close to the gates, and one should mind the high edges of the quays. Decathlon, round bait boxes: 8, 10 and 13 cm across, 3 to 9 cm high.

Not found in a source of that kind: the height of the quay above the water in metres, and the colour of the water. The green is the plan's.

Sizes. About 14 px to the metre for her: 20 px from hair to shoe, sitting. The tins are 11 px wide and 5 high, 0.8 m, about four times life, because a tin in scale would be a dot and the joke lies in the tins; sandwich and worms are enlarged with them. The gull is 8 px high, about one and a half times life. The rod is 15 px or 1.1 m, shorter than life, so that tip, line and float are all in the picture. The houses and the bridge are far off and in no scale with her.

Where it departs from life. No real bridge, quay or house is meant, and no palace, tower or spire stands in the skyline. The river runs from right to left, as it does for somebody who stands on the north side and looks south. The two tins lie closer together than anyone sensible would put them.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lunch-break-fishing'
FRAMES, SPEED = 48, 200
META = {"title": "The Wrong Tin", "category": "cartoon",
        "description": "Noon in the middle of Stockholm, and green water rushes under the bridge. Lunch break: an office worker fishes from the quay, two blue tins beside her on the sunny wall. One holds a sandwich. The other holds the bait. Her eyes are on the float, her hand goes to a tin and up to her mouth, and stops just in time. Very slowly the lid goes back on. The gull saw it all. "
                       "#sweden #stockholm #fishing #lunch #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'sv_cityrush': pk.make_ramp(['#08302E', '#165A4C', '#3E8E70', '#88C096', '#CEE4C0', '#F8FFF0']),
    'sv_noonteal': pk.make_ramp(['#0A3A58', '#1C6A8E', '#4A9CBC', '#8CC8D4', '#CCE6DE', '#F6FAEC']),
    'sv_lunchtin': pk.make_ramp(['#14263E', '#2A4A74', '#4674A8', '#7AA4CC', '#BAD4E6', '#F2F9FB']),
    'sv_earthworm': pk.make_ramp(['#4A0C30', '#8E1A4C', '#D03470', '#F0709A', '#FAB4C6', '#FFECF0']),
    'sv_copperhair': pk.make_ramp(['#3E1A20', '#7A3022', '#B4522A', '#D98044', '#F2B47A', '#FFE6C4']),
    'sv_softrose': pk.make_ramp(['#4E2032', '#8C3E48', '#BC6460', '#DC9280', '#F2C0A6', '#FFEADA']),
    # ---- carried over through Kansas's opener from earlier series, colours unchanged
    'sv_junecrown': pk.make_ramp(['#08302C', '#155036', '#2F7E34', '#6CB038', '#B4DA5C', '#F2FAB8']),
    'sv_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'sv_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'sv_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'sv_loafcrust': pk.make_ramp(['#562E1A', '#965A2A', '#CC9048', '#EABE7C', '#FAE2B8', '#FFFCF0']),
    'sv_vatred': pk.make_ramp(['#3C0C1C', '#7A1A22', '#B83428', '#E2624A', '#F8A48A', '#FFE4D6']),
    'sv_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'sv_wallochre': pk.make_ramp(['#4A2848', '#8A4838', '#CA8430', '#EEB44E', '#FADA8C', '#FFF4D0']),
    'sv_plasterochre': pk.make_ramp(['#503050', '#8E5650', '#C88844', '#E6B25C', '#F8D890', '#FFF2CC']),
    'sv_plasterbrick': pk.make_ramp(['#3E1E40', '#74344A', '#AE4E44', '#D67A56', '#F2AE84', '#FEDFC0']),
    'sv_plastercream': pk.make_ramp(['#5A4A74', '#967E98', '#C8ACA6', '#E6D0B2', '#F8E8C8', '#FFF9EA']),
    'sv_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'sv_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sv_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'sv_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sv_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sv_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sv_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sv_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'sv_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'sv_earth': pk.make_ramp(['#1A1218', '#38262A', '#5C4034', '#866046', '#B48E68', '#E4C8A0']),
    'sv_whitestone': pk.make_ramp(['#5A6480', '#828A9C', '#ACAEB2', '#D0CCC2', '#EAE2D0', '#FCF6E6']),
    'sv_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('sv_cityrush', 'sv_junecrown', 'sv_limewall', 'sv_icemorning', 'sv_slate',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


SKY, WATER, STONE, WALL = 'sv_noonteal', 'sv_cityrush', 'sv_whitestone', 'sv_greystone'
FAR, EDGE, FRONT, STEP = 39, 44, 55, 60      # rows: the river's far side, the wall's back and front edge, the paving
END = 54                                                # the wall's last column; past it the river
FOOD, WORMS, TIN_FOOT = 9, 24, 54

#      the story, pose by pose
ARM = {0: 'rod', 3: 'out', 4: 'in', 6: 'up', 7: 'chest', 8: 'mouth', 14: 'chest', 15: 'up', 16: 'in', 18: 'lid3', 19: 'lid2', 20: 'lid1', 22: 'lid0', 28: 'lid1', 29: 'lid2', 30: 'out'}
LID = {0: 4, 18: 3, 19: 2, 20: 1, 22: 0, 28: 1, 29: 2, 30: 4}
HEAD = {0: 'float', 7: 'open', 10: 'down', 14: 'float', 18: 'tin', 24: 'wide', 26: 'smile', 28: 'float'}
GULL = {0: 0, 11: 1, 18: 0}      # 1: the head turned from the worm to her
FLOAT = {0: 0, 2: 1, 5: 0, 26: 1, 29: 0}
SWAYS = {0: 0, 2: 1, 4: 0, 9: 1, 11: 0, 13: 1, 14: 0, 17: 1, 19: 0}


def front(x0, x1, top, foot, name, step, win, roof, T, art):
    """One plain house front: an even wall, a dark roof line, rows of small windows without bars."""
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot)
    T.put(on, name, step)
    T.put(on & (XX == x1), name, step - .8)
    T.put((XX >= x0) & (XX <= x1) & (YY < top) & (YY >= top - 1 - art), 'sv_slate', roof)
    for y in range(top + 2, foot - 1, 5 if art else 3):
        for x in win:
            T.put((XX == x) & (YY >= y) & (YY < y + 1 + art), 'sv_slate', 2.2)


#      house fronts: columns, how much lower than the highest, wall, step, windows, roof
HOUSES = [(0, 8, 0, 'sv_plasterochre', 4.6, (2, 5), 3), (9, 17, 2, 'sv_cloth_rust', 4.8, (11, 14), 2.4), (18, 28, 1, 'sv_wallochre', 4.8, (20, 23, 26), 3),
          (29, 36, 3, 'sv_plastercream', 5, (31, 34), 2.4), (37, 46, 1, 'sv_cloth_rust', 4.4, (39, 42, 45), 3), (47, 55, 2, 'sv_plasterochre', 5, (49, 52), 2.4), (56, 63, 0, 'sv_plasterbrick', 4.8, (58, 61), 3)]


def town(T, art, up):
    """Sky, the row of houses, the quay wall under them and the bridge that joins it; `up`: how far all of it stands higher than on the face."""
    T.put(YY < FAR - up, SKY, whole(np.interp(YY, (0, 8, 18), (2.5, 3.4, 4.75)) if art else np.interp(YY, (0, 25, 34), (.5, .5, 4)), 4))
    for x0, x1, t, name, step, win, roof in HOUSES:
        front(x0, x1, 6 + 2 * t if art else 27 + (t + 1) // 2, FAR - up - 5, name, step, win, roof, T, art)
    y = YY + up
    T.put((y > FAR - 5) & (y < FAR), STONE, whole(3.6 + .8 * (vn(XX * .7, YY, 2.4, 6) - .5), 2))
    T.put(y == FAR - 4, STONE, 5.4)
    top = FAR - 7 + (np.abs(XX - 17) > 9) + (np.abs(XX - 17) > 16)
    on = (XX <= 35) & (y >= top) & (y <= FAR)
    big = ((XX - 21) / 8) ** 2 + ((y - FAR - .6) / 5.4) ** 2 < 1
    small = ((XX - 2) / 6.4) ** 2 + ((y - FAR - .6) / 4) ** 2 < 1
    T.put(on, STONE, whole(5.4 + .9 * (vn(XX, YY * 1.5, 2.4, 3) - .5), 1))
    T.put(on & (y == top), STONE, 8)
    T.put(on & (y == top + 1), STONE, 6.4)
    T.put(on & (big | small), WATER, whole(np.interp(y, (FAR - 5, FAR), (.6, 2)), 1))


def river(T, p, up):
    T.put(YY >= FAR - up, WATER, whole(np.interp(YY, (FAR - up, 47, 63), (3.2, 4, 3.4)), 2))
    for y in range(FAR - up + 1, 64):
        n, v = ((32, 3), (64, 4), (32, 2), (64, 6), (32, 3))[y * 7 % 5]
        a = (XX + v * p + y * 23) % n
        L = 4 + y * 5 % 9
        a = np.where((XX > 56) & (YY > 39) & (YY < 57), n - 11, a)      # smooth water round line and float: a pale streak across the line is a cross
        T.put((YY == y) & (a < L), WATER, 8.4 if y % 3 == 1 else 5.4)
        T.put((YY == y) & (a > n - 10) & (a < n - 3), WATER, 2.8)


def quay(T):
    top = (YY >= EDGE) & (YY < FRONT) & (XX <= END)
    T.put(top, WALL, whole(7 + .5 * (vn(XX, YY * 2, 4, 8) - .5), 2))
    T.put(top & (YY == EDGE), WALL, 9)
    face = (YY >= FRONT) & (YY < STEP) & (XX <= END)
    T.put(face, WALL, whole(5 + .9 * (vn(XX * .6, YY, 3, 4) - .5), 2))
    T.put(face & (YY == FRONT), WALL, 5.4)
    for x in (12, 31):
        T.put((XX == x) & (YY > FRONT) & (YY < STEP), WALL, 3.4)
    T.put((XX == END) & (YY > EDGE) & (YY < STEP), WALL, 3.6)
    T.put((YY >= STEP) & (XX <= END + 3), WALL, whole(6.2 + .5 * (vn(XX, YY * 2, 4, 2) - .5), 2))
    T.put((YY == STEP) & (XX <= END + 3), WALL, 4)
    T.put((YY > STEP) & (XX == END + 3), WALL, 3.4)


BLUE, PALE, TINBLUE = 'sv_boatblue', 'sv_icemorning', 'sv_lunchtin'
TINW = {'v': (WALL, 4.4), 'R': (TINBLUE, 9), 'B': (TINBLUE, 5.4), 'b': (TINBLUE, 4.4), 'd': (TINBLUE, 2.4), 'k': (TINBLUE, 8), 's': ('sv_earth', 6), 'S': ('sv_earth', 7.4), 'z': ('sv_earth', 4.8),
        'W': ('sv_earthworm', 4), 'C': ('sv_loafcrust', 9), 'c': ('sv_loafcrust', 5), 'g': ('sv_junecrown', 5), 'r': ('sv_vatred', 5)}
TIN = ['RRRRRRRRRRR', 'BBBBBkBBBBb', 'BBBBBkBBBBb', 'BBBBBBBBBBb', 'ddddddddddd']
LIDTOP = ['RRRRRRRRRRR', 'BBBBBBBBBBb']
LEAN = ['R..', 'vB.', 'vB.', 'vvB', 'vvB']      # its upper edge against the tin, the wall in shade under it
LUNCH = ['....cc...cc', '...cCC..cCC', '..cCCC.cCCC', '.cgggg.gggg', 'cCrrrrCrrrr']      # one sandwich cut in two triangles, crust down the slope
SOIL = '.sSszsSszs.'      # flat, level with the rim
#      the row of the lid's upper edge above the rim: 3 to 1 held in the hand and sinking, 0 lies on it; 4: it leans on the tin
LIDS = {3: 5, 2: 4, 1: 2, 0: 1}
#      the two that hang over the front: pixels from the rim down, each with one bend; the second is the lively one
STILL = [(2, 0), (2, 1), (2, 2), (3, 2), (3, 3), (3, 4)]
LIVELY = [[(7, 0), (7, 1), (8, 1), (8, 2), (8, 3)], [(7, 0), (7, 1), (7, 2), (8, 2), (9, 2)]]


def tin(T, x, lid, worms=None):
    """A flat square lunch tin from the side, its foot on the wall. worms: None for the lunch, else (which way the lively one curls, whether one is in her hand)."""
    rim = TIN_FOOT - 4
    if worms is None:
        T.sprite(LUNCH, x, rim - 1, TINW)
    T.sprite(TIN, x, TIN_FOOT, TINW)
    if worms is not None and lid:
        T.sprite([SOIL], x, rim, TINW)
        for worm in [STILL] + ([] if worms[1] else [LIVELY[worms[0]]]):
            for i, j in worm[:{4: 6, 3: 3, 2: 2, 1: 1}[lid]]:      # they draw in as the lid comes down
                T.dot(x + i, rim + j, *TINW['W'])
    if lid == 4:
        T.sprite(LEAN, x + 11, TIN_FOOT, TINW)
    else:
        T.sprite(LIDTOP, x + (lid == 3), rim - LIDS[lid], TINW)


SKIN, SHIRT, PANTS, HAIR, ROSE = 'sv_skinolive', 'sv_limewall', 'sv_denim', 'sv_copperhair', 'sv_softrose'
HER = {'h': (HAIR, 3.4), 'H': (HAIR, 5), 's': (SKIN, 5.4), 'n': (SKIN, 5.4), 'N': (SKIN, 4.4), 'm': (ROSE, 4.5), 'M': (ROSE, 2.5), 'c': (ROSE, 6.8), 'e': ('sv_hair', .4), 'w': ('sv_cloth_white', 9.4), 'q': (SKIN, 5.4),
       'y': (SHIRT, 8.4), 'Y': (SHIRT, 7), 'u': (SHIRT, 5.6), 'v': (SHIRT, 4.8), 'o': ('sv_cloth_yellow', 6), 'b': (BLUE, 4.4), 'B': (BLUE, 3), 't': (PANTS, 3), 'T': (PANTS, 1.8), 'l': (PANTS, 4), 'd': (WALL, 3), 'k': ('sv_hair', 3.4), 'K': ('sv_hair', 2.4)}
#      a copper bob to the chin; in profile one pixel of nose and, a clean row lower, one of mouth
FACE = {'float': ['..hhHHh..', '.hhHHHhh.', '.hhhhhss.', '.hhhsses.', '.hhhsssss', '.hhhssss.', '.hhhsssm.', '..hhsss..'],
        'open': ['..hhHHh..', '.hhHHHhh.', '.hhhhhss.', '.hhhsses.', '.hhhsssss', '.hhhssss.', '.hhhssMM.', '..hhssMM.', '..hhsss..'],
        'down': ['..hhHHh..', '.hhHHHhh.', '.hhhhhss.', '.hhhhsss.', '.hhhssess', '.hhhssss.', '.hhhsssm.', '..hhsss..'],
        'tin': ['.hhHHhh..', 'hhHHhhhh.', 'hhsssshh.', 'hssssssh.', 'hsessesh.', 'hcssssch.', 'hssmmssh.', '.hssssh..'],
        'wide': ['.hhHHhh..', 'hhHHhhhh.', 'hhsssshh.', 'hsessesh.', 'hsessesh.', 'hcssssch.', 'hssmmssh.', '.hssssh..'],
        'smile': ['.hhHHhh..', 'hhHHhhhh.', 'hhsssshh.', 'hsessesh.', 'hssssssh.', 'hcmssmch.', 'hssmmssh.', '.hssssh..']}
TORSO = ['..bbbBb.', '.bbBbbby', 'yyyybbBY', 'yyyyybbY', 'yyyyyBbY', '.yyyyyYu']
TURNED = ['..bbbbbY.', 'yybBbbyYY', 'yyybBbyYY', 'yyyybbyY.', 'yyyyBbyY.', '.yyyyyYu.']      # chest and scarf a step round to the tins
LEGS = ['.tlllllTT..', '.dttlllTTTT', '....ttt.TTT', '....tt...TT', '....tt...TT', '....kkk..KKK']
ARMN = 10


def stair(a, c):
    """Pixels from a to c, each sharing an edge with the next, a excluded."""
    n, out = abs(c[0] - a[0]) + abs(c[1] - a[1]), []
    x, y = a
    for _ in range(n):
        fx = abs(x - a[0]) / max(1, abs(c[0] - a[0])) if x != c[0] else 9
        fy = abs(y - a[1]) / max(1, abs(c[1] - a[1])) if y != c[1] else 9
        if fx <= fy:
            x += 1 if c[0] > x else -1
        else:
            y += 1 if c[1] > y else -1
        out.append((x, y))
    return out


def arm(T, a, e, c, far=False):
    """Shoulder, elbow, hand: ten pixels in every pose, sleeve to the elbow, then skin, the hand a pixel wider."""
    up, low = [a] + stair(a, e), stair(e, c)
    if len(up) + len(low) != ARMN:
        raise ValueError(f'an arm of {len(up) + len(low)} pixels from {a} by {e} to {c}')
    for x, y in up:
        T.dot(x, y + 1, *HER['v'])
    for x, y in up:
        T.dot(x, y, *HER['u' if far else 'y'])
    for x, y in low:
        T.dot(x, y, *HER['N' if far else 's'])


SH = {'rod': (42, 48), 'chest': (43, 48), 'mouth': (46, 48)}      # the shoulder comes along when she reaches forward
REACH = {'rod': ((44, 50), (48, 51)), 'out': ((40, 50), (37, 48)), 'in': ((38, 48), (34, 49)), 'up': ((38, 48), (35, 46)), 'chest': ((42, 50), (46, 48)), 'mouth': ((49, 46), (51, 44)),
         'lid3': ((38, 48), (36, 45)), 'lid2': ((38, 48), (35, 46)), 'lid1': ((39, 49), (35, 48)), 'lid0': ((38, 48), (34, 47))}

#      the worm in her hand, six pixels from the hand's lowest one, one bend
HELD = {'up': [[(0, 2), (0, 3), (0, 4), (1, 4), (1, 5), (1, 6)]], 'chest': [[(2, 1), (3, 1), (3, 2), (3, 3)]],
        'mouth': [[(0, 2), (0, 3), (0, 4), (-1, 4), (-1, 5), (-1, 6)], [(0, 2), (0, 3), (0, 4), (0, 5), (-1, 5), (-2, 5)]]}


def rod(T, p):
    """The rod from her chest up and out, the line from its tip to the float."""
    tip = (62, 39)
    for i in range(53, 63):
        T.dot(i, round(52 + (i - 51) * (tip[1] - 52) / 11), 'sv_honeywood', 7 if i > 54 else 2.4)
    fy = 52 + at_pose(FLOAT, p)
    for y in range(tip[1] + 1, fy):
        T.dot(62 - round((y - tip[1]) / 5), y, PALE, 6)
    T.sprite(['ww', 'rr', 'rr'], 59, fy + 2, {'w': ('sv_cloth_white', 9.4), 'r': ('sv_vatred', 4.6)})


def angler(T, p):
    does, looks = at_pose(ARM, p), at_pose(HEAD, p)
    turned = looks in ('tin', 'wide', 'smile')
    T.sprite(LEGS, 41, 59, HER)
    T.sprite(TURNED if turned else TORSO, 40 if turned else 41, 53, HER)
    T.sprite(FACE[looks], 40, 47, HER)
    arm(T, (46, 50), (46, 52), (53, 52), True)
    rod(T, p)
    T.sprite(['nn', 'nn'], 53, 52, HER)
    a, (e, c) = SH.get(does, (42, 48)), REACH[does]
    arm(T, a, e, c)
    if does in HELD:      # it hangs from finger and thumb, at her mouth its end curling, clear of chin, arm and rod
        for i, j in HELD[does][at_pose(SWAYS, p) if does == 'mouth' else 0]:
            T.dot(c[0] + i, c[1] + j, *TINW['W'])
    T.sprite(['nn', 'nn'], c[0], c[1] + 1, HER)


def gull(T, p):
    w = {'w': ('sv_cloth_white', 9.2), 'g': ('sv_steel', 6), 'G': ('sv_steel', 5), 'k': ('sv_slate', 1), 'o': ('sv_cloth_yellow', 5.6), 'l': ('sv_coral', 5)}
    head = ['.www..', '.wwkw.', '.wwwoo'] if at_pose(GULL, p) == 0 else ['..www.', '.wwwk.', '.wwwwo']
    T.sprite(head + ['.wwww.', 'Gggww.', 'kGgww.', '.l..l.', '.ll.ll'], 2, TIN_FOOT, w)


def scene(p, art):
    T = Tones()
    up = 8 if art else 0
    river(T, p, up)
    town(T, art, up)
    quay(T)
    gull(T, p)
    tin(T, FOOD, 4)
    tin(T, WORMS, at_pose(LID, p), (at_pose(SWAYS, p), at_pose(ARM, p) in ('up', 'chest', 'mouth')))
    angler(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the wrong tin')


if __name__ == '__main__':
    skies = {'noon sky': [(y, pk.shade(SKY, s)) for y, s in ((0, .5), (25, .5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
