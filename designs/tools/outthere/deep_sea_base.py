"""deep-sea-base: Deep-Sea Base, a spare of Film III: Out There.

The picture. A small base of our own on a ledge of the sea floor, in deep dark water where the only light
is its own. One large glass dome is the kitchen: a hanging lamp, shelves, a stove with a pot, a round
table, and two people at home in jumpers. A smaller dome in front of it on the left is the garden, with a
small tree under its own lamp; the smallest, in front on the right, has a bunk with a red blanket. Round
tunnels join them, and one ends in a docking collar that points up. The light spills over the sand from
gold to teal, past tube sponges and sea fans, and a black-blue slope rises behind.

Face and art. The art version has a larger dome, higher up, with the slope and the far anglerfish over it.
On the face the base stands below row 28, and the water behind the clock is even and still.

The loop, 48 frames at 200 ms. Marine snow drifts down and the garden's lamp hums. A glow comes up behind
the ridge; a fat little orange submarine glides in, turns and settles on the collar in a puff of sand, and the
ring of light there goes from amber to green. One of the two hurries to the hatch, and the pilot comes
in with a parcel: a cake with one candle. An anglerfish has come up to the glass to look. Someone waves, it
jumps, and bumbles off into the dark. The submarine lifts and slides away over the ridge.

Whatever has fine detail (the submarine, the people, the anglerfish) holds each pose for two frames and
changes on even frames only, so that no pixel blinks.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outthere_kit as ok  # noqa: E402
from outthere_kit import N, ease, glaze, mix, noise, ot, shine  # noqa: E402

SLUG = 'deep-sea-base'
FRAMES, SPEED = 48, 200
META = {"title": "Deep-Sea Base", "category": "creative",
        "description": "A glass dome glows on the dark sea floor, a little orange submarine docks with a cake, and a "
                       "puzzled anglerfish comes to look in. #ocean #scifi #pixelart"}

ok.register_ramps({
    # the sea floor and all that the base lights: from the dark through teal to lamp gold
    'ot_deep_sand': ok.make_ramp(['#040A1A', '#08192E', '#0E3446', '#1C5C62', '#4E8C74', '#B0AC68', '#F4D488']),
    'ot_deep_rock': ok.make_ramp(['#040818', '#081228', '#0E2038', '#16384E', '#24606C']),
    'ot_deep_room': ok.make_ramp(['#5C2A22', '#96481E', '#CC7C28', '#F0AC40', '#FFD470', '#FFF0B4']),
    'ot_deep_hull': ok.make_ramp(['#0A1626', '#1C3A4C', '#3E6C78', '#84AEAC', '#DCEEDC']),
    'ot_deep_coral': ok.make_ramp(['#1A0E2C', '#48204C', '#943C68', '#DC6C7C', '#FFC0A0']),
})

WATER = [(0, '#040A1C'), (26, '#05102A'), (44, '#07182F'), (63, '#081A30')]
SNOW, HALO = '#7FA8B8', '#2E8C94'
GLASS = {'lit': '#B8F0E4', 'mid': '#5CB4B4', 'low': '#2A6C7C'}
LAMP, CANDLE = '#FFF8DC', '#FFF4DC'


class Place:
    """Where things are. bx, by, br: the big dome's middle and radius; foot: the row its people stand on;
    garden, bunk: the small domes; dock: the collar's middle column and its top row."""

    def __init__(self, art):
        self.art = art
        self.bx, self.by, self.br = (29, 40, 18) if art else (29, 47, 17)
        self.foot = self.by + 2
        self.garden = (8, 47, 8) if art else (8, 53, 7)
        self.bunk = (49, 56, 7) if art else (49, 59, 6)
        self.dock = (54, self.by - 3)
        self.sand = 44 if art else 51

    def crest(self, x):
        """The top of the near ridge."""
        if self.art:
            return 36 - 13 * ease((x - 40) / 20) + 1.2 * math.sin(x * 0.9) + 2.0 * ease((10 - x) / 10) * -3
        return 43 - 11 * ease((x - 42) / 18) + 1.0 * math.sin(x * 0.9) - 5 * ease((10 - x) / 10)

    def far(self, x):
        """The top of the far slope, which climbs across the art version to the upper left."""
        if self.art:
            return 12 + 13 * ease((x - 6) / 34) + 2.4 * math.sin(x * 0.33) + 1.3 * math.sin(x * 0.83 + 2)
        return 30 + 1.2 * math.sin(x * 0.4) + 0.8 * math.sin(x * 0.95 + 1)


# ---- what is still

def step_of(light):
    return round(light * 2) / 2


def halo(x, y, pl):
    """How much of the base's light hangs in the water at a pixel, 0 to 1."""
    d = math.hypot((x - pl.bx) * 0.95, y - pl.by + 2) - pl.br
    return max(0.0, 1 - max(0.0, d) / 15) ** 2


def sea(pl):
    f = ok.ground(WATER)
    for y in range(N):
        for x in range(N):
            near = halo(x, y, pl) * (1.0 if pl.art else ease((y - 22) / 11))
            far, crest = pl.far(x), pl.crest(x)
            if y >= far and (pl.art or y >= 28):
                # blocks of rock: each has a lit top and a shaded face
                cell = noise(math.floor((x + 0.5 * y) / 5), math.floor((y - far) / 4), 5)
                edge = 1.1 if y - far < 1 else 0.0
                f[(x, y)] = ot('ot_deep_rock', step_of(1.8 + 1.5 * cell + edge + 2.6 * near))
            glaze(f, (x, y), HALO, 0.42 * near)
            if y >= crest:
                f[(x, y)] = ridge_colour(x, y, pl)
    return f


