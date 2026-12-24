"""three-wheels: a tuk-tuk with far too many parcels hums through Bangkok's Chinatown on a hot night after rain, a puddle sends the smallest parcel flying, and the passenger catches it behind her back without a look; Three Wheels, for the Thailand series, 16 April 2028, on a 64x64 LED panel.

The picture. A small green three-wheeler drives to the right, large in the middle, seen from the side and standing high: a steep narrow cowl with one round lamp goes up almost upright into the windscreen; under it one small wheel in a fork, with its own round mudguard, stands clear of the body, a dark gap behind it. The floor is low and flat, the box round the bench short, with one small red lamp at its tail. The near back wheel is half hidden by that box, and past it shows the far one, a step darker. The sides are open; on the far side the rain curtain is still rolled down, dark and calm behind the two people. The driver, with a grey crew cut and a light-blue shirt, looks ahead with both fists on the bar. The passenger, with a black bob and a coral dress, holds the post with one hand and has the other on the rail before her. On the roof stands a tower of parcels: brown boxes, a grey one, a blue one, round violet bundles, a long red roll, each tied once and off-centre, the whole held by a cord fore and aft; on the very top sits the smallest, yellow. On the far side three dark house fronts with an uneven roof line and awnings go by; from walls and awnings hang small plain lights in muted pink, violet, green and blue, without anything in them, none of them yellow, so that nothing is mistaken for the yellow parcel. A dark pavement edge runs under the houses, and in the wet street below it each light lies once more, right under itself, dimmer and fading downward. Their colours, brighter, slide along the glossy edge of the roof.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The tuk-tuk swerves out and back, and the tower leans against it, first behind, then ahead. Then the front wheel finds the one puddle in the street. The body hops on its springs, a moment later the people and the whole tower, and the smallest parcel keeps going: up, back, and down behind the roof. The passenger, laughing with shut eyes and facing forward, takes her hand from the rail, draws it back past the hip and puts it out through the open back, palm up, and the parcel lands there. She holds it as if nothing had happened, until the back wheel reaches the same puddle. The second hop throws it up again, and it comes down on top of the tower.

How the loop closes. Houses, lights, street and puddle slide two columns a pose, which is the width of the panel in one loop, so all of them come round without a seam. The puddle that takes the parcel off also brings it back, because the back wheel, 25 columns behind the front one, meets it 13 poses later. In the last poses the tower sways to rest, and frame 0 finds the same parcel in the same place.

The face. Clock and date stand on the dark night sky in the light text pair; the houses and all the lights stay below row 27 and the tower is two layers high. The art version stands six rows higher, with two more layers on the tower, more lights and more of the wet street in front.

Facts, from pages that were read unless it says otherwise. Wikipedia on auto rickshaws: three wheels, a small cabin for the driver in front, handlebar controls, up to three passengers in the back, a canvas roof with drop-down side curtains; the Thai ones are a more open kind, and Bangkok had about 9,000 as taxis. The World Electric Vehicle Journal, a safety study of electric tuk-tuks in Thailand, 2023: two models 3.43 and 3.95 m long, 1.47 and 1.5 m wide, 1.87 and 1.98 m high, 2.2 and 2.48 m between the axles, no doors, tyres for 12 inch rims, which come to 0.52 m across. Wikipedia on the main street of the quarter, Yaowarat: 1,532 m long, about 20 m wide, one way, a large food street at night. Wikivoyage: the neon signs are switched on at night. The Thai Meteorological Department, warning of 11 April 2025: summer thunderstorms with gusts and isolated heavy rain, Bangkok among the places for 13 April. WeatherSpark: Bangkok in April has highs near 95 F, 35 C, lows near 80 F, 27 C, and about 7 days with rain. From search results only: drivers in Bangkok carried parcels when the visitors stayed away, of up to 90 by 100 cm.

Sizes, at about 11 px to the metre. The proportions come from side views on Wikimedia Commons, above all one of a tuk-tuk in motion in Bangkok: there the length is 1.5 times the height, a wheel 0.28 of the height, the axles 0.65 of the length apart, and the back wheel ends close to the tail. Here the tuk-tuk is 35 px long, 3.2 m, and 23 px high at the roof, 2.1 m, which is 1.5 to 1; the axles are 25 px apart, 0.71 of the length; the wheels 7 px, 0.30 of the height. Driver and passenger show 13 to 14 px, their heads 7 px, about two and a half times life size, so that the faces can be read; an arm is 8.2 px, 0.7 m, in every pose. The brown boxes are 7 to 11 px wide, 0.6 to 1.0 m; the smallest parcel is 5 by 4 px. The lights are 3 to 8 px.

Where it departs from them. The tower is 21 px, 1.9 m, on the art version: nobody should drive under that, and that it stands is the joke. No source read shows how such a load is tied, so the cord is a guess. The street has no other traffic, no stalls and no signs with writing, only their light, and the houses are smaller than they would be. The tuk-tuk is our own, without make, plate or lettering.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'three-wheels'
FRAMES, SPEED = 48, 200
META = {"title": "Three Wheels", "category": "creative",
        "description": "A hot night after rain in Bangkok's Chinatown. A little green tuk-tuk with far too many parcels hums down a street full of coloured light, its tower leaning one way and then the other. Then a puddle: everything hops, and the smallest parcel keeps going. The passenger, still laughing at something else, puts out one hand behind her, and there it is. The next bump sends it home. "
                       "#bangkok #tuktuk #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_hornblack': pk.make_ramp(['#0C1020', '#262C3C', '#565C68', '#98988E', '#DEDAC2', '#FFFCEC']),
    'th_awninglime': pk.make_ramp(['#184430', '#347434', '#74AC34', '#B6D84E', '#E6F294', '#FCFFDC']),
    'th_awningpink': pk.make_ramp(['#501440', '#9C2064', '#E23E86', '#FF80AC', '#FFBCCA', '#FFF0EC']),
    'th_awningsky': pk.make_ramp(['#143A68', '#1E6C9C', '#3AA4CC', '#84D0DE', '#C6ECE6', '#F4FEF6']),
    'th_splash': pk.make_ramp(['#1E6494', '#3E9ABE', '#7CC8D6', '#B6E6E4', '#E2F8F0', '#FFFFFC']),
    'th_rainnight': pk.make_ramp(['#0C0E26', '#1E2048', '#403A70', '#7C5E92', '#C68E9E', '#FADCC4']),
    'th_kitepaper': pk.make_ramp(['#6A5048', '#A48264', '#D6B888', '#F2DEB2', '#FDF2D8', '#FFFEF6']),
    'th_parasolred': pk.make_ramp(['#4A1428', '#922434', '#D64A3E', '#F6845E', '#FFC09A', '#FFF0DC']),
    'th_parasolviolet': pk.make_ramp(['#2A1A50', '#563482', '#8A5CB6', '#BC92D4', '#E2C8E8', '#FCF4F8']),
    'th_showergold': pk.make_ramp(['#5C4418', '#A07C14', '#E4B81C', '#FCDC4A', '#FFF092', '#FFFCDA']),
    'th_skinfair': pk.make_ramp(['#38202E', '#744A3C', '#B47C54', '#E0AE7C', '#F8D6AC', '#FFF2DC']),
    'th_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'th_canalgreen': pk.make_ramp(['#0C2028', '#1A4038', '#386A4C', '#72986A', '#B8CA92', '#F6F4CE']),
    'th_wetrose': pk.make_ramp(['#10122A', '#342046', '#82306A', '#D8568A', '#FFA0AC', '#FFECE2']),
    'th_violetdusk': pk.make_ramp(['#1E1C44', '#403668', '#745488', '#B87C8C', '#F0B684', '#FFECB8']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_bun': pk.make_ramp(['#6A3420', '#AA6428', '#DC9C48', '#F4CC88', '#FCE8C2', '#FFFAEC']),
    'th_marqueebulb': pk.make_ramp(['#4A2424', '#94501E', '#DE8C26', '#FFC04C', '#FFE698', '#FFFDE8']),
    'th_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'th_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'th_papier': pk.make_ramp(['#3C3850', '#6E6674', '#A29488', '#CEBC9E', '#F0E0BC', '#FFF8E4']),
    'th_greenglass': pk.make_ramp(['#08302A', '#0E5C3C', '#2C9450', '#70C470', '#B8E69A', '#F6FAD6']),
    'th_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'th_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('th_rainnight',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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


# ---- the plan. Everything is drawn in the rows of the face; the art version stands UP rows higher, shows more street in front and has a taller tower
UP = {True: 6, False: 0}
KERB, GROUND = 47, 63                                                         # the far kerb; the row the tyres stand on
SLIDE = 2                                                                     # columns the street moves back per pose: 32 poses are the whole width of the panel


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def lay_down(T, R, up, dx=0):
    """Everything painted in R over T, moved up by some rows and right by some columns."""
    for i, n in enumerate(R.names):
        on = shifted((R.step >= 0) & (R.name == i), dx, -up)
        T.put(on, n, np.roll(R.step, (-up, dx), (0, 1)))


def lightness(name):
    """L* of a ramp at its steps 0 to 10."""
    c = np.array([rgb(q) for q in pk.paint_kit.RAMPS[name]], float)[:11] / 255
    y = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4) @ [.2126, .7152, .0722]
    return np.where(y > .008856, 116 * np.cbrt(y) - 16, 903.3 * y)


_LIGHTNESS = {}


def at_light(name, light):
    """The step at which a ramp has this L*: lights of every colour get the same few tones, so close that a sliding edge never jumps."""
    if name not in _LIGHTNESS:
        _LIGHTNESS[name] = lightness(name)
    return np.interp(light, _LIGHTNESS[name], np.arange(len(_LIGHTNESS[name])))


# ---- the street. Everything in it has a first column at pose 0 and slides back; the panel's two edges are joined
PINK, GREEN, BLUE, VIOLET = 'th_wetrose', 'th_canalgreen', 'th_denim', 'th_cloth_plum'    # muted: these are far away
GLOW = {PINK: 'th_awningpink', GREEN: 'th_greenglass', BLUE: 'th_awningsky', VIOLET: 'th_parasolviolet'}    # the same colours on the glossy roof, near by
# three house fronts: first column, width, first row, tone; then what stands on their roofs: first column, width, first row, front
FRONTS = {False: ((0, 22, 32, 2.0), (22, 17, 29, 2.35), (39, 25, 34, 1.75)), True: ((0, 22, 13, 1.9), (22, 17, 8, 2.2), (39, 25, 18, 1.65))}
TOPS = {False: ((3, 7, 30, 0), (33, 4, 28, 1), (50, 9, 31, 2)), True: ((3, 7, 10, 0), (33, 4, 5, 1), (50, 9, 14, 2))}
AWNINGS = {False: ((2, 17, 37), (24, 12, 35), (43, 18, 38)), True: ((2, 17, 27), (24, 12, 24), (43, 18, 29))}    # first column, width, first row
# the lights, no two alike: first column, width, first and last row, colour, from what it hangs or sticks out ('a' awning, 'w' wall)
LIGHTS = {False: ((1, 3, 41, 44, PINK, 'a'), (7, 4, 33, 35, VIOLET, 'w'), (13, 5, 41, 45, BLUE, 'a'), (21, 3, 32, 39, GREEN, 'w'), (27, 7, 39, 41, PINK, 'a'), (38, 4, 34, 41, VIOLET, 'w'), (46, 3, 42, 45, GREEN, 'a'), (53, 8, 42, 44, PINK, 'a')),
          True: ((1, 4, 31, 36, PINK, 'a'), (7, 5, 17, 21, VIOLET, 'w'), (14, 3, 31, 38, BLUE, 'a'), (20, 4, 14, 21, GREEN, 'w'), (27, 7, 28, 31, PINK, 'a'), (37, 4, 13, 20, BLUE, 'w'), (44, 3, 33, 38, GREEN, 'a'), (50, 5, 20, 24, PINK, 'w'), (56, 6, 33, 35, VIOLET, 'a'))}
TONE = (20, 29, 40)                                                           # L* of edge, middle and the small heart


def behind(x, p):
    """How many columns each column lies behind the first column x of a thing in the street."""
    return np.mod(XX - x + SLIDE * p, 64)


def shine(p, art):
    """The lights over each column and how deep the column is in them, a little wider than they are: for the glossy roof."""
    out = []
    for x, w, _, _, name, _ in LIGHTS[art]:
        d = np.abs(np.mod(XX - x - (w - 1) / 2 + SLIDE * p + 32, 64) - 32)
        out.append((GLOW[name], np.minimum(np.floor((w / 2 + 1.6 - d) / 2), 1)))
    return out


def night(T, art):
    """The hot night sky, all still."""
    s = np.interp(YY, (0, 8, 20, 46), (2.4, 3.0, 3.6, 3.8)) if art else np.interp(YY, (0, 12, 25, 31, 46), (1.75, 2.25, 2.95, 3.45, 3.8))
    T.put(YY >= 0, 'th_rainnight', whole(s, 4))


def fronts(T, p, art):
    """The dark houses on the far side, an uneven row in close tones, with awnings."""
    for x, w, y, tone in FRONTS[art]:
        T.put((behind(x, p) < w) & (YY >= y), 'th_rainnight', tone)
    for x, w, y, k in TOPS[art]:
        T.put((behind(x, p) < w) & (YY >= y) & (YY < FRONTS[art][k][2]), 'th_rainnight', FRONTS[art][k][3])
    for x, w, y in AWNINGS[art]:
        d = behind(x, p)
        T.put((d >= 1) & (d < w - 1) & (YY == y), 'th_rainnight', 3.5)
        T.put((d < w) & (YY == y + 1), 'th_rainnight', 3.25)
        T.put((d < w) & (YY > y + 1) & (YY < KERB - UP[art]), 'th_rainnight', 1.25)    # the open shop under it, dark


def lamps(T, p, art):
    """Small plain lights of one colour each, nothing in them: a dim edge, a middle, and a small heart below the middle."""
    for x, w, y0, y1, name, how in LIGHTS[art]:
        d = behind(x, p)
        on = (d < w) & (YY >= y0) & (YY <= y1)
        if how == 'a':                                                        # it hangs from the awning on a rod
            T.put((d == w // 2) & (YY < y0) & (YY >= y0 - 2), 'th_rainnight', 3.5)
        if min(w, y1 - y0 + 1) >= 5:                                          # the round ones
            on &= ~(((d == 0) | (d == w - 1)) & ((YY == y0) | (YY == y1)))
        T.put(on, name, at_light(name, TONE[0]))
        inside = on & (d >= (w > 3)) & (d <= w - 1 - (w > 2))
        T.put(inside & (YY > y0), name, at_light(name, TONE[1]))
        low = (y0 + y1 + 1) // 2
        T.put(inside & (YY >= low) & (YY <= low + (y1 - y0 > 5)) & (d >= (w - 1) // 2) & (d <= w // 2), name, at_light(name, TONE[2] - 6 * (w < 5)))


def street(T, p, art):
    """The pavement edge and the wet street: right under each light its own colour once more, dimmer and fading downward."""
    r = YY + UP[art]
    T.put(r >= KERB - 1, 'th_rainnight', 3.0)
    T.put(r == KERB, 'th_rainnight', 0)
    road = r > KERB
    T.put(road, 'th_rainnight', whole(np.interp(r, (KERB, 63, 70), (2.25, 3.0, 3.2)), 4))
    fade = 1.0 * np.floor((r - KERB - 1) / 3)
    for x, w, _, _, name, _ in LIGHTS[art]:
        d = behind(x, p)
        for on, light in ((d < w, 24), ((d >= (w > 3)) & (d <= w - 1 - (w > 2)), 33)):
            for k in range(8):
                if light - 2.4 * k > 19:
                    T.put(road & on & (fade == k), name, at_light(name, light - 2.4 * k))
    d = np.abs(np.mod(XX - (PUDDLE - SLIDE * p) + 32, 64) - 32)               # one puddle, the only one: flat and pale, its far rim lighter
    for y, w in ((61, 5), (62, 8), (63, 9), (64, 6)):
        T.put((r == y) & (d < w), 'th_wadsilver', at_light('th_wadsilver', 34))
        T.put((r == y) & (d < w - 2), 'th_wadsilver', at_light('th_wadsilver', 48 + 8 * (y < 63)))


# ---- the tuk-tuk, seen from the side, driving to the right
FRONT, REAR = 9, 22                                                          # the poses in which the front and the back wheel hit the puddle
PUDDLE = 47.5 + SLIDE * FRONT                                                 # its middle at pose 0
WHEELS = (23, 48)
FAR = 4                                                                       # how far the far back wheel stands before the near one
COWL = ((44, 47), (44, 48), (43, 48), (43, 48), (43, 47), (42, 46), (41, 43), (41, 42), (41, 42), (41, 42))    # its first and last column, from row 51 down
BODY = 'th_awninglime'
MOVE = {0: (1, 0), 2: (2, 0), 4: (1, 0), 6: (0, 0), FRONT: (0, 1), FRONT + 2: (0, 0), REAR: (0, 1), REAR + 2: (0, 0)}    # first a swerve, out and back, then a hop at each wheel


def wheel(R, x, tyre=1.7, hub=4.6):
    """A small wheel standing on the road, seen whole."""
    R.put(np.hypot(XX - x, YY - 60) < 3.4, 'th_hornblack', tyre)
    R.put(box(x - 1, 59, x + 1, 61), 'th_hornblack', hub)


def far_wheel(R):
    """The second back wheel, on the far side: the part of it that is seen past the near one."""
    wheel(R, WHEELS[0] + FAR, .9, 3.2)


def cabin(R):
    """What lies behind the people: the rolled-down rain curtain on the far side, calm and dark, the back post, the back of the bench."""
    R.put(box(19, 44, 45, 59), 'th_cloth_plum', 1.8)
    R.put(box(30, 57, 45, 59), 'th_rainnight', .6)                            # under the seats it is open
    R.put(box(18, 44, 18, 55), BODY, 1.4)
    R.put(box(19, 52, 20, 56), BODY, .8)
    R.put(box(32, 58, 36, 59), 'th_hornblack', 2.6)                                   # the box under the driver's seat


def shell(R, p, art):
    """Roof, posts, windscreen, upright cowl with its lamp, low floor and the short box at the back, over the people."""
    lid = box(17, 41, 47, 42) & ~box(17, 41, 17, 41) & ~box(46, 41, 47, 41)   # the roof: a shallow glossy lid with the lights of the street on it
    R.put(lid, BODY, np.where(YY < 42, 6.0, 4.6))
    for name, depth in shine(p, art):
        R.put(lid & (YY < 42) & (depth >= 0), name, at_light(name, 68))
        R.put(lid & (YY < 42) & (depth >= 1), name, at_light(name, 78))
        R.put(lid & (YY == 42) & (depth >= 1), name, at_light(name, 58))
    R.put(box(17, 43, 46, 43), BODY, 1.6)
    R.put(box(30, 44, 30, 59), BODY, 2.0)                                    # the post between passenger and driver
    for y in range(44, 51):                                                   # the windscreen, nearly upright: its frame, and the glass behind it
        x = 45 + (y - 43) // 3
        R.dot(x, y, BODY, 5.0)
        R.dot(x - 1, y, 'th_glass', 4.4)
    # the cowl: steep, narrow and round, from the windscreen down to the floor
    cowl = np.zeros((N, N), bool)
    for y, (a, b) in zip(range(51, 61), COWL):
        cowl |= box(a, y, b, y)
    R.put(cowl, BODY, 4.6)
    R.put(cowl & ~shifted(cowl, 0, 1), BODY, 6.2)
    R.put(cowl & ~shifted(cowl, 1, 0), BODY, 2.8)
    R.put(box(43, 57, 44, 62), 'th_rainnight', 0)                             # the dark gap between floor and front wheel
    # the floor, low and flat, and the short upright box round the bench
    R.put(box(30, 60, 42, 60), BODY, 3.0)
    R.put(box(30, 61, 41, 61), BODY, .8)
    side = box(17, 56, 30, 59) | box(17, 55, 19, 55)
    R.put(side, BODY, 4.6)
    R.put(side & ~shifted(side, 0, 1), BODY, 6.2)
    R.put(side & (YY == 59), BODY, 2.6)
    R.put(box(17, 57, 17, 58), 'th_parasolred', 3.2)                          # one small red lamp at the tail
    R.sprite(['.LL', 'LLL', '.LL'], 48, 54, dict(L=('th_marqueebulb', 8.4)))


def bar(R):
    """The handlebar, turned toward us, between the driver's two fists, before the cowl."""
    for x, y in ((43, 53), (44, 53), (43, 54), (44, 52)):
        R.dot(x, y, 'th_hornblack', 5.8 if y == 52 else 1.6)


