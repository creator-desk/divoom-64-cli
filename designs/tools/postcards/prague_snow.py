"""prague-snow: Prague Bridge, Winter Postcards (a spare idea, undated). The blue hour on an old stone bridge of our own in
Prague, in falling snow. The parapet runs away from us on the right, past four iron gas lamps and two weathered stone
figures, to a dark bridge tower with a steep wedge of a roof and a lit gate. Over the river the long castle lies whole on its
hill, with a row of tiny gold windows and the thin spires of a great church in its middle. The figures are nobody in
particular: a reader with a book, and someone in a cloak. There is no cross, halo, crest or lettering anywhere.

The story, once a loop (48 frames at 200 ms): the lamplighter strolls off along the bridge (40-50, over the loop's join), and
behind his back the near lamp sinks to a red ember (1-11). He looks round (9), comes back (12-23), reaches up with the pole (24)
and the lamp swells to full gold again (26-36). Its light runs over the snow, the wall and the reader, and finds a pigeon asleep
on the stone hat. It opens an eye (34), puffs itself up (37-41) and goes back to sleep (45). The lamplighter touches the peak of
the cap to it (36-39) and walks on. In the castle one window goes out and another comes on, and later they change back.

How it is drawn: along() puts everything on one line of perspective, so the lamps, the figures and the wall shrink together.
Every material is a ramp from the evening's blue to full lamplight by way of rose, and lamplight() says how brightly the four
lamps light a place on the bridge, so a change of the near lamp recolours all it touches and nothing goes grey. Each lamp's halo
is laid before the figures that stand nearer than it. The people, the river and the pigeon move on the shared beat of three
frames. The flakes fall at two depths along swaying paths, at sub-pixel places, and warm as they pass a lamp.

The face keeps its sky still behind the clock: the tower and the near lamp rise only in the side columns, and neither snow nor
lamplight enters the space above row 28. The art version raises the lamps, the tower and the castle, and it snows everywhere."""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'prague-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Prague Bridge", "category": "creative",
        "description": "Gas lamps lead across an old stone bridge in falling snow, below a castle on its hill, and the "
                       "lamplighter comes back for the one that went out. #prague #snow #pixelart"}
TEXT = ('#FFF6DC', '#FFCF8A')
SKY = {False: [(0, '#0E1858'), (12, '#17226C'), (24, '#33328A'), (28, '#664E9E'), (33, '#A274B0'),
               (39, '#C898B8'), (63, '#C898B8')],
       True: [(0, '#0E1858'), (8, '#1A2470'), (14, '#403C98'), (20, '#7C58A8'), (27, '#B080AE'), (63, '#B080AE')]}

# Every lit thing is one ramp from the blue of the evening to full lamplight, by way of rose, so that it never goes grey.
pk.register_ramps({
    'wp_prague_snow': pk.make_ramp(['#202C74', '#3C4C9E', '#6C68AE', '#B47C98', '#EAA468', '#FFD080', '#FFF2C4']),
    'wp_prague_stone': pk.make_ramp(['#10153E', '#222859', '#40396A', '#775066', '#B07656', '#E2A868', '#FFDCA0']),
    'wp_prague_statue': pk.make_ramp(['#2C3272', '#4A5094', '#6E70AE', '#988CB4', '#C8A4A4', '#F0C898', '#FFE8BC']),
    'wp_prague_iron': pk.make_ramp(['#080B26', '#10143A', '#1E1C44', '#3C2A46', '#6E4640', '#A87044', '#D89C58']),
    'wp_prague_coat': pk.make_ramp(['#0C1038', '#1A2054', '#2A2C62', '#48395E', '#765250', '#A87A54', '#D8A86C']),
    'wp_prague_red': pk.make_ramp(['#5C1848', '#8C1E48', '#BC2844', '#E63C40', '#FF6248', '#FF8C5C']),
    'wp_prague_skin': pk.make_ramp(['#5A3A66', '#8A5470', '#C07C74', '#EAA880', '#FFD0A0']),
})


