"""Under the Ice: emperor penguins race up to a hole in glowing Antarctic sea ice, with a Weddell seal far off. Part of the Below the Surface series.

The picture: we hang two metres under the sea ice and look up and along it. Great plates of ice glow from deep blue to pale aqua, with the soft dark keels of pressure ridges hanging along their joints, and melt into the blue far off. One ragged hole blazes with white-gold daylight, and a wide soft beam falls from it. Emperor penguins stream up to it, each ahead of a straight trail of silver bubbles: these are let go by the plumage and make the water slip past the bird faster. A Weddell seal hangs in the blue beyond, taking no notice.

Scale, measured on the drawing. A penguin is 1.15 m from bill to tail. The nearest, 21 px long, stands at 18 px to the metre; at the hole 12 px, 10.5 to the metre, and so 1.7 times farther. The hole, 20 px wide, is 1.9 m across. The seal is 3 m long and 19 px along its slant, 6.3 px to the metre: 1.7 times as far as the hole, nearly three times as far as the nearest bird. With a wide view that is about 2.6 m, 4.5 m and 7.5 m away.

The story, one a loop: two penguins go up through the hole, each gone in a burst of light bubbles, and after each one another drops in and glides away past the right edge, to circle back below and come up again. The seal turns slowly round and back.

The motion: a lane's bird number n is drawn at the time t + 16 n, so in one loop each takes the place of the one ahead and the loop closes by itself. What a bird looks like depends only on that time. Each lane moves on its own frame of every three. Bubbles stay where the bird let them go, each pixel with its own share, and only thin out.

The face: even pale water behind the clock and the date; the ice lies along the top and down both sides, the hole at the right edge, and the birds come up below row 28 and at columns 55 to 63. Nothing changes at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'under-the-ice'
FRAMES, SPEED = 48, 200
META = {"title": "Under the Ice", "category": "nature",
        "description": "Emperor penguins shoot up in trails of bubbles to a hole in glowing Antarctic sea ice, with a Weddell seal far off in the blue. #penguins #antarctica #pixelart"}
# the series' dark pair, for sunlit water: a clock in deep navy and a date in plum
TEXT = ('#06164A', '#4A0840')
SAFE = {
    'uw_column': 5.9, 'uw_surface': 0.8, 'uw_shallow': 3.0, 'uw_open': 5.8, 'uw_teal': 5.6, 'uw_indigo': 7.8, 'uw_abyss': None, 'uw_shaft': 2.7, 'uw_ice': 3.8, 'uw_sand': 2.7,
    'uw_deep_sand': 7.0, 'uw_rock': 5.6, 'uw_basalt': 8.1, 'uw_mineral': 6.2, 'uw_rust': 6.7, 'uw_coral_pink': 4.3, 'uw_coral_orange': 4.5, 'uw_coral_violet': 5.5, 'uw_coral_gold': 3.7,
    'uw_sponge_red': 6.2, 'uw_soft_coral': 4.4, 'uw_seagrass': 4.6, 'uw_root': 6.2, 'uw_jelly': 0.5, 'uw_ring': 3.1, 'uw_silver': 3.8, 'uw_gold_fish': 3.1, 'uw_skin_grey': 5.1,
    'uw_whale_shark': 5.8, 'uw_white': 1.3, 'uw_black': 8.0, 'uw_glow_cyan': 4.7, 'uw_glow_violet': 6.2, 'uw_glow_amber': 5.2, 'uw_lamp': 4.6, 'uw_red_lamp': 7.2, 'uw_skin': 5.1, 'uw_suit':
    7.2, 'uw_fin_orange': 3.4, 'uw_fin_yellow': 2.4, 'uw_fin_coral': 4.5}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # ---- water
    # the whole water column, top to bottom of the series: ink indigo (0-1), indigo (2), deep teal blue (3-4), clear blue (5-6), sunlit blue (7-8), shine (9-10)
    'uw_column': pk.make_ramp(['#0A0C3A', '#152C80', '#0E66A8', '#1E98DA', '#62C4F6', '#DCF8FF']),
    # the surface seen from below: clear blue (0-2), bright aqua (3-5), pale (6-8), sun white (9-10)
    'uw_surface': pk.make_ramp(['#2488CC', '#4CB6EC', '#8CDCFA', '#CCF4FC', '#FFFFF0']),
    # shallow water over pale sand: deep turquoise (0-2), turquoise (3-5), aqua (6-8), sunlit (9-10)
    'uw_shallow': pk.make_ramp(['#0A5A96', '#1490B8', '#34C2CC', '#86E6DC', '#E8FFF0']),
    # clear open ocean, pure blue: navy (0-1), cobalt (2-4), blue (5-6), light blue (7-8), pale (9-10)
    'uw_open': pk.make_ramp(['#081450', '#0E3690', '#1C64C8', '#4298EC', '#92CCFA', '#E4F6FF']),
    # teal middle water, blue rather than green: ink teal (0-1), deep teal (2-4), teal (5-6), pale teal (7-10)
    'uw_teal': pk.make_ramp(['#06203E', '#0A4468', '#107494', '#34A6BC', '#86D4DA', '#E0F8F4']),
    # deep indigo: ink (0-1), indigo (2-5), violet blue (6-7), lilac blue (8-10)
    'uw_indigo': pk.make_ramp(['#070824', '#10144C', '#1E2A7C', '#3C50AE', '#7C92D8', '#CCDAF8']),
    # near-black water of the deep, never empty: blue black (0-2), midnight (3-5), dim blue (6-8), haze round a lamp (9-10)
    'uw_abyss': pk.make_ramp(['#03040F', '#080C26', '#0E1A40', '#18305E', '#2C5282', '#5C8CB0']),
    # a sun shaft laid on any dark water: teal blue (0-2), blue (3-4), pale aqua (5-7), cream (8-10)
    'uw_shaft': pk.make_ramp(['#0E4C86', '#2484BE', '#62BCE2', '#B0E6EE', '#F2FCE4', '#FFFFF4']),
    # sunlight through sea ice: night blue (0-1), ice blue (2-4), glowing aqua (5-7), white (8-10)
    'uw_ice': pk.make_ramp(['#0C2460', '#1C5CA4', '#3E9CD2', '#84D2EC', '#CCF2F8', '#FFFFF8']),
    # ---- the bottom
    # pale sand under water: blue violet shade (0-2), blue grey (3-4), soft sand (5-7), sunlit and bent light on it (8-10)
    'uw_sand': pk.make_ramp(['#284880', '#5484A8', '#94B4B8', '#D2D2B4', '#F4EACA', '#FFFBE8']),
    # sand far down: ink (0-1), slate blue (2-5), dun (6-8), lamplit (9-10)
    'uw_deep_sand': pk.make_ramp(['#0A1030', '#1C2C58', '#3A5076', '#6C7C8C', '#A8A494', '#E8D8B0']),
    # reef and wreck rock: indigo (0-2), blue mauve (3-5), warm grey (6-8), sunlit (9-10)
    'uw_rock': pk.make_ramp(['#10184A', '#2E3E72', '#5C6A90', '#94989E', '#CCC4AE', '#F8EED0']),
    # basalt and black mineral: black (0-1), ink blue (2-4), slate (5-7), lamplit edge (8-10)
    'uw_basalt': pk.make_ramp(['#05060F', '#121630', '#28304E', '#4C566E', '#868C94', '#D0C8B4']),
    # mineral crust of a vent: plum black (0-1), brown (2-4), ochre (5-7), pale sulphur (8-10)
    'uw_mineral': pk.make_ramp(['#120E20', '#3A2A38', '#6E4C40', '#A88250', '#DCBC7C', '#FAEEC0']),
    # rusted iron under water: ink (0-1), rust plum (2-3), rust (4-6), orange (7-8), pale (9-10)
    'uw_rust': pk.make_ramp(['#101838', '#3C2C4C', '#7A4448', '#B46C4C', '#E0A46C', '#FAE0B0']),
    # ---- corals, sponges and plants
    'uw_coral_pink': pk.make_ramp(['#3C1A5C', '#8C3480', '#DC5C94', '#FF94A8', '#FFCCC4', '#FFF2E4']),
    'uw_coral_orange': pk.make_ramp(['#3C1C50', '#8E3450', '#DC5C3C', '#FC9248', '#FFC878', '#FFF2C4']),
    'uw_coral_violet': pk.make_ramp(['#1C1A5C', '#48348E', '#7C58C0', '#AC8CE0', '#D8C4F4', '#F8F0FF']),
    'uw_coral_gold': pk.make_ramp(['#34305C', '#74604C', '#B8923C', '#ECC450', '#FFE690', '#FFFBD4']),
    'uw_sponge_red': pk.make_ramp(['#2A1244', '#701C4C', '#BC2C48', '#EC5850', '#FF9C80', '#FFE0C8']),
    'uw_soft_coral': pk.make_ramp(['#341E64', '#743C94', '#BC68B4', '#EC9CCC', '#FFCCE0', '#FFF4F4']),
    # seagrass: deep blue green (0-2), green (3-5), leaf green (6-7), sunlit (8-10)
    'uw_seagrass': pk.make_ramp(['#0A3858', '#12645E', '#2C9458', '#74C05C', '#C0E284', '#F4FCCC']),
    # roots, bark and brown weed: ink plum (0-1), brown (2-5), tan (6-8), pale (9-10)
    'uw_root': pk.make_ramp(['#1C1C40', '#44344A', '#785450', '#AE8260', '#DCB884', '#FAE8BE']),
    # ---- animals
    # milky bell of a moon jelly, laid half clear over the water: blue (0-2), pale blue (3-6), milk (7-8), white (9-10)
    'uw_jelly': pk.make_ramp(['#4C86D0', '#80B2EA', '#B4D6F8', '#DCEEFF', '#F4FCFF', '#FFFFFF']),
    # its four rings: violet (0-3), orchid (4-6), pink (7-8), lit pink (9-10)
    'uw_ring': pk.make_ramp(['#5C48B0', '#9464CC', '#CC84DC', '#F8A4DC', '#FFCCE8', '#FFF2FA']),
    # silver fish: deep blue back (0-2), steel (3-5), silver (6-8), glint (9-10)
    'uw_silver': pk.make_ramp(['#0E2A66', '#2C5C96', '#6C9CC4', '#B0CEDC', '#E8F2F0', '#FFFFFA']),
    # yellow and gold fish: teal shade (0-1), bronze (2-3), gold (4-7), pale (8-10)
    'uw_gold_fish': pk.make_ramp(['#24486C', '#8A6048', '#DCA430', '#FFD040', '#FFEC90', '#FFFDDC']),
    # grey skin (dolphin, seal, dugong): ink blue (0-1), slate (2-4), blue grey (5-7), pale belly (8-10)
    'uw_skin_grey': pk.make_ramp(['#122048', '#304672', '#5C7698', '#92A8BA', '#CCD8DA', '#FBFAF0']),
    # whale shark's back: navy (0-2), slate blue (3-5), blue grey (6-7), its pale spots (8-10)
    'uw_whale_shark': pk.make_ramp(['#0E1E50', '#20407A', '#3C689E', '#7098BC', '#BCD6E0', '#FFFFF0']),
    # white and cream feathers, bellies and shells, in blue light: blue (0-2), pale blue (3-5), cream (6-8), white (9-10)
    'uw_white': pk.make_ramp(['#3C6CB4', '#7CA8D8', '#B8D4EC', '#E8ECE8', '#FFF8E6', '#FFFFFC']),
    # black of penguins, gannets' wing ends, dark eyes: black (0-2), blue black (3-5), slate sheen (6-8)
    'uw_black': pk.make_ramp(['#040614', '#0C1430', '#1C2A50', '#3C5078', '#7C90AC', '#CCD8E0']),
    # ---- living light and lamps
    'uw_glow_cyan': pk.make_ramp(['#061434', '#083C64', '#0C82A0', '#22CCD0', '#86F6E6', '#F0FFF8']),
    'uw_glow_violet': pk.make_ramp(['#0E0C38', '#34207C', '#6C3CC4', '#A86CF0', '#DCB0FF', '#FCF0FF']),
    'uw_glow_amber': pk.make_ramp(['#1A0E34', '#5C2444', '#B44C38', '#F48C34', '#FFCC68', '#FFF8D8']),
    # a lamp or torch in deep water: blue black (0-1), teal (2-4), pale teal (5-6), cream (7-8), white (9-10)
    'uw_lamp': pk.make_ramp(['#081230', '#12406A', '#3C8498', '#A0C8B0', '#FCEEB8', '#FFFFF0']),
    # a dim red lamp: ink (0-1), maroon (2-4), red (5-7), rose (8-10)
    'uw_red_lamp': pk.make_ramp(['#0C0A2C', '#3C1038', '#841E40', '#D03C44', '#F88468', '#FFDCB8']),
    # ---- people
    # a diver's or snorkeller's skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), tan (7), fair (8-9)
    'uw_skin': pk.make_ramp(['#241C3C', '#60383C', '#A0664C', '#D4986C', '#F2C49C', '#FFECD8']),
    # suit: black (0-1), navy (2-4), slate (5-7), pale edge (8-10)
    'uw_suit': pk.make_ramp(['#070A22', '#14204E', '#28407C', '#4C6CA4', '#8CACCC', '#DCE8F0']),
    # fins, masks and tanks, one bright colour each
    'uw_fin_orange': pk.make_ramp(['#5C1C3C', '#B43C2C', '#FC7C24', '#FFB044', '#FFDE88', '#FFF8D8']),
    'uw_fin_yellow': pk.make_ramp(['#4C3C48', '#A47C34', '#F4C42C', '#FFE254', '#FFF2A0', '#FFFDE4']),
    'uw_fin_coral': pk.make_ramp(['#4C1444', '#A42850', '#F04C5C', '#FF8478', '#FFBCA4', '#FFECDC']),
})
FINE = ('uw_column', 'uw_surface', 'uw_shallow', 'uw_open', 'uw_teal', 'uw_indigo', 'uw_abyss', 'uw_shaft', 'uw_ice')   # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS            # one turn a loop, a pose at a time
TICKS = FRAMES // 3                   # 16 moves a loop: each bird moves on its own frame of every three


def tick(k, slot):
    """The moves made by the frame k by a group that moves on the frame `slot` (0, 1 or 2) of every three: -1 to 15, where -1 is the last move of the loop before."""
    return (k - slot) // 3


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps (per=2: half steps, 4: quarter steps), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)
LEAN = -0.52                          # the opener's slant; this picture passes its own


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, bent light) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, y0, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its first row on row y0; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def water(stops, ramp_wander=0.0, seed=4):
    """The water column as steps of one ramp: stops of (row, step), straight between them. ramp_wander: how many steps the bands wander along their length, so that no depth is a ruled line."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    return s + ramp_wander * (vn(XX, YY * 2.2, 13.0, seed) - 0.5)


