"""monet-water-lilies: Water Lilies, the eighth picture of Artists III: Summer Light.

After Claude Monet, Water Lilies (1906), drawn by us from the painting's composition: never copied,
traced or sampled.

The picture. A pond seen at a slant from above, filling the panel: no horizon, no bank, no bridge. The
sky lies in the water: soft blue and lilac, with warm cream cloud light down the middle. At the sides
the willows' reflections hang into it, upright and blue-green. All of it is laid on in broken level
touches. Islands of lily pads float over it, thin and close together far up, wider and looser near the
bottom, with open water winding between them. A pad has a lit far edge, a cool near side and, here and
there, a notch. A few pink and white blooms sit on them.

Face and art. The art version is closer, with a group of three blooms as its focus. On the face the
pads and blooms lie below row 28 and at the sides, and the reflected sky behind the clock is deeper.

The loop, 48 frames at 200 ms. A dragonfly skims in from the right, hovers over the open water, dips
and touches it once, and leaves to the left. From the touch a ring spreads; as it passes, the
reflections and the nearest pads rock by a pixel, and then the water settles. Cloud light drifts slowly
over the still touches all the time. Frame 0 is the hover.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painters_kit as pk  # noqa: E402
from painters_kit import N, noise, pt, mix, near_calm  # noqa: E402

SLUG = 'monet-water-lilies'
FRAMES, SPEED = 48, 200
MOMENTS = (0, 6, 9, 13, 18, 24, 36, 44)
META = {"title": "Water Lilies", "category": "creative",
        "description": "After Claude Monet, Water Lilies (1906). A dragonfly skims in over a pond full of sky and touches "
                       "the water once, and the lilies rock on its ring. #monet #art #pixelart"}

pk.register_ramps({
    'pt_nymph_sky': pk.make_ramp(['#2C4478', '#4468A0', '#6C8EC4', '#98A8DA', '#C4B8DC', '#F0D4C8', '#FFF0D0']),
    'pt_nymph_tree': pk.make_ramp(['#163C50', '#1E5460', '#34746C', '#5C9884', '#94BCA0']),
    'pt_nymph_pad': pk.make_ramp(['#2C5078', '#2E6C78', '#3E8868', '#74A860', '#B4CC70', '#F0ECA8']),
})
SKY, TREE, PAD = 'pt_nymph_sky', 'pt_nymph_tree', 'pt_nymph_pad'

# The story, counted from the dragonfly's coming; the loop is turned so that frame 0 is the hover.
START, COME, TOUCH, LEAVE = 14, 8, 22, 26


def story(k):
    return (k + START) % FRAMES


class Place:
    """Pads: middle, half width, half height, tone, notch (degrees, 0 right, 90 down, or None)."""

    def __init__(self, art):
        self.art = art
        if art:
            self.pads = [
                (10, 2, 4, .4, 5, None), (19, 3, 2.5, .4, 6, None), (13, 4, 6, .4, 6, None), (3, 5, 3, .4, 4, None), (9, 6, 3, .4, 5, None),
                (48, 6, 3, .4, 5, None), (57, 7, 6, .4, 6, None), (46, 8, 5, .4, 5, None), (53, 9, 4, .6, 6, None),
                (62, 10, 3, .4, 4, None), (42, 10, 2, .4, 5, None),
                (3, 15, 5, .9, 5, None), (12, 16, 5, 1, 6, 20), (6, 18.5, 6, 1, 4, None), (18, 19, 5, 1, 5, None),
                (51, 16, 5, .9, 5, None), (60, 17, 6, 1, 6, None), (62, 22, 6, 1.4, 5, 150),
                (15, 35, 7, 1.9, 5, None), (28, 36.5, 6.5, 1.8, 6, None), (6, 39.5, 7, 2, 4, None),
                (20, 42, 9, 2.4, 6, None), (35, 43.5, 7, 2.1, 5, 35),
                (60, 43, 7, 2, 5, 150),
                (47, 56, 8.5, 2.3, 6, 145), (61, 59.5, 8, 2.4, 4, None), (36, 62, 7, 1.9, 5, 30),
                (5, 56, 8, 2.3, 6, 35), (15, 60.5, 7, 2, 5, 150)]
            self.blooms = [('large', 'p', 22, 42), ('mid', 'w', 33, 43), ('bud', 'p', 11, 40),
                           ('small', 'w', 59, 22), ('small', 'p', 55, 56), ('tiny', 'p', 14, 5), ('tiny', 'w', 51, 9)]
            # the trees' reflections: middle, half width, how far down they reach, how dense
            self.trees = [(3, 9, 64, 1), (15, 5, 36, .9), (25, 3, 22, .6), (62, 8, 58, 1), (52, 5, 40, .9), (47, 3, 27, .8), (42, 2.5, 13, .7)]
            self.touch, self.bend = (45, 37), 0.4
        else:
            self.pads = [
                (3, 14, 3, .4, 4, None), (0, 15, 3, .4, 5, None), (62, 8, 2.5, .4, 4, None), (59, 9, 2, .4, 5, None),
                (4, 22, 4, .4, 5, None), (1, 23, 4, .6, 4, None), (8, 24, 2, .4, 5, None),
                (62, 19, 3, .4, 5, None), (59, 20, 3, .6, 5, None),
                (11, 29, 5, .4, 5, None), (19, 30, 4, .4, 6, None), (4, 31, 5, .4, 4, None), (14, 32, 5, .6, 5, None),
                (51, 29, 4, .4, 5, None), (59, 30, 5, .6, 6, None), (62, 32, 3, .4, 4, None),
                (4, 39, 6, 1, 5, None), (30, 36, 4, .5, 5, None), (36, 37.5, 4, .6, 4, None),
                (60, 43, 7, 1.5, 5, 150),
                (13, 47, 7, 1.8, 5, None), (25, 48.5, 6.5, 1.7, 6, None), (5, 51, 7, 1.9, 4, None), (18, 52.5, 8, 2.2, 6, None),
                (33, 53, 5, 1.4, 6, 35),
                (53, 56, 7.5, 2, 6, 145), (63, 59, 7, 2.2, 4, None), (43, 61, 7, 1.9, 5, 30),
                (6, 61, 8, 1.9, 5, 35)]
            self.blooms = [('mid', 'p', 18, 52), ('small', 'w', 28, 49), ('small', 'w', 59, 43),
                           ('small', 'p', 55, 57), ('tiny', 'p', 15, 31)]
            self.trees = [(2, 10, 62, 1), (14, 5, 44, .9), (62, 9, 60, 1), (50, 6, 49, .9), (24, 3, 36, .45)]
            self.touch, self.bend = (45, 44), 2.4
        self.pads.sort(key=lambda p: p[1])


# ---- what the touch does to the water

def reach(pl, x, y):
    """How far the ring has to go to a pixel: the pond is seen at a slant, so rows count for more."""
    return math.hypot(x - pl.touch[0], (y - pl.touch[1]) * 2.4)


def rock(pl, x, y, k, far=30):
    """-1, 0 or 1: how a pixel of the pond sits while the ring passes; each state holds three frames."""
    d = reach(pl, x, y)
    if d > far or (not pl.art and y < 30):
        return 0
    at = (story(k) - TOUCH - round(d / 1.5) + 1) // 3
    return {0: -1, 2: 1}.get(at, 0)


def ring(pl, x, y, k):
    """The ring's light on the water: positive on a crest, negative in the trough behind it."""
    age = story(k) - TOUCH
    if age < 0 or age > 24 or (not pl.art and y < 30):
        return 0.0
    d, r = reach(pl, x, y), 1.5 + 1.5 * age
    fade = (1 - age / 25) ** 0.8
    crest = math.exp(-((d - r) / 1.5) ** 2) + 0.7 * math.exp(-((d - r + 9) / 1.6) ** 2) * (r > 9)
    trough = math.exp(-((d - r + 4.5) / 1.8) ** 2)
    return fade * (1.25 * crest - 0.4 * trough * min(1, age / 4))


