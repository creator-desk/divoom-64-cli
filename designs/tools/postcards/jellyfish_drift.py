"""Jellyfish Drift: moon jellies drifting through shafts of sun in open blue water, a small snorkeller high above. Opener of the Below the Surface series.

The picture: clear open water with no bottom in sight, bright under the surface and indigo far down. Sun falls in broad shafts from the upper right to the lower left. Moon jellies (Aurelia aurita) of five sizes drift up and to the left on one slanting current. Each is a shallow see-through saucer, bright only on its sunny upper rim, with a soft scalloped margin, a fringe of short hairs, four foreshortened horseshoe rings in orchid and violet, and four short arms that trail behind as one frilly cluster. A snorkeller lies level at the surface in a navy suit and orange fins.

Scale, measured on the drawing. The snorkeller is 15 px from hand to fin tip, about 2.6 m, so 5.8 px to the metre. A bell 35 cm across would be 2 px at that distance. The large jelly is 22 px across and so about eleven times nearer to us; the second (17 px) about eight times, the middle ones (12 px) six, the small (8 px) four, the far (5 px) two and a half.

The story, one a loop: the drift moves one place along its current; the large jelly closes its bell twice, rises through a shaft and sinks back, and one of its rings lights up in the sun; the snorkeller fins across, pauses to look down, and turns back (on the face the swimmer keeps one place beside the clock, finning).

The motion: a bell has four drawings (open, half closed, closed, opening), and closing lifts it 2 px. Each group of jellies moves on its own frame of every three (`tick`), so no one step redraws the whole drift. Number n of a lane is drawn at the time t + 16 n, so the loop closes by itself.

The face: plain blue for the clock and date; the drift passes below them and up both sides, and nothing moves at columns 10 to 54 above row 28.

For the series: the uw_ ramps; TEXT for sunlit water and TEXT_LIGHT for deep water; SAFE, the lowest step of each ramp that may lie behind TEXT at 4.5:1, and SAFE_LIGHT, the highest that may lie behind TEXT_LIGHT (None: no step may); Tones, water, shafts, surface, bubbles, bent_light, glow, cone, school, jelly, snorkeller and diver. This picture uses only water, shafts, surface, jelly and snorkeller; the rest were tried in still scenes and short films.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'jellyfish-drift'
FRAMES, SPEED = 48, 200
META = {"title": "Jellyfish Drift", "category": "nature",
        "description": "A wide drift of moon jellies pulses through shafts of sun in open blue water, with a small snorkeller high above. #jellyfish #ocean #pixelart"}
# the series' dark pair, for sunlit water: a clock in deep navy and a date in plum
TEXT = ('#06164A', '#4A0840')
# the series' light pair, for deep and dark water: a clock in ice white and a date in living-light cyan
TEXT_LIGHT = ('#F2FCFF', '#86F2E6')
SAFE = {
    'uw_column': 5.9, 'uw_surface': 0.8, 'uw_shallow': 3.0, 'uw_open': 5.8, 'uw_teal': 5.6, 'uw_indigo': 7.8, 'uw_abyss': None, 'uw_shaft': 2.7, 'uw_ice': 3.8, 'uw_sand': 2.7,
    'uw_deep_sand': 7.0, 'uw_rock': 5.6, 'uw_basalt': 8.1, 'uw_mineral': 6.2, 'uw_rust': 6.7, 'uw_coral_pink': 4.3, 'uw_coral_orange': 4.5, 'uw_coral_violet': 5.5, 'uw_coral_gold': 3.7,
    'uw_sponge_red': 6.2, 'uw_soft_coral': 4.4, 'uw_seagrass': 4.6, 'uw_root': 6.2, 'uw_jelly': 0.5, 'uw_ring': 3.1, 'uw_silver': 3.8, 'uw_gold_fish': 3.1, 'uw_skin_grey': 5.1,
    'uw_whale_shark': 5.8, 'uw_white': 1.3, 'uw_black': 8.0, 'uw_glow_cyan': 4.7, 'uw_glow_violet': 6.2, 'uw_glow_amber': 5.2, 'uw_lamp': 4.6, 'uw_red_lamp': 7.2, 'uw_skin': 5.1, 'uw_suit':
    7.2, 'uw_fin_orange': 3.4, 'uw_fin_yellow': 2.4, 'uw_fin_coral': 4.5}
SAFE_LIGHT = {
    'uw_column': 3.9, 'uw_surface': None, 'uw_shallow': 0.6, 'uw_open': 3.8, 'uw_teal': 3.6, 'uw_indigo': 6.3, 'uw_abyss': 8.6, 'uw_shaft': 0.9, 'uw_ice': 2.2, 'uw_sand': 0.9,
    'uw_deep_sand': 4.9, 'uw_rock': 3.6, 'uw_basalt': 6.4, 'uw_mineral': 4.5, 'uw_rust': 4.7, 'uw_coral_pink': 2.4, 'uw_coral_orange': 2.6, 'uw_coral_violet': 3.5, 'uw_coral_gold': 1.9,
    'uw_sponge_red': 3.9, 'uw_soft_coral': 2.5, 'uw_seagrass': 2.4, 'uw_root': 4.2, 'uw_jelly': None, 'uw_ring': 0.5, 'uw_silver': 2.2, 'uw_gold_fish': 1.6, 'uw_skin_grey': 3.2,
    'uw_whale_shark': 3.8, 'uw_white': None, 'uw_black': 6.6, 'uw_glow_cyan': 3.3, 'uw_glow_violet': 4.3, 'uw_glow_amber': 3.6, 'uw_lamp': 3.2, 'uw_red_lamp': 5.2, 'uw_skin': 3.2, 'uw_suit':
    5.5, 'uw_fin_orange': 1.8, 'uw_fin_yellow': 1.0, 'uw_fin_coral': 2.4}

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
TICKS = FRAMES // 3                   # 16 moves a loop for what must share the 5% flash limit: each group moves on its own frame of every three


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
SUN = (0.62, -0.78)                   # toward the sun on the panel (right, down): high on the right, above the surface
LEAN = -0.52                          # columns a shaft of sun moves for each row down: from the upper right to the lower left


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


# ---- water and light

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


def surface(T, depth=3, p=0, seed=9, ramp='uw_surface', strong=1.0):
    """The surface seen from below along the panel's top: `depth` rows of bright water broken by long level lenses of blue, smaller toward its lower edge, which is ragged. Each lens swells and fades once a loop in its own time."""
    edge = depth - 1 + 1.9 * vn(XX, 0 * XX, 5.0, seed)
    lens = vn(XX / (2.6 - 0.35 * YY).clip(1.2), YY * 1.35, 2.0, seed + 1)
    own = 2 * math.pi * vn(XX, YY * 3, 9.0, seed + 2)
    s = 7.6 - 1.1 * YY + 3.4 * (lens - 0.42) + 0.55 * np.sin(TURN * p + own)
    T.put(YY <= edge, ramp, whole(s * strong, 2))


