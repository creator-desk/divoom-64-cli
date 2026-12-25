"""summer-santa: somebody with a long white beard waters the tomatoes in May, and a deer looks over the fence to ask whether it is time; the Indiana series, for 20 May 2028, on a 64x64 LED panel.

The picture. A warm late morning in the town of Santa Claus, under a high blue sky. A stout person of about 65 in a straw hat with a dark band, a long white beard, a white T-shirt, brick-red shorts to the knee and garden clogs stands on bare earth between two young tomato plants on stakes and a trug of carrots on an upturned box. A low fence of two level boards runs behind; beyond it, whole, a white-tailed doe in her red-brown summer coat on the pasture, and far trees. Nobody says who the gardener is, and nothing in the picture does: no coat, no cap, no sign, no antlers and no red nose.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Water falls on the tomatoes. The doe looks over the fence, her ears go up and one forefoot lifts and taps: is it time? The gardener stops pouring, looks at her, and slowly shakes the head, twice each way, the beard swinging a moment behind. The forefoot comes down, the ears sink to the sides, and then the whole head sinks a little. The gardener puts the can down, takes a carrot from the trug by the root and holds the leaves up to her over the fence; the ears come up again, the leaves go first, then the orange, and the hand is empty. She turns her head away and chews with her eye shut, and the gardener picks up the can.

How the loop closes. She has swallowed, turns back and looks at the gardener, who is watering again: is it time now? She asks every time. The trug holds many carrots, so one more or less is not seen; the hand goes into its near end, where the leaves hide the place.

The face. The light text pair stands on the deep top of the sky, which pales quickly under the date; both figures, the trug and the plants are whole below row 28 and have the same size as in the art version. The art version stands six rows higher, has a lighter sky with thin clouds and a row of lettuces in front.

Facts, each from a page that was read. Indiana Archives and Records Administration: the town, in Spencer County, was refused the name Santa Fe for its post office in 1856 and got this one. Connecticut Department of Energy and Environmental Protection: a white-tailed deer is 39 inches high at the shoulder, its summer coat reddish brown to tan, its tail brown above and white below. Indiana Department of Natural Resources: reddish brown in summer, females about 120 pounds, able to jump more than 8 feet; and feeding wild deer does more harm than good, so please do not copy the last part of this story. Purdue Extension HO-32: tomato plants go out from 15 May at Indianapolis and 20 days earlier in the extreme southwest, carrots are sown from 10 April with the same allowance and need 70 to 75 days, stakes are 7 to 8 feet long. Purdue Consumer Horticulture: the last frost usually falls in mid to late April in southern Indiana. University of Connecticut: carrot tops are a favourite of deer (so she gets the leafy end), carrot roots and tomato plants are rarely damaged.

Sizes. 14.5 px to the metre. The gardener is 25 rows with the hat, 1.72 m; the doe 13 rows to the withers, 0.9 m; the fence 14 rows seen from the gardener's ground and 10 above her own, about 0.7 m, so lower than her shoulder; the tomato plants 8 rows, 0.55 m, one stake a row more and the other cut down among the leaves, because it would be a fifth leg under the doe.

Where it departs from them. A fence of 0.7 m keeps no deer out: she stays outside from good manners. Plants set out at the end of April are seldom half a metre high and never have a red tomato by 20 May; these were raised in large pots, and one fruit is early. The stakes are cut short, because long ones are bars before the fence. Carrots sown outdoors in late March would be ready about ten days later: these come from under glass. The carrot with its leaves is 9 px long, about twice life size, the watering can a third too large.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'summer-santa'
FRAMES, SPEED = 48, 200
META = {"title": "Not Until December", "category": "creative",
        "description": "A warm May morning in the town of Santa Claus, Indiana. Somebody with a long white beard, a straw hat and red shorts is watering the tomatoes. A deer looks over the garden fence, ears forward, one hoof already in the air: is it time? The answer is a slow shake of the head. It is May. But there are carrots in the basket, and she may ask again. "
                       "#indiana #santaclaus #deer #garden #tomatoes #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_youngcorn': pk.make_ramp(['#38241E', '#6A4A2C', '#648A34', '#8CC044', '#C4E27C', '#F4F8D2']),
    'in_bridgeboards': pk.make_ramp(['#221E20', '#484040', '#746A60', '#A0968A', '#CCC4B4', '#F4F0E2']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'in_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'in_whooper': pk.make_ramp(['#5C6888', '#8E9AB2', '#BEC6CE', '#E4E4DE', '#FAF6EA', '#FFFFFC']),
    'in_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'in_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'in_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'in_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'in_tulipred': pk.make_ramp(['#42081E', '#8E1228', '#D8242C', '#F85A44', '#FFA48C', '#FFE2D4']),
    'in_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'in_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'in_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'in_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'in_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'in_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('in_fountainnoon',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan: the row the gardener stands on; everything else hangs on it
FOOT = {False: 61, True: 55}
CX = 25                                                                      # the gardener's middle column

# ---- what happens, pose by pose (32 poses, two to a beat of 600 ms)
#        the gardener: head, columns and rows the trunk leans, left hand (from the middle column, from the foot), right hand
LOOK = {0: 'plants', 4: 'front', 5: 'deer', 8: 'left', 10: 'right', 12: 'left', 14: 'right', 16: 'deer', 18: 'plants', 20: 'basket', 22: 'deer', 28: 'plants'}
#        the beard follows the head one pose later
BEARD = {0: -1, 4: 0, 6: 1, 8: 1, 9: -2, 11: 2, 13: -2, 15: 2, 17: 1, 19: -1, 21: 1, 29: -1}
LEAN = {0: (0, 0), 18: (-1, 1), 20: (1, 0), 21: (0, 0), 24: (1, 0), 25: (2, 0), 27: (0, 0), 28: (-1, 1), 29: (0, 0)}
LEFT = {0: 'pour', 4: 'hold', 18: 'down', 20: 'hip', 28: 'down', 29: 'hold', 30: 'pour'}
RIGHT = {0: 'hip', 20: 'basket', 21: 'lift', 22: 'near', 23: 'offer', 24: 'more', 25: 'last', 27: 'hip'}
CAN = {0: 'tip', 4: 'even', 18: 'ground', 29: 'even', 30: 'tip'}
CARROT = {0: None, 21: 'whole', 24: 'nibbled', 25: 'root', 26: None}
#        the deer: head, near foreleg lifted
DEER = {0: 'look', 2: 'eager', 11: 'unsure', 15: 'sad', 22: 'unsure', 23: 'take', 24: 'bite', 26: 'chew', 27: 'away', 28: 'awaychew', 29: 'away', 30: 'awaychew', 31: 'look'}
HOOF = {0: 0, 3: 1, 6: 0, 7: 1, 13: 0}

SKY = {False: ((0, 0), (12, 0), (25, .2), (31, 2.4), (37, 4.6), (46, 6.4)), True: ((0, 1.2), (12, 2.0), (24, 3.4), (34, 5.2), (42, 6.6))}


def land(T, art):
    """The high blue, three thin clouds, far trees, a pasture, and the garden's bare earth."""
    G = FOOT[art]
    T.put(YY < G, 'in_fountainnoon', whole(np.interp(YY, *zip(*SKY[art])), 4))
    for y, x0, x1 in ((G - 28, 37, 51), (G - 27, 42, 62)) if not art else ((7, 8, 19), (8, 4, 24), (9, 1, 30), (17, 42, 53), (18, 38, 62), (24, 0, 13)):
        T.lift(box(x0, y, x1, y), 1.0)
    top = G - np.interp(XX, (0, 6, 12, 17, 30, 34, 40, 48, 56, 63), (19, 22, 21, 22, 22, 20, 17, 16, 17, 18)) + np.round(2.2 * vn(XX / 3.0, 0 * XX, 1.0, 5) - 1.1) * (np.abs(XX - CX) > 8)
    T.put((YY >= top) & (YY < G), 'in_livewoods', whole(3.0 + 1.6 * (vn(XX / 2.6, YY / 2.0, 1.0, 11) > .55) + 1.0 * (YY - top < 1.5), 2))
    T.put((YY >= G - 13) & (YY < G - 3), 'in_youngleaf', whole(4.6 + .8 * (vn(XX / 4.0, YY, 1.0, 9) > .5), 2))
    T.put(YY >= G - 4, 'in_youngleaf', 3.4)
    T.put(YY >= G - 2, 'in_youngcorn', whole(1.8 + .6 * (vn(XX / 3.0, YY, 1.0, 3) > .6), 2))