# ---- the water

def cloud(x, y):
    """A soft, broad pattern of cloud, 0 to 1."""
    return 0.5 + 0.28 * math.sin(x / 7.0 + y / 9.0 + 0.8) + 0.22 * math.sin(x / 11.0 - y / 5.0 + 2.1)


def drifting(x, y, k):
    """The cloud drifting to the right for ever: two copies, each fading out before it starts again."""
    out = 0.0
    for half in (0.0, 0.5):
        u = (k / FRAMES + half) % 1.0
        out += math.sin(math.pi * u) ** 2 * cloud(x - 16 * (u - 0.5) + 23 * half, y)
    return out


def shade(pl, x, y):
    """How much of the trees' reflection hangs at a place: upright tongues, each with its own depth."""
    return max(pk.ease((1.45 - abs(x - cx) / half) / 0.9) * pk.ease((deep - y) / 16) * most for cx, half, deep, most in pl.trees)


CUT = pk.touches([(x, y) for y in range(N) for x in range(-2, N + 2)], (3, 9), 7)
MIDDLE = {}
for (_x, _y), _i in CUT.items():
    MIDDLE.setdefault(_i, []).append(_x)
MIDDLE = {i: sum(v) / len(v) for i, v in MIDDLE.items()}


def water(pl, k):
    f = {}
    for y in range(N):
        lift = 1.0 if pl.art else pk.ease((y - 24) / 15)
        nudge = 2.4 * (noise(y, 4, 7) - 0.5)
        for x in range(N):
            off = rock(pl, x, y, k)
            i = CUT.get((x + off, y), CUT[(x, y)])
            grain, kind, mx = noise(i, 1, 7), noise(i, 2, 7), MIDDLE[i]
            # the trees: each row is nudged sideways, so that an upright edge is broken into level touches
            s = shade(pl, 0.45 * x + 0.55 * mx + nudge + off, y)
            s = pk.ease((s + 0.5 * (grain - 0.5) - 0.2) / 0.5) * (0.5 if kind > 0.84 else 1.0)
            c = drifting(mx, y, k)
            wind = 34 + 9 * math.sin(y / 10.0 + pl.bend)
            centre = 1 - abs(mx - wind) / 30
            t = 1.2 + 4.6 * c + 3.2 * centre + 1.8 * (grain - 0.5) + (1.6 if kind > 0.86 else -1.8 if kind < 0.14 else 0)
            hang = noise((x + off + int(nudge)) // 2, y // 9, 9)
            tt = 2.2 + 2.0 * hang + 3.0 * (grain - 0.5) + 1.6 * c
            if not pl.art:
                t = (0.1 + 0.11 * t) * (1 - lift) + t * lift
                tt *= 0.45 + 0.55 * lift
            wet = ring(pl, x, y, k)
            a = pt(SKY, round(4 * (t + 3.4 * wet)) / 4)
            b = pt(TREE, round(4 * (tt + 4.5 * wet)) / 4)
            f[(x, y)] = mix(a, b, round(6 * s * (0.9 if pl.art else 0.6 + 0.3 * lift)) / 6)
    return f


# ---- the pads

def pad_pixels(pad, n, dy):
    """{(x, y): tone or None for the shade it throws on the water below its near edge}."""
    cx, cy, rx, ry, tone, notch = pad
    cy += dy
    inside = set()
    for y in range(math.floor(cy - ry), math.ceil(cy + ry) + 1):
        for x in range(math.floor(cx - rx), math.ceil(cx + rx) + 1):
            u, v = (x - cx) / (rx + 0.3), (y - cy) / (ry + 0.35)
            if u * u + v * v > 1:
                continue
            if notch is not None and math.hypot(u, v) > 0.22:
                a = math.degrees(math.atan2(v, u))
                if abs((a - notch + 180) % 360 - 180) < 21:
                    continue
            inside.add((x, y))
    out = {}
    for x, y in inside:
        u, v = (x - cx) / (rx + 0.3), (y - cy) / (ry + 0.35)
        dab = noise(n, (x - math.floor(cx)) // 3 + 9 * (y - math.floor(cy)), 13)
        t = tone + 0.6 - 1.3 * u - 0.5 * v + (2.2 if ry < 1 else 1.3) * (dab - 0.5)
        if ry >= 1:
            if (x, y - 1) not in inside and u < 0.6:
                t += 2.2                                   # the far edge, lit
            elif (x, y + 1) not in inside and u > -0.6 or (x + 1, y) not in inside:
                t -= 2.6                                   # the near side, cool
        else:
            t += 1.2 if u < 0.1 else -1.4
        out[(x, y)] = round(2 * max(0.4, min(9.6, t))) / 2
    for x, y in inside:
        if (x, y + 1) not in inside and abs(x - cx) < rx - 0.5:
            out.setdefault((x + (1 if ry >= 1.5 else 0), y + 1), None)
    return out


BLOOMS = {
    'large': ['......a......',
              '..a..aba..a..',
              '..ab.aba.ba..',
              'a.abababababa',
              'abbabyyybabba',
              '.abcbyoybcba.',
              '..cbcbbbcbc..',
              '....ccccc....'],
    'mid': ['....a....',
            '.a.aba.a.',
            '.abababa.',
            'abbyyybba',
            '.cbbobbc.',
            '...ccc...'],
    'small': ['..a..',
              'ababa',
              'abybb',
              '.bcc.'],
    'bud': ['.a.', 'aba', 'abc', '.c.'],
    'tiny': ['ab', 'bc'],
}
PETALS = {'p': {'a': '#FFE4E4', 'b': '#F698B4', 'c': '#C85888', 'y': '#FFD860', 'o': '#F09038'},
          'w': {'a': '#FFFFF4', 'b': '#EAE0F0', 'c': '#A890C4', 'y': '#FFD860', 'o': '#F0A040'}}


def pads_and_blooms(f, pl, k):
    cover, move = set(), {}
    for n, pad in enumerate(pl.pads):
        dy = rock(pl, pad[0], pad[1], k, 26)
        move[n] = dy
        for q, t in pad_pixels(pad, n, dy).items():
            if q not in f:
                continue
            if t is None:
                if q not in cover:
                    f[q] = mix(f[q], '#1C3C64', 0.5)
            else:
                f[q] = pt(PAD, t)
                cover.add(q)
    for size, kind, x, y in pl.blooms:
        rows, legend = BLOOMS[size], PETALS[kind]
        n = min(range(len(pl.pads)), key=lambda i: math.hypot(pl.pads[i][0] - x, 2 * (pl.pads[i][1] - y)))
        y += move[n]
        wide = len(rows[0])
        # its reflection: short level dabs in the water in front, never on a pad
        for j in range(1, 2 + len(rows)) if wide > 2 else (2,):
            half = (wide / 2 - 0.5) * (1 - j / (len(rows) + 3))
            for i in range(-wide, wide + 1):
                q = (x + i + (1 if j % 2 else -1) * (wide > 4), y + j + (1 if wide > 4 else 0))
                if abs(i) <= half and q in f and q not in cover and noise(j, i // 2, 17) > 0.3:
                    f[q] = mix(f[q], legend['b'], 0.55 - 0.05 * j)
        pk.lay(f, pk.sprite(rows, legend, x - wide // 2, y - len(rows) + 1))


# ---- the dragonfly, flying to the left with its tail trailing up behind it

# h head, t thorax, b body, d tail's dark joints; w a wing, v its thinner far part
FLY = ['.....ww........',
       '.....vw.......b',
       'ww...vww.....b.',
       'vwww..ww...bd..',
       '..vwww.w..b....',
       '.....vwwbb.....',
       '......ttd......',
       '.....tttww.....',
       '...htt..vwwww..',
       '..hh...w..vvww.',
       '..hh...ww......',
       '.......vww.....',
       '........vw.....']
WING = {'w': 0.85, 'v': 0.6}
BODY = {'h': '#123C90', 't': '#1C6CD8', 'b': '#2C8CF0', 'd': '#164CA8'}
HEAD = (2, 9)


# Its way in, up to COME, and its way out, from LEAVE: steps from the hover, long enough that no pixel
# goes from wing to body to wing in three frames, which calm() would hold back and so cut it in two.
WAY_IN = [(26, -5), (14, -3), (2, -1)]
WAY_OUT = {True: [(-12, -1), (-26, -2), (-42, -3)], False: [(-16, 0), (-34, 0)]}


def dragonfly_at(pl, k):
    """Where its head is in frame k, and how high it flies over the water; None when it is away."""
    s, (tx, ty) = story(k), pl.touch
    x, y = tx - 4, ty - 6
    out = WAY_OUT[pl.art]
    if COME - len(WAY_IN) <= s < COME:
        dx, dy = WAY_IN[s - COME]
        return x + dx, y + dy, 7
    if COME <= s < LEAVE:
        if TOUCH - 1 <= s < TOUCH + 2:
            return x, y + 3, 3
        return x, y + (1 if 12 <= s < 17 else 0), 7
    if LEAVE <= s < LEAVE + len(out):
        dx, dy = out[s - LEAVE]
        return x + dx, y + dy, 8
    return None


def dragonfly(f, pl, k):
    at = dragonfly_at(pl, k)
    if not at:
        return
    x, y, up = at
    for i in range(8):                                  # its shade on the water
        q = (x + 1 + i, y + up)
        if q in f and i != 5:
            f[q] = mix(f[q], '#1C3C64', 0.4)
    for (px, py), ch in pk.sprite(FLY, {c: c for c in 'htbdwv'}, x - HEAD[0], y - HEAD[1]).items():
        if (px, py) in f:
            f[(px, py)] = BODY.get(ch) or mix(f[(px, py)], '#FAFFFF', WING[ch])


# ---- the picture

PLACES = {art: Place(art) for art in (False, True)}


def picture(k, art):
    pl = PLACES[art]
    f = water(pl, k)
    pads_and_blooms(f, pl, k)
    dragonfly(f, pl, k)
    return f


def soonest(light):
    """The fewest frames between two peaks of a pixel's lightness, and those two frames."""
    low, n = int(np.argmin(light)), len(light)           # _peaks() counts from the darkest frame
    peaks = [low + p for p in pk._peaks(light, 7.0)]
    pairs = [(b - a, a % n, b % n) for a, b in zip(peaks, peaks[1:] + [p + n for p in peaks[:1]])]
    return min(pairs, default=(n, 0, 0))


def steady(frames):
    """Where a pixel would peak twice in under three frames, as where a wing and then the ring cross
    it, one frame near the peaks takes the colour of the frame beside it: whichever changes least."""
    L = pk.lightness([np.array([[pk.rgb(f[(x, y)]) for x in range(N)] for y in range(N)]) for f in frames])
    n = len(frames)
    for y in range(N):
        for x in range(N):
            for _ in range(4):
                light = L[:, y, x]
                gap, a, b = soonest(light)
                if gap >= 3:
                    break
                best = None
                for k in sorted({(a + i) % n for i in range(-1, 4)}):
                    for other in ((k - 1) % n, (k + 1) % n):
                        trial = light.copy()
                        trial[k] = light[other]
                        score = (-min(3, soonest(trial)[0]), abs(light[k] - light[other]), k, other)
                        if light[k] != light[other] and (best is None or score < best):
                            best = score
                k, other = best[2:]
                frames[k][(x, y)], L[k, y, x] = frames[other][(x, y)], light[other]
    return frames


def paint(art):
    """Every frame of a version. On the face nothing beside the clock moves: there frame 0 holds."""
    frames = [picture(k, art) for k in range(FRAMES)]
    if not art:
        for f in frames[1:]:
            f.update({q: c for q, c in frames[0].items() if near_calm(*q)})
    return steady(frames)


PAINTED = {}


def frame(k, art):
    if art not in PAINTED:
        PAINTED[art] = paint(art)
    return dict(PAINTED[art][k])


if __name__ == '__main__':
    problems, code = pk.build(SLUG, frame, META, ground='dark', n=FRAMES, speed_ms=SPEED,
                              keep=tuple(BODY.values()) + tuple(PETALS['p'].values()))
    for version in ('face', 'art'):
        pk.key_frames(SLUG, MOMENTS, version)
        pk.every_frame(SLUG, version)
    pk.panel_view(SLUG, MOMENTS)
    pk.finish(problems, code)
