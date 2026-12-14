"""north-shore-surf: North Shore Swell, a design of the Hawaii series.

The picture. A winter afternoon on Oʻahu's North Shore. A giant wave stands across the panel, seen from the channel:
its peak at the top left, its crest falling steeply from the peak and then more gently to an open shoulder at the
right, so the wall bends in like a ramp and never bulges like a dome. The face curves up towards us: deep blue in
the trough, brightening up the face to translucent turquoise and, where the low sun is behind the shoulder, gold,
with lines of water running along it. There is no sun disc: the sun is hidden behind the shoulder, and only its glow
shows in the sky and through the thin lip. At the peak the crest curls over to the right in a thick, rounded hook
that rises above the wall and overhangs it: a 2-3 px lip, translucent turquoise and gold with a cream rim, whose tip
points down with white spilling from it onto the face. Under the hook the hollow is the wave's own teal, a few steps
deeper just inside the lip and towards the tip, with no dark line in it. A small curl (the rising wave's, or the
hook once the wall is low) is a leaning lip of bright turquoise with white spray feathering off it. Behind the hook, white water keeps the left edge busy.
A tiny surfer, dark against the bright top of the
face, stands at the top of the drop on a white board. Far behind, the next set lines up as dark lines on the
Pacific; on the right, a low green shore with palms leaning in the wind and two figures watching on the sand. The sky
is the series' late-afternoon gold over soft blue, with a cream trade-wind cloud.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the wave at its highest, lip glowing, the surfer at the top of
the drop. The surfer drops down the face, carves along the bottom and trims up across the face; the lip pitches
forward at the peak and peels to the right behind them, curling over a dark hollow barrel lit turquoise through its
roof; spray streams back off the crest in a long golden veil. Where the lip lands, the wave breaks into a rolling
wall of white foam that sinks and spreads towards us. The surfer shoots out ahead of it and kicks out over the
shoulder, and the break races along the small shoulder to the shore. The next wave has been lifting behind the
foam all the while; the foam flattens, spreads into lace and fades in front of it, and the next surfer, lying on
its top, kneels and stands as it reaches the shape of frame 0.

How it is drawn. One wave function (`wave`) draws a wave of a given age: rising (age below 0), standing, then
curling over and peeling from left to right (`hook_at`: an ellipse of lip and the deeper teal water inside
the curl, raised above the wall so that its tip overhangs it), each column first a standing face (`face_colour`),
then broken into foam: rounded billows that burst where the lip lands (`foam`), sink, roll
towards us, flatten and dissolve into lace, aged by when the lip landed on them (`broke_at`). Each pose draws the
next wave rising behind and this one in front. Every column's face is painted by depth on two ramps: the thin top on a glass ramp that
runs from teal through turquoise to gold where the sun is behind it, the wall below on a deep blue-green ramp, with
vertical streaks. The spray is a veil whose source on the crest is found for each sky pixel by following the wind
back, in soft puffs carried off to the left; it goes behind the foam. Each frame is the scene at its pose blended
evenly with the scene a third and two thirds of a pose before (`frame`), so a moving edge steps through in-between
colours and no more than about 4.5% of the panel jumps at once; the surfer and the board's trail go on top, crisp.

The face. The clock and the date sit on the still sky. The wave there is lower: its crest stays below row 28, the
spray fades out over the four rows below row 28 and the surfer stands lower on the face; the palms rise in the
right-hand column.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, hexc, mix, noise, rgb, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'north-shore-surf'
POSES = 32
META = {"title": "North Shore Swell", "category": "nature",
        "description": "A giant winter wave glows turquoise and gold with the low sun behind it on Oʻahu's North "
                       "Shore while a tiny surfer drops down its face. #hawaii #surf #pixelart"}

pk.register_ramps({
    # the wall of the wave: deep navy at its foot to a lit blue-green high on the face
    'hi_swell_face': pk.make_ramp(['#051A3A', '#08305A', '#0C4A6E', '#12667C', '#1C8486', '#38A496'], 11),
    # the thin top lit through by the sun: teal, turquoise, pale aqua, then gold and cream where the sun is behind it
    'hi_swell_glass': pk.make_ramp(['#126E7E', '#1C9C9E', '#3CC6B6', '#86E4C6', '#D4F0B4', '#FFE8A6', '#FFF8E0'], 13),
    # whitewater: blue-lilac underneath, cream where the sun catches it
    'hi_swell_foam': pk.make_ramp(['#4C5C92', '#7E8CB8', '#B2BED8', '#E2E8EC', '#FFF6E2'], 11),
    # the spray veil: lilac in its shade, gold and cream in the sun
    'hi_swell_spray': pk.make_ramp(['#9C94BC', '#D0A8B0', '#F0BE84', '#FFD898', '#FFF4D8'], 11),
    # the deep Pacific, the series' blues
    'hi_swell_sea': pk.make_ramp(['#04143E', '#0A2C72', '#1448A0', '#2A6CC4', '#5C9ADC', '#A8D2F2', '#F4FCFF'], 13),
    # the shore's green in the low sun
    'hi_swell_green': pk.make_ramp(['#0A2434', '#12403E', '#24603C', '#4E8434', '#9AA640', '#E8C27A'], 11),
})

SKY = [(0, '#5C9AE0'), (8, '#78ACE2'), (15, '#A2C0DC'), (21, '#D2CCC8'), (26, '#F6D4AE'), (31, '#FFD298'),
       (35, '#FFCC8C'), (63, '#FFCC8C')]
SUN_CORE, SUN_RIM, SUN_GLOW = '#FFFCE6', '#FFEFB4', '#FFEFC4'

def crest_line(px, py, drop):
    """A wave's crest as (column, row) corners: highest at the peak, falling steeply at first and then more gently
    to the shoulder, so it bends in like a ramp and never bulges like a dome; just left of the peak, the lip's tip."""
    pts = [(px - 8, py + 1.5), (px, py)]
    for x in range(px + 3, 72, 3):
        pts.append((x, py + drop * ((x - px) / 55.0) ** 0.6))
    return pts