def bubbles(T, strings, p, ramp='uw_white'):
    """Short strings of bubbles that climb hand-laid paths: (first pose, [(column, row), ...] from the bottom up, how many, poses to climb). Two to four single dots, 3 to 4 rows apart, each growing paler as it rises; a string starts and ends out of sight, or
    under whatever lets it go."""
    for start, path, many, long in strings:
        ys = [q[1] for q in path]
        for i in range(many):
            u = (p - start) % BEATS / long - i * 3.5 / (ys[0] - ys[-1])
            if 0 <= u <= 1:
                y = ys[0] + (ys[-1] - ys[0]) * u
                T.dot(np.interp(-y, [-r for r in ys], [q[0] for q in path]) + (0.5 if i % 2 else 0), y, ramp, 5.0 + 3.5 * u - 0.6 * i)


def bent_light(p, top, seed=3, strong=2.2):
    """The steps that bent light adds to a sandy bottom below the row `top`: wide, nearly level meshes, small far off and large near us, that slide one mesh sideways a loop. Add it to uw_sand, uw_rock or a back in the shallows with Tones.lay(lift=...)."""
    deep = np.clip(YY - top, 0, None) + 1.5
    u, v = (XX - 31.5) / deep ** 0.55 * 0.62, 5.0 * np.log(deep)
    ph = TURN * p
    a = np.sin(u + 0.9 * np.sin(v * 1.3 + ph) + 0.6 * np.sin(0.53 * u - v))
    b = np.sin(0.83 * u - 1.1 * np.sin(v * 1.1 - ph + 1.7) + 1.3 * v + seed)
    line = np.exp(-((a + b) / 0.42) ** 2)
    return np.where(YY >= top, strong * line, 0.0)


def glow(x, y, reach=10.0, steps=3.0, flat=1.0):
    """The steps a light at (x, y) adds around it, strongest at its heart and gone at about twice `reach`: for an animal's own light, a lamp's haze, a torch on rock. flat under 1 squashes it."""
    return steps * np.exp(-(np.hypot(XX - x, (YY - y) / flat) / reach) ** 2)


def cone(x, y, angle, half=0.20, reach=34.0, steps=4.0):
    """The steps a lamp's beam adds: a wedge from (x, y) toward `angle` (radians, 0 right, positive down), `half` radians to either side, soft at its edges and fading along its length."""
    d, a = np.hypot(XX - x, YY - y), np.arctan2(YY - y, XX - x)
    off = np.abs((a - angle + math.pi) % (2 * math.pi) - math.pi)
    return steps * ease((half - off) / (half * 0.55)) * np.clip(1 - d / reach, 0, 1) ** 0.7


