"""Wreck Garden: the bow of an old steamship on a sandy bottom, grown over with soft corals and sponges, batfish circling, two small divers with torches. No name, no treasure. Part of the Below the Surface series.

The picture: a tall straight steamship stem, seen from low down and a little off its own course, rises from pale sand at 20 to 25 m and leans a little. Its plates run aft in level rows with a few joints and streaks of rust, a curved rail stands round the raised foredeck, and the lower deck behind it goes off into the blue. The anchor chain hangs from the one hawse hole on this side and runs down in a curve to the sand. Soft corals in orchid, pink and orange hang from the deck's edge and the stem, a red sea fan reaches out from the stem, violet tube sponges and a barrel sponge stand on the sand, and small bright fish keep close to the plates. It is a ship of our own, with no name and no flag.

Scale, in the art: 5.6 px to the metre at the stem, so the bow is 8.7 m from the sand to the deck and 9.8 m to the rail, and a diver 14 px long is 2.5 m with fins. On the face it is 4.2 px to the metre, the sand lies 1.2 m higher up the bow, and a diver is 10 px, 2.4 m. The batfish are 50 cm and much nearer to us than the ship: the near side of their ring is about 3 m from our eye where the stem is 11 m, so there they are drawn 12 px tall, and 8 px on the far side.

The story, one a loop: one diver swims down along the stem, and the torch goes slowly from the corals under the rail to the foot of the bow and up again; what it falls on lights up into full colour and dims behind it. The other swims along the rail, turns upright, and swims back (on the face this diver hangs in the column beside the date). The batfish circle once, bubbles climb, and the fringe of soft coral sways by one pixel.

The motion: the divers move on the frame of every three on which all else holds, so the two never share a step. Torch light is added as steps on each material's own ramp and changes by a small part of a step at a time.

The face: the bow stays below row 25 and right of column 33; the clock and date lie on plain teal water, and nothing changes at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wreck-garden'
FRAMES, SPEED = 48, 200
META = {"title": "Wreck Garden", "category": "nature",
        "description": "The bow of an old steamship stands on a sandy sea floor, grown over with soft corals and sponges, as batfish circle and two small divers shine their torches. #ocean #coral #pixelart"}
TEXT = ('#06164A', '#4A0840')          # the series' dark pair: a clock in deep navy and a date in plum, on sunlit water

# The series' ramps, as the opener set them: shadow .. full light, 11 steps (0-10). Then this design's own, uw_wreck_*.
pk.register_ramps({
    'uw_teal': pk.make_ramp(['#06203E', '#0A4468', '#107494', '#34A6BC', '#86D4DA', '#E0F8F4']),
    'uw_sand': pk.make_ramp(['#284880', '#5484A8', '#94B4B8', '#D2D2B4', '#F4EACA', '#FFFBE8']),
    'uw_rust': pk.make_ramp(['#101838', '#3C2C4C', '#7A4448', '#B46C4C', '#E0A46C', '#FAE0B0']),
    'uw_coral_pink': pk.make_ramp(['#3C1A5C', '#8C3480', '#DC5C94', '#FF94A8', '#FFCCC4', '#FFF2E4']),
    'uw_coral_orange': pk.make_ramp(['#3C1C50', '#8E3450', '#DC5C3C', '#FC9248', '#FFC878', '#FFF2C4']),
    'uw_coral_violet': pk.make_ramp(['#1C1A5C', '#48348E', '#7C58C0', '#AC8CE0', '#D8C4F4', '#F8F0FF']),
    'uw_coral_gold': pk.make_ramp(['#34305C', '#74604C', '#B8923C', '#ECC450', '#FFE690', '#FFFBD4']),
    'uw_sponge_red': pk.make_ramp(['#2A1244', '#701C4C', '#BC2C48', '#EC5850', '#FF9C80', '#FFE0C8']),
    'uw_soft_coral': pk.make_ramp(['#341E64', '#743C94', '#BC68B4', '#EC9CCC', '#FFCCE0', '#FFF4F4']),
    'uw_silver': pk.make_ramp(['#0E2A66', '#2C5C96', '#6C9CC4', '#B0CEDC', '#E8F2F0', '#FFFFFA']),
    'uw_gold_fish': pk.make_ramp(['#24486C', '#8A6048', '#DCA430', '#FFD040', '#FFEC90', '#FFFDDC']),
    'uw_white': pk.make_ramp(['#3C6CB4', '#7CA8D8', '#B8D4EC', '#E8ECE8', '#FFF8E6', '#FFFFFC']),
    'uw_black': pk.make_ramp(['#040614', '#0C1430', '#1C2A50', '#3C5078', '#7C90AC', '#CCD8E0']),
    'uw_lamp': pk.make_ramp(['#081230', '#12406A', '#3C8498', '#A0C8B0', '#FCEEB8', '#FFFFF0']),
    'uw_skin': pk.make_ramp(['#241C3C', '#60383C', '#A0664C', '#D4986C', '#F2C49C', '#FFECD8']),
    'uw_suit': pk.make_ramp(['#070A22', '#14204E', '#28407C', '#4C6CA4', '#8CACCC', '#DCE8F0']),
    'uw_fin_orange': pk.make_ramp(['#5C1C3C', '#B43C2C', '#FC7C24', '#FFB044', '#FFDE88', '#FFF8D8']),
    'uw_fin_yellow': pk.make_ramp(['#4C3C48', '#A47C34', '#F4C42C', '#FFE254', '#FFF2A0', '#FFFDE4']),
    'uw_fin_coral': pk.make_ramp(['#4C1444', '#A42850', '#F04C5C', '#FF8478', '#FFBCA4', '#FFECDC']),
    # ---- this design's own
    # the old hull's steel: ink teal (0-1), slate teal (2-3), plum grey (4-5), dull rust (6-7), torchlit cream (8-10)
    'uw_wreck_plate': pk.make_ramp(['#0A1C3A', '#1C3854', '#484C62', '#82625E', '#C29072', '#F6D8A8']),
    # batfish: navy shade (0-1), blue grey (2-3), warm silver (4-6), pale gold (7-8), glint (9-10)
    'uw_wreck_batfish': pk.make_ramp(['#1A2A54', '#4E6484', '#98A49C', '#DCD2A4', '#F8EEC4', '#FFFFF2']),
    # barrel sponge: plum shade (0-1), mauve brown (2-4), rose brown (5-6), peach (7-8), cream (9-10)
    'uw_wreck_barrel': pk.make_ramp(['#24183C', '#5C3450', '#94586A', '#C88C84', '#F0C4A4', '#FFEBD0']),
})
FINE = ('uw_column', 'uw_surface', 'uw_shallow', 'uw_open', 'uw_teal', 'uw_indigo', 'uw_abyss', 'uw_shaft', 'uw_ice')   # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS            # one turn a loop, a pose at a time
TICKS = FRAMES // 3                   # 16 moves a loop for what must share the 5% flash limit


def tick(k, slot):
    """The moves made by the frame k by a group that moves on the frame `slot` (0, 1 or 2) of every three: -1 to 15, where -1 is the last move of the loop before."""
    return (k - slot) // 3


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


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps (per=2: half steps, 4: quarter steps), so that shapes stay crisp."""
    return np.round(step * per) / per

YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, bent light) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, y0, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its first row on row y0; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def water(stops, ramp_wander=0.0, seed=4):
    """The water column as steps of one ramp: stops of (row, step), straight between them. ramp_wander: how many steps the bands wander along their length, so that no depth is a ruled line."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    return s + ramp_wander * (vn(XX, YY * 2.2, 13.0, seed) - 0.5)


def glow(x, y, reach=10.0, steps=3.0, flat=1.0):
    """The steps a light at (x, y) adds around it, strongest at its heart and gone at about twice `reach`: for an animal's own light, a lamp's haze, a torch on rock. flat under 1 squashes it."""
    return steps * np.exp(-(np.hypot(XX - x, (YY - y) / flat) / reach) ** 2)


def cone(x, y, angle, half=0.20, reach=34.0, steps=4.0):
    """The steps a lamp's beam adds: a wedge from (x, y) toward `angle` (radians, 0 right, positive down), `half` radians to either side, soft at its edges and fading along its length."""
    d, a = np.hypot(XX - x, YY - y), np.arctan2(YY - y, XX - x)
    off = np.abs((a - angle + math.pi) % (2 * math.pi) - math.pi)
    return steps * ease((half - off) / (half * 0.55)) * np.clip(1 - d / reach, 0, 1) ** 0.7


# ---- the divers, as the opener drew them: h hood, g mask, s skin, t suit, T its underside, k the tank, l and L the far and the near leg, d and F their fins, b the torch
SUIT = dict(h=('uw_suit', 0.6), s=('uw_skin', 5.0), g=('uw_fin_yellow', 5.4), y=('uw_fin_yellow', 6.4), t=('uw_suit', 3.6), T=('uw_suit', 1.8), l=('uw_skin', 3.6), L=('uw_skin', 4.8), F=('uw_fin_orange', 4.4), d=('uw_fin_orange', 2.8))
DIVER = {
    # 14 px from hand to fin tip, swimming level; trimmed slightly head down, hovering
    'swim': ['....kk........',
             '.hhkkkk.......',
             '.gstttttllldd.',
             '..sTTTTLLl..dd',
             '.s.....LLLFF..',
             'b.........FFF.'],
    'kick': ['....kk.....FF.',
             '.hhkkkk..LFFF.',
             '.gstttttLLL...',
             '..sTTTTLlll...',
             '.s.......lldd.',
             'b...........d.'],
    'hover': ['.hh...',
              '.gskk.',
              '.ttkk.',
              'sttkk.',
              'b.TT..',
              '..Ll..',
              '..L.l.',
              '..LFdd',
              '.FF...']}
KIT = dict(SUIT, k=('uw_silver', 5.6), b=('uw_lamp', 9.0))


def diver(T, x, y, pose, flip=False, legend=KIT, light=0.0):
    """A small diver with a tank and a torch in the hand: 'swim' and 'kick' by turns, or 'hover'. No brand, no knife; keep 3 px of clear water round every one."""
    T.sprite(DIVER[pose], x, y, legend, flip=flip, light=light)


