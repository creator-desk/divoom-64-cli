"""grand-isle-pelicans: Grand Isle, a design of the Louisiana series.

The picture. The open Gulf beach at Grand Isle in warm late-afternoon light, seen from the sand looking straight out to
sea. Pale sand runs across the bottom of the panel with a lace of foam at the waterline, and a low dune in its own
shade rises at the near corners, its crest lit, with clumps of dune grass and a few nodding sea oats. Lines of gentle
surf roll in over water that is green-gold near the shore and deepens to blue at the flat, empty horizon. The low sun
stands just off the left edge: its glow warms the sky there and lays a broken gold glitter on the water beneath it.
From the right edge a long wooden fishing pier on tall pilings reaches out into the Gulf, receding in perspective
toward the horizon: weathered grey planks, a plain level rail, rows of pilings that close up with distance, and a small
shelter at its far end. Two tiny anglers stand at its rail with their rods. The sky runs from soft periwinkle overhead
through rose-cream to pale gold at the horizon, with a few soft clouds lit gold beneath. No signs, names, flags,
lettering or oil platforms.

Something alive. A line of five brown pelicans glides in single file along the face of the wave nearest the beach,
wings held level, wingtips almost touching the water: brown-grey bodies and wings with dark tips, pale heads, long
bills tucked along their necks. Each rises a little as it passes over the tallest part of the wave and settles back;
the last one flaps twice to keep up. Behind them the wave breaks from left to right into soft white foam, which rolls
in and runs up the sand in a lace and draws back. The near angler casts; the sea oats nod; the glitter shifts.

The story, once a loop (48 frames at 200 ms), told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the first two pelicans coming in from the left low over the wave,
the wave standing green and unbroken, last wave's wash drawing back on the right. The line glides across the panel
(6 px a pose), the wave peeling into foam behind its last bird; the foam rolls in and runs up the sand; the last
pelican leaves the right edge at pose 21, and a quiet stretch follows while the next swell rises into the place where
the loop began and the first pelican's bill comes back in at the left.

How it is drawn. The sea is a depth coordinate between the horizon and the shore (0 at the horizon, 1 at the shore),
as in `diamond_head_sunset.py`; every swell is a copy of the one before, one loop behind, so the sea joins honestly.
The wave the pelicans ride stands at one depth until its own column's moment to break, which runs from left to right
just behind the last pelican; its foam whitens over several poses (the flash rule) and then rolls shoreward. The pier
is projected from a simple 3-D model (an eye 2 m above the water, the pier 11-14 m to the right, its deck 4.5 m up):
the rail and deck are level bands with no posts above them, and the pilings stand below the deck only, so nothing
makes a cross. The pelicans are fixed hand-drawn sprites (glide, wings up, wings down), never rotated, laid at whole
pixels; neighbours keep four clear columns between them.

The face. The clock and the date sit on the still sky in the series' ink navy and plum. Between x 10 and 54 the pier,
its shelter and the far angler stay below row 28; the casting angler and the pier's near end stand in the right-hand
column. Nothing changes at x 10-54 above row 28.

Ramps: the series' la_ shared ramps (from french_quarter_rain.py), and this design's own: la_isle_sea (the Gulf from
the deep blue horizon to the green-gold shallows), la_isle_glitter, la_isle_foam, la_isle_sand, la_isle_pier (weathered
grey timber), la_isle_pelican and la_isle_grass.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'grand-isle-pelicans'
FRAMES, SPEED = 48, 200
POSES = 32
META = {"title": "Grand Isle", "category": "nature",
        "description": "Brown pelicans glide in a line over the surf at Grand Isle, a long wooden fishing pier "
                       "reaching out into the green-gold Gulf in the late-afternoon light. "
                       "#louisiana #pelicans #pixelart"}

# ---- the Louisiana series' light (shared), and this picture's own materials (la_isle_)

pk.register_ramps({
    'la_sky': pk.make_ramp(['#6E6890', '#948CB0', '#BCAEC4', '#E4C8BC', '#F8DCA8', '#FFF0CC']),
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    'la_dusk': pk.make_ramp(['#160F36', '#2E1C5A', '#58307A', '#8E4A88', '#C86C88', '#F09A80', '#FFC88C']),
    'la_cypress': pk.make_ramp(['#0C1A1A', '#183226', '#2C4C30', '#4E6C38', '#869A4C', '#C4C47C']),
    'la_river': pk.make_ramp(['#1E1418', '#3A2620', '#5E4030', '#8A6444', '#B8905E', '#E2C48C']),
    'la_carnival_purple': pk.make_ramp(['#1E0C34', '#3C1460', '#62228E', '#8A44B4', '#B880D8', '#E4C4F0']),
    'la_carnival_green': pk.make_ramp(['#082418', '#0E4426', '#1A6A34', '#3A9444', '#7CC064', '#C8E8A0']),
    'la_carnival_gold': pk.make_ramp(['#3C2010', '#7A4818', '#BC7E1E', '#E8B430', '#FFDC6A', '#FFF4C0']),
    'la_iron': pk.make_ramp(['#08080E', '#10141C', '#1A2028', '#283038', '#3E4648', '#5C6260']),
    'la_wet': pk.make_ramp(['#0E0C24', '#1A1838', '#2A2850', '#3E3C66', '#5E5A84', '#8E88A8']),
    'la_window': pk.make_ramp(['#4A1E3E', '#93364A', '#D8683E', '#FFA848', '#FFD478', '#FFF4C4']),
    'la_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
})
pk.register_ramps({
    # the Gulf: deep blue at the horizon, teal, green, the green-gold shallows, a pale lit lip
    'la_isle_sea': pk.make_ramp(['#2A3C78', '#2E5486', '#306C8C', '#38848C', '#4A9888', '#68AA84', '#8CBA84',
                                 '#B0C88A', '#D2D89A', '#ECE6B4', '#FFF4D4'], 11),
    # the sun's glitter on the water: teal, pale aqua, cream, gold, never khaki
    'la_isle_glitter': pk.make_ramp(['#4A9890', '#8CC4B0', '#D4E4C0', '#FFE8A8', '#FFF2CC', '#FFFCEC']),
    # foam: aqua-grey in its shade, cream in the light
    'la_isle_foam': pk.make_ramp(['#7AA4A4', '#A4C4BC', '#CCDDD0', '#EAEEDC', '#FFF8E8', '#FFFFF6']),
    # pale sand: mauve in shade, pale gold in the sun
    'la_isle_sand': pk.make_ramp(['#7A6070', '#A8848A', '#CCA894', '#E6C8A4', '#F6DEB8', '#FFF0D4']),
    # weathered grey timber, warm where the low sun strikes it
    'la_isle_pier': pk.make_ramp(['#262230', '#3A3440', '#544A54', '#706462', '#907E74', '#B49C88', '#D8C0A4']),
    # the pelicans' brown-grey plumage, from the dark wingtips to the lit wing coverts
    'la_isle_pelican': pk.make_ramp(['#241C22', '#3E3032', '#5A4842', '#7A6656', '#9C8670', '#C0AA90']),
    # dune grass and sea oats: olive shade to sunlit straw
    'la_isle_grass': pk.make_ramp(['#24321E', '#3C4C28', '#5C6A34', '#848A44', '#B0A85C', '#DCCC88']),
})


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


# ---- each version's layout

ART = dict(
    H=33,                                   # the horizon row; the sea starts on the next
    shore=(55.6, 54.4),                     # the shore's row at the left and right edges
    glow=(-5.0, 27.0, 34.0),                # the low sun just off the left edge, and its glow's reach
    sky=[(0, '#7A7EBA'), (7, '#9088C0'), (14, '#B09ABE'), (20, '#D6B2B8'), (25, '#EEC0AA'), (29, '#FAD4A8'),
         (33, '#FFDEAA'), (63, '#FFDEAA')],
    clouds=[(11.0, 30, 60, 2.6, 1), (5.5, -4, 22, 2.0, 2), (19.0, 44, 70, 1.8, 3), (24.5, -6, 14, 1.6, 4)],
    pier=dict(X=11.0, W=3.6, deck=4.5, cx=32.0, far=110.0, piles=6.0),
    angler=(57, None),                      # the casting angler's column (its row comes from the rail)
    angler2=46,                             # the far angler's column
    birds=dict(x0=14, gap=19, row=39, speed=6.0),
    d_wave=0.58,
)
FACE = dict(
    H=35,
    shore=(57.4, 56.4),
    glow=(-5.0, 29.0, 32.0),
    sky=[(0, '#8E92C8'), (7, '#A49CC8'), (14, '#C4AAC4'), (20, '#E6C4C0'), (26, '#F6CEB0'), (31, '#FCD8A8'),
         (35, '#FFE0AA'), (63, '#FFE0AA')],
    clouds=[(4.0, -4, 9, 1.6, 2), (27.5, -6, 26, 1.6, 5), (9.0, 56, 72, 1.6, 3), (29.0, 40, 70, 1.4, 6)],
    pier=dict(X=14.0, W=3.6, deck=4.5, cx=32.0, far=110.0, piles=6.0),
    angler=(60, None),
    angler2=46,
    birds=dict(x0=14, gap=19, row=41, speed=6.0),
    d_wave=0.58,
)
F_LEN, EYE = 40.0, 2.0                      # the camera: focal length in pixels, eye height in metres


def shore(L, x):
    a, b = L['shore']
    return a + (b - a) * smoothstep(x / 63.0)


def depth(L, x, y):
    return (y + 0.5 - L['H']) / max(1.0, shore(L, x) - L['H'])


def row_of(L, Z, height=0.0):
    """The screen row of a point `height` metres above the water, Z metres out."""
    return L['H'] + F_LEN * (EYE - height) / Z


# ---- the story's timing, in poses

def bird_x(L, i, P):
    """Pelican i's sprite column at pose P (it may be off the panel): the line comes in from the left."""
    B = L['birds']
    return B['x0'] - B['gap'] * i + int(round(B['speed'] * P))