# ---- the layout of each version: the horizon, the wave's crest (column, row) at full height and its foot, the sun
# behind it, the shore, the clouds, and the scale of lengths
ART = dict(hz=36, s=1.0,
           crest=crest_line(4, 3.0, 37.0), hook=7.0,
           base=[(-4, 47), (30, 46), (64, 44)],
           sun=(47, 35.0, 3.4), glow=26,
           shore=[(50, 37), (53, 34.5), (57, 32.4), (61, 31.2), (66, 30.6)],
           palms=[(55, 34, -2.5, 9), (59, 32, -1.5, 11), (63, 31, -2.0, 8)], people=[(52, 36), (54, 36)],
           clouds=[(55, 9, 1.0, 1), (6, 30, 0.55, 2)], spray=13.0, drift=1.8)
FACE = dict(hz=40, s=0.72,
            crest=crest_line(4, 31.0, 21.0), hook=4.5,
            base=[(-4, 57), (30, 56), (64, 54)],
            sun=(47, 46.0, 3.0), glow=20,
            shore=[(50, 43), (53, 41), (56, 39.4), (60, 38.4), (66, 38.0)],
            palms=[(56, 40, -2.0, 8), (60, 39, -1.5, 14), (63, 38, -2.0, 9)], people=[(51, 42), (53, 42)],
            clouds=[(60, 19, 0.8, 1), (4, 34, 0.5, 2)], spray=8.0, drift=2.0)


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def interp(points, x):
    if x <= points[0][0]:
        return points[0][1]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return points[-1][1]


def calm_fade(art, x, y):
    """1 where a moving thing may show on this version; on the face nothing moves above row 28, faded over 4 px."""
    if art:
        return 1.0
    return smoothstep((y - 27.5) / 4.0)


# ---- the still sky, sun, clouds, far sea and shore

def sky_colour(L, x, y):
    c = pk.stops_colour(SKY, y)
    sx, sy, _ = L['sun']
    d = math.hypot(x + 0.5 - sx, (y + 0.5 - sy) * 1.25)
    if d < L['glow']:
        c = mix(c, SUN_GLOW, 0.8 * (1 - d / L['glow']) ** 1.5)
    if d < 10 * L['s']:
        c = mix(c, '#FFF2CC', 0.75 * (1 - d / (10 * L['s'])) ** 2)   # the light round the hidden sun, no disc
    return c


def sun(f, L):
    sx, sy, r = L['sun']
    for y in range(int(sy - r - 2), int(sy + r + 3)):
        for x in range(int(sx - r - 2), int(sx + r + 3)):
            if (x, y) not in f:
                continue
            d = math.hypot(x + 0.5 - sx, y + 0.5 - sy)
            if d < r - 0.6:
                f[(x, y)] = SUN_CORE
            elif d < r + 0.4:
                f[(x, y)] = mix(SUN_RIM, f[(x, y)], smoothstep(d - r + 0.6) * 0.6)


BILLOWS = [(-6, 2.2), (-3, 3.4), (0.5, 4.2), (4, 3.0), (7, 1.8)]


def clouds(f, L, art):
    """Small trade-wind clouds: billows on a flat foot, cream on top, gold beneath."""
    sx = L['sun'][0]
    for cx, cy, size, seed in L['clouds']:
        for y in range(int(cy - 6 * size) - 1, int(cy) + 2):
            for x in range(int(cx - 10 * size), int(cx + 10 * size) + 1):
                if not (0 <= x < N and 0 <= y < N):
                    continue
                if not art and 10 <= x <= 54 and y <= 27:
                    continue
                top = 0.0
                for bx, r in BILLOWS:
                    bx, r = bx * size, r * size * (0.85 + 0.3 * noise(bx, seed, 7))
                    d = (x + 0.5 - cx - bx) / r
                    if abs(d) < 1:
                        top = max(top, r * math.sqrt(1 - d * d))
                up = cy + 0.5 - (y + 0.5)
                if up < -0.5 or up > top:
                    continue
                if up > top - 1.0 and noise(x, y, seed) < 0.25:
                    continue
                lit = smoothstep((up - 0.4) / max(1.0, top * 0.8))
                side = smoothstep((x - cx) / (8 * size) * (1 if x < sx else -1) + 0.5)
                c = mix('#F0BE84', '#FFF6E4', lit)
                c = mix(c, '#FFE6B0', 0.5 * side * (1 - lit))
                f[(x, y)] = mix(f[(x, y)], c, 0.92)