def shafts(beams, p=0, lean=LEAN, seed=6):
    """The steps that shafts of sun add to the water at each pixel. beams: hand-laid (column at row 0, half width there, columns wider for each row, strength in steps, last row it reaches, share of a loop it lags). Each is a broad soft band
    that leans with `lean`, strongest near the surface. Once a loop it drifts 1.2 px to the side and back and breathes by a tenth, so no pixel changes by more than a small step at a time."""
    out = np.zeros((N, N))
    for k, (x, half, grow, strong, reach, lag) in enumerate(beams):
        turn = TURN * p - 2 * math.pi * lag
        mid = x + lean * YY + 1.2 * math.sin(turn)
        wide = half + grow * YY
        core = ease((wide + 1.4 - np.abs(XX - mid)) / 2.8)
        grain = 0.82 + 0.36 * (vn((XX - mid) / np.maximum(wide, 1) * 3.0, 0 * XX, 1.0, seed + k) - 0.5)
        out = np.maximum(out, core * grain * strong * (1 + 0.10 * math.sin(turn + 0.9)) * ease(1.25 * (1 - YY / reach)))
    return out


# ---- the penguins. k back, n head, o bill, y gold of the neck, z pale gold below it, w belly, r wing, s wing from below, t feet and tail

# name: (columns and rows from the bird's middle to the corner of the drawing, rows)
BIRDS = {
    'level': (-10, -5, ['...........rr.......',
                        '.........rss........',
                        '.....kkrsskkk.......',
                        'onnyyyrskkkkkkkk....',
                        '.nnyyyzwwwwwwwkkkk..',
                        '...nnzzwwwwwwwwwwkt.',
                        '......wwwwwwwwwwwwtt',
                        '........wwwwwwwww...']),
    'level2': (-10, -3, ['onnnyykkkkkkk.......',
                         '.nnyyyzwrkkkkkk.....',
                         '..nnyyzwwwwwrkkkk...',
                         '....zzwwwwwwwwwwkk..',
                         '......wwwwwwwwwwwwtt',
                         '........wwwwwwwwwwtt',
                         '..........sr........']),
    'bank': (-8, -6, ['on..............',
                      '.nnn............',
                      '.nyykkkkrrrrr...',
                      '..yyykkkkrr.....',
                      '...ykkkkkkk.....',
                      '....wrkkkkkk....',
                      '....wwkrkkkkk...',
                      '.....wwwrkkkkk..',
                      '.......wwkkkkk..',
                      '........wwwkkkk.',
                      '..........wwwktt',
                      '..............tt']),
    'bank2': (-7, -7, ['on............',
                       'nnnn..........',
                       '.nnnk.........',
                       '.yykkkk.......',
                       '..yykkkkk.....',
                       '...rkkkkkkr...',
                       '...rrkkkkkk...',
                       '...rrkkkkkk...',
                       '....rwkkkkkk..',
                       '....rwwkkkkk..',
                       '....r.wwkkkkk.',
                       '....r...wkkkk.',
                       '....r.....wktt',
                       '............tk']),
    'turn': (-5, -8, ['o...........',
                      'nnn.........',
                      'nnn.........',
                      '.ynk........',
                      '.yykkkr.....',
                      '.zkkkkkrrrr.',
                      '..rkkkk..rrr',
                      '..rkkkkk....',
                      '..rkkkkk....',
                      '..rkkkkkk...',
                      '..rwkkkkk...',
                      '....wkkkk...',
                      '.....wkkkk..',
                      '......wkkk..',
                      '.......ktt..',
                      '........tk..']),
    'turn2': (-4, -9, ['..o.......',
                       '..nn......',
                       '.nnn......',
                       '..nyy.....',
                       '..kyy.....',
                       '.kkkkr....',
                       '.kkkkrr...',
                       '.kkkkkrr..',
                       '.kkkkkwrr.',
                       'rkkkkkw.rr',
                       'rkkkkkw...',
                       'r.kkkkw...',
                       '..kkkkk...',
                       '..kkkkw...',
                       '...kkkk...',
                       '....kkw...',
                       '....tt....',
                       '.....kt...']),
    'rise': (-6, -8, ['.......o.',
                      '......nnn',
                      '......ny.',
                      '.....kky.',
                      '.....kky.',
                      '...rkkkrw',
                      '..rrkkkrw',
                      'rrrkkkkrw',
                      'r..kkkkrw',
                      '...kkkkr.',
                      '...kkkkw.',
                      '...kkkkw.',
                      '...kkkw..',
                      '...kkkw..',
                      '...kkk...',
                      '....t....',
                      '....t....']),
    'rise2': (-4, -8, ['......o.',
                       '.....nnn',
                       '.....nnn',
                       '....kny.',
                       '...kkky.',
                       '..kkkkz.',
                       '..kkkkr.',
                       '.kkkkrr.',
                       '.kkkkwr.',
                       '.kkkkwr.',
                       '.kkkkwrr',
                       'kkkkw...',
                       'kkkww...',
                       'kkkw....',
                       'ttw.....',
                       'kt......']),
    'up': (-5, -7, ['........o',
                    '........n',
                    '.......nn',
                    '.....kkyy',
                    '...rkkky.',
                    'rrrkkkkz.',
                    '..kkkkrw.',
                    '..kkkrw..',
                    '.kkkkww..',
                    '.kkkkw...',
                    '.kkkw....',
                    '.kkw.....',
                    'ktw......',
                    't........']),
    'up2': (-5, -7, ['........o',
                     '........n',
                     '.......nn',
                     '.....kkyy',
                     '....kkky.',
                     '...kkkrz.',
                     '..kkkkrw.',
                     '..kkkkr..',
                     '.kkkkwr..',
                     '.kkkwwr..',
                     '.kkkw....',
                     '.kkw.....',
                     'ttw......',
                     't........']),
    'high': (-4, -5, ['......no',
                      '.....nnn',
                      '....kky.',
                      '.rrkkkz.',
                      '..kkkw..',
                      '.kkkkw..',
                      '.kkkw...',
                      '.kkw....',
                      'kkw.....',
                      'tt......']),
    'high2': (-4, -5, ['......no',
                       '.....nnn',
                       '....kyy.',
                       '...kkrz.',
                       '..kkkr..',
                       '.kkkkr..',
                       '.kkkwr..',
                       '.kkww...',
                       'kkw.....',
                       'tt......']),
    'shoot': (-8, -7, ['..............oo',
                       '............nnn.',
                       '..........yyynn.',
                       '..rrssssrrzyyn..',
                       '....sssswwzzz...',
                       '.....kkwwwwzz...',
                       '....kkwwwwww....',
                       '...kkwwwwww.....',
                       '...kwwwwwww.....',
                       '..kwwwwwww......',
                       '..wwwwwww.......',
                       '.kwwwww.........',
                       '.twww...........',
                       'tt..............']),
    'shoot2': (-8, -7, ['..............oo',
                        '............nnn.',
                        '..........yyynn.',
                        '........krzyyn..',
                        '......kkrwzzz...',
                        '.....krwwwwzz...',
                        '....krwwwwww....',
                        '...kkwwwwww.....',
                        '...kwwwwwww.....',
                        '..kwwwwwwws.....',
                        '..kwwwwwwr......',
                        '.kwwwww..r......',
                        '.twww...........',
                        'tt..............']),
    'climb': (-7, -5, ['...........nno',
                       '..rrrrr.ryyyn.',
                       '....sssswzynn.',
                       '.....kkwwwzz..',
                       '....kwwwwwz...',
                       '...kwwwwww....',
                       '..kwwwwww.....',
                       '.kwwwwww......',
                       '.wwwww........',
                       'ttww..........',
                       't.............']),
    'climb2': (-7, -5, ['...........nno',
                        '........kyyyn.',
                        '......kkrzynn.',
                        '.....krwwwzz..',
                        '....rwwwwwz...',
                        '...kwwwwww....',
                        '..kwwwwww.....',
                        '.kwwwwwws.....',
                        '.wwwww.rs.....',
                        'ttww..........',
                        't.............']),
    'mid': (-6, -5, ['.........no',
                     '........ynn',
                     '..rsssszyn.',
                     '....kkwwzz.',
                     '...kkwwww..',
                     '...kwwww...',
                     '..kwwwww...',
                     '.kwwwww....',
                     '.twww......',
                     'ttw........']),
    'mid2': (-6, -5, ['.........no',
                      '........ynn',
                      '......kzyy.',
                      '....krwwzz.',
                      '...krwwww..',
                      '...kwwww...',
                      '..kwwwww...',
                      '.kwwwwws...',
                      '.twww......',
                      'ttw........']),
    'near': (-4, -5, ['......no',
                      '.....ynn',
                      '...rryn.',
                      'rssswwz.',
                      '..kwww..',
                      '.kwwww..',
                      '.kwww...',
                      '.www....',
                      'kww.....',
                      'tt......']),
    'near2': (-4, -5, ['......no',
                       '.....ynn',
                       '....kyn.',
                       '...rwwz.',
                       '..rwww..',
                       '.kwwww..',
                       '.kwwws..',
                       '.www.r..',
                       'kww.....',
                       'tt......']),
    'kick': (-4, -6, ['....o.',
                      '....n.',
                      '...nn.',
                      '..rkky',
                      '.rrkkw',
                      'rr.kkw',
                      'r.kkkw',
                      '..kkkw',
                      '..kkw.',
                      '..kk..',
                      '.tt...']),
    'drop': (-3, -5, ['t....',
                      '.kk..',
                      '.kk..',
                      '.wkkr',
                      '.wkkk',
                      '.wwkk',
                      '..wkk',
                      '...yy',
                      '....n',
                      '....o']),
    'glide': (-5, -5, ['t.........',
                       '.tk.......',
                       '.wkkk.r...',
                       '..kkkkr...',
                       '..wwkkk...',
                       '...wwkkk..',
                       '....wwkk..',
                       '.....wyyn.',
                       '.......yno']),
    'glide2': (-6, -4, ['tkkk...r....',
                        'tkkkkk.r....',
                        '.wkkkkkkr...',
                        '..wwkkkkk...',
                        '...wwkkkkk..',
                        '....wwrrkkn.',
                        '......wzyynn',
                        '.........yno']),
    'dart': (-9, -4, ['......rrr.........',
                      '.......kssrkk..n..',
                      '....kkkkkkswkyynno',
                      '...kkkkwwwwwzyynn.',
                      '.tkwwwwwwwwwzzn...',
                      'ttwwwwwwwwwwz.....',
                      '..wwwwwwww........']),
    'dart2': (-9, -3, ['.......kkkkkkynnn.',
                       '.....kkkkkkrkyynno',
                       '...kkkkrrwwwzyynn.',
                       '..kkwwwwwwwwzz....',
                       'ttwwwwwwwwww......',
                       '..wwwwwwww........']),
    'cruise': (-7, -4, ['..........nnno',
                        '....rrrkkkyyn.',
                        '.....kkkkkyy..',
                        '....kkkkrwz...',
                        '...kkkkkww....',
                        '..kkkkwww.....',
                        '.kkkwww.......',
                        'ktwww.........']),
    'cruise2': (-7, -4, ['..........nnno',
                         '.......kkkyyn.',
                         '.....kkkkry...',
                         '....kkkkrwz...',
                         '...kkkkrrw....',
                         '..kkkkwrw.....',
                         '.kkkwwwr......',
                         '.twww.........',
                         't.............']),
    'dash': (-8, -5, ['.....r.........',
                      '......ss.......',
                      '.......ss...nn.',
                      '.....kkkwwyynno',
                      '...kkwwwwwzyn..',
                      '..wwwwwwwwwz...',
                      'ttwwwwwwww.....',
                      '.twwwwww.......']),
    'dash2': (-8, -3, ['............nn.',
                       '.....kkkrwyynno',
                       '...kkwwwwwzyn..',
                       '..kwwwwwwwwz...',
                       'ttwwwwwwww.....',
                       '..wwwwwws......',
                       '.......r.......']),
    'corner': (-5, -4, ['.......nno',
                        '.....kkyy.',
                        '..rrkkky..',
                        '...kkkrw..',
                        '..kkkrw...',
                        '..kkkw....',
                        '.kkkw.....',
                        '.tw.......',
                        't.........']),
    'corner2': (-4, -5, ['.......o',
                         '......nn',
                         '....kkyy',
                         '...kkky.',
                         '..kkkrw.',
                         '.kkkkr..',
                         '.kkkwr..',
                         'kkkwr...',
                         'kkw.....',
                         't.......']),
    'column': (-3, -6, ['...o.',
                        '...n.',
                        '...n.',
                        '..ky.',
                        '..kkw',
                        '.kkkw',
                        'rkkkw',
                        '.kkk.',
                        '.kkw.',
                        '.kk..',
                        '..t..']),
    'column2': (-3, -6, ['...o.',
                         '...n.',
                         '...y.',
                         '..yy.',
                         '..www',
                         '.rwww',
                         'rkwww',
                         '.kww.',
                         '.kww.',
                         '.kw..',
                         '..t..']),
    'leap': (-3, -6, ['...o.',
                      '...n.',
                      '...n.',
                      '..ky.',
                      '..kkw',
                      '.kkkw',
                      'rkkkw',
                      '.kkw.',
                      '.kkw.',
                      '..kw.',
                      '..t..']),
    'sink': (-2, -5, ['t....',
                      'wk...',
                      'wkk..',
                      'wkk..',
                      'wkkkr',
                      'wwkkr',
                      '.wkk.',
                      '.zyk.',
                      '..yn.',
                      '...o.']),
    # its last half, as it goes out through the hole
    'gone': (-2, -3, ['.kkw', '.kkw', 'kkkw', 'kkw.', 'kk..', 'tt..']),
}