def fence(T, art):
    """Two level boards on few posts; the boards pass before the posts."""
    G = FOOT[art]
    for x in (10, 43):
        T.put(box(x, G - 13, x + 1, G - 3), 'in_bridgeboards', 2.4)
    for y in (G - 14, G - 8):
        T.put(YY == y, 'in_bridgeboards', 6.0)
        T.put(YY == y + 1, 'in_bridgeboards', 4.4)
        T.put((YY == y + 1) & (XX % 34 == 10), 'in_bridgeboards', 2.4)


# ---- tomato plants of May: bushy, dark, one stake
VINE = {'k': ('in_honeywood', 3.4), 'd': ('in_youngleaf', .8), 'm': ('in_youngleaf', 2.2), 'l': ('in_youngleaf', 3.8), 'g': ('in_youngleaf', 6.4), 'y': ('in_cloth_yellow', 6.4), 'R': ('in_tulipred', 4.4), 'b': ('in_youngleaf', 1.0)}
PLANT = ['....k....', '.ll.k.ml.', 'lmmdkmmml', '.dmmmmdd.', 'lmmdmgmml', 'mdymmdmmd', '.mmdmmymm', 'lm.dmd.md', '....b....']
PLANT2 = ['.....ll.', '.llkmmm.', 'lmmmmddl', 'mdmgmmmm', '.mmddRmd', 'lmdmmmm.', '.d.bmd..', '...b....']


