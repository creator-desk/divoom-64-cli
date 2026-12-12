"""musk-oxen: Musk Oxen, a spare picture of Alaska. Deep winter on the Arctic plain with the sun on the horizon: snow
blown into long blue and lilac ripples, far low white hills, one thin band of rose and apricot light. Six musk oxen
stand shoulder to shoulder with a calf in the gap between two of them.

The story, once a loop. Blown snow streams slowly along the ground. The calf draws back behind the herd, the two
beside it close the gap, and a gust comes from the left as one long veil: the herd leans into it and their coats swing
one after another down the line. It passes and leaves snow on their backs. Breath steams from three muzzles, one ox
shakes the snow off, and the calf puts its head out, looks, and steps back to its place as the stream settles.

How it is kept calm. The veil is one soft hump of light about fifty pixels long that covers each pixel once. The
stream's streaks are some twenty pixels long and near the snow's own tone. The animals change on even frames only, and in
the gust a coat holds each of its two poses for about four frames."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alaska_kit as ak  # noqa: E402
from alaska_kit import N, ease, even, mix, noise, tone, vnoise  # noqa: E402

SLUG = 'musk-oxen'
META = {"title": "Musk Oxen", "category": "nature",
        "description": "Musk oxen stand shoulder to shoulder in blowing snow at low winter sun, long coats swinging, "
                       "with a calf safe between them. #alaska #winter #pixelart"}
ak.register_ramps({
    'ak_musk_snow': ak.make_ramp(['#5664A8', '#7484C2', '#98A2D4', '#C0BCE0', '#EAD6E0', '#FFEEDC']),
    'ak_musk_hill': ak.make_ramp(['#7C88BE', '#A4A8D2', '#D0C0DA', '#F8DCD4', '#FFF2E0'])})
HORIZON = {True: 28, False: 35}     # the first row of the plain
SKY = {True: [(0, '#8CA4D4'), (8, '#A8B4DC'), (15, '#CCBEDC'), (20, '#F0BCC4'), (24, '#FFC49C'), (28, '#FFDCA0'), (63, '#FFDCA0')],
       False: [(0, '#A4B8E0'), (12, '#B8C2E4'), (22, '#D2C8E2'), (27, '#ECC4CC'), (31, '#FFC4A0'), (35, '#FFDCA0'), (63, '#FFDCA0')]}
SUN = {True: (9, 25), False: (5, 32)}
VEIL = '#F6EEF4'


# ---- the land

def hills(f, art):
    """Two lines of low white hills, each hill with a lit face towards the sun and a long shaded one behind it."""
    h = HORIZON[art]
    for far, lumps in ((1, [(-3, 3.4, 11, 8), (25, 5.0, 12, 17), (59, 5.6, 14, 14)]),
                       (0, [(12, 1.8, 9, 12), (41, 3.0, 12, 12), (70, 3.0, 13, 9)])):
        for x in range(N):
            t, side = max((tall * (1 - abs(x - c) / (a if x < c else b)) ** 1.15 if -a < x - c < b else 0, x - c)
                          for c, tall, a, b in lumps)
            t = (t + 0.5 * vnoise(x, far, 2.5, 4)) * (1.0 if art else 0.8)
            for j in range(round(t)):
                s = 7.6 if side < 1.2 * (vnoise(j, side > 0, 1.5, 8) - 0.3) + 0.8 * (t - j) else 3.2
                f[(x, h - 1 - j)] = ak.hazed(tone('ak_musk_hill', s + 0.5 * (j > t - 1.5)), 0.3 if far else 0.1, '#F8CCC0')


def snow(x, y, art):
    """The plain's light at a pixel, as a step of its ramp: wind ripples, each a thin lit crest over a long blue shade,
    closer together the farther off they are."""
    j = y - HORIZON[art]
    d = j / (N - HORIZON[art])
    turn = 5.2 * math.log(2 + 0.22 * j) + 0.022 * x + 1.15 * vnoise(x + 1.6 * j, y, (15 + 12 * d, 5 + 4 * d), 21)
    u = turn % 1
    sharp = 0.35 + 0.65 * vnoise(x, y, (11 + 9 * d, 3 + 2 * d), 23)
    wave = 1.0 - u / 0.22 if u < 0.22 else -0.55 * math.sin(math.pi * (u - 0.22) / 0.78)
    s = 4.5 - 1.4 * d + (2.6 + 1.5 * d) * wave * sharp
    s += 2.6 * max(0, 1 - j / 5)                                                 # the far plain takes the sky's light
    s += 1.5 * max(0, 1 - math.hypot(x - SUN[art][0], 1.5 * j) / 26)             # and the sun's
    return s


# ---- the herd. R the sun's rim, s S the pale saddle, m d k the coat, h face, e eye, t muzzle, H I horns, f F legs

OX = {'R': '#F6B47A', 's': '#B08A66', 'S': '#7E5640', 'm': '#54342C', 'l': '#6C4636', 'd': '#402828', 'k': '#2C1C26', 'h': '#744C3C',
      'e': '#140C14', 'g': '#93664E', 't': '#D8BCA4', 'H': '#FFF0D0', 'I': '#D0AE8C', 'f': '#E0C8AC', 'F': '#B89C8C',
      'c': '#B88258', 'C': '#946040', 'q': '#5E3A30'}
BIG = ["......RRR.....",
       "....RRsssRR...",
       "...RSsssSSmRR.",
       ".IHHSssSmmmmmR",
       ".hhIHSmmmmmmmm",
       ".hehHdmmmlmmmd",
       "hhhhHdHdmlmmld",
       "gghkIHHdmldmld",
       ".ttdkkdmdldmdd",
       "...kdmddddmdd.",
       "....dFd..dFd..",
       "....ff...ff.f."]
MID = [".....RRR....",
       "...RRssRR...",
       "..RSssSSmRR.",
       ".IHHSSmmmmmR",
       ".hhIHmmmmmmm",
       ".hehHdmmlmmd",
       "hhhkHdHdlmld",
       "gghkIHHdlmdd",
       ".ttkdmdddmd.",
       "....dFd.dFd.",
       "....ff..ff.."]
LOW = ["....RRR...",
       "..RRssRR..",
       ".RSssSmmR.",
       "IHHSSmmmmR",
       "hhIHmmmmmm",
       "hehHdmlmmd",
       "hhkHdHdlmd",
       "ggkIHHdldd",
       "tt.kdddmd.",
       "...ff..ff."]
CALF = ["..ccc...",
        ".cccCkCC",
        "cCCCkCeC",
        "CCCCkCCt",
        "qCqCk.tt",
        ".q.q.q.."]
# (rows, x, rows above the herd's nearest foot, facing right), far to near, the calf behind them all
HERD = [(LOW, 1, 4, False), (LOW, 53, 3, True), (MID, 8, 2, False), (MID, 46, 2, True),
        (BIG, 16, 1, False), (BIG, 36, 0, False)]
FOOT = {True: 46, False: 54}
SHAKER, STEAMERS = 5, ((5, 28), (0, 30), (1, 32))       # who shakes, and (who, when) breathes out
CLOSE = [(0, 0), (8, 1), (10, 2), (34, 1), (36, 0)]      # how far the two in the middle close the gap
CALF_AT = 27
CALF_STEPS = [(0, 0), (4, -2), (6, -4), (8, -8), (34, -4), (36, -2), (38, 1), (44, 0)]


def gust_at(k):
    """The column of the middle of the gust."""
    return -36 + 4.7 * (k - 5)


def left_of(i, k):
    """The first column of ox i at frame k: the two beside the calf's gap close up in the gust."""
    return HERD[i][1] + {4: 1, 5: -1}.get(i, 0) * ak.at_frame(CLOSE, k)