# the Weddell seal, 3 m long: side-on, half turned, turned away. n nose, e eye, m muzzle, l lit back, k coat, p dapple, q pale belly, v its dapple, f flippers
SEAL = (
    (-8, -5, ['.kkk.............',
              'nkekll...........',
              'mmqkkkpkl........',
              '..qqkkkkkkl......',
              '...qqpkkkpkkl....',
              '...fqqqkkkkkkl...',
              '...ff.qqvqkkpkl..',
              '.........qqqkkkl.',
              '............qqkkf',
              '..............fff',
              '...............f.']),
    (-5, -5, ['.kkl.......',
              'kkekkl.....',
              'nqkkpkkl...',
              'mqkkkkkkl..',
              '.qqpkkpkkl.',
              '.ffqqkkkkk.',
              '.f.qqvqkpk.',
              '.....qqqkkf',
              '........fff']),
    (-4, -5, ['...kl...',
              '..kkkl..',
              '.kkpkkl.',
              '.kkkkkk.',
              'fqkkpkkf',
              'f.qkkkkf',
              '...qqkk.',
              '....fkf.',
              '....f.ff']))

# daylight in the hole: pale aqua at the rim, then gold, then white
pk.register_ramps({'uw_day': pk.make_ramp(['#9CDCEC', '#D6F2E0', '#FFEFB0', '#FFF6CE', '#FFFFF4'])})