def school(T, outline, p, size=2, glint=6.0, seed=5, ramp='uw_silver', back=3.0, flow=1):
    """Many small fish as one mass. outline: hand-laid (column, row, half width, half height) ovals that make its body; the fish are 2 to 3 px dashes on a staggered lattice, each a dark back over a paler side, denser at the heart and thinned at the edge, all heading
    the way of `flow` (1 right, -1 left). One wide glint travels through the mass once a loop, `glint` steps bright; the fish keep their places, so nothing jitters."""
    body = np.full((N, N), 9.0)
    for x, y, a, b in outline:
        body = np.minimum(body, np.hypot((XX - x) / a, (YY - y) / b))
    x0, x1 = min(q[0] - q[2] for q in outline), max(q[0] + q[2] for q in outline)
    y0, y1 = min(q[1] - q[3] for q in outline), max(q[1] + q[3] for q in outline)
    front = x0 - 14 + (x1 - x0 + 28) * ((p / BEATS + 0.3) % 1.0)          # off the mass at both ends, so the loop closes unseen
    for j, y in enumerate(range(math.floor(y0), math.ceil(y1) + 1, 2)):
        for i, x in enumerate(range(math.floor(x0) - 3, math.ceil(x1) + 3, size + 2)):
            gx, gy = x + 2 * (j % 2) + int(2 * _hash(float(i), float(j), seed)), y + int(1.4 * _hash(float(i), float(j), seed + 1))
            if not (0 <= gx < N and 0 <= gy < N) or body[gy, gx] > 0.86 + 0.30 * _hash(float(i), float(j), seed + 2):
                continue
            lit = glint * math.exp(-((gx - front + 0.5 * (gy - y0)) * flow / 7.0) ** 2)
            for c in range(size + 1):
                head = c == (size if flow > 0 else 0)
                T.dot(gx + c, gy, ramp, back + (0.8 if head else 0) + 0.5 * lit)
                if 0 < c + (flow < 0) <= size:
                    T.dot(gx + c, gy + 1, ramp, back + 2.6 + 0.6 * lit)


# ---- the jellies. The bell: k its rim on the sunny upper side, l the rim turning away, u the bell near the sun, o the bell, h and i its soft scalloped lower margin, p and q the stomach seen through it, f and g the fringe.
# Rings: a far, b and c near, where only c lights up in a shaft. The arms, one frilly cluster: x a ruffle's edge, y its body, z thin tissue. Only in the small and far ones: n the margin, r and s a ring and its shade, m and w an arm

MILK = {'k': ('uw_jelly', 8.0, 0.86), 'l': ('uw_jelly', 6.0, 0.60), 'u': ('uw_jelly', 6.0, 0.48), 'o': ('uw_jelly', 4.5, 0.30), 'h': ('uw_jelly', 6.5, 0.50), 'i': ('uw_jelly', 5.0, 0.36), 'p': ('uw_jelly', 6.0, 0.40),
        'a': ('uw_ring', 4.6, 0.50), 'b': ('uw_ring', 5.2, 0.66), 'c': ('uw_ring', 5.8, 0.70), 'x': ('uw_jelly', 7.0, 0.62), 'y': ('uw_jelly', 6.0, 0.40), 'z': ('uw_jelly', 5.5, 0.24),
        'f': ('uw_jelly', 7.0, 0.52), 'g': ('uw_jelly', 6.0, 0.22), 'n': ('uw_jelly', 9.5, 0.90), 'q': ('uw_jelly', 6.0, 0.52),
        'r': ('uw_ring', 7.6, 0.92), 's': ('uw_ring', 4.4, 0.72), 'm': ('uw_jelly', 7.0, 0.74), 'w': ('uw_jelly', 5.5, 0.46)}

