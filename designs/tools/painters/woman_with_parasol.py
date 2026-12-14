"""woman-with-parasol: Woman with a Parasol, which opens Artists III: Summer Light.

After Claude Monet, Woman with a Parasol (1875), drawn by us from the painting's composition:
never copied, traced or sampled.

The picture. We look up at a woman standing on the crest of a grassy hill against a bright summer
sky of white clouds blown across the blue. She holds a green parasol tilted over her head, its
underside dark and its far rim lit where the sun comes through. The light is behind her, so her
face is in cool shade and her white dress is blue and lilac in its folds, rimmed with light and
warmed with yellow where the grass throws it up. Her long veil streams out to the right in the
wind and her skirt billows the same way. Lower on the hill, behind the crest, a small boy in a
straw hat stands at her side. The grass in front is yellow-green, in quick upright dabs with a
few red and violet flowers, and her shadow lies on it, blue. Everything is short broken dabs of
two or three close tones, the sky in broad slanting ones.

Face and art. The art version has the composition in its true place, her figure tall against the
sky. On the face she stands lower at the right, the parasol over her below the date, and the sky
behind the clock is a calm pale band of the same dabs, held still.

The loop, 48 frames at 200 ms, on the shared three-frame beat. A gust comes over the hill from
the left: a broad bright wave runs across the grass, the veil lifts and streams further out and
flutters, the skirt billows, the parasol tips a pixel (in the art version), and the clouds,
nearly still before, slide by. As it peaks the sun comes clear of a cloud and the rims of light
on her dress and the parasol brighten. Then the gust passes and everything settles back.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painters_kit as pk  # noqa: E402
from painters_kit import N, noise, pt, mix, near_calm, ease, swell  # noqa: E402

SLUG = 'woman-with-parasol'
FRAMES, SPEED = 48, 200
MOMENTS = (0, 12, 16, 20, 24, 28, 33, 40)     # frame 0, the gust coming, at its height, settling
META = {"title": "Woman with a Parasol", "category": "creative",
        "description": "After Claude Monet, Woman with a Parasol (1875). A gust comes over the hill: the grass bends "
                       "in a wave, her veil and skirt lift, and the sun comes out on her dress. #monet #art #pixelart"}

pk.register_ramps({
    'pt_wp_sky': pk.make_ramp(['#3E70BC', '#6496D4', '#94BAE4', '#C4DAEE', '#EDF2F4', '#FFFAE6']),
    'pt_wp_cloud': pk.make_ramp(['#7C88B4', '#A4AECC', '#C8D0E0', '#E8ECEE', '#FFFCF0']),
    'pt_wp_parasol': pk.make_ramp(['#0C2418', '#173C26', '#245830', '#3E7A38', '#7CA448', '#C8D474']),
    'pt_wp_dress': pk.make_ramp(['#3A4A84', '#5A6EAC', '#8696C8', '#B6BEDC', '#ECEAE2', '#FFFCEE']),
    'pt_wp_grass': pk.make_ramp(['#1C3C2C', '#2E5A30', '#527C34', '#88A23C', '#C0C658', '#EEE89C']),
})
SKY, CLOUD, PARASOL, DRESS, GRASS = 'pt_wp_sky', 'pt_wp_cloud', 'pt_wp_parasol', 'pt_wp_dress', 'pt_wp_grass'
SKIN, SKIN_LOW, HAIR, STRAW = '#B49488', '#8C7078', '#4A3634', '#B8A070'
WARM = '#F4E2A0'        # the yellow the grass throws up on the dress


# ---- time: everything moves on the shared three-frame beat, two frames that may change and one that holds

def beat(k):
    """Frame k's time on the beat, 0 to 48."""
    return 1.5 * (k // 3 * 2 + min(k % 3, 1))


def gust(t):
    """How strong the gust is at time t, 0 to 1: quiet at the start and the end of the loop."""
    return swell(t, 8, 20, 25, 38)


def sun(t):
    """How clear of its cloud the sun is: it comes out as the gust peaks."""
    return swell(t, 16, 23, 28, 40)


def drift(t):
    """How far the clouds have slid, in px: 32 a loop, nearly still at the start, fastest in the gust."""
    u = t / FRAMES
    return 32 * (u - 0.155 * math.sin(2 * math.pi * u))


def wave(x, t):
    """The bright wave over the grass, 0 to 1: a broad cosine hump running left to right."""
    at = -34 + (t - 7) * 132 / 30
    d = (x - at) / 24
    return 0.5 + 0.5 * math.cos(math.pi * d) if abs(d) < 1 else 0.0


# ---- where things are

class Place:
    def __init__(self, art):
        self.art = art
        if art:
            # the figure is drawn in the art version's coordinates and placed by (x, y, scale)
            self.fig = (0.0, 0.0, 1.0)
            self.crest = lambda x: 45.5 + 7.5 * (x / 63) ** 1.4 + 0.7 * math.sin(x / 3.3)
            self.boy = (10, 36)
            self.sky_top, self.sky_low = 2.4, 5.2
        else:
            self.fig = (12.0, 22.0, 0.74)
            self.crest = lambda x: 50.5 + 5.0 * (x / 63) ** 1.4 + 0.6 * math.sin(x / 3.3)
            self.boy = (6, 43)
            self.sky_top, self.sky_low = 5.0, 5.6

    def at(self, x, y):
        """A point of the figure, from art coordinates to this version's."""
        ox, oy, s = self.fig
        return (37 + ox + (x - 37) * s, 12 + oy + (y - 12) * s)

    def poly(self, pts):
        return pk.polygon([self.at(x, y) for x, y in pts])


PLACES = {art: Place(art) for art in (False, True)}


# ---- the sky: broad slanting dabs that stay where they are; the clouds change under them

# Big banks of cloud that stand still (x, y, half width, half height, how dense), and thin wisps on a
# band 32 px around that slide by in the gust. All lean up to the right with the wind.
MASSES = {True: [(56, 24, 14, 7, 1.0), (44, 33, 10, 5, 0.9), (8, 31, 13, 5, 0.9), (24, 38, 12, 4, 0.7),
                 (60, 41, 8, 4, 0.8), (6, 15, 8, 3, 0.6), (46, 4, 9, 2.6, 0.5)],
          False: [(32, 12, 30, 9, 0.55), (6, 36, 12, 5, 0.9), (24, 42, 11, 4, 0.8), (60, 33, 8, 6, 0.9),
                  (60, 15, 6, 4, 0.7), (2, 18, 6, 4, 0.6)]}
WISPS = {True: [(4, 9, 8, 1.4), (22, 19, 9, 1.6), (14, 45, 8, 1.4), (27, 28, 6, 1.2)],
         False: [(4, 31, 8, 1.4), (22, 47, 7, 1.3), (14, 39, 6, 1.2)]}


def blob(dx, dy, hw, hh):
    r = (dx / hw) ** 2 + ((dy + 0.2 * dx) / hh) ** 2
    return max(0.0, min(1.0, 1.4 * (1.25 - r) / 1.25))


def cloud(pl, x, y, shift):
    """How much cloud there is at (x, y), 0 to 1, with the wisps slid `shift` px."""
    best = max([d * blob(x - bx, y - by, hw, hh) for bx, by, hw, hh, d in MASSES[pl.art]] + [0.0])
    for bx, by, hw, hh in WISPS[pl.art]:
        best = max(best, 0.8 * blob((x - shift - bx + 16) % 32 - 16, y - by, hw, hh))
    return best


def sky_strokes(pl):
    area = [(x, y) for y in range(N) for x in range(N)]
    cut = pk.strokes(pk.lanes(area, lambda x, y: -0.3 + 0.12 * math.sin(x / 11 + y / 7)), (3, 6), 5)
    groups = {}
    for q, s in cut.items():
        groups.setdefault(s, []).append(q)
    out = []
    for s, px in groups.items():
        cx = sum(q[0] for q in px) / len(px)
        cy = sum(q[1] for q in px) / len(px)
        # on the face, how far the stroke is from the still band behind the clock
        far = 1.0 if pl.art else ease((max(cx - 56, 9 - cx, cy - 28, 0)) / 5)
        out.append((px, cx, cy, noise(s, 0, 7), far))
    return out


def sky(pl, t):
    f = {}
    shift = drift(t)
    lit = sun(t)
    for px, cx, cy, grain, far in STROKES[pl.art]:
        c = cloud(pl, cx, cy, shift)
        if far < 1:     # near the still band on the face the clouds slide less, faded over 5 px
            c = far * c + (1 - far) * cloud(pl, cx, cy, 0.0)
        base = pl.sky_top + (pl.sky_low - pl.sky_top) * min(1.0, cy / 44)
        quiet = not pl.art and cy < 28
        tone = base + (2.4 if quiet else 4.6) * c + (0.7 if quiet else 0.5 + 0.9 * c) * (grain - 0.5)
        if c > 0.3 and cx < 30 and cy < 34:
            tone += 0.6 * lit * c          # the clouds near the sun warm as it comes out
        colour = pt(SKY, round(tone * 2) / 2)
        # the cloud's lower side is cool and lilac
        under = cloud(pl, cx, cy - 2.5, shift if far > 0.5 else 0.0) - c
        if c > 0.3 and under > 0.15 and not quiet:
            colour = mix(colour, pt(CLOUD, 4.4), 0.5)
        for q in px:
            f[q] = colour
    return f


# ---- the parasol

def parasol(pl, t, lean):
    """The parasol, seen from below and tilted over her head: its shaft leans up to the left, so the
    rim runs up to the right. Above the rim the dome's outer cloth faces the sun behind her and
    glows yellow-green in six gores; below it we see into the dark green underside, its ribs
    running out from the hub and the hem dipping between their points. lean: 0 or 1, tipped a
    little further. Returns (pixels, the hub)."""
    hx, hy = pl.at(30.4, 9.6)
    s = pl.fig[2]
    a, h, c = 12.4 * s, 6.4 * s, 3.4 * s
    ang = math.radians(-24 - 5 * lean)
    co, si = math.cos(ang), math.sin(ang)
    lit = sun(t)
    f = {}
    for y in range(N):
        for x in range(N):
            dx, dy = x - hx, y - hy
            u = (dx * co + dy * si) / a                 # along the rim, -1 to 1, up to the right
            w = dx * si - dy * co                       # along the shaft, towards the top
            if abs(u) >= 1:
                continue
            span = math.sqrt(1 - u * u)
            if 0 <= w <= h * span:
                # the outer cloth: gores from the top down to the rim
                g = (math.asin(max(-1.0, min(1.0, u / math.sqrt(max(1e-6, 1 - (w / h) ** 2))))) / math.pi + 0.5) * 6
                tone = 4.4 - 1.0 * u + (0.9 if int(g) % 2 else 0) - (1.4 if abs(g - round(g)) < 0.12 and 0.3 < g < 5.7 else 0)
                if w > h * span - 1.0:
                    tone = 7.4 - 1.0 * u                 # the lit top edge
                tone += 0.8 * lit
            elif -c * span <= w < 0:
                gore = (u + 1) * 3.5
                between = abs(math.sin(math.pi * gore))
                if w < -c * span + 0.9 * between:
                    continue                             # the hem dips between the rib points
                tone = 2.0 + 0.5 * (int(gore) % 2) - 0.3 * u
                if between < 0.25 + 0.15 * (-w / c):
                    tone = 0.8                           # a rib
                tone += 0.4 * lit
            else:
                continue
            f[(x, y)] = pt(PARASOL, round(tone * 2) / 2)
    # the ferrule at the top
    tip = (hx - (h + 1.2) * si, hy + (h + 1.2) * co * -1)
    f[(math.floor(tip[0] + 0.5), math.floor(tip[1] + 0.5))] = '#4C3C30'
    return f, (hx, hy)


# ---- the woman

def skirt_pts(b):
    """Her skirt's outline in art coordinates; b, 0 to 1: how far the wind lifts it to the right."""
    return [(34.8, 28), (39.2, 28), (41, 33), (42.8 + 0.6 * b, 39), (45 + 1.6 * b, 45), (47.4 + 3 * b, 50 - b),
            (50.5 + 5 * b, 53.5 - 2.5 * b), (48.6 + 4 * b, 55.6 - 1.5 * b), (50 + 4.4 * b, 58.6 - 1.2 * b), (45, 59.6),
            (38, 60.4), (32, 60.4), (28.4, 59.6), (28.8, 54), (30.4, 46), (32.4, 38), (34, 32)]


BODICE = [(34.4, 18.6), (38.4, 18.6), (40.2, 20.4), (40.0, 23), (39.2, 28.4), (34.8, 28.4), (34.2, 23), (33.4, 20.4)]
SLEEVE = [(33, 20), (32, 21), (33, 21), (32, 22), (33, 22), (32, 23), (33, 23), (33, 24)]
WAIST = (37.0, 28.0)


def dress(pl, t, b):
    """Her dress: white in cool blue and lilac shade, pleats that fan out from the waist, a rim of
    light round the edge, and the grass's yellow warming the hem."""
    lit = sun(t)
    s = pl.fig[2]
    skirt = pl.poly(skirt_pts(b))
    bodice = pl.poly(BODICE)
    inside = set(skirt) | set(bodice)
    wx, wy = pl.at(*WAIST)
    out = {}
    for x, y in skirt + bodice:
        u = (y - wy) / (32 * s)                 # 0 at the waist, 1 at the hem
        jitter = noise(DRESS_CUT[pl.art].get((x, y), 0), 1, 31) - 0.5
        if (x, y) in bodice:
            tone = 4.2 + 0.6 * jitter - 0.3 * (x - wx) / s
        else:
            phi = math.atan2(x - wx, max(1.0, y - wy + 6 * s))
            pleat = math.cos(phi * 15 + 0.6)
            tone = 4.0 + 0.4 * u + 1.6 * pleat + 0.6 * jitter + (1.4 if jitter > 0.32 else 0)
        out_l = (x - 1, y) not in inside
        out_r = (x + 1, y) not in inside
        if out_l or ((x, y - 1) not in inside and x <= wx):
            tone = 8.4 + 1.2 * (jitter > -0.2) + 1.2 * lit      # the sun behind her, on her left side
        elif out_r:
            tone = 7.0 + 1.6 * lit
        elif (x - 2, y) not in inside:
            tone += 1.4 + 0.8 * lit
        tone += 0.9 * lit
        c = pt(DRESS, round(tone * 2) / 2)
        if (x, y) in skirt and u > 0.5:
            c = mix(c, WARM, round(5 * min(1.0, (u - 0.5) * 1.8) * (0.4 + 0.6 * (jitter > 0))) / 10)
        out[(x, y)] = c
    return out


def dress_cut(pl):
    area = pl.poly(skirt_pts(1.0)) + pl.poly(skirt_pts(0.0)) + pl.poly(BODICE)
    return pk.strokes(pk.lanes(area, lambda x, y: math.pi / 2 - 0.2), (2, 4), 3)


HEAD = ['..sttt..',
        '.tttttt.',
        'bbbbbbbb',
        '.hhffhh.',
        '.hfffFh.',
        '..ffFFh.',
        '..fFFF..',
        '...nn...']
HEAD_FACE = ['.ttt..',
             'bbbbbb',
             '.hffh.',
             '.fFFh.',
             '..FF..']


def woman(pl, t):
    g = gust(t)
    b = round(4 * (0.35 + 0.65 * g)) / 4
    f = dress(pl, t, b)
    # her arm bent at her side, the hand up at her shoulder on the handle
    if pl.art:
        for x, y in SLEEVE:
            f[(x, y)] = pt(DRESS, 7.0 + sun(t) if x == 32 else 4.4 + 0.6 * sun(t))
        hand = (34, 20)
    else:
        hand = tuple(map(round, pl.at(34.4, 20.4)))
    f[hand] = SKIN
    # head: a face in cool shade, dark hair, a small straw hat
    hx, hy = map(round, pl.at(33.0, 10.8))
    f.update(pk.sprite(HEAD if pl.art else HEAD_FACE,
                       {'t': STRAW, 's': '#DACA98', 'b': '#8C7A58', 'h': HAIR, 'f': SKIN, 'F': SKIN_LOW, 'n': SKIN_LOW},
                       hx, hy))
    return f, hand


def veil(pl, t):
    """The long veil from her hat, streaming out to the right: wide by her head and narrowing, lifted
    and longer in the gust, with a slow ripple running along it. {(x, y): how thick, 0 to 1}."""
    g = gust(t)
    out = {}
    s = pl.fig[2]
    sx, sy = pl.at(39.0, 13.0)
    n = 40
    for i in range(n + 1):
        d = i / n
        reach = (21 + 8 * g) * d * (1 if pl.art else 0.62)
        x = sx + reach
        ripple = math.sin(2 * math.pi * (1.3 * d - t / 9.0))
        y = sy + (1.5 * math.sin(d * 3.4 + 0.2) - (4.4 * g + 0.6) * d ** 1.2 + (0.4 + 0.9 * g) * d * ripple) * s
        w = (1.2 + 3.6 * (1 - d) ** 1.5) * s
        for j in range(-6, 7):
            off = j * 0.5
            if abs(off) <= w / 2:
                q = (math.floor(x + 0.5), math.floor(y + off + 0.5))
                edge = abs(off) / max(0.5, w / 2)
                out[q] = max(out.get(q, 0), (0.9 - 0.35 * d) * (1 - 0.45 * edge))
    return out


# ---- the boy behind the crest

BOY = ['..hhhh..',
       '.hHHHHh.',
       'bbbbbbbb',
       '..ffff..',
       '..fFFf..',
       '...nn...',
       '.wwwwww.',
       'wwwWwwww',
       'wwwWwwwW',
       'wwwwWwwW',
       'wwwwwwwW',
       'wwwwwwwW',
       'wwwwwwwW']
BOY_FACE = ['.hhhh.',
            'bbbbbb',
            '.ffFf.',
            '..nn..',
            'wwwwww',
            'wwWwwW',
            'wwwwwW',
            'wwwwwW',
            'wwwwwW']


def boy(pl):
    rows = BOY if pl.art else BOY_FACE
    return pk.sprite(rows, {'h': STRAW, 'H': '#E0CC98', 'b': '#9C8458', 'f': SKIN, 'F': SKIN_LOW, 'n': SKIN_LOW,
                            'w': pt(DRESS, 5.6), 'W': pt(DRESS, 3.4)}, *pl.boy)


# ---- the grass

def grass_cut(pl):
    area = [(x, y) for y in range(N) for x in range(N) if y >= pl.crest(x)]
    return area, pk.strokes(pk.lanes(area, lambda x, y: -math.pi / 2 + 0.35 + 0.1 * math.sin(x / 5)), (2, 4), 9)


def grass(pl, t, shadow):
    area, cut = GRASS_CUT[pl.art]
    f = {}
    for x, y in area:
        grain = noise(cut[(x, y)], 2, 13)
        depth = (y - pl.crest(x)) / max(1.0, N - pl.crest(x))
        tone = 6.6 - 3.6 * depth + 1.8 * (grain - 0.5)
        if y < pl.crest(x) + 1.5:
            tone += 1.4
        if (x, y) in shadow:
            tone -= 2.0
        w = wave(x - 0.4 * (y - 50), t)
        tone += 1.9 * w
        c = pt(GRASS, round(tone * 2) / 2)
        if (x, y) in shadow:
            c = mix(c, '#3C5C8C', 0.35)
        f[(x, y)] = c
    # flowers: red and violet touches, a pale one or two
    for i, (fx, fy, colour) in enumerate(FLOWERS[pl.art]):
        bend = round(1.0 * wave(fx, t))
        f[(fx + bend, fy)] = colour
        if i % 2 == 0:
            f[(fx + bend + 1, fy)] = mix(colour, '#FFFFFF', 0.2)
    return f


FLOWERS = {True: [(3, 56, '#D04838'), (9, 60, '#8C6CB4'), (16, 55, '#D85C40'), (20, 62, '#E4E0EC'), (45, 62, '#C44038'),
                  (52, 59, '#8C6CB4'), (58, 61, '#D85C40'), (61, 57, '#9C78C0'), (6, 50, '#C44038'), (24, 59, '#9C78C0')],
           False: [(3, 59, '#D04838'), (9, 62, '#8C6CB4'), (18, 60, '#D85C40'), (27, 62, '#9C78C0'), (34, 58, '#C44038'),
                   (60, 61, '#E4E0EC')]}


def her_shadow(pl):
    """Her shadow on the grass, falling towards us and to the left."""
    cx, cy = pl.at(30, 61.5)
    s = pl.fig[2]
    return {(x, y) for y in range(N) for x in range(N)
            if ((x - cx + 0.6 * (y - cy)) / (9 * s)) ** 2 + ((y - cy) / (3.2 * s)) ** 2 <= 1}


STROKES = {art: sky_strokes(p) for art, p in PLACES.items()}
DRESS_CUT = {art: dress_cut(p) for art, p in PLACES.items()}
GRASS_CUT = {art: grass_cut(p) for art, p in PLACES.items()}
SHADOWS = {art: her_shadow(p) for art, p in PLACES.items()}


def picture(k, art):
    pl = PLACES[art]
    t = beat(k)
    f = sky(pl, t)
    # the veil, thin cloth over the sky
    for q, share in veil(pl, t).items():
        if q in f:
            f[q] = mix(f[q], '#C8D8C0', round(min(1.0, share) * 8) / 8)
    pk.lay(f, boy(pl), grass(pl, t, SHADOWS[art]))
    lean = 1 if art and gust(t) > 0.5 else 0
    canopy, top = parasol(pl, t, lean)
    pk.lay(f, canopy)
    body, hand = woman(pl, t)
    # the handle, from the parasol's middle down to her hand
    for q in pk.line(round(top[0] + 0.4 * lean), round(top[1]), *hand)[:-1]:
        f[q] = '#3C2C24'
    pk.lay(f, body)
    return f


STILL = picture(0, False)


def frame(k, art):
    """Frame k. On the face what lies beside the clock keeps frame 0's dabs."""
    f = picture(k, art)
    if not art:
        f.update({q: c for q, c in STILL.items() if near_calm(*q)})
    return f


if __name__ == '__main__':
    problems, code = pk.build(SLUG, frame, META, ground='light', n=FRAMES, speed_ms=SPEED)
    for version in ('face', 'art'):
        pk.key_frames(SLUG, MOMENTS, version)
        pk.every_frame(SLUG, version)
    pk.panel_view(SLUG, MOMENTS)
    pk.finish(problems, code)
