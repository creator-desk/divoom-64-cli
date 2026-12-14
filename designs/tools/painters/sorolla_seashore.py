"""sorolla-seashore: Strolling along the Seashore, in Artists III: Summer Light.

After Joaquín Sorolla, Strolling along the Seashore (1909), drawn by us from the painting's
composition: never copied, traced or sampled.

The picture. We stand low on a bright beach. Two women in long white summer dresses walk side by
side along the sand towards us and a little to the left. The one at the right, a step ahead, holds
a pale cream parasol over her shoulder, glowing with the sun behind it, and the white veil on her
hat streams out behind her in the sea breeze. The other, at the left, a step behind, wears a pale
straw hat. Their dresses are dazzling white, warm cream where the sun strikes and lilac and blue in
the shade, and their faces are a few warm strokes under the brims. Their long violet-blue shadows
lie across the golden sand towards the left. Behind them the sea fills the picture: a deep
blue-green far band, then turquoise, glittering with broken white light, with thin lines of foam
at the shore, and a bright hazy sky at a high horizon. Everything is broad, fast strokes: long
horizontal ones on the water, slanting ones on the sand, upright ones down the skirts.

Face and art. The art version has the composition in its true place, the women tall against the
sea. On the face they stand lower, and the sea's deep far band fills the middle behind the clock,
its strokes still and close in tone; the glints there keep to the side columns.

The loop, 48 frames at 200 ms, on the shared three-frame beat. Frame 0 is the painting: the veil
streaming, the two mid-stride. All the time they walk on the spot with a slow, light step, their
hems swinging and a toe showing by turns, and glints of light swell and fade on the water one by
one. Once a loop a gust comes off the sea: the veil lifts higher and ripples, the woman behind
puts a hand to her hat, the parasol tips, and two small waves break in thin white lines along the
shore. Then the gust passes, the hand comes down, and the veil settles back where it began.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painters_kit as pk  # noqa: E402
from painters_kit import N, noise, pt, mix, near_calm, ease  # noqa: E402

SLUG = 'sorolla-seashore'
FRAMES, SPEED = 48, 200
MOMENTS = (0, 12, 18, 21, 24, 27, 31, 38)      # frame 0, the walk, the gust rising, at its height, settling
META = {"title": "Strolling along the Seashore", "category": "creative",
        "description": "After Joaquín Sorolla, Strolling along the Seashore (1909). Two women in white walk along a "
                       "sunlit beach; a sea breeze lifts the veil, the parasol tips, and light glitters on the water. "
                       "#sorolla #art #pixelart"}

pk.register_ramps({
    'pt_sorolla_sea': pk.make_ramp(['#0C2440', '#124A66', '#18707E', '#2C9A9C', '#6CC8BC', '#C4EEE0', '#FFFFF4']),
    'pt_sorolla_sand': pk.make_ramp(['#4C3456', '#80606E', '#BC906E', '#E2B67E', '#F4D69E', '#FFF2D4']),
    'pt_sorolla_white': pk.make_ramp(['#3E3678', '#6C64AC', '#9C98D0', '#CACCEA', '#F2EEF0', '#FFFBEA']),
    'pt_sorolla_sky': pk.make_ramp(['#9CC4DC', '#C4DCE6', '#E6EEE6', '#FAF4E2']),
})
SEA, SAND, WHITE, SKY = 'pt_sorolla_sea', 'pt_sorolla_sand', 'pt_sorolla_white', 'pt_sorolla_sky'
SHADE = '#6E68BC'                       # the violet-blue of shadows on the sand
SKIN, SKIN_LIT, SKIN_LOW = '#E0A07C', '#F4C49A', '#A8645A'
HAIR = '#4A2C26'
STRAW, STRAW_LIT, STRAW_LOW = '#E2C488', '#F8E4B0', '#A8886C'
SHAFT = '#8C6C5C'


def step(k):
    """The shared three-frame beat: two frames that may change, then one that holds. 0..31."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = step(FRAMES - 1) + 1