def animal(rows, flip, lean, swing, dust):
    """An animal's pixels, {(column, row): character}; in a gust its hump leans into the wind and its hem swings away."""
    wide, out = len(rows[0]), {}
    chars = {(i, j): ch for j, r in enumerate(rows) for i, ch in enumerate(r) if ch != '.'}
    if flip:
        chars = {(wide - 1 - i, j): ch for (i, j), ch in chars.items()}
    for (i, j), ch in chars.items():
        if lean and j < 3:
            i -= 1
        out[(i, j)] = ch
    if swing:
        hem = max(j for j, r in enumerate(rows) if sum(ch in 'mdkl' for ch in r) > 5)
        for j in (hem - 1, hem):
            coat = sorted(i for (i, r), ch in out.items() if r == j and ch in 'mdkl')
            was = {i: out[(i, j)] for i in coat}
            for i in coat:
                if i - 1 in was:
                    out[(i, j)] = was[i - 1]
                elif j == hem and (i - 1, j) not in out:
                    del out[(i, j)]
            out[(coat[-1] + 1, j)] = was[coat[-1]]
    if dust:
        for (i, j), ch in list(out.items()):
            if ch == 'R' or (ch == 's' and dust > 1 and j < 2):
                out[(i, j)] = '*'
    return out


def state(i, k):
    """(lean, swing, dust, sway) of ox i at even frame k."""
    rows, x, _, _ = HERD[i]
    past = k - (5 + (x + len(rows[0]) / 2 + 36) / 4.7)      # frames since the middle of the gust went by
    lean = -5 <= past < 6
    swing = -5 <= past < -1 or 3 <= past < 7
    dust = 0 if past < 0 else 2 if past < 8 else 1 if k < 40 + i else 0
    sway = 0
    if i == SHAKER and k >= 36:
        sway = {36: 1, 38: 0, 40: 1}.get(k, 0)
        dust = 2 if k < 36 else 1 if k < 38 else 0
        swing = k in (38,)
    return lean, swing, dust, sway