# The large jelly, 22 px across its open bell, seen a little from above and leaning to the right: open and flat, half closed, closed, gliding. Its four rings make a clover that leans with it: two small far ones near the top, two larger near ones, no two level. (rows below the sprite's own corner, rows)
LARGE = (
    (3, ['.......lkkk...............',
         '....illuuuukkkk...........',
         '...iuuuoooouaaukkk........',
         '..iuooooobbaoaoaaukk......',
         '..hooooobooooooooauuk.....',
         '..hoooooboppooooaooouk....',
         '..fihoooobpcppppooooouk...',
         '.g..fhiooopcppcpooooool...',
         '......fhhippccpoooooooh...',
         '.....g..yzyxyzpoooooooh...',
         '........yyyxyyhihhihhif...',
         '........xyxxyzx.f.f.f.g...',
         '......yzzyxxyxg...g.......',
         '.......yzzyy..............',
         '........xzyxx.............',
         '.......yzyxx..............',
         '.......zyz................',
         '......zx..................',
         '......y...................']),
    (2, ['........lkkkk.............',
         '.....llluuuuukkk..........',
         '....iuuuooooaauukk........',
         '...iuoooobbaoaoouukk......',
         '...hoooobooooooaaouuk.....',
         '...hoooobooooooooaook.....',
         '...fhoooobpcppooaoooul....',
         '..g..ihooopcppcooooool....',
         '.....f.hihppccpooooooh....',
         '.......f.yyxyppooooooh....',
         '......g..xxxyhihhihhif....',
         '.......yzyxxyzxf.f.f......',
         '.......yzzyxyy.g...g......',
         '.........xyxyy............',
         '........yyxyzzx...........',
         '.......yyxyy..............',
         '.........zy...............',
         '........yzz...............',
         '........yz................',
         '........x.................']),
    (1, ['.........lkkkkk...........',
         '.......lluuuuuukk.........',
         '......iuuoooaaouuk........',
         '......ioobbaoaooouk.......',
         '.....ioobooooooaaouk......',
         '.....hoobooooooooaok......',
         '.....hoooboppoooaool......',
         '.....hhoooocpppooool......',
         '......fioopcppcooooi......',
         '......g.hyxyccoooooi......',
         '.......g.xxyhihhihh.......',
         '.......yzyxxyzx.ff........',
         '........yyxxyy.g.g........',
         '.........xxyzzx.g.........',
         '........yxyzzyx...........',
         '........yyzzy.............',
         '........xyzyx.............',
         '.......yyyzx..............',
         '........xx................',
         '.........x................',
         '.........y................',
         '........x.................']),
    (2, ['.......llllkkkkk..........',
         '.....iiuuuuuaauukk........',
         '.....iuooooaoaoouuk.......',
         '....ioooobbooooaaouk......',
         '....hooobooooooooaouk.....',
         '....hooobooppoooaoook.....',
         '.....hooobpcpppoooool.....',
         '.....fihoopcppcoooooh.....',
         '.....g.fhihhccpoooooh.....',
         '.......g.xxyzyxohhihh.....',
         '.......gyxxyzyxi.ff.......',
         '........yxyzzyyfg.g.......',
         '.........xzzyxxy.g........',
         '........yyzyxxyx..........',
         '.......yyzyxy.............',
         '........xzyxy.............',
         '........yyzxx.............',
         '........zxz...............',
         '.........yx...............',
         '........z.z...............',
         '.......z..................']))
# The second, 17 px, leaning the other way.
SECOND = (
    (4, ['..........kkkkkkk....',
         '........kkuuuuuuul...',
         '......kkuaaoooooul...',
         '.....kuboooaooaooh...',
         '....lubooooooooah....',
         '...luoobocpppohif....',
         '..luooooocppch.......',
         '..iooooooocczyxg.....',
         '..hihoihhyxxyzyx.....',
         '..f.fhf.f.yxyzyy.....',
         '..g...g.....xzyxy....',
         '...........yyzyxx....',
         '...........yyzy......',
         '..............zx.....',
         '...............z.....',
         '................x....']),
    (3, ['..........kkkkk......',
         '.......kkkuuuuuk.....',
         '......kuuaaooooul....',
         '.....kuboooaooaoul...',
         '....luboooooooooh.f..',
         '...luoobocpppooh.....',
         '...looooocppcohif....',
         '...iooooooccoh..g....',
         '...hooooiyxxzy.......',
         '...fhihh..xxyzy......',
         '...g.f.f.yyxyzx......',
         '.......g.yzyxy.......',
         '...........xyxyy.....',
         '............yxyzx....',
         '...........yzxy......',
         '.............zzx.....',
         '..............z.z....',
         '...............x.....']),
    (2, ['.........kkk.........',
         '.......kkuuukk.......',
         '......kuaaoouul......',
         '.....luboooaooul.....',
         '.....lbooooooaoi.....',
         '....loobocppoaoi.....',
         '....ioooocppcohf.....',
         '....ioooooccoih.g....',
         '.....hoohyxyy........',
         '......ih..xxzzx......',
         '......g.yzyxyzx......',
         '........gyyxyy.......',
         '...........xxzzx.....',
         '..........yxyzyx.....',
         '..........yxzy.......',
         '............xyx......',
         '...........xxzz......',
         '.............zx......',
         '..............x......']),
    (2, ['.........kkk.........',
         '.......kkuuukkk......',
         '......kuaaoouuul.....',
         '.....kuboooaoooul....',
         '....luboooooooaoh....',
         '....loobocpppoaoh....',
         '....loooocppcooi.....',
         '....ioooooccohhf.....',
         '....hoooohxyzyx......',
         '....hihhihxyzzxx.....',
         '....f.f.fyxyzzy......',
         '......g....xzzxy.....',
         '..........yyzyxyx....',
         '..........yyzyy......',
         '............xyy......',
         '.............yyz.....',
         '............z.yx.....',
         '...............z.....',
         '...............z.....']))