def break_pose(L, x):
    """The pose at which the ridden wave breaks at column x: just behind the last pelican, peeling left to right."""
    B = L['birds']
    last = B['x0'] - B['gap'] * 4            # the last bird's column at pose 0
    return (x - last) / B['speed'] + 2.0


ROLL = 7.0         # poses the white water takes from the break to the sand
RUN = (2.5, 6.5)   # how long after reaching the sand the wash runs up, and then draws back


def D_swell(L, tau):
    """A swell's depth at age tau loops before it arrives at the ridden wave's line (tau <= 0)."""
    return L['d_wave'] * math.exp(1.7 * tau)


def runup(age):
    """How far the wash runs up the sand (0..1), `age` poses after the white water reaches it, and the sheen behind."""
    up = min(smoothstep(age / RUN[0]), 1.0 - smoothstep((age - RUN[0] - 0.5) / RUN[1]))
    wet = min(smoothstep((age - 1.0) / 3.0), 1.0 - smoothstep((age - 5.0) / 8.0))
    return max(0.0, up), max(0.0, wet)


def nod(P):
    """The sea oats nod twice a loop: 0 or 1 px."""
    return 1 if (5 <= P < 9) or (19 <= P < 23) else 0


# ---- sky and clouds

def sky_colour(L, x, y):
    c = pk.stops_colour(L['sky'], y)
    gx, gy, gr = L['glow']
    d = math.hypot(x + 0.5 - gx, (y + 0.5 - gy) * 1.5)
    if d < gr:
        c = mix(c, '#FFEAB4', 0.8 * (1 - d / gr) ** 1.6)
    return c


