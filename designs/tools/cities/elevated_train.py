"""elevated-train: Elevated Train, Cities after Dark (a spare idea, undated). A deep street at blue hour under an elevated
railway, in a city of our own. Steel legs carry a riveted girder in a long bend from behind a flower shop to over our heads,
between old brick houses with bay windows. Two people stand under umbrellas on the wet street by a parked bicycle. Beyond
them a small cinema shows a round lamp and a picture of a boat. On the left a black cat sits on a sill, a paper cup stands on
the sill above, and a barber's pole turns slowly on the house's corner. There is no lettering, number or map anywhere.

The story, once a loop (48 frames at 200 ms): a silver train with one long band of honey-yellow windows is on the bend (0).
It sweeps round and away over us (1-19), a few soft sparks under its wheels (2-9). In its windows are a child with its nose to
the glass, a man asleep and a woman who reads. Bars of light fall between the sleepers and walk down the street and over the
umbrellas, the cup trembles, the flowers nod and the cat looks after the train. The florist comes out (9), takes a bucket in
(12-20), comes back with one flower, looks up at the tracks (21), walks over and gives it to the woman under the red umbrella
(27-32). The bucket goes out again, freshly filled (39-42). A second glow grows on the rails (28), the cup begins to tremble
(36), and the train comes round the bend (37) into the first frame.

How it is drawn: the railway is one curve in true perspective (Line). For each column of the panel it gives the train's
height, its rows and the metres run along the line, so the train is painted column by column: a pixel sees the same row of
every car go by, and only a gap, a head or the train's end can change it. People and the gap between the cars sit five
metres apart, three frames, so that no pixel goes light, dark and light again in half a second. The front's panes and lamps are
as light as the silver round them and differ in hue alone. The street knows for each pixel the nearest point of the line
(ground_map), and the bars lie square to the rails there. Figures change pose on a beat of three frames, the light on every
second frame. steady() holds the few pixels that still turn too fast.

The face keeps the sky between the houses still behind the clock: the train and its tracks stay under row 28 from x 10 to 54.
The art version lifts the line and lets the train grow until it fills the sky, with a young moon where the clock was."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cities_kit as ck  # noqa: E402
from cities_kit import C, N, mix, noise, rgb, hexc  # noqa: E402

SLUG = 'elevated-train'
FRAMES, SPEED = 48, 200
META = {"title": "Elevated Train", "category": "nature",
        "description": "A silver train with honey-yellow windows sweeps round the bend on its steel legs, over a wet "
                       "brick street where the flower shop is still open. #city #train #pixelart"}

ck.register_ramps({
    'et_brick': ck.make_ramp(['#1A0C1C', '#3C1A2C', '#74303C', '#B0554A', '#EC9C6C']),
    'et_far': ck.make_ramp(['#141638', '#2A2A58', '#4C3F70', '#7C5A80', '#B88A94']),
    'et_steel': ck.make_ramp(['#070C1A', '#102436', '#22505E', '#4E8C92', '#BCE4D4']),
    'et_silver': ck.make_ramp(['#1C2438', '#4A5874', '#8C9CB4', '#CCD8E4', '#FAFCFC']),
    'et_street': ck.make_ramp(['#0A0C1C', '#171B34', '#2C3454', '#56607E', '#98A0B4']),
    'et_trim': ck.make_ramp(['#231A2E', '#4C3A4C', '#8C7474', '#C8AC98', '#F4E0C0']),
})
tone = ck.ramp_colour


# ---- painting on arrays: a picture is 64 x 64 x 3 floats, a cut-out a dict {(x, y): colour}

def arr(c):
    return np.array(rgb(c), float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] += (arr(c) - im[y, x]) * a


def lay(im, px, dx=0, dy=0):
    for (x, y), c in px.items():
        put(im, x + dx, y + dy, c)


def box(px, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            px[(x, y)] = c(x, y) if callable(c) else c


def cut(rows, legend, x0=0, y0=0):
    return {(x0 + i, y0 + j): legend[ch] for j, row in enumerate(rows) for i, ch in enumerate(row) if ch in legend}


def ease(u):
    return ck.smoothstep(u)


# ---- the railway: (column, the train's height there in px), from behind the flower shop to over our heads

EYE = 0.47          # our eyes above the street, in train heights
SIZES = {False: [(8, 4.4), (20, 5.6), (30, 7.1), (40, 8.9), (50, 10.4), (54, 10.9), (60, 13.2), (66, 16.4), (76, 22)],
         True: [(0, 5.0), (10, 5.8), (20, 7.2), (30, 9.4), (40, 13.0), (50, 18.0), (56, 21.4), (62, 25.5), (76, 38)]}


class Line:
    """The railway in one version. In each column: T the train's height, rail and roof its rows, under the girder's lowest
    row, foot the street's row at its legs, and far, the metres run from the first column."""

    def __init__(self, art):
        self.eye = 47 if art else 50                # the horizon's row
        self.up = 0.94 if art else 1.0              # the rails above our eyes, in train heights
        xs, ts = zip(*SIZES[art])
        x = np.arange(0, 77)
        t = np.interp(x, xs, ts)
        for _ in range(5):
            t = np.convolve(np.pad(t, 2, mode='reflect', reflect_type='odd'), np.ones(5) / 5, mode='valid')
        self.T = t
        self.rail = np.round(self.eye - self.up * t).astype(int)
        self.roof = np.round(self.eye - (self.up + 1) * t).astype(int)
        self.under = np.round(self.eye - (self.up - 0.4) * t).astype(int)
        self.foot = np.round(self.eye + EYE * t).astype(int)
        depth, side = 150 / t, (x - 32) * 3.6 / t
        self.depth, self.side = depth, side
        self.far = np.concatenate([[0], np.cumsum(np.hypot(np.diff(depth), np.diff(side)))])