# the penguin's colours, lit from above
LEGEND = dict(k=('uw_black', 3.4), n=('uw_black', 1.0), o=('uw_coral_orange', 6.4), y=('uw_gold_fish', 6.0), z=('uw_gold_fish', 8.2), w=('uw_white', 8.0), v=('uw_white', 4.0), r=('uw_black', 2.4), s=('uw_white', 3.4), t=('uw_black', 1.6))

PLAN = {
    True: dict(
        horizon=30.0, fade=(10, 27), hole=(45.0, 9.0), outline=((35.5, 9.5), (38.5, 6.2), (41, 6.6), (43.5, 4.0), (47.5, 4.8), (50, 3.4), (53.5, 5.8), (53, 8), (55.5, 10), (52.5, 12.4), (49.5, 11.8), (46.5, 14.2), (43, 12.6), (40.5, 13.4), (38.5, 11.2)),
        water=[(0, 4.4), (27, 4.4), (40, 4.0), (63, 2.8)],
        beams=((47.5, 8.0, 0.20, 1.0, 100, 0.0), (47.0, 5.5, 0.14, 1.7, 94, 0.1), (46.0, 2.4, 0.08, 2.4, 80, 0.2)), lean=-0.22,
        # each plate: the column and row of its middle, its tone, how far it reaches beyond its share, the slant of its light
        plates=((8, 2, 6.6, 1.0, 0.5), (27, 5, 5.2, 0.9, -0.6), (62, 2, 5.8, 1.0, 0.4), (45, 9, 6.2, 1.2, 0.0), (5, 14, 5.0, 1.1, 0.6), (21, 15, 6.2, 1.0, -0.3), (36, 18, 5.0, 1.0, 0.3), (60, 15, 5.0, 1.0, -0.5), (10, 21.5, 5.4, 1.0, 0.0), (27, 22.5, 4.6, 1.0, 0.0), (48, 21, 5.4, 1.1, 0.0), (64, 22, 5.0, 1.0, 0.0)),
        seams=((0, 1), (3, 7), (5, 8), (6, 10)),
        cracks=(((2, 4), (7, 6), (11, 5), (14, 8)),),
        start=1, seal=(48, 46),
        # each lane: the frame of three it moves on, how many moves it runs ahead, its places (move, column, row), its drawings, how long its trail is in bird lengths
        lanes=((0, 0, ((0, 70, 66), (6, 52, 62), (12, 36, 58.5), (16, 24.5, 55), (20, 14.5, 50), (24, 10, 41.5), (28, 15, 32), (32, 25.5, 23.5), (36, 35, 16.5), (40, 42.5, 11), (42, 46, 8)),
                ((0, 'level'), (16, 'bank'), (20, 'turn'), (24, 'rise'), (29, 'up'), (34, 'high'), (39, 'kick')), 1.2),
               (1, 14, ((6, -22, 56), (10, -10, 48), (14, 6, 38.5), (18, 17, 32), (22, 26, 25.5), (26, 36, 17.5), (29, 42, 12.5), (31, 45, 9.5), (32, 46, 8)),
                ((0, 'climb'), (19, 'mid'), (24, 'near'), (28, 'kick')), 1.3),
               (2, 13, ((0, 47, 8), (3, 49, 16), (6, 53, 23), (9, 58, 31), (12, 65, 39), (15, 75, 47)), ((0, 'drop'), (4, 'glide'), (9, 'glide2')), 0.6),
               (2, 5, ((0, 47, 8), (3, 49, 16), (6, 53, 23), (9, 58, 31), (12, 65, 39), (15, 75, 47)), ((0, 'drop'), (4, 'glide'), (9, 'glide2')), 0.6)),
    ),
    False: dict(
        horizon=34.0, fade=(30, 34), hole=(60.0, 11.0),
        outline=((54.6, 12), (55.8, 8.6), (57.6, 8.2), (58.8, 5.4), (61, 6), (64, 4), (70, 8), (70, 15), (64, 17.4), (61.4, 15.8), (59.6, 17.2), (57.4, 14.6)),
        edge=((0, 27), (2, 26), (5, 20), (7, 18), (9, 12), (12, 9), (15, 7), (16.5, 3), (24, 2.6), (31, 3.2), (38, 2.6), (46, 3.2), (48.5, 6.5), (51, 8), (53, 15), (55, 22), (58, 23), (60, 26), (63, 27)),
        water=[(0, 7.0), (14, 6.8), (24, 6.2), (31, 5.4), (42, 4.1), (63, 2.6)],
        beams=((66.0, 9.0, 0.16, 1.0, 110, 0.0), (65.0, 5.5, 0.14, 1.6, 100, 0.1), (64.0, 2.6, 0.08, 2.2, 90, 0.2)), lean=-0.30,
        plates=((3, 4, 6.4, 1.0, 0.5), (27, 1, 6.6, 1.2, -0.4), (50, 3, 5.4, 1.0, 0.4), (60, 12, 5.6, 1.1, 0.0), (4, 17, 5.2, 1.0, 0.0), (60, 24, 5.0, 1.0, 0.0)),
        seams=(),
        cracks=(((1, 5), (4, 8), (5, 11)),),
        start=1, seal=(50, 52),
        lanes=((0, 0, ((0, -12, 80), (6, 0, 71), (12, 12, 62), (18, 24, 53), (24, 36, 45), (28, 45, 39), (33, 55, 31.5), (37, 61, 24), (42, 60.6, 10)),
                ((0, 'shoot'), (9, 'climb'), (19, 'cruise'), (28, 'corner'), (34, 'column'), (39, 'leap')), 1.2),
               (1, 14, ((0, -22, 44), (6, -2, 42), (12, 18, 40), (16, 32, 38.5), (20, 45, 36), (23, 54, 31), (27, 61, 24), (32, 60.6, 10)),
                ((0, 'dart'), (14, 'dash'), (21, 'corner'), (24, 'column'), (29, 'leap')), 1.2),
               (2, 14, ((0, 61, 8), (1, 61, 11), (2, 63, 17), (3, 67, 23), (4, 74, 29)), ((0, 'sink'),), 0.6),
               (2, 6, ((0, 61, 8), (1, 61, 11), (2, 63, 17), (3, 67, 23), (4, 74, 29)), ((0, 'sink'),), 0.6)),
    ),
}


