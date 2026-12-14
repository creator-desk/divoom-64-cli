"""riverboat-jazz: Riverboat Jazz, the second of Music III: Summer Festival. A wide, calm river at sunset: the sun sits
large and low behind a far wooded bank and lays a broad path of gold on the water. A white wedding-cake steamboat
crosses it side-on, heading right: a white hull, a main deck and a boiler deck with lamps just coming on, a hurricane
roof, two tall black stacks with small crowns at the bow, and a big red paddlewheel at the
stern that churns the gold water and throws up gold spray. On the top deck a band of five in straw boaters and
waistcoats plays early jazz: a trumpet, a trombone, a clarinet, a banjo and a tuba. Two couples dance on the deck
below. Near us, a heron stands on a snag in the shallows. The art version shows a larger boat with a third tier (the
texas deck) and a little pilothouse, the stacks' smoke trailing back over a sky of long soft clouds, and the sun's
whole disc in the sky.

The wheel has ten spokes: with a count that is not a multiple of four, an upright spoke never meets a level one, so
it never makes a cross. Its gaps are shaded, as its far flange would shade them, so it reads as one wheel.

The story, once a loop, with quiet before and after: the band swings on the beat, the banjo strumming and the tuba
bouncing. Then the trumpet lifts for its solo and its bell catches the sun, the others dropping back, while the sun
sinks a step, the deck lamps warm and the heron taps one foot to the beat as the boat passes. The trumpet comes down,
the band plays on together and the light eases back so that the loop joins.

All the while the wheel turns, one full turn a loop, and its spray falls in gold drops; slow V-shaped ripples spread
from the bow; smoke puffs from the stacks on the beat. The boat holds its place: the water's light runs past it.

Everything that steps moves on one shared beat of three frames, two that may change and a third that holds
(`pose()`), so nothing goes on, off and on again in under 0.6 s. On the face the clock and date sit on the still
evening sky; everything below row 28 may move, and the stacks and their smoke stay in the right-hand column."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_kit as sk  # noqa: E402
from stage_kit import C, N, INK, mix, noise, put, stops_colour  # noqa: E402

SLUG = 'riverboat-jazz'
FRAMES = 48
SPEED = 200
POSES = 32
META = {"title": "Riverboat Jazz", "category": "creative",
        "description": "A white paddle steamer crosses a river of gold at sunset, a jazz band playing on its top deck "
                       "while the red wheel churns the water. #music #jazz #pixelart"}

sk.register_ramps({name: sk.make_ramp(keys) for name, keys in {
    'rj_white': ['#2C1A34', '#6A4462', '#B48496', '#EBC8BC', '#FFF6E4'],
    'rj_red':   ['#2A0A18', '#6C1428', '#B42A32', '#E85A3C', '#FFA470'],
    'rj_straw': ['#3A2414', '#7E5A28', '#C89C48', '#F2D486', '#FFF6D0'],
}.items()})


def S(ramp, step):
    return C(sk.shade(ramp, step))


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    k %= FRAMES
    return k // 3 * 2 + min(k % 3, 1)


def beat(k):
    """Which beat frame k is in (0..15): a beat is three frames."""
    return (k % FRAMES) // 3


# ---- the story (frames)

SOLO = (15, 33)              # the trumpet is up from the first to before the second
LAMPS = (6, 21, 30, 45)      # the lamps warm from the first frame to the second, hold, and ease back by the last
SUN_DOWN = (15, 21, 33, 42)  # the sun sinks a row from the first to the second, and comes back between the last two
TAPS = (15, 33)              # the heron taps its foot to the beat between these frames

# ---- each version's layout

FACE = dict(sky=[(0, '#1C1D4C'), (10, '#2A235E'), (18, '#47296A'), (24, '#70326C'), (28, '#A84464'), (31, '#DA6A4E'),
                 (34, '#FAA852'), (36, '#FFD272')],
            horizon=36, sun=(9.0, 35.5, 7.5), bank=31,
            water=[(0, '#FFC864'), (5, '#F49A4A'), (11, '#D86A4A'), (19, '#A8485A'), (27, '#7A365C')],
            hull=(16, 46, 50, 62), main=(17, 42, 45, 58), boiler=(19, 37, 40, 55), roof=(17, 36, 56),
            texas=None, band=(19, 29), band_floor=36, pilot=None, stacks=((57, 13), (60, 12)),
            wheel=(9, 44, 7.5), heron=(50, 51), dancers=((25, 37), (40, 37)))
ART = dict(sky=[(0, '#22205A'), (9, '#3C2868'), (17, '#6E3470'), (24, '#B04C66'), (29, '#E8784E'), (34, '#FFB458'),
                (37, '#FFDA7C')],
           horizon=37, sun=(10.0, 25.0, 9.0), bank=32,
           water=[(0, '#FFD06C'), (5, '#F8A44C'), (12, '#E0764A'), (20, '#B4505A'), (27, '#80385C')],
           hull=(20, 50, 55, 63), main=(21, 44, 49, 60), boiler=(23, 37, 42, 57), roof=(21, 36, 58),
           texas=(27, 30, 34, 50), band=(25, 22), band_floor=29, pilot=(52, 28, 56), stacks=((58, 10), (61, 9)),
           wheel=(11, 47, 9.0), heron=(50, 52), dancers=((29, 38), (44, 38)))
LAYOUT = {False: FACE, True: ART}


def ease(u):
    return sk.ease(u)


def story(k, marks):
    """0..1 for a light that rises between marks[0] and marks[1] and falls between marks[2] and marks[3]. It moves on
    the beat too: frame k is read as its pose's place in the loop, so the beat's held frame holds the light."""
    a, b, c, d = marks
    t = pose(k) * FRAMES / POSES
    return ease((t - a) / (b - a)) - ease((t - c) / (d - c))


# ---- sky, sun, bank and river

def sun_y(k, L):
    return L['sun'][1] + (1 if pose(k) >= pose(SUN_DOWN[1]) and pose(k) < pose(SUN_DOWN[3]) else 0)


def sky_and_sun(f, k, L, art):
    cx, _, r = L['sun']
    cy = sun_y(k, L)
    h = L['horizon']
    for y in range(h):
        for x in range(N):
            c = stops_colour(L['sky'], y)
            d = math.hypot(x - cx, (y - L['sun'][1]) * 1.25)
            halo = 0.62 * max(0.0, 1 - d / (22 if art else 17)) ** 2
            if not art and y < 28:
                halo *= 0.6
            c = mix(c, '#FFC070', halo)
            if art:
                c = cloud(c, x, y, cx)
            d = math.hypot(x - cx, y - cy)
            if d <= r:
                c = mix('#FFF6C8', '#FFC458', ease((d - r * 0.35) / (r * 0.65)))
            elif d <= r + 0.9:
                c = mix(c, '#FFD070', 0.6 * (r + 0.9 - d))
            put(f, x, y, C(c))


# Long soft clouds over the art version's sky: (middle column, row, half length, thickness)
CLOUDS = [(33, 10, 17, 1.9), (50, 15, 10, 1.3), (22, 4, 10, 1.2)]


def cloud(c, x, y, sun_x):
    """A sky colour with the clouds over it: violet on top, lit pink and gold underneath, more so near the sun."""
    for mx, my, half, th in CLOUDS:
        u = (x - mx) / half
        if abs(u) >= 1:
            continue
        body = th * (1 - u * u) ** 0.6
        v = (y - my - 0.5 * math.sin(2.2 * u + mx)) / max(0.3, body)
        if abs(v) < 1.25:
            near = max(0.0, 1 - abs(x - sun_x) / 40)
            a = ease((1.25 - abs(v)) / 0.7) * (0.75 if v > 0 else 0.55)
            lit = mix('#E2808A', '#FFC07C', near) if v > -0.1 else '#7A4688'
            c = mix(c, lit, round(4 * a) / 4)
    return c


def bank_top(x, L):
    """The far bank's tree line: rounded crowns of uneven height."""
    b = L['bank']
    crowns = [(-2, 3.0, 2.5), (5, 2.5, 1.5), (11, 3.5, 2.8), (17, 2.6, 1.8), (23, 3.2, 2.6), (30, 2.4, 1.6),
              (36, 3.4, 2.4), (43, 2.6, 1.4), (49, 3.6, 2.8), (56, 2.8, 2.0), (62, 3.2, 2.6)]
    top = b + 3
    for cxx, w, hgt in crowns:
        u = (x - cxx) / w
        if abs(u) < 1:
            top = min(top, b + 3 - hgt * math.sqrt(1 - u * u))
    return round(top)