LINES = {art: Line(art) for art in (False, True)}



def even(k):
    return k - k % 2


# ---- the train: how far its nose has run (metres along the line), and what each column shows of it

PACE, CAR, CARS = 1.6, 13.7, 2
NOSE = {False: 40.0, True: 34.0}                    # where the nose is in frame 0
SILVER = {'roof': 5.6, 'lip': 8.4, 'top': 6.6, 'body': 7.4, 'shade': 5.0, 'skirt': 2.4}
PANE = ['#FFDC88', '#FFD070', '#FFC45C']            # the long band of windows, from its top down
PALE = '#FFE8AC'
GLASS = {tuple(arr(c)) for c in PANE}


def nose(k, art):
    """Metres run by the nose; from frame 24 on it is the train that comes."""
    return NOSE[art] + PACE * (k if k < 24 else k - FRAMES)


def column(L, x, run):
    """(car, metres behind that car's front) at column x, or None."""
    back = run - L.far[x]
    if 0 <= back < CAR * CARS:
        return int(back // CAR), back % CAR
    return None


def side(h):
    """The train's side in h rows, from the roof down, as letters."""
    if h < 5:
        return 'lwbk'[:h].rjust(h, 'l')
    n = {'r': max(1, round(.10 * h)), 'l': 1, 'w': max(2, round(.38 * h)), 'k': max(1, round(.12 * h))}
    rest = h - sum(n.values())
    n['t'] = 1 if rest > 2 else 0
    rest -= n['t']
    n['s'] = max(0, round(.35 * rest))
    n['b'] = rest - n['s']
    return ''.join(ch * n[ch] for ch in 'rltwbsk')


# seen through the glass on a paler patch: a child with its nose to it, a man asleep, a woman who reads. A head by its size
HEADS = {2: ["hh", "ss"], 3: ["hhh", "ses", "sss"], 4: ["hhhh", "hhsh", "sese", "ssss"],
         5: [".hhh.", "hhhhh", "hsssh", "sesEs", "ssnss"], 6: [".hhhh.", "hhhhhh", "hssssh", "sesEss", "ssnsss", ".ssss."]}
FOLK = {'child': {'h': '#9C5430', 's': '#FFD0A4', 'e': '#4A2830', 'E': '#4A2830', 'n': '#F08878', 'coat': '#E85468'},
        'sleeper': {'h': '#5C6488', 's': '#F4C09C', 'e': '#B87C64', 'E': '#B87C64', 'n': '#E0A07C', 'coat': '#3C78A8'},
        'reader': {'h': '#5C3458', 's': '#E0A884', 'e': '#4A2830', 'E': '#4A2830', 'n': '#C87C60', 'coat': '#34988C'}}
SEATS = [(0, 3.2, 'child'), (0, 8.4, 'sleeper'), (1, 5.2, 'reader')]


def train(im, L, k, art):
    run = nose(k, art)
    lead = None
    for x in range(N + 13):
        at = column(L, x, run)
        if at is None:
            continue
        lead = x
        car, back = at
        rows, top = side(L.rail[x] - L.roof[x]), L.roof[x]
        wide = 3.6 / L.T[x]                         # a pixel's width in metres, near enough
        gap = back < max(.28, .5 * wide) and car or back > CAR - max(.28, .5 * wide) and car < CARS - 1
        end = back < .75 or back > CAR - .75
        panes = [j for j, ch in enumerate(rows) if ch == 'w']
        for j, ch in enumerate(rows):
            if gap:
                c = '#2A3048' if j else None
            elif ch == 'w':
                c = tone('et_silver', 6.2) if end and len(panes) > 2 else PANE[min(2, int(3 * (j - panes[0]) / len(panes)))]
            elif ch == 'k':
                c = tone('et_silver', 1.0)
            else:
                c = tone('et_silver', {'r': 5.4, 'l': 8.2, 't': 6.4, 'b': 7.2, 's': 4.6}[ch])
            if c:
                put(im, x, top + j, c)
    if lead is None or lead > N + 8:
        return
    for car, seat, who in SEATS:
        spot = run - car * CAR - seat
        x = int(np.searchsorted(L.far, spot))
        if not 0 < x < N + 8 or spot < 0:
            continue
        rows, top = side(L.rail[x] - L.roof[x]), L.roof[x]
        panes = [j for j, ch in enumerate(rows) if ch == 'w']
        high = len(panes)
        if high < 3:
            continue
        size = min(6, max(2, high - 1 - (high > 4) - (high > 7)))
        head, ink = HEADS[size], FOLK[who]
        y0 = top + panes[0] + (high > 4)
        for q in range(max(0, x - size), min(N, x + size + 1)):
            if not column(L, q, run):
                continue
            for j, ch in enumerate(side(L.rail[q] - L.roof[q])):
                y = L.roof[q] + j
                if ch != 'w' or tuple(im[y, q]) not in GLASS:
                    continue
                put(im, q, y, PALE)
                u = q - x + size // 2
                lean = round(.5 * (L.T[min(N + 8, x + 4)] - L.T[x - 4]) / 8 * (1 + L.up) * (u - size / 2 + .5))
                v = y - y0 + lean
                if 0 <= u < size and 0 <= v < size and head[v][u] != '.':
                    put(im, q, y, ink[head[v][u]])
                elif -1 <= u <= size and v >= size:
                    put(im, q, y, ink['coat'])
    face(im, L, lead)


def face(im, L, lead):
    """The train's front, to the right of its leading edge: a rounded silver face, three panes, two round lamps. Panes and
    lamps are as light as the silver round them and differ in hue alone, so that nothing blinks as they go by."""
    top, low, T = L.roof[lead], L.rail[lead], L.T[lead]
    w, h = max(2, round(.6 * T)), low - top
    for i in range(w):
        x = lead + 1 + i
        for j in range(1 if h > 7 and i == w - 1 else 0, h):
            v = (j + .5) / h
            c = tone('et_silver', 5 if i == w - 1 and w > 3 else 6)
            if v > .9:
                c = tone('et_silver', 1.2)
            elif .18 < v < .54 and 0 < i < w - 1:
                c = '#F4B04C' if abs(i - (w - 1) / 2) < .13 * w else '#6CBEFF'
            elif abs(v - .72) < max(.07, .5 / h) and w > 3:
                c = '#FFD468' if i in (1, w - 2) else tone('et_silver', 7)
            put(im, x, top + j, c)


# ---- light: the train's own, falling between the sleepers on to the street as slow bars across it

def ground_map(L):
    """For each pixel of the street: (metres along the line of the nearest rail, how far it lies from it)."""
    d, l = np.zeros((N, N)), np.full((N, N), 99.0)
    on = np.arange(1, 60) * .2                      # past the last column the line runs on over our heads
    dz, ds = L.depth[-1] - L.depth[-4], L.side[-1] - L.side[-4]
    run = math.hypot(dz, ds)
    depth, beside = np.append(L.depth, L.depth[-1] + on * dz / run), np.append(L.side, L.side[-1] + on * ds / run)
    far = np.append(L.far, L.far[-1] + on)
    for y in range(L.eye + 2, N):
        size = (y - L.eye) / EYE
        for x in range(N):
            away = np.hypot(depth - 150 / size, beside - (x - 32) * 3.6 / size)
            j = int(np.argmin(away))
            d[y, x], l[y, x] = far[j], away[j]
    return d, l


GROUND = {art: ground_map(LINES[art]) for art in LINES}
BAR, CREEP = 3.4, 0.2


def over(L, d, k, art, soft=3.0):
    """How much of the train stands over the point d of the line, 0..1."""
    run = nose(k, art)
    a = np.clip((run - d) / soft + .5, 0, 1)
    b = np.clip((d - run + CAR * CARS) / soft + .5, 0, 1)
    return np.minimum(a, b)


def warmth(L, d, k, art):
    """The glow on the rails at the point d: it runs far ahead of the train and goes with its last car."""
    run = nose(k, art)
    ahead = np.clip(1 - (d - run) / 28, 0, 1) if d > run else 1.0
    return float(ahead ** 1.2 * np.clip((d - run + CAR * CARS) / 4 + .5, 0, 1))


# (the frame it is born on, its column from the wheel, how fast it goes across and down)
SPARKS = [(2, 0, -2.1, 0.0), (3, 3, .6, -.2), (4, -3, -1.6, -.2), (5, 2, -2.1, -.5), (6, -2, -.9, -.1)]
EMBER = ['#FFF0B0', '#FFC860', '#FF9848', '#D8603C']


def sparks(im, L, k, art):
    """One small fan from the wheels on the bend. Each spark is in another pixel in every frame."""
    x0 = 44 if art else 51
    for born, off, vx, vy in SPARKS:
        t = k - born
        if 0 <= t < 4:
            put(im, round(x0 + off + (vx - 1.2) * (t + 1)), round(L.rail[x0] + 1 + vy * t + .75 * t * t), EMBER[t])


def bars(k, art):
    d, l = GROUND[art]
    L = LINES[art]
    wave = .5 + .5 * np.cos(2 * np.pi * (d - CREEP * (k if k < 24 else k - FRAMES)) / BAR)
    crisp = np.clip((wave - .42) / .3, 0, 1)
    return over(L, d, k, art) * crisp * np.exp(-(l / 9) ** 2)


# ---- what stands still

SKY = ck.blue_hour_sky(47)
CORAL, CREAM, GOLD, MINT = '#F0645C', '#FFF0D0', '#FFC24A', '#6ED8B4'


def bricks(px, x0, y0, x1, y1, step, seed, ramp='et_brick'):
    """A brick wall: courses of two rows, some bricks lighter or darker than the rest."""
    for y in range(y0, y1 + 1):
        row = y // 2
        for x in range(x0, x1 + 1):
            brick = noise((x + 2 * (row % 2)) // 4, row, seed)
            px[(x, y)] = tone(ramp, step + (.9 if brick > .78 else -.9 if brick < .2 else 0) - (.5 if y % 2 else 0))


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(ck.paint_kit.stops_colour(SKY, y))


def moonlight(im):
    """The art version's sky: a young moon and a few stars where the clock would be."""
    for y in range(2, 27):
        for x in range(12, 42):
            put(im, x, y, '#7C94D0', .24 * max(0, 1 - math.hypot(x - 26, y - 13) / 13) ** 1.5)
    lay(im, cut(["...mm....", ".....MM..", "......MM.", "......MMm", "......MMm", "......MMm", "m....MMM.", ".mMMMMM..",
                 "...mmm..."], {'M': ck.MOON[0], 'm': ck.MOON[2]}, 21, 8))
    for x, y, a in ((14, 5, .5), (37, 6, .7), (44, 14, .45), (17, 23, .4), (40, 21, .35), (49, 4, .5)):
        put(im, x, y, '#E4ECFF', a)


def far_houses(im, L, art):
    rows = [(19, 26, 8, 3.4), (27, 32, 13, 2.9), (33, 40, 9, 3.6), (41, 47, 14, 3.0), (48, 56, 11, 3.5)]
    base = L.eye + 2
    for n, (x0, x1, up, step) in enumerate(rows):
        top = L.eye - up - (4 if art else 0)
        px = {}
        box(px, x0, top, x1, base, lambda x, y: tone('et_far', step - (1.0 if x == x1 else 0) + .03 * (y - top)))
        box(px, x0, top, x1, top, tone('et_far', step + 2))
        for x in range(x0 + 1, x1, 2):
            for y in range(top + 3, base - 4, 4):
                lit = noise(x, y, 5) > .5
                px[(x, y)] = px[(x, y + 1)] = '#E8A458' if lit else tone('et_far', step - 1.4)
        if n % 2:
            px[(x0 + 2, top - 1)] = px[(x0 + 2, top - 2)] = tone('et_far', step)
        box(px, x0 + 1, base - 2, x1 - 1, base - 1, '#F2B05C' if n % 2 else '#C87C58')
        lay(im, px)


def bay(px, x0, y0, x1, y1, lit=True, curtain='#E88A6C'):
    """A bay window: three panes, the outer two turned away, under a small roof and over a deep sill."""
    box(px, x0, y0, x1, y0, tone('et_trim', 6.5))
    box(px, x0 + 1, y0 - 1, x1 - 1, y0 - 1, tone('et_far', 3.6))
    box(px, x0, y1, x1, y1, tone('et_trim', 7.5))
    box(px, x0 + 1, y1 + 1, x1 - 1, y1 + 1, tone('et_brick', 2.0))
    for x in range(x0, x1 + 1):
        turned = x < x0 + 2 or x > x1 - 2
        for y in range(y0 + 1, y1):
            if x in (x0, x1) or x in (x0 + 2, x1 - 2):
                c = tone('et_trim', 4.4 if turned else 5.4)
            elif lit:
                c = '#FFC868' if not turned else '#E09A4C'
                if y < y0 + 3:
                    c = mix(c, curtain, .6)
            else:
                c = '#3A5484' if (x + y) % 7 < 2 else '#22345C'
            px[(x, y)] = c


def right_house(im, L, art):
    px, g = {}, 56 if art else 55
    bricks(px, 55, 4, 63, g, 3.8, 3)
    bricks(px, 53, 5, 54, g, 2.2, 4)
    box(px, 53, 3, 63, 3, tone('et_trim', 6.4))
    box(px, 54, 4, 63, 4, tone('et_trim', 3.6))
    box(px, 58, 0, 61, 2, lambda x, y: tone('et_brick', 4.4 if x < 60 else 3))
    bay(px, 56, 8, 63, 18)
    if art:
        for x in (56, 60):
            box(px, x, g - 18, x + 2, g - 14, lambda x, y: '#E8A050' if y > g - 17 else '#A86050')
    # the cinema: a canopy with a row of bulbs, warm doors, a picture of a little boat, and a round lamp at its corner
    box(px, 52, g - 11, 63, g - 10, '#9C3050')
    box(px, 52, g - 9, 63, g - 9, '#FFD888')
    box(px, 54, g - 8, 63, g, '#5C2438')
    box(px, 60, g - 7, 63, g, lambda x, y: '#FFC868' if y < g - 3 else '#F0A850')
    box(px, 55, g - 7, 58, g - 3, lambda x, y: '#3C88B8' if y > g - 5 else '#F4E4B4')
    px[(56, g - 5)] = px[(57, g - 5)] = px[(56, g - 6)] = CORAL
    px.update(cut([".LL.", "LllL", "LllL", ".LL."], {'L': '#FFD890', 'l': '#FFF8DC'}, 50, g - 8))
    lay(im, px)
    for y in range(g - 12, g):
        for x in range(45, 55):
            if (x, y) not in px:
                put(im, x, y, '#FFB860', .45 * max(0, 1 - math.hypot(x - 51.5, y - g + 6.5) / 6))


def haze(im, L, k, art):
    """Ahead of the train its light hangs over the rails too. The train itself covers the rest."""
    for x in range(N):
        if L.far[x] > nose(k, art) - 4:
            for up in (1, 2, 3):
                put(im, x, L.rail[x] - up, '#FFB868', (.62 - .16 * up) * warmth(L, L.far[x], k, art))


def steel(im, L, k, art):
    """The girder and its legs."""
    for x in range(N):
        a, b = L.rail[x], L.under[x]
        for y in range(a, b + 1):
            if y == a:
                c = tone('et_steel', 7.0)
            elif y == b:
                c = tone('et_steel', 5.2)
            else:                                  # single bars, all slanting one way
                c = tone('et_steel', 4.8 if b - a > 2 and (x + y) % (5 if b - a < 5 else 7) < (1 if b - a < 6 else 2) else 2.0)
            put(im, x, y, c)
        hot = warmth(L, L.far[x], k, art)
        put(im, x, L.rail[x], '#FFDC90', .9 * hot)
        put(im, x, b, '#E8A85C', .4 * hot)


def legs(im, L, art, back=False):
    for m in LEGS[art]:
        x = int(np.searchsorted(L.far, m))
        T = L.T[x]
        w = max(1, round((.12 if back else .22) * T))
        shift = -round(.5 * T) if back else 0
        top, foot = L.under[x] + 1, L.foot[x] - (round(.12 * T) if back else 0)
        arch = max(1, round(.34 * T))
        for y in range(top, foot + 1):
            d = y - top
            extra = round(arch * (1 - math.sqrt(max(0, 1 - (1 - d / arch) ** 2)))) if d < arch else 0
            if y == foot:
                extra = 1
            for i in range(-extra, w + extra):
                lit = i == -extra or i == 0
                c = tone('et_steel', (2.2 if back else 6.4 if lit else 3.4))
                if not back and w > 2 and i == w - 1:
                    c = tone('et_steel', 2)
                put(im, x + i + shift, y, c)


LEGS = {False: [19, 26, 33, 40], True: [18, 24, 30, 35.6]}


def street(im, L, art):
    for y in range(L.eye + 2, N):
        for x in range(N):
            grain = noise(x // 3, y, 9) - .5
            c = tone('et_street', 3.0 + .10 * (y - L.eye) + 1.0 * grain)
            sky_ = .28 * max(0, 1 - abs(x - 34) / 26)
            put(im, x, y, mix(c, '#5470B0', sky_))
    g = 56 if art else 55                           # (the house's own foot)
    for y in range(g + 1, N):                       # the cinema's light lies on the wet street
        for x in range(48, N):
            a = .62 * (1 - (y - g) / 11) * (1 if x > 57 else .55 if x > 51 else .25) * (.7 + .5 * noise(x, 1, 2))
            put(im, x, y, '#F0A050', max(0, a))


def left_house(px, art):
    bricks(px, 0, 0, 9, 37, 4.2, 7)
    bricks(px, 10, 0, 10, 37, 2.0, 8)
    bay(px, 1, 4, 8, 14, lit=False)
    bay(px, 1, 21, 8, 32)


def shop(px, art):
    g = 59
    green = lambda s: tone('leaf', s)               # noqa: E731
    box(px, 0, 37, 19, g, lambda x, y: green(3.6))
    box(px, 20, 38, 21, g, lambda x, y: green(1.6))
    box(px, 0, 35, 21, 35, tone('et_trim', 8))
    box(px, 0, 36, 20, 36, tone('et_trim', 4.6))
    px.update(cut(["PP.PP", "PPYPP", ".PPP.", "..G.."], {'P': '#FF8CA8', 'Y': GOLD, 'G': MINT}, 6, 37))
    for x in range(0, 21):
        stripe = (x // 3) % 2
        for y in range(41, 45):
            px[(x, y)] = mix(CORAL if stripe else CREAM, '#3A1C3C', .0 if y == 41 else .12 if y < 44 else .3)
        if x % 3 == 1:
            px[(x, 45)] = mix(CORAL if stripe else CREAM, '#3A1C3C', .4)
    box(px, 0, 46, 11, 56, lambda x, y: '#FFD27C' if y < 50 else '#FFBE5C')
    px.update(cut([".aa...ccg..", "aabag.cdccc", "gabaa.gccdc", "agaag.dgcg.", ".gggddbdgg.", ".vvgdbddwww"],
                  {'a': '#FF90A8', 'b': '#E8486C', 'c': '#FFF4E0', 'd': '#F0704C', 'g': '#5C8C48', 'v': '#5C88A8',
                   'w': '#B06C9C', 't': '#A85C3C'}, 0, 48))
    box(px, 12, 45, 12, g, green(6))
    box(px, 13, 46, 17, g, lambda x, y: '#FFDC90' if y < 51 else '#FFC468')
    box(px, 18, 45, 19, g, green(5))


BLOOMS = [['#FF7C9C', '#FFB0C0', '#E8486C'], ['#FFD84C', '#FFF0A0', '#F0A030'], ['#F4F0FF', '#C8A8F0', '#9C78E0']]


def bucket(px, x, y, kind, nod=0):
    """Flowers in a zinc bucket, its foot on row y."""
    a, b, c = BLOOMS[kind]
    px.update(cut([".a.b.", "abaca", "cacab", ".gGg."], {'a': a, 'b': b, 'c': c, 'g': '#3C8A4C', 'G': '#62B45C'}, x + nod, y - 6))
    px.update(cut(["zZZq", "zZZq", ".zq."], {'z': '#A8BCD0', 'Z': '#DCE8F0', 'q': '#62768C'}, x, y - 2))


def pavement(im, art):
    for y in range(60, N):
        for x in range(0, 24 - 2 * (y - 60)):
            put(im, x, y, tone('et_trim', 4.2 - .5 * (y == 63) + .5 * noise(x // 4, y // 2, 4)))
        put(im, 24 - 2 * (y - 60), y, tone('et_trim', 6))
    for x in range(0, 22):
        for y in range(60, 63):
            put(im, x, y, '#FFB454', .5 * (1 - (y - 60) / 4) * (1 if 12 < x < 18 else .6))


# ---- the people: every figure keeps a pose for a beat of three frames

UMBRELLA = ["......n......", "...ooOOOuu...", ".oooOOOOOuuu.", "ooooOOOOOuuuu", "ooooOOOOOuuuu", "n..nn.n.nn..n"]
SKIN = {'e': '#38203C', 'l': '#2C3058', 'b': '#15152C', 'p': '#A8B0C8', 'm': '#D8685C'}
ANNA = {**SKIN, 'e': '#54304C', 'h': '#6C3038', 's': '#FFD0A8', 'r': '#F49C88', 'c': '#48BCAC', 'C': '#2C8C90'}
BEN = {**SKIN, 'h': '#2C2240', 's': '#D4946C', 'r': '#C47858', 'c': '#8C74D0', 'C': '#6450A4'}
BODY = [".hhhhh.", ".hhhhh.", ".hssss.", ".seses.", ".rsmsr.", ".ccccC.", "cccccCC", "cccccCC", "sccccCs",
        ".ccccC.", "..l.l..", "..b.b.."]


def walker(px, x, foot, look, shade, glance=0, hand=1, lift=None):
    """Someone under an umbrella: x the left of the figure, foot the row they stand on, hand the side that holds it; lift: the row the free hand is raised to, beside the shoulder."""
    stem = x + (6 if hand > 0 else 0)
    box(px, stem, foot - 13, stem, foot - 4, look['p'])
    px.update(cut(UMBRELLA, dict(zip('oOun', shade)), x - 3, foot - 17))
    body = cut(BODY, look, x, foot - 11)
    if lift is not None:                            # the arm that hung at the side: its sleeve goes up from the shoulder to the hand
        del body[(x, foot - 4)], body[(x, foot - 3)]
        body.update({(x - 1, lift + 1): look['c'], (x - 1, lift): look['s']})
    px.update(body)
    if glance:                                      # to the florist (-1), or up after the train (1)
        px.update(cut([".esess." if glance < 0 else ".ssese."], look, x, foot - 8))
    px[(stem, foot - 5)] = look['s']


ROSA = {**SKIN, 'h': '#E08838', 'H': '#F8B458', 's': '#FFD8B4', 'r': '#F8A08C', 'w': '#FFF4E4', 'g': '#4CB070', 'G': '#34885C'}
HEAD = ["...HH..", "..hhhH.", ".hhhhhh", ".hsssss", ".hsesse".replace('sse', 'ses'), ".rssss."]
HEAD_UP = ["...HH..", "..hhhs.", ".hhhses", ".hhsses", ".hhssss", "..rss.."]
TRUNK = {'stand': ["..wwww.", ".wwggw.", ".wwggw.", ".sgggs.", "..gggG.", "..gggG.", "..l..l.", "..b..b."],
         'reach': ["..wwww.", "wwwggw.", "swwggw.", "..gggs.", "..gggG.", "..gggG.", "..l..l.", "..b..b."],
         'carry': ["..wwww.", ".wwggw.", ".wwwwws", "..gggG.", "..gggG.", "..gggG.", "..l..l.", "..b..b."],
         'give': ["..wwww.", ".wwgwwwws", ".wwggw.", ".sgggG.", "..gggG.", "..gggG.", "..l..l.", "..b..b."],
         'walk': ["..wwww.", ".wwgwww", ".wwggws", ".sgggG.", "..gggG.", "..gggG.", ".ll.l..", ".b...b."]}
TULIP = {(0, 0): '#FF5C88', (1, 0): '#FF9CB4', (0, 1): '#FF5C88', (1, 1): '#FF5C88', (0, 2): '#6CD070', (0, 3): '#6CD070'}

# the beat each thing happens on: (pose, its column, looks up, what it holds, whether only the doorway shows it)
STORY = {3: ('stand', 14, 0, None, 1), 4: ('reach', 12, 0, None, 0), 5: ('carry', 13, 0, 'bucket', 0), 6: None,
         7: ('walk', 13, 1, 'flower', 0), 8: ('walk', 15, 0, 'flower', 0), 9: ('give', 16, 0, 'flower', 0),
         10: ('give', 15, 0, None, 0), 11: ('stand', 15, 0, None, 0), 12: ('stand', 14, 0, None, 1),
         13: ('carry', 13, 0, 'bucket', 0), 14: ('reach', 12, 0, None, 0), 15: ('stand', 14, 0, None, 1)}
BUCKET_OUT = [b <= 4 or b >= 14 for b in range(16)]


def florist(px, beat):
    at = STORY.get(beat)
    if not at:
        return
    pose, x, up, held, inside = at
    own = cut((HEAD_UP if up else HEAD) + TRUNK[pose], ROSA, x, 47)
    if held == 'bucket':
        bucket(own, x + 3, 57, 1)
    if inside:
        own = {p: c for p, c in own.items() if 13 <= p[0] <= 17}
    px.update(own)
    if held == 'flower':
        hand = {'walk': (6, 8), 'give': (8, 6)}[pose]
        px.update({(x + hand[0] + i, 45 + hand[1] + j): c for (i, j), c in TULIP.items()})
        px[{'walk': (x + 6, 55), 'give': (x + 8, 54)}[pose]] = ROSA['s']      # the fingers round the stem


def cat(px, k):
    """It sits on the lower sill and turns its head after the train."""
    ink = {'k': '#2C1C38', 'K': '#54345C', 'y': '#B8F080', 'n': '#F09C8C'}
    away = 2 <= k // 3 <= 5
    head = [".k..k", ".kkkk", ".kykk" if not away else ".kkky", ".kkkk"]
    px.update(cut(head, ink, 2 + away, 25))
    px.update(cut([".kkk.", "kkkKk", "kkkKk"], ink, 2, 29))
    for y in range(32, 36):
        px[(2 if y < 35 else 1 + 2 * (k // 6 % 4 == 1), y)] = ink['k']


def barber_pole(px, k):
    """The barber upstairs has a pole on the house's corner. It turns a step every four frames, once in five seconds."""
    for y in (27, 34):
        box(px, 10, y, 12, y, '#C8CCD8')
    for y in range(28, 34):
        for x in range(10, 13):
            px[(x, y)] = ['#E04C58', '#E04C58', '#F8F0E8', '#4878D0', '#4878D0', '#F8F0E8'][(x + y + k // 4) % 6]
    px[(11, 26)] = px[(11, 35)] = '#8C94A8'


def cup(px, beat):
    """A paper cup on the upper sill: it trembles while the rails hum."""
    d = beat % 2 if beat >= 12 or beat < 4 else 0
    px.update(cut(["LLLL", ".wwq", ".cCD", ".cCD", ".wwq"], {'L': '#F4E8D8', 'w': '#FFFCF0', 'q': '#C8C0CC', 'c': '#F0806C', 'C': '#E06858',
                                                                'D': '#B04C50'}, 2 + d, 9))


def bicycle(px, x, y):
    px.update(cut([
        "...kkk....hh..",
        "....m.....m...",
        "....mmmmmmm...",
        ".ggg.m...mggg.",
        "g...gm..mg.m.g",
        "g.mmmmmm.g.m.g",
        "g...g....g...g",
        ".ggg......ggg."], {'k': '#E8B078', 'h': '#E8D8C0', 'm': '#54D8BC', 'g': '#B8C4E0'}, x, y - 7))


_STILL = {}


def still(art):
    L = LINES[art]
    im = np.zeros((N, N, 3))
    sky(im, art)
    far_houses(im, L, art)
    street(im, L, art)
    right_house(im, L, art)
    if art:
        moonlight(im)
    legs(im, L, art, back=True)
    return im


def frame(k, art):
    if art not in _STILL:
        _STILL[art] = still(art)
    L, im = LINES[art], _STILL[art].copy()
    light = bars(even(k), art)
    im += (arr('#FFD070') - im) * (.74 * light)[..., None]
    haze(im, L, k, art)
    train(im, L, k, art)
    steel(im, L, k, art)
    sparks(im, L, k, art)
    legs(im, L, art)
    pavement(im, art)
    px, beat = {}, k // 3
    left_house(px, art)
    cup(px, beat)
    cat(px, k)
    barber_pole(px, k)
    shop(px, art)
    for i in (0, 2, 1):
        if i != 1 or BUCKET_OUT[beat]:
            bucket(px, (0, 8, 4)[i], 60, i, NOD[beat] if i != 2 else NOD[beat - 1])
    florist(px, beat)
    lay(im, px)
    px = {}
    walker(px, 37, 62, BEN, ('#F0B848', '#FFE080', '#D09038', '#8C5834'), GLANCE[beat] if beat != 8 else 0)
    rose = {10: 52, 11: 51, 12: 52, 13: 52}.get(beat)
    if rose:
        px.update({(24 + i, rose + j): c for (i, j), c in TULIP.items()})
    walker(px, 25, 61, ANNA, ('#FF8C7C', '#FFB49C', '#E05C64', '#8C3450'), GLANCE[beat], lift=rose and rose + 3)
    bicycle(px, 49, 63)
    lay(im, px)
    for (x, y) in px:
        if 0 <= x < N and y < N:
            im[y, x] = np.minimum(255, im[y, x] * (1 + .07 * light[max(y, 60), x]) + light[max(y, 60), x] * np.array([16, 10, 0]))
    return im


GLANCE = [0, 0, 1, 1, 1, 1, 0, 0, -1, -1, -1, -1, 0, 0, 0, 0]
NOD = [0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0]


def steady(film):
    """Hold the few pixels that a moving edge would turn there, back and there again inside half a second."""
    luma = film @ np.array([.299, .587, .114])
    for y, x in zip(*np.nonzero(np.ptp(luma, axis=0) >= 9)):
        for _ in range(40):
            tone_, fast = film[:, y, x] @ np.array([.299, .587, .114]), None
            for step in (9, 11, 13):
                turns = []
                for k in range(3 * FRAMES):             # three laps, so that a turn across the loop's join counts right
                    d = tone_[k % FRAMES] - tone_[(k - 1) % FRAMES]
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
    film = steady(np.stack([np.clip(frame(k, v.art), 0, 255).round() for k in range(FRAMES)]))
    frames = [[[hexc(c) for c in row] for row in im] for im in film]
    moving = [dict() for _ in frames]
    for y in range(N):
        for x in range(N):
            cs = [f[y][x] for f in frames]
            v.back.put(x, y, C(cs[0]))
            if len(set(cs)) > 1:
                for k, c in enumerate(cs):
                    moving[k][(x, y)] = c
    v.anim('story', moving, role='light', lit=False)


if __name__ == '__main__':
    _, problems, code = ck.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED)
    ck.finish(problems, code)