def ceiling(im, P, sun):
    """The sea ice seen from below: unlike plates laid out on a level ceiling over our heads and seen in perspective, the soft dark keels of pressure ridges hanging along most of their joints, thin bright seams along a few. Far off it melts into the water."""
    T = Tones()
    H = P['horizon']
    far = 1 / np.maximum(H - YY, 1.0)
    wx, wz = (XX - 32) * far * 2.4, far * 46
    q = P['plates']
    d = np.stack([np.hypot(wx - (sx - 32) / (H - sy) * 2.4, wz - 46 / (H - sy)) / big for sx, sy, _, big, _ in q])
    order = np.argsort(d, axis=0)
    who, other = order[0], order[1]
    best, second = np.take_along_axis(d, order[:2], 0)
    gap = second - best
    gy, gx = np.gradient(gap)
    edge = gap / np.maximum(np.hypot(gx, gy), 1e-3)          # panel pixels to the nearest joint
    near = np.clip((H - YY) / 18, 0.15, 1.5)                  # how near the ceiling is here
    hx, hy = P['hole']
    light = np.exp(-(np.hypot((XX - hx) / 1.7, YY - hy) / 9.0) ** 1.5)
    tone, slant = np.array([v[2] for v in q])[who], np.array([v[4] for v in q])[who]
    mid = np.array([v[0] for v in q])[who]
    s = tone + slant * np.clip((XX - mid) / 8, -1.4, 1.4) + 0.9 * (vn(XX, YY * 1.8, 6.0, 21) - 0.5) + 0.8 * light
    pair = np.minimum(who, other) * 20 + np.maximum(who, other)
    bright = np.isin(pair, [a * 20 + c for a, c in P['seams']])
    wide = near * (1.5 + 2.4 * vn(XX, YY, 5.0, 33))
    keel = np.exp(-(edge / wide) ** 2) * ~bright
    s = s - 3.4 * keel * (0.75 + 0.5 * vn(XX, YY, 2.4, 34)) * (1 - 0.35 * light)
    s = np.where(bright & (edge < 0.8) & (vn(XX, YY, 6.0, 35) > 0.25), s + 1.2, s)
    a, b = P['fade']
    s = s + (2.3 - s) * ease((YY - a) / (b - a)) ** 1.3
    s = s + 0.9 * sun
    for line in P['cracks']:          # hairline cracks, lit along one side
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            for u in np.linspace(0, 1, 24):
                x, y = int(x0 + (x1 - x0) * u + 0.5), int(y0 + (y1 - y0) * u + 0.5)
                s[y, x] = tone[y, x] + 1.6
                s[y + 1, x] = min(s[y + 1, x], tone[y, x] - 0.2)
    low = YY < H - 1
    if 'edge' in P:          # the face: only the near ice, whose hanging edge has a dark foot with a lit lip
        foot = np.interp(XX, *zip(*P['edge'])) + 1.6 * (vn(XX, 0 * XX, 2.4, 71) - 0.5)
        low = YY < foot
        s = s - 2.2 * ease((YY - foot + 5) / 4) + 1.6 * (YY > foot - 1.2)
    T.put(low, 'uw_ice', whole(np.clip(s, 1.2, 9), 1.5))
    ring = inside(P['outline'], 2.6) & ~inside(P['outline']) & (T.step >= 0)
    T.step[ring] = np.clip(T.step[ring] - 1.8, 1.4, 3.4)
    T.put(inside(P['outline']), 'uw_ice', whole(8.4 - 0.16 * (XX - hx), 2))
    up = inside([(x, y - 2.0) for x, y in P['outline']]) & inside(P['outline'])
    T.put(up, 'uw_day', whole(9.6 - 4.6 * np.hypot((XX - hx) / 10.5, (YY - hy + 2) / 5.5) ** 2, 2))
    over = np.zeros((N, N, 3))
    T.lay(over)
    share = (T.step >= 0) * 1.0 if 'edge' in P else np.round(np.where(T.step < 0, 0, 1 - ease((YY - b + 5 + 3 * (vn(XX, 0 * XX, 9.0, 8) - 0.5)) / 7)) * 8) / 8
    im[:] = im * (1 - share[..., None]) + over * share[..., None]


