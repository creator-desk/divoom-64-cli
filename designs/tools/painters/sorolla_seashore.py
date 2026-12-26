"""sorolla-seashore: Strolling along the Seashore, in Artists III: Summer Light.

After Joaquín Sorolla, Strolling along the Seashore (1909), drawn by us from the painting's
composition: never copied, traced or sampled.

The picture. We stand low on a bright beach. Two women in long white summer dresses are out walking
side by side along the sand towards us and a little to the left, leaning into their walk, their
skirts swinging out to the right in the wind with the hems lifted at the back. The one at the
right, a step ahead, rests a cream parasol on her shoulder: a smooth dome tilted back, warm in the
sun and lilac on its far side, a thin strip of its shaded inside under the scalloped rim, the hub
at the top. With her other hand she holds her skirt, and the white veil on her hat streams out
behind her in the sea breeze. The other, at the left, a step behind, wears a pale straw hat.
Their dresses are dazzling white, warm cream where the sun strikes and lilac and blue in the
shade, and their faces are a few warm strokes under the brims. Their long violet-blue shadows lie
across the golden sand towards the left. Behind them the sea fills the picture: a deep blue-green
far band, then turquoise, glittering with broken white light, with thin lines of foam at the
shore, and a bright hazy sky at a high horizon. Everything is broad, fast strokes: long
horizontal ones on the water, slanting ones on the sand, sweeping ones down the skirts.

Face and art. The art version has the composition in its true place, the women tall against the
sea. On the face they stand lower, and the sea's deep far band runs from the top edge down behind
the clock, its strokes still and close in tone; the glints there keep to the side columns.

The loop, 48 frames at 200 ms, on the shared three-frame beat. Frame 0 is the painting: the veil
streaming, the two halted in their stroll. Their shoes stand still on the sand all the time, one
showing under each hem; in the breeze the hems and free arms swing a pixel every 1.2 s, and glints
of light swell and fade on the water one by one. Once a loop a gust comes off the sea: the veil
lifts higher and ripples, the skirts swing further out, the woman behind puts a hand to her hat,
the parasol tips, and two small waves break in thin white lines along the shore. Then the gust
passes, the hand comes down, and the veil settles back where it began.
"""
import functools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painters_kit as pk  # noqa: E402
from painters_kit import N, noise, pt, mix, near_calm, ease, rgb  # noqa: E402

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
            self.parasol = (34, 10, 11.0, 7.2, 1.9)
            self.glints = [(44, 9, 3), (55, 13, 4), (34, 8, 2), (60, 20, 3), (8, 11, 3), (28, 23, 3),
                           (50, 27, 4), (3, 30, 3), (58, 33, 4), (14, 36, 3), (42, 37, 3), (61, 26, 2)]
            self.sparks = [(46, 15, 2), (57, 18, 3), (31, 12, 2), (62, 29, 2), (6, 21, 2), (53, 36, 2)]
        else:
            self.horizon, self.shore = 0, 47
            self.a = (42, 27, 33)
            self.b = (21, 29, 30)
            self.parasol = (36, 30, 7.4, 4.6, 1.4)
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
        if y == pl.horizon and pl.art:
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

    def lean(self, y):
        """How far row y stands to the left of her hem: she leans a little into her walk."""
        return -1.7 * self.s * (self.hem - y) / self.H

    def skirt_edges(self, y, sway, billow=0.0):
        """The skirt's middle and its left and right half widths on row y. The wind from the
        left presses the cloth against her legs on that side and swings it out to the right in a
        curve, more as the gust comes."""
        u = (y - self.waist) / (self.hem - self.waist)
        mid = self.cx + sway * u * u
        h = self.half['waist'] + (self.half['hem'] - self.half['waist']) * u ** 0.7
        swing = (1.8 + 1.4 * billow) * self.s * u ** 1.4
        return mid, h * 0.86 - 0.5 * self.s * u ** 1.5, h + swing

    def hem_row(self, t, billow=0.0):
        """The hem's row under the part t of the skirt (-1 left .. 1 right): lifted at the back."""
        return self.hem - round((1.4 + 1.0 * billow) * self.s * max(0.0, (t - 0.15) / 0.85) ** 1.3)

    def body(self, sway, step, billow=0.0):
        """The dress: {(x, y): colour}. sway: how far the hem swings (px); step: which foot stands
        in front, -1 (her right, our left) or 1. The shoes stay where they are, whatever the hem does."""
        f, s = {}, self.s
        for y in range(self.shoulder, self.hem + 1):
            if y < self.waist:
                u = (y - self.shoulder) / max(1, self.waist - self.shoulder)
                mid = self.cx + 0.3 + self.lean(y)
                # a full blouse over a narrow waist
                h = self.half['shoulder'] + 0.6 * s * math.sin(math.pi * min(1.0, u * 1.6)) \
                    - (self.half['shoulder'] - self.half['waist']) * ease((u - 0.35) / 0.65)
                if y == self.shoulder:
                    h -= 1.0
                hl = hr = h
            else:
                mid, hl, hr = self.skirt_edges(y, sway, billow)
                mid += self.lean(y)
            x0, x1 = math.floor(mid - hl + 0.5), math.floor(mid + hr + 0.5)
            for x in range(x0, x1 + 1):
                t = (x - mid) / max(1.0, hr if x > mid else hl)
                low = self.hem_row(t, billow) if y >= self.waist else self.hem
                if y > low:
                    continue
                v = 8.2 + 1.8 * t
                if y >= self.waist:
                    # folds that fan out and sweep to the right down the skirt, lilac in each hollow
                    fold = math.cos((t * 2.6 + 0.3 - 0.25 * (y - self.waist) / (self.hem - self.waist)) * math.pi)
                    v -= 2.6 * max(0.0, -fold) ** 1.5 * min(1.0, (y - self.waist) / (6 * s)) * (1.2 - 0.6 * max(0.0, t))
                    stroke = noise(round(t * 6 + 20), (y + round(t * 3)) // 3, 17 + (self.who == 'b'))
                    v += 0.9 * (stroke - 0.5)
                if x == x0:
                    v = min(v, 4.6)
                elif x == x0 + 1:
                    v = min(v, 6.4)
                if x == x1 and y > self.shoulder:
                    v = max(v, 9.4)
                if y == low:
                    v -= 1.2 if t < 0.2 else 2.4        # the hem; lifted, its lining shows in shade
                c = pt(WHITE, round(max(1.0, min(10.0, v)) * 2) / 2)
                if y >= low - 2:
                    c = mix(c, '#F2C08C', 0.18)       # warm light thrown up by the sand
                if y == self.waist and self.who == 'b':
                    c = mix(c, '#C8B4E0', 0.3)        # a sash
                f[(x, y)] = c
        # the front shoe shows under the hem, the other is a shadow behind it. Both stand where the hem of
        # frame 0 puts them: swung out a pixel over her left foot, hanging straight over her right
        mid, hl, hr = self.skirt_edges(self.hem, max(0, step))
        front = round(mid + (0.3 * hr if step > 0 else -0.45 * hl))
        back = round(mid + (-0.3 * hl if step > 0 else 0.2 * hr))
        foot = 3 if s > 0.85 else 2
        for i in range(foot):
            f[(front - 1 + i, self.hem + 1)] = '#5C3C4C' if i < foot - 1 else '#946C70'
        f.setdefault((back, self.hem + 1), '#7C6CA0')
        return f

    def head_and_hat(self, f):
        s, cx = self.s, self.cx + round(self.lean(self.brim))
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


def arm_line(pts, width=2, w=None):
    out = []
    if w is not None:
        pts = [(x + w.lean(y), y) for x, y in pts]
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        for q in pk.line(round(xa), round(ya), round(xb), round(yb)):
            out.append(q)
            if width > 1:
                out.append((q[0] + 1, q[1]))
    return list(dict.fromkeys(out))


def leant(w, q):
    """A point of her figure moved by her lean at its row."""
    return (q[0] + w.lean(q[1]), q[1])


GRIP = 2                      # px her holding hand is to the left, so that the handle passes the hat's edge


def arms(w, pose, swing=0):
    """The sleeves and hands. For a: the near hand holds the parasol at her chest, the other hangs.
    For b: the arm at the left hangs, or (pose 1, 2) rises to hold her hat."""
    f, s = {}, w.s
    sl, sd = pt(WHITE, 5.0), pt(WHITE, 3.2)
    lx, rx = w.cx - w.half['shoulder'] + 0.3, w.cx + w.half['shoulder'] + 0.3
    if w.who == 'a':
        hand = leant(w, (w.cx - 1.4 * s, w.shoulder + 3.6 * s))
        aim = (round(hand[0]) + 1, round(hand[1]))           # what the parasol leans towards
        hand = (hand[0] - GRIP, hand[1])                     # her grip, clear of the hat and the face
        pts = [leant(w, q) for q in ((lx, w.shoulder + 1), (lx - 0.6 * s, w.shoulder + 4.6 * s))] + [hand]
        for q in arm_line(pts):
            f[q] = sd if q[0] <= round(lx) - 1 else sl
        # the other hand holds her skirt out a little, swinging with her step
        hang = [leant(w, q) for q in ((rx - 0.6, w.shoulder + 1), (rx + 0.2 * s, w.waist),
                                      (rx + 1.4 * s + swing, w.waist + 3.4 * s))]
        rx += w.lean(w.waist)
        for q in arm_line(hang):
            f[q] = pt(WHITE, 9.0) if q[0] > round(rx) else pt(WHITE, 6.6)
        hx, hy = round(hang[-1][0]), round(hang[-1][1]) + 1
        f[(hx, hy)] = SKIN
        f[(hx + 1, hy)] = SKIN_LIT
        f[(round(hand[0]), round(hand[1]))] = SKIN
        f[(round(hand[0]) + 1, round(hand[1]))] = SKIN_LIT
        return f, (aim, (round(hand[0]) + 1, round(hand[1])))
    # b
    brim = (w.cx - 5.2 * s, w.brim)
    poses = [[(lx, w.shoulder + 1), (lx - 0.8 * s, w.waist), (lx - 0.4 * s, w.waist + 4.0 * s)],
             [(lx, w.shoulder + 1), (lx - 3.0 * s, w.shoulder + 3.0 * s), (lx - 2.6 * s, w.shoulder - 1.0 * s)],
             [(lx, w.shoulder + 1), (lx - 3.4 * s, w.shoulder + 1.0 * s), (brim[0] + 0.5, brim[1] + 0.5)]]
    pts = [leant(w, q) for q in poses[pose]]
    for q in arm_line(pts):
        f[q] = sd if pose == 0 else pt(WHITE, 4.4)
    hx, hy = round(pts[-1][0]), round(pts[-1][1]) + (1 if pose == 0 else 0)
    f[(hx, hy)] = SKIN
    f[(hx + 1, hy)] = SKIN_LIT if pose == 0 else SKIN
    # the other arm hangs at her side, lit by the sun
    hang = [leant(w, q) for q in ((rx - 0.6, w.shoulder + 1), (rx + 0.6 * s, w.waist + 0.5 * s),
                                  (rx + 0.6 * s + swing, w.waist + 3.6 * s))]
    rx += w.lean(w.waist)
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
    """The parasol on her shoulder, tilted back to the left, seen from a little below and behind:
    a smooth, slightly flat dome above a clean curved rim, a thin strip of its shaded inside
    under the rim, dipping a little between six ribs, the hub and its short tip at the top
    centre, and three faint seams curving down from it. It leans towards hand. The sun at the upper right warms the cloth on that side and
    lights its edge; the far side is a soft lilac. tip, 0 to 1: it tips back by a few degrees."""
    hx, hy, a, h, c = pl.parasol
    hx, hy = hx - 1.0 * tip, hy - 0.6 * tip
    ang = math.atan2(hy - hand[1], hx - hand[0]) - math.radians(7) * tip
    ax, ay = math.cos(ang), math.sin(ang)          # along the handle, towards the top
    rx, ry = -ay, ax                                # along the rim, to the right
    f = {}
    for y in range(N):
        for x in range(N):
            dx, dy = x - hx, y - hy
            u = (dx * rx + dy * ry) / a             # along the rim, -1 (left) to 1
            w = dx * ax + dy * ay                   # up the handle from the rim's middle
            if abs(u) >= 1:
                continue
            span = math.sqrt(1 - u * u)
            if 0 <= w <= h * span:
                z = w / max(1e-6, h * span)          # 0 at the rim, 1 at the dome's edge
                tone = 8.4 + 1.2 * u + 0.4 * z
                # three faint seams curving down from the hub
                ug = math.asin(max(-1.0, min(1.0, u / math.sqrt(max(1e-6, 1 - (w / h) ** 2))))) / math.pi + 0.5
                if min(abs(ug * 4 - g) for g in (1, 2, 3)) < 0.1 and z < 0.85:
                    tone -= 1.0
                if z > 0.8 or w > h * span - 1.0:
                    tone = 9.6 if u > -0.2 else 7.0  # the bright edge on the sun's side
                col = pt(WHITE, round(max(3.0, min(10.0, tone)) * 2) / 2)
                if u > -0.3:
                    col = mix(col, '#FFE4AC', 0.25)  # warm cream where the sun is on it
            elif -c * span <= w < 0:
                between = abs(math.sin(math.pi * (u + 1) * 3))
                if w < -c * span + 0.8 * between:
                    continue                         # the scallops between the ribs
                col = mix(pt(WHITE, 3.6 + 0.8 * u), '#C89C88', 0.15)
            else:
                continue
            f[(x, y)] = col
    # the hub's short tip at the top
    tx, ty = hx + (h + 0.4) * ax, hy + (h + 0.4) * ay
    f[(math.floor(tx + 0.5), math.floor(ty + 0.5))] = '#8C6C5C'
    return f, (round(hx - 0.6 * ax), round(hy - 0.6 * ay))


def handle(top, hand):
    """The parasol's handle, from the middle of its underside down past the edge of her hat into her hand,
    in front of hat and dress; a pixel of it shows below the hand."""
    f = {q: SHAFT for q in pk.line(*top, *hand)}
    f[hand] = SKIN
    f[(hand[0] + 1, hand[1])] = SKIN_LIT
    f[(hand[0], hand[1] + 1)] = SHAFT
    return f


def veil(w, under, lift, ripple):
    """Her veil: a gauzy white ribbon from the back of her hat out to the right. lift, 0 to 1: the
    gust raises it and draws it out; ripple: a wave that runs along it."""
    s = w.s
    x0, y0 = w.cx + 3.4 * s + round(w.lean(w.brim)), w.brim - 0.6 * s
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
    # every 1.2 s the breeze swings the hems and free arms a pixel; the shoes stand still
    stride = 1 if (4 * u + 0.125) % 1.0 < 0.5 else 0
    a, b_ = WOMEN[art]
    sway_a, sway_b = stride, 1 - stride
    pose_b = 2 if g > 0.62 else 1 if g > 0.3 else 0
    tip = round(2 * swell_tip(u)) / 2
    lift = round(8 * g) / 8
    ripple = u
    # the figures: both shadows on the sand, then b, the parasol, a and her veil
    arm_b, _ = arms(b_, pose_b, 1 - stride)
    fb = {**b_.body(sway_b, -1, g), **b_.head_and_hat({}), **arm_b}
    arm_a, (aim, hand) = arms(a, 0, stride)
    fa = a.body(sway_a, 1, g)
    close(fa, arm_a, a)
    fa.update(arm_a)
    fa.update(a.head_and_hat({}))
    par, top = parasol(pl, aim, tip)
    grip = handle(top, (hand[0] - 1, hand[1]))
    fa.update(grip)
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


# ---- the approved picture's colours. The kit fits a palette at every build, so a shoe moved would shift the
# sea and the sand by a level. These are the colours the approved picture was fitted to; every colour takes
# the nearest of them, but for the few in ODD, which the fit had put in the next one.

PALETTE = """
11415C 124661 124C66 13526B 14586E 155D72 164868 164D6C 166276 17526F 176879 185772 195867 195C6A
196E7D 1A4C6F 1A5173 1A606E 1A6570 1B5677 1B6A75 1C5B7A 1C5F7C 1C7482 1D6280 1D7179 1E6782 1E767C
1E7B86 206C86 207A80 20818A 22718A 227F82 23878E 24768D 248486 257B90 268888 268E93 288093 288E8C
295B74 299498 2A627C 2A8697 2A9290 2C8A9B 2C9693 2C9A9C 2D6882 2F6A86 2F8F9E 349C97 357480 36A1A1
376783 3795A2 387E86 388590 39768E 3BA19A 3E9AA6 3F9495 3FA8A6 43A69E 45A0AA 48AFAA 49ACA1 4A2C26
4A9EA5 4D7486 4DA6AE 528791 52B0A7 52B6AF 537C93 559196 56899D 56AAB2 58A8AB 58AD9E 5AA1A0 5C3C4C
5DB3A6 5DBCB4 60B19F 61AEB0 67BDB2 68B9AB 68C3B9 69B2B4 6A969F 6CAFAE 6CB39F 6D9BA4 6E68BC 6FAEA9
72A1A8 72BFB0 72C4B7 76BDA9 7A72B9 7BC4B5 7C6CA0 7CC0AD 7DA6AB 7EB8A1 81B4AA 81BDA6 84CBB8 85ADB1
85BAB3 85C5B2 87C1AA 887DB4 8983C2 8AC1BC 8BBEB6 8C6C5C 8EB1B4 8EC9C6 8FC4AC 9085B8 946C70 94C0B3
94CAC4 95BFBF 96B6B8 96C2A5 96CBB2 96D1C9 978BBA 9C98D0 9CC4DC 9EBEBB 9EC3C3 9ECFB5 A094C0 A0D3C9
A4C4B3 A6C9AC A6CADE A6D4BB A8645A A8886C A8A5D6 A8C3C1 A996AC A99EC5 AB9CB3 ADD5CE AEC9C6 AED3B6
B0D0E1 B2DDD3 B3B2DD B5AAC9 B7D6BA B8CEC9 BAD6E4 BE7C68 BEB5CE BEBFE4 BED5D0 BEDDC6 C1DBD7 C1E3DA
C4826B C4DCE5 C7BFD4 CACCEA CBEFE2 CCDAD3 CDE1E6 D0B68E D1CAD9 D4D4EC D5E6E5 D8C7A0 D9CCA4 D9D0DB
DAC398 DCE5DD DDC08F DDD2A9 DDE9E6 DEDDED DFCC9F E0A07C E1C797 E2BC8B E2C38A E2D8DC E3EEE6 E4BA82
E5CE9E E6BE86 E6C291 E7CA96 E7F4EB E8A082 E8E6EE E9C28A EADFDC EBBF8D EBC68E EBF0E5 ECD09C ECE4E8
EDCA92 EEC392 EEE6DE F0C695 F0CE96 F0F1E4 F2CA98 F2D29A F2EEF0 F3CD9B F3E7DD F4C49A F4D69E F5D0A2
F5F1EE F5F2E3 F6DAA5 F7DDAC F8E4B0 F8F4ED F9EEDD FAF4E2 FCF8EC FDF2DB FFFBEA FFFFF4
"""
ODD = """
CAE4DD:CDE1E6 E7EEE3:E3EEE6 91B5B6:96B6B8 DBEDDF:DDE9E6 CEE7D7:CBEFE2 AFCBBC:AEC9C6 8CA8B4:8EB1B4
C6D6CF:CCDAD3 8BAFAE:8EB1B4 9388BA:978BBA D4E0D7:DCE5DD ACC6C2:AEC9C6 96CCC8:96D1C9 CAE6DE:CDE1E6
B2CDC8:B8CEC9 C8DFD8:CCDAD3
"""


@functools.lru_cache(maxsize=None)
def approved(colour):
    odd = dict(pair.split(':') for pair in ODD.split())
    c = colour.lstrip('#').upper()
    near = [rgb('#' + p) for p in PALETTE.split()]
    r, g, b = rgb(colour)
    best = min(near, key=lambda q: (q[0] - r) ** 2 + (q[1] - g) ** 2 + (q[2] - b) ** 2)
    return '#' + odd[c] if c in odd else '#%02X%02X%02X' % tuple(best)


def frame(k, art):
    """Frame k. On the face nothing beside the clock changes: it keeps frame 0's pixels there."""
    f = picture(k, art)
    if not art:
        f.update({q: c for q, c in STILL.items() if near_calm(*q)})
    return {q: approved(c) for q, c in f.items()}


if __name__ == '__main__':
    problems, code = pk.build(SLUG, frame, META, ground='dark', n=FRAMES, speed_ms=SPEED)
    for version in ('face', 'art'):
        pk.key_frames(SLUG, MOMENTS, version)
        pk.every_frame(SLUG, version)
    pk.panel_view(SLUG, (0, 24, 31))
    pk.finish(problems, code)