# ---- the bow, as a solid in metres: x aft from the stem, z up from the sand, y to either side

class Bow:
    """The bow seen from low down, a little off its own course. Every pixel of the panel that it covers knows its place on the hull: x, z, the side (1 the near one, -1 the far one) and its distance. stem: the panel's place where the stem goes into the sand; scale: pixels to the metre there; eye: the height of our eye over the sand; buried: metres of the bow hidden in it."""
    LONG, BREAK = 60.0, 10.5              # metres aft that are drawn, and where the raised foredeck ends

    def __init__(self, stem, scale, off=67, away=17.0, eye=2.4, list_=7.0, buried=0.0):
        self.stem, self.away, self.f = stem, away, scale * away
        self.eye, self.buried = eye, buried
        self.turn, self.roll = math.radians(off), math.radians(list_)
        self.level = stem[1] - self.f * eye / away          # the row of our own eye's height
        sup = 6
        x, v = np.meshgrid(np.linspace(0, 1, 1800) ** 1.6 * self.LONG, np.linspace(0, 1, 520))
        z = buried + v * (self.top(x) - buried)
        near, at = np.full((N * sup, N * sup), 1e9), np.zeros((N * sup, N * sup, 3))
        for side in (1, -1):
            px, py, d = self.see(x, z, side)
            i, j = np.floor((px + 0.5) * sup).astype(int), np.floor((py + 0.5) * sup).astype(int)
            ok = (i >= 0) & (i < N * sup) & (j >= 0) & (j < N * sup)
            order = np.argsort(-d[ok], kind='stable')          # the nearest is written last
            i, j, d, q = i[ok][order], j[ok][order], d[ok][order], np.stack([x[ok], z[ok], np.full(ok.sum(), side)], -1)[order]
            keep = d < near[j, i]
            near[j[keep], i[keep]], at[j[keep], i[keep]] = d[keep], q[keep]
        hit = (near < 1e8).reshape(N, sup, N, sup).transpose(0, 2, 1, 3).reshape(N, N, -1)
        self.on = hit.mean(-1) >= 0.5
        many = np.maximum(hit.sum(-1), 1)

        def mean(a):
            return (a.reshape(N, sup, N, sup).transpose(0, 2, 1, 3).reshape(N, N, -1) * hit).sum(-1) / many
        self.x, self.z, self.side, self.d = mean(at[..., 0]), mean(at[..., 1]), np.sign(mean(at[..., 2]) + 1e-6), mean(np.where(near < 1e8, near, 0))

    def top(self, x):
        """The height of the deck's edge: a little higher toward the stem, and one deck lower behind the foredeck."""
        return np.where(x < self.BREAK, 8.7 - 0.06 * x, 5.9)

    def see(self, x, z, side=1, out=0.0):
        """The panel's place of a point on the hull, `out` metres off its plates, and its distance."""
        t = np.clip(np.asarray(z) / 8.7, 0, 1)
        beam, fine = 4.6 + 3.0 * t ** 1.5, 0.30 + 0.66 * t ** 1.7
        y = side * (beam * (1 - np.exp(-np.asarray(x) * fine / beam)) + out)
        y, z = y * math.cos(self.roll) - z * math.sin(self.roll), z * math.cos(self.roll) + y * math.sin(self.roll)
        d = self.away + x * math.sin(self.turn) - y * math.cos(self.turn)
        return self.stem[0] + self.f * (x * math.cos(self.turn) + y * math.sin(self.turn)) / d, self.level - self.f * (z - self.buried - self.eye) / d, d

    def at(self, x, z, side=1):
        px, py, _ = self.see(x, z, side)
        return int(math.floor(px + 0.5)), int(math.floor(py + 0.5))


# ---- the garden. k its brightest tips, l, m and n body to shade, o a dark opening or underside, s a pale stalk

TONE = dict(k=5.6, l=4.6, m=3.5, n=2.3, o=0.9, s=6.4)
# soft corals hanging from the steel, their first row on it: round lobes on a pale stalk, each lit above and dark below
HANG = {
    'full': ['...ss...',
             '.klsmkl.',
             'kllmsllm',
             'lmmnslmn',
             '.nnklmno',
             '.kllmsn.',
             '.lmmnskl',
             '..nnolmn',
             '...kl.n.',
             '...mn...'],
    'small': ['.ss...',
              '.klsl.',
              'klmmnk',
              'lmnklm',
              '.nklmn',
              '.lmno.',
              '..mn..',
              '..n...'],
    'wisp': ['.s.',
             'kls',
             'lmn',
             '.kl',
             '.mn',
             '.n.']}