def bank(f, L):
    h = L['horizon']
    cx = L['sun'][0]
    for x in range(N):
        t = bank_top(x, L)
        for y in range(t, h):
            near = max(0.0, 1 - abs(x - cx) / 16)
            c = mix('#3A2040', '#4E2A48', (y - t) / 5)
            if y == t:
                c = mix(c, '#E8804A', 0.25 + 0.6 * near)
            elif y == t + 1:
                c = mix(c, '#C05A48', 0.35 * near)
            put(f, x, y, C(c))
        put(f, x, h - 1, C(mix('#5A3048', '#E08850', max(0.0, 1 - abs(x - cx) / 14))))


def water(f, k, L, art):
    h = L['horizon']
    cx = L['sun'][0]
    for y in range(h, N):
        j = y - h
        for x in range(N):
            c = stops_colour(L['water'], j)
            w = 3.0 + 0.85 * j
            path = math.exp(-((x - cx) / w) ** 2)
            c = mix(c, '#FFE38C', 0.85 * path)
            # long level bars, fixed in place: light runs along them to the left, past the boat
            s = math.sin(x * 0.23 + y * 2.7 + 3 * noise(y, 1, 5)) + 0.8 * math.sin(x * 0.11 - y * 1.9 + 1.0)
            if s > 1.35 and j > 0:
                run = 0.5 + 0.5 * math.cos(2 * math.pi * ((x + 2.0 * pose(k)) / 24.0 + 0.37 * y))
                c = mix(c, '#FFF2B0' if path > 0.25 else '#F8A058', (0.25 + 0.35 * round(run * 3) / 3) * (0.5 + path))
            elif s < -1.45:
                c = mix(c, '#6A2E58', 0.25 * (1 - path))
            put(f, x, y, C(c))