def clouds(f, L, art):
    """Soft trade-wind clouds: a cream body with a lumpy top, lit gold beneath, thinning out at their ends. On the face
    they keep clear of the clock's space."""
    for cy, x0, x1, thick, seed in L['clouds']:
        for x in range(max(0, x0), min(N, x1 + 1)):
            u = (x - x0) / max(1, x1 - x0)
            env = math.sin(math.pi * min(1.0, max(0.0, u))) ** 0.8
            th = thick * env * (0.5 + 0.9 * vnoise(x, seed, 3.0, 30 + seed))
            foot = cy + 0.8 * (vnoise(x, seed, 6.0, 40 + seed) - 0.5)
            if th < 0.6:
                continue
            for y in range(int(math.floor(foot - th)), int(math.floor(foot)) + 1):
                up = foot - (y + 0.5)
                if not (0 <= y < N) or up > th or up < -0.5:
                    continue
                if not art and 10 <= x <= 54 and y < 27:
                    continue
                if up < 0.6:
                    c, a = '#FFE2A8', 0.85 * min(1.0, th / 1.2)
                elif up < 1.6:
                    c, a = '#FFEEC8', 0.75
                else:
                    c, a = '#F6EEE6', 0.6 * min(1.0, (th - up) / 1.0 + 0.35)
                f[(x, y)] = mix(f[(x, y)], c, max(0.0, min(1.0, a)))


# ---- the sea, its swells and the surf

_GLIT = {}


def glitter_map(L):
    """The sun's glitter on the left: short dashes on one row in two, dense near the horizon under the glow, sparser
    nearer and to the right. {(x, y): (strength, phase)}."""
    if id(L) in _GLIT:
        return _GLIT[id(L)]
    H = L['H']
    out = {}
    for y in range(H + 1, N):
        if (y - H) % 2 == 0:
            continue
        x = int(noise(y, 1, 62) * 3)
        i = 0
        while x < 40:
            i += 1
            ln = 1 + int(noise(i, y, 66) * 2.6)
            z = (y - H) / 14.0
            half = 6.0 + 9.0 * z                                  # the path widens toward us
            w = 1.0 - smoothstep((x + 1 - 0.45 * half) / (0.8 * half))
            if noise(i, y, 63) < 0.85 * w ** 0.8 * (1.0 - 0.35 * min(1.0, z)) and y < shore(L, x) - 2:
                b = w ** 0.6 * (1.0 - 0.4 * min(1.0, z)) * (0.75 + 0.25 * noise(i, y, 67))
                for xx in range(x, min(N, x + ln)):
                    out[(xx, y)] = (b, -xx / 48.0 + 0.3 * noise(i, y, 65))
            x += ln + 1 + int(noise(i, y, 64) * 3)
    _GLIT[id(L)] = out
    return out


def lace(x, y, seed=0):
    """Foam's lacy texture, fixed in place: 0.35..1."""
    return 0.35 + 0.65 * smoothstep((vnoise(x * 0.9, y * 1.6, 1.7, 80 + seed) - 0.25) / 0.5)