def plants(T, art):
    G = FOOT[art]
    T.sprite(PLANT, 0, G, VINE)
    T.sprite(PLANT2, 52, G + 2, VINE)


# ---- the trug of carrots on an upturned box
WARE = {'o': ('in_tangerine', 6.2), 'O': ('in_tangerine', 4.4), 'l': ('in_youngleaf', 5.4), 'm': ('in_youngleaf', 2.6), 'w': ('in_honeywood', 3.4), 'x': ('in_honeywood', 2.2), 'c': ('in_bridgeboards', 5.0), 'C': ('in_bridgeboards', 3.6), 'G': ('in_honeywood', .8), 'g': ('in_bridgeboards', 1.2)}
TRUG = ['..l..l...l..', '.lml.ml.lml.', '..mlmmlmm.l.', '..oOGooGoO..', '.oOGooOGoOG.', 'xwwwwwwwwwwx', '.xwwwwwwwwx.', '..xxxxxxxx..', '..cccccccc..', '..CggggggC..', '..cccccccc..', '..CCCCCCCC..']


# ---- the deer, facing left: a doe in her summer coat, whole behind the fence
COAT = {'o': ('in_ginger', 3.6), 'D': ('in_ginger', 2.4), 'L': ('in_ginger', 4.6), 'k': ('in_hair', .4), 'n': ('in_hair', .8), 'w': ('in_hair', 9.6), 'i': ('in_skinlight', 6.0), 'p': ('in_ginger', 4.6), 'h': ('in_hair', 1.2), 'B': ('in_ginger', 3.0), 'b': ('in_ginger', 2.0)}
TRUNK = ['....oLLLLLLLo..', '...oooooooooooo', '...oooooooooooD', '...ooooooooooow', '...oooooooooooD', '....ooooooooooD', '....DwwwwwwooDD', '....o.D....oo.D', '....o.D.....o.D', '....o.D.....o.D', '....o.D.....o.D', '....o.D.....o.D', '....h.h.....h.h']
STEP = ['..ooooooooooooD', '.oo.DwwwwwwooDD', '.h....D....oo.D', '......D.....o.D', '......D.....o.D', '......D.....o.D', '......D.....o.D', '......h.....h.h']      # the near foreleg lifted
HEADS = {'look': ['..........B..BB.', '..........BB.BiB', '..........BBBiiB', '.......ooooBBiB.', '......opkooooB..', '..ooooooooooo...', '.noooooooooo....', '.nwwwooooooo....', '...www.wwoo.....', '.......wwooo....', '........wooo....', '........woooo...', '........ooooo...'],
         'eager': ['........B..BB...', '........BB.BiB..', '........BB.BiB..', '........BB.BiB..', '.......ooooBiB..', '......opkoooB...', '..ooooooooooo...', '.noooooooooo....', '.nwwwooooooo....', '...www.wwoo.....', '.......wwooo....', '........wooo....', '........woooo...', '........ooooo...'],
         'unsure': ['.......oooo.BBB.', '......opkoooBiiB', '..ooooooooooBBB.', '.noooooooooo....', '.nwwwooooooo....', '...www.wwoo.....', '.......wwooo....', '........wooo....', '........woooo...', '........ooooo...'],
         'sad': ['.......oooo.....', '......opkoooBBB.', '....ooooooooBiiB', '..oooooooooo.BBB', '.noooooooooo....', '.nwwwwoooo......', '...www.wwooo....', '........woooo...', '........ooooo...']}