def sea_step(L, x, y):
    """The open sea from the horizon down: paler far off, deeper blue nearer, with the next set lined up as dark
    swell lines, each lit along its top."""
    hz = L['hz']
    z = (y - hz) / (N - 1 - hz)
    s = 6.6 - 3.6 * z ** 0.7
    line = 11 * math.log(1 + 3.0 * z)
    s += 0.22 * math.sin(2 * math.pi * 0.5 * line + 1.6 * vnoise(x / 8.0, line, 1.0, 3))
    for i, r in enumerate((2.0, 4.6, 8.0)):                            # the next set: three long lines
        d = (y - hz) - r * L['s'] / 0.72 * 0.72 - 0.4 * math.sin(x / 9.0 + i)
        if -1.0 < d <= 0.0:
            s += 1.3                                                   # its lit top
        elif 0.0 < d < 1.6:
            s -= 1.6
    return s


def shore(f, L):
    """A low green point at the right, sand along its foot, palms leaning in the offshore wind, two people watching."""
    hz = L['hz']
    sx = L['sun'][0]
    for x in range(N):
        top = interp(L['shore'], x + 0.5)
        if x + 0.5 < L['shore'][0][0]:
            continue
        top += 0.6 * (vnoise(x, 0, 2.5, 91) - 0.5)
        for y in range(int(math.ceil(top - 0.5)), hz + 2):
            j = y - top
            n = vnoise(x, y, 2.0, 92)
            s = 3.4 + 2.2 * (n - 0.5) - 0.3 * j + (2.2 if j < 1 else 0)
            f[(x, y)] = shade('hi_swell_green', s)
        sand = hz + 1
        f[(x, sand)] = '#F2D49C' if x % 5 else '#E6C08C'
        f[(x, sand + 1)] = mix('#F2D49C', '#7FB0BC', 0.55)
    for bx, by, lean, h in L['palms']:
        palm(f, bx, by, lean, h)
    for px, py in L['people']:
        f[(px, py - 2)] = '#3A2630'
        f[(px, py - 1)] = '#C84A44' if px % 2 else '#2C8A8C'
        f[(px, py)] = '#3A2C3A'


# a palm's fronds: (angle in degrees from the right, length, droop); blown to the left by the offshore wind
FRONDS = [(178, 6.0, 2.6), (150, 5.2, 2.2), (205, 4.6, 1.0), (118, 3.6, 1.6), (40, 3.2, 1.8), (12, 2.6, 1.6)]


def palm(f, bx, by, lean, h):
    """A coconut palm on the far shore: a thin curved trunk and a crown of drooping fronds streaming to the left,
    dark against the gold sky, lit along their tops."""
    for i in range(h + 1):
        u = i / h
        x = int(round(bx + lean * u ** 1.6))
        f[(x, by - i)] = '#3A2C3A' if i % 3 else '#4E3A40'
    tx, ty = bx + lean + 0.5, by - h + 0.5
    for ang, ln, droop in FRONDS:
        a = math.radians(ang)
        steps = int(ln * 2)
        for i in range(1, steps + 1):
            t = i / steps
            x = tx + math.cos(a) * ln * t - 0.8 * t * t
            y = ty - math.sin(a) * ln * t + droop * t * t
            q = (int(math.floor(x)), int(math.floor(y)))
            if q in f:
                f[q] = '#1C4A32' if t < 0.7 else '#3E6E3A'
    f[(int(math.floor(tx)), int(math.floor(ty)))] = '#2A3A2A'


def lace(f, L):
    """The last waves' foam lying on the water in front: long, thin, broken lines that bend with the swell."""
    b0 = interp(L['base'], 32)
    for i, (r, amp, seed) in enumerate(((6.0, 1.2, 1), (13.0, 1.8, 3))):
        y0 = b0 + r * L['s'] / 0.72 * 0.72 * (1.0 if L is ART else 0.8)
        for x in range(N):
            y = y0 + amp * math.sin(x / (7.0 + 2 * i) + seed) + 0.8 * (vnoise(x, i, 3.0, 95) - 0.5)
            yy = int(round(y))
            n = vnoise(x, seed, 2.2, 96)
            if n < 0.45 or not (0 <= yy < N):
                continue
            a = 0.2 + 0.35 * smoothstep((n - 0.45) / 0.35)
            f[(x, yy)] = mix(f[(x, yy)], '#D6E6EE', a)
            if n > 0.7 and yy + 1 < N:
                f[(x, yy + 1)] = mix(f[(x, yy + 1)], '#A8C4DC', 0.3)


_STILL = {}


def backdrop(art):
    """The sky, the sun, the cloud, the open sea and the shore: everything that never moves."""
    if art not in _STILL:
        L = ART if art else FACE
        f = {(x, y): sky_colour(L, x, y) for y in range(N) for x in range(N)}
        clouds(f, L, art)
        for y in range(L['hz'] + 1, N):
            for x in range(N):
                f[(x, y)] = shade('hi_swell_sea', round(sea_step(L, x, y) * 4) / 4)
        for x in range(N):
            f[(x, L['hz'])] = mix(f[(x, L['hz'])], '#F6E2B8', 0.6)    # a pale line along the horizon
        lace(f, L)
        shore(f, L)
        _STILL[art] = f
    return _STILL[art]