def wave_state(L, x, P):
    """The crests over column x at pose P: [(depth, amplitude, lip, foam_head, trail)], plus the white water's run-up
    age in poses (or None). The ridden wave stands at d_wave until its column breaks, then rolls in as white water;
    the swells behind it come in from the horizon, each a loop behind the one before."""
    dw = L['d_wave']
    pb = break_pose(L, x)
    crests = []
    run_age = None
    # the ridden wave (this loop's) and the one before it (last loop's), by their age in poses
    for age in (P, P + POSES):
        if age < pb:
            creep = 0.012 * age / POSES
            crests.append((dw + creep, RIDDEN, 0.18 + 0.3 * smoothstep((age - pb + 5) / 5), 0.0, 0.0))
            continue
        a = age - pb
        b = smoothstep((a + 0.5) / 3.0)                           # the lip whitens over three poses
        if a < ROLL:
            dk = dw + 0.012 * pb / POSES + (1.0 - dw) * (smoothstep(a / ROLL) * 0.5 + 0.5 * a / ROLL)
            fade = 1.0 - 0.3 * smoothstep((a - 3) / 4.0)
            amp = RIDDEN * (1.0 - smoothstep(a / 4.0))
            crests.append((dk, amp, 0.0, b * fade, b * fade))
        else:
            ra = a - ROLL
            if ra < RUN[0] + RUN[1] + 8:
                run_age = ra
    # the swells still coming in
    for k in (1, 2):
        dk = D_swell(L, P / POSES - k)
        grow = smoothstep((dk - 0.3) / (dw - 0.3))                 # it stands up into the ridden wave as it comes
        crests.append((dk, (0.3 + 1.6 * dk) * (1 - grow) + RIDDEN * grow, 0.18 * grow, 0.0, 0.0))
    return crests, run_age


RIDDEN = 3.0       # the ridden wave's height, in ramp steps of light on its face


def sea(f, L, P):
    H = L['H']
    gx, gy, gr = L['glow']
    glit = glitter_map(L)
    t = P / POSES
    for x in range(N):
        S = shore(L, x)
        span = S - H
        crests, _ = wave_state(L, x, P)
        for y in range(H, int(math.ceil(S))):
            d = depth(L, x, y)
            if d >= 1 or y < H:
                continue
            s = 1.4 + 6.6 * d ** 1.1                              # deep blue far, green-gold near
            s += 1.4 * max(0.0, 1 - math.hypot(x - gx, (y - H) * 2.6) / (gr * 1.1)) ** 1.4
            foam = 0.0
            for dk, A, lip, head, trail in crests:
                if dk > 1.02 or dk < 0.02:
                    continue
                delta = (d - dk) * span                           # rows shoreward of this crest (its face)
                sc = max(0.5, min(1.0, span * dk / 12.0))          # far crests are thinner
                u = delta / sc
                if -0.5 <= u < 0.5:
                    s += A * 1.05                                 # the lit lip
                elif 0.5 <= u < 2.2:
                    s += A * 0.75 * (1 - (u - 0.5) / 1.7)          # the face, luminous green under the lip
                elif 2.2 <= u < 4.0:
                    s -= A * 0.7 * math.sin(math.pi * (u - 2.2) / 1.8)   # the trough in front
                elif -2.6 < u < -0.5:
                    s -= A * 0.3 * math.sin(math.pi * (-u - 0.5) / 2.1)  # the back, a little darker
                if lip > 0 and -0.5 <= u < 0.5:
                    foam = max(foam, lip * 0.6 * lace(x, y, 2))
                if head > 0:
                    hd = smoothstep((1.4 - abs(delta - 0.3)) / 0.9)
                    tr = smoothstep((delta + 1.2 + 3.0 * trail) / 1.6) * (delta < -0.3) * 0.75
                    foam = max(foam, head * hd * (0.75 + 0.25 * lace(x, y, 0)), trail * tr * lace(x, y, 1))
            edge = S - (y + 0.5)
            if edge < 1.2:
                foam = max(foam, 0.5 * (1 - edge / 1.2) * lace(x, y, 3))
            c = shade('la_isle_sea', max(0.0, min(10.0, round(s * 4) / 4)))
            gm = glit.get((x, y))
            if gm and foam < 0.2:
                b, ph = gm
                g = b * (0.55 + 0.45 * math.cos(2 * math.pi * (t - ph)))
                if g > 0.08:
                    c = mix(c, shade('la_isle_glitter', 1.5 + 8.5 * g), min(1.0, 0.3 + 0.8 * g))
            if foam > 0.04:
                c = mix(c, shade('la_isle_foam', 2.0 + 8.0 * foam), min(1.0, 0.15 + 0.85 * foam))
            f[(x, y)] = c