# sponges standing on the sand, their last row on it
STAND = {
    'tubes': ['......kkl',
              '......ool',
              '......lmn',
              '...kkllmn',
              '...oollmn',
              '...lmnlmn',
              '...lmnlmn',
              'kkllmnlmn',
              'oollmnlmn',
              'lmnlmnlmn',
              '.mnlmnlm.',
              '..nmmnn..'],
    'pipes': ['...kkl.',
              '...ool.',
              'kkllmn.',
              'oollmn.',
              'lmnlmkl',
              'lmnlmol',
              'lmnlmln',
              '.mnlmn.'],
    'barrel': ['...k.lk....',
               '..lkooonl..',
               '.kloooooml.',
               '.lkmooonmn.',
               'lkmllnmnnmo',
               'klmlnmmnmno',
               'lkmlnmmnmno',
               'klmllnmnmoo',
               '.lmlnmmnno.',
               '.klmlnmnmo.',
               '..mlnmnno..'],
    'urn': ['.lkllm.',
            '.oooon.',
            '.klmnn.',
            'klmlnno',
            'klmlnno',
            '.lmmnn.',
            '..mnn..']}
# sea fans seen nearly edge-on, reaching out to the left from the steel: their root is the last pixel of the marked row
REACH = {
    'fan': (7, ['....k.....',
                '..k.l.k...',
                '..l.m.l...',
                'k..lm.m.k.',
                '.l..mm..l.',
                '.lm..m.mm.',
                'k..mm.mm..',
                '.llmmmmmnn',
                '.....mm...',
                'kllmm..m..',
                '...l.mm.l.',
                '..k..l...k',
                '....k.....']),
    'twig': (4, ['..k....',
                 '...l.k.',
                 'kl..ml.',
                 '..lm.m.',
                 '.k.mmnn',
                 'l.mm...',
                 '.l..ml.',
                 '..k..k.'])}


# ---- the batfish, about 50 cm: a tall silver-gold disc with two dark bars, one through the eye and one behind the gill, and long fins swept back. b a bar, e the eye, s the lip, k to n pale to shade, y the yellow breast fin

BAT = dict(k=('uw_wreck_batfish', 8.6), l=('uw_wreck_batfish', 7.2), m=('uw_wreck_batfish', 5.8), n=('uw_wreck_batfish', 4.2), s=('uw_wreck_batfish', 5.4), b=('uw_black', 4.0), e=('uw_black', 0.8), y=('uw_gold_fish', 6.6), w=('uw_wreck_batfish', 3.0))
BATFISH = {
    # near us, heading left
    'near': ['.....nnw.',
             '...lmnw..',
             '..klmn...',
             '.klblmn..',
             'kblblmm.w',
             'sblblllmn',
             'kblbylmnn',
             'kblblmm.w',
             '.klblmn..',
             '..klmn...',
             '...lmnw..',
             '.....nnw.'],
    # turning away from us at the left end, and toward us at the right end: thin
    'away': ['..nw',
             '.lm.',
             '.lm.',
             'klbn',
             'klbn',
             'klbn',
             'klbn',
             '.lm.',
             '.lm.',
             '..nw'],
    'toward': ['.wn..',
               '..mm.',
               '.nlbm',
               'wmlbl',
               'nmlbe',
               'nmlbl',
               'wmlbl',
               '.nlbm',
               '..mm.',
               '.wn..'],
    # on the far side of the ring, heading right
    'far': ['.wn.....',
            '..nmbl..',
            'w.mlblb.',
            'nnmlblbl',
            'nnmlblbl',
            'w.mlblb.',
            '..nmbl..',
            '.wn.....'],
    # the same four for the face, further from us
    'near small': ['....nw.',
                   '..lmn..',
                   '.klbm..',
                   'kblbm.w',
                   'sblblmn',
                   'kblbm.w',
                   '.klbm..',
                   '..lmn..',
                   '....nw.'],
    'away small': ['..nw',
                   '.lm.',
                   'klbn',
                   'klbn',
                   'klbn',
                   '.lm.',
                   '..nw'],
    'toward small': ['wn..',
                     '.mm.',
                     'nlbk',
                     'nlbl',
                     'nlbk',
                     '.mm.',
                     'wn..'],
    'far small': ['.wnn..',
                  '..mbl.',
                  'nmlblb',
                  'nmlblb',
                  '..mbl.',
                  '.wnn..'],
}
# small bright fish that hold their places close to the coral
BRIGHT = {'orange': dict(k=('uw_fin_orange', 6.6), l=('uw_fin_orange', 4.6), m=('uw_fin_coral', 4.2)), 'gold': dict(k=('uw_gold_fish', 8.0), l=('uw_gold_fish', 6.0), m=('uw_gold_fish', 4.2))}
LITTLE = ['.kk.m',
          'kllm.',
          '.l..m']
# a diver at the face's scale: 10 px from hand to fin tip
SMALL_DIVER = {
    'swim': ['...kk.....',
             '.hkkk.....',
             '.gstttll.d',
             '..sTTTLLdd',
             '.s.....FF.',
             'b.........'],
    'kick': ['...kk...FF',
             '.hkkk.LLF.',
             '.gstttLl..',
             '..sTTT.ll.',
             '.s......dd',
             'b.........'],
    'hover': ['.hh..',
              '.gskk',
              '.stkk',
              'b.tT.',
              '..lL.',
              '..l.L',
              '.dd.F'],
    'tread': ['.hh..',
              '.gskk',
              '.stkk',
              'b.tT.',
              '..lL.',
              '.l.L.',
              'dd.FF']}


# ---- the picture

