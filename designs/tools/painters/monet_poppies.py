"""monet-poppies: Poppies at Argenteuil, the ninth and last picture of Artists III: Summer Light.

After Claude Monet, Poppy Field (Argenteuil) (1873), drawn by us from the painting's composition:
never copied, traced or sampled.

The picture. A grassy bank falls from the upper left towards the lower right, red with poppies:
specks at its top, then loose dabs that grow larger and further apart towards us, until the few in
front show their cupped petals, a dark heart and a stalk. Grass shows between them everywhere. To
the right the bank runs out into soft grey-green and straw-coloured meadow, where an adult in a
straw hat and a child wade through the grass, a few pixels tall. Beyond lies a dark, uneven line
of trees with one small pale house, and over it all a wide light blue sky of broken white clouds.
Everything is loose dabs of close tones: upright in the grass, level in the meadow and the sky.

Face and art. The art version has the fuller slope and more sky with its clouds. On the face the
land sits lower, so that the trees stay under the date, the sky behind the clock is plain pale
blue with the faintest still cloud, and the clouds that move lie at the sides and below row 28,
faded into the still band over 5 px.

The loop, 48 frames at 200 ms, on the shared three-frame beat. Frame 0 is the painting at rest. A
breeze comes over the slope from the left: a wave of bent grass and nodding poppies runs across
it, a few petals lift off and drift away over the meadow, and the child runs a few steps after
them and comes back to the adult. The grass settles as it was. The clouds drift slowly all the while.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painters_kit as pk  # noqa: E402
from painters_kit import N, noise, pt, mix, near_calm, ease, swell  # noqa: E402

SLUG = 'monet-poppies'
FRAMES, SPEED = 48, 200
MOMENTS = (0, 10, 15, 19, 23, 27, 32, 40)     # frame 0, the breeze coming, crossing, the petals, settling
META = {"title": "Poppies at Argenteuil", "category": "creative",
        "description": "After Claude Monet, Poppy Field (Argenteuil) (1873). A breeze bends the grass and poppies in "
                       "a wave, a few petals drift off, and the clouds slide by. #monet #art #pixelart"}

pk.register_ramps({
    'pt_mp_sky': pk.make_ramp(['#6E9CD0', '#8CB6E0', '#A8CBE8', '#C2DCEE', '#DCEAF0']),
    'pt_mp_cloud': pk.make_ramp(['#9CA8C4', '#BCC6D8', '#DCE2E8', '#F4F2EC', '#FFFDF2']),
    'pt_mp_tree': pk.make_ramp(['#16302C', '#244638', '#3A6042', '#5E7E4E', '#8CA064']),
    'pt_mp_bank': pk.make_ramp(['#2C4A2C', '#446636', '#648442', '#8CA452', '#B6C070', '#DEDC9C']),
    'pt_mp_straw': pk.make_ramp(['#6A7E50', '#8C9C62', '#AEB478', '#CCC88C', '#E4DAA4', '#F6EEC8']),
})
SKY, CLOUD, TREE, BANK, STRAW = 'pt_mp_sky', 'pt_mp_cloud', 'pt_mp_tree', 'pt_mp_bank', 'pt_mp_straw'
POPPY = {'l': '#FF7A50', 'r': '#EC3C28', 'd': '#BC2420', 'k': '#3C1830'}     # lit edge, petal, shade, heart
FAR = {'l': '#EE7860', 'r': '#E25440', 'd': '#CC4636', 'k': '#A03030'}       # the same, paler with distance


def q(t, per=2):
    """A step rounded to 1/per, so that close tones do not make a palette of their own."""
    return round(t * per) / per


# ---- time: everything moves on the shared three-frame beat, two frames that may change and one that holds

def beat(k):
    """Frame k's time on the beat, 0 to 46.5."""
    return 1.5 * (k // 3 * 2 + min(k % 3, 1))


def wave(x, t, half=24.0):
    """How much of the breeze is on column x at time t: a cosine hump running left to right, off
    the left edge at t 6 and off the right at t 34."""
    d = (x - (-26 + (t - 6) * 4.3)) / half
    return 0.5 + 0.5 * math.cos(math.pi * d) if abs(d) < 1 else 0.0


# ---- where things are

class Place:
    def __init__(self, art):
        self.art = art
        if art:
            self.foot = 32                          # where the trees stand
            self.crest = lambda x: 28.5 + 11.5 * ease(x / 60) + 0.5 * math.sin(x / 2.9)
            # trees: (middle, half width, top)
            self.trees = [(2, 6, 20), (9, 5, 22), (16, 6, 17.5), (23, 4.5, 20.5), (29, 4, 23.5), (34, 4, 25.5),
                          (49, 4, 25), (54, 4, 23.5), (60, 5, 25)]
            self.house = (38, 26)
            self.figures = (46, 35)
            self.clouds = [(5, 11, 7, 3), (12, 8, 6, 5), (20, 7, 7, 5.5), (28, 9.5, 6, 3), (42, 15, 7, 3), (49, 12, 6, 4.6),
                           (57, 13, 8, 5), (34, 22, 8, 1.8), (25, 20.5, 5, 1.3), (2, 18, 5, 1.6), (61, 22, 6, 1.6),
                           (42, 3, 7, 1.8), (60, 3, 5, 1.5)]
        else:
            self.foot = 40
            self.crest = lambda x: 37.5 + 10.0 * ease(x / 60) + 0.5 * math.sin(x / 2.9)
            self.trees = [(2, 6, 30), (9, 5, 32), (16, 6, 29.5), (23, 4.5, 31), (29, 4, 33), (34, 4, 34.5),
                          (49, 4, 34), (54, 4, 32.5), (60, 5, 34)]
            self.house = (38, 34)
            self.figures = (47, 42)
            self.clouds = [(2, 13, 6, 4), (62, 17, 6, 5), (42, 31, 13, 2.4), (60, 28, 8, 2.6), (2, 27, 8, 2.4),
                           (61, 3, 5, 2)]
        self.shared_clouds = [(22, 15, 13, 3.6), (40, 22, 12, 3.0)] if not art else []

    def depth(self, y):
        """0 at the top of the bank, 1 at the panel's foot."""
        top = self.crest(0)
        return max(0.0, min(1.0, (y - top) / (N - 1 - top)))

    def bank(self, x, y):
        """How much (x, y) belongs to the poppy bank rather than the meadow, 0 to 1."""
        edge = 25 + 24 * self.depth(y) + 3 * math.sin(y / 4.0)
        return max(0.0, min(1.0, 0.5 + (edge - x) / 14))


# ---- the sky: still dabs, under which the clouds change

def puff(clouds, x, y):
    """How much cloud is at (x, y): rounded billows above, a flatter foot, broken at the edges."""
    best = 0.0
    for cx, cy, hw, hh in clouds:
        dy = (y - cy) / (hh * (1.0 if y < cy else 0.6))
        dx = (x - cx) / hw
        r = dx * dx + dy * dy + 0.35 * math.sin(x / 1.9 + cy) * (0.5 + abs(dy)) * 0.5
        best = max(best, 1.3 - r)
    return max(0.0, min(1.0, best))


def build_sky(pl):
    area = [(x, y) for y in range(N) for x in range(N) if y <= pl.foot + 2]
    cut = pk.strokes(pk.lanes(area, lambda x, y: -0.12 + 0.2 * math.sin(x / 9 + y / 5)), (2, 5), 5)
    groups = {}
    for p in area:
        groups.setdefault(cut[p], []).append(p)
    return [(px, sum(p[0] for p in px) / len(px), sum(p[1] for p in px) / len(px), noise(s, 0, 7))
            for s, px in sorted(groups.items())]


DRIFT = 9.0     # px the clouds slide in a loop


def cover(pl, x, y, u):
    """The clouds slid DRIFT * u px along. As they go they dissolve into the same clouds a loop
    behind, so that at u = 1 everything is where it was at 0."""
    w = ease((u - 0.2) / 0.6)
    c = 0.0
    if w < 1:
        c += (1 - w) * puff(pl.clouds, x - DRIFT * u, y)
    if w > 0:
        c += w * puff(pl.clouds, x - DRIFT * (u - 1), y)
    return c


def sky(pl, t):
    f = {}
    u = t / FRAMES
    for px, cx, cy, grain in SKIES[pl.art]:
        share = 1.0
        if not pl.art:      # on the face, how much of the moving clouds shows here: none by the clock
            share = ease(max(9 - cx, cx - 55, cy - 27.5, 0) / 5)
        c = share * cover(pl, cx, cy, u) + 0.25 * (grain - 0.5)
        tone = (1.6 if pl.art else 3.0) + (6.6 if pl.art else 5.0) * min(1.0, cy / pl.foot) + 1.0 * (grain - 0.5) * (1 if pl.art else 0.6)
        colour = pt(SKY, q(tone))
        faint = puff(pl.shared_clouds, cx, cy) if not pl.art else 0
        if faint > 0.3:
            colour = mix(colour, pt(CLOUD, 8), 0.25)
        if c > 0.2:
            below = share * cover(pl, cx, cy + 2.2, u)
            ct = 7.6 + 2.0 * min(1.0, c) + 1.2 * (grain - 0.5)
            if below < c - 0.3:
                ct = 4.6 + 1.6 * grain      # the cloud's shaded foot
            cloud = pt(CLOUD, q(ct))
            colour = mix(colour, cloud, 0.5 if c < 0.36 else 1.0)
        for p in px:
            f[p] = colour
    return f


# ---- the far side: trees, the house and the meadow

def build_far(pl):
    f = {}
    for x in range(N):
        for y in range(N):
            best = None
            for i, (cx, hw, top) in enumerate(pl.trees):
                if abs(x - cx) > hw:
                    continue
                edge = top + (pl.foot - top) * (1 - math.sqrt(1 - ((x - cx) / hw) ** 2)) * 0.9 \
                    + 0.8 * (noise(x, i, 31) - 0.5)
                if y >= edge and (best is None or top < best[0]):
                    best = (top, (y - edge) / max(1.0, pl.foot - edge), (x - cx) / hw, i)
            if y >= pl.foot - 2 - round(noise(x // 2, 3, 5)) and best is None:
                best = (pl.foot - 2, 0.4, 0, 9)     # a low hedge joins them
            if best and y <= pl.foot:
                _, d, side, i = best
                tone = 5.0 - 3.6 * d - 1.2 * side + 2.6 * (noise(x // 2, y, 12) - 0.5)
                colour = pt(TREE, q(max(0.5, tone)))
                far = 0.12 + 0.22 * (x / 63)        # the trees to the right are further off and bluer
                f[(x, y)] = mix(colour, '#8CAAC0', round(far * 10) / 10)
    for x in range(N):      # the meadow's far edge runs a little up and down under the trees
        if noise(x // 3, 8, 17) > 0.55 or pl.house[0] - 1 <= x <= pl.house[0] + 7:
            f[(x, pl.foot)] = pt(STRAW, 6.5)
    f.update(pk.sprite(['..cc...', '.rrrrr.', 'rrrrrrr', 'wwwwwwv', 'wkwwdwv', 'wwwwdwv'],
                       {'c': '#B8725C', 'r': '#C08468', 'w': '#FFF6DC', 'v': '#CFCAC8', 'k': '#6C7890', 'd': '#8C7468'}, *pl.house))
    return f


def build_grass(pl):
    """The bank and the meadow, still: {(x, y): (tone, grain, how much bank)}. Upright dabs near
    us, level ones far off."""
    area = [(x, y) for x in range(N) for y in range(N) if y >= min(pl.foot + 1, pl.crest(x))]

    def lie(x, y):
        return -math.pi / 2 * ease(0.25 + 1.6 * pl.depth(y)) + 0.35 + 0.3 * math.sin(x / 4.0 + y / 3.0)
    cut = pk.strokes(pk.lanes(area, lie), (2, 4), 9)
    out = {}
    for x, y in area:
        g = noise(cut[(x, y)], 2, 13)
        d = pl.depth(y)
        near = y >= pl.crest(x)
        share = pl.bank(x, y) if near else 0.0
        if not near:
            tone = 7.6 + 1.4 * (g - 0.5)        # the sunlit meadow beyond the bank
        else:
            tone = 5.8 - 1.2 * d + 3.2 * (g - 0.5) + 1.1 * math.sin(x / 5.0 - y / 3.1 + 1.5 * math.sin(x / 11.0))
            if y < pl.crest(x) + 1.2:
                tone += 1.0
        out[(x, y)] = (tone, g, share)
    return out


def grass_colour(cell, lit):
    tone, g, share = cell
    tone = q(tone + lit)
    # between bank and meadow the dabs are of one or the other, not a blend
    over = share - (0.15 + 0.7 * g)
    if abs(over) < 0.22 and share > 0:
        return mix(pt(BANK, tone), pt(STRAW, tone), 0.5 if over < 0 else 0.25)
    return pt(BANK, tone) if over > 0 else pt(STRAW, tone + 0.5)


def grass(pl, t):
    base = GRASS[pl.art]
    f = {}
    for (x, y), cell in base.items():
        d = pl.depth(y)
        near = y >= pl.crest(x)
        w = wave(x - 0.45 * (y - pl.foot), t) if near else 0.0
        s = round((0.7 + 1.1 * d) * w)
        src = base.get((max(0, x - s), y), cell)
        f[(x, y)] = grass_colour(src, 1.5 * w)
    return f


# ---- the poppies

HEADS = {       # cupped flowers seen from the side and a little above; no two petals make a cross
    'A': ['..lll.l.', '.lrrdlrr', 'lrrrkkrd', 'lrrkkkrd', '.rrrrrd.', '..rrdd..'],
    'B': ['.ll.ll.', 'lrrdrrr', 'lrkkrrd', '.rkkrdd', '..rdd..'],
    'C': ['.ll.l.', 'lrrdrr', 'lrrkkd', '.rrkd.'],
    'D': ['.ll.r', 'lrdrd', 'rrkrd', '.rdd.'],
    'e': ['.lr.', 'lrrd', '.rkd'],
    'f': ['lr.', 'rrd', '.dd'],
    'g': ['lrr', '.rd'],
    'h': ['lr', 'rd'],
    'i': ['lr'],
    'j': ['r'],
}
# the few in front, placed by hand: (kind, x, y of the head's top left, length of stalk)
FRONT = {True: [('A', 4, 53, 5), ('B', 18, 55, 4), ('C', 31, 56, 4), ('D', 13, 47, 4), ('D', 25, 49, 4), ('D', 1, 46, 4),
                ('D', 41, 58, 3)],
         False: [('A', 5, 54, 4), ('B', 20, 56, 3), ('C', 33, 57, 3), ('D', 13, 50, 3), ('D', 26, 52, 3), ('D', 1, 49, 3)]}


def soft(x, y, k):
    """Noise that changes smoothly from place to place."""
    i, j = math.floor(x), math.floor(y)
    u, v = ease(x - i), ease(y - j)
    return (noise(i, j, k) * (1 - u) + noise(i + 1, j, k) * u) * (1 - v) \
        + (noise(i, j + 1, k) * (1 - u) + noise(i + 1, j + 1, k) * u) * v


def build_poppies(pl):
    """Every poppy from the top of the bank to its foot: (kind, x, y, stalk, how near)."""
    out, taken = [], set()
    for kind, x, y, stalk in FRONT[pl.art]:
        out.append((kind, x, y, stalk, 1.0))
        rows = HEADS[kind]
        taken |= {(i, j) for i in range(x - 2, x + len(rows[0]) + 2) for j in range(y - 1, y + len(rows) + 1)}
    for y in range(N - 3):
        for x in range(-1, N):
            if y < pl.crest(x) + 0.5:
                continue
            d = pl.depth(y)
            b = pl.bank(x, y)
            # clumps: patches of many and gaps of grass, both larger towards us
            size = 3.0 + 7 * d
            clump = ease((soft(x / size + 0.5 * y / size, y / (0.55 * size), 41) - 0.36) / 0.3)
            want = (0.8 - 0.62 * d ** 0.6) * (0.04 + 1.1 * clump) * b ** 2 + (0.005 if b < 0.2 else 0)
            fx, fy = pl.figures
            if fx - 3 < x < fx + 17 and fy - 2 < y < fy + 11:
                continue        # the two in the meadow stand clear
            if noise(x, y, 23) > want:
                continue
            pick = d + 0.42 * (noise(x, y, 29) - 0.5)
            kind = 'j' if pick < 0.06 else 'i' if pick < 0.2 else 'h' if pick < 0.36 else 'g' if pick < 0.5 else \
                'f' if pick < 0.68 else 'e'
            rows = HEADS[kind]
            cells = {(x + i, y + j) for j, r in enumerate(rows) for i, ch in enumerate(r) if ch != '.'}
            if cells & taken:
                continue
            # within a clump they touch at the sides; nearer, a row of grass lies between
            taken |= {(cx, cy + j) for cx, cy in cells for j in range(-(d > 0.25), 1 + (d > 0.25))}
            out.append((kind, x, y, 2 if d > 0.5 else 0, d))
    return sorted(out, key=lambda p: p[2] + len(HEADS[p[0]]))


def poppies(pl, t):
    f = {}
    for kind, x, y, stalk, d in POPPIES[pl.art]:
        rows = HEADS[kind]
        wide, tall = len(rows[0]), len(rows)
        nod = round((0.75 + 1.3 * d) * wave(x - 0.45 * (y - pl.foot), t))
        for j in range(stalk):
            p = (x + wide // 2 + round(nod * (1 - (j + 1) / (stalk + 1))), y + tall + j)
            f[p] = pt(BANK, 1.5 if j < 2 else 2.5)
        share = round(min(1.0, d * 2.4) * 4) / 4
        for p, ch in pk.sprite(rows, {c: c for c in 'lrdk'}, x + nod, y).items():
            colour = mix(FAR[ch], POPPY[ch], share)
            # each flower has its own value: some turned to the light, some in shade
            own = int(3 * noise(x, y, 37))
            if d < 1 and own != 1:
                colour = mix(colour, '#FF9C70' if own else '#A02028', 0.3)
            f[p] = colour
    return f


# petals that lift off in the breeze: (where from, when, the height they reach). Two rise past the
# trees and one skims the grass, so that none crosses the two in the meadow.
PETALS = {True: [((13, 46), 13.0, 21), ((24, 52), 17.5, 29), ((30, 54), 17.0, 52)],
          False: [((15, 49), 13.0, 30), ((25, 53), 17.5, 36), ((31, 56), 17.0, 57)]}


def petals(pl, t):
    f = {}
    for i, ((x, y), start, to) in enumerate(PETALS[pl.art]):
        u = (t - start) / 18.0
        if not 0 < u < 1:
            continue
        px = x + (67 - x) * u       # off the right-hand edge
        py = y + (to - y) * ease(1.7 * u) + 1.1 * math.sin(8 * u + i)
        a = (math.floor(px + 0.5), math.floor(py + 0.5))
        f[a] = '#F4503A'
        f[(a[0] + 1, a[1] - (1 if math.sin(9 * u + 2 * i) > 0 else 0))] = '#FF8E6C'
    return f


# ---- the two in the grass

ADULT = ['.tt..',
         'tttt.',
         '.ss..',
         '.ww..',
         'wwww.',
         'wwwvs',
         'swwv.',
         '.bbb.',
         '.bbb.',
         '.bbb.',
         '.bbb.']
CHILD = ['.tt',
         'ttt',
         '.s.',
         'ccc',
         'ccc',
         'ccc',
         'ccc']
LEGEND = {'t': '#C89048', 's': '#A87058', 'w': '#FCFAF0', 'v': '#C8D0E0', 'b': '#3E5890', 'c': '#5C88BC'}


def figures(pl, t, ground):
    """The adult strolls a pixel with the breeze; the child runs a few steps after the petals and
    comes back. The grass stands in front of their feet."""
    x, y = pl.figures
    a = round(1.0 * swell(t, 16, 21, 33, 39))
    c = round(4.0 * swell(t, 17, 25, 30, 42))
    f = {}
    for rows, x0, y0, leg in ((ADULT, x + a, y, 1), (CHILD, x + 7 + c, y + 5, 0)):
        f.update(pk.sprite(rows, LEGEND, x0, y0))
        foot = y0 + len(rows) - 1
        for i in range(x0, x0 + len(rows[0])):
            for j in range(foot - (i - x0 + leg) % 2, foot + 1):
                if (i, j) in ground:
                    f[(i, j)] = ground[(i, j)]
    return f


PLACES = {art: Place(art) for art in (False, True)}
SKIES = {art: build_sky(p) for art, p in PLACES.items()}
FARS = {art: build_far(p) for art, p in PLACES.items()}
GRASS = {art: build_grass(p) for art, p in PLACES.items()}
POPPIES = {art: build_poppies(p) for art, p in PLACES.items()}


def picture(k, art):
    pl = PLACES[art]
    t = beat(k)
    f = sky(pl, t)
    pk.lay(f, FARS[art])
    ground = grass(pl, t)
    pk.lay(f, ground, figures(pl, t, ground), poppies(pl, t), petals(pl, t))
    return f


STILL = picture(0, False)


def frame(k, art):
    """Frame k. On the face what lies beside the clock keeps frame 0's dabs."""
    f = picture(k, art)
    if not art:
        f.update({p: c for p, c in STILL.items() if near_calm(*p)})
    return f


if __name__ == '__main__':
    problems, code = pk.build(SLUG, frame, META, ground='light', n=FRAMES, speed_ms=SPEED)
    for version in ('face', 'art'):
        pk.key_frames(SLUG, MOMENTS, version)
        pk.every_frame(SLUG, version)
    pk.panel_view(SLUG, MOMENTS)
    pk.finish(problems, code)
