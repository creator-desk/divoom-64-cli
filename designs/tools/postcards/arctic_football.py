"""arctic-football: a late football match on a gravel pitch by the sea in Nunavut, on a 64x64 LED panel.

The picture. Eleven at night in summer. The sun stands just above a still sea on the left, under a sky of gold, rose and lilac. Five neighbours, grown-ups and children, in plain jackets and trousers, play football on a flat gravel pitch above
the beach. A striker in orange is about to shoot at the one goal, on the right; a goalkeeper in yellow spreads the arms; a friend in blue runs up; the one in purple who passed the ball and a child in green wait. Everyone throws a long soft
shadow to the lower right, away from the sun. Past the goal a large iceberg stands in the sea, warm on its sunny side and blue on the other. The place and the people are invented.

Scale. The eye is 5 m above the pitch in the art version and about 3.6 m in the face: px per metre = rows below the horizon / that height, which gives 5 at the goal (a bar 2.2 m up is 11 px, the goalkeeper 9) and 6.4 at the striker (11 px with
a hat) in the art version, up to 7.8 at the child (9 px, 1.15 m). Everyone runs along their own row, so nobody changes size.

The story, once a loop (48 frames at 200 ms). The striker shoots; the goalkeeper steps across, dives and holds the ball, gets up and throws it out; it bounces once and reaches the one in purple, who stops it and passes; the striker, who has jogged
back, runs on to it and draws back a foot, which is where the loop began. The ball has one path (ball_at) and its height shows by the gap to its own small shadow. People step every second frame, the runner and the child on the odd ones.

The face. The same match from lower down: the berg stands in the right column, the clock has plain sky, and nothing at x 10-54 above row 28 changes.

Text: TEXT, the series' dark pair, needs nu_pitch_sky at 2.0 or more behind it."""
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'arctic-football'
FRAMES, SPEED = 48, 200
META = {"title": "Midnight Football", "category": "nature",
        "description": "Neighbours play football on a gravel pitch by the sea in Nunavut at eleven at night, throwing long shadows in the last gold light as the goalkeeper stops a shot below an iceberg. #nunavut #football #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sound blue and a date in tundra wine
TEXT = ('#0A2856', '#5E1A20')

# Ramps: shadow .. full light, 11 steps (0-10). The first group is the series'; the nu_pitch_ ones are this picture's own.
pk.register_ramps({
    # ice in low sun: glacier blue (0-1), clear blue (2-3), pale blue (4-5), lilac rose (6), amber cream (7-8), warm white (9-10)
    'nu_ice': pk.make_ramp(['#1C5AA0', '#4894D0', '#94C6E8', '#D6D0E0', '#FFDAB2', '#FFF8E4']),
    # the drowned foot of ice: deep teal (0-1), teal (2-4), pale green (5-7), mint (8-10)
    'nu_foot': pk.make_ramp(['#0E4A74', '#1A7C94', '#42B0AC', '#86D6C0', '#C4F0D6', '#F2FFEE']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nu_skin': pk.make_ramp(['#3A1A32', '#703C38', '#A86A46', '#D89A68', '#F6C69A', '#FFEAD4']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), grey silver (7-10)
    'nu_hair': pk.make_ramp(['#0C0A22', '#241A34', '#4A3040', '#76584E', '#AEA2A4', '#E8E2DE']),
    # jackets, life jackets, forklifts in orange: wine (0-1), red orange (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'nu_orange': pk.make_ramp(['#4A1840', '#A4343A', '#EE622E', '#FF9844', '#FFC888', '#FFF0D6']),
    # jackets in teal: navy (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'nu_teal': pk.make_ramp(['#10305C', '#146E84', '#28A2A0', '#66D0C0', '#B6EEDA', '#F6FEEE']),
    # jackets in plum and lilac: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'nu_plum': pk.make_ramp(['#24165A', '#522E86', '#8854B4', '#BA90D6', '#E4C8EC', '#FFF4F8']),
    # jeans, blue cloth: navy (0-1), denim (2-3), blue (4-5), light denim (6-7), pale (8-10)
    'nu_denim': pk.make_ramp(['#111E54', '#244684', '#4272B2', '#7AA4D6', '#B8D4EE', '#F6F6F0']),
    # yellow house paint: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nu_house_yellow': pk.make_ramp(['#54304E', '#A0623E', '#DC9C34', '#FBCB48', '#FFE78C', '#FFFAD8']),
    # blue house paint: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'nu_house_blue': pk.make_ramp(['#12205C', '#20469A', '#3A78CC', '#70AAE4', '#B4D8F2', '#FFF4DC']),
    # green house paint: ink green (0-1), deep green (2-3), green (4-5), fresh green (6-7), pale (8-10)
    'nu_house_green': pk.make_ramp(['#0E2E50', '#14605C', '#2C9268', '#72BE7C', '#C0E09A', '#FFF8C8']),
    # roofs, steel, legs, tyres: ink (0-2), blue slate (3-4), slate (5-6), sheen (7-8), pale (9-10)
    'nu_steel': pk.make_ramp(['#0A1030', '#1E2A54', '#3E4E7C', '#7486AC', '#B4C0D4', '#F4ECDC']),
    # white trim, doors, hulls: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nu_white': pk.make_ramp(['#4E6CB0', '#8CA2D4', '#C6CEE6', '#F2E6DC', '#FFF4DA', '#FFFFF8']),
    # caribou, dog, brown fur and wood bark: ink plum (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'nu_fur': pk.make_ramp(['#1E1436', '#4A2E42', '#7E5446', '#B4845E', '#E6BE90', '#FFF0D4']),
    # late summer evening sky: periwinkle (0-1), lilac (2-3), rose (4-5), peach (6-7), gold (8-9), pale gold (10)
    'nu_pitch_sky': pk.make_ramp(['#4C54AE', '#A98DD4', '#DF8EB6', '#E87E7A', '#F8A656', '#FFDE8E']),
    # thin cloud over it: lilac shade (0-2), mauve rose (3-4), coral rose (5-6), gold (7-8), cream (9-10)
    'nu_pitch_cloud': pk.make_ramp(['#6258AC', '#9470BC', '#CC78A6', '#F48C7E', '#FFBE68', '#FFE8A8']),
    # still sea under it: ink blue (0-1), blue (2-3), lilac (4-5), rose (6-7), gold (8-9), pale gold (10)
    'nu_pitch_sea': pk.make_ramp(['#152A66', '#2E5098', '#6468B4', '#C67CA4', '#FFB06E', '#FFE296']),
    # the net's pale thread over that gravel, its own ramp so that the shadows still fall across it
    'nu_pitch_net': pk.make_ramp(['#42427A', '#6E6090', '#A0869A', '#CCAC9C', '#EED2AC', '#FFF0D0']),
    # gravel pitch in low sun: indigo (0-1), mauve (2-3), rose mauve (4-5), warm stone (6-7), honey (8-9), cream (10)
    'nu_pitch_gravel': pk.make_ramp(['#30306A', '#5A5080', '#8B7683', '#B89A8A', '#E4C094', '#FFE8BC']),
})
FINE = ('nu_pitch_sky',)          # ramps laid in quarter steps; the others in half steps


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per

YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def sky(T, stops, glow=None, ramp='nu_pitch_sky'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))

# ---- the players

# Heads, 4 px wide, looking right: h hair, H hat, G its band, s skin, e a soft eye, z skin in shade.
HEADS = {
    'short': ['.hhhh', '.hses', '.hsss'],
    'tail': ['.hhh.', 'hhses', 'h.sss'],
    'bob': ['.hhh.', 'hhses', 'hhsss'],
    'cap': ['.HHH.', '.GGGG', '.hses', '.hsss'],
}
# Bodies without arms, 10 px wide, facing right: c and d the jacket's sunny and shaded side. A smaller person lacks the third row.
BODIES = {
    'stand': ['...cccd...', '...cccd...', '...cccd...', '....ccd...'],
    'hips': ['...cccd...', '...cccd...', '...cccd...', '...cccd...'],
    'run': ['...cccd...', '...cccd...', '....ccd...', '....ccd...'],
    'pass': ['...cccd...', '...ccccd..', '...cccd...', '...cccd...'],
    'wind': ['...cccd...', '...cccd...', '....ccd...', '....ccd...'],
    'kick': ['..cccd....', '..cccd....', '...ccd....', '...cccd...'],
    'call': ['...cccd...', '...cccd...', '...cccd...', '....ccd...'],
    'ready': ['...cccd...', '...cccd...', '...cccd...', '...cccd...'],
    'hold': ['...cccd...', '...cccd...', '...cccd...', '...cccd...'],
    'after': ['...cccd...', '...ccccd..', '...cccd...', '...cccd...'],
}
# Arms, laid over the whole figure: the row they begin on, counted from the jacket's first row, and the rows. a and b the near and far sleeve, s a hand, S the goalkeeper's glove.
# An arm is one length in every pose, along its two bones from the shoulder (the jacket's upper corner) to the hand: 4 to 4.5 px on a tall person, 3.4 to 3.7 on a smaller one, 3.9 to 4.3 to the middle of a glove.
TALL = {
    'stand': (1, ['..a....b..', '..a....b..', '..a....b..', '...s....s.']),
    'hips': (1, ['..a....b..', '.a......b.', '..s....s..']),
    'run': (1, ['..a....b.s', '.a......b.', 's.........']),
    'pass': (1, ['...a......', '...aas.bbs']),
    'wind': (-1, ['.........s', '.........b', '..a....bb.', '.aa.......', 's.........']),
    'kick': (1, ['.a....bb..', '.a......bs', 'a.........', 's.........']),
    'call': (-2, ['.........s', '........b.', '.......bb.', '..a.......', '..a.......', '..a.......', '...s......']),
}
SMALL = {
    'stand': (1, ['..a....b..', '..a....b..', '...s....s.']),
    'hips': (1, ['.aa....bb.', '..s....s..']),
    'run': (0, ['.........s', '.aa....bb.', 's.........']),
    'pass': (0, ['.........s', '..a.....b.', '...as.....']),
    'call': (-1, ['.........s', '.......bb.', '..a.......', '..a.......', '...s......']),
}
GLOVED = {
    'stand': (1, ['..a....b..', '.a......b.', '.SS....SS.']),
    'ready': (-1, ['S........S', 'S........S', '.aa....bb.']),
    'hold': (0, ['.......b..', '..a.....b.', '...aS..S..', '....S..S..']),
    'after': (-1, ['.........S', '.........S', '...a..S.b.', '....aaS...']),
}
# Legs for a tall person (4 rows) and a smaller one (3): t the near leg, q the far one, u boots.
LEGS = {
    'stand': (['...ttqq...', '...tt.qq..', '...tt.qq..', '...uu.uu..'], ['...ttqq...', '...tt.qq..', '...uu.uu..']),
    'run': (['...ttqq...', '..tt..qq..', '.tt....qq.', '.u.....uu.'], ['...ttqq...', '..tt..qq..', '.uu....uu.']),
    'pass': (['...qtt....', '..qqtt....', '.uq.tt....', '....uu....'], ['...qtt....', '.uqqtt....', '....uu....']),
    'wind': (['...ttqq...', '..tt..qq..', 'uut...qq..', '......uu..'], ['...ttqq...', 'uutt..qq..', '......uu..']),
    'kick': (['...qttt...', '...qq.tt..', '...qq..tuu', '...uu.....'], ['...qttt...', '...qq.ttuu', '...uu.....']),
    'wide': (['...ttqq...', '..tt..qq..', '..tt..qq..', '.uu...uu..'], ['...ttqq...', '..tt..qq..', '.uu...uu..']),
}
# The goalkeeper's own whole figures, going right, 14 px wide, the last row on the ground.
SAVES = {
    'lunge': ['.....hhh......', '....hhses.....', '.....hsss.....', '....cccda..S..', '...bccccdaaS..', '..b..cccd.....', '.S.qqttt......', '.Sqq...tt.....', '.uu.....uu....'],
    'dive': ['........hhh...', '.......hhsesSS', '....SbbbsssaS.', '...qSccccaa...', '..qqttccd.....', 'uqq.tt........', '...uu.........'],
    'down': ['.......hhh....', '......hhses...', '..qqcccssc.S..', '.utttccccc.S..', 'uu.......aa...'],
    'throw': ['.....hhhh.....', '..SS.hses.....', '...a.hsss..S..', '...aacccd..S..', '.....cccdbb...', '.....cccd.....', '.....ttqq.....', '.....tt.qq....', '.....uu.uu....'],
    'kneel': ['.....hhh......', '....hhses.....', '.....hsss.....', '....cccdb.....', '...acccd.b....', '....aSccS.....', '...qqSttS.....', '..uqqtuu......'],
}


def wear(hair, skin, coat, legs, boots, hat=None, light=0.0):
    """The colours of one person: hair, skin, coat and trousers, each a step of its own ramp for the sunny side."""
    (cr, cs), (lr, ls) = coat, legs
    look = dict(h=('nu_hair', hair), s=('nu_skin', skin), e=('nu_skin', skin - 3.0), z=('nu_skin', skin - 1.2), c=(cr, cs), d=(cr, cs - 2.0), a=(cr, cs + 1.2), b=(cr, cs - 2.6),
                t=(lr, ls), q=(lr, ls - 1.2), u=boots, S=('nu_orange', 4.4))
    if hat:
        look.update(H=hat, G=(hat[0], hat[1] - 2.0))
    return look


LOOKS = {
    'passer': ('tail', 0, wear(0.6, 6.4, ('nu_plum', 5.2), ('nu_denim', 3.4), ('nu_steel', 1.4))),
    'striker': ('cap', 1, wear(0.8, 5.8, ('nu_orange', 4.6), ('nu_steel', 3.0), ('nu_steel', 1.0), ('nu_teal', 4.2))),
    'keeper': ('short', 2, wear(0.4, 5.6, ('nu_house_yellow', 5.4), ('nu_denim', 2.4), ('nu_steel', 1.0))),
    'runner': ('cap', 2, wear(0.4, 6.0, ('nu_house_blue', 4.2), ('nu_fur', 4.2), ('nu_steel', 1.4), ('nu_house_yellow', 6.0))),
    'child': ('bob', 2, wear(0.8, 6.4, ('nu_house_green', 4.2), ('nu_denim', 4.0), ('nu_orange', 3.0))),
}


def figure(who, pose):
    """One person in one pose as rows of letters facing right, the last row on the ground. size 0: 4 rows of body and of leg; 1: 3 rows of leg; 2: 3 of each."""
    head, size, _ = LOOKS[who]
    if pose in SAVES:
        return SAVES[pose]
    body, legs = {'ready': ('ready', 'wide'), 'wind2': ('wind', 'wind')}.get(pose, (pose, pose))
    swap = pose.endswith('*')                                              # the other leg in front
    body, legs = body.rstrip('*'), legs.rstrip('*')
    at, arms = (GLOVED if who == 'keeper' else TALL if size < 2 else SMALL)[body]
    top = BODIES[body]
    top = top if size < 2 else top[:2] + top[3:]
    low = LEGS.get(legs, LEGS['stand'])[min(size, 1)]
    if swap:
        low = [r.translate(str.maketrans('tq', 'qt')) for r in low]
    lean = {'run': 3, 'wind': 3, 'kick': 1}.get(body, 2)
    rows = [('.' * lean + r).ljust(10, '.') for r in HEADS[head]] + top + low
    for j, arm in enumerate(arms, len(HEADS[head]) + at):
        rows[j] = ''.join(q if q != '.' else c for q, c in zip(arm, rows[j]))
    return rows


def track(x, *moves):
    """A person's 24 steps, two frames each. moves: ('stay', steps, pose, way) or ('run', steps, px a step); way 1 right, -1 left. Returns (column, pose, way) for each step."""
    out, gait = [], 0
    for kind, n, what, *way in moves:
        for _ in range(n):
            if kind == 'run':
                x += what
                out.append((x, ('run', 'pass', 'run*', 'pass*')[gait % 4], 1 if what > 0 else -1))
                gait += 1
            else:
                out.append((x, what, way[0]))
    assert len(out) == FRAMES // 2, len(out)
    return out


def facing(rows, left):
    """The rows turned to face left or kept facing right; either way the jacket and the trousers keep their sunny side toward the sun."""
    if not left:
        return rows
    wide = max(map(len, rows))
    out = []
    for row in rows:
        row = row.ljust(wide, '.')[::-1]
        out.append(re.sub('[cd]+', lambda m: ''.join(sorted(m.group(0))), row))
    return out


def cast(rows, x, foot, much=2.6):
    """The long soft shadow of a figure on the gravel, laid along the ground away from the low sun: each ground pixel looks back along SHADE to the pixel of the figure that hides the sun from it. It touches the feet and fades with length."""
    wide, tall = max(map(len, rows)), len(rows)
    on = np.zeros((tall + 2, wide + 2), bool)
    for j, row in enumerate(rows):
        row = row.ljust(wide, '.')
        for i, ch in enumerate(row):
            on[tall - 1 - j, i + 1] = ch != '.'                            # height above the ground first
    along_, down = SHADE
    much_at = np.zeros((N, N))
    for dy in (-0.4, -0.2, 0.0, 0.2, 0.4):
        for dx in (-0.25, 0.25):
            up = (YY + dy - foot) / down
            c = np.floor(XX + dx - x - along_ * np.maximum(up, 0) + 0.5).astype(int) + 1
            h = np.floor(np.maximum(up, 0) + 0.5).astype(int)
            ok = (up > -0.3) & (h < tall) & (c >= 1) & (c <= wide)
            hit = np.zeros((N, N), bool)
            hit[ok] = on[h[ok], c[ok]]
            much_at += hit * (1 - 0.6 * np.clip(up / tall, 0, 1)) / 10
    return much * much_at


def ball_at(k, P, hands):
    """The ball at a frame: (column, row of the ground under it, height in px). hands: where a holding goalkeeper has it, by frame."""
    k = k % FRAMES
    if k in hands:
        return hands[k]
    foot, start = P['rows']['striker'], P['rows']['passer']
    pts = [(0, 37, foot, 0, 0), (1, 37, foot, 0, 0), (8, *hands[8], 0.5), (19, *hands[19], 0), (27, 28, foot + 2, 0, 7), (32, 15, start, 0, 2), (35, 15, start, 0, 0), (43, 37, foot, 0, 0), (48, 37, foot, 0, 0)]
    ks = [q[0] for q in pts]
    i = max(n for n, v in enumerate(ks) if v <= k)
    a, b = pts[i], pts[i + 1]
    u = (k - a[0]) / (b[0] - a[0])
    x, y, h = (a[j] + (b[j] - a[j]) * u for j in (1, 2, 3))
    return x, y, h + b[4] * 4 * u * (1 - u)


def lay_ball(T, x, y, h, tops):
    """The ball, 3 px near us and 2 px far off, white with a lilac shade below and to the right."""
    big = y >= tops
    rows = ['WWo', 'WWw', 'oww'] if big else ['WW', 'Ww']
    T.sprite(rows, int(np.floor(x + 0.5)) - (1 if big else 0), int(np.floor(y - h + 0.5)), dict(W=('nu_white', 10), w=('nu_white', 6.0), o=('nu_white', 4.0)))


def goal(T, G):
    """The goal, its mouth toward us: two posts and one level bar, and a net of a few pale threads that slopes back from the bar to the ground and leans to the left, since we stand to its left."""
    l, r, bar, foot, (dx, dy) = G
    net = 'nu_pitch_gravel'

    def thread(x0, y0, x1, y1, up):
        n = int(max(abs(x1 - x0), abs(y1 - y0)))
        for i in range(n + 1):
            u = i / n
            px, py = int(np.floor(x0 + (x1 - x0) * u + 0.5)), int(np.floor(y0 + (y1 - y0) * u + 0.5))
            if T.names[T.name[py, px]] == net:
                T.dot(px, py, 'nu_pitch_net', up)
    back = foot - dy
    half = (bar + back) // 2 + 1
    for x in range(l, r + 1, (r - l) // 5):
        thread(x, bar + 1, x + dx, back, 6.4)
    thread(l + dx // 2, half, r + dx // 2, half, 5.8)
    thread(l + dx, back, r + dx, back, 7.0)
    thread(l, foot, l + dx, back, 6.4)
    for x, s in ((l, 9.4), (r, 8.6)):
        T.put((XX == x) & (YY >= bar) & (YY <= foot), 'nu_white', s)
    T.put((YY == bar) & (XX >= l) & (XX <= r), 'nu_white', 9.4)


def berg(T, B):
    """The iceberg: hand-laid planes, warm toward the sun and blue away from it, on one level waterline with a green foot under water."""
    w = B['water']
    on = poly(B['outline'] + [(B['outline'][-1][0], w + 1), (B['outline'][0][0], w + 1)]) & (YY <= w)
    T.put(on, 'nu_ice', B.get('base', 4.0))
    for pts, step in B['planes']:
        T.put(on & poly(pts), 'nu_ice', step)
    T.put(on & (YY == w), 'nu_ice', 1.6)
    xs = np.nonzero(on.any(0))[0]
    T.put((YY == w + 1) & (XX >= xs[0] + 3) & (vn(XX / 3.0, YY, 1.2, 4) > 0.3), 'nu_foot', 3.2)               # the pale green foot under water, broken toward us
    T.put((YY == w + 2) & (XX >= xs[0] + 6) & (vn(XX / 3.0, YY, 1.4, 8) > 0.5), 'nu_foot', 2.2)


def sea(T, P):
    """A still sea in long level bands, gold and rose under the sky and lilac to blue nearer, with the sun's broken path at its side. It is still; only the match moves."""
    h = P['horizon']
    q = YY - h
    wander = 0.9 * (vn(XX / 11.0, YY * 1.3, 1.0, 4) - 0.5) * (q > 0)
    T.put(q >= 0, 'nu_pitch_sea', whole(np.interp(q + wander, *zip(*P['sea'])), 2))
    for y, a, b, s in P['light']:
        for x in range(a, b + 1):
            T.dot(x, y, 'nu_pitch_sea', whole(s, 2))


def ground(T, P):
    """The beach's edge and the flat pitch: pale gravel in broad calm patches, a little worn before the goal, with a few small stones."""
    top = np.floor(np.interp(XX, *zip(*P['shore'])) + 0.5)
    T.put(YY >= top, 'nu_pitch_gravel', 2.2)                               # the dark wet line of the beach
    T.put(YY >= top + 1, 'nu_pitch_gravel', 6.6)                           # dry pale stones
    n = vn(XX / 5.0 + YY * 0.31, YY * 0.8, 1.6, 21)
    tone = P['gravel'] + 0.5 * (n > 0.64) - 0.5 * (n < 0.30) + 0.8 * np.clip((top + 8 - YY) / 7, 0, 1) - 0.7 * np.clip((YY - 46) / 14, 0, 1)
    T.put(YY >= top + 2, 'nu_pitch_gravel', whole(tone, 2))
    for x, y, d in P['stones']:
        T.dot(x, y, 'nu_pitch_gravel', P['gravel'] + d)


def bars(T, pieces):
    """Thin level clouds laid by hand, lit from below: (base row, [(first, last column) from the lowest row up], steps)."""
    for base, rows, steps in pieces:
        for j, (a, b) in enumerate(rows):
            for x in range(max(0, a), min(N - 1, b) + 1):
                T.dot(x, base - j, 'nu_pitch_cloud', steps[j])


SHADE = (2.1, 0.95)                   # a shadow's px to the right and px down for each px of height
HELD = {'down': (9, 2), 'kneel': (6, 5), 'hold': (5, 5), 'throw': (2, -1)}          # a held ball's upper left pixel within the figure


def cast_ball(T, x, y, h):
    lift = np.zeros((N, N))
    for i, m in ((-0.5, 0.8), (0.5, 1), (1.5, 0.8)):
        cx, cy = int(np.floor(x + 0.7 * h + i + 0.5)), int(np.floor(y + 0.25 * h + 1.0))
        if 0 <= cx < N and 0 <= cy < N:
            lift[cy, cx] = 2.6 * m
    return lift


def people(P, k):
    """Everyone at a frame: (row, who, rows of letters, column, mirrored)."""
    out = []
    for who, (late, steps) in ROUNDS.items():
        foot = P['rows'][who]
        x, pose, way = steps[((k + late) // 2) % (FRAMES // 2)]
        rows = figure(who, pose)
        out.append((foot, who, facing(rows, way < 0), x - (2 if pose in SAVES else 0), way < 0, pose))
    return out


def hands_of(P):
    """Where the goalkeeper's hands hold the ball, by frame: (column, ground row, height)."""
    out = {}
    for k in range(8, 20):
        for foot, who, rows, x, flip, pose in people(P, k):
            if who == 'keeper' and pose in HELD:
                i, j = HELD[pose]
                wide = max(map(len, rows))
                out[k] = (x + (wide - 2 - i if flip else i), foot, len(rows) - 2 - j)
    return out


def still(art):
    P = PLAN[art]
    T = Tones()
    T.index('nu_pitch_net')
    sky(T, P['sky'], P['glow'])
    T.step -= P['dusk'] * np.clip((XX - 45) / 18, 0, 1) * np.clip((32 - YY) / 12, 0, 1)          # duskier away from the sun
    T.step = np.maximum(T.step, 0)
    x, y, r = P['sun']
    T.put(np.hypot(XX - x, YY - y) < r, 'nu_pitch_sky', 10)
    bars(T, P['clouds'])
    sea(T, P)
    berg(T, P['berg'])
    ground(T, P)
    goal(T, P['goal'])
    uncross(T)
    return T


def scene(art, k=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    S, T = _STILL[art], Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), S.names
    hands = hands_of(P)
    bx, by, bh = ball_at(k, P, hands)
    crowd = people(P, k)
    shade = cast_ball(T, bx, by, bh)
    for foot, who, rows, x, flip, _ in crowd:
        shade = np.maximum(shade, cast(rows, x, foot))
    l, r, bar, foot, _ = P['goal']
    for x in (l, r):
        shade = np.maximum(shade, cast(['p'] * (foot - bar), x, foot, 2.0))
    on = np.isin(T.name, [T.index(n) for n in ('nu_pitch_gravel', 'nu_pitch_net')]) & (YY > P['clear'])
    T.step[on] = np.maximum(T.step - whole(shade, 2), 0.5)[on]
    things = [(foot, 0, n) for n, (foot, *_) in enumerate(crowd)] + [(by + 0.5, 1, -1)]
    for _, _, n in sorted(things):
        if n < 0:
            lay_ball(T, bx, by, bh, P['near'])
        else:
            foot, who, rows, x, flip, _ = crowd[n]
            T.sprite(rows, x, foot, LOOKS[who][2])
    return T


PLAN = {
    True: dict(
        horizon=22, shore=[(0, 33), (12, 32), (30, 31), (63, 30)], clear=34, near=52, gravel=4.25,
        sky=[(0, 0), (6, 0.75), (11, 2.5), (16, 4.5), (20, 6.25), (22, 7.0)], glow=(0, 18, 24, 1.6, 0.6), sun=(4, 17, 3.4), dusk=0.75,
        clouds=[(5, [(6, 27), (10, 22)], (6, 4)), (9, [(-1, 12), (0, 7)], (7.6, 5.6)), (13, [(17, 31)], (7.4,)), (3, [(52, 63), (56, 63)], (5, 3.6))],
        sea=[(0, 6.6), (1, 5.4), (2, 4.4), (4, 3.4), (6, 2.6), (10, 1.8)],
        light=[(22, 0, 9, 9.6), (23, 0, 6, 9.4), (24, 1, 8, 9.2), (25, 0, 3, 9.0), (25, 6, 10, 8.6), (26, 1, 7, 9.0), (27, 0, 2, 8.6), (27, 5, 9, 8.2), (28, 1, 6, 8.4), (29, 3, 8, 7.8), (30, 0, 3, 7.6),
               (24, 18, 27, 8.0), (26, 14, 22, 7.2), (28, 22, 33, 6.6), (30, 12, 19, 5.8)],
        berg=dict(water=27, base=7.2, outline=[(33.6, 27), (34, 24), (36, 22.4), (40, 21.6), (42, 17), (43, 13), (46, 11.6), (48, 7), (51, 4.6), (55, 6.2), (57, 10), (58, 14.6), (62, 16), (66, 18), (66, 27)],
                  planes=[([(43, 13), (46, 11.6), (48, 7), (51, 4.6), (52, 12), (50, 17), (51, 28), (42, 28), (41, 20)], 6.2), ([(48, 7), (51, 4), (53, 6), (51.6, 13), (47, 16), (45.6, 12)], 8.0),
                          ([(33, 24), (36, 22.4), (40, 21.6), (44, 23), (45, 28), (33, 28)], 7.4), ([(46, 18), (50, 17), (51, 28), (45.6, 28), (44.6, 23)], 5.4), ([(40, 22), (42, 17), (43.6, 20), (44, 24)], 8.0),
                          ([(51.4, 5), (55, 6), (57, 10), (55, 15), (51.4, 13)], 4.2), ([(50, 17), (51.6, 13), (55, 15), (54, 22), (56, 28), (51, 28)], 2.6), ([(57, 10), (58, 14.6), (61, 18), (59, 23), (54, 22), (55, 15)], 3.4),
                          ([(54, 22), (59, 23), (59, 28), (55, 28)], 3.2), ([(58, 14.6), (62, 15.6), (67, 18), (67, 21), (61, 19)], 5.0), ([(61, 19), (67, 21), (67, 28), (58, 28), (59, 23)], 1.8)]),
        goal=(38, 59, 36, 46, (-3, 3)),
        stones=[(4, 41, 1.6), (25, 39, -1.6), (33, 50, 1.4), (46, 56, 1.4), (12, 62, -1.6), (61, 52, -1.4), (34, 62, 1.4), (30, 44, 1)],
        rows=dict(keeper=47, runner=48, striker=54, passer=61, child=61),
    ),
    False: dict(
        horizon=30, shore=[(0, 40), (12, 39), (30, 38), (63, 37)], clear=41, near=56, gravel=4.25,
        sky=[(0, 0.25), (3, 1.0), (5, 2.0), (13, 2.25), (20, 3.5), (23, 4.5), (27, 5.25), (30, 6.75)], glow=(2, 27, 20, 1.6, 0.5), sun=(4, 25, 3.4), dusk=1.5,
        clouds=[(11, [(-1, 9), (0, 5)], (5, 3.6)), (18, [(2, 13), (5, 10)], (6.2, 5)), (25, [(23, 38)], (7.0,)), (27, [(12, 21)], (7.6,))],
        sea=[(0, 6.6), (1, 5.4), (2, 4.4), (3, 3.4), (5, 2.6), (10, 1.8)],
        light=[(30, 0, 9, 9.6), (31, 1, 7, 9.4), (31, 22, 30, 7.4), (32, 0, 9, 9.6), (33, 0, 6, 9.4), (34, 1, 8, 9.2), (35, 0, 3, 9.0), (35, 6, 10, 8.6), (36, 1, 7, 9.0), (37, 0, 2, 8.6), (38, 2, 6, 8.2), (39, 0, 3, 7.8),
               (33, 18, 27, 8.0), (35, 14, 24, 7.0), (36, 30, 40, 6.2), (37, 19, 26, 5.6)],
        berg=dict(water=35, base=7.2, outline=[(43.6, 35), (44, 32), (46, 30), (47.6, 25), (50, 23.6), (52, 22), (53, 17), (55, 12), (58, 10), (60, 12.6), (62, 18), (66, 20), (66, 35)],
                  planes=[([(52, 22), (53, 17), (55, 12), (58, 9), (58, 18), (56, 23), (57, 36), (50, 36), (50, 27)], 6.2), ([(55, 12), (58, 9), (59, 11), (57.6, 18), (54, 22), (52.6, 18)], 8.0),
                          ([(43, 32), (46, 30), (47.6, 25), (50, 23.6), (51, 29), (52, 36), (43, 36)], 7.4), ([(47, 25), (50, 23), (53, 21), (53, 25), (49, 27)], 8.4), ([(53, 26), (56, 23), (57, 36), (53, 36), (51.6, 30)], 5.4),
                          ([(57.6, 9), (60, 12), (62, 18), (60, 22), (57.6, 18)], 4.2), ([(56, 23), (57.6, 18), (60, 22), (59.6, 29), (61, 36), (57, 36)], 2.6), ([(62, 18), (67, 20), (67, 27), (59.6, 29), (60, 22)], 3.8), ([(59.6, 29), (67, 27), (67, 36), (61, 36)], 1.8)]),
        goal=(38, 59, 39, 50, (-3, 3)),
        stones=[(4, 47, 1.4), (25, 44, -1.4), (33, 53, 1.2), (46, 58, 1.2), (12, 63, -1.4), (61, 55, -1.2), (34, 62, 1.2), (30, 48, 1)],
        rows=dict(keeper=50, runner=51, striker=56, passer=62, child=62),
    ),
}

# Everyone's round: 24 steps of two frames each. The second number is the frame a person's steps change on, so that not all move at once.
ROUNDS = {
    'keeper': (0, [(43, 'ready', -1)] * 2 + [(45, 'lunge', 1), (46, 'dive', 1)] + [(47, 'down', 1)] * 2 + [(46, 'kneel', 1), (45, 'hold', -1), (45, 'hold', -1), (44, 'throw', -1), (43, 'after', -1), (43, 'after', -1)]
               + [(43, 'stand', -1)] * 7 + [(43, 'ready', -1)] * 5),
    'runner': (1, track(15, ('run', 1, 0), ('run', 1, 3), ('stay', 4, 'stand', 1), ('run', 6, -3), ('stay', 6, 'stand', 1), ('stay', 2, 'hips', 1), ('run', 4, 3))),
    'striker': (0, track(28, ('stay', 1, 'wind', 1), ('stay', 2, 'kick', 1), ('stay', 4, 'stand', 1), ('run', 4, -3), ('stay', 4, 'stand', 1), ('stay', 4, 'hips', 1), ('run', 4, 3), ('stay', 1, 'wind', 1))),
    'passer': (0, track(12, ('stay', 4, 'stand', 1), ('run', 2, -3), ('stay', 3, 'stand', 1), ('stay', 4, 'call', 1), ('stay', 4, 'stand', 1), ('stay', 1, 'wind', 1), ('stay', 2, 'kick', 1), ('stay', 2, 'stand', 1), ('run', 2, 3))),
    'child': (1, track(50, ('stay', 4, 'hips', -1), ('stay', 3, 'call', -1), ('stay', 4, 'stand', -1), ('run', 2, -3), ('stay', 5, 'hips', -1), ('run', 2, 3), ('stay', 4, 'hips', -1))),
}
_STILL, _FILM = {}, {}


def film(art):
    if art not in _FILM:
        out = []
        for k in range(FRAMES):
            im = np.zeros((N, N, 3))
            scene(art, k).lay(im)
            out.append(np.clip(im, 0, 255).round())
        _FILM[art] = np.stack(out)
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'football match')


if __name__ == '__main__':
    skies = {'late evening': [(y, pk.shade('nu_pitch_sky', s)) for y, s in PLAN[False]['sky'][2:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