# Middle ones, 12 px across: three that lean three ways, each open, half closed, closed and (the half closed again) gliding.
MIDDLE = (
    ((3, ['..iilkkk......',
          '.iuaauukk.....',
          '..hbooaouuk...',
          '..fibocpooauk.',
          '.....hcccpool.',
          '....yxyy.ihhi.',
          '....xxzy..f...',
          '..yzxyzx......',
          '..yzy.........',
          '....xx........',
          '....y.........']),
     (2, ['....lkkk......',
          '...iuaaukk....',
          '..iubooauuk...',
          '..ioboooaoul..',
          '...hhocpool...',
          '...f..cccooi..',
          '....xyyxhhi...',
          '...yxzyx.f....',
          '...yxzy.......',
          '.....xy.......',
          '....zxx.......']),
     (2, ['.....lkkk.....',
          '....iuaauk....',
          '...iubooouk...',
          '...iobooaok...',
          '...fhocpoul...',
          '..g..hccooh...',
          '.......hhih...',
          '....yyyy.f....',
          '.....xyy......',
          '...yyxzx......',
          '...yzxy.......',
          '.....xy.......',
          '.....xzx......',
          '.....x........'])),
    ((2, ['......kkkkk...',
          '....kkaauuul..',
          '...kubooaoul..',
          '..luoboocoh...',
          '..looocpcoh...',
          '.ioooooccf....',
          '.hihhihxzx....',
          '...f..yxyzxx..',
          '.......yxzy...',
          '.........xyy..',
          '..........yx..']),
     (2, ['......kkkk....',
          '....kkaauul...',
          '...kubooauul..',
          '..lubooooaoh..',
          '..looocppoi...',
          '..ioooccohf...',
          '..hhihyxyy....',
          '..f....xyzy...',
          '......yyxyx...',
          '......yzyy....',
          '.........xy...',
          '..........yx..',
          '..........x...']),
     (2, ['.....kkkk.....',
          '....kuaaul....',
          '...lubooaul...',
          '...lobooaoh...',
          '...iooocpoh...',
          '...hoocci.....',
          '...hhixzx.....',
          '....fyxyzx....',
          '......yyzy....',
          '........xyy...',
          '.......yzxx...',
          '.......zx.....',
          '........x.....'])),
    ((3, ['....lkkkkk....',
          '..iluaauukkk..',
          '.iubooooaooul.',
          '.iobocpooaooh.',
          '..hhiccchihh..',
          '..f..xzyx.f...',
          '....yxyzxx....',
          '....yxyy......',
          '......xyy.....',
          '......zxx.....',
          '......x.......']),
     (3, ['....llkkkk....',
          '...iuaauukk...',
          '..iubooooaol..',
          '..ioobcpoaoi..',
          '..fhhoccohhi..',
          '....h...ih.f..',
          '....yyxy......',
          '.....xxzy.....',
          '....yyxyx.....',
          '....yzyy......',
          '.......xx.....',
          '.......x......']),
     (2, ['.....kkkkk....',
          '....luaauuk...',
          '...iuboooak...',
          '...iobcpooal..',
          '...hoocpcoul..',
          '...fihcchhif..',
          '..g..xzx..f.g.',
          '....yxyyx.....',
          '....yxyy......',
          '......xyy.....',
          '.....yzxx.....',
          '......x.......'])))
# Small ones, 8 px, and the far ones, 5 px.
SMALL = (
    ((0, ['..kkkk..',
          '.kurruk.',
          'nosuoruk',
          '.nnooouk',
          '..wnnnn.',
          '..m.w...',
          '.w.m....']),
     (0, ['..kkkk..',
          '.kurruk.',
          '.nosuouk',
          '.nnoook.',
          '..wnnn..',
          '..m.m...',
          '.w..w...']),
     (-1, ['..kkkk..',
           '.lurruk.',
           '.lousok.',
           '.nooouk.',
           '.nnnnn..',
           '..mwm...',
           '..m.m...',
           '.w..w...'])),
    ((0, ['...kkkk.',
          '.lkurruk',
          'lloosoon',
          'loqonnn.',
          '.nnnwm..',
          '...m..m.',
          '....w...']),
     (0, ['...kkk..',
          '..kurruk',
          '.lloosun',
          '.loqonn.',
          '..nnwm..',
          '...m.wm.',
          '....w...']),
     (-1, ['...kkk..',
           '..lurrk.',
           '..losuk.',
           '..loqun.',
           '..nnnn..',
           '...mwm..',
           '...m..m.',
           '....w...'])))