def guards(R):
    """The front wheel's own round mudguard and its fork. In a hop they stay with the wheel."""
    R.sprite(['..gGGg..', '.gg..gg.'], 44, 57, dict(g=(BODY, 4.8), G=(BODY, 6.6)))
    for x, y in ((46, 57), (47, 58), (47, 59), (48, 60)):
        R.dot(x, y, 'th_wadsilver', 5.4)


# ---- the two people. h hair, H its light, s skin, n nose, m mouth, e eye, z shut eye, c shirt, C lit, d shade
def ink(ramp, skin, hair, shirt, tone):
    grey = 'th_hornblack' if hair > 5 else 'th_hair'
    return dict(s=(ramp, skin), n=(ramp, skin + .4), m=(ramp, skin - .6), M=(ramp, skin - 2.6), z=(ramp, skin - 2.4), e=('th_hair', 0), h=(grey, hair - (hair > 5)), H=(grey, hair + 1.0 - (hair > 5)),
                c=(shirt, tone), C=(shirt, tone + .9), d=(shirt, tone - 1.2), t=('th_denim', 2.4), T=('th_denim', 3.4), k=('th_hornblack', 3.4))


WHO = {'driver': ink('th_skintan', 5.6, 7.0, 'th_awningsky', 5.6),
       'rider': ink('th_skinfair', 6.2, .5, 'th_coral', 5.6)}