def sand(f, L, P):
    """The beach below the shore: damp and darker at the water's edge, pale gold toward us; the white water runs up it
    in a lace and draws back, leaving a glossy sheen that mirrors the sky."""
    H = L['H']
    for x in range(N):
        S = shore(L, x)
        _, age = wave_state(L, x, P)
        up, wet = runup(age) if age is not None else (0.0, 0.0)
        R = 3.6 * (0.75 + 0.45 * vnoise(x * 0.7, 0, 3.0, 93))
        for y in range(int(math.ceil(S)) - 1, N):
            if y + 0.5 < S:
                continue
            below = y + 0.5 - S
            s = 5.6 + 0.15 * below + 0.7 * (vnoise(x * 0.5, y * 1.3, 3.0, 91) - 0.5) + 0.6 * (1 - smoothstep(x / 40))
            if below < 2.2:
                s -= 1.6 * (1 - below / 2.2)                      # damp sand at the water's edge
            c = shade('la_isle_sand', max(0.0, min(10.0, s)))
            if below < 1.0:
                c = mix(c, '#C8B4A0', 0.45)                       # the wet line
            if wet > 0 and below < R:
                c = mix(c, sky_colour(L, x, max(0, H - 2 - 2 * below)), 0.5 * wet * (1 - 0.6 * below / R))
            reach = up * R
            if up > 0.03 and below < reach + 0.6:
                edge = reach - below
                if edge >= -0.6:
                    lead = smoothstep((edge + 0.6) / 2.0)
                    a = up * lead * (1.0 if edge < 1.2 else 0.55 * lace(x, y, 5))
                    c = mix(c, shade('la_isle_foam', 4.0 + 5.5 * a), min(1.0, 0.05 + 0.9 * a))
            f[(x, y)] = c


# ---- the pier

def pier_geom(L):
    """The pier's near face, column by column: {x: (Z, rail_top, deck_top, deck_bot, under_bot, water)} in rows
    (floats), for every column the pier covers."""
    p = L['pier']
    out = {}
    for x in range(N):
        u = x + 0.5 - p['cx']
        if u <= 0:
            continue
        Z = F_LEN * p['X'] / u
        if Z > p['far']:
            continue
        Zf = F_LEN * (p['X'] + p['W']) / u                     # the far side of the deck at this column
        out[x] = dict(Z=Z, rail=row_of(L, Z, p['deck'] + 1.05), deck=row_of(L, Z, p['deck']),
                      bot=row_of(L, Z, p['deck'] - 0.45), under=row_of(L, min(Zf, p['far']), p['deck'] - 0.45),
                      water=row_of(L, Z, 0.0))
    return out


def piles(L):
    """The pilings: (column, width, top row, foot row, shade) for each, the far row first. Bents every `piles` metres
    from the pier's end, so they close up with distance and merge far out."""
    p = L['pier']
    out = []
    Zs = []
    Z = p['far'] - 1.0
    while Z > 3.0:
        Zs.append(Z)
        Z -= p['piles']
    for side, X, tone in ((1, p['X'] + p['W'] - 0.3, 1.6), (0, p['X'] + 0.3, 3.0)):
        for n, Z in enumerate(Zs):
            if side == 1 and Z > 40:
                continue                                      # far out the far row hides behind the near one
            cx = p['cx'] + F_LEN * X / Z
            w = max(1.0, F_LEN * 0.42 / Z)
            t = tone + 0.5 * (noise(n, side, 71) - 0.5)        # weathered unevenly, so no two read alike
            out.append((cx, w, row_of(L, Z, p['deck'] - 0.45), row_of(L, Z, 0.0), t, Z))
    return out


def pier(f, L, art):
    """Pilings, the deck's shadowed underside, its sunlit fascia and the level rail, then the shelter at the far end.
    Every band is snapped to whole rows column by column, so its edges step cleanly down toward the horizon."""
    g = pier_geom(L)
    p = L['pier']
    sea_under = dict(f)
    # the pilings: dark below the deck, lit on their sunward (left) side when wide enough, a pale ring at the water
    for cx, w, top, foot, tone, Z in piles(L):
        wi = max(1, int(round(w)))
        x0 = int(round(cx - wi / 2))
        thin = 1.0 - 0.7 * smoothstep((Z - 30) / 50.0)        # far out the legs thin to a faint fringe
        far = smoothstep((Z - 20) / 70.0)
        t, ft = int(round(top)), int(round(foot))
        for x in range(x0, x0 + wi):
            if not 0 <= x < N:
                continue
            lit = 1.2 if x == x0 and wi >= 2 else 0.0
            for y in range(t, ft):
                if not 0 <= y < N or (x, y) not in f:
                    continue
                c = shade('la_isle_pier', tone + lit - 0.6 * (y - t) / max(1, ft - t))
                c = mix(c, '#34507E', 0.5 * far)              # hazed toward the far water
                f[(x, y)] = mix(f[(x, y)], c, thin)
            if 0 <= ft < N and (x, ft) in sea_under and Z < 50:
                f[(x, ft)] = mix(f[(x, ft)], shade('la_isle_foam', 5.0), 0.3 * (1 - smoothstep((Z - 15) / 25.0)))
                # a short broken reflection under the near legs, wavering a pixel to the side
                for j in range(1, 4 if Z < 25 else 2):
                    q = (x + (1 if j == 2 else 0), ft + j)
                    if q in sea_under and q[0] < N:
                        f[q] = mix(f[q], '#28405E', 0.35 * thin * (1 - j / 4))
    # the underside, the fascia, and the rail as level bands
    for x, q in g.items():
        far = smoothstep((q['Z'] - 20) / 70.0)
        haze = lambda c: mix(c, '#9490AC', 0.55 * far)           # noqa: E731
        rt = int(round(q['rail']))
        dt = max(rt + 1, int(round(q['deck'])))
        bt = max(dt + 1, int(round(q['bot'])))
        ut = max(bt, int(round(q['under'])))
        for y in range(rt, ut + (1 if ut == bt and q['Z'] < 60 else 0)):
            if not 0 <= y < N:
                continue
            if y == rt:
                c = haze(shade('la_isle_pier', 5.8))             # the rail's top plank, catching the sun
            elif y < dt:
                f[(x, y)] = mix(f[(x, y)], haze(shade('la_isle_pier', 2.4)), 0.4)   # the open rail
                continue
            elif y < bt:
                c = haze(shade('la_isle_pier', 4.4))             # the deck's edge, sunlit
            else:
                c = haze(shade('la_isle_pier', 1.2))             # the shadowed underside
            f[(x, y)] = c
    # the shelter at the far end: a small hut on the deck, its walls in shade under a pale sloping roof
    Z = p['far'] - 3.0
    cx0 = int(math.floor(p['cx'] + F_LEN * p['X'] / Z))
    base = int(math.floor(row_of(L, Z, p['deck'])))
    for dx, dy, c in ((0, 0, '#A89AA0'), (1, 0, '#8A8094'), (2, 0, '#8A8094'),
                      (0, -1, '#A89AA0'), (1, -1, '#8A8094'), (2, -1, '#7E768A'),
                      (0, -2, '#5E5468'), (1, -2, '#66596C'), (2, -2, '#5E5468'), (3, -1, '#9490AC')):
        x, y = cx0 + dx, base + dy
        if 0 <= x < N and 0 <= y < N:
            f[(x, y)] = c