def deer(T, p, art):
    G = FOOT[art] - 4
    x, state = 42, at_pose(DEER, p)
    body = list(TRUNK)
    if at_pose(HOOF, p):
        body[5:] = STEP
    T.sprite(body, x + 5, G, COAT)
    chew, away = 'chew' in state, state.startswith('away')
    rows = list(HEADS['eager' if state in ('take', 'bite', 'chew') else 'look' if away else state])
    if chew:                                                                 # the lower jaw goes round: a column to and fro
        rows[-5] = '..www..wwoo.....'
    shut = {**COAT, 'k': COAT['b'], 'p': COAT['o']} if away or chew else COAT
    if away:                                                                 # turned to look back along her own flank
        T.sprite(rows, x + 4, G - 11, shut, True)
    else:
        T.sprite(rows, x - {'take': 1, 'bite': 3}.get(state, 0), G - 11 + (state in ('take', 'bite')), shut)


# ---- the gardener: hat, face, beard, trunk and legs of one grid eleven columns wide; everything that looks left is the same turned over
MAN = {'S': ('in_straw', 6.6), 'T': ('in_straw', 7.6), 'U': ('in_straw', 4.6), 'b': ('in_hair', 3.0), 'h': ('in_hair', 9.2), 's': ('in_skinlight', 5.4), 'k': ('in_skinlight', 4.4), 'r': ('in_skinlight', 4.6), 'n': ('in_skinlight', 4.8),
       'e': ('in_hair', .6), 'w': ('in_hair', 10), 'g': ('in_hair', 8.6), 'm': ('in_skinlight', 3.0), 't': ('in_whooper', 5.0), 'u': ('in_whooper', 3.8), 'R': ('in_paint_red', 4.4), 'Q': ('in_paint_red', 3.4), 'L': ('in_skinlight', 5.4), 'K': ('in_skinlight', 4.4), 'c': ('in_cloth_plum', 3.0), 'C': ('in_cloth_plum', 4.4)}
HAT = ['...SSSSS...', '..SSSSSSU..', '..bbbbbbb..', 'TTTTTTTTTTU']
FACE = {'side': ['.hhhsssss..', '.hhksssess.', '.hhksssrssn', '.hhhwwwwww.', '..hwwwwmmw.'],
        'low': ['.hhhhssss..', '.hhksssess.', '.hhksssrssn', '.hhhwwwwww.', '..hwwwwmmw.'],
        'front': ['.hhssssshh.', '.hsesssesh.', '.hrssnssrh.', '.hwwwwwwwh.', '..wwwmmww..'],
        'turned': ['.hhhsssssh.', '.hhsesssesh', '.hhrsssnsrh', '.hhwwwwwwwh', '..wwwwmmww.']}