HEAD = {'driver': {'look': ['.hhhh..', 'hhHHhh.', 'hhssss.', 'hssses.', '.sssssn', '.sssmm.', '..sss..'],
                   'oh': ['.hhhh..', 'hhHHhh.', 'hhssss.', 'hssses.', '.sssssn', '.ssssM.', '..sss..'],
                   'grin': ['.hhhh..', 'hhHHhh.', 'hhssss.', 'hssses.', '.smsssn', '.sssmm.', '..sss..']},
        'rider': {'laugh': ['.hhhhh..', 'hHHhhhh.', 'hhhhsss.', 'hhhszzs.', 'hhhmsssn', 'hhhssMM.', '.hh.sss.'],
                  'grin': ['.hhhhh..', 'hHHhhhh.', 'hhhhsss.', 'hhhsses.', 'hhhmsssn', 'hhhssmm.', '.hh.sss.']}}
TRUNK = {'driver': ['.ccccC.', 'dccccC.', 'dccccC.', 'dccccC.', 'dtttTTT.', '..ttttTT', '......tT', '......kkk'],
         'rider': ['..cccC..', '.dcccC..', '.dcccC..', '.dcccC..', '.dccccCC', '.dcccccC']}
BONE = 4.1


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


def arm(T, who, a, c, bone, side, thumb=(0, -1), far=False, over=False):
    """An arm from shoulder a to hand c: two bones, a short sleeve on the upper one, a hand with a thumb. far: the arm behind the body, a step darker; over: it lies on the body and has a shaded line under it."""
    C, b = WHO[who], elbow(a, c, bone, side)
    ramp, s = C['s']
    s = s - .8 if far else s + .5
    if over:
        for x, y in stroke(a, b):
            if y < 56:
                T.dot(x, y + 1, *C['d'])
    for x, y in stroke(a, b) + stroke(b, c):
        T.dot(x, y, ramp, s)
    half = (a[0] + .55 * (b[0] - a[0]), a[1] + .55 * (b[1] - a[1]))
    for x, y in stroke(a, half):
        T.dot(x, y, *(C['d'] if far else C['C']))
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    T.dot(x, y, ramp, s + .4)
    T.dot(x + thumb[0], y + thumb[1], ramp, s + .4)