def ridge_colour(x, y, pl):
    crest = pl.crest(x)
    cell = noise(math.floor((x - 0.4 * y) / 4), math.floor((y - crest) / 3), 9)
    side = halo(x, y, pl)
    return ot('ot_deep_rock', step_of(1.2 + 1.8 * cell + (2.4 if y - crest < 1 else 0) + 4.6 * side))


def sand_light(x, y, pl):
    """The base's light on the sand, as a step of the sand's ramp."""
    total = 0.0
    for cx, cy, wide, deep, power in (
            (pl.bx, pl.by + 9, 27, 8.5, 8.2),
            (pl.garden[0], pl.garden[1] + 6, 16, 6, 5.0),
            (pl.bunk[0], pl.bunk[1] + 6, 17, 6, 5.0)):
        total += power * max(0.0, 1 - math.hypot((x - cx) / wide, (y - cy) / deep)) ** 0.8
    return min(8.6, total)


def sand(f, pl):
    for x in range(N):
        top = pl.sand + round(1.2 * math.sin(x * 0.21 + 1) + (1.5 if x > 50 else 0))
        for y in range(top, N):
            light = sand_light(x, y, pl)
            ripple = math.sin(y * 1.9 + 0.9 * math.sin(x * 0.23 + y * 0.4) + x * 0.07)
            step = 1.2 + light + (0.7 if ripple > 0.45 else -0.5 if ripple < -0.6 else 0)
            f[(x, y)] = ot('ot_deep_sand', step_of(max(0.4, step)))
    for x in range(N):      # the ledge breaks off at the front
        lip = 61.5 + 1.2 * math.sin(x * 0.45) + 0.8 * math.sin(x * 1.1)
        for y in range(math.ceil(lip), N):
            f[(x, y)] = ot('ot_deep_rock', 3.2 if y - lip < 1 else 1.2)


# lamp light in a room under glass: cream, gold and amber, then plum where the glass shows the dark sea behind
AIR = [(0, '#FFF0B4'), (3, '#FFD878'), (6, '#F4AE44'), (9, '#D8822E'), (12, '#A4502C'), (15, '#683444'), (18, '#342C50'), (22, '#16304E')]


def room_colour(x, y, pl):
    """The big dome: a lit wall as high as a person can reach, and over it the glass, dark but for the lamp's glow."""
    lx, ly = pl.bx + 3, pl.foot - 11
    wall = pl.foot - 12
    d = math.hypot((x - lx) * 0.62, (y - ly) * 0.9) if y >= ly else math.hypot((x - lx) * 0.95, (y - ly) * 1.5)
    if y < wall:
        return ok.stops_colour(AIR, step_of(d + 4.5))
    edge = pl.br - math.hypot(x - pl.bx, min(0, y - pl.by))
    return ok.stops_colour(AIR, step_of(min(11.5, 0.8 * d + (2.5 if y == wall else 0) + (2.0 if edge < 2 else 0))))


def dome_px(cx, cy, r, wall):
    """A dome's pixels: half a ball over a short straight wall."""
    out = {}
    for y in range(cy - r, cy + wall + 1):
        for x in range(cx - r, cx + r + 1):
            d = math.hypot(x - cx, min(0, y - cy))
            if d <= r + 0.25:
                out[(x, y)] = d
    return out


def glass(f, cx, cy, r, wall):
    """The shell over what is inside: a lit edge, a curved shine, and two ribs that meet at the top."""
    for (x, y), d in dome_px(cx, cy, r, wall).items():
        if d > r - 0.75:
            a = ((x - cx) * -0.6 + (min(y, cy) - cy) * -0.8) / r
            ok.lay(f, {(x, y): GLASS['lit'] if a > 0.86 else GLASS['mid'] if a > 0.35 else GLASS['low']})


def ribs(f, cx, cy, last, r, shares):
    """The dome's ribs, over the wall only: they meet under its cap."""
    for s in shares:
        for y in range(cy - r + 1, last):
            x = round(cx + s * math.sqrt(max(0, r * r - (y - cy) ** 2)))
            f[(x, y)] = mix(f[(x, y)], '#58A0A4', 0.4)