# ---- the wave

PEEL = 1.8          # columns a pose the break runs to the right
RACE = 2.3          # columns a pose once the surfer has kicked out
RISE = 16           # the poses the next wave takes to stand up
BACK = 5.0          # the column the hook's back stands on while it grows
HOOK = 7.0          # the hook's radius at full size, art scale
FOAM_FROM = -14      # the age white water starts behind the hook
TIP = math.radians(-55)   # where the lip's tip hangs, below the hook's centre on the right
LIP_BACK = math.radians(140)   # where the thrown lip begins, on the hook's back


def hook_at(L, age):
    """The curling lip at a wave's age, as an ellipse (centre column, centre row, half-width, half-height), or None
    while the wave is too low. As the wave stands up its crest thickens and leans forward into a small hook that
    grows from its back at BACK; from age 0 the hook runs along the wall to the right, smaller where the wall is
    lower."""
    s = L['s']
    hs = height(age)
    if hs < 0.08:
        return None
    rmax = L['hook']
    x12 = BACK + 1.5 * rmax
    if age < 0:
        r = max(0.5 * rmax, rmax * (0.3 + 0.7 * smoothstep((age + 14) / 14.0)) * hs)
        xh = BACK + 1.5 * r
    else:
        xh = x12 + PEEL * min(age, 18.0) + RACE * max(0.0, age - 18.0)
        h = interp(L['base'], xh) - interp(L['crest'], xh)
        h12 = interp(L['base'], x12) - interp(L['crest'], x12)
        r = rmax * max(0.4, min(1.0, (max(0.1, h) / h12) ** 0.6))
    b = interp(L['base'], xh)
    c = b - (b - interp(L['crest'], xh)) * hs
    k = smoothstep((r / rmax - 0.6) / 0.3)                             # 1: a full curl; 0: a leaning, feathering lip
    ry = r * (0.6 + 0.4 * k)
    return xh, c - 0.85 * ry, 1.5 * r, ry, k                           # it rises above the wall, thrown forward


def land_at(L, age):
    """Where the white water reaches at a wave's age: the hook's back, from FOAM_FROM on; None before."""
    if age < FOAM_FROM:
        return None
    h = hook_at(L, age)
    return h[0] - h[2] if h else 99.0


_BROKE = {}


def broke_at(L, x):
    """The age at which the white water reached column x, followed back. Left of BACK the lip keeps landing while the
    wave stands up, so the white water there stays fresh until the peel starts (see foam_age)."""
    key = (id(L), round(x * 8))
    if key not in _BROKE:
        if x < BACK:
            _BROKE[key] = float(FOAM_FROM)
        else:
            lo, hi = 0.0, 80.0
            for _ in range(30):
                mid = (lo + hi) / 2
                if land_at(L, mid) < x:
                    lo = mid
                else:
                    hi = mid
            _BROKE[key] = (lo + hi) / 2
    return _BROKE[key]


def foam_age(L, x, age):
    """How long ago the white water at column x broke: left of BACK it is held at a few poses old until age 0,
    older towards the panel's edge so that it slopes down to the left."""
    if x < BACK:
        held = 5.0 + 0.8 * (BACK - x)                                  # older, lower, further left: it slopes away
        return min(age - FOAM_FROM, held) if age < 0 else held + age
    return age - broke_at(L, x)


def height(age):
    """How far a wave has risen: 0 flat, 1 at its full height (age 0 on)."""
    u = min(1.0, max(0.0, (age + RISE) / RISE))
    return 0.5 * (u + smoothstep(u))                                  # steady, eased at its ends


def glow_at(L, x, y):
    """How much of the low sun shines through the water here: some everywhere, most just in front of the sun."""
    sx, sy, _ = L['sun']
    d = math.hypot(x + 0.5 - sx, (y + 0.5 - sy) * 0.8)
    return 0.3 + 0.7 * math.exp(-(d / (16 * L['s'])) ** 2)


def face_colour(L, x, y, c, b, H0=None):
    """A standing face at (x, y), curving up towards us: deep blue in the trough, brightening steadily up the face,
    turquoise where the water thins near the top and gold where the sun is behind it, with a cream rim. Streaks of
    water drawn up the face bend forward near the top."""
    H = b - c
    j = y - c
    g = glow_at(L, x, y)
    if j < 1:
        return shade('hi_swell_glass', round((8.4 + 3.6 * g) * 4) / 4)
    Hb = max(H, 0.7 * (H0 or H))
    band = 0.42 * Hb                                                   # the thin, lit-through top
    streak = vnoise(x * 0.16 + 0.6 * math.sin(j * 0.45), j / 1.7, 1.5, 7) - 0.5   # lines along the wave
    if j < band:
        t = j / band
        st = 1.6 + (1 - t) ** 1.15 * (4.4 + 4.6 * g) + 1.3 * streak
        return shade('hi_swell_glass', round(st * 4) / 4)
    v = (j - band) / max(1.0, H - band)
    st = 8.6 - 8.0 * v ** 0.85 + 1.4 * streak * (1 - 0.5 * v)
    return shade('hi_swell_face', round(st * 4) / 4)