TURN = {'plants': ('low', -1, 0), 'front': ('front', 1, 0), 'deer': ('side', 1, 0), 'basket': ('low', 1, 0), 'left': ('turned', -1, -1), 'right': ('turned', 1, 1)}
WAG = [['..wwwwwww..', '..wwwwwww..', '..wwwwgww..', '...wwgww...', '...ww.w....'], ['..wwwwwww..', '...wwwwww..', '...wwwwgww.', '....wwgww..', '....ww.w...'], ['...wwwwwww.', '....wwwwww.', '....wwwwgww', '.....wwgww.', '.....ww.w..']]
CHEST = ['..ttttttt..', '.ttttttttt.', '.ttttttttt.', '.ttttttttu.', 'ttttttttttu', 'ttttttttttu', 'ttttttttttu', '.uttttttuu.']
LEGS = ['.RRRRRRRRQ.', '.RRRRRRRRQ.', '.RRRRRRRRQ.', '.RRRR.RRRQ.', '..LL...LK..', '..LL...LK..', '..LL...LK..', '.CCc...Ccc.']
BONE = 4.2                                                                   # upper arm and forearm alike, in every pose
#        hands, from the middle column and the foot
HANDS = {'pour': (-11.8, -16.5), 'hold': (-9, -7.6), 'down': (-9, -5.6), 'hip': (-5.5, -9.5), 'basket': (11.5, -10.5), 'lift': (8.5, -12.5), 'near': (8.5, -13.5), 'offer': (9.5, -14.5), 'more': (11.5, -14.5), 'last': (13, -15.5)}
STEEL = {'h': ('in_steel', 2.4), 'A': ('in_steel', 8.4), 'a': ('in_steel', 6.4), 'B': ('in_steel', 4.4), 'w': ('in_steel', 6.0), 'W': ('in_steel', 8.0)}
TIN = {'even': ['.....hhhhh.', 'W...h....h.', 'WW..AAAAAA.', '.wW.AaaaaB.', '..wWAaaaaB.', '...wAaaaaB.', '....aaaaBB.'],
       'tip': ['....hhhhh..', '...h....h..', '...h.AAAh..', '..AAAaaaB..', '...AaaaaB..', '.wwwaaaaB..', 'ww..aaaB...', 'W....aB....']}

#        the carrot from the fist up to the doe: root, then a loose tuft
ROOT = {'whole': ['....m.l.', '...lml.l', '..olllml', '.ooOmll.', '.oO.l.m.'], 'nibbled': ['...l.l', '..oml.', '.ooOm.', '.oO...'], 'root': ['..oo', '.oO.']}


def joint(s, h, side):
    """The elbow between shoulder s and hand h, both bones BONE long, on the given side of the line. A hand out of reach stops the build."""
    d = np.hypot(h[0] - s[0], h[1] - s[1])
    if d > 2 * BONE:
        raise ValueError(f'hand {h} is {d:.1f} from the shoulder {s}, the arm is {2 * BONE:.1f} long')
    k = side * np.sqrt(BONE ** 2 - d * d / 4) / d
    return (s[0] + h[0]) / 2 - (h[1] - s[1]) * k, (s[1] + h[1]) / 2 + (h[0] - s[0]) * k


def arm(T, s, h, side, thumb=True):
    """A short sleeve, a bare forearm two pixels wide and a hand of three."""
    e = joint(s, h, side)
    for t in np.linspace(0, 1, 14):
        x, y = s[0] + (e[0] - s[0]) * t, s[1] + (e[1] - s[1]) * t
        for i in (0, 1):
            for j in (0, 1):
                T.dot(np.floor(x + i), np.floor(y + j), *(MAN['u'] if j else MAN['t']) if t < .8 else MAN['K' if j else 's'])
    for t in np.linspace(0, 1, 14):
        x, y = e[0] + (h[0] - e[0]) * t, e[1] + (h[1] - e[1]) * t
        for i in (0, 1):
            for j in (0, 1):
                T.dot(np.floor(x + i), np.floor(y + j), *MAN['K' if j else 's'])
    for i, j in ((-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1), (0, -1))[:7 if thumb else 6]:
        T.dot(np.floor(h[0]) + i, np.floor(h[1]) + j, 'in_skinlight', 5.8 if j < 1 else 4.8)