def inside(outline, grow=0.0):
    """The pixels inside a hand-laid outline, or up to `grow` pixels outside it."""
    q = np.array(outline, float)
    r = np.roll(q, -1, axis=0)
    odd, away = np.zeros((N, N), bool), np.full((N, N), 99.0)
    for (x0, y0), (x1, y1) in zip(q, r):
        cut = (y0 > YY) != (y1 > YY)
        odd ^= cut & (XX < x0 + (YY - y0) * (x1 - x0) / (y1 - y0 if y1 != y0 else 1e-9))
        u = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        away = np.minimum(away, np.hypot(XX - x0 - u * (x1 - x0), YY - y0 - u * (y1 - y0)))
    return odd | (away < grow)


def lane_at(keys, t):
    """The place (column, row) at the time t in moves along a hand-laid lane: keys of (move, column, row)."""
    ts = [q[0] for q in keys]
    i = int(np.clip(np.searchsorted(ts, t, 'right') - 1, 0, len(keys) - 2))
    f = (t - ts[i]) / (ts[i + 1] - ts[i])
    a, b, c, d = (np.array(keys[min(max(j, 0), len(keys) - 1)][1:], float) for j in (i - 1, i, i + 1, i + 2))
    return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def poses(t, table):
    """The drawing at the time t in moves: table of (from move, name); the wings beat every second move."""
    name = [n for a, n in table if t >= a][-1]
    return name + '2' if t // 2 % 2 and name + '2' in BIRDS else name