# whitewater billows along the wave, in the wave's own columns: (column, size, rank); rank 1 rolls in front, lower
def _billows():
    out = []
    for i in range(-2, 34):
        x = i * 2.4 + 1.4 * (noise(i, 1, 23) - 0.5)
        out.append((x, 0.8 + 0.5 * noise(i, 2, 23), 0))
        out.append((x + 1.6, 0.75 + 0.5 * noise(i, 3, 23), 1))
    return out


BILLOWS_W = _billows()


def wave(f, L, age, art, crest_out):
    """Draw a wave of the given age into f: its wall, the hook of its curling lip with the hollow under it, the back
    behind the hook, and the white water left where it has broken. crest_out gets {column: (top row, spray
    weight)} for the spray."""
    s = L['s']
    hs = height(age)
    hook = hook_at(L, age)
    if hook is None:
        return
    hx, hy, rx, ry, k = hook
    land = land_at(L, age)
    lip = max(1.6, 0.36 * ry)
    tipx, tipy = hx + rx * math.cos(TIP), hy - ry * math.sin(TIP)

    def back(x):
        return hy + 0.45 * (hx - rx - x - 0.5)                         # the wave's back, sloping away to the left
    for x in range(N):
        b = interp(L['base'], x + 0.5)
        wall = b - (b - interp(L['crest'], x + 0.5)) * hs
        if x + 0.5 < hx - rx:
            if land is not None and x + 0.5 < land:                    # broken: churned white water sinking
                bage = foam_age(L, x + 0.5, age)
                cr = b - (b - back(x)) * (1 - smoothstep((bage - 2) / 10.0)) * (1 - smoothstep((age - 19) / 10.0))
                cr = max(cr, back(x))
                if b - cr < 0.6:
                    continue
                for y in range(max(0, int(math.ceil(cr - 0.5))), min(N, int(round(b)) + 1)):
                    dark = shade('hi_swell_face', round((2.4 + 3.0 * (b - y) / max(1.0, b - cr)) * 4) / 4)
                    churn = shade('hi_swell_foam', round((3.0 + 3.5 * (b - y) / max(1.0, b - cr)) * 4) / 4)
                    f[(x, y)] = mix(dark, churn, 0.85 * smoothstep((bage + 0.5) / 3.0))
                continue
            top = back(x)
            if b - top < 0.6:
                continue
            crest_out[x] = (top, 0.6)
            for y in range(max(0, int(math.ceil(top - 0.5))), min(N, int(round(b)) + 1)):
                f[(x, y)] = face_colour(L, x, y, top, b)
            continue
        u = (x + 0.5 - hx) / rx
        etop = hy - ry * math.sqrt(1 - u * u) if abs(u) < 1 else 99.0
        eref = etop if abs(u) < 1 else hy + 2.0 * (abs(x + 0.5 - hx) - rx)   # the same, carried on smoothly
        crest_out[x] = (min(etop, wall), smoothstep((x + 0.5 - (hx - rx)) / 5.0))
        for y in range(max(0, int(math.ceil(min(etop, wall) - 0.5))), min(N, int(round(b)) + 1)):
            dx, dy = (x + 0.5 - hx) / rx, (y + 0.5 - hy) / ry
            rr = math.hypot(dx, dy)
            ang = math.atan2(-dy, dx)
            col = None
            lin = 1 - lip / ry                                         # the lip's inner edge
            a0 = (ang - TIP) / (LIP_BACK - TIP)                        # 0 at the tip, 1 where the lip meets the back
            top_col = min(eref, wall)
            if rr < 1 and TIP <= ang <= LIP_BACK and rr >= lin:
                g = glow_at(L, x, y)                                   # the lip, thin and lit through
                col = shade('hi_swell_glass', round((5.6 + 4.6 * g) * 4) / 4)
                if rr > 1 - 0.9 / ry and math.radians(15) < ang:
                    col = shade('hi_swell_glass', round((9.0 + 3.0 * g) * 4) / 4)   # its cream rim
            elif rr < 1 or y + 0.5 >= wall:
                col = face_colour(L, x, y, top_col, b)                # the water in the curl, its back, the wall
                if rr < lin and ang >= TIP - 0.4 and k > 0:            # the hollow: the wave's own teal, deeper
                    d = smoothstep((rr - (lin - 0.55)) / 0.4) * (1 - smoothstep((a0 - 0.5) / 0.45))
                    col = mix(col, shade('hi_swell_face', 4.6), 0.6 * d * k)
            if col is not None:
                f[(x, y)] = col
        for y in range(int(round(b)) + 1, min(N, int(round(b)) + 5)):  # the trough in front, dark with the wave
            a = 0.55 * (1 - (y - b) / 5.0) * hs
            if (x, y) in f and a > 0:
                f[(x, y)] = mix(f[(x, y)], shade('hi_swell_face', 3.0), a)
    for y in range(max(0, int(hy - ry - 3)), min(N, int(hy + ry + 2))):  # white spray feathering off the lip
        for x in range(max(0, int(hx - rx)), min(N, int(hx + rx + 3))):
            dx, dy = (x + 0.5 - hx) / rx, (y + 0.5 - hy) / ry
            rr, ang = math.hypot(dx, dy), math.atan2(-dy, dx)
            if 1 <= rr < 1 + 1.6 / ry and math.radians(-15) < ang < math.radians(115) and (x, y) in f:
                a = (0.35 + 0.4 * (1 - k)) * (1 - (rr - 1) * ry / 1.6) * smoothstep((vnoise(x, y, 1.4, 58) - 0.3) / 0.3)
                if a > 0.05:
                    f[(x, y)] = mix(f[(x, y)], shade('hi_swell_foam', 9.4), min(0.85, a))
    spill = 0.75 * ry * (0.4 + 0.6 * k)                               # white spilling from the lip's tip
    for i in range(int(spill) + 1):
        for xx, w in ((math.floor(tipx), 1.0), (math.floor(tipx) - 1, 0.55)):
            q = (xx, int(math.floor(tipy)) + i)
            if q in f and i <= spill * w:
                f[q] = mix(f[q], shade('hi_swell_foam', 9.0 - 3.0 * i / max(1.0, spill)), 0.9 * (1 - 0.4 * i / spill))
    if land is not None:
        foam(f, L, age, land, 0.0, art, crest_out)