def water(T, p, x, y):
    """Three broken arcs of pale blue from the rose down into the leaves."""
    for i, reach in enumerate((0, 1, 2)):
        for k in range(8 - i):
            if (k + 2 * i - 2 * p) % 4 < 2:
                T.dot(x - reach * (.4 + k / 5.0), y + k, 'in_shirtblue', 7.0 - .6 * i)


def gardener(T, p, art):
    G, (dx, dy) = FOOT[art], at_pose(LEAN, p)
    x = CX - 5
    T.sprite(LEGS, x, G, MAN)
    x, G = x + dx, G + dy
    T.sprite(CHEST, x, G - 8, MAN)
    left, right = at_pose(LEFT, p), at_pose(RIGHT, p)
    spot = lambda n, s: (CX + s * HANDS[n][0], FOOT[art] + HANDS[n][1])
    a, b = spot(left, 1), spot(right, -1 if right == 'hip' else 1)
    # the can hangs from the left hand, or stands where it was put down
    tin = at_pose(CAN, p)
    cx, cy = (spot('down', 1) if tin == 'ground' else a)
    T.sprite(TIN['tip' if tin == 'tip' else 'even'], np.floor(cx) - 7, np.floor(cy) + 6 + (tin == 'tip'), STEEL)
    if tin == 'tip':
        water(T, p, np.floor(cx) - 7, np.floor(cy) + 8)
    arm(T, (x + .5, G - 14), a, 1 if left == 'hip' else -1, False)
    held = at_pose(CARROT, p)
    arm(T, (x + 8.5, G - 14), b, -1 if right == 'hip' else 1, right != 'hip' and not held)
    if held:                                                                 # the fist holds the root, the leaves go first
        T.sprite(ROOT[held], np.floor(b[0]), np.floor(b[1]) - 1, WARE)
        T.dot(np.floor(b[0]) + 1, np.floor(b[1]) + 2, *WARE['O'])
    face, way, off = TURN[at_pose(LOOK, p)]
    x += off
    swing = at_pose(BEARD, p)
    beard = WAG[abs(swing)]
    for ox, oy in ((1, 0), (2, 0), (0, 1)):                                  # the beard's soft shade on the shirt, away from the light
        on = Tones().sprite(beard, x - off + ox, G - 11 + oy, MAN, swing < 0) & (YY > (G - 12 if oy else G - 16))
        T.put(on & (T.name == T.index('in_whooper')), 'in_whooper', 3.8)
    T.sprite(beard, x - off, G - 11, MAN, swing < 0)
    T.sprite(FACE[face], x, G - 16, MAN, way < 0)
    T.sprite(HAT, x, G - 21, MAN, way < 0)
    body = np.isin(T.name, [T.index('in_whooper'), T.index('in_skinlight'), T.index('in_hair')]) & (np.abs(XX - CX) < 11)    # no slit one pixel wide between arm and shirt
    T.put(~body & np.roll(body, 1, 1) & np.roll(body, -1, 1) & (YY >= G - 14) & (YY <= G - 8), *MAN['u'])


# ---- on the art version a row of lettuces nearer to us
HEADED = ['...ll.ll.', '.llwwmlwl', 'lmwwlmlmm', 'dmllmmlmd', '.dmmddmd.']
SALAD = {'w': ('in_youngleaf', 6.6), 'l': ('in_youngleaf', 5.2), 'm': ('in_youngleaf', 3.8), 'd': ('in_youngleaf', 1.8)}


def lettuces(T, art):
    if art:
        for i, x in enumerate((-4, 7, 17, 29, 39, 50, 60)):
            T.put(box(x, 63, x + 7, 63), 'in_youngcorn', .6)
            T.sprite(HEADED, x, 62 + (i % 3 == 1), SALAD, i % 2 == 1)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    land(T, art)
    deer(T, p, art)
    fence(T, art)
    plants(T, art)
    T.sprite(TRUG, 32, FOOT[art], WARE)
    gardener(T, p, art)
    lettuces(T, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'not until december')


if __name__ == '__main__':
    skies = {'the high blue': [(y, pk.shade('in_fountainnoon', s)) for y, s in ((0, 0), (24, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