FAR = (
    ((0, ['.kkk.',
          'krruk',
          'nonnn',
          '.w.w.']),
     (0, ['.kkk.',
          '.rru.',
          '.nnn.',
          '.w.w.']),
     (-1, ['.kk..',
           'lrrk.',
           'louk.',
           '.nn..',
           '.ww..'])),
    ((0, ['..kk.',
          '.lruk',
          'nnonn',
          '.w.w.']),
     (0, ['..kk.',
          '.lruk',
          '.nnn.',
          '..ww.']),
     (-1, ['..kk.',
           '.lruk',
           '.louk',
           '..nn.',
           '..w.w'])))


def jelly(im, rows, x0, y0, clear=1.0, sun=None, rings=0.0, flip=False, haze=0.0):
    """Lay a moon jelly over the painted picture, half clear, so that the water and whatever is behind show through the bell. clear: how solid it stands (1 near us, 0.6 far off); haze: how far its white sinks toward the blue of far water, 0 to 1;
    sun: the steps of sunlight at each pixel, which whiten the bell; rings: steps added to its lit ring (c; in the small ones every ring)."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            x, y = x0 + i, y0 + j
            if ch not in MILK or not (0 <= x < N and 0 <= y < N):
                continue
            ramp, step, a = MILK[ch]
            lit = 0.0 if sun is None else float(sun[y, x])
            step = step - 4.0 * haze + 0.6 * lit + (rings if ch in 'rsc' else 0)
            a = min(0.96, a * clear * (1 + 0.10 * lit) + (0.04 * rings if ch in 'rsc' else 0))
            im[y, x] = im[y, x] * (1 - a) + colours(ramp, whole(np.array(step), 2)) * a


# ---- the snorkeller: 15 px from hand to fin tip, level at the surface, seen from a little below, heading left. h hair, s skin, g mask, y snorkel, t suit, T its underside, l and L the far and the near leg, d and F their fins

SWIMMER = {
    # the far leg level and the near one kicking down; passing; the near one level and the far one down; upright in the water, turning
    'down': ['...y...........',
             '.hhy...........',
             '.hhtttt........',
             '.gsttttTlllldd.',
             '..ssTTTTLL..ddd',
             '.s.......LLF...',
             's..........FFF.'],
    'pass': ['...y...........',
             '.hhy...........',
             '.hhtttt........',
             '.gsttttTlll....',
             '..ssTTTTLLLddd.',
             '.s.......LLFFF.',
             's............FF'],
    'up': ['...y...........',
           '.hhy...........',
           '.hhtttt......FF',
           '.gsttttTLLLLFFF',
           '..ssTTTTll.....',
           '.s.......lld...',
           's..........ddd.'],
    'turn': ['...y..',
             '.hhy..',
             '.hgs..',
             '.tttt.',
             's.tT.s',
             '..tT..',
             '..lL..',
             '..l.L.',
             '.dd.FF']}
SUIT = dict(h=('uw_suit', 0.6), s=('uw_skin', 5.0), g=('uw_fin_yellow', 5.4), y=('uw_fin_yellow', 6.4), t=('uw_suit', 3.6), T=('uw_suit', 1.8), l=('uw_skin', 3.6), L=('uw_skin', 4.8), F=('uw_fin_orange', 4.4), d=('uw_fin_orange', 2.8))


def snorkeller(T, x, y, kick, look=False, flip=False, legend=SUIT):
    """A small snorkeller lying level at the surface. (x, y): the corner of the 15 x 7 px drawing, the snorkel's tip on its first row; kick: 'down', 'pass' or 'up', or 'turn', upright and 6 px wide; look: the face turned down to the water below, the arm drawn in."""
    rows = list(SWIMMER[kick])
    if look:
        rows[2], rows[3], rows[4], rows[5], rows[6] = '.hh' + rows[2][3:], '.hs' + rows[3][3:], '.gss' + rows[4][4:], '...s' + rows[5][4:], '.' + rows[6][1:]
    T.sprite(rows, x, y, legend, flip=flip)


DIVER = {
    # 14 px from hand to fin tip, swimming level; trimmed slightly head down, hovering
    'swim': ['....kk........',
             '.hhkkkk.......',
             '.gstttttllldd.',
             '..sTTTTLLl..dd',
             '.s.....LLLFF..',
             'b.........FFF.'],
    'kick': ['....kk.....FF.',
             '.hhkkkk..LFFF.',
             '.gstttttLLL...',
             '..sTTTTLlll...',
             '.s.......lldd.',
             'b...........d.'],
    'hover': ['.hh...',
              '.gskk.',
              '.ttkk.',
              'sttkk.',
              'b.TT..',
              '..Ll..',
              '..L.l.',
              '..LFdd',
              '.FF...']}