def person(T, who, x, neck, face):
    """Head and trunk from their sheets, x the first column of the head, neck its last row."""
    T.sprite(TRUNK[who], x, neck + len(TRUNK[who]), WHO[who])
    T.sprite(HEAD[who][face], x, neck, WHO[who])


def driver(R, p):
    """Eyes on the road, both hands on the bar, elbows bent."""
    face = 'oh' if p in (FRONT, FRONT + 1, REAR, REAR + 1) else 'grin' if p > REAR + 6 or p < 1 else 'look'
    arm(R, 'driver', (36.4, 52.6), (43, 52), BONE, 1, thumb=(-1, 0), far=True)
    person(R, 'driver', 32, 51, face)
    arm(R, 'driver', (34, 53), (41, 54.4), BONE, 1, thumb=(1, 0), over=True)


# the passenger's near hand: on the rail before her, drawn back past the hip, out behind, palm up; and the same way back
REST, HIP, BEHIND = (27, 55.4), (23, 57.4), (16.2, 53.6)
PALM = {0: REST, FRONT + 2: HIP, FRONT + 3: BEHIND, FRONT + 4: (15, 50.6), FRONT + 7: (15, 51.6), FRONT + 9: (15, 50.6), REAR: (15.2, 49.6), REAR + 2: (15, 50.6), REAR + 4: BEHIND, REAR + 5: HIP, REAR + 6: REST}