# ---- the boat

def white(step):
    return S('rj_white', step)


def boat(f, k, L, art):
    lamp = story(k, LAMPS)
    xs, top, wl, xb = L['hull']
    # the hull: a bright guard, white sides, a red stripe at the waterline, a raked bow
    for y in range(top, wl + 1):
        j = y - top
        x1 = xb - max(0, j - 1) - (1 if j >= wl - top - 1 else 0)
        for x in range(xs, x1 + 1):
            if j == 0:
                p = white(9.6 if x > xs + 1 else 8.4)
            elif y == wl:
                p = S('rj_red', 4.4)
            else:
                p = white(7.4 - 0.5 * j)
            put(f, x, y, p)
        put(f, x1 + 1, y, C(INK) if j else white(8.0))
    # the main deck: open and lamplit under a scalloped eave, with thin white posts and a low railing
    x0, y0, y1, x1 = L['main']
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            inside = mix('#4A2A46', '#6A3A4C', (y - y0) / max(1, y1 - y0))
            put(f, x, y, C(mix(inside, '#C08048', 0.5 * lamp * (1 - abs(((x - x0) % 5) - 2.5) / 5))))
    for x in range(x0, x1 + 1, 5):
        for y in range(y0, y1 + 1):
            put(f, x, y, white(7.6))
    for x in range(x0, x1 + 1):
        put(f, x, y0, white(6.4 if x % 2 else 4.2))
        put(f, x, y1, white(8.8 if x % 2 == 0 else 6.2))
    for x in range(x0 + 2, x1 - 1, 5):
        put(f, x, y0 + 1, C(mix('#9A6444', '#FFE6A0', lamp)))
    # the boiler deck: its floor is the main deck's roof, a cabin with lit windows, a railing along its front
    bx0, by0, by1, bx1 = L['boiler']
    for x in range(x0 - 1, x1 + 2):
        put(f, x, y0 - 1, white(9.8 if x % 3 else 8.6))
    for y in range(by0, by1 + 1):
        for x in range(bx0, bx1 + 1):
            put(f, x, y, white(5.6 + 0.5 * (y - by0)))
    for x in range(bx0 + 2, bx1 - 1, 4):
        for y in (by0 + 1, by0 + 2):
            put(f, x, y, C(mix('#5A3450', '#FFD27A', lamp * (0.7 if y == by0 + 1 else 1.0))))
    for x in range(bx0 - 2, bx1 + 3):
        put(f, x, by1, white(8.8 if x % 2 == 0 else 4.0))
    # the hurricane roof: a bright edge with a little gold trim, the band's railing on it
    rx0, ry, rx1 = L['roof']
    for x in range(rx0, rx1 + 1):
        put(f, x, ry, white(10 if x % 4 else 8.8))
    for x in range(rx0, rx1 + 1, 4):
        put(f, x, ry, S('st_brass', 8.4))


def rail(f, x0, x1, y):
    """A thin railing at the band's knees: a top rail and posts."""
    for x in range(x0, x1 + 1):
        put(f, x, y, white(9.4))