# The garden: (kind, drawing, ramp, metres aft, metres up or None for the rail, side, flipped, whether it sways). The far ones first, so the near ones overlap them.
PLAN = {
    True: dict(
        bow=dict(stem=(31, 59), scale=5.6, off=62, away=11.0, eye=1.9),
        water=[(0, 5.75), (12, 5.0), (26, 4.0), (40, 3.0), (52, 2.5), (63, 2.5)],
        shine=(38, 10, 20, 1.5), reach=8.0,
        fringe=((3.4, 4.9, 'uw_coral_orange', 10, 5), (7.0, 9.2, 'uw_coral_pink', 8, 8)),
        garden=(
            ('REACH', 'fan', 'uw_sponge_red', 0.0, 2.7, 1, False, False),
            ('HANG', 'wisp', 'uw_soft_coral', 2.1, None, 1, False, True),
            ('HANG', 'full', 'uw_soft_coral', 1.2, None, 1, False, True),
            ('HANG', 'full', 'uw_coral_pink', 0.6, 5.0, 1, False, True),
            ('HANG', 'small', 'uw_coral_orange', 5.2, 3.6, 1, False, True)),
        floor=(('tubes', 'uw_coral_violet', 27, 62), ('barrel', 'uw_wreck_barrel', 57, 61)),
        posts=1.9, hawse=(2.4, 6.6), chain=((0, 0), (0, 10), (1, 19), (4, 27), (8, 33), (12, 42)),
        ring=(11.5, 16, 8, 10), bats=(0.0, 0.21875, 0.4375, 0.6875),
        bright=((50, 36, 'orange', 1, 0), (54, 42, 'orange', 1, 3), (45, 49, 'gold', 0, 5)),
        one=((0, 1, 34), (4, 1, 34), (15, 3, 43), (18, 3, 43), (29, 1, 34), (32, 1, 34)),
        two=((0, 49, 3), (3, 49, 3), (13, 41, 1), (18, 41, 1), (28, 49, 3), (32, 49, 3)),
    ),
}
PLAN[False] = dict(
    bow=dict(stem=(38, 61), scale=4.2, off=62, away=11.0, eye=1.7, buried=1.2),
    water=[(0, 6.0), (24, 5.75), (29, 4.75), (40, 2.75), (52, 2.25), (63, 2.25)],
    shine=(48, 34, 12, 1.0), reach=5.6,
    fringe=((0.9, 2.2, 'uw_soft_coral', 5, 3), (3.6, 5.6, 'uw_coral_orange', 7, 5), (7.6, 9.6, 'uw_coral_pink', 5, 8)),
    garden=(
        ('REACH', 'twig', 'uw_sponge_red', 0.0, 3.3, 1, False, False),
        ('HANG', 'small', 'uw_coral_pink', 0.9, 5.7, 1, False, True),
        ('HANG', 'wisp', 'uw_coral_orange', 5.4, 3.6, 1, False, True)),
    floor=(('pipes', 'uw_coral_violet', 29, 63), ('urn', 'uw_wreck_barrel', 59, 63)),
    posts=2.6, hawse=(2.4, 6.4), chain=((0, 0), (0, 7), (1, 13), (3, 18), (6, 22), (9, 28)),
    ring=(14, 39, 11, 7), bats=(0.0, 0.28125, 0.5, 0.78125),
    bright=((54, 51, 'orange', 1, 0),),
    one=((0, 9, 50), (4, 9, 50), (15, 12, 54), (18, 12, 54), (29, 9, 50), (32, 9, 50)),
    two=((0, 58, 15), (4, 58, 15), (15, 58, 18), (18, 58, 18), (29, 58, 15), (32, 58, 15)),
    air=(('one', 2, 29), ('one', 18, 29), ('two', 6, -3), ('two', 20, -3)),
)
PLAN[True]['air'] = (('one', 2, -3), ('one', 18, -3), ('two', 8, -3), ('two', 22, -3))
KITS = dict(one=KIT, two=dict(KIT, t=('uw_suit', 5.4), T=('uw_suit', 3.4), F=('uw_fin_yellow', 4.6), d=('uw_fin_yellow', 3.0), s=('uw_skin', 3.6), l=('uw_suit', 2.0), L=('uw_suit', 3.4)))

_BOW = {}


def bow(art):
    if art not in _BOW:
        _BOW[art] = Bow(**PLAN[art]['bow'])
    return _BOW[art]


def sand(art):
    """The sandy bottom: (where it lies, its steps, how far it has gone into the blue). It is level; its far part goes off into the water without a line."""
    B = bow(art)
    row = YY - B.level
    far = B.f * B.eye / np.maximum(row, 0.4)                      # metres from our eye
    s = (3.8 if art else 3.4) + 1.5 * (vn(XX / 3.2, YY * 1.3, 2.6, 21) - 0.5) + 0.9 * (vn(XX / 6, YY / 1.5, 2.0, 22) - 0.5)
    return row > 0.5, whole(s, 2), np.clip(1 - np.exp(-(far - 9.0) / 13.0), 0, 1)