FOAMED = set()       # the pixels the foam covers in the scene being drawn: the spray goes behind them


def foam(f, L, age, xc, lt, art, crest_out):
    """The broken part: rounded billows of whitewater that burst nearly as high as the lip where it lands, sink and
    roll forward, then flatten, spread over the water in front and break up into lace as they fade."""
    s = L['s']
    late = smoothstep((age - 19) / 12.0)                               # the last of it goes by the end of the loop
    if late >= 1:
        return
    land = xc - lt
    cover = {}
    mist = []
    body = {}

    def laced(a, fl, x, y):
        q = (1 - fl) * 2.05 - 0.05
        return a * smoothstep((q - (1 - vnoise(x * 1.1, y * 1.1, 1.6, 37))) / 1.0)
    for bx, size, rank in BILLOWS_W:
        bage = foam_age(L, bx, age)
        if bage < -0.6:
            continue
        grow = smoothstep((bage + 0.6) / 3.4)
        sink = smoothstep(bage / 11.0)
        fl = max(smoothstep((bage - 7) / 13.0), late)                  # flattening and fading
        if fl >= 1:
            continue
        c0, b = interp(L['crest'], bx + 0.5), interp(L['base'], bx + 0.5)
        H0 = b - c0
        roll = s * 8.0 * smoothstep(bage / 16.0)                       # rolling forward, towards us
        if rank == 0:
            cy = b - H0 * (0.62 - 0.46 * sink) * (0.5 + 0.5 * grow) + roll * 0.6
            r = s * (2.2 + 2.0 * size) * (0.55 + 0.45 * grow) * (1 + 0.3 * sink)
        else:
            cy = b - H0 * (0.34 - 0.30 * sink) * (0.4 + 0.6 * grow) + roll
            r = s * (1.8 + 1.8 * size) * (0.5 + 0.5 * grow) * (1 + 0.4 * sink)
        r *= max(0.45, min(1.0, H0 / (22 * s)))                        # smaller where the wave is low
        sq = 1.15 + 1.0 * fl
        rx = r * (1 + 0.4 * fl)
        cy += 0.25 * r * fl
        if rank == 0 and bage < 4:
            mist.append((bx, cy - 0.6 * r, 1.7 * r, 0.6 * (1 - bage / 4) * grow))
        if rank == 0 and bage < 8:
            for x in range(int(bx - 1.3), int(bx + 2.3)):
                top = cy - r / sq * 0.5
                if top < body.get(x, (99, 0, 0))[0]:
                    body[x] = (top, fl, smoothstep((bage - 0.2) / 4.0))
        for y in range(int(cy - r - 1), int(cy + r + 2)):
            for x in range(int(bx - rx - 1), int(bx + rx + 2)):
                if not (0 <= x < N and 0 <= y < N):
                    continue
                d = math.hypot((x + 0.5 - bx) * r / rx, (y + 0.5 - cy) * sq)
                soft = 1.3 if y + 0.5 < cy else 1.3 + 2.2 * smoothstep((y + 0.5 - cy) / max(1.0, r))
                a = laced(smoothstep((r - d) / soft), fl, x, y)
                if a <= 0.02:
                    continue
                k = (cy - (y + 0.5)) * sq / r                          # 1 at its top, -1 underneath
                lit = glow_at(L, x, y)
                st = 5.8 + 3.6 * k + 1.0 * lit - 1.4 * rank * (k < 0) - 1.2 * fl
                st += 1.6 * (vnoise(x, y, 1.4, 33) - 0.5)
                old = cover.get((x, y))
                if old is None or a > old[0] or (rank == 1 and a > 0.5):
                    cover[(x, y)] = (max(a, old[0] if old else 0), st)
    for x, (top, fl, born) in body.items():                                  # the body of the foam, down to the water
        if not 0 <= x < N:
            continue
        b = interp(L['base'], x + 0.5)
        for y in range(int(math.ceil(top)), int(b) + 2):
            if (x, y) in cover and cover[(x, y)][0] > 0.9:
                continue
            depth = (y - top) / max(1.0, b + 1 - top)
            st = 6.0 - 2.6 * depth - 1.2 * fl + 0.8 * (vnoise(x, y, 2.0, 34) - 0.5)
            a = laced(born, fl, x, y)
            if a > cover.get((x, y), (0, 0))[0]:
                cover[(x, y)] = (a, st)
    for mx, my, mr, ma in mist:                                        # the burst where the lip lands, lit gold
        for y in range(int(my - mr - 1), int(my + mr / 2 + 2)):
            for x in range(int(mx - mr - 1), int(mx + mr + 2)):
                if (x, y) in f and calm_fade(art, x, y) > 0:
                    d = math.hypot(x + 0.5 - mx, (y + 0.5 - my) * 1.3) / mr
                    a = ma * smoothstep((1 - d) / 0.6) * calm_fade(art, x, y)
                    if a > 0.04 and (x, y) not in cover:
                        g = glow_at(L, x, y)
                        f[(x, y)] = mix(f[(x, y)], shade('hi_swell_spray', 4.0 + 5.0 * g), a)
    for (x, y), (a, st) in cover.items():
        if a > 0.5:
            FOAMED.add((x, y))
        if a > 0.03 and (x, y) in f:
            f[(x, y)] = mix(f[(x, y)], shade('hi_swell_foam', round(st * 4) / 4), min(1.0, a))