def rider(R, p):
    """The passenger on the bench, laughing at something else, the far hand on the post."""
    face = 'laugh' if FRONT - 1 <= p < REAR + 5 else 'grin'
    arm(R, 'rider', (24, 53), (30, 52.4), BONE, 1, far=True)
    person(R, 'rider', 20, 51, face)


def rider_hand(R, p):
    """The fist round the post, and the near arm from the shoulder: the hand on the rail in front, or out through the open back, palm up, without a look."""
    R.put(box(29, 52, 30, 52), 'th_skinfair', 6.0)
    c = at_pose(PALM, p)
    front = c[0] > 25
    arm(R, 'rider', (22.4, 53), c, BONE, 1 if c[0] > 20 else -1, thumb=(1, 0) if front else (-1, 0), over=front)


# ---- the load: every parcel its own size and paper; string goes round once, never in the middle. p paper, P lit, d shade, s string
KRAFT, BLUE_PAPER, SACK, ROLL, GREY_PAPER, YELLOW = ('th_bun', 3.2), ('th_denim', 5.6), ('th_parasolviolet', 5.0), ('th_parasolred', 5.0), ('th_papier', 4.6), ('th_showergold', 5.4)
PARCEL = {'crate': (['PPPPPPPsPP', 'ppppppPsPp', 'dppppppspp', 'dddppppsdd'], KRAFT),
          'sack': (['..ss..', '.pPPp.', 'dppPPp', '.dppp.'], SACK),
          'slab': (['PsPPPPPP', 'dspppppp', 'dspppppp', 'dsdddppp'], GREY_PAPER),
          'box': (['PPPPsPP', 'dpppsPp', 'dpppspp', 'ddddspp'], ('th_bun', 4.2)),
          'roll': (['.PPPPsPPPP.', 'dppppsppppP', '.ddddsdddd.'], ROLL),
          'flat': (['PPsPPPPPPPP', 'dpspppppppp', 'ddsddddpppp'], ('th_bun', 2.4)),
          'blue': (['PPPPPsP', 'dppppsP', 'dppppsp', 'dppppsp', 'ddddpsp'], BLUE_PAPER),
          'case': (['PPPsPPPPP', 'dppsppppP', 'dppsppppp', 'dppsppppp', 'dddsddppp'], KRAFT),
          'small': (['PsPPP', 'dsppp', 'dsppp', 'dsddd'], YELLOW)}