def rail_top(f, L):
    """The rail's top plank again, over the anglers, so each stands behind it and nothing crosses it."""
    for x, q in pier_geom(L).items():
        far = smoothstep((q['Z'] - 20) / 70.0)
        y = int(round(q['rail']))
        if 0 <= y < N and x >= 40:
            f[(x, y)] = mix(shade('la_isle_pier', 5.8), '#9490AC', 0.55 * far)


# ---- the anglers

ANGLER = {'h': '#3A2A2E', 'f': '#C08A6A', 's': '#3C7A86', 'S': '#2A5A66', 'c': '#C85A48', 'C': '#963E3A'}
# two columns wide in every row: a cap or hair, the face, the shirt; the rail hides the rest
ANGLER_A = ["hh", "ff", "ss", "SS"]
ANGLER_B = ["CC", "ff", "cc", "CC"]
ROD = '#2E2626'

# the near angler's rod, as (dx, dy) of its tip from the hands, pose by pose: resting out over the water, swung back
# over the shoulder, then whipped forward, and resting again
ROD_REST = (-4, -3)
ROD_BACK = (3, -4)
ROD_FWD = (-5, -2)


def rod_tip(P):
    if 13 <= P < 15:
        return ROD_BACK
    if 15 <= P < 17:
        return ROD_FWD
    return ROD_REST


def anglers(f, L, P, art):
    g = pier_geom(L)
    x, _ = L['angler']
    q = g[x]
    top = int(round(q['rail'])) - 3
    for j, row in enumerate(ANGLER_A):
        for i, ch in enumerate(row):
            f[(x + i, top + j)] = ANGLER[ch]
    hx, hy = x, top + 2
    tx, ty = rod_tip(P)
    for (px, py) in pk.line(hx, hy, hx + tx, hy + ty)[1:]:
        if 0 <= px < N and 0 <= py < N:
            f[(px, py)] = mix(f[(px, py)], ROD, 0.85)
    # the far angler, smaller, with a still rod
    x2 = L['angler2']
    q2 = g[x2]
    top2 = int(round(q2['rail'])) - 2
    for j, row in enumerate(ANGLER_B[1:]):
        for i, ch in enumerate(row[:1] if j == 0 else row[:1]):
            f[(x2 + i, top2 + j)] = ANGLER[ch]
    for (px, py) in pk.line(x2, top2 + 1, x2 - 3, top2 - 1)[1:]:
        f[(px, py)] = mix(f[(px, py)], ROD, 0.6)


# ---- the pelicans: fixed hand-drawn sprites, flying right, never rotated

PEL = {'H': '#F4EAC8', 'Y': '#E8D07A', 'N': '#4A3432', 'B': shade('la_isle_pelican', 5.0),
       'b': shade('la_isle_pelican', 3.6), 'W': shade('la_isle_pelican', 7.6), 'w': shade('la_isle_pelican', 5.6),
       'P': shade('la_isle_pelican', 0.8), 'K': '#C8A878', 'k': '#6E5442'}
# gliding: broad wings held level with their dark tips drooping, the pale head drawn back onto the shoulders and the
# long bill laid forward along the neck
PEL_GLIDE = ["......YH.......",
             ".....NHHKKKK...",
             "..PwWWBBbWWwP..",
             ".PP..bbbb...PP.",
             "P.............P"]
