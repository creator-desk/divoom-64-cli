"""wheatfield-cypresses: Wheat Field with Cypresses, the fifth picture of Artists III: Summer Light.

After Vincent van Gogh, Wheat Field with Cypresses (1889), drawn by us from the painting's
composition: never copied, traced or sampled.

The picture. A field of ripe wheat fills the lower third, yellow and ochre in short leaning strokes
that the wind has tossed, with a few red poppies at the front. On the right a tall cypress rises
like a dark green flame from behind the field almost to the top, a smaller one at its side. Across
the middle runs a band of olive-green bushes and trees, and behind them low blue-violet hills.
Above, a bright turquoise sky is full of white and pale lilac clouds in thick round coils. Every
form is painted in thick strokes of two or three close tones that follow it: the wheat in short
leaning dabs, the cypress in climbing curls, the clouds in coils, the sky in rolling lanes.

Face and art. The art version has the whole composition in its true place. On the face the land
sits a little lower, the tall cypress rises in the right-hand columns and the small one stands
beside it, and the sky behind the clock is a calm pale band of the same strokes, held still; the
coils that turn lie below row 28 and in the left-hand columns, faded into the still band over 5 px.

The loop, 48 frames at 200 ms, on the shared three-frame beat. Frame 0 is the painting as it is
known. Then a gust comes from the left: a wave runs across the wheat, its strokes leaning over,
catching the light and springing back, and the poppies nod as it passes them; the bushes lean;
the cypresses sway to the right with light curls licking up them; and the clouds' coils turn once.
The wind eases and everything is where the loop began.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painters_kit as pk  # noqa: E402
from painters_kit import N, noise, pt, mix, near_calm, ease, swell  # noqa: E402

SLUG = 'wheatfield-cypresses'
FRAMES, SPEED = 48, 200
MOMENTS = (0, 12, 16, 20, 24, 28, 33, 40)     # frame 0, the gust coming, crossing, settling
META = {"title": "Wheat Field with Cypresses", "category": "creative",
        "description": "After Vincent van Gogh, Wheat Field with Cypresses (1889). A gust runs across the wheat in a "
                       "wave, the cypress sways like a flame, and the clouds' coils turn. #vangogh #art #pixelart"}

pk.register_ramps({
    'pt_wf_sky': pk.make_ramp(['#2A7896', '#3E98B4', '#66B6C6', '#96D0D2', '#C6E6E0', '#F2F8EE']),
    'pt_wf_cloud': pk.make_ramp(['#6C6C9C', '#9894C0', '#C0BCD8', '#E2E2EC', '#FFFFF4']),
    'pt_wf_hill': pk.make_ramp(['#262654', '#423E7C', '#625EA0', '#8C88BE', '#BEB8DA']),
    'pt_wf_bush': pk.make_ramp(['#141E10', '#2A3A1A', '#4A5C26', '#748434', '#A4AA4C']),
    'pt_wf_wheat': pk.make_ramp(['#5A3410', '#985E12', '#CC9420', '#E8BC34', '#F6DC66', '#FFF4B0']),
    'pt_wf_cypress': pk.make_ramp(['#080E16', '#0E1C24', '#173026', '#26442A', '#3E5E32', '#6A7E42']),
})
SKY, CLOUD, HILL, BUSH = 'pt_wf_sky', 'pt_wf_cloud', 'pt_wf_hill', 'pt_wf_bush'
WHEAT, CYPRESS = 'pt_wf_wheat', 'pt_wf_cypress'
POPPY = ('#E03424', '#A81C1C', '#F8745C')          # body, shade, lit edge


def q(t, per=2):
    """A step rounded to 1/per, so that close tones do not make a palette of their own."""
    return round(t * per) / per


# ---- time: everything moves on the shared three-frame beat, two frames that may change and one that holds

def beat(k):
    """Frame k's time on the beat, 0 to 46.5."""
    return 1.5 * (k // 3 * 2 + min(k % 3, 1))


def gust(t):
    """How strong the wind is, 0 to 1: still at the start and the end of the loop."""
    return swell(t, 8, 18, 24, 38)


def wave_x(t):
    """Where the crest of the wind is: from off the left edge at t 8 to off the right at t 36."""
    return -30 + (t - 8) * 4.4


def wave(x, t, half=25.0):
    """How much of the wave is on column x at time t: a cosine hump about 50 px long."""
    d = (x - wave_x(t)) / half
    return 0.5 + 0.5 * math.cos(math.pi * d) if abs(d) < 1 else 0.0


def turn(t):
    """How far the coils and the cypress's curls have travelled, in periods: once in the gust."""
    return ease((t - 9) / 28)


# ---- where things are: (face, art)

class Place:
    def __init__(self, art):
        self.art = art
        if art:
            self.hill = lambda x: 31.5 - 4.5 * math.exp(-((x - 13) / 11) ** 2) - 2.6 * math.exp(-((x - 33) / 7) ** 2) \
                - 1.2 * math.exp(-((x - 58) / 6) ** 2) + 0.5 * math.sin(x / 3.1)
            self.bush = lambda x: 36.0 - 3.0 * math.exp(-((x - 9) / 6) ** 2) - 2.0 * math.exp(-((x - 24) / 4) ** 2) \
                + 0.8 * math.sin(x / 2.3)
            self.wheat = lambda x: 42.5 + 1.6 * math.sin(x / 9 + 0.6) + 0.04 * x
            self.trees = [(2, 48.0, 5.4, 1, 46), (17, 38.6, 3.6, 2, 46)]
            # clouds: soft masses (x, y, half width, half height, how dense) and the coils inside them
            self.masses = [(18, 15, 13, 7.5, 1.0), (33, 11, 9, 6.5, 1.0), (29, 20, 10, 4.2, 0.95), (7, 22, 8, 4, 0.9),
                           (4, 5, 7, 3.4, 0.9), (60, 12, 7, 5.5, 1.0), (56, 25, 9, 2.6, 0.8), (22, 28, 13, 2.2, 0.7),
                           (40, 21, 6, 3, 0.8)]
            self.coils = [(17, 15, 6.4, 1.4, 0.72, 150), (33, 11, 4.8, 1.25, 0.8, 330), (8, 22, 3.0, 1.0, 0.75, 200),
                          (4, 5, 2.6, 1.0, 0.75, 20), (60, 12, 4.0, 1.2, 0.8, 200), (29, 21, 2.8, 1.0, 0.7, 10)]
            self.poppies = [(4, 58), (9, 61), (14, 56), (19, 60), (27, 62), (7, 53), (33, 59)]
            self.sky_top, self.sky_low = 3.6, 7.4
        else:
            self.hill = lambda x: 37.0 - 2.6 * math.exp(-((x - 12) / 10) ** 2) - 1.6 * math.exp(-((x - 32) / 7) ** 2) \
                + 0.5 * math.sin(x / 3.1)
            self.bush = lambda x: 40.5 - 2.0 * math.exp(-((x - 8) / 6) ** 2) - 1.4 * math.exp(-((x - 24) / 4) ** 2) \
                + 0.7 * math.sin(x / 2.3)
            self.wheat = lambda x: 45.5 + 1.2 * math.sin(x / 9 + 0.6) + 0.03 * x
            self.trees = [(2, 58.6, 4.8, 1, 49), (25, 51.0, 2.9, 2, 49)]
            self.masses = [(4, 13, 6.5, 6.5, 1.0), (20, 31, 12, 4.0, 1.0), (40, 30.5, 10, 3.8, 0.95), (3, 31, 6, 3, 0.85),
                           (2, 2, 7, 2.6, 0.85)]
            # the last two are no clouds: pale strokes that curl in the still sky behind the clock
            self.coils = [(4, 13, 3.6, 1.2, 0.85, 150), (20, 31, 3.4, 1.15, 0.72, 330), (40, 30.5, 3.0, 1.05, 0.72, 150),
                          (22, 13, 7.5, 1.3, 0.6, 150), (44, 14, 6.0, 1.2, 0.65, 330)]
            self.poppies = [(4, 59), (9, 62), (15, 58), (21, 61), (29, 62), (35, 60)]
            self.sky_top, self.sky_low = 6.0, 7.6
        self.spirals = [pk.spiral(cx, cy, r, 0.8, start, turns, squash) for cx, cy, r, turns, squash, start in self.coils]


PLACES = {art: Place(art) for art in (False, True)}


def flow_field(pl):
    """The sky's direction at every pixel: along the nearest coil within reach, else a gentle roll."""
    field = np.zeros((N, N))
    pts = [np.array(s, float) for s in pl.spirals]
    for y in range(N):
        for x in range(N):
            best, ang = 1e9, 0.0
            for p in pts:
                d = np.hypot(p[:, 0] - x, p[:, 1] - y)
                i = int(np.argmin(d))
                if d[i] < best:
                    a, b = p[max(0, i - 1)], p[min(len(p) - 1, i + 1)]
                    best, ang = d[i], math.atan2(b[1] - a[1], b[0] - a[0])
            g = -0.12 + 0.4 * math.sin(x / 8 + y / 6)
            w = max(0.0, min(1.0, (best - 2) / 6))
            field[y, x] = math.atan2((1 - w) * math.sin(ang) + w * math.sin(g), (1 - w) * math.cos(ang) + w * math.cos(g))
    return field


def mass(pl, x, y):
    """How much cloud is at (x, y), 0 to 1."""
    best = 0.0
    for bx, by, hw, hh, dense in pl.masses:
        r = ((x - bx) / hw) ** 2 + ((y - by) / hh) ** 2
        best = max(best, dense * max(0.0, min(1.0, 1.6 * (1.15 - r))))
    return best


def build_sky(pl):
    """Everything still about the sky: each pixel's stroke grain, cloud amount and coil lane."""
    field = flow_field(pl)
    area = [(x, y) for y in range(N) for x in range(N)]
    cut = pk.strokes(pk.lanes(area, lambda x, y: field[min(N - 1, max(0, round(y))), min(N - 1, max(0, round(x)))]),
                     (3, 6), 11)
    near = [pk.along(s, 1.3) for s in pl.spirals]
    out = {}
    for p in area:
        grain = noise(cut[p], 0, 7)
        coil = None
        for c, m in enumerate(near):
            if p in m and (coil is None or abs(m[p][0]) < abs(coil[1])):
                coil = (c, *m[p])
        out[p] = (grain, mass(pl, *p), mass(pl, p[0], p[1] - 2.2), coil)
    return out


def sky(pl, t):
    f = {}
    phase = turn(t)
    for (x, y), (grain, c, above, coil) in SKIES[pl.art].items():
        quiet = not pl.art and near_calm(x, y)
        base = pl.sky_top + (pl.sky_low - pl.sky_top) * min(1.0, y / 34)
        if not pl.art and y < 4:
            base -= 0.5 * (4 - y)       # above the clock the face's sky deepens, as the painting's does
        tone = base + (0.9 if quiet else 2.4) * (grain - 0.5)
        cloud = c + 0.45 * (grain - 0.5)
        if 0.2 < cloud <= 0.42 and grain > 0.45 and not quiet:
            tone += 0.9          # pale strokes that curl round a cloud
        if coil and quiet and abs(coil[1]) < 0.7:
            tone += 1.1
        colour = pt(SKY, q(tone))
        if cloud > 0.42:
            # white and pale lilac strokes; the lower side, where less cloud lies below, lilac
            ct = 8.7 + 2.4 * (grain - 0.5) + (0.5 if above > c else 0)
            if cloud < 0.56:
                ct = 9.0 + grain
            if above - c > 0.16 and not quiet:
                ct = 4.2 + 1.2 * grain
            colour = pt(CLOUD, q(ct))
            if coil:
                i, off, s = coil
                d = pk.dash(s, 0, 1, 7, 0.6, 0, -phase, 1.2)
                line = (4.0 if abs(off) < 0.6 else 6.4) + 2.2 * (1 - d)
                if quiet:       # beside the clock the coils are drawn faintly, so that the text reads
                    line = (7.0 if abs(off) < 0.6 else 8.0) + 1.0 * (1 - d)
                colour = pt(CLOUD, q(min(ct, line)))
        f[(x, y)] = colour
    return f


# ---- the hills, the bushes and the trees

def build_hills(pl):
    area = [(x, y) for x in range(N) for y in range(N) if pl.hill(x) <= y <= pl.bush(x) + 3]
    cut = pk.strokes(pk.lanes(area, lambda x, y: 0.25 + 0.3 * math.sin(x / 6)), (3, 6), 3)
    out = {}
    for x, y in area:
        g = noise(cut[(x, y)], 1, 5)
        top = pl.hill(x)
        tone = 3.0 + 2.4 * g - 0.12 * (y - top)
        if y < top + 1.2:
            tone = 7.6 + g
        out[(x, y)] = pt(HILL, q(tone))
    return out


def build_bushes(pl):
    """The olive-green band: round bushes and small trees in curling strokes, darker below."""
    area = [(x, y) for x in range(N) for y in range(N) if pl.bush(x) <= y <= pl.wheat(x) + 3]
    cut = pk.strokes(pk.lanes(area, lambda x, y: 0.9 * math.sin(x / 2.6 + y / 2.0)), (2, 4), 8)
    out = {}
    for x, y in area:
        g = noise(cut[(x, y)], 2, 6)
        top = pl.bush(x)
        tone = 4.6 + 2.6 * g - 0.45 * (y - top)
        if noise(x // 3, y // 2, 14) > 0.78:
            tone -= 1.6          # the shade between bushes
        out[(x, y)] = pt(BUSH, q(max(0.8, tone)))
        if g > 0.82 and y < top + 3:
            out[(x, y)] = mix(pt(BUSH, 7.6), '#C8C070', 0.3)
    return out


def flame(top, mid, wide, seed, foot):
    """One cypress as rows {y: (left, right)} in fractional columns: a tall flame, widest low down,
    its tip bent, its edges waving out and in like tongues of fire."""
    rows = {}
    for y in range(top, foot + 1):
        u = (y - top) / (foot - top)
        cx = mid + 1.1 * math.sin(2.6 * u + seed) * (1 - u) ** 1.5
        half = 0.3 + wide * math.sin(math.pi * min(1.0, 0.6 * u)) ** 0.9
        reach = min(1.0, 4 * u) * (0.55 + 0.35 * u)
        left = half + reach * math.sin(y * 0.62 + seed)
        right = half + reach * math.sin(y * 0.62 + seed + 2.4)
        rows[y] = (cx - left, cx + right)
    return rows


def build_trees(pl):
    """Each cypress, still: {(x, y): (tone, lane place)}, its curls climbing and leaning in turn."""
    out = []
    for top, mid, wide, seed, foot in pl.trees:
        rows = flame(top, mid, wide, seed, foot)
        area = [(x, y) for x in range(N) for y in range(foot, top - 1, -1)
                if rows[y][0] - 0.5 <= x <= rows[y][1] + 0.5]
        lane_map = pk.lanes(area, lambda x, y: -math.pi / 2 + 0.85 * math.sin(y / 2.6 + (x - mid) * 0.8 + seed))
        cut = pk.strokes(lane_map, (4, 7), seed)
        tree = {}
        for x, y in area:
            g = noise(cut[(x, y)], 1, seed)
            tone = (0.6, 1.3, 2.0, 2.7, 3.4, 4.3, 5.4)[int(7 * g)]
            left, right = rows[y]
            if x < left + 1.5:
                tone += 1.0          # the sunny side
            if x > right - 1.0:
                tone = min(tone, 1.6)
            tree[(x, y)] = (tone, lane_map[(x, y)][1], (x - left) / max(1.0, right - left))
        out.append((top, foot, mid, rows, tree))
    return out


def trees(pl, t):
    """The cypresses in the wind: each row leans to the right, more near the tip, the tall one
    by two pixels; curls of light green climb them as the gust goes by."""
    f = {}
    phase = turn(t)
    for top, foot, mid, rows, tree in TREES[pl.art]:
        lean = 0.045 * (foot - top) * wave(mid, t, 30)
        for (x, y), cell in tree.items():
            if mid < 45 and pl.art or mid < 54 and not pl.art:
                cell = (cell[0] + 0.7,) + cell[1:]      # the small one stands in front, a little lighter
            u = (foot - y) / (foot - top)
            f[(x + round(lean * u ** 1.6), y)] = shade(cell, phase)
    return f


def shade(cell, phase):
    if cell is None:
        return None
    tone, place, across = cell
    d = pk.dash(place, 0, 1, 7, 0.35, 0, -phase, 1.0)
    return pt(CYPRESS, q(tone + 1.3 * d * (1 - across) + 0.4 * d))


# ---- the wheat

def build_wheat(pl):
    area = [(x, y) for x in range(N) for y in range(N) if y >= pl.wheat(x) - 1.5]
    cut = pk.strokes(pk.lanes(area, lambda x, y: -math.pi / 2 + 0.62 + 0.45 * math.sin(x / 4.2 + y / 2.7)), (2, 4), 5)
    out = {}
    for x, y in area:
        top = pl.wheat(x)
        if y < top:
            # the ears along the top edge stand up in short spikes
            if noise(x, 3, 21) < 0.45 or y < top - 1.2:
                continue
        g = noise(cut[(x, y)], 3, 9)
        depth = (y - top) / (N - top)
        tone = (3.2, 4.6, 5.6, 6.4, 7.4, 8.6)[min(5, int(6 * g ** 0.9))] - 0.6 * depth
        # broad furrows where the wind has laid the wheat, light on their crests, ochre between
        tone += 0.8 * math.sin(x / 4.0 - y / 1.9 + 1.8 * math.sin(x / 10.0 + y / 6.0))
        if y < top + 1.5:
            tone += 1.2
        out[(x, y)] = (tone, g)
    return out


def wheat(pl, t):
    """The wheat at time t: under the wave its strokes lean to the right and catch the light, then
    lean back a little as it leaves them, and stand again."""
    base = WHEATS[pl.art]
    f = {}
    for y in range(N):
        for x in range(N):
            top = pl.wheat(x)
            depth = max(0.0, min(1.0, (y - top) / (N - top)))
            xs = x - 0.3 * (y - top)
            w = wave(xs, t)
            shift = (1.7 - 0.6 * depth) * w - 0.6 * wave(xs + 26, t, 14)
            s = round(shift)
            src = (min(N - 1, max(0, x - s)), y)       # at the panel's sides the wheat runs on
            if src not in base:
                continue
            tone, g = base[src]
            tone += 1.5 * w
            f[(x, y)] = pt(WHEAT, q(tone))
    for i, (px, py) in enumerate(pl.poppies):
        nod = round(1.2 * wave(px - 0.3 * (py - 44), t))
        big = i % 3 != 2
        cells = [(0, 0, 0), (1, 0, 0), (0, 1, 1), (1, 1, 1)] if big else [(0, 0, 0), (0, 1, 1)]
        for dx, dy, low in cells:
            f[(px + dx + nod * (1 - dy), py + dy)] = POPPY[low]
        f[(px + nod, py)] = POPPY[2] if big else POPPY[0]
        f[(px, py + 2)] = pt(BUSH, 3.4)          # its stalk
    return f


def bushes(pl, t):
    """The bushes lean as the wave passes: every other row by a pixel."""
    base = BUSHES[pl.art]
    f = {}
    for (x, y), c in base.items():
        s = round(0.9 * wave(x, t)) if y % 2 == 0 else 0
        f[(x, y)] = base.get((x - s, y), c)
    return f


PLACES = {art: Place(art) for art in (False, True)}
SKIES = {art: build_sky(p) for art, p in PLACES.items()}
HILLS = {art: build_hills(p) for art, p in PLACES.items()}
BUSHES = {art: build_bushes(p) for art, p in PLACES.items()}
TREES = {art: build_trees(p) for art, p in PLACES.items()}
WHEATS = {art: build_wheat(p) for art, p in PLACES.items()}


def picture(k, art):
    pl = PLACES[art]
    t = beat(k)
    f = sky(pl, t)
    pk.lay(f, HILLS[art])
    pk.lay(f, trees(pl, t), bushes(pl, t), wheat(pl, t))
    return f


STILL = picture(0, False)


def calm_share(x, y):
    """On the face, how much of a pixel may move: none beside the clock, all 5 px away from it. On
    the right only the cypress moves, which keeps its own edge, so there it is all or nothing."""
    if not near_calm(x, y):
        if x > 54:
            return 1.0
        dx = max(0, 10 - x)
        dy = max(0, y - 27)
        return ease(max(dx, dy) / 5)
    return 0.0


def frame(k, art):
    """Frame k. On the face the band beside the clock keeps frame 0's strokes, and what moves near
    it moves less, over 5 px."""
    f = picture(k, art)
    if not art:
        for p in f:
            s = calm_share(*p)
            if s < 1:
                f[p] = mix(STILL[p], f[p], round(s * 8) / 8)
    return f


if __name__ == '__main__':
    problems, code = pk.build(SLUG, frame, META, ground='light', n=FRAMES, speed_ms=SPEED)
    for version in ('face', 'art'):
        pk.key_frames(SLUG, MOMENTS, version)
        pk.every_frame(SLUG, version)
    pk.panel_view(SLUG, MOMENTS)
    pk.finish(problems, code)