# where each one lies: name, first column, lowest row, height in the tower 0 the lowest
LOAD = {False: (('crate', 19, 40, 0), ('sack', 29, 40, 0), ('slab', 35, 40, 0), ('box', 20, 36, .6), ('roll', 27, 36, .6), ('sack', 37, 36, .6)),
        True: (('crate', 19, 40, 0), ('sack', 29, 40, 0), ('slab', 35, 40, 0), ('case', 20, 36, .6), ('roll', 29, 36, .6), ('flat', 20, 31, 1), ('blue', 22, 28, 1.6), ('sack', 29, 33, .6))}
CORD = {False: (20, 33, 42, 37, .6, 0), True: (19, 28, 42, 37, 1, 0)}        # upper ends of the cord, first and last, and how much each leans
HOME = {False: (21, 32, 1), True: (22, 23, 1.6)}                              # first column, lowest row and height of the smallest, on top of everything
SWAY = {0: 0, 1: -1, 5: 1, 8: 0, FRONT + 4: -1, FRONT + 6: 1, FRONT + 9: 0, REAR + 5: 1, REAR + 6: 0, REAR + 7: -1, REAR + 9: 0}    # behind the swerve and the hops
# where the smallest is after the hop of the front wheel, pose by pose, until the hand; and after that of the back wheel, until it is home
OFF = {False: ((21, 31), (20, 31), (18, 32), (16, 34), (15, 38), (14, 43), (12, 48)),
       True: ((22, 21), (20, 20), (18, 21), (16, 25), (15, 31), (14, 39), (12, 47))}