def flecks(on, least):
    """The mask without its patches of fewer than `least` joined pixels."""
    on, left = on.copy(), {(int(y), int(x)) for y, x in zip(*np.nonzero(on))}
    for p in sorted(left):
        if p in left:
            todo, got = [p], [p]
            left.discard(p)
            while todo:
                y, x = todo.pop()
                for q in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                    if q in left:
                        left.discard(q)
                        todo.append(q)
                        got.append(q)
            if len(got) < least:
                for q in got:
                    on[q] = False
    return on


def shell(T, art):
    """The hull: rows of plates with a few joints, rust under the rail and the hawse hole, slate teal low down, a pale stem and rail, and a few patches of crust."""
    B = bow(art)
    on = B.on
    strake = np.floor(B.z / 1.5)
    butt = np.floor(B.x / 3.0 + 0.5 * (strake % 2))
    s = 3.6 + 0.7 * (_hash(strake, butt, 31) - 0.5) + 0.16 * (B.z - 5)
    below, after = np.vstack([strake[1:], strake[-1:]]), np.hstack([butt[:, 1:], butt[:, -1:]])
    s = np.where((after != butt) & on & (strake == np.hstack([strake[:, 1:], strake[:, -1:]])), s - 0.6, s)          # upright joints, where two plates meet
    s = np.where((below != strake) & on & np.vstack([on[1:], on[-1:]]), s - 1.3, s)
    s = np.where(B.side < 0, 1.4 + 0.10 * (B.z - 5), s)
    T.put(on, 'uw_wreck_plate', whole(s, 2))
    run = B.top(B.x) - B.z          # metres below the deck's edge: rust runs down in narrow streaks of unlike length
    streak = _hash(XX, 0 * XX, 37) > 0.86
    T.put(on & (B.side > 0) & (B.x < B.BREAK) & streak & (run < 1.5 + 3.5 * _hash(XX, 0 * XX + 1, 35)), 'uw_rust', whole(s + 0.2, 2))
    edge = np.minimum(B.top(B.x) - B.z, 2.2 * B.x + 1.0)
    crust = vn(XX, YY, 3.2, 41) + 0.22 * vn(XX, YY, 1.0, 42) + 0.10 * np.clip(2.0 - edge, -2, 2)
    kind = vn(XX, YY, 6.5, 45)
    hx, hy = B.at(*PLAN[art]['hawse'])
    grown = flecks(on & (crust > 0.90) & (B.side > 0) & (B.x < B.BREAK) & (np.hypot(XX - hx, YY - hy) > PLAN[art]['reach'] * 0.8), 4)
    for lo, hi, ramp, st in ((0, 0.42, 'uw_coral_violet', 2.6), (0.42, 0.56, 'uw_coral_gold', 2.2), (0.56, 1.01, 'uw_coral_orange', 2.0)):
        T.put(grown & (kind >= lo) & (kind < hi), ramp, whole(st + 1.6 * (vn(XX, YY, 1.0, 44) - 0.5), 2))
    for z in np.linspace(0, 9.7, 200):                                       # the stem bar, one bright edge from the rail to the sand
        x, y = B.at(0.0, z)
        T.dot(x, y, 'uw_wreck_plate', 5.5 + 0.12 * (z - 5))
    for x in np.linspace(0, 40, 900):                                        # the deck's edge
        if abs(x - B.BREAK) > 0.2:
            T.dot(*B.at(x, B.top(x)), 'uw_wreck_plate', 7.0)
    return on


def railing(T, art):
    """The curved rail round the foredeck: the far side first, then the near one, thin posts under one unbroken line."""
    B = bow(art)
    for side, st, end in ((-1, 3.4, 4.0), (1, 6.2, B.BREAK)):
        for x in np.arange(0.0 if side > 0 else 1.0, end + 0.01, PLAN[art]['posts']):
            (x0, y0), (_, high) = B.at(x, B.top(x), side), B.at(x, B.top(x) + 1.15, side)
            for y in range(high, y0):
                T.dot(x0, y, 'uw_wreck_plate', st - 1.4)
        for x in np.linspace(0, end, 300):
            T.dot(*B.at(x, B.top(x) + 1.15, side), 'uw_wreck_plate', st)