def herd(f, worth, k, art):
    s, foot = even(k), FOOT[art]
    legend = {**OX, '*': '#FFF8F0'}

    def stand(i):
        rows, _, up, flip = HERD[i]
        x = left_of(i, s)
        lean, swing, dust, sway = state(i, s)
        top = foot - up - len(rows) + 1
        for (a, b), ch in animal(rows, flip, lean, swing, dust).items():
            p = (x + a + sway, top + b)
            if p in f:
                c = legend[ch]
                f[p] = mix(c, '#A89CC8', 0.1 * (6 - i) / 3) if ch not in 'eH' else c
                worth[p] = ak.EYES if ch == 'e' else ak.HEAD if ch in 'hgHIt' else ak.BODY
    x = CALF_AT + ak.at_frame(CALF_STEPS, s)
    if x > CALF_AT - 8:
        ak.place(f, worth, CALF, OX, x, foot - 2 - len(CALF) + 1, eyes='e', head='ct')
    for i in range(len(HERD)):
        stand(i)


def shadows(f, art):
    """Long blue shadows towards us and to the right, melting into the ripples."""
    for y in range(HORIZON[art], N):
        for x in range(N):
            a = 0.0
            for rows, left, up, _ in HERD:
                j = y - FOOT[art] + up
                if 0 <= j < 8:
                    wide = len(rows[0])
                    u = x - left - 1.8 * j
                    a = max(a, min(1.0, (u + 1) / 2.5, (wide + 2 - u) / 2.5) * (1 - j / 8))
            if a > 0:
                f[(x, y)] = mix(f[(x, y)], '#5462A6', 0.66 * a)


# ---- the air

def stream(x, y, k, art):
    """The slow stream of snow along the ground, 0..1: soft streaks in pairs of rows."""
    j = y - HORIZON[art]
    if j < 1:
        return 0.0
    row = round(6 * math.log(1 + j / 4))
    u = 0.5 + 0.5 * math.cos(2 * math.pi * ((x + 1.5 * j) / 56 - 2 * k / ak.FRAMES + noise(row, 1, 41)))
    return u ** 4 * (0.25 + 0.75 * noise(row, 2, 42))


def veil(x, y, k, art):
    """The gust, 0..1."""
    top, foot = FOOT[art] - 16, FOOT[art] + 4
    u = (x + 0.7 * (y - foot) + 5 * vnoise(0, y, 2.5, 47) - gust_at(k)) / 26
    if abs(u) >= 1:
        return 0.0
    high = ease((y - top + 3 * math.cos(u * 4)) / 8) * (1 - 0.75 * ease((y - foot) / 12))
    return math.cos(math.pi * u / 2) ** 2 * high * (0.78 + 0.3 * vnoise(x - gust_at(k), y, (14, 1.6), 48))


def steam(f, k, art):
    for who, start in STEAMERS:
        rows, _, up, flip = HERD[who]
        x = left_of(who, start)
        age = (even(k) - even(start)) // 2
        if not 0 <= age < 6:
            continue
        way = 1 if flip else -1
        mx = x + (len(rows[0]) - 2 if flip else 1) + way * (0.8 + 0.35 * age)
        my = FOOT[art] - up - 2 - 1.5 * age
        r = 1.2 + 0.4 * age
        for y in range(N):
            for px in range(N):
                wisp = 0.95 + 1.1 * vnoise(px, y - my, 1.7, 60 + who)
                a = max(0, min(1, wisp - math.hypot((px - mx) / 1.15, (y - my) / 1.3) / r))
                a *= (0.75, 0.9, 0.85, 0.65, 0.42, 0.2)[age]
                if a and y > 28 - 10 * art:
                    f[(px, y)] = mix(f[(px, y)], '#FFFAF4', a)


SHAKEN = {art: ak.spray([(36, 41, FOOT[art] - 11, 7, 7, 4), (38, 46, FOOT[art] - 11, 8, 9, 5)]) for art in (True, False)}
_STILL = {}


def behind(art):
    f = ak.ground(SKY[art])
    sx, sy = SUN[art]
    for (x, y), c in list(f.items()):
        r = math.hypot(x - sx, (y - sy) * 1.5)
        f[(x, y)] = mix(c, '#FFF0C0', 0.75 * max(0, 1 - r / 16) ** 1.5)
    for p in ak.disc(sx, sy, 5):
        f[p] = '#FFFBE4'
    hills(f, art)
    for y in range(HORIZON[art], N):
        for x in range(N):
            f[(x, y)] = tone('ak_musk_snow', snow(x, y, art))
    shadows(f, art)
    return f


def frame(k, art):
    if art not in _STILL:
        _STILL[art] = behind(art)
    f, worth = dict(_STILL[art]), {}
    for y in range(HORIZON[art], N):
        for x in range(N):
            a = stream(x, y, k, art)
            if a > 0.02:
                f[(x, y)] = mix(f[(x, y)], '#E8DCEC', 0.42 * a)
    herd(f, worth, k, art)
    steam(f, k, art)
    ak.lay_light(f, SHAKEN[art][k], '#FFFFFA')
    for y in range(29 if not art else 18, N):
        for x in range(N):
            a = veil(x, y, k, art)
            if a > 0.01:
                f[(x, y)] = mix(f[(x, y)], VEIL, min(0.8, 0.85 * a))
    return f, worth


KEYS = [0, 12, 18, 24, 34, 38, 40, 46]

if __name__ == '__main__':
    problems, code = ak.build(SLUG, frame, META, text='dark')
    ak.review(SLUG, KEYS)
    ak.finish(problems, code)
