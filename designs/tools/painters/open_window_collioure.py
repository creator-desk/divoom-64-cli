"""open-window-collioure: Open Window, Collioure, the sixth picture of Artists III: Summer Light.

After Henri Matisse, Open Window, Collioure (1905), drawn by us from the painting's composition:
never copied, traced or sampled.

The picture. We look from inside a room through a tall window. Its two glazed doors stand open
inward, one on each side, seen at a slant, so that their rails run on a slope from the hinge to
the nearer, taller free edge; each rail meets the stiles in a T and changes colour along its
length, so nothing makes a cross. The left door's panes reflect rose, orange and violet in a
cobalt frame; the right door's emerald, turquoise and cobalt in a vermilion frame. Round the
window the wall is painted in bold planes: emerald on the left, violet-pink and cobalt on the
right, and a pale pink curtain hangs at the left edge. On the sill stand pots of flowering plants,
and a vine with dabs of green, red and pink climbs the jambs. Through the opening a harbour of
blue, pink and orange dabs carries small fishing boats in vermilion, emerald, cobalt and yellow,
their masts standing up bare with no yards, under a sky of pink and pale turquoise. Every colour
is pure and set beside the next in short dabs and flat planes, never shaded with grey; outlines
are coloured strokes, never black.

Face and art. The art version has the whole window, its top under a violet lintel. On the face
the opening runs off the top edge, the clock and the date stand on the still sky, the doors rise
in the side columns, and the boats' masts reach no higher than row 28.

The loop, 48 frames at 200 ms, on the shared three-frame beat. Frame 0 is the painting as it is
known. A warm sea breeze comes in: the dabs of colour on the water shift like ripples, the boats
rock and their masts tilt, a red flower on the sill nods, the doors swing a little wider and a
slide of reflected light runs down their panes, and the curtain lifts into the room. The breeze
passes and everything returns to where the loop began.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painters_kit as pk  # noqa: E402
from painters_kit import N, noise, mix, near_calm, ease, swell  # noqa: E402

SLUG = 'open-window-collioure'
FRAMES, SPEED = 48, 200
MOMENTS = (0, 9, 15, 19, 23, 27, 32, 40)      # frame 0, the breeze on the water, the swing, the lift, settling
META = {"title": "Open Window, Collioure", "category": "creative",
        "description": "After Henri Matisse, Open Window, Collioure (1905). A warm sea breeze rocks the boats in the "
                       "harbour, ripples the dabs of colour on the water, swings the open doors and lifts the curtain. "
                       "#matisse #fauvism #pixelart"}

# ---- Matisse's pure colours, each in a few close steps (dark to light); never shaded with grey

EMERALD = ['#0C7058', '#128A62', '#1CA06C', '#34B87C']
TEAL = ['#0E7E86', '#1C98A0']
COBALT = ['#1C2E98', '#2444B8', '#3462D4', '#4C80E4']
VIOLET = ['#4A2280', '#6A2E9E', '#8440B6', '#9C5ACA']
MAGENTA = ['#B23C86', '#C8509A', '#DC6CAC', '#EC8CC0']
ROSE = ['#E06A8E', '#EE86A2', '#F6A4B8', '#FAC0CC']
VERMILION = ['#C8281C', '#E03C20', '#F05A2C']
ORANGE = ['#E8741C', '#F4922C', '#F8B048', '#FCCC6C']
YELLOW = ['#F4C824', '#FCE064', '#FFF0A0']
TURQ = ['#5CC4C4', '#88DCD4', '#ACEADE', '#CCF4EA']
PINK = ['#F2AEC0', '#F6C2CE', '#FAD4DA', '#FDE4E6']
LILAC = ['#C8A8E0', '#DCC4EC', '#ECDAF4']
LEAF = ['#146A34', '#1E8A3C', '#38A846', '#68C450']
CURTAIN = ['#E2A0B8', '#F0BCCC', '#F8D4DE', '#FFEAEE']
MAST = '#3A1E74'


def pick(colours, u):
    """One of a list of colours, by a number 0 to 1."""
    return colours[min(len(colours) - 1, int(u * len(colours)))]


# ---- time: the shared three-frame beat, two frames that may change and one that holds

def beat(k):
    return 1.5 * (k // 3 * 2 + min(k % 3, 1))


def water_wind(t):
    return swell(t, 5, 13, 22, 34)


def boat_wind(t):
    return swell(t, 7, 15, 24, 36)


def door_wind(t):
    return swell(t, 11, 19, 25, 37)


def curtain_wind(t):
    return swell(t, 11, 19, 25, 38)


def nod(t):
    return swell(t, 13, 17, 21, 27)


# ---- where things are: face and art

class Place:
    def __init__(self, art):
        self.art = art
        if art:
            self.top, self.sill, self.left, self.right, self.horizon = 5, 48, 19, 44, 21
            # each door: hinge column, its top and bottom there; free column, its top and bottom
            self.doors = [(18, 5, 47, 8, 2, 52), (45, 5, 47, 55, 2, 52)]
            self.curtain = (4, 44)          # width at rest, hem row
            # boats: left column, waterline, length, hull, stripe, mast height, mast column, phase
            self.boats = [(19, 31, 9, VERMILION[1], YELLOW[1], 14, 4, 0.0),
                          (29, 25, 7, EMERALD[2], PINK[3], 10, 3, 1.9),
                          (34, 36, 9, VIOLET[2], ORANGE[2], 15, 4, 3.6),
                          (23, 40, 8, YELLOW[0], VERMILION[1], 7, 6, 5.0)]
            self.pots = [(20, 4, 'L'), (32, 4, 'N'), (40, 4, 'R')]
            self.lintel = 4
        else:
            self.top, self.sill, self.left, self.right, self.horizon = 0, 51, 13, 50, 26
            self.doors = [(12, -1, 50, 6, -4, 55), (51, -1, 50, 57, -4, 55)]
            self.curtain = (4, 47)
            self.boats = [(15, 40, 9, VERMILION[1], YELLOW[1], 11, 4, 0.0),
                          (27, 35, 7, EMERALD[2], PINK[3], 6, 3, 1.9),
                          (33, 44, 10, VIOLET[2], ORANGE[2], 14, 4, 3.6),
                          (40, 38, 8, YELLOW[0], VERMILION[1], 9, 3, 5.0)]
            self.pots = [(14, 4, 'L'), (31, 4, 'N'), (45, 4, 'R')]
            self.lintel = None


PLACES = {art: Place(art) for art in (False, True)}


# ---- the wall: bold flat planes in short strokes of two or three close tones

def wall_plane(pl, x, y):
    """Which plane of the wall a pixel lies on."""
    if pl.art and y <= pl.lintel:
        if x < 9 + y // 2:
            return 'emerald'
        return 'violet' if x < 50 - y // 2 else 'magenta'
    if y >= pl.sill + 5:
        edge = 27 - 0.6 * (y - pl.sill)            # the planes meet on a slant below the sill
        if x < edge:
            return 'emerald'
        return 'cobalt' if x > 56 + 0.4 * (y - pl.sill) else 'magenta'
    if x < pl.left:
        return 'teal' if x < 2 and y > 30 else 'emerald'
    if x > 60 and y > 20:
        return 'cobalt'
    return 'magenta'


PLANE_TONES = {'emerald': EMERALD[1:], 'teal': TEAL + [EMERALD[1]], 'violet': VIOLET[1:],
               'magenta': MAGENTA[:3] + [VIOLET[3]], 'cobalt': COBALT[1:]}


def build_wall(pl):
    area = [(x, y) for y in range(N) for x in range(N)]
    cut = pk.strokes(pk.lanes(area, lambda x, y: -math.pi / 2 + 0.35 + 0.15 * math.sin(x / 5.0)), (3, 6), 4)
    out = {}
    for p in area:
        tones = PLANE_TONES[wall_plane(pl, *p)]
        g = noise(cut[p], 0, 13)
        out[p] = tones[0] if g < 0.2 else tones[1] if g < 0.75 else tones[2] if g < 0.94 else tones[-1]
    return out


# ---- the view: sky and water in broken horizontal dabs

def dab_rows(seed, lengths, x0=-8, x1=N + 8):
    """Each row cut into dabs: {(x, y): dab number} for x0 <= x < x1, every row its own places."""
    out = {}
    for y in range(N):
        x, number = x0 - int(noise(y, 5, seed) * lengths[1]), 0
        while x < x1:
            n = lengths[0] + int(noise(x, y, seed) * (lengths[1] - lengths[0] + 1))
            for i in range(x, x + n):
                out[(i, y)] = number * 97 + y
            number, x = number + 1, x + n
    return out


SKY_DABS = dab_rows(3, (4, 9))
SEA_DABS = dab_rows(8, (2, 4))


def sky_colour(pl, x, y):
    u = (y - pl.top) / max(1, pl.horizon - pl.top)
    g = noise(SKY_DABS[(x, y)], 1, 6)
    if u < 0.4:
        band = [TURQ[3], TURQ[2], TURQ[3], LILAC[2]]
    elif u < 0.72:
        band = [PINK[3], LILAC[2], PINK[2], TURQ[3]]
    else:
        band = [PINK[2], PINK[1], ORANGE[3], PINK[3]]
    return band[0] if g < 0.45 else band[1] if g < 0.75 else band[2] if g < 0.92 else band[3]


def sea_colour(pl, x, y):
    u = (y - pl.horizon) / max(1, pl.sill - pl.horizon)
    g = noise(SEA_DABS[(x + y % 2, y // 2)], 2, 9)     # dabs two rows high, leaning
    if y == pl.horizon:
        return pick([LILAC[0], MAGENTA[3], LILAC[0]], g)
    if u < 0.3:
        return pick([ROSE[2], ROSE[2], PINK[1], LILAC[0], ORANGE[2]], g)
    if u < 0.62:
        return pick([ROSE[1], ROSE[1], COBALT[3], PINK[1], ORANGE[1]], g)
    return pick([COBALT[2], COBALT[2], TURQ[0], ROSE[1], COBALT[3], ORANGE[1]], g)


def ripple(pl, y, t):
    """How far a row of the water's dabs has slid, in px: once each way in the breeze."""
    u = (y - pl.horizon) / max(1, pl.sill - pl.horizon)
    s = (0.7 + 0.9 * u) * water_wind(t) * math.sin(2 * math.pi * (t - 5) / 9.0 + 1.3 * (y // 2))
    return int(math.floor(s + 0.5))


def view(pl, t, f):
    for y in range(max(0, pl.top), pl.sill):
        for x in range(pl.left, pl.right + 1):
            if y < pl.horizon:
                f[(x, y)] = sky_colour(pl, x, y)
            else:
                f[(x, y)] = sea_colour(pl, x - ripple(pl, y, t), y)


# ---- the boats: small hulls of pure colour, bare masts that rock with them

def boats(pl, t, f):
    w = boat_wind(t)
    for x0, wl, length, hull, stripe, height, mast_at, phase in pl.boats:
        tilt = 0.22 * w * math.sin(2 * math.pi * (t - 7) / 10.0 + phase)
        mid = (length - 1) / 2

        def lift(i):
            return int(math.floor(tilt * (i - mid) + 0.5))
        keel = COBALT[0] if hull == VIOLET[2] else VIOLET[1]
        # a broken reflection under the hull in its own pure colour, then the hull: stripe, body,
        # a deep keel stroke
        for i in range(2, length - 2):
            if noise(x0 + i, wl, 31) > 0.45:
                f[(x0 + i, wl + 2)] = hull
        for i in range(length):
            bow = i == length - 1
            f[(x0 + i, wl - 1 - bow - lift(i))] = stripe              # the gunwale, lit, rising at the bow
            if i < length - 1:
                f[(x0 + i, wl - lift(i))] = hull
            if 1 <= i <= length - 3:
                f[(x0 + i, wl + 1 - lift(i))] = keel  # the keel, a deeper stroke
        f[(x0 + length - 1, wl - 1 - lift(length - 1))] = hull         # the stem under the raised bow
        f[(x0 + length, wl - 2 - lift(length - 1))] = stripe          # the bow's point
        # the mast: bare, no yard; its top leans with the hull
        bx, by = x0 + mast_at, wl - 2 - lift(mast_at)
        lean = max(-1, min(1, int(math.floor(-tilt * height * 0.9 + 0.5))))
        for x, y in pk.line(bx, by, bx + lean, by - height + 1):
            f[(x, y)] = MAST


# ---- the sill, the pots and the vine

def pot(f, x0, w, y_sill):
    """A terracotta pot standing on the sill: a lit rim, a body that narrows, a coloured outline."""
    for j in range(4):
        y = y_sill - 4 + j
        inset = 0 if j == 0 else (j + 1) // 2
        for x in range(x0 + inset, x0 + w - inset):
            c = ORANGE[2] if j == 0 else ORANGE[0] if x > x0 + w // 2 else ORANGE[1]
            if j > 0 and x == x0 + w - inset - 1:
                c = VERMILION[0]
            f[(x, y)] = c


def leaves(f, cx, cy, spread, seed, flowers):
    """A clump of leaf dabs, two px each, with flower dabs of two or more px among them."""
    for i in range(14):
        a = noise(i, seed, 2) * 2 * math.pi
        r = spread * math.sqrt(noise(i, seed, 3))
        x, y = round(cx + r * math.cos(a)), round(cy + 0.6 * r * math.sin(a))
        c = pick(LEAF, noise(i, seed, 4))
        f[(x, y)] = c
        f[(x + 1, y)] = LEAF[1] if c != LEAF[1] else LEAF[2]
    for x, y, c in flowers:
        f[(x, y)], f[(x + 1, y)] = c[0], c[1]
        f[(x, y + 1)] = c[1]


def vine(f, x, y_from, y_to, way, seed):
    """A vine up a jamb: a wandering green stem with leaf dabs that lean up and out, and a few
    flower dabs, each at its own height."""
    y = y_from
    stem = {}
    for yy in range(y_to, y_from + 1):
        stem[yy] = x + round(0.9 * math.sin(yy / 3.1 + seed))
        f[(stem[yy], yy)] = LEAF[0] if yy % 2 else LEAF[1]
    side = 1
    while y > y_to + 1:
        sx = stem[y]
        reach = 1 + (noise(y, seed, 6) > 0.5)
        lean = way * side if side > 0 else -way
        f[(sx + lean, y)] = LEAF[2]
        f[(sx + lean * 2, y - 1)] = LEAF[3] if noise(y, seed, 5) > 0.4 else LEAF[2]
        if reach > 1:
            f[(sx + lean, y - 1)] = LEAF[1]
        if noise(y, seed, 8) > 0.6:
            col = (VERMILION[1], VERMILION[2]) if noise(y, seed, 9) > 0.45 else (ROSE[0], ROSE[2])
            fx = sx + (2 if lean > 0 else -3)
            f[(fx, y - 2)], f[(fx + 1, y - 2)] = col[1], col[0]
            f[(fx, y - 1)], f[(fx + 1, y - 1)] = col[0], col[0]
        side = -side
        y -= 2 + int(noise(y, seed, 7) * 2)


def sill_and_plants(pl, t, f):
    s = pl.sill
    for x in range(pl.left - 1, pl.right + 2):
        f[(x, s)] = ORANGE[3] if noise(x // 3, s, 7) > 0.35 else YELLOW[1]
        for y in range(s + 1, s + 5):
            g = noise(x // 3 + y, y, 5)
            f[(x, y)] = ORANGE[1] if g < 0.45 else ORANGE[0] if g < 0.8 else VERMILION[2]
        f[(x, s + 4)] = VERMILION[0] if noise(x // 2, 9, 3) > 0.3 else MAGENTA[0]
    lean = int(math.floor(1.6 * nod(t) + 0.5))
    for x0, w, kind in pl.pots:
        mid = x0 + w // 2
        if kind == 'L':
            vine(f, pl.left, s - 5, pl.horizon + 2, 1, 1)
            leaves(f, mid, s - 6, 3.2, 11, [(x0, s - 8, (VERMILION[1], VERMILION[2])), (mid + 1, s - 9, (ROSE[1], ROSE[3]))])
        elif kind == 'R':
            vine(f, pl.right, s - 5, pl.horizon + 3, -1, 4)
            leaves(f, mid, s - 6, 3.2, 17, [(x0 + 2, s - 8, (ROSE[0], ROSE[2])), (x0 - 1, s - 6, (VERMILION[1], VERMILION[2]))])
        elif kind == 'F':
            leaves(f, mid, s - 6, 2.4, 23, [(mid - 1, s - 8, (MAGENTA[1], PINK[1])), (mid + 1, s - 6, (YELLOW[0], YELLOW[2]))])
        else:
            # the tall red flower that nods in the breeze: a stem, two leaves, a bloom 3 px wide
            leaves(f, mid, s - 5, 2.2, 29, [])
            for j, y in enumerate(range(s - 10, s - 4)):
                bend = lean if j < 2 else 0
                f[(mid + bend, y)] = LEAF[1]
            f[(mid - 1 + lean, s - 12)], f[(mid + lean, s - 12)], f[(mid + 1 + lean, s - 12)] = \
                VERMILION[2], VERMILION[1], VERMILION[2]
            f[(mid - 1 + lean, s - 11)], f[(mid + lean, s - 11)], f[(mid + 1 + lean, s - 11)] = \
                VERMILION[1], YELLOW[1], VERMILION[0]
        pot(f, x0, w, s)


# ---- the doors: glazed, open inward, seen at a slant

DOOR_LOOK = [
    # frame, frame's second colour, panes' reflections, the lower panel, the light that slides
    (COBALT[1], VIOLET[2], [ROSE[1], ORANGE[1], VIOLET[3], ROSE[0], ORANGE[2]], VIOLET[1], YELLOW[2]),
    (VERMILION[1], ORANGE[0], [TURQ[0], EMERALD[2], COBALT[3], TURQ[1], EMERALD[3]], ORANGE[1], TURQ[3]),
]
RAILS = (0.24, 0.47, 0.7)            # where the rails cross the door, as a share of its height
PANEL = 0.82                         # below this the door is a solid panel


def doors(pl, t, f):
    w = door_wind(t)
    slide = -0.25 + 1.5 * ease((t - 11) / 24)          # where the slide of light is, top to bottom
    for side, (hx, ht, hb, fx, ft, fb) in enumerate(pl.doors):
        frame_c, frame_b, panes, panel, light = DOOR_LOOK[side]
        way = -1 if fx < hx else 1
        fx = fx + way * w * 1.6                       # the free edge swings out a little
        span = abs(fx - hx)
        for x in range(min(hx, math.floor(fx + 0.5)), max(hx, math.floor(fx + 0.5)) + 1):
            s = min(1.0, abs(x - hx) / span)          # 0 at the hinge, 1 at the free edge
            top, bot = ht + s * (ft - ht), hb + s * (fb - hb)
            for y in range(math.floor(top + 0.5), math.floor(bot + 0.5) + 1):
                v = (y - top) / (bot - top)
                h = bot - top
                edge = s * span > span - 1.6            # the free stile, 2 px
                if x == hx or edge or y == math.floor(top + 0.5):
                    c = frame_c if (y // 5 + side) % 3 else frame_b
                elif v >= PANEL:
                    c = panel if y < math.floor(bot + 0.5) else frame_c
                    if abs(v - PANEL) * h < 0.6:
                        c = frame_c
                elif any(abs(v - r) * h < 0.5 for r in RAILS):
                    # a rail on the slant, its colour broken along its length
                    c = frame_b if (x + int(v * 10)) % 3 == 0 else frame_c
                else:
                    pane = sum(v > r for r in RAILS)
                    bounds = (0.0,) + RAILS + (PANEL,)
                    pv = (v - bounds[pane]) / (bounds[pane + 1] - bounds[pane])
                    # each pane two flat planes of reflected colour, split on a slant
                    c = panes[pane + 1] if pv > 0.62 - 0.35 * s else panes[pane]
                    # a slide of reflected light, a soft band leaning across the glass
                    d = (v - slide + 0.25 * s) / 0.12
                    lit = w * max(0.0, 1 - d * d) * min(1.0, 0.3 + s)
                    if lit > 0.2:
                        c = mix(c, light, round(min(1.0, lit) * 4) / 5)
                f[(x, y)] = c


# ---- the curtain: pale pink folds at the left edge, which lift into the room in the breeze

def curtain(pl, t, f):
    """Gathered at the rod, wider below, with two rose folds; in the breeze its lower part swings
    out into the room, its folds fan, and its hem lifts, highest at the free corner."""
    w = curtain_wind(t)
    width, hem = pl.curtain
    hem_now = hem - 10 * w
    for y in range(0, hem + 1):
        u = y / hem
        push = w * 5.0 * u ** 1.6
        right = 1.6 + (width - 1.4) * u ** 0.7 + 0.35 * math.sin(y / 3.0) + push + 1.2 * w * u
        edge = math.floor(right + 0.5)
        for x in range(0, edge + 1):
            bottom = hem_now - 3.5 * w * x / max(1.0, right)
            if y > bottom + 0.5:
                continue
            across = x / max(1.0, right)
            tone = 2
            for fold in (0.3, 0.68):
                d = (across - fold) * right
                if -0.5 <= d < 0.5:
                    tone = 0
                elif 0.5 <= d < 1.5:
                    tone = 3
            if x == edge:
                tone = 1
            if y > bottom - 0.5:
                tone = min(tone, 1)                    # the hem, a deeper rose stroke
            f[(x, y)] = CURTAIN[tone]


# ---- the picture

WALLS = {art: build_wall(p) for art, p in PLACES.items()}


def picture(k, art):
    pl = PLACES[art]
    t = beat(k)
    f = dict(WALLS[art])
    if art:
        for x in range(pl.left - 1, pl.right + 2):          # the lintel's lower edge: a vermilion stroke
            f[(x, pl.top - 1)] = VERMILION[1] if (x // 4) % 3 else ORANGE[1]
    view(pl, t, f)
    boats(pl, t, f)
    sill_and_plants(pl, t, f)
    doors(pl, t, f)
    curtain(pl, t, f)
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


STILL = picture(0, False)


def frame(k, art):
    """Frame k. On the face nothing beside the clock moves: there frame 0 holds."""
    f = picture(k, art)
    if not art:
        for p in f:
            if near_calm(*p):
                f[p] = STILL[p]
    return f


if __name__ == '__main__':
    problems, code = pk.build(SLUG, frame, META, ground='light', n=FRAMES, speed_ms=SPEED)
    for version in ('face', 'art'):
        pk.key_frames(SLUG, MOMENTS, version)
        pk.every_frame(SLUG, version)
    pk.panel_view(SLUG, MOMENTS)
    pk.finish(problems, code)