def drum(f, cx, y0, half, rows=3, legs=(), leg=3):
    """The steel floor a dome stands on, with stout legs under it."""
    for lx in legs:
        for j in range(leg):
            w = 1 if j < leg - 1 else 2
            for i in range(-w, w + 1):
                ok.lay(f, {(lx + i, y0 + rows + j): ot('ot_deep_hull', (5.4, 4.2, 2.6)[min(2, i + w)] if j < leg - 1 else 6.0 - 1.2 * abs(i))})
    for j in range(rows):
        for x in range(cx - half + (j == rows - 1), cx + half + 1 - (j == rows - 1)):
            u = (x - cx) / half
            step = (7.6, 5.0, 2.8)[min(2, j * 3 // rows)] - 1.8 * abs(u + 0.25)
            ok.lay(f, {(x, y0 + j): ot('ot_deep_hull', step_of(step))})
    for x in range(cx - half + 3, cx + half - 1, 5):        # round lights along it
        ok.lay(f, {(x, y0 + rows // 2): '#FFD888', (x + 1, y0 + rows // 2): '#F0A848'})


def tube(f, x0, x1, y0, rows):
    """A round tunnel lying level, with bands round it."""
    for x in range(x0, x1 + 1):
        for j in range(rows):
            step = (6.6, 8.2, 6.0, 4.2, 2.6)[round(j * 4 / (rows - 1))] - (2.0 if (x - x0) % 5 == 4 else 0)
            ok.lay(f, {(x, y0 + j): ot('ot_deep_hull', step)})


def furniture(f, pl):
    """What stands in the big dome."""
    cx, y = pl.bx, pl.foot
    # the lamp on its cord
    top = pl.by - pl.br
    for j in range(top + 1, y - 14):
        ok.lay(f, {(cx + 3, j): '#6A3420'})
    ok.lay(f, ok.sprite(['..rr..', '.rRRr.', 'rRRRrr', '.llll.'], {'r': '#B83A34', 'R': '#E8604C', 'l': LAMP}, cx + 1, y - 15))
    # shelves: jars and books
    wood, dark = '#8A4A24', '#5E2E1E'
    for x0, x1, dy, things in ((19, 26, 10, '.GG.oo.b'), (36, 42, 10, 'rbg.YY.')):
        for x in range(x0, x1 + 1):
            ok.lay(f, {(x, y - dy): wood, (x, y - dy + 1): mix(f[(x, y - dy + 1)], dark, 0.35)})
        ink = {'G': '#4C9C6C', 'o': '#D8603C', 'b': '#3C6C9C', 'r': '#B83A44', 'g': '#3E8C5C', 'Y': '#FFF0C0'}
        for i, ch in enumerate(things):
            if ch in ink:
                for j in range(1, 4 if ch in 'rbg' else 3):
                    ok.lay(f, {(x0 + i, y - dy - j): mix(ink[ch], '#FFFFFF', 0.25 if j == 2 else 0)})
    # the stove, with a warm door
    ok.lay(f, ok.sprite(['ssssss', 'dddddd', 'dooood', 'dowwod', 'dddddd'],
                        {'s': '#A8BCB8', 'd': '#34505C', 'o': '#E87028', 'w': '#FFD060'}, 17, y - 4))
    ok.lay(f, ok.sprite(['ppppp', 'PPppq', 'Ppppq'], {'p': '#3A7CA8', 'P': '#7CC0D8', 'q': '#24527C'}, 17, y - 7))
    # the round table, with a cloth
    ok.lay(f, ok.sprite(['.wwwwww.', 'wWWWWWWw', '.ccwcwc.', '...dd...', '..dddd..'],
                        {'w': '#FFF6DC', 'W': '#FFFFF4', 'c': '#DC8C6C', 'd': '#6E3820'}, 28, y - 4))
    for x in range(cx - pl.br + 1, cx + pl.br):
        ok.lay(f, {(x, y + 1): '#8E4A28'})


def hatch(f, pl, k):
    """The round door in the big dome's right wall: shut, or open on the bright tunnel."""
    cx, cy = pl.bx + pl.br - 3, pl.foot - 4
    wide = 20 <= k < 26 or 34 <= k < 38
    edge = set(ok.ring(cx, cy, 9))
    for x, y in ok.disc(cx, cy, 9):
        if x < pl.bx + pl.br:
            if (x, y) in edge:
                c = '#8CB0AC' if y < cy else '#4E7078'
            elif wide:
                c = '#FFE8A4' if y < cy + 2 else '#E8A850'
            else:
                c = '#B8F0E4' if (x - cx, y - cy) in ((-1, -2), (0, -2)) else '#3E7C8C' if abs(x - cx) < 2 and -3 < y - cy < 0 else '#5C8488' if x < cx else '#48707C'
            f[(x, y)] = c


def garden(f, pl):
    cx, cy, r = pl.garden
    floor = cy + 1
    for (x, y), d in dome_px(cx, cy, r, 1).items():
        lit = 1 - math.hypot(x - cx, y - cy + r - 2) / (2.0 * r)
        ok.lay(f, {(x, y): ok.stops_colour([(0, '#183C3C'), (3, '#24584A'), (6, '#58905C'), (8, '#B4CC7C'), (10, '#FFF8CC')], round(10 * max(0, lit)))})
    # the tree: a trunk and a crown of three lit masses
    leaf = {'a': '#B8DC5C', 'b': '#5CA848', 'c': '#2C7040', 't': '#7A4628', 'o': '#F07838'}
    crown = ['..aab..', '.aabbb.', 'aabobbc', 'abbbbcc', '.bocbc.', '...t...', '...t...']
    ok.lay(f, ok.sprite(crown if pl.art else crown[:1] + crown[2:], leaf, cx - 3, floor - (6 if pl.art else 5)))
    ok.lay(f, ok.sprite(['a..b......a..', 'bab.b....bab.', 'cbccbcc.cbccb'] if pl.art else ['a..b....a..', 'cbcbcc.cbcb'],
                        leaf, cx - (6 if pl.art else 5), floor - (2 if pl.art else 1)))
    ok.lay(f, {(x, cy - r + 1): LAMP for x in range(cx - 1, cx + 2)})
    glass(f, cx, cy, r, 1)
    drum(f, cx, cy + 2, r, 2, (cx - 4, cx + 4), 3)


def bunkroom(f, pl):
    """The smallest dome: a bed on legs with a red blanket, a night light, a picture on a dusky wall."""
    cx, cy, r = pl.bunk
    dusk = [(0, '#FFDCA0'), (2, '#E89C6C'), (4, '#B0607C'), (6, '#74488C'), (8, '#463C80'), (10, '#283468')]
    lx, ly = cx - r + 4, cy - 3
    for x, y in dome_px(cx, cy, r, 1):
        ok.lay(f, {(x, y): ok.stops_colour(dusk, step_of(math.hypot(x - lx, y - ly) * 1.05))})
    ok.lay(f, {(lx, ly): LAMP, (lx + 1, ly): LAMP, (lx, ly + 1): '#FFD070', (lx + 1, ly + 1): '#FFD070'})
    ok.lay(f, ok.sprite(['tTt', 'tgt'], {'t': '#5CB4B4', 'T': '#B8F0E4', 'g': '#3E8C5C'}, cx + 1, cy - r + 3))
    bed = {'r': '#D83A3C', 'R': '#F46A58', 'd': '#98243C', 'p': '#FFF8E4', 'q': '#D8C8B0', 'w': '#8A4A34', 'h': '#B8704C', 'n': '#241C48'}
    rows = ['h..........', 'hpp.RRRRR..', 'hpqRrrrrrRh', 'wwwrdrrdrrw', 'wnnnnnnnnnw'] if pl.art else \
        ['hpp.RRRR.', 'hpqRrrrrh', 'wwwrdrrdw', 'wnnnnnnnw']
    ok.lay(f, ok.sprite(rows, bed, cx - len(rows[0]) // 2, cy + 2 - len(rows)))
    glass(f, cx, cy, r, 1)
    drum(f, cx, cy + 2, r, 2, (cx - 4, cx + 4), 2)


def sponges(f, x0, y0, tubes, way=1):
    """Tube sponges: fat tubes that swell and lean, with round dark mouths, lit on the side of the base
    (way 1: the right). tubes: (across, height, width, lean)."""
    for dx, h, w, lean in tubes:
        for j in range(h):
            up = j / max(1, h - 1)                  # 0 at the foot
            shift = round(lean * up ** 1.5)
            slim = 1 if j == 0 or (w > 3 and 0.35 < up < 0.6) else 0
            for i in range(slim if way > 0 else 0, w - (0 if way > 0 else slim)):
                u = i / (w - 1) if way > 0 else 1 - i / (w - 1)
                ok.lay(f, {(x0 + dx + i + shift, y0 - j): ot('ot_deep_coral', step_of(2.2 + 3.4 * u + 2.2 * up))})
        top, shift = y0 - h, round(lean)
        for i in range(w):
            mouth = 0 < i < w - 1
            ok.lay(f, {(x0 + dx + i + shift, top): ot('ot_deep_coral', 0.8 if mouth else 7.8)})
            if mouth:
                ok.lay(f, {(x0 + dx + i + shift, top - 1): ot('ot_deep_coral', 8.6)})


def outside(pl):
    f = sea(pl)
    sand(f, pl)
    return f


def base(f, pl):
    """The whole base, still, with its people and the state of its lights left out."""
    cx, cy, r = pl.bx, pl.by, pl.br
    dx, dy = pl.dock
    tube(f, cx + r - 1, dx + 2, pl.foot - 5, 6)
    for j in range(dy, pl.foot + 1):       # the tunnel's end turns up into the collar
        half = 4 if j < dy + 2 else 2 if j == dy + 2 else 3
        for i in range(-half, half + 1):
            if j == pl.foot and i == 3:
                continue
            ok.lay(f, {(dx + i, j): ot('ot_deep_hull', (8.0, 7.4, 8.4, 6.4, 5.6, 4.8, 3.8, 3.0, 2.2)[i + 4] - (1.6 if j == pl.foot else 0))})
    for i in range(-1, 2):
        for j in range(3):
            ok.lay(f, {(dx - 6 + i, pl.foot - 4 + j): '#F0AC40' if j else '#FFD470'})
    for lx in (dx - 2, dx + 2):
        for j in range(4):
            ok.lay(f, {(lx, pl.foot + 1 + j): ot('ot_deep_hull', 4.6 - j), (lx + 1, pl.foot + 1 + j): ot('ot_deep_hull', 2.6)})
    for (x, y), d in dome_px(cx, cy, r, 3).items():
        ok.lay(f, {(x, y): room_colour(x, y, pl)})
    ribs(f, cx, cy, pl.foot - 12, r, (-0.6, 0.42))
    furniture(f, pl)
    glass(f, cx, cy, r, 2)
    for a in range(200, 246, 4):      # the curved shine
        q = (round(cx + (r - 3) * math.cos(math.radians(a))), round(cy + (r - 3) * math.sin(math.radians(a))))
        f[q] = mix(f[q], '#FFFFF0', 0.55)
    ok.lay(f, {(cx + i, cy - r - 1): ot('ot_deep_hull', 7.5 - abs(i)) for i in range(-2, 3)},
           {(cx + i, cy - r): ot('ot_deep_hull', 5 - abs(i)) for i in range(-3, 4)})
    drum(f, cx, pl.foot + 1, r + 1, 3, (cx - 12, cx - 2, cx + 9), 4)


# ---- the people

SKIN, SKIN_B, SKIN_P = '#985834', '#F0B488', '#D89464'
A_INK = {'h': '#2A1420', 'f': SKIN, 'e': '#1C0C14', 'j': '#1E8C8C', 'J': '#4CC4B4', 'a': '#1E8C8C', 'k': SKIN, 'p': '#E8A878', 'l': '#3A2C54', 's': '#2A1420'}
B_INK = {'h': '#7A2C18', 'f': SKIN_B, 'e': '#3A1C20', 'j': '#B02C5C', 'J': '#E85C80', 'a': '#B02C5C', 'k': SKIN_B, 'l': '#2C4878', 's': '#2A1420'}
P_INK = {'h': '#F0503C', 'H': '#FFF4E4', 'f': SKIN_P, 'e': '#2A1420', 'j': '#244C90', 'J': '#4C84CC', 'a': '#244C90', 'k': SKIN_P, 'l': '#4C3028', 's': '#2A1420', 'b': '#E84C3C', 'y': '#FFE070'}

# drawn facing left, 10 rows; mirrored for facing right
BODY = {'stand': ['.hhh.', 'hhhhh', 'ffehh', 'ffffh', '.JJj.', 'JJjja', 'JJjja', 'kJjjk', '.lll.', '.s.s.'],
        'walk': ['.hhh.', 'hhhhh', 'ffehh', 'ffffh', '.JJj.', 'JJjja', 'JJjja', '.jjjk', 'll.l.', 's..s.'],
        'stir': ['..hhh.', '.hhhhh', '.ffehh', '.ffffh', '..JJj.', 'kJJjja', '.JJjja', '..jjjk', '..lll.', '..s.s.'],
        'stir2': ['..hhh.', '.hhhhh', '.ffehh', '.ffffh', '..JJj.', '.JJjja', 'kJJjja', '..jjjk', '..lll.', '..s.s.'],
        'wave': ['pp......', 'pp......', 'JJ..hhh.', '.JJhhhhh', '..Jffehh', '..Jffffh', '...JJJj.', '...JJjja', '...JJjja', '....jjjk', '....lll.',
                 '....s.s.'],
        'wave2': ['..pp....', '..pp....', '.JJ.hhh.', '.JJhhhhh', '..Jffehh', '..Jffffh', '...JJJj.', '...JJjja', '...JJjja', '....jjjk', '....lll.',
                  '....s.s.'],
        'carry': ['..hhh.', '.hhhhh', '.ffehh', '.ffffh', 'bybJj.', 'yyyJja', 'bybkja', '..jjj.', '..lll.', '..s.s.'],
        'sit': ['.hhh.', 'hhhhh', 'ffehh', 'ffffh', '.JJj.', 'kJJjj', '.JJjj', '.llll', '.l..w', '.s..w']}


def person(f, ink, pose, x, foot, right=False):
    """A person whose body's left column is x (the middle of the head is x + 2), feet on row `foot`."""
    rows = BODY[pose]
    wide = max(len(r) for r in rows)
    extra = wide - 5
    if right:
        rows, x0 = [r.ljust(wide, '.')[::-1] for r in rows], x
    else:
        x0 = x - extra
    ok.lay(f, ok.sprite(rows, dict(ink, w='#6E3820'), x0, foot + 1 - len(rows)))


def people(f, pl, k):
    """Who is where, from frame k, held for two frames at a time."""
    y = pl.foot
    # A, at the stove: stirs, turns when the pilot comes, looks at the glass and waves
    pose, right = ok.held(k, [(0, ('stir', 0)), (4, ('stir2', 0)), (8, ('stir', 0)), (12, ('stir2', 0)), (16, ('stir', 0)),
                              (20, ('stand', 1)), (28, ('stand', 0)), (30, ('wave', 0)), (32, ('wave2', 0)), (34, ('wave', 0)),
                              (36, ('stand', 0)), (40, ('stir2', 0)), (44, ('stir', 0))])
    person(f, A_INK, pose, 23, y, right)
    # B, at the table: hurries to the hatch, comes back with the pilot
    x, pose, right = ok.held(k, [(0, (36, 'sit', 0)), (16, (36, 'stand', 1)), (18, (37, 'walk', 1)), (20, (38, 'stand', 1)),
                                 (24, (36, 'walk', 0)), (26, (35, 'stand', 0)), (36, (36, 'stand', 1)), (40, (36, 'sit', 0))])
    person(f, B_INK, pose, x, y, right)
    if 22 <= k < 38:
        x, pose, right = ok.held(k, [(22, (42, 'carry', 0)), (26, (40, 'carry', 0)), (28, (40, 'stand', 0)), (34, (41, 'walk', 1)), (36, (42, 'stand', 1))])
        person(f, P_INK, pose, x, y, right)


def cake(f, pl, k):
    if not 28 <= k < 42:
        return
    x, y = 30, pl.foot - 5
    ok.lay(f, ok.sprite(['.www.', 'pwpwp', 'ccccc'], {'w': '#FFFFFF', 'p': '#F48CA4', 'c': '#8A4428'}, x - 1, y - 2))
    ok.lay(f, {(x + 1, y - 3): '#58B4C8'})
    g = ok.swell(k, 27, 31, 36, 41)
    if g > 0.1:
        flame = mix(f[(x + 1, y - 4)], '#FF7A28', g)
        for i in range(-5, 6):
            for j in range(-5, 5):
                d = math.hypot(i, j)
                glaze(f, (x + 1 + i, y - 4 + j), CANDLE, 0.7 * g * max(0, 1 - d / 5))
        ok.lay(f, {(x + 1, y - 4): flame})


# ---- the submarine

TANG = {'o': '#E0701C', 'y': '#FF9C24', 'h': '#FFC84C', 'd': '#A8481C', 'w': '#F8F4E4', 'v': '#B4BCC0', 'g': '#5A94A0', 'c': '#B4E4DC',
        'G': '#24506C', 'K': '#3C7C90', 'i': '#E4FFF4', 'L': '#FFFBE0', 'p': '#8CA8AC', 'q': '#4C6874',
        'H': '#F0503C', 'B': '#FFF4E4', 'F': SKIN_P, 'e': '#2A1420', 'J': '#3C6CB8'}
SUB = ['......hhh........',
       '.....hyyyo.......',
       '....hhhhhhhhh....',
       '..hhyyyyyycccch..',
       'phyyyyyyycKHHHcy.',
       '.oyygiyycGHHHHHcy',
       'phyyggyycGBFFeFcy',
       '.oyyyyyycKFFFFKco',
       'p.wwoyyyycJJJJcwL',
       '..vwwwwwwwccccwLL',
       '....wwwwwwwwwwwv.',
       '......vvvvvvvv...']
SUB_FRONT = ['.....hhh.....',
             '.....yyo.....',
             '...hhhhhhh...',
             '..hyccccyyo..',
             '.hycGHHGcyyo.',
             '.ycGHHHHGcyo.',
             '.ycGeFFeGcyo.',
             '.oygFFFFKgoo.',
             '.wwwgJJgwwwv.',
             '.LLwwccwwwLL.',
             '..Lwwwwwwwv..',
             '....vvvvv....']


def sub_sprite(way, crew):
    rows = list(SUB_FRONT if way == 0 else SUB)
    ink = dict(TANG)
    if not crew:         # its light is left on over the empty seat
        ink.update(H='#3C7C90', B='#3C7C90', F='#78B4A8', e='#78B4A8', J='#E8B868')
    if way < 0:
        rows = [r[::-1] for r in rows]
    wide = len(rows[0])
    return {(i - wide // 2, j - 6): ink[ch] for j, r in enumerate(rows) for i, ch in enumerate(r) if ch in ink}


# frame: (x, y, way, how hard its lamps shine, behind the ridge)
SUB_ART = [(6, (60, 20, -1, 1, 1)), (8, (56, 15, -1, 1, 0)), (10, (53, 15, -1, 1, 0)), (12, (53, 17, 0, 1, 0)),
           (14, (54, 21, 1, 1, 0)), (16, (54, 26, 1, .8, 0)), (18, (54, 30, 1, .5, 0)), (20, (54, 31, 1, .2, 0)), (36, (54, 31, 1, .5, 0)),
           (38, (54, 28, 1, 1, 0)), (40, (57, 22, 1, 1, 0)), (42, (60, 16, 1, 1, 0)), (44, (65, 19, 1, 1, 1))]
SUB_FACE = [(6, (66, 34, -1, 1, 0)), (8, (61, 34, -1, 1, 0)), (10, (57, 34, -1, 1, 0)), (12, (55, 34, 0, 1, 0)),
            (14, (55, 35, 1, 1, 0)), (16, (54, 36, 1, .8, 0)), (18, (54, 37, 1, .5, 0)), (20, (54, 38, 1, .2, 0)), (36, (54, 38, 1, .5, 0)),
            (38, (56, 36, 1, 1, 0)), (40, (58, 34, 1, 1, 0)), (42, (63, 34, 1, 1, 0)), (44, (70, 34, 1, 1, 0))]


def sub_at(k, pl):
    path = SUB_ART if pl.art else SUB_FACE
    return ok.held(k, path) if 6 <= k < 46 else None


def may(x, y, pl):
    return 0 <= x < N and 0 <= y < N and (pl.art or y >= 28 or not ok.near_calm(x, y))


def soft_edge(x, y, pl):
    """On the face, light fades out before it reaches the still water round the clock."""
    if pl.art or y >= 31:
        return 1.0
    side = max(0.0, (10 - x) / 4, (x - 54) / 4)
    return min(1.0, side if y < 28 else max(side, (y - 27) / 4))


def lamps(f, pl, k):
    """The submarine's two lamps: one soft cone ahead and a little down, in coarse steps."""
    g = ok.swell(k, 0, 6, 42, 47)
    cx, cy = (61, 24) if pl.art else (64, 30)
    if g:                                   # what shows over the ridge before and after
        early = max(1 - ease((k - 5) / 7), ease((k - 40) / 3) * (1 - ease((k - 44) / 4)))
        for y in range(N):
            for x in range(40, N):
                d = math.hypot(x - cx, (y - cy) * 1.2)
                if y < pl.crest(x) and d < 15 and may(x, y, pl):
                    shine(f, (x, y), '#8CD8C0', 0.8 * g * early * soft_edge(x, y, pl) * (1 - d / 15) ** 1.2, 1.0)
    at = sub_at(k, pl)
    if not at or at[4]:
        return
    sx, sy, way, power, _ = at
    if way == 0:
        return
    ox, oy, ang = sx + 7 * way, sy + 3, math.radians(32)
    for y in range(N):
        for x in range(N):
            u = (x - ox) * way * math.cos(ang) + (y - oy) * math.sin(ang)
            v = abs(-(x - ox) * way * math.sin(ang) + (y - oy) * math.cos(ang))
            if 0 <= u < 17 and may(x, y, pl):
                half = 1.2 + 0.36 * u
                s = power * (1 - u / 17) * max(0.0, min(1.0, 0.5 + (half - v) / 2.5))
                shine(f, (x, y), '#B4ECC8', 0.5 * soft_edge(x, y, pl) * round(s * 5) / 5, 0.6)


def submarine(f, pl, k, ridge):
    at = sub_at(k, pl)
    if not at:
        return
    sx, sy, way, _, behind = at
    crew = not 20 <= k < 38
    for (i, j), c in sub_sprite(way, crew).items():
        q = (sx + i, sy + j)
        if behind and q in ridge:
            continue
        if may(*q, pl):
            f[q] = c
    if way:                                 # the propeller: two held poses
        x = sx - 8 * way
        if k % 4 >= 2 and not 20 <= k < 36:
            for j in (-2, 0, 2):
                q = (x, sy + j)
                if q in f and f[q] in (TANG['p'], TANG['q']):
                    f[q] = '#587880'


def dock_light(f, pl, k):
    """The ring round the collar: amber, then green while the submarine is there."""
    dx, dy = pl.dock
    g = ease((k - 18) / 6) - ease((k - 38) / 7)
    c = mix('#FFA030', '#58F08C', g)
    for i in range(-4, 5):
        ok.lay(f, {(dx + i, dy): mix(c, '#FFFFFF', 0.3 if i in (-2, -1) else 0), (dx + i, dy + 1): mix(c, '#14303C', 0.5)})
    for i in range(-7, 8):
        for j in range(-4, 6):
            d = math.hypot(i, j)
            if d < 7:
                shine(f, (dx + i, dy + j), c, 0.3 * (1 - d / 7), 0.12)


def puff(f, pl, k):
    """Sand that the submarine stirs up as it settles: a low, lumpy cloud that spreads along the ground."""
    if not 16 <= k < 34:
        return
    u = (k - 16) / 18
    reach, tall = 4 + 9 * u ** 0.6, 3 + 5 * u ** 0.7
    strength = 0.95 * ease(u / 0.25) * (1 - ease((u - 0.3) / 0.7))
    for x in range(pl.dock[0] - 14, N):
        for y in range(pl.sand - 6, pl.sand + 6):
            dx, up = (x - pl.dock[0]) / reach, (pl.sand + 4 - y) / tall
            lump = 0.5 + 0.28 * math.sin(x * 1.15 + y * 0.5) + 0.22 * math.sin(x * 0.6 - y * 1.1 + 2)
            body = 1 - dx * dx - max(0.0, up) ** 2 * (1.5 - lump)
            if body > 0:
                glaze(f, (x, y), mix('#4C8478', '#A8C49C', lump), strength * min(1.0, body * 1.3) * (0.4 + 0.6 * lump))


# ---- the anglerfish

ANGLER = {'b': '#6C4C74', 'B': '#94688C', 'c': '#40304C', 'f': '#B47C7C', 'F': '#E0A48C', 'w': '#FFF8E0', 'e': '#140C1C', 'm': '#24142C',
          't': '#54405E', 's': '#A08890'}
FISH = {'look': ['....sssss..',
                 '...s.....LL',
                 '...bBBBb.LL',
                 '..BBBBBBb..',
                 't.BBBBmmbF.',
                 'ttBBBBwmmF.',
                 'tbBBBbwwefF',
                 't.bbbbfffFF',
                 '.tbbbmmmmmm',
                 '..bcbfwfwf.',
                 '...ccffff..'],
        'puzzle': ['....sssss..',
                   '...s.....LL',
                   '...bBmmb.LL',
                   '..BBBBBBmm.',
                   't.BBBwwwBF.',
                   'ttBBBwweeF.',
                   'tbBBBwweefF',
                   't.bbbbffffF',
                   '.tbbbfmmmf.',
                   '..bcbffwff.',
                   '...ccffff..'],
        'jump': ['..sssss....',
                 '.s.....LL..',
                 '...bBB.LL..',
                 '..BBBBBBb..',
                 't.BBBwwwbF.',
                 'ttBBBwewFF.',
                 'tbBBBwwwfF.',
                 't.bbbbffff.',
                 '.tbbbfmmf..',
                 '..bcbfmmf..',
                 '...ccfff...']}


def lantern(f, x, y, power, size, pl):
    """A soft light with a core of one or four pixels."""
    for j in range(-6, 8):
        for i in range(-6, 8):
            d = math.hypot(i - 0.5, j - 0.5) if size > 1 else math.hypot(i, j)
            reach = 6.0 if size > 1 else 3.6
            q = (x + i, y + j)
            if d < reach and may(*q, pl):
                shine(f, q, '#9CF0C8', power * 0.55 * soft_edge(*q, pl) * (1 - d / reach) ** 1.3, 0.8)
    for j in range(size):
        for i in range(size):
            if may(x + i, y + j, pl):
                glaze(f, (x + i, y + j), '#F0FFD8', 1.0 if size > 1 else power)


def angler(f, pl, x, y, pose, right, seen, power, size=2):
    """An anglerfish whose sprite's top left is (x, y); seen: how far its body stands out from the dark."""
    rows = FISH[pose]
    if not right:
        rows = [r[::-1] for r in rows]
    lit = [(i, j) for j, r in enumerate(rows) for i, ch in enumerate(r) if ch == 'L']
    lx, ly = min(i for i, _ in lit), min(j for _, j in lit)
    lantern(f, x + lx, y + ly, power, size, pl)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            q = (x + i, y + j)
            if ch == 'w' and size == 1 and j > 7:
                ch = 'F'                        # far off, its teeth do not show
            if ch in ANGLER and may(*q, pl):
                near = max(0.0, 1 - math.hypot(i - lx, j - ly) / 9)
                ink = ANGLER[ch] if size > 1 else mix(ANGLER[ch], '#8048B0', 0.4)      # far off, all violet
                glaze(f, q, mix(ink, '#FFE8B8', 0.0 if ch in 'em' else 0.3 * near), seen)


VISIT_ART = [(0, (-6, 8, .0, .5)), (6, (-6, 9, .0, .6)), (12, (-5, 11, .1, .7)), (16, (-3, 14, .25, .8)), (18, (-1, 17, .5, .9)), (20, (0, 19, .7, 1)),
             (22, (2, 21, .9, 1)), (24, (3, 23, 1, 1)), (32, (1, 20, 1, 1)), (34, (-1, 21, 1, 1)),
             (36, (-3, 19, .8, 1)), (38, (-6, 16, .5, .9)), (40, (-8, 14, .2, .8)), (42, (-8, 11, .0, .7)), (45, (-7, 9, 0, .6))]
VISIT_FACE = [(0, (-6, 13, .0, .5)), (6, (-6, 14, .0, .6)), (12, (-5, 17, .1, .7)), (16, (-4, 20, .25, .8)), (18, (-3, 24, .5, .9)), (20, (-1, 28, .7, 1)),
              (22, (1, 30, .9, 1)), (24, (3, 31, 1, 1)), (32, (1, 29, 1, 1)), (34, (-1, 30, 1, 1)),
              (36, (-3, 27, .8, 1)), (38, (-6, 23, .5, .9)), (40, (-8, 19, .2, .8)), (42, (-8, 16, .0, .7)), (45, (-7, 14, 0, .6))]


def fish(f, pl, k):
    hum = 0.5 - 0.5 * math.cos(2 * math.pi * k / FRAMES)
    if pl.art:
        angler(f, pl, 33, 1 + (12 <= k < 36), 'look', False, 0.2 + 0.14 * hum, 0.65 + 0.2 * hum, 1)
        lantern(f, 60, 6, 0.5 + 0.15 * hum, 1, pl)
    else:
        angler(f, pl, 57, 3 + (12 <= k < 36), 'look', False, 0.2 + 0.14 * hum, 0.65 + 0.2 * hum, 1)
    x, y, seen, power = ok.held(k, VISIT_ART if pl.art else VISIT_FACE)
    angler(f, pl, x, y, ok.held(k, [(0, 'look'), (26, 'puzzle'), (32, 'jump'), (36, 'look')]), k < 34, seen, power, 2 if 16 <= k < 42 else 1)


# ---- snow, sea fans, light

def snow(f, pl, k, count=26):
    """Marine snow: each speck makes one slow fall a loop and fades at both ends of it."""
    for i in range(count):
        u = (k / FRAMES + noise(i, 1, 41)) % 1.0
        x = math.floor(N * (i + 0.5 * noise(i, 2, 41)) / count + 1.6 * math.sin(2 * math.pi * (u + noise(i, 4, 41))))
        y = math.floor((2 if pl.art or not 9 < x < 55 else 29) + noise(i, 3, 41) * (40 if pl.art or not 9 < x < 55 else 8) + 15 * u)
        if may(x, y, pl):
            glaze(f, (x, y), SNOW, (0.62 if i % 3 == 0 else 0.36) * min(1.0, 4 * u, 4 * (1 - u)))


def fan(f, x0, y0, size, k, late=0):
    """A sea fan: ribs that spread from one foot with fine lace between, whose top leans over and back once a loop."""
    move = ok.held((k - late) % FRAMES, [(0, 0), (12, 1), (24, 0), (36, -1)])
    for t in range(size + 1):                     # rows, from the foot up
        lean = round(move * (t / size) ** 1.6)
        for i in range(-size, size + 1):
            d, a = math.hypot(i, t), math.degrees(math.atan2(i, t))
            if d > size * (0.86 + 0.14 * math.cos(math.radians(a * 1.2))) + 0.35 * math.sin(a * 0.22) or abs(a) > 66:
                continue
            rib = min(abs(a - m) for m in (-62, -38, -14, 12, 36, 60)) * d / 57
            if rib < 0.56 or d < 2:
                step = 4.0 + 3.6 * d / size
            elif round(d) % 3 == 0:
                step = 2.4 + 2.6 * d / size
            elif d > size - 1.4:
                continue
            else:
                step = 1.4 + 0.8 * d / size
            ok.lay(f, {(x0 + i + lean, y0 - t): ot('ot_deep_coral', step_of(step))})


def garden_hum(f, pl, k):
    """The garden lamp's slow swell, twice a loop."""
    cx, cy, r = pl.garden
    g = 0.5 - 0.5 * math.cos(4 * math.pi * k / FRAMES)
    for (x, y), d in dome_px(cx, cy, r, 1).items():
        shine(f, (x, y), '#F8FFC0', 0.22 * g * max(0.0, 1 - math.hypot(x - cx, y - cy + r) / (1.5 * r)), 0.3)


PLACES = {art: Place(art) for art in (False, True)}
SEAS = {art: outside(p) for art, p in PLACES.items()}


def _base(pl):
    f = dict(SEAS[pl.art])
    base(f, pl)
    return f


BASES = {art: {q: c for q, c in _base(p).items() if c != SEAS[art][q]} for art, p in PLACES.items()}
RIDGES = {art: {(x, y) for x in range(40, N) for y in range(N) if y >= p.crest(x)} for art, p in PLACES.items()}


def small_domes(f, pl):
    garden(f, pl)
    bunkroom(f, pl)


def frame(k, art):
    pl = PLACES[art]
    f = dict(SEAS[art])
    fish(f, pl, k)
    snow(f, pl, k)
    lamps(f, pl, k)
    puff(f, pl, k)
    f.update(BASES[art])
    hatch(f, pl, k)
    people(f, pl, k)
    cake(f, pl, k)
    glass(f, pl.bx, pl.by, pl.br, 2)
    dock_light(f, pl, k)
    submarine(f, pl, k, RIDGES[art])
    small_domes(f, pl)
    garden_hum(f, pl, k)
    if art:
        fan(f, 22, 61, 9, k)
        sponges(f, 2, 62, [(4, 8, 4, 2), (0, 5, 4, -1), (8, 3, 4, 1)])
        fan(f, 61, 60, 7, k, 5)
        sponges(f, 33, 62, [(0, 3, 3, -1), (3, 5, 4, 0)], -1)
    else:
        fan(f, 24, 63, 7, k)
        sponges(f, 33, 63, [(0, 2, 3, -1), (3, 4, 4, 0)], -1)
        fan(f, 61, 62, 6, k, 5)
    return f


if __name__ == '__main__':
    problems, code = ok.build(SLUG, frame, META, ground='dark', n=FRAMES, speed_ms=SPEED,
                              keep=('#FFFFFF', '#D83A3C', '#F46A58', LAMP, '#FF9C24', '#F8F4E4', '#F0FFD8', '#58F08C', '#FFA030'))
    for version in ('face', 'art'):
        ok.key_frames(SLUG, (0, 6, 12, 18, 24, 30, 34, 42), version)
        ok.every_frame(SLUG, version)
    ok.panel_view(SLUG, (0, 24, 30))
    ok.finish(problems, code)