KIT = dict(SUIT, k=('uw_silver', 5.6), b=('uw_lamp', 9.0))


def diver(T, x, y, pose, flip=False, legend=KIT, light=0.0):
    """A small diver with a tank and a torch in the hand: 'swim' and 'kick' by turns, or 'hover'. No brand, no knife; keep 3 px of clear water round every one."""
    T.sprite(DIVER[pose], x, y, legend, flip=flip, light=light)


# ---- the picture

def lane_at(keys, t):
    """A place along a hand-laid lane: keys of (column, row), one for each loop of time."""
    u = t / TICKS
    xs, ys = [q[0] for q in keys], [q[1] for q in keys]
    i = min(max(int(math.floor(u)), 0), len(keys) - 2)
    f = u - i
    a, b, c, d = (np.array(keys[min(max(j, 0), len(keys) - 1)], float) for j in (i - 1, i, i + 1, i + 2))
    if xs[i] == xs[i + 1] and ys[i] == ys[i + 1]:
        return b
    return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


# the bell's drawing and the rows it has lifted at each move since it began to close: half closed, closed for two, gliding for three, then open and sinking back
PULSE = ((1, 0), (2, -2), (2, -2), (3, -2), (3, -2), (3, -2), (0, -1), (0, -1))


def pulse(t, starts, loop=None):
    """(Drawing, rows lifted) at the time t in moves, for a bell that closes at each of `starts` (round and round with `loop`). Two bells whose starts lie 4 moves apart, each closing every 8, are never redrawn on the same move."""
    since = [(t - s) % loop if loop else t - s for s in starts if loop or t >= s]
    return PULSE[min(since)] if since and min(since) < len(PULSE) else (0, 0)


def times(seed, long):
    """The moves at which a jelly on a lane closes its bell: 7 to 10 apart (4 to 6 seconds), its own order for each lane."""
    out, t = [], -5
    while t < long:
        out.append(t)
        t += 7 + int(3.99 * _hash(float(len(out)), 3.0, seed))
    return out


# The lanes: (size, how solid, haze, the frame of three it moves on, seed of its pulses, moves it runs ahead, places one loop apart). Found by trying many timings and keeping one where no two jellies touch in any pose.
ART_LANES = (
    ('MIDDLE', 1.0, 0.0, 1, 94, 13, ((90, 41), (63, 23), (49, 22), (20, 8), (3, 6), (-24, 4))),
    ('SMALL', 0.92, 0.1, 1, 81, 12, ((68, 79), (41, 67), (29, 57), (15, 56), (-9, 41))),
    ('SMALL', 0.9, 0.15, 0, 15, 8, ((81, 38), (58, 37), (37, 35), (28, 22), (11, 21), (1, 22), (-10, 15))),
    ('FAR', 0.8, 0.3, 2, 2, 10, ((74, 29), (66, 15), (56, 15), (48, 13), (37, 9))))
FACE_LANES = (
    ('SMALL', 0.92, 0.1, 1, 50, 15, ((46, 71), (35, 58), (34, 45), (30, 31), (14, 30), (-1, 30), (0, 17), (-9, 5))),
    ('SMALL', 0.9, 0.15, 1, 60, 10, ((72, 44), (58, 30), (57, 16), (66, 7))),
    ('FAR', 0.8, 0.35, 0, 10, 13, ((72, 46), (64, 41), (54, 34), (48, 33), (42, 31))))
PLAN = {
    True: dict(
        water=[(0, 8.5), (5, 7.75), (14, 6.5), (26, 5.0), (40, 3.5), (54, 2.25), (63, 1.5)], depth=3,
        beams=((42, 4.6, 0.10, 2.3, 62, 0.0), (74, 4.6, 0.08, 2.0, 66, 0.35), (20, 2.4, 0.04, 1.4, 34, 0.6)),
        large=(8, 30), second=(42, 44),
        lanes=ART_LANES,
        swimmer=(43, 1),
    ),
    False: dict(
        water=[(0, 8.5), (4, 8.0), (14, 7.5), (25, 7.0), (33, 5.25), (44, 3.5), (55, 2.25), (63, 1.5)], depth=3,
        beams=((46, 4.6, 0.10, 2.0, 66, 0.0), (80, 5.0, 0.08, 1.9, 74, 0.35)),
        large=(6, 41), second=(42, 43),
        lanes=FACE_LANES,
        swimmer=(47, 1),
    ),
}
SETS = dict(FAR=FAR, SMALL=SMALL, MIDDLE=MIDDLE)


