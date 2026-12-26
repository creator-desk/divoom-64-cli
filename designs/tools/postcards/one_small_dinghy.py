"""one-small-dinghy: one of the Sweden series, for 22 June 2028. The great staircase of seven locks at Berg on the Göta Canal: huge gates swing shut, the water roars and sinks, people lean on the rail to look, and down in the enormous stone chamber sits one woman in a very small bathing boat with a duck's head, who lifts her glass to them. For a 64x64 LED panel.

The picture. A light grey-blue day in June. At the left two great leaves of dark upright planks behind level beams meet in a flat V, with a walking plank and a white rail on top, and water runs down along the whole seam between them, a flat soft sheet from the top plank to the chamber, with a low broad edge of foam along the foot of the gates. From there to the right edge runs the long wall of the chamber in light warm stone, with moss, a fern in a joint and a ladder; a darker wet band shows how far the water has sunk. Along its top grass, a white rail and five people in bright shirts, fair and brown by turns, looking down at her in profile, each with a small smile in the skin's own darker tone. On the quiet green water a blow-up toy, bright yellow: a duck's round head with one eye and a short orange bill at the bow, a little tail at the stern. In it a woman of sixty, fair and rosy, with short white hair, a wide straw hat with a red band, a striped shirt and a small blue swim vest, her legs in navy trousers and white shoes stretched out to the bow, a tall red drink with a straw in one hand.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The chamber is at its lowest; she lifts her glass to the people above, three of the five bend their heads to look down at her, and the white-haired man waves back from the shoulder nearest her. The water rises in nine steps and the duck with it, the wet band disappears, and when the chamber is full the gates swing open: bright trees and the next water. The redhead, first at the left by the gate, turns to look at the opening and back to her, and the neighbour does the same a beat later. She looks at the open gates too, then at us, shakes her head, smiling, leans back, puts a foot up on the duck's neck and drinks through the straw. The last at the rail lifts a sun hat to her and puts it back, and one turns round to the neighbour. So the huge gates swing shut again for one small duck, the water falls through the gap and sinks by the same nine steps, and on the way down she is already lifting her glass.

How the loop closes. A lock fills and empties, and that is all that happens here: every row the water loses on the way down it gained on the way up, by the same steps, and the duck lies on it all the time. She has the whole canal before her and rides up and down once more because she likes it.

Why these gates. We look at the upper end. The water stands higher behind the gates, so what comes through the gap falls into the chamber, and falls the farther the more the chamber has sunk. The gates open only when both waters are level. The lower gates, where the chamber empties, are behind us and not seen.

The face. Clock and date stand on the deep upper part of the sky, one even grey blue to row 24, which turns pale behind the heads; people, gates, chamber and duck are whole below row 28. In the art version the coping goes up to row 18, and the gates are more than twice as high.

Facts, each from a page or paper that was read. AB Göta Kanalbolag, page on the Carl Johan flight at Berg: seven connected locks, the longest flight on the canal, a rise of 18.8 m between Lake Roxen and the harbour above, built from 1815 to 1818; hydraulic pistons open and close the gates today, which were once worked by hand with gears and wheels; each gate has two hatches for the water; the wood in the gates lasts 35 to 40 years. Linköping University Electronic Press, facts on the canal: 35.63 m between the gates of most locks, gate openings 7.2 to 7.6 m wide. The canal company, guide to locking: always wear a life vest, keep the lines in hand and let them out as the water sinks; its general terms ask for insurance, fenders and engines switched off. The same company does not let canoes pass the locks, for safety; they are carried round. No rule about rubber boats was found, in either sense: that somebody in a bathing duck has a whole lock to herself is this picture's own joke. Sizes of small dinghies: shop pages for boats of 2.3 m give 1.33 to 1.40 m of width and tubes of 36 to 39 cm.

Sizes. One lock of the flight lifts 18.8 m divided by seven, 2.7 m; that is 18 px here in the art version and 9 on the face. At the art's 6.7 px to the metre the duck, 24 px with bill and tail, would be 3.6 m long, against 2.3 m for a small dinghy: it and she are drawn about half as large again, being nearer to us, so that her face can be read. The gates, 26 px wide for 7.2 m or more, are drawn at about half their width, and the heads at the rail are three to four times life size.

Where it departs from life. Nobody would be given a second ride, and nobody would be locked through in a bathing toy: there are no lines, which every boat must have here, no fenders and no lock keeper. The boat would lie farther from the gates. The duck is an ordinary bath duck and nobody here is a real person, and there is no lettering."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'one-small-dinghy'
FRAMES, SPEED = 48, 200
META = {"title": "All This for Me", "category": "cartoon",
        "description": "At Berg on the Göta Canal in Sweden seven locks climb the hill like a staircase. Huge gates, tons of water, a whole row of people at the rail to see which ship is coming through. It is one person in a very small rubber dinghy with a duck's head, and she lifts her glass to them. When she is up again the gates swing open for her. She shakes her head: she would rather have another go. "
                       "#sweden #canal #boat #june #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'sv_locksky': pk.make_ramp(['#2A3E60', '#4E6A90', '#88A4BE', '#B8CAD6', '#DEE8EC', '#FAFDFC']),
    # ---- carried over through Kansas's opener from earlier series, colours unchanged
    'sv_junecrown': pk.make_ramp(['#08302C', '#155036', '#2F7E34', '#6CB038', '#B4DA5C', '#F2FAB8']),
    'sv_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'sv_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'sv_wetlimestone': pk.make_ramp(['#323E4E', '#64707A', '#9EA298', '#D2CAB0', '#F2E8CC', '#FFFAEA']),
    'sv_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'sv_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'sv_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'sv_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'sv_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'sv_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'sv_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'sv_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'sv_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'sv_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'sv_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sv_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sv_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sv_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sv_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'sv_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sv_floorboard': pk.make_ramp(['#20142A', '#44282C', '#6C4234', '#966446', '#C2926C', '#EACCA6']),
    'sv_greenwater': pk.make_ramp(['#0E2A2A', '#1C4A44', '#357062', '#629A82', '#A4C4A8', '#E6EAD0']),
    'sv_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'sv_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('sv_locksky', 'sv_junecrown', 'sv_limewall', 'sv_icemorning', 'sv_greenwater',)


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


SKY, STONE, WATER, WOOD, GRASS, WHITE = 'sv_locksky', 'sv_wetlimestone', 'sv_greenwater', 'sv_floorboard', 'sv_shortgrass', 'sv_icemorning'
CORNER, SEAM = 26, 13          # where the gates end and the long wall begins; where the two leaves meet

#      the story, pose by pose: how many of the nine steps the water stands above the lowest, how far the gates are open, her arm
LEVEL = {0: 0, **{6 + i: i for i in range(1, 10)}, **{22 + i: 9 - i for i in range(1, 10)}}
GAPE = {0: 0, 16: 1.5, 17: 3, 21: 1.5, 22: 0}
#      she: what her near arm does, where she looks, whether she leans back with a foot on the duck's neck and drinks
TOAST = {0: 'tip', 2: 'lift', 4: 'tip', 6: '', 28: 'lift'}
LOOK = {0: 'bow', 16: 'gates', 18: 'us', 19: 'bow', 20: 'away', 21: 'bow'}
EASY = {0: 0, 21: 1, 27: 0}
#      the rail: column -> what the near arm does; who has turned the head round; whether the second leans over to see
ARM = {0: {}, 2: {51: 'a'}, 4: {51: 'b'}, 5: {51: 'a'}, 6: {}, 20: {57: 'hat'}, 23: {}}
ROUND = {0: (), 16: (24,), 17: (24, 30), 18: (30,), 20: (), 22: (37,), 26: ()}
LEAN = {0: 1, 18: 0}
DOWN = {0: (30, 37, 51), 6: (), 29: (51,), 31: (37, 51)}


def heights(q, art):
    """The coping's row and the waterline's row at the long wall."""
    top, low, high = (18, 54, 36) if art else (39, 55, 46)
    return top, int(round(low - (low - high) * at_pose(LEVEL, q) / 9))


def backdrop(T, top, art):
    stops = ((0, 1.6), (6, 3.6), (18, 5.4)) if art else ((0, .2), (14, .2), (24, .2), (30, 3.2), (36, 5))
    T.put(YY < 64, SKY, whole(np.interp(YY, *zip(*stops)), 4))
    # the trees beside the next chamber up
    for cx, cy, r in ((1, 6, 7), (8, 4, 5.4), (15, 2, 4), (20, 1, 3)):
        on = np.hypot(XX - cx, (YY - (top - cy)) * 1.1) + 1.6 * (vn(XX, YY, 1.7, cx) - .5) < r
        T.put(on & (YY < top + 2), 'sv_junecrown', whole(4.4 - (YY - top + cy) * .25 + 1.6 * (vn(XX, YY, 1.6, cx + 3) - .5), 1))


def beyond(T, top, wl):
    """What the open gates show: the next chamber, full to the brim and bright, its bank, trees and the light between them."""
    on = XX < CORNER
    T.put(on & (YY >= top - 1) & (YY <= wl), 'sv_junecrown', whole(6.6 + 2 * (vn(XX, YY, 1.8, 7) - .5) - .7 * (np.abs(XX - SEAM) > 5), 1))
    T.put(on & (YY >= wl - 3) & (YY <= wl + 1), GRASS, 7)
    T.put(on & (YY >= wl - 2) & (YY <= wl + 1), WHITE, whole(5.6 + (YY - wl) * .6, 2))


def gates(T, q, top, wl, art):
    g = at_pose(GAPE, q) * 2.3
    if g:
        beyond(T, top, wl)
    for s in (-1, 1):
        x = np.where(XX <= SEAM - .5, XX, 2 * SEAM - 1 - XX)       # 0 at the hinge, 12 at the seam
        on = ((XX < SEAM) if s < 0 else (XX >= SEAM) & (XX < CORNER)) & (x < SEAM - g)
        back = np.round(x / SEAM * (2.2 + g * .5))
        y = YY - top - back
        foot = wl + 2
        body = on & (y >= 0) & (YY <= foot)
        k = (x % 3).astype(int)
        tone = 3.9 - .7 * (s > 0) + np.array([0, .3, -1.1])[k] + np.array([.2, -.3, .4, -.1, .1])[(x // 3).astype(int) % 5] - .8 * (y < 3)
        wet = np.interp(YY - foot, (-6, 0), (0, -.6))
        T.put(body, WOOD, whole(tone + wet, 2))
        # heavy level beams hold the planks, a lit upper edge and a shadow below
        for b in ((5, 11) if top > 30 else (6, 18, 30)):
            bar = body & (x < SEAM - 1.5 - g) & (x > .5)
            T.put(bar & (y >= b) & (y < b + 2), WOOD, 5.6 - .6 * (s > 0) - .8 * (y > b))
            T.put(bar & (y == b + 2), WOOD, 2)
        T.put(on & (y >= -1) & (y < 1), WOOD, np.where(y < 0, 7, 5.4))
        T.put(on & (y == -4), 'sv_limewall', 7.6)
        T.put(on & (y > -4) & (y < -1) & ((x == 1) | (x == 6) | (x == 11)), 'sv_limewall', 6)


def jets(T, q, top, wl):
    """Water through the gap: a flat soft sheet along the whole seam from the top plank to the water, broader at the foot, and a low broad edge of foam along the foot of the gates."""
    if at_pose(GAPE, q):
        return
    n = wl - top
    for j in range(n - 1):
        a, b = ((0, 2), (-1, 2), (-1, 3), (-2, 3))[max((j > 2) + (j > 7), 2 * (j > n - 6) + (j > n - 3))]
        for i in range(a, b + 1):
            T.dot(SEAM - 1 + i, top + 3 + j, WHITE, 7.2 + .8 * (_hash(i, (j - q % 4 * 2) // 6, 5) > .5))
    back = (2.2 - np.minimum(XX, 2 * SEAM - 1 - XX) / SEAM * 2.2).round()
    d, half = YY - wl - back, np.abs(XX - SEAM + .5)
    T.put((half < 7) & (d == 1) | (half < 5 + (XX > SEAM)) & (d == 0), WHITE, 7.2 + .8 * (_hash(XX // 2, YY - wl, 8 + q % 2) > .5))


def wall(T, top, wl, low, high):
    on = (XX >= CORNER) & (YY >= top) & (YY <= wl)
    y = YY - top - 2
    row = np.floor(y / 5)
    shift = np.array([0, 5, 8, 3, 6, 1, 4, 7])[row.astype(int) % 8]
    k = (XX + shift) % 10
    block = np.floor((XX + shift) / 10)
    s = 5.6 + 1.0 * (_hash(block, row, 4) - .5) + .4 * (vn(XX, YY, 1.8, 6) - .5)
    wet = YY > high + 1
    s = np.where(wet, s - 2.6 - .5 * (YY > low - 2), s)
    s = s - np.where(wet, .8, 1.1) * ((y % 5 == 4) | (k == 9)) * (XX < 58)
    T.put(on, STONE, whole(s, 2))
    T.put(on & (YY == high + 1), 'sv_wetlimestone', 3)
    T.put(on & (YY == top), STONE, 8)
    T.put(on & (YY == top + 1), STONE, 6.8)
    moss = on & wet & (y % 5 >= 3) & (vn(XX, YY * .4, 3, 31) > .7) & (XX < 58)
    T.put(moss, 'sv_shortgrass', 2.6)
    T.put((XX >= CORNER) & (YY == top - 1), GRASS, whole(5 + 2 * (vn(XX, YY, 1.3, 2) - .5), 1))
    T.put((XX == CORNER) & (YY >= top + 1) & (YY <= wl), STONE, 2)
    # the ladder
    for y in range(top, wl + 1):
        for x in (59, 62):
            T.dot(x, y, 'sv_steel', 3)
        if (y - top) % 3 == 1:
            for x in (60, 61):
                T.dot(x, y, 'sv_steel', 7)
    for x, y, t in ((30, 6, 6), (31, 6, 5), (29, 7, 5), (30, 7, 4), (31, 7, 6), (32, 7, 5), (29, 8, 4), (32, 8, 4)):
        if top + y < wl:
            T.dot(x, top + y, 'sv_junecrown', t)


def water(T, wl, q):
    back = np.where(XX < CORNER, 2.2 - np.minimum(XX, 2 * SEAM - 1 - XX) / SEAM * 2.2, 0).round() * (at_pose(GAPE, q) == 0)
    on = YY > wl + back
    d = YY - wl
    s = 3.6 + d * .09
    T.put(on, WATER, whole(s, 2))
    T.put(on & (d <= 1 + back), WATER, 3)
    for x, y, n in ((29, 3, 5), (3, 5, 6), (52, 6, 7), (20, 8, 5), (6, 10, 8), (55, 11, 6), (24, 14, 7), (44, 16, 9), (12, 18, 6)):
        for i in range(n):
            if wl + y < 64:
                T.dot(x + i, wl + y, WATER, 5.4)


# ---- people
FOLK = (     # column, way, head, skin, hair, shirt: fair and brown by turns
    (24, 'R', 'short', ('sv_skinlight', 5.4), ('sv_ginger', 3.6), ('sv_shirtblue', 4.6)),
    (30, 'R', 'bob', ('sv_skinchestnut', 5.4), ('sv_hair', .8), ('sv_cloth_white', 7.4)),
    (37, 'R', 'short', ('sv_skinwheat', 6.4), ('sv_hair', 3), ('sv_cloth_teal', 5.6)),
    (51, 'L', 'curls', ('sv_skincoffee', 5), ('sv_hair', 9), ('sv_cloth_yellow', 5.6)),
    (57, 'L', 'hat', ('sv_skinolive', 6), ('sv_hair', 4), ('sv_coral', 5)),
)
#      small profiles: an eye, a nose, a smile of two pixels in the skin's own darker tone, its corner one row up
HEADS = {'short': ['.hhh.', 'hhss.', 'hses.', 'hsssn', '.sms.', '.ssm.', '.dd..'],
         'curls': ['hhhh.', 'hhss.', 'hses.', 'hsssn', '.sms.', '.ssm.', '.dd..'],
         'bob': ['.hhh.', 'hhss.', 'hses.', 'hsssn', 'hsms.', 'hssm.', 'hdd..'],
         'hat': ['.hhs.', 'hses.', 'hsssn', '.sms.', '.ssm.', '.dd..']}
#      an arm is eight pixels from the shoulder to the fingertips in every pose: (the eight, how many of them sleeve, more sleeve, more hand),
#      counted from the left column and the coping
RESTING = ([(0, -5), (0, -4), (0, -3), (1, -3), (2, -3), (3, -3), (4, -3), (5, -3)], 3, [(1, -4)], [])
RAISED = {'a': ([(0, -3), (-1, -3), (-2, -3), (-3, -3), (-4, -3), (-4, -4), (-4, -5), (-4, -6)], 5, [(0, -4), (0, -5), (-1, -4), (-2, -4)], [(-5, -4), (-5, -5), (-5, -6), (-6, -5)]),
          'b': ([(0, -3), (-1, -3), (-2, -3), (-3, -3), (-4, -3), (-4, -4), (-5, -4), (-5, -5)], 5, [(0, -4), (0, -5), (-1, -4), (-2, -4)], [(-4, -5), (-6, -5), (-5, -6), (-6, -6)]),
          'hat': ([(5, -6), (5, -7), (5, -8), (5, -9), (5, -10), (5, -11), (5, -12), (5, -13)], 2, [(4, -5), (5, -5)], [(4, -13), (4, -12)])}


def onlookers(T, q, top):
    say, turned = at_pose(ARM, q), at_pose(ROUND, q)
    T.put((XX > CORNER) & (YY == top - 2), 'sv_limewall', 8)
    for x, way, cut, skin, hair, shirt in FOLK:
        f = (way == 'L') != (x in turned)
        w = {'h': hair, 's': skin, 'n': skin, 'd': (skin[0], skin[1] - (.4 if cut == 'bob' else .8)), 'm': (skin[0], skin[1] * (.8 if cut == 'bob' else .67)), 'e': ('sv_hair', .4), 'c': shirt, 'C': SHE['C'], 'b': SHE['c']}
        lean = cut == 'bob' and at_pose(LEAN, q)
        T.sprite(['.ccc.', 'ccccc', 'ccccc'], x, top - 3, w, flip=f)
        arm = RAISED[say[x]] if x in say else RESTING
        limb(T, arm, x, top, ((shirt[0], shirt[1] - (0 if x in say else 1.6)),), (skin[0], skin[1] + 1.4 * (cut == 'curls' and x in say)), flip=f and x not in say)
        rows, near = HEADS[cut], x in (30, 37, 51)
        down = x in at_pose(DOWN, q)
        if down:        # the nose a row lower
            rows = [a[:4] + {'n': '.', '.': 'n'}[a[4]] if i in (3, 4) else a for i, a in enumerate(rows)]
        low = (lean if cut == 'bob' else down) and x not in say
        T.sprite(rows, x + low * (-1 if f and cut != 'bob' else 1), top - 6 + near + low, w, flip=f)
        if cut == 'hat':
            T.sprite(['.CCC..', 'bbbbbb'], x, top - 11 - 3 * (x in say), w)


def limb(T, arm, x, y, tones, skin, flip=False):
    """An arm: its sleeve in one tone or striped round the arm, then the hand."""
    chain, n, sleeve, hand = arm
    for a, b in chain[:n] + sleeve:
        T.dot(x + (4 - a if flip else a), y + b, *tones[(a if b > 0 else b) % len(tones)])
    for a, b in chain[n:] + hand:
        T.dot(x + (4 - a if flip else a), y + b, *skin)


SKIN, STRIPES = ('sv_skinlight', 6.2), (('sv_cloth_white', 8.4), ('sv_boatblue', 3))
SHE = {'C': ('sv_straw', 8), 'c': ('sv_straw', 6.2), 'R': ('sv_coral', 3.4), 'h': ('sv_hair', 9.8), 'v': ('sv_boatblue', 5.4), 'V': ('sv_boatblue', 4.2),
       't': ('sv_denim', 3.6), 'T': ('sv_denim', 1.6), 'K': ('sv_cloth_white', 9.4), 'k': ('sv_cloth_white', 5), 'l': ('sv_denim', 5),
       'g': ('sv_icemorning', 8.4), 'p': ('sv_coral', 4.4), 'x': SKIN,
       's': SKIN, 'n': SKIN, 'd': (SKIN[0], 5.4), 'm': (SKIN[0], 3.6), 'r': ('sv_coral', 6.8), 'e': ('sv_hair', .4)}
DUCK = {'Y': ('sv_cloth_yellow', 7), 'y': ('sv_cloth_yellow', 6), 'B': ('sv_tangerine', 6), 'e': ('sv_hair', .4)}
BACK = ['...YYY.................',
        '..YYYYY................',
        '..YeYYY................',
        'BBYYYYY................',
        '.BYYYYy...............Y',
        '...YYYY..............YY',
        '..YYYYYy.........YYYyy.']
FRONT = ['..YYYyyyyyyyyyyyyyYYy',
         '..Yyyyyyyyyyyyyyyyyy.',
         '...yyyyyyyyyyyyyyyy..']
#      her arms from the middle of her chin: the near one rests along the duck's side, the far one holds the glass on her lap, at her mouth or up to the people
NEAR = ([(3, 1), (3, 2), (3, 3), (3, 4), (2, 4), (1, 4), (0, 4), (-1, 4)], 5, [(2, 2), (2, 3)], [])
FAR = {0: ([(-3, 1), (-3, 2), (-3, 3), (-4, 3), (-5, 3), (-6, 3), (-6, 2), (-5, 2)], 5, [(-4, 2)], []),
       1: ([(-3, 1), (-3, 2), (-4, 2), (-4, 3), (-5, 3), (-5, 2), (-5, 1), (-5, 0)], 7, [], [(-4, 0), (-4, 1)]),
       'up': ([(-3, 1), (-4, 1), (-5, 1), (-5, 0), (-5, -1), (-5, -2), (-5, -3), (-6, -3)], 4, [(-3, 2), (-4, 2)], [(-7, -3)])}
#      her head, seven wide: in profile to the gates, straight at us, three quarters to the bow and the other way
FACES = {'gates': ['..sesshh', '.nssssh.', '..ssmrh.', '..mmss..', '...ddd..'],
         'us': ['.hsesesh', '.hsssssh', '..sssmr.', '..smms..', '...ddd..'],
         'bow': ['..eseshh', '.nssssh.', '..sssmrh', '..smmss.', '...ddd..'],
         'away': ['.hhsese.', '..hssssn', '.hrmsss.', '..ssmms.', '...ddd..']}


def reach(arm):
    """Stops the build when an arm is not eight pixels long, each joined to the next by an edge."""
    if len(arm[0]) != 8 or any(abs(a - c) + abs(b - d) != 1 for (a, b), (c, d) in zip(arm[0], arm[0][1:])):
        raise ValueError(f'an arm falls apart or has the wrong length: {arm[0]}')


for _arm in (RESTING, *RAISED.values(), NEAR, *FAR.values()):
    reach(_arm)


def dinghy(T, q, wl):
    x, foot, easy = 32, wl + 7, at_pose(EASY, q)
    cx = 47 + easy              # the middle of her
    for i in range(2, 20):
        T.dot(x + i, foot + 1, WATER, 2)
    T.sprite(BACK, x, foot - 3, DUCK)
    T.sprite(['vvxVV', 'vvvVV', 'vvvVV', 'vvvVV'], cx - 2, foot - 2, SHE)
    # her legs along the boat, the far one darker, shoes up at the bow
    T.sprite(['K.......', 'KTTTTTT.'], 39, foot - 4, SHE)
    T.sprite(['.ttttttt'] if not easy else ['.lKK....', '..KKtt..', '....tttt', '.....ttt'], 38 + (1 - easy), foot - 3, SHE)
    if not easy:
        T.dot(39, foot - 3, *SHE['k'])
    toast = at_pose(TOAST, q)
    limb(T, NEAR, cx, wl, STRIPES, SKIN)
    y = wl - 1
    look = at_pose(LOOK, q)
    T.sprite(FACES[look], cx - 4, y + 2, SHE)
    T.sprite(['..CCCCC..', '..RRRRR..', 'CCccccccC'] if look != 'gates' else ['...CCCCC.', '...RRRRR.', 'CCCcccccC'], cx - 4 - (look == 'gates'), y - 3, SHE)
    glass = {**SHE, 'x': ('sv_coral', 3)}
    if easy:
        T.sprite(['..x', 'gg.', 'pp.', 'pp.'], cx - 7, wl + 1, glass)
        T.dot(cx - 4, wl - 2, 'sv_coral', 3)
    else:
        rows = {'lift': ['..x', '.gg', '.pp', '.pp', '.pp'], 'tip': ['x..', 'gg.', 'pp.', '.pp', '.pp'], '': ['..x', '.gg', '.pp', '.pp']}[toast]
        T.sprite(rows, cx - 8, wl - 2 if toast else wl + 1, glass)
    limb(T, FAR['up' if toast else easy], cx, wl, STRIPES, SKIN)
    T.sprite(FRONT, x, foot, DUCK)


def scene(p, art):
    q = p
    T = Tones()
    top, wl = heights(q, art)
    _, low = heights(0, art)
    _, high = heights(15, art)
    backdrop(T, top, art)
    gates(T, q, top, wl, art)
    onlookers(T, q, top)
    wall(T, top, wl, low, high)
    water(T, wl, q)
    jets(T, q, top, wl)
    dinghy(T, q, wl)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'all this for me')


if __name__ == '__main__':
    skies = {'the grey-blue sky': [(y, pk.shade(SKY, s)) for y, s in ((0, .2), (25, .4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