def bump(u, at, rise, fall):
    """0 to 1 and back on the loop: rises over `rise` before `at`, falls over `fall` after."""
    d = (u - at + 0.5) % 1.0 - 0.5
    if d < 0:
        return ease(1 + d / rise)
    return 1 - ease(d / fall)


# ---- where things are: (face, art)

class Place:
    def __init__(self, art):
        self.art = art
        if art:
            self.horizon, self.shore = 6, 41
            # (x of the middle, top of the hat, height to the hem)
            self.a = (41, 13, 43)
            self.b = (18, 15, 39)
            self.parasol = (31, 9, 9.5, 7.8)
            self.glints = [(44, 9, 3), (55, 13, 4), (34, 8, 2), (60, 20, 3), (8, 11, 3), (28, 23, 3),
                           (50, 27, 4), (3, 30, 3), (58, 33, 4), (14, 36, 3), (42, 37, 3), (61, 26, 2)]
            self.sparks = [(46, 15, 2), (57, 18, 3), (31, 12, 2), (62, 29, 2), (6, 21, 2), (53, 36, 2)]
        else:
            self.horizon, self.shore = 3, 47
            self.a = (42, 27, 33)
            self.b = (21, 29, 30)
            self.parasol = (33, 29.5, 6.6, 5.0)
            self.glints = [(58, 9, 3), (2, 14, 3), (59, 20, 3), (4, 24, 2), (14, 30, 3), (33, 29, 3),
                           (60, 31, 3), (5, 35, 3), (47, 40, 3), (17, 42, 3), (31, 39, 2), (62, 44, 2)]
            self.sparks = [(56, 15, 2), (1, 19, 2), (28, 34, 2), (6, 41, 2), (60, 38, 2)]


# ---- the sea, the sky and the sand: still strokes

def sea_step(pl, y):
    if pl.art:
        return 1.9 + 5.0 * ((y - pl.horizon) / (pl.shore - pl.horizon)) ** 1.25
    if y <= 26:
        return 1.5 + 0.7 * (y - pl.horizon) / (26 - pl.horizon)
    return 2.4 + 4.6 * ((y - 26) / (pl.shore - 26)) ** 1.1