def put_bird(im, name, x, y):
    """A penguin, its middle at (x, y)."""
    dx, dy, rows = BIRDS[name]
    T = Tones()
    T.sprite(rows, int(math.floor(x + 0.5)) + dx, int(math.floor(y + 0.5)) + dy, LEGEND)
    dark = (T.name == T.index('uw_black')) & (T.step > 3)
    T.step[dark & ~np.roll(T.step >= 0, 1, axis=0)] += 2.4          # light from above along the back
    T.lay(im)


GRAIN = _hash(XX, YY, 3)                # every pixel's own share of bubbles: they stay where the bird let them go, so a trail never shimmers


def silver(im, thick, step=8.2):
    """Lay bubbles where `thick` (0 to 1) passes a pixel's own grain."""
    a = np.round(np.clip(1.5 * (thick - 0.66 * GRAIN), 0, 0.9) * 5) / 5
    im[:] = im * (1 - a[..., None]) + colours('uw_ice', np.full((N, N), step)) * a[..., None]


def trail(keys, t, size, long):
    """How thick the bubbles lie behind a bird: narrow at its feet, wider and thinner the longer ago it passed."""
    out, at, here = np.zeros((N, N)), 0.0, lane_at(keys, t)
    for j in range(1, 90):
        back = lane_at(keys, max(t - j * 0.2, keys[0][0]))
        at = math.hypot(*(here - back))
        if at > 0.44 * size + long:
            break
        if at < 0.44 * size:
            continue
        u = (at - 0.44 * size) / long
        wide = size * (0.055 + 0.16 * u)
        d = np.hypot(XX - back[0], YY - back[1])
        out = np.maximum(out, (1 - u) ** 0.7 * ease((wide + 0.9 - d) / 1.3))
    return out