BACK = {False: ((13, 46), (13, 41), (14, 36), (16, 33), (18, 31), (20, 31)),
        True: ((13, 45), (13, 37), (14, 30), (16, 25), (18, 22), (20, 21))}


def parcel(R, name, x, foot):
    rows, (ramp, tone) = PARCEL[name]
    string = ('th_parasolred', 2.6) if name == 'small' else ('th_kitepaper', 6.0)
    R.sprite(rows, x, foot, dict(p=(ramp, tone), P=(ramp, tone + 1.4), d=(ramp, tone - 1.2), s=string))


def load(R, p, art):
    """The tower on the roof, tied down fore and aft. A hop throws it up a pose later than the tuk-tuk, and in a swerve it leans the other way. Returns where the smallest parcel is."""
    lift = int(p in (FRONT + 1, FRONT + 2, REAR + 1, REAR + 2))
    sway = at_pose(SWAY, p)
    lean = [int(np.floor(sway * h + .5)) for *_, h in LOAD[art]]
    x0, y0, x1, y1, d0, d1 = CORD[art]
    for X, Y in stroke((x0 + sway * d0, y0 - lift), (18, 40)):
        R.dot(X, Y, 'th_kitepaper', 2.0)
    for (name, x, foot, _), dx in zip(LOAD[art], lean):
        parcel(R, name, x + dx, foot - lift)
    for X, Y in stroke((x1 + int(np.floor(sway * d1 + .5)), y1 - lift), (45, 40)):
        R.dot(X, Y, 'th_kitepaper', 3.0)
    if FRONT <= p < FRONT + 7:
        return OFF[art][p - FRONT]
    if FRONT + 7 <= p < REAR:                                                 # on the palm
        return 12, int(np.floor(at_pose(PALM, p)[1] + .5)) - 1
    if REAR <= p < REAR + 6:
        return BACK[art][p - REAR]
    x, y, h = HOME[art]
    return x + int(np.floor(sway * h + .5)), y