PEL_UP = ["PP...........PP",
          "..Pw..YH....wP.",
          "...wWNHHKKK.w..",
          ".....WBBbWWw...",
          "......bbbb....."]
PEL_DOWN = ["......YH.......",
            ".....NHHKKKK...",
            "....wWBBbWw....",
            "..PwW.bbbb.WwP.",
            ".PP.........PP.",
            "P.............P"]
SPRITES = {'glide': PEL_GLIDE, 'up': PEL_UP, 'down': PEL_DOWN}
FLAP = {11: 'up', 12: 'down', 13: 'up', 14: 'down'}         # the last pelican's two wingbeats, by pose


def lift(xc):
    """How far a pelican rises over the tallest part of the wave, by its centre column: 0, 1 or 2 rows."""
    return int(round(1.6 * pk.bump((xc - 16) / 32.0)))


def birds_at(L, P):
    """Every pelican on or near the panel at pose P: (column, row, sprite name). The line of this loop and, coming in
    at the left before the seam, the next loop's."""
    B = L['birds']
    out = []
    for loop in (0, -1):
        for i in range(5):
            x = bird_x(L, i, P + loop * POSES)
            if x > N or x < -15:
                continue
            name = FLAP.get(P, 'glide') if (i == 4 and loop == 0) else 'glide'
            y = B['row'] - lift(x + 7) - (1 if name == 'up' else 0)
            out.append((x, y, name))
    return out


def pelicans(f, L, P):
    for x, y, name in birds_at(L, P):
        for j, row in enumerate(SPRITES[name]):
            for i, ch in enumerate(row):
                q = (x + i, y + j)
                if ch in PEL and 0 <= q[0] < N and 0 <= q[1] < N:
                    f[q] = PEL[ch]


# ---- the dune grass and sea oats at the near side

def dune_top(x):
    """The near dune's crest row at column x: high at the two corners, low in the middle where the beach shows."""
    return (61.6 - 6.5 * math.exp(-(x / 13.0) ** 2) - 4.5 * math.exp(-((63 - x) / 11.0) ** 2)
            + 0.8 * (vnoise(x, 0, 4.0, 97) - 0.5))


def dune(f):
    """The near dune across the bottom, in the shade of its own crest, its top edge catching the low sun."""
    for x in range(N):
        top = dune_top(x)
        for y in range(int(math.floor(top)), N):
            a = min(1.0, y + 1 - top)
            if a <= 0:
                continue
            below = y - top
            s = 3.0 + 0.8 * (vnoise(x * 0.6, y, 2.5, 98) - 0.5) - 0.12 * below
            if below < 1.0:
                s = 6.4                                           # the crest, lit
            elif below < 2.0:
                s = 4.6
            f[(x, y)] = mix(f[(x, y)], shade('la_isle_sand', max(0.0, s)), a)


# dune grass in uneven clumps along the crest: (foot column, height, lean, seed head?)
GRASS = [
    (0, 7, 1.0, False), (1, 9, -1.5, True), (2, 6, 2.0, False), (3, 8, 1.0, False), (4, 10, 2.5, True),
    (5, 5, -1.0, False), (7, 7, 1.5, True), (8, 5, 2.0, False), (10, 4, 1.5, False), (13, 3, 1.0, False),
    (52, 3, -1.0, False), (55, 5, -1.5, False), (57, 7, -2.0, False), (58, 4, 1.0, False), (60, 9, -2.5, True),
    (61, 6, -1.0, False), (63, 7, -1.5, False),
]


def grass(f, L, P):
    for fx, h, lean, head in GRASS:
        sway = nod(P) if head else 0
        foot = dune_top(fx) + 1.5
        pts = []
        for j in range(h + 1):
            s = j / h
            pts.append((fx + lean * s * s + sway * smoothstep((s - 0.5) / 0.5), foot - j))
        for k, (px, py) in enumerate(pts):
            x, y = int(round(px)), int(round(py))
            if 0 <= x < N and 0 <= y < N:
                f[(x, y)] = shade('la_isle_grass', 1.2 + 3.4 * k / h)
        if head:
            px, py = pts[-1]
            x, y = int(round(px)), int(round(py))
            for (dx, dy, st) in ((0, 0, 6.0), (1, 1, 7.6), (1, 2, 6.6), (2, 3, 7.4), (0, -1, 5.0)):
                q = (x + dx, y + dy)
                if 0 <= q[0] < N and 0 <= q[1] < N:
                    f[q] = shade('la_gold', st * 0.9)


# ---- composing

_STILL = {}


def backdrop(art):
    if art not in _STILL:
        L = ART if art else FACE
        f = {(x, y): sky_colour(L, x, y) for y in range(N) for x in range(N)}
        clouds(f, L, art)
        _STILL[art] = f
    return _STILL[art]


def frame(k, art):
    L = ART if art else FACE
    P = pose(k)
    f = dict(backdrop(art))
    sea(f, L, P)
    sand(f, L, P)
    pier(f, L, art)
    anglers(f, L, P, art)
    rail_top(f, L)
    pelicans(f, L, P)
    dune(f)
    grass(f, L, P)
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'gulf')