def fringe(T, art, p):
    """Soft corals hanging along the rail like a fringe, each strand from its own length of rail: tufts of unlike length with bare steel between. The long ones sway one pixel to each side, a wave from the stem aft."""
    B = bow(art)
    for lo, hi, ramp, long, seed in PLAN[art]['fringe']:
        cols = {}
        for x in np.linspace(lo, hi, 400):
            px, py = B.at(x, B.top(x))
            cols.setdefault(px, (py, x))
        for px, (py, x) in sorted(cols.items()):
            mid = 1 - abs((x - lo) / (hi - lo) * 2 - 1) ** 2.2
            n = int(round(long * (0.2 + 0.8 * mid) * (0.40 + 0.95 * _hash(float(px), 1.0, seed))))
            for j in range(1, n + 1):
                push = int(round(1.0 * math.sin(TURN * p - 0.55 * x + 0.4))) if j > 4 else 0
                lobe = (j + int(3 * _hash(float(px // 2), 2.0, seed))) % 3
                s = (5.2, 4.2, 2.9)[lobe] - 0.8 * ((px + (j // 3)) % 2) - (0.8 if j == 1 else 0) + (0.8 if j == n else 0)
                T.dot(px + push, py + j, ramp, whole(s, 2))


def place(T, art, p):
    P, B = PLAN[art], bow(art)
    for kind, name, ramp, x, z, side, flip, sways in P['garden']:
        px, py = B.at(x, B.top(x) if z is None else z, side)
        leg = {c: (ramp, s) for c, s in TONE.items()}
        if kind == 'REACH':
            row, rows = REACH[name]
            T.sprite(rows, px - len(rows[0]) + 1, py - row, leg)
            continue
        rows = HANG[name]
        w = len(rows[0])
        for j, r in enumerate(rows):
            push = int(round(1.1 * math.sin(TURN * p - 0.5 * x + 0.4) * min(1, j / 5))) if sways else 0
            T.sprite([r], px - w // 2 + push, py + j, leg, flip=flip)


def chain(T, art):
    """The anchor chain, out of the one hawse hole on this side and down in a curve to the sand: links by turns broad and narrow."""
    P, B = PLAN[art], bow(art)
    x0, y0 = B.at(*P['hawse'])
    for dx, dy, st in ((-1, -1, 5.0), (0, -1, 5.5), (1, -1, 4.5), (-1, 0, 4.0), (0, 0, 0.0), (1, 0, 0.4), (-1, 1, 3.0), (0, 1, 0.0), (1, 1, 2.0)):
        T.dot(x0 + dx, y0 + dy, 'uw_wreck_plate', st)
    pts = np.array(P['chain'], float)
    t = np.linspace(0, len(pts) - 1, 400)
    i = np.clip(np.floor(t).astype(int), 0, len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, d = (pts[np.clip(i + k, 0, len(pts) - 1)] for k in (-1, 0, 1, 2))
    q = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    seen = []
    for (x, y), r in zip(q, run):
        c = (int(round(x0 + x)), int(round(y0 + 1 + y)))
        if c not in seen:
            seen.append(c)
            broad = int(r / 2) % 2
            T.dot(*c, 'uw_wreck_plate', 7.4 if broad else 5.6)
            if broad:
                T.dot(c[0] + 1, c[1], 'uw_wreck_plate', 4.6)


def bats(T, art, p):
    """The batfish, once round their ring in a loop: near us heading left, thin as they turn, smaller and bluer on the far side."""
    cx, cy, rx, ry = PLAN[art]['ring']
    got = []
    for n, lag in enumerate(PLAN[art]['bats']):
        a = (p / BEATS + lag) % 1.0
        turn = 2 * math.pi * a
        x, y = cx - rx * math.sin(turn), cy - ry * math.cos(turn)
        name = 'near' if a < 0.16 or a >= 0.86 else 'away' if a < 0.30 else 'far' if a < 0.72 else 'toward'
        got.append((-math.cos(turn), name, x, y))
    for _, name, x, y in sorted(got):
        rows = BATFISH[name if art else name + ' small']
        T.sprite(rows, max(0, int(round(x - len(rows[0]) / 2))), int(round(y - len(rows) / 2)), BAT, light=-1.4 if name == 'far' else 0)
    return got


def swims(art, who, p):
    """(Column, row, drawing, heading right, the lamp's place) of a diver at the pose p. The first keeps facing the bow and swims down along the stem and up again; the second swims along the rail, turns upright, and swims back."""
    keys = PLAN[art][who]
    x, y = (int(math.floor(np.interp(p, [q[0] for q in keys], [q[i] for q in keys]) + 0.5)) for i in (1, 2))
    right = who == 'one' or 16 <= p < 30
    if who == 'two' and not art:          # on the face he hangs upright in the column beside the date
        return x, y, 'tread' if p // 4 % 2 else 'hover', False, (x, y + 3)
    if who == 'two' and (14 <= p < 17 or p >= 30):
        rows = (DIVER if art else SMALL_DIVER)['hover']
        x, y, pose = x + (4 if art else 2), y - (1 if art else 0), 'hover'
    else:
        rows = (DIVER if art else SMALL_DIVER)['swim']
        pose = 'swim' if (p // 4 + (who == 'two')) % 2 else 'kick'
    hand = next(j for j, r in enumerate(rows) if 'b' in r)
    return x, y, pose, right, (x + (len(rows[0]) - 1 if right else 0), y + hand)


def torches(art, p, q):
    """The two torches at the pose p, in the hands of divers at their pose q: ((the lamp, the place its light falls on, how strong), ...). The first one's light goes slowly down the stem's corals and up again."""
    B = bow(art)
    u = float(np.interp(p, (0, 3, 16, 19, 31, 32), (0, 0, 1, 1, 0, 0)))
    u = ease(u)
    a = [np.interp(u, (0, 0.5, 1), q) for q in zip(B.at(1.6, 7.2), B.at(1.0, 3.6), B.at(1.4, 1.0))]
    x, y, _, right, lamp = swims(art, 'two', q)
    if not art:
        return (swims(art, 'one', q)[4], a), (lamp, B.at(7.4, 6.6))
    r = ease(float(np.interp(p, (3, 13, 18, 28), (0, 1, 1, 0))))
    b = np.array(B.at(7.2, 7.4)) * (1 - r) + np.array(B.at(4.0, 7.4)) * r
    return (swims(art, 'one', q)[4], a), (lamp, b)


def air(im, art, p):
    """The divers' air: short strings of bubbles from the head, climbing with a slight wander and, on the face, melting into the water below the date."""
    for who, start, top in PLAN[art]['air']:
        x, y, _, right, _ = swims(art, who, start)
        hx, hy = x + ((11 if art else 8) if right else 2), y - 1
        for i in range(3):
            u = ((p - start) % BEATS - 2.4 * i) * 1.5 / (hy - top)
            if 0 <= u <= 1:
                yy = hy + (top - hy) * u
                bx, by = int(round(hx + 1.3 * math.sin(0.35 * yy + start))), int(round(yy))
                if 0 <= by < N:
                    a = 0.9 if art else 0.9 * min(1, 2.5 * (1 - u))
                    im[by, bx] = im[by, bx] * (1 - a) + colours('uw_white', np.array(6.5 + 2.5 * u - 0.6 * i)) * a


def brights(T, art, p):
    """The small bright fish: each drifts two columns along the coral and back, once a loop, in its own time."""
    for x, y, look, right, lag in PLAN[art]['bright']:
        go = int(round(1.4 * math.sin(TURN * p + lag)))
        T.sprite(LITTLE, x + go, y, BRIGHT[look], flip=bool(right))


def scene(art, k=0):
    """One frame as a picture."""
    P, p = PLAN[art], beat(k)
    q = 2 * ((k + 1) // 3) % BEATS          # the divers move on the frame where all else holds, so the two never add up
    B = bow(art)
    im = np.zeros((N, N, 3))
    W = Tones()
    gx, gy, gr, gs = P['shine']
    w = water(P['water'], 0.5 if art else 0.25) + gs * np.exp(-(np.hypot(XX - gx, (YY - gy) / 0.8) / gr) ** 2)
    W.put(YY < N, 'uw_teal', whole(np.clip(w, 0, 10), 4))
    W.lay(im)
    blue = im.copy()
    lamps = torches(art, p, q)
    pool = np.zeros((N, N))
    for _, (tx, ty) in lamps:
        pool = np.maximum(pool, glow(tx, ty, P['reach'], 4.6))
    if not art:          # no light changes behind the clock and the date
        pool *= np.clip((YY - 28) / 4, 0, 1)
    floor, s, far = sand(art)
    S = Tones()
    S.put(floor, 'uw_sand', s)
    top = im.copy()
    under = np.zeros((N, N))          # the shade at the foot of each thing that stands on the sand
    for name, _, x, y in P['floor']:
        under = np.maximum(under, 1.6 * (np.hypot((XX - x - 2) / (0.62 * len(STAND[name][0])), (YY - y) / 2.2) < 1))
    under = np.maximum(under, 1.3 * np.exp(-((YY - np.where(B.on, YY, -99).max(0)) / 1.6) ** 2) * (np.where(B.on, 1, 0).max(0) > 0))
    S.lay(top, lift=0.5 * pool - under)
    im[floor] = (im * far[..., None] + top * (1 - far[..., None]))[floor]
    H = Tones()
    shell(H, art)
    top = im.copy()
    H.lay(top, lift=0.75 * pool)
    haze = np.clip(1 - np.exp(-(B.d - 15) / 22.0), 0, 0.85)[..., None]
    im[B.on] = (blue * haze + top * (1 - haze))[B.on]
    air(im, art, p)
    beams = np.zeros((N, N))          # seen only in the water; the first one's ends at the stem
    edge = np.where(B.on.any(1), B.on.argmax(1), B.at(0.0, 8.7)[0])[:, None]
    for n, ((lx, ly), (tx, ty)) in enumerate(lamps):
        b = cone(lx, ly, math.atan2(ty - ly, tx - lx), 0.36 if art or n == 0 else 0.27, math.hypot(tx - lx, ty - ly) + (12 if n == 0 else 6), 1.0)
        beams = np.maximum(beams, b * ~B.on * ((XX < edge) | (n == 1)))
    if not art:
        beams[:28, 10:55] = 0
    c = (whole(beams * 8) / 8 * 0.80)[..., None]
    im = im * (1 - c) + np.array(rgb('#FFEBA4'), float) * c
    G = Tones()
    railing(G, art)
    chain(G, art)
    fringe(G, art, p)
    place(G, art, p)
    for name, ramp, x, y in P['floor']:
        rows = STAND[name]
        G.sprite(rows, x - len(rows[0]) // 2, y - len(rows) + 1, {c: (ramp, v) for c, v in TONE.items()})
    G.lay(im, lift=0.8 * pool)
    F = Tones()
    brights(F, art, p)
    bats(F, art, p)
    for who in ('one', 'two'):
        x, y, pose, right, _ = swims(art, who, q)
        if art:
            diver(F, x, y, pose, flip=right, legend=KITS[who])
        else:
            F.sprite(SMALL_DIVER[pose], x, y, KITS[who], flip=right)
    F.lay(im)
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'garden')


if __name__ == '__main__':
    skies = {'sunlit water': [(y, hexc(film(False)[0][y, 31])) for y in range(4, 26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