def spray(T, p, u):
    """A few low drops at a wheel in the puddle."""
    for x, start in ((WHEELS[1], FRONT), (WHEELS[0], REAR)):
        for i, (dx, dy) in enumerate(((-5, 0), (5, -1), (-6, -2), (6, 0), (-7, 0), (7, -2))):
            if start + i // 2 <= p < start + i // 2 + 2:
                T.dot(x + dx, 62 + dy - u, 'th_splash', 6.6)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        night(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    T, u = still(art).copy(), UP[art]
    fronts(T, p, art)
    lamps(T, p, art)
    street(T, p, art)
    r = YY + u
    dx, dy = at_pose(MOVE, p)
    lx, ly = at_pose(MOVE, (p - 1) % BEATS)               # the tower and the passenger follow a pose later
    # its shadow on the wet street
    for y, x0, x1 in ((63, 19, 51), (64, 21, 47)):
        T.put((r == y) & (XX >= x0 + dx) & (XX <= x1 + dx), 'th_rainnight', .8)
    for y, x0, x1, light in ((62, 52, 58, 31), (63, 51, 61, 31), (64, 51, 59, 31), (62, 52, 55, 44), (63, 51, 57, 44), (64, 52, 55, 44), (62, 52, 53, 57), (63, 51, 54, 62)):    # the lamp's soft warm pool: brightest at the front tyre, gone a metre on
        T.put((r == y) & (XX >= x0 + dx) & (XX <= x1 + dx), 'th_violetdusk', at_light('th_violetdusk', light))
    L = Tones()
    x, y = load(L, p, art)
    W = Tones()                                                               # the wheels stay on the road when the body hops on its springs
    far_wheel(W)
    lay_down(T, W, u, dx)
    lay_down(T, L, u, lx)
    for part, up, at in ((cabin, dy, dx), (lambda R: rider(R, p), ly, lx), (lambda R: driver(R, p), dy, dx), (lambda R: shell(R, p, art), dy, dx), (bar, dy, dx), (lambda R: rider_hand(R, p), ly, lx)):
        R = Tones()
        part(R)
        lay_down(T, R, u + up, at)
    W = Tones()
    for x0 in WHEELS:
        wheel(W, x0)
    guards(W)
    lay_down(T, W, u, dx)
    S = Tones()
    parcel(S, 'small', x, y)
    spray(T, p, u)
    lay_down(T, S, u, lx)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'three wheels')


if __name__ == '__main__':
    walls = {'the night': [(y, pk.shade('th_rainnight', s)) for y, s in ((0, .8), (12, 1.4), (25, 2.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