KEYS = [0, 6, 12, 18, 24, 30, 36, 42]


def moments():
    """Eight moments of each version at 8x, and at 1x and 2x together; every frame at 2x."""
    folder = os.path.join(pk.DESIGNS, SLUG)
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))
        cols = 8
        side = 2 * N + 4
        sheet = Image.new('RGB', (cols * side, math.ceil(len(fr) / cols) * side), (36, 36, 36))
        for k, im in enumerate(fr):
            sheet.paste(Image.fromarray(im.astype('uint8')).resize((2 * N, 2 * N), Image.NEAREST),
                        (k % cols * side, k // cols * side))
        sheet.save(os.path.join(folder, f'sheet2x-{version}.png'))


def poses_view():
    """Every pelican pose at 2x and 8x on the wave (glide, wings up, wings down) as rendered in the art version, and
    the angler's cast: zoom-pelicans.png."""
    folder = os.path.join(pk.DESIGNS, SLUG)
    fr = pk._frames(SLUG, 'art')
    picks = []
    for name in ('glide', 'up', 'down'):
        for k in range(FRAMES):
            hit = [b for b in birds_at(ART, pose(k)) if b[2] == name and 0 <= b[0] <= N - 14]
            if hit:
                picks.append((k, hit[0], name))
                break
    cw, ch = 20, 10
    sheet = Image.new('RGB', (len(picks) * (cw * 8 + 12) + 12, ch * 8 + ch * 2 + 40), (30, 30, 30))
    for i, (k, (x, y, _), name) in enumerate(picks):
        im = Image.fromarray(fr[k].astype('uint8'))
        crop = im.crop((x - 3, y - 3, x - 3 + cw, y - 3 + ch))
        sheet.paste(crop.resize((cw * 8, ch * 8), Image.NEAREST), (12 + i * (cw * 8 + 12), 16))
        sheet.paste(crop.resize((cw * 2, ch * 2), Image.NEAREST), (12 + i * (cw * 8 + 12), 24 + ch * 8))
        pk._label(sheet, f'frame {k}: {name}', 12 + i * (cw * 8 + 12), 2)
    sheet.save(os.path.join(folder, 'zoom-pelicans.png'))


def seq(art=True, scale=3):
    """Every pose of a version at `scale`, unchecked: seq-<version>.png."""
    os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
    ks = [k for k in range(FRAMES) if k % 3 != 2]
    cols = 8
    side = N * scale + 4
    sheet = Image.new('RGB', (cols * side, math.ceil(len(ks) / cols) * side), (30, 30, 30))
    for i, k in enumerate(ks):
        im = Image.new('RGB', (N, N))
        for p, c in frame(k, art).items():
            im.putpixel(p, tuple(int(v) for v in pk.rgb(c)))
        sheet.paste(im.resize((N * scale, N * scale), Image.NEAREST), (i % cols * side, i // cols * side))
    sheet.save(os.path.join(pk.DESIGNS, SLUG, f'seq-{"art" if art else "face"}.png'))


def quick(ks):
    os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
    sheet = Image.new('RGB', (len(ks) * 520, 520 * 2 + 220), (30, 30, 30))
    for col, k in enumerate(ks):
        for row, art in enumerate((True, False)):
            im = Image.new('RGB', (N, N))
            for p, c in frame(k, art).items():
                im.putpixel(p, tuple(int(v) for v in pk.rgb(c)))
            sheet.paste(im.resize((512, 512), Image.NEAREST), (col * 520, row * 520))
            sheet.paste(im, (col * 520 + row * 200, 1050))
            sheet.paste(im.resize((128, 128), Image.NEAREST), (col * 520 + row * 200 + 66, 1050))
    sheet.save(os.path.join(pk.DESIGNS, SLUG, 'quick.png'))


KEEP = sorted({pk.stops_colour(ART['sky'], y) for y in range(0, 30, 2)} |
              {pk.stops_colour(FACE['sky'], y) for y in range(0, 30, 2)})

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'small':
        ks = [int(a) for a in sys.argv[2:]] or [0, 9, 18, 27]
        sheet = Image.new('RGB', (len(ks) * 210, 2 * 140), (24, 24, 24))
        for i, k in enumerate(ks):
            for r, art in enumerate((False, True)):
                im = Image.new('RGB', (N, N))
                for p_, c in frame(k, art).items():
                    im.putpixel(p_, tuple(int(v) for v in pk.rgb(c)))
                sheet.paste(im, (i * 210 + 4, r * 140 + 4))
                sheet.paste(im.resize((128, 128), Image.NEAREST), (i * 210 + 74, r * 140 + 4))
        sheet.save(os.path.join(pk.DESIGNS, SLUG, 'small.png'))
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == 'seq':
        seq(sys.argv[2:3] != ['face'])
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        quick([int(a) for a in sys.argv[2:]] or KEYS[:4])
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, skies={'afternoon': FACE['sky']}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    poses_view()
    pk.finish(problems, code)