# ---- the spray: blown back off the crest, up and to the left

def spray_strength(P):
    """How strong the spray is at pose P: a feathering lip at frame 0, a full veil while the wave peels, gone once it
    has broken, and coming back as the next wave stands up."""
    if P <= 6:
        return 0.5 + 0.5 * smoothstep(P / 6.0)
    if P <= 17:
        return 1.0
    new = 0.5 * smoothstep((P - 18) / 14.0)                            # the next wave's crest feathering
    if P <= 25:
        return max(new, 1.0 - smoothstep((P - 17) / 8.0))
    return new


def spray(f, L, crest, P, art):
    """The veil: for each pixel above the crest, follow the wind back to the crest column it blew from; it thins with
    height, streams back in broad soft wisps, and is gold where the sun is behind it."""
    S = spray_strength(P)
    if S <= 0.02 or not crest:
        return
    Hs, dr = L['spray'], L['drift']
    hk = hook_at(L, P if P < 26 else P - 32)
    feather = (hk[0] if hk else 0.0) + 6 * L['s']                     # the lip feathers most at the hook

    def at(xf):
        i = math.floor(xf)
        if i not in crest or i + 1 not in crest:
            return None
        t = xf - i
        return (crest[i][0] * (1 - t) + crest[i + 1][0] * t, crest[i][1] * (1 - t) + crest[i + 1][1] * t)
    for y in range(0, N):
        for x in range(N):
            if (x in crest and y >= crest[x][0] - 0.5) or (x, y) in FOAMED:
                continue
            for u0 in (0.0, 0.5 * Hs, Hs):                          # follow the wind back to the crest
                u, cw = u0, None
                for _ in range(8):
                    back = dr * u * (0.35 + 0.9 * u / Hs)
                    cw = at(x + back)
                    if cw is None:
                        break
                    u = 0.5 * u + 0.5 * max(0.0, cw[0] - (y + 0.5))
                if cw is not None:
                    break
            if cw is None or u <= 0.3 or u > Hs * 1.5:
                continue
            x0 = x + dr * u * (0.35 + 0.9 * u / Hs)
            near = 0.4 + 0.6 * math.exp(-((x0 - feather) / (16 * L['s'])) ** 2)
            reach = Hs * (0.55 + 0.7 * vnoise(x0 / (7.0 * L['s']), 0.3, 1.0, 52))
            a = S * cw[1] * near * math.exp(-(u / reach) ** 1.5) * smoothstep(u / 1.5)
            puff = vnoise((x + 1.6 * P) / 3.2, y / 2.6, 1.0, 51)         # soft puffs carried off on the wind
            a *= (0.35 + 0.9 * puff) * 1.7
            a *= calm_fade(art, x, y)
            wisp = puff
            if a < 0.05:
                continue
            g = glow_at(L, x, y)
            col = shade('hi_swell_spray', round((5.6 + 4.4 * g + 0.8 * wisp) * 2) / 2)
            f[(x, y)] = mix(f[(x, y)], col, min(0.9, round(a * 12) / 12))


# ---- the surfer

SURFER = {
    'top': ["..d...",
            ".dd...",
            "d.dd..",
            "..dd..",
            ".d.d..",
            "wwwwwq"],
    'drop': [".d....",
             ".dd...",
             "d.dd..",
             "..d.d.",
             "...d.d",
             "..wwww",
             "....qq"],
    'carve': ["...d..",
              "..dd..",
              ".ddd.d",
              "..dd..",
              ".d..d.",
              "wwwwww"],
    'trim': ["..d...",
             ".ddd..",
             "d.d.d.",
             "..dd..",
             ".d..d.",
             "qwwwww"],
    'up': ["....d.",
           "...dd.",
           "..d.dd",
           "..dd..",
           ".d.d..",
           "ww....",
           "..ww.."],
    'prone': ["..d...",
              "wwddd.",
              ".....q"],
    'kneel': ["..d...",
              ".ddd..",
              "d..d..",
              "wwwwwq"],
}
SCOL = {'d': '#141826', 'w': '#FBF8EE', 'q': '#C8D6E2'}