def lane(size, starts, late, keys, t0):
    """The jellies of one lane at the move t0: [(its rows, column, row, how much of it shows)]. Each moves to the place of the one ahead in one loop: number n is drawn at t0 + late + 16 n, so the loop closes by itself. What a jelly looks like may depend only on that time, never on n,
    or it would change at the seam: so each closes its bell at set moments along the lane, and may lean another way only as its bell shuts. The far lanes end in open water: over the last place there the jelly fades into the blue."""
    out = []
    for n in range(-2, len(keys) - 1):
        t = t0 + late + TICKS * n
        if t < 0 or t > TICKS * (len(keys) - 1):
            continue
        x, y = lane_at(keys, t)
        pose, lift = pulse(t, starts)
        turns = sum(t > s for s in starts)          # bells shut so far: it leans anew while shut
        dy, rows = SETS[size][(turns + late) % len(SETS[size])][pose if pose < 3 else 1]
        out.append((rows, int(math.floor(x + 0.5)), int(math.floor(y + 0.5)) + dy + (lift if size == 'MIDDLE' else (lift + 1) // 2), min(1.0, len(keys) - 1 - t / TICKS) if size == 'FAR' else 1.0))
    return out


CLIMB = (0, 0, 0, 1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1, 0, 0)          # rows and columns the large one has gained at each move: it changes only where the bell is redrawn anyway


def drift(P, k):
    """Every jelly at the frame k, far ones first: (its rows, column, row, how solid, haze, whether it is the large one). The two large ones hold their places against the current: they rise with each pulse and sink back."""
    out = []
    for size, clear, haze, slot, seed, late, keys in P['lanes']:
        out += [(rows, x, y, clear * shows, haze, False) for rows, x, y, shows in lane(size, times(seed, TICKS * len(keys)), late, keys, tick(k, slot))]
    t = tick(k, 2)
    for who, drawn, first in (('second', SECOND, 4), ('large', LARGE, 0)):
        x, y = P[who]
        pose, lift = pulse(t, (first, first + 8), TICKS)
        dy, rows = drawn[pose]
        up = CLIMB[t % TICKS] if who == 'large' else 0
        out.append((rows, x + up, y + dy + lift - up, 1.0, 0.0, who == 'large'))
    return out


def rings_lit(p):
    """The steps added to the large jelly's lit ring as it climbs through the shaft of sun: up over 5 poses, held, and down over 7."""
    return 3.0 * float(np.interp(p, [5, 10, 17, 24], [0, 1, 1, 0]))

# the snorkeller's part in the art, pose by pose: (first pose, columns from the right end of the swim)
SWIM = ((0, 0), (12, 12), (19, 12), (31, 0), (32, 0))
KICKS = ('down', 'down', 'pass', 'pass', 'up', 'up', 'pass', 'pass')


def swim(T, P, p, art):
    """The snorkeller. In the art: 12 px to the left, a pause to look down at the drift, round, and back to where it began. On the face only the legs move, at columns 55 to 62, and rest in the middle of the loop."""
    x, y = P['swimmer']
    if not art:
        snorkeller(T, x, y, KICKS[p % 8] if p < 8 or p >= 16 else 'down')
        return
    at = x - int(np.interp(p, *zip(*SWIM)) + 0.5)
    if p in (18, 19, 31):
        snorkeller(T, at + 5, y, 'turn', flip=p == 31)
    else:
        snorkeller(T, at, y, KICKS[p % 8] if not 12 <= p < 18 else 'down', look=12 <= p < 18, flip=p > 18)


def scene(art, k=0):
    """One frame as a picture."""
    P, p = PLAN[art], beat(k)
    T = Tones()
    sun = shafts(P['beams'], p)
    if not art:          # nothing changes behind the clock and the date: there the shafts stand as they do at pose 0
        base = shafts(P['beams'], 0)
        free = np.clip(np.maximum(np.maximum(9 - XX, XX - 55), YY - 28) / 4.0, 0, 1)
        sun = base + (sun - base) * free
    T.put(YY < N, 'uw_column', whole(np.clip(water(P['water'], 0.6) + sun * (0.9 if art else 0.7), 0, 10), 4))
    surface(T, P['depth'], p if art else 0)
    swim(T, P, p, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    for rows, x, y, clear, haze, large in drift(P, k):
        jelly(im, rows, x, y, clear=clear, haze=haze, sun=sun, rings=rings_lit(p) if large else 0.0)
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'jellies')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('uw_')}
    skies = {'sunlit water': [(y, pk.shade('uw_column', s)) for y, s in PLAN[False]['water'] if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