def burst(P, since):
    """The bubbles that churn under the hole after a bird has gone through it: they spread and thin over six moves."""
    if not 0 <= since < 6:
        return np.zeros((N, N))
    hx, hy = P['hole']
    r = np.hypot((XX - hx) / (5 + 1.3 * since), (YY - hy - 3 - 0.7 * since) / (2.6 + 0.9 * since))
    return 0.95 * (1 - since / 6) * ease(1.5 - r)


COAT = dict(v=('uw_skin_grey', 6.4), n=('uw_skin_grey', 1.0), e=('uw_skin_grey', 0.5), m=('uw_skin_grey', 7.0), l=('uw_skin_grey', 7.2), k=('uw_skin_grey', 5.2), p=('uw_skin_grey', 3.6), q=('uw_skin_grey', 7.8), f=('uw_skin_grey', 3.6))


def seal(im, x, y, t):
    """The Weddell seal: it hangs facing left, turns slowly to the right and turns back."""
    n = (1, 1, 1, 1, 1, 2, 3, -3, -2, -1, -1, -1, -1, -2, -3, 3)[t % TICKS]
    dx, dy, rows = SEAL[abs(n) - 1]
    T = Tones()
    T.sprite(rows, x + dx if n > 0 else x + 1 - dx - len(rows[0]), y + dy, COAT, flip=n < 0)
    T.lay(im)


def shown(name, x, y):
    """How many pixels of a bird are on the panel."""
    dx, dy, rows = BIRDS[name]
    x, y = math.floor(x + 0.5) + dx, math.floor(y + 0.5) + dy
    return sum(ch != '.' and 0 <= x + i < N and 0 <= y + j < N for j, row in enumerate(rows) for i, ch in enumerate(row))


def movers(P, k):
    """Every penguin at the frame k, [(size, drawing, column, row)], and how thick the bubbles lie. A lane's bird number n is drawn at the time t + 16 n: in one loop each takes the place of the one ahead, so the loop closes by itself. As many come down as go up."""
    flock, thick = [], np.zeros((N, N))
    for slot, late, keys, table, long in P['lanes']:
        end, rising = keys[-1][0], keys[-1][2] < 20
        for n in range(-1, 4):
            t = tick(k, slot) + P['start'] + late + TICKS * n
            thick = np.maximum(thick, burst(P, t - end) if rising else 0.8 * burst(P, t))
            if not (keys[0][0] if rising else 1) <= t <= end:
                continue
            x, y = lane_at(keys, t)
            name = poses(t, table)
            if rising and t == end:
                name = 'gone'
            size = max(len(BIRDS[name][2]), len(BIRDS[name][2][0]))
            thick = np.maximum(thick, trail(keys, t, size * 1.1, long * size))
            if name == 'gone' or shown(name, x, y) >= 14:          # no lone bill or tail at the panel's edge
                flock.append((size, name, x, y))
    return flock, thick


CALM = (XX >= 10) & (XX <= 54) & (YY < 28)


def scene(art, k=0):
    """One frame as a picture."""
    P, p = PLAN[art], beat(k)
    hx, hy = P['hole']
    sun = shafts(P['beams'], p, P['lean']) * ease((YY - hy - 2) / 8)
    if not art:          # nothing changes behind the clock and the date
        sun = np.where(CALM, 0, sun) * ease((YY - 22) / 14)
    T = Tones()
    T.put(YY < N, 'uw_open', whole(np.clip(water(P['water'], 0.5) + sun, 0, 10), 4))
    im = np.zeros((N, N, 3))
    T.lay(im)
    ceiling(im, P, sun)
    seal(im, *P['seal'], tick(k, 2) + P['start'])
    flock, thick = movers(P, k)
    silver(im, thick * (YY > hy) * (art | ~CALM))
    for _, name, x, y in sorted(flock):
        put_bird(im, name, x, y)
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'penguins')


if __name__ == '__main__':
    water_behind = PLAN[False]['water']
    assert np.interp(range(4, 26), *zip(*water_behind)).min() - 0.25 >= SAFE['uw_open']          # the wander of the bands is a quarter step either way
    skies = {'sunlit water': [(y, pk.shade('uw_open', float(np.interp(y, *zip(*water_behind))))) for y in range(26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