def still(pl):
    f = {}
    sea = [(x, y) for y in range(pl.horizon, pl.shore + 1) for x in range(N)]
    cut = pk.touches(sea, (3, 8), 3 if pl.art else 5)
    for y in range(pl.horizon):
        for x in range(N):
            t = 0.3 + 2.6 * (y / max(1, pl.horizon - 1)) + 0.5 * (noise(x // 5, y, 2) - 0.5)
            f[(x, y)] = pt(SKY, round(t * 4) / 4 * 10 / 3)
    for q in sea:
        x, y = q
        n = noise(cut[q], 0, 7)
        quiet = not pl.art and y <= 27
        t = sea_step(pl, y) + (n - 0.5) * (0.5 if quiet else 1.3)
        c = pt(SEA, round(t * 4) / 4)
        hue = noise(cut[q], 1, 7)
        if hue > 0.7:
            c = mix(c, '#2E8C78' if y > pl.horizon + 6 else '#24507C', 0.25)
        elif hue < 0.2:
            c = mix(c, '#3A64A8', 0.2)
        if y == pl.horizon:
            c = mix(c, '#5C8CA0', 0.3)
        # the shallows: sand shows through the water near the shore
        near = (y - (pl.shore - 5)) / 5
        if near > 0:
            c = mix(c, pt(SAND, 7.5), 0.35 * near)
        f[q] = c
    # still broken white light on the water, more of it towards the sun at the right
    for i in range(46 if pl.art else 30):
        x = int(N * noise(i, 3, 11) ** 0.6)
        y = pl.horizon + 2 + int((pl.shore - pl.horizon - 6) * noise(i, 4, 11) ** 0.8)
        if not pl.art and near_calm(x, y):
            continue
        w = 2 + int(3 * noise(i, 5, 11))
        for j in range(w):
            if (x + j, y) in f:
                f[(x + j, y)] = mix(f[(x + j, y)], pt(SEA, 9.4), 0.45 + 0.35 * noise(i, 6, 11))
    for x, y, w in pl.sparks:
        for j in range(w):
            if (x + j, y) in f:
                f[(x + j, y)] = mix(f[(x + j, y)], pt(SEA, 10), 0.85)
    # the sand: wet and reflecting by the water, then dry, in slanting strokes
    sand = [(x, y) for y in range(pl.shore + 1, N) for x in range(N)]
    marks = pk.strokes(pk.lanes(sand, lambda x, y: -0.22), (3, 6), 4)
    for q in sand:
        x, y = q
        d = y - pl.shore
        n = noise(marks[q], 0, 9)
        t = 6.2 + 1.6 * min(1.0, (y - pl.shore) / 10) + (n - 0.5) * 1.4
        c = pt(SAND, round(t * 4) / 4)
        if noise(marks[q], 1, 9) > 0.8:
            c = mix(c, '#F0A890', 0.2)
        if d <= 4:
            c = mix(c, mix(pt(SEA, 7.5), pt(SKY, 8), 0.5), 0.45 * (1 - d / 5))
        f[q] = c
    return f


def waterline(pl):
    """The edge of the water: a soft pale line along the shore."""
    f = {}
    for x in range(N):
        y = pl.shore + round(0.8 * math.sin(x / 7.0 + 1) + 0.6 * math.sin(x / 3.1))
        f[(x, y)] = pt(SEA, 8.6)
    return f


# ---- the women

class Woman:
    """One woman, drawn from her place: the middle x, the top of her hat, her height to the hem."""

    def __init__(self, cx, top, H, who):
        self.cx, self.top, self.H, self.who = cx, top, H, who
        s = H / 43.0
        self.s = s
        self.brim = top + max(2, round(2.2 * s))
        self.head = (self.brim + 1, self.brim + max(3, round(4.4 * s)))
        self.shoulder = self.head[1] + max(1, round(1.4 * s))
        self.waist = self.shoulder + max(5, round(7.0 * s))
        self.hem = top + H
        self.half = {'shoulder': 4.8 * s, 'waist': 3.0 * s, 'hem': 8.6 * s}

    def skirt_edges(self, y, sway, billow=0.0):
        """The skirt's middle and its left and right half widths on row y: it flares from the
        hips, and the breeze presses it to the right, more as the gust comes."""
        u = (y - self.waist) / (self.hem - self.waist)
        mid = self.cx - 0.9 * self.s * u + sway * u * u
        h = self.half['waist'] + (self.half['hem'] - self.half['waist']) * u ** 0.7
        push = (1.0 + 0.8 * billow) * self.s * math.sin(math.pi * min(1.0, u * 1.05)) ** 0.8
        train = (1.2 + 0.8 * billow) * self.s * max(0.0, (u - 0.75) / 0.25) ** 1.5
        return mid, h * 0.9 - 0.4 * push, h + push + train

    def body(self, sway, toe, billow=0.0):
        """The dress: {(x, y): colour}. sway: how far the hem swings (px); toe: -1, 0 or 1."""
        f, s = {}, self.s
        for y in range(self.shoulder, self.hem + 1):
            if y < self.waist:
                u = (y - self.shoulder) / max(1, self.waist - self.shoulder)
                mid = self.cx + 0.3
                # a full blouse over a narrow waist
                h = self.half['shoulder'] + 0.6 * s * math.sin(math.pi * min(1.0, u * 1.6)) \
                    - (self.half['shoulder'] - self.half['waist']) * ease((u - 0.35) / 0.65)
                if y == self.shoulder:
                    h -= 1.0
                hl = hr = h
            else:
                mid, hl, hr = self.skirt_edges(y, sway, billow)
            x0, x1 = math.floor(mid - hl + 0.5), math.floor(mid + hr + 0.5)
            for x in range(x0, x1 + 1):
                t = (x - mid) / max(1.0, hr if x > mid else hl)
                v = 8.2 + 1.8 * t
                if y >= self.waist:
                    # upright folds that fan out down the skirt, a lilac shadow in each
                    fold = math.cos((t * 2.6 + 0.3) * math.pi)
                    v -= 2.6 * max(0.0, -fold) ** 1.5 * min(1.0, (y - self.waist) / (6 * s)) * (1.2 - 0.6 * max(0.0, t))
                    stroke = noise(round(t * 6 + 20), (y + round(t * 3)) // 3, 17 + (self.who == 'b'))
                    v += 0.9 * (stroke - 0.5)
                if x == x0:
                    v = min(v, 4.6)
                elif x == x0 + 1:
                    v = min(v, 6.4)
                if x == x1 and y > self.shoulder:
                    v = max(v, 9.4)
                if y == self.hem:
                    v -= 1.2
                c = pt(WHITE, round(max(1.0, min(10.0, v)) * 2) / 2)
                if y >= self.hem - 2:
                    c = mix(c, '#F2C08C', 0.18)       # warm light thrown up by the sand
                if y == self.waist and self.who == 'b':
                    c = mix(c, '#C8B4E0', 0.3)        # a sash
                f[(x, y)] = c
        # a toe showing under the hem by turns, on the side of the foot that is forward
        if toe:
            mid, hl, hr = self.skirt_edges(self.hem, sway, billow)
            tx = round(mid + toe * (hr if toe > 0 else hl) * 0.45)
            f[(tx, self.hem + 1)] = '#7C5C64'
            f[(tx + 1, self.hem + 1)] = '#A07C78'
        for q in (round(self.cx - 2 * s), round(self.cx + 1.5 * s)):
            f.setdefault((q, self.hem + 1), '#7C6CA0')       # the feet, in the hem's shadow
        return f

    def head_and_hat(self, f):
        s, cx = self.s, self.cx
        h0, h1 = self.head
        w = max(3, round(3.6 * s))
        x0 = round(cx - w / 2 + 0.3)
        # neck
        for y in range(h1 + 1, self.shoulder):
            f[(x0 + w // 2, y)] = SKIN_LOW
            f[(x0 + w // 2 - 1, y)] = mix(SKIN_LOW, SKIN, 0.5)
        for y in range(h0, h1 + 1):
            for x in range(x0, x0 + w):
                c = SKIN
                if x == x0 + w - 1:
                    c = SKIN_LIT
                if y == h0:
                    c = SKIN_LOW if self.who == 'a' else mix(SKIN_LOW, SKIN, 0.5)
                if x == x0 and y < h1:
                    c = HAIR
                if y == h1 and (x == x0 or x == x0 + w - 1):
                    c = mix(SKIN_LOW, SKIN, 0.4)
                f[(x, y)] = c
        # the cheek and chin catch a warmer stroke
        f[(x0 + w - 2, h1 - 1)] = mix(SKIN, '#F0A088', 0.5)
        # the hat: a brim wider than the head, a crown on top
        bw = (5.8 if self.who == 'a' else 6.4) * s
        crown = max(1, round(1.4 * s))
        lit, mid, low, band = ((pt(WHITE, 8.5), pt(WHITE, 6.5), pt(WHITE, 4.0), pt(WHITE, 7.5)) if self.who == 'a'
                               else (STRAW_LIT, STRAW, STRAW_LOW, pt(WHITE, 9.5)))
        for y in range(self.top, self.brim + 1):
            if y < self.brim - 1 + (self.who == 'b'):
                half = 2.2 * s
            elif y == self.brim:
                half = bw
            else:
                half = bw - 1.4
            if y < self.top + crown and y > self.top:
                half = 2.4 * s
            if y == self.top:
                half = 1.8 * s
            xa, xb = round(cx - half + 0.3), round(cx + half + 0.3)
            for x in range(xa, xb + 1):
                t = (x - cx) / max(1.0, half)
                c = lit if t > 0.3 else mid if t > -0.5 else low
                if y == self.brim and x in (xa, xb):
                    c = mix(c, low, 0.5)
                if self.who == 'b' and y == self.brim - 1 and abs(t) < 0.8:
                    c = band
                f[(x, y)] = c
        return f


def arm_line(pts, width=2):
    out = []
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        for q in pk.line(round(xa), round(ya), round(xb), round(yb)):
            out.append(q)
            if width > 1:
                out.append((q[0] + 1, q[1]))
    return list(dict.fromkeys(out))


def arms(w, pose):
    """The sleeves and hands. For a: the near hand holds the parasol at her chest, the other hangs.
    For b: the arm at the left hangs, or (pose 1, 2) rises to hold her hat."""
    f, s = {}, w.s
    sl, sd = pt(WHITE, 5.0), pt(WHITE, 3.2)
    lx, rx = w.cx - w.half['shoulder'] + 0.3, w.cx + w.half['shoulder'] + 0.3
    if w.who == 'a':
        hand = (w.cx - 1.4 * s, w.shoulder + 3.6 * s)
        pts = [(lx, w.shoulder + 1), (lx - 0.6 * s, w.shoulder + 4.6 * s), hand]
        for q in arm_line(pts):
            f[q] = sd if q[0] <= round(lx) - 1 else sl
        hang = [(rx - 0.6, w.shoulder + 1), (rx - 0.2 * s, w.waist + 0.5 * s), (rx + 0.4 * s, w.waist + 4.0 * s)]
        for q in arm_line(hang):
            f[q] = pt(WHITE, 9.0) if q[0] > round(rx) else pt(WHITE, 6.6)
        hx, hy = round(hang[-1][0]), round(hang[-1][1]) + 1
        f[(hx, hy)] = SKIN
        f[(hx + 1, hy)] = SKIN_LIT
        f[(round(hand[0]), round(hand[1]))] = SKIN
        f[(round(hand[0]) + 1, round(hand[1]))] = SKIN_LIT
        return f, (round(hand[0]) + 1, round(hand[1]))
    # b
    brim = (w.cx - 5.2 * s, w.brim)
    poses = [[(lx, w.shoulder + 1), (lx - 0.8 * s, w.waist), (lx - 0.4 * s, w.waist + 4.0 * s)],
             [(lx, w.shoulder + 1), (lx - 3.0 * s, w.shoulder + 3.0 * s), (lx - 2.6 * s, w.shoulder - 1.0 * s)],
             [(lx, w.shoulder + 1), (lx - 3.4 * s, w.shoulder + 1.0 * s), (brim[0] + 0.5, brim[1] + 0.5)]]
    pts = poses[pose]
    for q in arm_line(pts):
        f[q] = sd if pose == 0 else pt(WHITE, 4.4)
    hx, hy = round(pts[-1][0]), round(pts[-1][1]) + (1 if pose == 0 else 0)
    f[(hx, hy)] = SKIN
    f[(hx + 1, hy)] = SKIN_LIT if pose == 0 else SKIN
    # the other arm hangs at her side, lit by the sun
    hang = [(rx - 0.6, w.shoulder + 1), (rx + 0.6 * s, w.waist + 0.5 * s), (rx + 0.4 * s, w.waist + 3.6 * s)]
    for q in arm_line(hang):
        f[q] = pt(WHITE, 9.2) if q[0] > round(rx + 0.4 * s) else pt(WHITE, 7.0)
    f[(round(hang[-1][0]), round(hang[-1][1]) + 1)] = SKIN
    f[(round(hang[-1][0]) + 1, round(hang[-1][1]) + 1)] = SKIN_LIT
    return f, None


def close(body, arm, w):
    """Fill a one-pixel slit of sea between the bodice and the hanging arm: it reads as a brooch."""
    for y in range(w.shoulder, w.waist + 3):
        xs = sorted(x for (x, yy) in list(body) + list(arm) if yy == y)
        for x in range(xs[0], xs[-1]):
            if (x, y) not in body and (x, y) not in arm and ((x - 1, y) in body) and ((x + 1, y) in arm):
                arm[(x, y)] = pt(WHITE, 6.0)


def parasol(pl, hand, tip):
    """The parasol over her shoulder, tilted back: we see its inside, glowing cream with the sun
    through it, the ribs fine and warm from the hub to a scalloped rim, the shaft down to her hand.
    tip, 0 to 1: it tips back and to the left by a pixel or two."""
    cx, cy, rx, ry = pl.parasol
    cx, cy = cx - 1.2 * tip, cy - 0.8 * tip
    rot = 0.32 + 0.16 * tip
    ribs = 8 if pl.art else 6
    f = {}
    cr, sr = math.cos(rot), math.sin(rot)
    hub = (cx + 0.12 * rx * cr, cy + 0.12 * rx * sr + 0.1 * ry)
    for y in range(N):
        for x in range(N):
            dx, dy = x - cx, y - cy
            u, v = (dx * cr + dy * sr) / rx, (-dx * sr + dy * cr) / ry
            r = math.hypot(u, v)
            ha, hb = x - hub[0], y - hub[1]
            ang = math.atan2(hb, ha)
            phase = (ang / (2 * math.pi) * ribs + 0.25) % 1.0
            if r > 1.0 - (0.09 if pl.art else 0.05) * math.sin(math.pi * phase) ** 2:
                continue
            # warm and bright where the sun comes through at the top, cool lilac at the lower rim
            lit = 9.0 - 2.2 * max(0.0, v) - 1.6 * max(0.0, r - 0.8) / 0.2 * (v > -0.2)
            c = pt(WHITE, round(lit * 2) / 2)
            c = mix(c, '#FFE6B0', round(0.4 * max(0.0, 1 - r) * (v < 0.3) * 8) / 8)
            if min(phase, 1 - phase) < 0.07 and math.hypot(ha, hb) > 1.5 and r < 0.9:
                c = mix(c, '#C8A888', 0.35 if pl.art else 0.25)
            if r > 0.9 and v > 0.1:
                c = mix(c, '#9C90C8', 0.4)
            f[(x, y)] = c
    for q in pk.line(round(hub[0]), round(hub[1]), hand[0], hand[1])[1:-1]:
        f[q] = SHAFT
    f[(round(hub[0]), round(hub[1]))] = '#C89C70'
    return f


def veil(w, under, lift, ripple):
    """Her veil: a gauzy white ribbon from the back of her hat out to the right. lift, 0 to 1: the
    gust raises it and draws it out; ripple: a wave that runs along it."""
    s = w.s
    x0, y0 = w.cx + 3.4 * s, w.brim - 0.6 * s
    L = (16.0 + 3.0 * lift) * s
    f = {}
    for i in range(80):
        p = i / 79
        x = x0 + L * p
        y = y0 + (3.2 - 5.0 * lift) * s * p ** 1.3 + 0.6 * s * math.sin(2 * math.pi * (1.3 * p - 0.15)) * p \
            + 1.5 * lift * s * math.sin(2 * math.pi * (1.3 * p - ripple)) * p
        half = (1.7 - 1.1 * p) * s + 0.3
        for yy in range(math.floor(y - half + 0.5), math.floor(y + half + 0.5) + 1):
            q = (round(x), yy)
            if q in under:
                edge = abs(yy - y) > half - 0.6
                share = (0.95 - 0.45 * p) * (0.7 if edge else 1.0)
                f[q] = max(f.get(q, 0.0), share)
    return {q: mix(under[q], pt(WHITE, 9.6) if q[1] < y0 + 2 * s else pt(WHITE, 8.6), a) for q, a in f.items()}


def shadow(f, pl, figure, feet):
    """Lay a figure's pixels along the sand to the left: x - h, row + 0.12 h (h above its feet)."""
    for (x, y) in figure:
        h = feet - y
        if h < 0:
            continue
        for sx in (x - h, x - h + 1):
            sy = round(feet + (0.12 if pl.art else 0.06) * h)
            q = (round(sx), min(N - 1, sy))
            if q in f and q[1] > pl.shore + 1:
                f[q] = mix(f[q], SHADE, 0.55)


# ---- the loop

def gust(u):
    return bump(u, 0.5, 0.22, 0.26)


def picture(k, art):
    pl = PLACES[art]
    u = step(k) / BEATS
    f = dict(STILLS[art])
    g = gust(u)
    # glints on the water swell and fade one by one
    for i, (x, y, w) in enumerate(pl.glints):
        b = bump(u, (i * 0.37 + 0.05) % 1.0, 0.09, 0.12)
        for j in range(w):
            q = (x + j, y)
            if q in f:
                f[q] = mix(f[q], pt(SEA, 10), round((0.25 + 0.75 * b) * (0.7 if j in (0, w - 1) else 1.0) * 8) / 8)
    # small waves break in thin white lines along the shore
    pk.lay(f, waterline(pl))
    for at, x0, span, row in ((0.42, 30, 26, -1), (0.62, 8, 22, 0)):
        b = bump(u, at, 0.08, 0.16)
        if b <= 0:
            continue
        reach = span * min(1.0, 1.6 * ease((u - at + 0.08) / 0.1) + 0.2)
        for x in range(round(x0 - reach / 2), round(x0 + reach / 2) + 1):
            y = pl.shore + row + round(0.8 * math.sin(x / 7.0 + 1) + 0.6 * math.sin(x / 3.1)) - 1
            if (x, y) in f:
                f[(x, y)] = mix(f[(x, y)], '#FFFFF8', round(0.9 * b * 8) / 8)
    # one step every 1.2 s: the hems swing a pixel to one side and back, a toe shows by turns
    stride = 1 if (4 * u + 0.125) % 1.0 < 0.5 else 0
    a, b_ = WOMEN[art]
    sway_a, sway_b = stride, 1 - stride
    toe_a = 1 if stride else -1
    pose_b = 2 if g > 0.62 else 1 if g > 0.3 else 0
    tip = round(2 * swell_tip(u)) / 2
    lift = round(8 * g) / 8
    ripple = u
    # the figures: both shadows on the sand, then b, the parasol, a and her veil
    arm_b, _ = arms(b_, pose_b)
    fb = {**b_.body(sway_b, -toe_a, g), **b_.head_and_hat({}), **arm_b}
    arm_a, hand = arms(a, 0)
    fa = a.body(sway_a, toe_a, g)
    close(fa, arm_a, a)
    fa.update(arm_a)
    fa.update(a.head_and_hat({}))
    par = parasol(pl, hand, tip)
    shadow(f, pl, fb, b_.hem + 1)
    shadow(f, pl, {**par, **fa}, a.hem + 1)
    pk.lay(f, fb, par, fa)
    pk.lay(f, veil(a, f, lift, ripple))
    return f


def swell_tip(u):
    return bump(u, 0.52, 0.14, 0.2)


PLACES = {art: Place(art) for art in (False, True)}
STILLS = {art: still(p) for art, p in PLACES.items()}
WOMEN = {art: (Woman(*p.a, 'a'), Woman(*p.b, 'b')) for art, p in PLACES.items()}
STILL = picture(0, False)


def frame(k, art):
    """Frame k. On the face nothing beside the clock changes: it keeps frame 0's pixels there."""
    f = picture(k, art)
    if not art:
        f.update({q: c for q, c in STILL.items() if near_calm(*q)})
    return f


if __name__ == '__main__':
    problems, code = pk.build(SLUG, frame, META, ground='dark', n=FRAMES, speed_ms=SPEED)
    for version in ('face', 'art'):
        pk.key_frames(SLUG, MOMENTS, version)
        pk.every_frame(SLUG, version)
    pk.panel_view(SLUG, (0, 24, 31))
    pk.finish(problems, code)