def pilothouse(f, L):
    if not L['pilot']:
        return
    x0, top, x1 = L['pilot']
    roof = L['roof'][1]
    for y in range(top + 1, roof):
        for x in range(x0, x1 + 1):
            put(f, x, y, white(8.6 if x < x1 else 6.4))
    for x in range(x0 + 1, x1):
        put(f, x, top + 2, C('#5A3858'))
        put(f, x, top + 3, C('#7A4A60'))
    for x in range(x0 - 1, x1 + 2):
        put(f, x, top, C('#2A1C30'))
    put(f, (x0 + x1) // 2, top - 1, S('st_brass', 8.0))


def texas(f, k, L):
    if not L['texas']:
        return
    x0, y0, y1, x1 = L['texas']
    lamp = story(k, LAMPS)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(f, x, y, white(6.2 + 0.4 * (y - y0)))
    for x in range(x0 + 2, x1 - 1, 3):
        put(f, x, y0 + 2, C(mix('#5A3450', '#FFD27A', lamp)))
    for x in range(x0 - 1, x1 + 2):
        put(f, x, y0 - 1, white(10 if x % 3 else 8.8))


def stacks(f, k, L, art):
    roof = L['roof'][1]
    for i, (x, top) in enumerate(L['stacks']):
        for y in range(top + 2, roof):
            put(f, x, y, S('st_black', 5.2 if i else 3.6))
            put(f, x + 1, y, S('st_black', 2.0 if i else 1.4))
        crown = ['k.k.k', 'kkkkk', '.kkk.']
        for j, row in enumerate(crown):
            for i2, ch in enumerate(row):
                if ch == 'k':
                    put(f, x - 1 + i2, top - 1 + j, S('st_black', 4.6 if i2 < 2 else 2.4))


def smoke(f, k, L, art):
    """Soft puffs from the stacks on the beat, one from each in turn every four beats, rising, growing and thinning,
    lit pink on the sun's side. On the face they stay in the right-hand column."""
    for i, (x, top) in enumerate(L['stacks']):
        for n in range(4):
            age = (pose(k) + 8 * n + 4 * i) % 32          # poses since this puff left
            life = 24.0
            if age > life:
                continue
            u = age / life
            px = x + 0.5 + (1.5 if not art else -13.0 * u) * u + 0.6 * math.sin(u * 3 + i)
            py = top - 1.5 - (top + 2 if not art else 7) * u ** 0.9
            rad = 1.2 + (2.6 if not art else 3.4) * u
            a = 0.9 * (1 - u) ** 1.3 * min(1.0, age / 1.5)
            for y in range(int(py - rad - 1), int(py + rad + 2)):
                for xx in range(int(px - rad - 1), int(px + rad + 2)):
                    if not art and xx < 55:
                        continue
                    d = math.hypot(xx - px, (y - py) * 1.15) / rad
                    fade = 1.0 if art else ease((xx - 54.5) / 3.0)      # thins out towards the clock's column
                    if d < 1 and (xx, y) in f:
                        lit = mix('#8A6C9C', '#F6C8BC', ease(0.5 - (xx - px) / (2 * rad)))
                        f[(xx, y)] = C(mix(f[(xx, y)][1], lit, round(4 * a * fade * (1 - d * d) ** 0.7) / 4))


# ---- the paddlewheel and its spray

def wheel(f, k, L):
    """The stern wheel seen end on: a red rim, twelve thin spokes and the paddle blades across the rim, turning
    clockwise (the stern side rises) one full turn a loop, a step on each pose. Each pixel takes the part that
    covers most of it, so that the spokes stay thin lines and never thicken into a cross."""
    cx, cy, r = L['wheel']
    turn = 2 * math.pi * pose(k) / POSES
    spokes = 10
    for y in range(int(cy - r - 2), int(cy + r + 3)):
        for x in range(int(cx - r - 2), int(cx + r + 3)):
            cover = {'blade': 0, 'rim': 0, 'spoke': 0, 'hub': 0}
            for i in range(4):
                for j in range(4):
                    sx, sy = x - cx + (i + 0.5) / 4 - 0.5, y - cy + (j + 0.5) / 4 - 0.5
                    d = math.hypot(sx, sy)
                    a = (math.atan2(sy, sx) - turn) % (2 * math.pi)
                    off = ((a * spokes / (2 * math.pi) + 0.5) % 1.0 - 0.5) * 2 * math.pi / spokes * d   # px from a spoke
                    if d < 1.7:
                        cover['hub'] += 1
                    elif r - 2.4 < d < r + 1.0 and abs(off) < 0.55:
                        cover['blade'] += 1
                    elif r - 1.4 < d < r - 0.3:
                        cover['rim'] += 1
                    elif d < r - 1.0 and abs(off) < 0.42:
                        cover['spoke'] += 1
            part, n = max(cover.items(), key=lambda kv: kv[1])
            if n < 6:
                if math.hypot(x - cx, y - cy) < r - 0.6 and (x, y) in f:      # the far flange's shade, seen through
                    f[(x, y)] = C(mix(f[(x, y)][1], '#B4403A', 0.36))
                continue
            low = 1.0 if y > cy else 0.0
            p = {'hub': S('st_brass', 7.4 if math.hypot(x - cx, y - cy) < 0.8 else 5.2),
                 'blade': S('rj_red', 2.6 - 0.6 * low),
                 'rim': S('rj_red', 6.4 - 1.4 * low),
                 'spoke': S('rj_red', 4.4 - 0.8 * low)}[part]
            put(f, x, y, p)
    # the frame that holds it to the stern: two white beams to the axle
    xs = L['hull'][0]
    for x in range(round(cx) + 2, xs + 1):
        put(f, x, round(cy) - 3, white(8.4))
        put(f, x, L['hull'][1] - 1, white(7.0))


def wake(f, k, L, river):
    """The boat's reflection broken in the gold, and the bow wave: a V that spreads back from the bow, its near
    arm coming towards us, with slow ripples running out along it."""
    xs, top, wl, xb = L['hull']
    for y in range(wl + 1, N):
        j = y - wl
        for x in range(N):
            if (x, y) not in river or f.get((x, y)) != river[(x, y)]:
                continue
            c = river[(x, y)][1]
            # the reflection: the hull's white, then the decks' shade, broken by the level streaks
            if xs + j // 2 <= x <= xb - 3 - j and j <= 5:
                broken = (x * 7 + y * 3) % 5 != 0
                c = mix(c, '#FFF0DC' if j <= 2 else '#C88C8C', (0.38 - 0.06 * j) * broken)
            # the bow wave
            u = xb - x
            if u > 0:
                v = j - 0.36 * u
                arm = math.exp(-(v / 0.9) ** 2) * min(1.0, u / 4) * max(0.0, 1 - u / 46)
                run = 0.5 + 0.5 * math.cos(2 * math.pi * (u / 7.0 - pose(k) / 8.0))
                c = mix(c, '#FFF2D0', round(4 * arm * (0.35 + 0.4 * run)) / 4)
                inner = math.exp(-((j - 0.18 * u) / 0.8) ** 2) * min(1.0, u / 6) * max(0.0, 1 - u / 30)
                c = mix(c, '#FFE6B8', round(4 * 0.3 * inner * run) / 4)
            f[(x, y)] = C(c)


def wheel_water(f, k, L, river):
    """The wheel's lowest buckets go under: the river over them, then gold foam churned up where they leave it."""
    cx, cy, r = L['wheel']
    wl = L['hull'][2]
    for x in range(int(cx - r - 2), int(cx + r + 3)):
        for y in range(wl + 1, int(cy + r + 3)):
            if (x, y) in river:
                f[(x, y)] = river[(x, y)]
        for y in range(wl, wl + 4):
            if (x, y) not in f:
                continue
            churn = 0.5 + 0.5 * math.sin(x * 1.1 + y * 2.3 + 2 * math.pi * pose(k) / 6)
            a = (0.75 - 0.18 * (y - wl)) * (0.55 + 0.45 * round(churn * 2) / 2)
            a *= 1.0 if abs(x - cx) < r - 1 else 0.5
            f[(x, y)] = C(mix(f[(x, y)][1], '#FFF2C0', a))


def spray(f, k, L):
    """Gold drops lifted by the rising buckets on the stern side, thrown up and back and falling into the river,
    and a low fan of spray behind the wheel that swells and settles on the beat."""
    cx, cy, r = L['wheel']
    wl = L['hull'][2]
    for i in range(8):
        age = (pose(k) + 4 * i + (i % 2) * 2) % 16                  # poses since this drop left the wheel
        life = 11.0
        if age > life:
            continue
        t = age / life
        a0 = math.radians(236 + 9 * (i % 6))                        # where on the rim it leaves: over the top, stern side
        x0, y0 = cx + (r + 0.4) * math.cos(a0), cy + (r + 0.4) * math.sin(a0)
        x = x0 - (2.5 + 1.5 * (i % 3)) * t
        y = y0 - (6.0 + i % 3) * t + 13.0 * t * t
        bright = round(4 * math.sin(math.pi * min(1.0, t * 1.05)) ** 0.5) / 4
        for dx, dy, w in ((0, 0, 1.0), (0, 1, 0.45)):
            q = (round(x) + dx, round(y) + dy)
            if q in f and q[0] >= 0 and q[1] <= wl + 1:
                f[q] = C(mix(f[q][1], '#FFF8DC', w * bright))
    fan = 0.55 + 0.45 * math.cos(2 * math.pi * pose(k) / 4)
    for y in range(wl - 3, wl + 1):
        for x in range(0, int(cx - r * 0.6)):
            d = math.hypot((x - (cx - r * 0.75)) / 3.2, (y - wl - 0.5) / 2.6)
            if d < 1 and (x, y) in f:
                f[(x, y)] = C(mix(f[(x, y)][1], '#FFEDB0', round(4 * 0.8 * fan * (1 - d)) / 4))


# ---- people. Little figures, 5 wide: a straw boater, a face, a shirt and waistcoat

SKINS = ['st_skin_b', 'st_skin_a', 'st_skin_d', 'st_skin_e', 'st_skin_c']
VESTS = ['rj_red', 'st_cloth_violet', 'st_cloth_green', 'st_cloth_teal', 'st_cloth_blue']
FIG = ['.HHH.',      # a straw boater: crown and brim
       'BBBBB',
       '.efe.',      # the face, its eyes in the brim's shade
       '.fFf.',
       'svwvs',      # shirt sleeves, and a waistcoat open over the shirt
       'svwvs',
       '.ddd.']      # trousers, at the rail


def figure(x, y, skin, vest, full=False):
    """A player from the front as cells, top left at (x, y). full: the waistcoat buttoned over the shirt."""
    g = {'H': S('rj_straw', 9.0), 'B': S('rj_straw', 7.6), 'f': S(skin, 7.0), 'F': S(skin, 5.6), 'e': S(skin, 2.6),
         's': S('st_cloth_white', 7.4), 'w': S('st_cloth_white', 9.0) if not full else S(vest, 5.4),
         'v': S(vest, 6.4), 'V': S(vest, 4.6), 'd': C('#2A2034')}
    return {(x + i, y + j): g[ch] for j, row in enumerate(FIG) for i, ch in enumerate(row) if ch in g}


EDGE = '#2C1834'      # the soft dark edge between a figure and the bright sky


def ink_round(f, cells, floor, sky_below=lambda x: 99, ceiling=0):
    """Paint cells with a soft dark edge round them where it falls on the sky (above row `sky_below` or the
    bank's tree line), above row `floor`."""
    for (x, y) in cells:
        for i, j in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            q = (x + i, y + j)
            if q not in cells and ceiling <= q[1] < floor and q in f and q[1] < sky_below(q[0]):
                f[q] = C(mix(f[q][1], EDGE, 0.8))
    for q, c in cells.items():
        put(f, *q, c)


BAND_X = (0, 7, 13, 21, 29)     # each player's left column, from the band's first


def band(f, k, L, art):
    """The five players on the top deck, from the left: trumpet (its bell to the left, towards the sun),
    clarinet, banjo, tuba and trombone (its slide to the right)."""
    bx, top = L['band']
    b = beat(k)
    solo = SOLO[0] <= k < SOLO[1]
    gold, hi, lo = S('st_brass', 8.0), S('st_brass', 9.8), S('st_brass', 5.8)
    ry = L['band_floor']
    rail(f, bx - 4, bx + BAND_X[4] + 7, ry - 1)
    cells = {}
    # trumpet
    x = bx + BAND_X[0]
    cells.update(figure(x, top, SKINS[0], VESTS[0]))
    glint = story(k, (SOLO[0] + 2, SOLO[0] + 5, SOLO[1] - 5, SOLO[1] - 1))
    if not solo:
        for i in (1, 2, 3):
            cells[(x + 1 - i, top + 3)] = gold
        cells[(x, top + 4)] = S(SKINS[0], 6.4)
        cells.update({(x - 3, top + 2): lo, (x - 3, top + 4): lo, (x - 4, top + 2): hi, (x - 4, top + 3): gold,
                      (x - 4, top + 4): gold})
    else:
        cells.update({(x, top + 3): gold, (x - 1, top + 2): gold, (x - 2, top + 1): gold, (x, top + 4): S(SKINS[0], 6.4)})
        bell = C(mix(sk.shade('st_brass', 9.8), '#FFFFF4', glint))
        cells.update({(x - 3, top): gold, (x - 3, top - 1): bell, (x - 4, top): bell, (x - 4, top + 1): lo,
                      (x - 2, top - 1): lo})
    # clarinet: a dark pipe from the mouth straight down the shirt, its bell swinging out a little on the beat
    x = bx + BAND_X[1]
    cells.update(figure(x, top, SKINS[1], VESTS[1]))
    sway = 0 if solo else b % 2
    pipe, keys = C('#1E1622'), S('st_chrome', 8.6)
    cells.update({(x + 2, top + 3): pipe, (x + 2, top + 4): pipe, (x + 2 + sway, top + 5): keys,
                  (x + 1 + sway, top + 6): pipe, (x + 2 + sway, top + 6): pipe, (x + 3 + sway, top + 6): pipe,
                  (x + 1, top + 4): S(SKINS[1], 6.6), (x + 3, top + 5 - sway): S(SKINS[1], 6.6)})
    # banjo: a round pale head across the body, its neck up to the right; the hand strums on the beat
    x = bx + BAND_X[2]
    cells.update(figure(x, top, SKINS[2], VESTS[2], full=True))
    head = C('#F6E8C8')
    for q in ((1, 4), (2, 4), (0, 5), (1, 5), (2, 5), (3, 5), (1, 6), (2, 6)):
        cells[(x + q[0], top + q[1])] = head
    cells[(x + 3, top + 4)] = S('st_wood', 4.0)
    for i in (1, 2, 3):
        cells[(x + 3 + i, top + 4 - i)] = S('st_wood', 5.6)
    cells[(x + 6, top)] = S('st_wood', 3.6)
    cells[(x + 1 + (k // 3 + 1) % 2 * 0, top + 5 - (pose(k) % 2))] = S(SKINS[2], 6.0)
    # tuba: a big gold coil in front, the bell up over the right shoulder; the player bounces on the beat
    x = bx + BAND_X[3]
    up = 0 if solo else (b % 2)
    tuba = figure(x, top - up, SKINS[3], VESTS[3])
    for q in ((1, 4), (2, 4), (3, 4), (0, 5), (1, 5), (3, 5), (4, 5), (1, 6), (2, 6), (3, 6)):
        tuba[(x + q[0], top - up + q[1])] = gold
    tuba[(x + 2, top - up + 5)] = C('#4A2A18')
    tuba[(x + 1, top - up + 4)] = hi
    tuba[(x + 3, top - up + 6)] = lo
    for q in ((4, 3), (5, 2), (5, 1), (6, 0), (5, 0), (7, 0), (6, 1)):
        tuba[(x + q[0], top - up + q[1])] = hi if q == (6, 0) else gold
    cells.update(tuba)
    # trombone: the bell and the slide to the right; the slide goes out and in on the beat
    x = bx + BAND_X[4]
    cells.update(figure(x, top, SKINS[4], VESTS[4]))
    out = 0 if solo else 2 * (b % 2)
    cells.update({(x + 4, top + 3): gold, (x + 5, top + 2): gold, (x + 6, top + 1): hi, (x + 6, top + 2): gold,
                  (x + 6, top + 3): lo, (x + 4, top + 4): S(SKINS[4], 6.4)})
    for i in range(5, 6 + out):
        cells[(x + i, top + 4)] = S('st_brass', 7.2)
    cells[(x + 6 + out, top + 5)] = S('st_brass', 6.0)
    cells[(x + 6 + out, top + 4)] = S('st_brass', 7.2)
    ink_round(f, cells, ry - 1, lambda x: bank_top(x, L), 0 if art else 28)


def dancers(f, k, L):
    """Two couples on the deck below the band, hand in hand, stepping and swinging in turn on the beat."""
    b = beat(k)
    for n, (x, y) in enumerate(L['dancers']):
        step = (b + 2 * n) % 4
        open_ = step in (1, 2)
        man = {'h': S('st_hair_black', 3.0 if n == 0 else 1.0), 'f': S(SKINS[(n + 2) % 5], 7.0),
               's': S('st_cloth_blue' if n == 0 else 'st_cloth_green', 6.4), 'v': S('st_cloth_blue' if n == 0 else 'st_cloth_green', 4.6),
               'd': C('#2E2440')}
        woman = {'h': S('st_hair_copper' if n else 'st_hair_black', 5.0 if n else 3.4), 'f': S(SKINS[(n + 3) % 5], 7.2),
                 'r': S('rj_red' if n == 0 else 'st_cloth_gold', 6.6), 'R': S('rj_red' if n == 0 else 'st_cloth_gold', 5.0)}
        cells = {}
        gap = 1 if open_ else 0
        for j, row in enumerate(['hh', 'ff', 'sv', 'dd']):
            for i, ch in enumerate(row):
                cells[(x + i - gap, y + j)] = man[ch]
        for j, row in enumerate(['.hh', '.ff', '.rr', 'rrR' if step % 2 else 'rRr']):
            for i, ch in enumerate(row):
                if ch in woman:
                    cells[(x + 2 + i + gap, y + j)] = woman[ch]
        if step % 2:
            cells[(x + 5 + gap, y + 3)] = woman['R']
        else:
            cells[(x + 1 + gap, y + 3)] = woman['R']
        for i in range(2 - gap, 3 + gap + 1):
            cells[(x + i, y + 2)] = cells.get((x + i, y + 2), S(SKINS[(n + 2) % 5], 6.2))
        for q, c in cells.items():
            put(f, *q, c)


# ---- the heron, on a snag near us

HERON = {'N': '#9AA4C8', 'W': '#F2F2F8', 'k': '#1E2244', 'G': '#7C88B4', 'g': '#454E7C', 'b': '#F2C454', 'l': '#A88058', 's': '#3E2630'}
HERON_ROWS = ["...WWkk...",
              "bbbWNN.k..",
              "....N.....",
              ".....N....",
              ".....N....",
              "....NN....",
              "...NNGGg..",
              "...NGGGGg.",
              "....gGGggg"]


def heron(f, k, L):
    """A small grey heron, facing the boat, on one snag; while the band swings it lifts a foot and taps the beat."""
    x0, y0 = L['heron']
    cells = {(x0 + i, y0 + j): C(HERON[ch]) for j, row in enumerate(HERON_ROWS) for i, ch in enumerate(row) if ch in HERON}
    tapping = TAPS[0] <= k < TAPS[1] and beat(k) % 2 == 0
    for j in (9, 10):
        cells[(x0 + 4, y0 + j)] = C(HERON['l'])
    if tapping:
        cells[(x0 + 6, y0 + 9)] = C(HERON['l'])
        cells[(x0 + 7, y0 + 9)] = C(HERON['l'])
    else:
        for j in (9, 10):
            cells[(x0 + 6, y0 + j)] = C(HERON['l'])
    for q in ((x0 + 2, y0 + 11), (x0 + 3, y0 + 11), (x0 + 4, y0 + 11), (x0 + 5, y0 + 11), (x0 + 6, y0 + 11), (x0 + 7, y0 + 11),
              (x0 + 8, y0 + 10), (x0 + 1, y0 + 12), (x0 + 2, y0 + 12)):
        cells[q] = C(HERON['s'])
    for q, c in cells.items():
        put(f, *q, c)


# ---- the whole picture

def frame(k, art):
    L = LAYOUT[art]
    f = {}
    sky_and_sun(f, k, L, art)
    bank(f, L)
    water(f, k, L, art)
    river = dict(f)
    if art:
        smoke(f, k, L, art)
    stacks(f, k, L, art)
    if not art:
        smoke(f, k, L, art)
    boat(f, k, L, art)
    texas(f, k, L)
    dancers(f, k, L)
    pilothouse(f, L)
    band(f, k, L, art)
    wheel(f, k, L)
    wheel_water(f, k, L, river)
    wake(f, k, L, river)
    spray(f, k, L)
    heron(f, k, L)
    return sk.render(f, [], k)


KEEP = {INK}


def paint(v):
    sk.press(v, FITTED[v.art])


if __name__ == '__main__':
    if '--look' in sys.argv:
        from PIL import Image
        out = os.path.expanduser('~/.cache/pixoo-designs/riverboat-jazz/scratch')
        os.makedirs(out, exist_ok=True)
        keys = [int(a) for a in sys.argv[sys.argv.index('--look') + 1].split(',')] if len(sys.argv) > sys.argv.index('--look') + 1 else [0, 18]
        ims = []
        for art in (False, True):
            for kk in keys:
                fr = frame(kk, art)
                im = Image.new('RGB', (N, N))
                for (x, y), c in fr.items():
                    im.putpixel((x, y), tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)))
                ims.append(im)
        sheet = Image.new('RGB', (len(keys) * 516, 2 * 516 + 140), (30, 30, 30))
        for i, im in enumerate(ims):
            sheet.paste(im.resize((512, 512), 0), (i % len(keys) * 516, i // len(keys) * 516))
        for i, im in enumerate(ims):
            sheet.paste(im, (i * 70, 2 * 516 + 4))
        sheet.save(os.path.join(out, 'look.png'))
        if '--crop' in sys.argv:
            x0, y0, x1, y1 = [int(a) for a in sys.argv[sys.argv.index('--crop') + 1].split(',')]
            crops = [im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * 12, (y1 - y0) * 12), 0) for im in ims]
            cs = Image.new('RGB', (len(keys) * ((x1 - x0) * 12 + 6), 2 * ((y1 - y0) * 12 + 6)), (30, 30, 30))
            for i, im in enumerate(crops):
                cs.paste(im, (i % len(keys) * ((x1 - x0) * 12 + 6), i // len(keys) * ((y1 - y0) * 12 + 6)))
            cs.save(os.path.join(out, 'crop.png'))
        sys.exit(0)
    FITTED = sk.settle({art: [frame(k, art) for k in range(FRAMES)] for art in (False, True)}, KEEP)
    _, problems, code = sk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, keep=KEEP,
                                 skies={'the evening sky': FACE['sky'][:5]})
    for version in ('face', 'art'):
        sk.key_frames(SLUG, (0, 6, 12, 16, 21, 27, 33, 40), version)
        sk.every_frame(SLUG, version)
    sk.panel_view(SLUG, (0, 21, 33))
    sk.finish(problems, code)