def arr(c):
    return np.array(rgb(c), float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((arr(c) if isinstance(c, str) else c) - im[y, x]) * min(1.0, a)


def lit(material, light):
    """A material's colour under a light of 0 (blue shade) .. 1 (right under a lamp)."""
    return arr(pk.shade('wp_prague_' + material, 10 * max(0.0, min(1.0, light))))


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


# ---- the bridge in perspective: s is how many pixels a metre takes at some distance

VX, VY = 5.0, 47.0                  # where the bridge runs to
EYE, SIDE, WALL = 1.7, 5.8, 1.1     # our eye, the parapet to our right, the parapet's height, in metres
NEAR = 9.3                          # s at the near lamp
DEPTH = 64.0                        # s times the distance
HEAD = {False: 2.40, True: 3.40}    # the lamps' flames above our eye
LAMPS = [1.0, 1.6, 3.1, 5.0]      # how many times as far as the near one
FIGS = [1.25, 2.05]                 # the two stone figures, with the second lamp between them


def along(t):
    """(x, the parapet's top row, s) at t times the near lamp's distance."""
    s = NEAR / t
    return VX + SIDE * s, VY + (EYE - WALL) * s, s


# ---- the story

def lamp_level(k):
    """The near lamp: 1 burning, 0 an ember. It sinks over 10 frames and swells over 10."""
    return 1 - pk.hold(k, FRAMES, (1, 11), (26, 36))


def where(k):
    """The lamplighter: (how far back towards us, 0..1; pose; which way he faces, 1 right)."""
    b = beat(k)
    for q in (b, b + 32):                                  # the walk away runs on over the loop's join
        if 27 <= q < 34:
            return 1 - (q - 26) / 8, 'ab'[q % 2], -1
    if k < 12:
        return 0.0, 'stand', (-1 if k < 9 else 1)
    if b < 16:
        return (b - 7) / 9, 'ab'[b % 2], 1
    return 1.0, 'reach' if b < 24 else 'salute', 1


def window_levels(k):
    out = pk.hold(k, FRAMES, (5, 13), (38, 46))
    on = pk.hold(k, FRAMES, (12, 20), (30, 38))
    return 1 - out, on


# ---- light

def ground(x, y):
    """Where a pixel of the paving lies: (metres right of us, metres away)."""
    s = max(.2, (y + .5 - VY) / EYE)
    return (x + .5 - VX) / s, DEPTH / s


LAMP_AT = [(SIDE, DEPTH / NEAR * t) for t in LAMPS]


def lamplight(X, Z, g, reach=2.6):
    """How brightly the lamps light the place (X, Z) on the bridge."""
    total = 0.0
    for i, (lx, lz) in enumerate(LAMP_AT):
        d2 = (X - lx) ** 2 + (Z - lz) ** 2 * .55
        total += (g if i == 0 else 1.0) / (1 + d2 / reach ** 2) ** 1.4
    return min(1.0, total)


# ---- far away: the castle, the hill, the river, the tower

GOLD, GOLD2 = '#FFC860', '#E09A58'
WALL_C, WALL_D, ROOF_S, ROOF_D = '#3E3A7C', '#302D6A', '#98A0DC', '#6E74BC'


def castle(im, art, lv):
    """The castle, whole: a long low block with its row of tiny windows, and the church's spires rising from its middle."""
    x0, x1, eave, base = (11, 33, 32, 35) if not art else (11, 33, 22, 27)
    for x in range(x0, x1 + 1):
        wing = x < x0 + 4 or x > x1 - 4                    # a slightly higher pavilion at each end
        e = eave - (1 if wing else 0)
        for y in range(e, base + 1):
            put(im, x, y, WALL_D if x in (x0 + 4, x1) else WALL_C)
        put(im, x, e, ROOF_S)
        if art:
            put(im, x, e + 1, ROOF_D)
    tones = {'T': '#2C2A68', 's': ROOF_S, 'r': ROOF_D, 'n': '#3E3A7C', 'g': GOLD2}
    for j, r in enumerate(CHURCH[art]):
        for i, ch in enumerate(r):
            if ch in tones:
                put(im, 17 + i, base + 1 - len(CHURCH[art]) + j, tones[ch])
    y = base - 1
    for x in (*range(x0 + 1, 16, 2), *range(28, x1, 2)):
        put(im, x, y, GOLD)
        if art:
            put(im, x, y - 2, GOLD2, .85)
    for x, a in zip((x0 + 3, 30), lv):
        put(im, x, y, WALL_C)
        put(im, x, y, '#7A4468', min(1, a * 2))
        put(im, x, y, GOLD, max(0, a * 2 - 1))


CHURCH = {False: ['........T..',
                  '.T..T...T..',
                  'nT.nT..nTT.',
                  'nTsnTssnTTs',
                  'nTrnTrrnTTr',
                  'nTTnTTTnTTT',
                  'nTgnTgTnTgT',
                  'nTTnTTTnTTT'],
          True: ['........T..',
                 '........T..',
                 '.T..T..nTT.',
                 '.T..T..nTT.',
                 '.T..T..nTT.',
                 'nT.nT..nTT.',
                 'nT.nT.nTTTT',
                 'nT.nT.sssss',
                 'nTsnTsnTTTT',
                 'nTTnTTnTnTT',
                 'nTTnTTnTnTT',
                 'nTTnTTnTTTT',
                 'nTTnTTnTTTT',
                 'nTgnTgnTgTT',
                 'nTgnTgnTgTT',
                 'nTTnTTnTTTT']}
BANK = {False: 42, True: 42}        # the first row of the river


def hill(im, art):
    """The castle's hill, plain and dark, falling away to the right so that the near figure stands against the sky."""
    top = 36 if not art else 28
    for x in range(10, N):
        t = round(top + (BANK[art] - 2 - top) * smoothstep((x - 34) / 13))
        for y in range(t, BANK[art]):
            q = (y - t) / max(1, BANK[art] - 1 - t)
            put(im, x, y, '#5E68B4' if y == t else mix('#34388A', '#20235C', round(q * 4) / 4))
    for x in (42, 55):                                     # two lamps on the far quay
        put(im, x, BANK[art] - 1, GOLD)


def river(im, art, b):
    """A clear stretch of dark river, with two broad strokes of the quay's lamplight that swell and sink."""
    y0 = BANK[art]
    for y in range(y0, 54):
        for x in range(8, N):
            put(im, x, y, mix('#4A4690', '#181C58', min(1, (y - y0) / 3)))
    for i, x in enumerate((42, 55)):
        a = .66 + .24 * math.sin(2 * math.pi * (b / 32 + i * .4))
        for y, half, w in ((1, 2, .95), (3, 2, .75), (5, 1, .5)):
            for q in range(-half, half + 1):
                put(im, x + q, y0 + y, '#F0A860', a * w * (1 if abs(q) < half else .5))


def tower(im, art, g):
    """The bridge tower: dark stone, a steep wedge of a roof and a lit gate."""
    peak, eave = (12, 25) if not art else (4, 18)
    for y in range(peak, eave + 1):
        t = (y - peak) / (eave - peak)
        a, z = round(3 - 2.2 * t), round(6 + 2.2 * t)
        for x in range(a, z + 1):
            put(im, x, y, '#4E58A8' if x == a else '#30367C' if x > 5 + t else '#1C215A')
    for x in range(3, 7):                                  # one plain ridge
        put(im, x, peak, '#4E58A8')
    for y in range(eave + 1, 49):
        for x in range(0, 10):
            put(im, x, y, '#3C3C7E' if x > 7 else '#282A66' if x > 2 else '#1E2054')
    for x in (0, 9):
        for y in range(eave - 4, eave + 4):
            put(im, x, y, '#1C2058' if x == 0 else '#34387A')
        put(im, x, eave - 5, '#98A2E0')
    for x in range(0, 10):
        put(im, x, eave + 1, '#8C96D4')
        put(im, x, eave + 2, '#181B4A')
        put(im, x, eave + 10, '#4C5098')
    for x in (3, 6):
        for y in range(eave + 5, eave + 8):
            put(im, x, y, '#F0B058' if y > eave + 5 else '#B87850')
    for y in range(39, 49):                                # the gate, with a lamp's glow in it
        for x in range(2, 8):
            if y == 39 and x in (2, 7):
                continue
            d = math.hypot(x - 4.5, (y - 47) * .75)
            put(im, x, y, mix(mix('#FFD078', '#D87850', min(1, d / 3)), '#4A2C5C', max(0, min(1, (d - 2.5) / 3.5))))


# ---- the bridge

def deck(im, g):
    for y in range(48, N):
        for x in range(0, N):
            X, Z = ground(x, y)
            if X > SIDE or X < -SIDE:
                continue
            L = .18 + .66 * lamplight(X, Z, g, 2.6)
            track = abs(X - 1.9 - .5 * math.sin(Z * .9))     # trodden by the evening's walkers
            n = vnoise(x, y * 1.7, 2.4, 21)
            if track < 1.5:
                L -= .07 + (.07 if n > .56 else 0)
            elif n > .72:
                L += .05
            im[y, x] = lit('snow', L)
    for i in range(16):                                    # a line of footprints beside the lamps
        Z = 6.2 + i * .62
        s = DEPTH / Z
        x, y = round(VX + (3.5 if i % 2 else 4.1) * s), int(VY + EYE * s)
        L = .18 + .66 * lamplight(3.8, Z, g, 2.6)
        for j in range(2 if s > 6.5 else 1):
            put(im, x + j, y, lit('snow', L - .13))


def parapet(im, g):
    for x in range(10, N):
        s = (x + .5 - VX) / SIDE
        top, foot = VY + (EYE - WALL) * s, VY + EYE * s
        Z = DEPTH / s
        lamp = lamplight(SIDE - .6, Z, g, 2.2)
        cap = 1 if s < 5 else 2
        t, f = round(top), round(foot)
        for y in range(t - cap, min(N, f)):
            if y < t:
                im[y, x] = lit('snow', .30 + .52 * lamp + (.08 if y == t - cap else 0))
                continue
            h = (y + .5 - top) / (foot - top)
            L = .12 + .50 * lamp * (1 - .3 * h)
            row = int(h * 2)
            joint = int(Z * .8 + row * .5) != int(DEPTH / ((x + 1.5 - VX) / SIDE) * .8 + row * .5)
            if s > 4 and (joint or int((y + 1.5 - top) / (foot - top) * 2) != row):
                L -= .04
            if y == t:
                L -= .05
            im[y, x] = lit('stone', L)
        if f < N:
            im[min(N - 1, f), x] = lit('snow', .22 + .7 * lamp)


READER = ['..WWWWWW..',
          '.dddddddd.',
          '...cccb...',
          '...cccb...',
          '....bb....',
          '...bbbb...',
          '..bbbbbe..',
          'PP.bbbbbe.',
          'dPPbbbbbe.',
          '.dPPcbbbe.',
          '..dcccbbe.',
          '...bdbbde.',
          '...bdbbde.',
          '...bdbbde.',
          '...bdbbde.',
          '...bdbbde.',
          '..bbdbbdbe']
# a round head on a cloak that widens to the ground: a hat's brim on this small a figure makes a cross
CLOAK = ['..WW..',
         '..cb..',
         '..cb..',
         '.bbbe.',
         'bbbbbe',
         'bdbbbe',
         'bdbdbe',
         'bdbdbe',
         'bdbdbe',
         'bdbdbe']
# for each tone of the stone: how light it is in the dusk, and how much a lamp adds
FACING = {'d': (.03, .08), 'b': (.12, .23), 'c': (.16, .34), 'e': (.20, .62), 'P': (.36, .50)}


def statue(im, rows, x0, y0, light, foot, half):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 'W':                                  # the hat's snow, kept cool against the lamps behind it
                put(im, x0 + i, y0 + j, mix('#8C94D4', '#E2DCF2', light))
            elif ch != '.':
                put(im, x0 + i, y0 + j, lit('statue', FACING[ch][0] + light * FACING[ch][1]))
    mid = x0 + len(rows[0]) / 2
    y1 = y0 + len(rows)
    for y in range(y1, foot):                              # the plinth stands on the parapet's snow and leaves its line whole
        for x in range(round(mid - half), round(mid + half)):
            q = (x + .5 - mid) / half
            put(im, x, y, lit('snow', .34 + .4 * light) if y == y1 else lit('statue', .06 + light * (.14 + .4 * (q > .55))))


BIRD = {'asleep': ['.....', '.hbb.', 'hhbbt'],
        'awake': ['hh...', 'hEbb.', '.bbbt'],
        'puffed': ['hhbb.', 'hEbbb', 'bbbbt']}


def pigeon(im, x, y, k, light):
    """Asleep on the stone hat until the light is on it: one eye opens, it puffs itself up, and it sleeps again."""
    b = beat(k)
    rows = BIRD['puffed' if 25 <= b < 28 else 'awake' if 23 <= b < 30 else 'asleep']
    tint = {'h': ('#343C7C', '#46548C'), 'b': ('#464E90', '#6E80B4'), 't': ('#2C3270', '#38437A'), 'E': ('#46508C', '#FFB860')}
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in tint:
                put(im, x + i, y + j, mix(*tint[ch], light))


LANTERN = {0: ['...i...', '..iii..', '.iSSSi.', 'iSSSSSi', '.ioooi.', '.ohhho.', '.ohwho.', '.ohwho.', '..oho..', '..iii..',
               '...i...'],
           1: ['..i..', '.SSS.', 'iiiii', '.ohh.', '.hwh.', '.oho.', '..i..'],
           2: ['.S.', 'iii', 'oho', 'owo', '.i.'],
           3: ['i', 'w', 'h']}


def lamp(im, i, art, g):
    x, top, s = along(LAMPS[i])
    cx, hy = int(x), round(VY - HEAD[art] * s)
    rows = LANTERN[i]
    w = len(rows[0])
    y0 = hy - [7, 4, 3, 1][i]
    glow = g if i == 0 else 1.0
    for y in range(y0 + len(rows), round(top) + (1 if i == 0 else -1)):
        light = .10 + .75 * glow / (1 + ((y - hy) / (5 + 14 / (i + 1))) ** 2)
        put(im, cx, y, lit('iron', light * .75), 1 if i < 3 else .8)
        if i == 0:
            put(im, cx + 1, y, lit('iron', light * .35))
            if y in (round(top) - 6, round(top) - 5, round(top) - 1, round(top)):
                put(im, cx - 1, y, lit('iron', light * .7))
                put(im, cx + 2, y, lit('iron', light * .35))
    full = {'o': '#F08C38', 'h': '#FFC050', 'w': '#FFF4C0'}
    half = {'o': '#98402E', 'h': '#D0642E', 'w': '#F8A850'}
    ember = {'o': '#3A1C3C', 'h': '#5E2438', 'w': '#B83C30'}
    for j, r in enumerate(rows):
        for q, ch in enumerate(r):
            if ch in full:
                a, b = ember[ch], full[ch]
                put(im, cx - w // 2 + q, y0 + j, mix(a, mix(half[ch], b, max(0, glow * 2 - 1)), min(1, glow * 2)))
            elif ch == 'S':
                put(im, cx - w // 2 + q, y0 + j, lit('snow', .28 + .35 * glow))
            elif ch == 'i':
                put(im, cx - w // 2 + q, y0 + j, lit('iron', .10 + .25 * glow))


def halo(im, i, art, g):
    """The ball of amber that a lamp makes in the falling snow."""
    x, _, s = along(LAMPS[i])
    hy = VY - HEAD[art] * s
    R = [17, 9, 7, 5.5][i] * (1.12 if art else 1)
    for y in range(N):
        for xx in range(N):
            d = math.hypot(xx - int(x), y - hy) / R
            if d < 1:
                a = .62 * (1 - d) ** 1.5 * (g if i == 0 else 1) * still_fade(xx, y, art)
                put(im, xx, y, mix('#D86A50', '#FFC060', 1 - d), a)


def still_fade(x, y, art):
    """1, or on the face fading to 0 over four pixels towards the clock's still space."""
    if art:
        return 1.0
    side = max(0, 9 - x, x - 55 if x < 60 else (x - 55 + max(0, 63 - x)) / 2)
    return min(1.0, max(side / 4, (y - 27) / 4 if y > 27 else 0))


# ---- the lamplighter

BODY = {
    'stand': ['..KKK..', '..kkkk.', '..hff..', '..hff..', '..rrr..', '.rrccl.', '.ccccl.',
              '.ccccl.', '.ccccl.', '.ccccl.', '.ccccl.', '..b.b..', '..bbbb.'],
    'a': ['..KKK..', '..kkkk.', '..hff..', '..hff..', '..rrr..', 'rrcccl.', '.ccccl.',
          '.ccccl.', '.ccccl.', '.ccccl.', 'cccccl.', '.b..b..', 'bb..bb.'],
    'b': ['..KKK..', '..kkkk.', '..hff..', '..hff..', '..rrr..', '.rrccl.', 'r.cccl.',
          '.ccccl.', '.ccccl.', '.ccccl.', '.ccccl.', '..bb...', '..bbb..'],
}


def figure(im, art, k, g):
    u, pose, face = where(k)
    s = 5.75 + 1.9 * u
    X = 2.85 + 2.75 * u
    foot = VY + EYE * s
    x, y = round(VX + X * s), round(foot)
    rows = list(BODY.get(pose, BODY['stand']))
    for cut in (8, 7)[:(2 if u < .3 else 1 if u < .75 else 0)]:
        del rows[cut]
    light = lamplight(X, DEPTH / s, g, 2.9)
    x0, y0 = x - 3, y - len(rows)
    for i in range(-3, 4):                                 # his shadow on the snow
        put(im, x + i, y, lit('snow', .06 + .3 * light), .7)
    wood = lit('iron', .5 + .35 * light)
    shoulder = y0 + 5
    if pose != 'reach':
        for q in pk.line(x + 2 * face, shoulder + 3, x - 4 * face, shoulder + 3 - len(rows)):
            put(im, *q, wood)
    parts = {'K': ('coat', .34, .4), 'k': ('iron', .08, .3), 'c': ('coat', .06, .24), 'l': ('coat', .14, .6),
             'b': ('iron', .04, .2),
             'r': ('red', .42, .5), 'f': ('skin', .34, .66), 'h': ('iron', .08, .5)}
    for j, r in enumerate(rows):
        for i, ch in enumerate(r if face > 0 else r[::-1]):
            if ch in parts:
                m, a, w = parts[ch]
                put(im, x0 + i, y0 + j, lit(m, a + w * light))
    if pose == 'reach':
        lx, hy = int(along(1.0)[0]), round(VY - HEAD[art] * NEAR) + 5
        up = min(1.0, (beat(k) - beat(24) + 1) / 3)
        tip = (x + 4 + (lx - 1 - x - 4) * up, (shoulder - 12) + (hy - shoulder + 12) * up)
        for q in pk.line(x + 2, shoulder + 2, *tip):
            put(im, *q, wood)
        for i, j in ((1, 0), (2, 0), (2, -1), (3, -1)):
            put(im, x + i, shoulder + j + 1, lit('coat', .2 + .8 * light))
        put(im, x + 3, shoulder - 1, lit('skin', .4 + .6 * light))
        return
    put(im, x + 2 * face, shoulder + 3, lit('skin', .34 + .6 * light))
    if pose == 'salute':
        for i, j in ((2, 0), (3, 0), (4, -1), (4, -2)):
            put(im, x + i, shoulder + j, lit('coat', .12 + .4 * light))
        put(im, x + 3, shoulder - 3, lit('skin', .4 + .6 * light))
        put(im, x + 3, shoulder - 4, lit('skin', .4 + .6 * light))


# ---- snow

def flakes(depth):
    """Paths of flakes: (column, phase, sway, fall in px a loop). The same path repeats below itself, so the loop joins."""
    rnd = random.Random(34 + depth)
    period, count = ((24, 17), (40, 8))[depth]
    return [((i + .8 * rnd.random()) * N / count, rnd.random(), rnd.uniform(.8, 2.2), rnd.random(), period) for i in range(count)]


FLAKES = [flakes(0), flakes(1)]


def snow(im, k, depth, art, g):
    for x0, ph, sway, sp, period in FLAKES[depth]:
        y = (ph + k / FRAMES) * period - period
        while y < N + 2:
            x = x0 + sway * math.sin(2 * math.pi * (y / 40 + sp))
            rows = ['o'] if depth == 0 else ['oo', 'oo'] if int(x0) % 3 == 0 else ['o', 'o']
            for q, (_, a) in pk.part_cover(rows, {'o': '#FFFFFF'}, x % N, y).items():
                warm = 0.0
                for i in (0, 1, 2):
                    lx, _, s = along(LAMPS[i])
                    d = math.hypot(q[0] - lx, q[1] - VY + HEAD[art] * s) / (15 / (1 + .7 * i))
                    warm = max(warm, max(0, 1 - d) * (g if i == 0 else 1))
                c = mix('#8E98DC' if depth == 0 else '#C4CCF4', '#FFE6A8', min(1, warm * 1.8))
                put(im, *q, c, a * (.62 if depth == 0 else .9) * still_fade(*q, art))
            y += period


# ---- a frame

_STILL = {}


def frame(k, art):
    g = lamp_level(k)
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(pk.sky_at(SKY[art], 0, y))
    hill(im, art)
    castle(im, art, window_levels(k))
    river(im, art, beat(k))
    snow(im, k, 0, art, g)
    tower(im, art, g)
    deck(im, g)
    parapet(im, g)
    for i in (3, 2, 1, 0):
        if i < 2:
            x, top, s = along(FIGS[i])
            rows = (READER, CLOAK)[i]
            light = .10 + .74 * g if i == 0 else lamplight(SIDE - 1, DEPTH / s, g, 2.6)
            foot = round(top) - (2 if s > 5 else 1)
            y0 = foot - len(rows) - ((6, 3) if art else (1, 1))[i]
            x0 = round(x - len(rows[0]) / 2)
            statue(im, rows, x0, y0, light, foot, (4, 3)[i])
            if i == 0:
                pigeon(im, x0 + 3, y0 - 3, k, light)
        lamp(im, i, art, g)
        halo(im, i, art, g)
    figure(im, art, k, g)
    snow(im, k, 1, art, g)
    return im


def steady(film):
    """Hold the few pixels that a moving edge would turn there, back and there again inside half a second."""
    weights = np.array([.299, .587, .114])
    luma = film @ weights
    for y, x in zip(*np.nonzero(np.ptp(luma, axis=0) >= 9)):
        for _ in range(40):
            tones, fast = film[:, y, x] @ weights, None
            for step in (9, 11, 13):
                turns = []
                for k in range(3 * FRAMES):             # three laps, so that a turn across the loop's join counts right
                    d = tones[k % FRAMES] - tones[(k - 1) % FRAMES]
                    if abs(d) >= step and (not turns or (turns[-1][1] > 0) != (d > 0)):
                        turns.append((k, d))
                fast = fast or next(((a[0], b[0], c[0]) for a, b, c in zip(turns, turns[1:], turns[2:])
                                     if c[0] - a[0] < 3 and a[0] >= FRAMES), None)
            if not fast:
                break
            a, b, c = fast
            for k in range(b, c) if c - b < b - a else range(a, b):
                film[k % FRAMES, y, x] = film[(k - 1) % FRAMES, y, x]
    return film


def paint(v):
    raw = np.stack([np.clip(frame(k, v.art), 0, 255).round() for k in range(FRAMES)])
    film = steady(raw.copy())
    print('art' if v.art else 'face', 'held:', int(np.any(film != raw, axis=3).sum()), 'pixel frames')
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film], 'story')


if __name__ == '__main__':
    keep = {pk.sky_at(SKY[False], 0, y) for y in range(0, 34, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'dusk': SKY[False]}, keep=keep)
    pk.finish(problems, code)