# the ride, pose by pose: (column, share of the way down the face, sprite)
RIDE = {0: (24, 0.13, 'top'), 1: (24, 0.13, 'top'), 2: (25, 0.22, 'drop'), 3: (27, 0.38, 'drop'),
        4: (29, 0.55, 'drop'), 5: (31, 0.70, 'drop'), 6: (33, 0.80, 'carve'), 7: (35, 0.80, 'carve'),
        8: (37, 0.70, 'up'), 9: (39, 0.60, 'trim'), 10: (41, 0.54, 'trim'), 11: (43, 0.50, 'trim'),
        12: (45, 0.47, 'trim'), 13: (47, 0.45, 'trim'), 14: (49, 0.43, 'trim'), 15: (51, 0.40, 'trim'),
        16: (53, 0.36, 'trim'), 17: (55, 0.28, 'up'), 18: (57, 0.14, 'up'), 19: (58, 0.0, 'up'),
        20: (59, -0.25, 'up'),
        27: (24, 0.12, 'prone'), 28: (24, 0.12, 'prone'), 29: (24, 0.12, 'prone'), 30: (24, 0.13, 'kneel'),
        31: (24, 0.13, 'kneel')}


def ride_at(L, P):
    """Where the board is at pose P: (column, row), or None. On the face the surfer stands a little lower, clear of
    the clock's space."""
    if P not in RIDE:
        return None
    x, v, name = RIDE[P]
    if not L is ART:
        v = max(v, 0.16) if P < 19 or P > 26 else v
    age = P if P < 26 else P - 32
    c0, b = interp(L['crest'], x + 0.5), interp(L['base'], x + 0.5)
    c = b - (b - c0) * height(age)
    return x, c + v * (b - c) + 1, c, name


def surfer(f, L, P):
    """The tiny surfer, dark against the bright face, on a white board. Going over the back, only what is above the
    crest shows."""
    r = ride_at(L, P)
    if r is None:
        return
    x, y_board, c, name = r
    rows = SURFER[name]
    y0 = int(round(y_board)) - len(rows) + 1
    x0 = x - 2
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in SCOL:
                q = (x0 + i, y0 + j)
                if P >= 19 and P < 26 and q[1] >= interp(L['crest'], q[0] + 0.5) - 0.5:
                    continue
                if q in f:
                    f[q] = SCOL[ch]


def trail(f, L, P, art):
    """The white line the board leaves on the face, fading over a few poses."""
    pts = [ride_at(L, Q) for Q in range(max(2, P - 4), P + 1) if Q < 19]
    pts = [(Q, r) for Q, r in zip(range(max(2, P - 4), P + 1), pts) if r]
    for (Q0, r0), (Q1, r1) in zip(pts, pts[1:]):
        a = 0.8 * (1 - (P - Q1) / 5.0)
        for (x, y) in pk.line(r0[0] - 2, r0[1], r1[0] - 2, r1[1]):
            if (x, y) in f and calm_fade(art, x, y) > 0.99:
                f[(x, y)] = mix(f[(x, y)], '#E8F4F0', a)


# ---- composing

def scene(P, art):
    """The sea, the waves, the foam and the spray at pose P (fractional poses lie between two)."""
    L = ART if art else FACE
    f = dict(backdrop(art))
    FOAMED.clear()
    crest = {}
    if P >= 32 - RISE:
        wave(f, L, P - 32, art, crest)                                  # the next wave, rising behind
    now = {}
    wave(f, L, P, art, now)
    for x, (c, w) in now.items():
        if x not in crest or c < crest[x][0]:
            crest[x] = (c, w)
    spray(f, L, crest, P, art)
    return f


def frame(k, art):
    """Frame k: the scene at its pose, blended evenly with the scene a third and two thirds of a pose before, so that what moves
    steps through a half-way colour and no large edge jumps all at once; then the surfer and the board's trail,
    crisp, on top."""
    L = ART if art else FACE
    P = pose(k)
    a, b, c3 = scene(P, art), scene(P - 1 / 3, art), scene(P - 2 / 3, art)
    f = {q: (c if b[q] == c == c3[q] else hexc([(rgb(c)[i] + rgb(b[q])[i] + rgb(c3[q])[i]) / 3 for i in range(3)]))
         for q, c in a.items()}
    trail(f, L, P, art)
    surfer(f, L, P)
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'swell')


KEYS = [0, 6, 12, 18, 24, 30, 36, 44]


def moments():
    """Eight moments of each version, at 8x, and at 1x and 2x together."""
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        folder = os.path.join(pk.DESIGNS, SLUG)
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))


KEEP = [pk.stops_colour(SKY, y) for y in range(30)]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
        ks = [int(a) for a in sys.argv[2:]] or KEYS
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
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, skies={'gold afternoon': SKY}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
