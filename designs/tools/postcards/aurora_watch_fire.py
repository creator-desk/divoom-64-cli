"""Aurora Watch: friends on folding camp chairs round a fire by a dark lake, a curtain of green and violet aurora overhead. For the Northwest Territories series.

The picture: a clear night early in September, the lakes still open. The aurora stands right overhead: its rays fan down from one point above the top edge, violet near it and green below. Black spruce lines the far shore and the rays lie faintly in the water. Four people sit and stand round a low ring of stones, warm on the side toward the fire and faintly green on top.

Scale, measured on the drawing: 13 px to the metre. The standing man is 21 px (1.7 m), a seated grown-up 17 px, a chair's seat 5 to 6 px (0.45 m), the child 14 px on a smaller chair.

The story, one a loop: the light in the rays is strong on one side, passes to the other and comes back; everyone looks up where the child points; the woman sips; the man takes a stick from the pile and lays it on the fire, which burns up, and a few sparks climb and fade; the old man sips; the child points again.

The face: the same people and fire; the point overhead lies beyond the top right corner, the bright rays stand right of the digits, and behind the digits they are faint and hold still.
"""
import math
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'aurora-watch-fire'
FRAMES, SPEED = 48, 200
META = {"title": "Aurora Watch", "category": "nature",
        "description": "Friends on camp chairs warm their hands on steaming mugs round a lakeside fire in the Northwest Territories, while green and violet northern lights fan out overhead. #aurora #northwestterritories #pixelart"}
# the series' light pair, for dusk and night: a clock in green-white and a date in birch gold
TEXT_LIGHT = ('#F4FFEE', '#FFD98A')

# The series' ramps used here, from the opener (virginia_falls_nahanni.py), and this design's own (nt_watch_*): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # deep indigo night: ink (0-1), indigo (2-3), blue violet (4-5), slate blue (6-7), star white (9-10)
    'nt_night': pk.make_ramp(['#070826', '#10144A', '#1F2C72', '#42589C', '#9CB0DC', '#FBFCEC']),
    # strong aurora, its green body: indigo (0-1), deep teal (2-3), green (4-6), bright green (7-8), green white (9-10)
    'nt_aurora': pk.make_ramp(['#10144A', '#0E4C66', '#15966E', '#42D888', '#A6F8A8', '#F2FFDC']),
    # its upper edge: indigo (0-1), violet (2-4), orchid (5-6), rose (7-8), pale rose (9-10)
    'nt_aurora_edge': pk.make_ramp(['#10144A', '#372A80', '#7240AE', '#BC5CB8', '#F296C0', '#FFE0E6']),
    # mist on water: river blue (0-2), silver blue (3-5), pearl (6-7), warm white (8-10)
    'nt_mist': pk.make_ramp(['#43709C', '#74A0C0', '#A8C6D8', '#D6DEE2', '#FAECD4', '#FFFDF0']),
    # still water under an aurora: ink (0-1), indigo teal (2-3), teal (4-5), green (6-7), pale green (8-10)
    'nt_aurora_water': pk.make_ramp(['#060A2A', '#0E2A54', '#12606E', '#26A07A', '#7EDE9C', '#E6FED2']),
    # peat, turf cut open, mud: ink brown (0-1), peat (2-3), brown (4-5), dun (6-7), pale (8-10)
    'nt_peat': pk.make_ramp(['#1C1834', '#3E2C3A', '#664A40', '#947254', '#C6A47A', '#F2DEB4']),
    # tundra rust: plum brown (0-1), russet (2-3), rust orange (4-5), amber (6-7), straw (8-10)
    'nt_rust': pk.make_ramp(['#34204A', '#743640', '#B85E34', '#E2923C', '#FAC86C', '#FFEFC0']),
    # spruce, dark and lit: ink blue (0-1), spruce (2-3), green (4-5), sunlit olive (6-7), gold green (8-10)
    'nt_spruce': pk.make_ramp(['#0A1C3C', '#113A48', '#23583E', '#567C3C', '#A4AC4C', '#ECDC8A']),
    # spruce and pine bark: plum (0-1), brown (2-3), grey brown (4-5), tan (6-7), lit (8-10)
    'nt_bark': pk.make_ramp(['#221A3C', '#4A3448', '#7A584E', '#AE8460', '#DEB888', '#FFE8BC']),
    # red paint: violet shade (0-1), wine (2-3), red (4-5), warm red (6-7), in lamplight (8-10)
    'nt_red_paint': pk.make_ramp(['#30184C', '#782448', '#C83A3E', '#EE6A48', '#FFAC6C', '#FFE6AE']),
    # yellow paint: violet shade (0-1), ochre plum (2-3), mustard (4-5), yellow (6-7), in lamplight (8-10)
    'nt_yellow_paint': pk.make_ramp(['#3E2E5C', '#8C6048', '#D89C38', '#F8CA4A', '#FFE488', '#FFF8CC']),
    # teal paint: indigo shade (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), in lamplight (8-10)
    'nt_teal_paint': pk.make_ramp(['#162452', '#17566E', '#22948E', '#5CC6A8', '#B8E6B0', '#FAFAD0']),
    # blue paint: indigo shade (0-1), deep blue (2-3), blue (4-5), sky blue (6-7), in lamplight (8-10)
    'nt_blue_paint': pk.make_ramp(['#161C54', '#26468C', '#3C78C8', '#78AAE2', '#C4D8E4', '#FFF6DA']),
    # white paint, snow on far peaks: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nt_white': pk.make_ramp(['#4660A2', '#849CCC', '#C0CCE2', '#EEE8E2', '#FFF6E2', '#FFFFF8']),
    # roofs, iron, boots, dark glass: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'nt_iron': pk.make_ramp(['#080A28', '#1C2446', '#3A466A', '#6E7E9A', '#B0BAC8', '#F2EEE0']),
    # flame and coals: wine (0-1), red (2-3), orange (4-6), gold (7-8), white gold (9-10)
    'nt_flame': pk.make_ramp(['#46143E', '#A82A32', '#F45E26', '#FF9E30', '#FFD85E', '#FFFBD0']),
    # wolf, goose's back: slate ink (0-1), slate (2-3), grey (4-5), silver fawn (6-7), pale (8-10)
    'nt_wolf': pk.make_ramp(['#1C203C', '#444A62', '#787C88', '#ACA8A2', '#DAD0BE', '#FFF8E6']),
    # Dall sheep, swan, eagle's head: blue violet (0-1), lilac (2-3), pearl (4-5), warm white (6-8), white (9-10)
    'nt_fleece': pk.make_ramp(['#50609A', '#8E9CC8', '#C6CCDE', '#F0E8DC', '#FFF8E6', '#FFFFFA']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nt_skin': pk.make_ramp(['#341A30', '#6C3C36', '#A66A48', '#D69A6C', '#F4C69C', '#FFEAD4']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'nt_hair': pk.make_ramp(['#0A0A22', '#241A30', '#4C303A', '#805644', '#B88860', '#EAC496']),
    # grey hair: slate (0-2), grey (3-5), silver (6-8), white (9-10)
    'nt_grey_hair': pk.make_ramp(['#3A405E', '#666E88', '#969EB0', '#C4C8D2', '#E6E8E8', '#FFFEF6']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'nt_blue_cloth': pk.make_ramp(['#121A4C', '#244480', '#4476B4', '#7CA8D8', '#BCD6EC', '#F8F8F0']),
    # yellow cloth and rubber: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nt_yellow_cloth': pk.make_ramp(['#4C2C50', '#9C5E3C', '#E0A034', '#FED04E', '#FFEA98', '#FFFCE0']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'nt_violet_cloth': pk.make_ramp(['#221856', '#4C3286', '#8058B4', '#B492D8', '#E2CAEE', '#FFF6FA']),
    # trodden earth and gravel in firelight: night indigo (0-1), plum (2-3), mauve brown (4), russet (5-6), amber (7-8), honey (9-10)
    'nt_watch_ground': pk.make_ramp(['#131640', '#33284F', '#63404F', '#9C6046', '#DA9A54', '#FFD690']),
    # the child's jacket, raspberry: plum (0-1), wine pink (2-3), raspberry (4-5), pink (6-7), pale (8-10)
    'nt_watch_pink': pk.make_ramp(['#3A1248', '#8A2470', '#D8489A', '#F484B8', '#FFC0D0', '#FFEAEA']),
    # stones of the ring: indigo (0-1), slate violet (2-3), mauve grey (4-5), rose tan (6-7), firelit (8-10)
    'nt_watch_stone': pk.make_ramp(['#17183C', '#3C3A60', '#706480', '#B08478', '#F0B478', '#FFE2AC']),
})
FINE = ('nt_night', 'nt_aurora', 'nt_aurora_edge')          # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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


# ---- the people: hand-drawn, all facing right; those on the right of the fire are turned over, so the fire lights the front of everyone

# letters: h n H hat, its shade and its firelit front; b B its band; p pompom; a hair; g G beard; z s S skin from shade to firelit; e eye, i the softer eye of a raised face; m mouth; c f C jacket, its shade and its firelit front;
# t q T trousers; u U boots; w W mug; k K v chair cloth, its lit edge and its underside; l chair legs
HEADS = {
    'woman': {
        'level': ['..hhH..', '.nhhhH.', '.nbbbB.', '.aaseS.', 'aaassSS', 'aa.zmS.'],
        'up': ['.hhhH..', 'nhhBsS.', 'nbbsiS.', 'aaassSS', 'aazsmS.', 'aazzs..'],
        'sip': ['..hhH..', '.nhhhH.', '.nbbbB.', '.aaseS.', 'aaassS.', 'aa.zs..'],
    },
    'man': {
        'level': ['..hhH..', '.nhhHH.', '.nbbBB.', '.aaseS.', '.zassSS', '..zsmS.'],
        'up': ['.hhhH..', 'nhhBsS.', 'nbbsiS.', '.aassSS', '.azsmS.', '..zzs..'],
    },
    'child': {
        'level': ['..pp...', '.nhhH..', '.hhhHH.', '.bbbBB.', '.aaseS.', '..zssSS', '..zsmS.'],
        'up': ['.pp....', 'nhhH...', 'nhhBsS.', '.bbsiS.', '.aassSS', '..zsmS.', '..zzs..'],
    },
    'elder': {
        'level': ['..hhH..', '.nhhHH.', '.nbbBB.', '.gaseS.', '.gagsSS', '..ggmG.', '...gG..'],
        'up': ['.hhhH..', 'nhhBsS.', 'nbbsiS.', '.gassSS', '.gggmG.', '..ggGG.', '..ggG..'],
        'sip': ['..hhH..', '.nhhHH.', '.nbbBB.', '.gaseS.', '.gagsS.', '..ggg..', '...gG..'],
    },
}
SEAT = ['.kkqttttTTT...', '.kkqqtttttTT..', '..vvvvvvvqtT..', '..l....l.qtT..', '.l......lqtT..', '.l.......uuUU.']
KID = ['.kkqttttTT...', '..vvvvvqtT...', '..l...lqtT...', '.l.....uUU...']
# the rows of each body, with its chair; a body may reach above the neck (a raised arm, a mug at the lips)
# An arm is as long in every pose, from the shoulder over the elbow to the hand: about 6.1 px on the child, 7.4 on the two with mugs, 6.4 to 7.1 on the man.
BODIES = {
    'woman': {
        'hold': ['K..ffccC......', 'Kk.fcccC..ww..', 'kkffcccc..wW..', '.kffcfcccCsW..', '.kkfccfffCs...'] + SEAT,
        'sip': ['........ww....', '.......swW....', 'K..ffccCsC....', 'Kk.fcccfCC....', 'kkffcfccCC....', '.kffccfffC....', '.kkffcccC.....'] + SEAT,
    },
    'elder': {
        'hold': ['K..ffccC......', 'Kk.fccccC.ww..', 'kkffccccC.wW..', '.kffcfcccCsW..', '.kkffcfffCs...'] + SEAT,
        'sip': ['........ww....', '.......swW....', 'K..ffccCsC....', 'Kk.fcccfCC....', 'kkffcfccCC....', '.kffccfffC....', '.kkffccccC....'] + SEAT,
    },
    'child': {
        'point': ['..........s..', '.........sS..', '.........cC..', 'K..ffcC.cC...', 'Kk.fccccC....', '.kffcccC.....', '.kkffccC.....'] + KID,
        'rest': ['K..ffcC......', 'Kk.fccC......', '.kffccccC....', '.kkffcffssS..'] + KID,
    },
    'man': {
        'stand': ['..ffccC...', '.ffcccCC..', '.ffccccC..', '.ffcccc.ww', '.fffcfcCsW', '.fffcfffsW', '.ffccccC..', '.fffcccC..', '.zzqttT...', '..qqttT...', '..qqttT...', '..qq.tT...', '..qq.tT...', '..qq.tT...', '..uu.uUU..'],
        'reach': ['....ffccC.....', '..ffccccCC....', '.ffcccccccC...', '.ffccccffccC..', 'fffccc..fcC...', 'ffqqtT...cC...', 'zzqqttT..fC...', 'wwqqttTT.sS...', 'wWqq.tTT..s...', '..uu..uUU.....'],
        'lay': ['....ffccC.....', '..ffccccCC....', '.ffccccccC.s..', '.ffcccc.fC.sS.', 'fffccc..fCcC..', 'ffqqtT..fcC...', 'zzqqttT.......', 'wwqqttT.......', 'wWqq.tT.......', '..qq.tT.......', '..uu.uUU......'],
    },
}
# where the neck joins: (the head's first column, rows from the foot up to the head's last line) for each body
NECK = {('woman', 'hold'): (1, 11), ('woman', 'sip'): (1, 11), ('elder', 'hold'): (1, 11), ('elder', 'sip'): (1, 11), ('child', 'point'): (1, 8), ('child', 'rest'): (1, 8),
        ('man', 'stand'): (0, 15), ('man', 'reach'): (5, 9), ('man', 'lay'): (5, 10)}
WHO = {
    'woman': dict(h=('nt_teal_paint', 5.0), n=('nt_teal_paint', 3.0), H=('nt_teal_paint', 6.4), b=('nt_teal_paint', 3.6), B=('nt_teal_paint', 4.6), a=('nt_hair', 0.8), z=('nt_skin', 2.8), s=('nt_skin', 3.8), S=('nt_skin', 5.2), e=('nt_hair', 0.0), i=('nt_skin', 0.7), m=('nt_skin', 2.6),
                  c=('nt_yellow_cloth', 4.8), f=('nt_yellow_cloth', 3.2), C=('nt_yellow_cloth', 6.4), t=('nt_blue_cloth', 2.8), q=('nt_blue_cloth', 1.6), T=('nt_blue_cloth', 4.2), k=('nt_blue_paint', 2.6), K=('nt_blue_paint', 4.0), v=('nt_blue_paint', 1.4)),
    'man': dict(h=('nt_wolf', 6.0), n=('nt_wolf', 3.8), H=('nt_wolf', 7.2), b=('nt_violet_cloth', 2.8), B=('nt_violet_cloth', 4.2), a=('nt_hair', 0.6), z=('nt_skin', 4.6), s=('nt_skin', 6.2), S=('nt_skin', 7.6), e=('nt_hair', 0.6), i=('nt_hair', 3.0), m=('nt_skin', 4.4),
                c=('nt_violet_cloth', 4.6), f=('nt_violet_cloth', 2.8), C=('nt_violet_cloth', 6.2), t=('nt_iron', 4.0), q=('nt_iron', 2.8), T=('nt_iron', 5.4)),
    'child': dict(h=('nt_blue_cloth', 5.4), n=('nt_blue_cloth', 3.6), H=('nt_blue_cloth', 6.8), b=('nt_blue_cloth', 3.6), B=('nt_blue_cloth', 4.8), p=('nt_fleece', 5.6), a=('nt_hair', 1.0), z=('nt_skin', 3.8), s=('nt_skin', 5.0), S=('nt_skin', 6.4), e=('nt_hair', 0.2), i=('nt_skin', 1.6), m=('nt_skin', 3.6),
                  c=('nt_watch_pink', 4.4), f=('nt_watch_pink', 2.8), C=('nt_watch_pink', 6.0), t=('nt_blue_cloth', 3.0), q=('nt_blue_cloth', 1.8), T=('nt_blue_cloth', 4.4), k=('nt_yellow_paint', 3.4), K=('nt_yellow_paint', 4.6), v=('nt_yellow_paint', 3.2)),
    'elder': dict(h=('nt_rust', 5.2), n=('nt_rust', 3.4), H=('nt_rust', 6.4), b=('nt_rust', 3.8), B=('nt_rust', 5.0), a=('nt_grey_hair', 3.0), g=('nt_grey_hair', 4.6), G=('nt_grey_hair', 6.6), z=('nt_skin', 5.8), s=('nt_skin', 7.2), S=('nt_skin', 8.4), e=('nt_hair', 1.2), i=('nt_hair', 3.6), m=('nt_skin', 5.0),
                  c=('nt_blue_cloth', 4.4), f=('nt_blue_cloth', 2.8), C=('nt_blue_cloth', 5.8), t=('nt_peat', 4.4), q=('nt_peat', 3.2), T=('nt_peat', 6.0), k=('nt_red_paint', 2.6), K=('nt_red_paint', 3.8), v=('nt_red_paint', 1.6)),
}
KIT = dict(u=('nt_iron', 1.4), U=('nt_bark', 4.8), w=('nt_white', 4.0), W=('nt_white', 6.8), l=('nt_iron', 6.2))


def person(T, who, body, head, x, foot, flip=False):
    """One person: a body with its chair, and a head over it. x: the body's left column on the panel."""
    ink = dict(WHO[who], **KIT)
    rows, face = BODIES[who][body], HEADS[who][head]
    wide = len(BODIES[who][body][-1])
    T.sprite(rows, x, foot, ink, flip=flip)
    col, up = NECK[who, body]
    T.sprite(face, x + wide - col - len(face[0]) if flip else x + col, foot - up + (len(face) > 6 and who == 'elder'), ink, flip=flip)


# ---- the fire

# letters: r o g y w, red through orange and gold to the cream heart. The lowest rows hardly change; only the tongues do
FLAMES = (
    ['.....o.....', '....oo.....', '....ooo....', '..o.ogo..o.', '..oooggo.o.', '.oogggooooo', '.oggyggoggo', '.ogyyygggo.', 'oggyywyygoo', 'oogywwwygo.', '.ogyywwygo.', '..rgyyygr..'],
    ['...o.......', '...oo......', '...ooo..o..', '..oogo..oo.', '..oggoo.oo.', '.ooggooogo.', '.oggyggogo.', 'oogyyyggoo.', 'oggyywyygoo', '.ogywwwygo.', '.ogyywwygo.', '..rgyyygr..'],
    ['...........', '......o....', '.o...oo....', '.oo..ogo...', '.ooo.oggo..', '.oggooggoo.', '..oggyygoo.', '.oogyyyggo.', 'oggyywyygo.', 'oogywwwygoo', '.ogyywwygo.', '..rgyyygr..'],
    ['...........', '....o......', '....oo...o.', '.o.ooo..oo.', '.oooggo.oo.', '..ooggoogo.', '.ooggygggo.', '.oggyyyggoo', 'oggyywyygoo', '.ogywwwygo.', '.ogyywwygo.', '..rgyyygr..'],
)
TALL = ['.....o.....', '....oo.....', '....oo.....', '....ogo..o.', '.o.oogo..o.', '.o.oggo.oo.', '.oooggooogo', '.ooggygoggo', '.oggyygggo.', 'oogyyyyggo.', 'oggyywyygoo', 'oogywwwygo.', '.ogyywwygo.', '..rgyyygr..']
HOT = dict(r=('nt_flame', 3.0), o=('nt_flame', 4.6), g=('nt_flame', 6.4), y=('nt_flame', 8.0), w=('nt_flame', 9.2))
# which shape burns, two poses each; None: the tall one, while the new stick catches
BURN = (0, 1, 2, 3, 0, 2, 1, 3, 2, None, None, 0, None, 3, 1, 2)
# how strong the light on the ground is, in half steps, on the same count
HEAT = (0.5, 0.5, 0, 0, 0.5, 0, 0, 0, 0, 1, 1, 1, 1, 0.5, 0, 0)
# the low ring of stones, seen a little from above: j .. s its steps 0 .. 9, every stone lit on the side toward the flames; the ends stand behind the fire's foot, the rest in front of it
RING = ['..noq...........qpn..', '.mnop...........ponm.', 'nnpqk...........kqpom', 'llmnkmop.....kpnlnnlk', '.kl.knpqqkpqrkqqpnmk.', '....klmnpkmopklonmlk.', '.....kkllkkllkkklkk..']


def fire(T, x, foot, p):
    """The fire at column x: embers, the flames with their steady heart, then the ring. The flames change every second pose."""
    for k in range(-6, 7):
        T.dot(x + k, foot + 1, 'nt_flame', (2.4, 4.6, 5.8, 3.6)[(k * k + 3) % 4] - 1.6 * (abs(k) > 4))
        T.dot(x + k, foot + 2, 'nt_bark', 1.4)
    shape = BURN[p // 2]
    T.sprite(TALL if shape is None else FLAMES[shape], x - 5, foot, HOT)
    T.sprite(RING, x - 10, foot + 4, inks('nt_watch_stone'))


# sparks: (first pose, column from the fire's middle, rows it starts above the foot, drift in columns a pose, poses it lives)
SPARKS = ((2, 2, 13, 0.3, 5), (17, -1, 14, -0.35, 7), (18, 3, 15, 0.45, 8), (19, 0, 14, 0.15, 8), (20, -4, 13, -0.2, 6), (22, 3, 14, 0.25, 7), (24, -2, 15, 0.3, 6), (28, -2, 12, -0.25, 5))


def sparks(T, x, foot, p, top):
    for k, (start, dx, up, drift, long) in enumerate(SPARKS):
        i = p - start
        if 0 <= i < long:
            y = foot - up - 2 * i
            if y >= top:
                T.dot(x + dx + drift * i + 0.8 * math.sin(1.3 * i + k), y, 'nt_flame', 8.4 - 4.4 * i / long)


def inks(ramp):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9."""
    return {ch: (ramp, i) for i, ch in enumerate('jklmnopqrs')}


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


# ---- the sky: rays that fan down from one point overhead

def corona(P, p):
    """Two pictures of levels, 0 to 1: the green of the curtain and its violet. The curtain hangs right overhead, so all its rays run out from one point above the panel. P['rays']: hand-laid (angle of the ray's left edge from straight down, right is more, in degrees; strength; rows from the point to its lower end). The rays touch, bright and dull by turns, so that they make one curtain: violet near the point and at both outer sides, green below, with a thin violet hem. The light is strong on one side, passes to the other and comes back, once a loop."""
    vx, vy = P['over']
    dx, dy = XX - vx, YY - vy
    ang, r = np.degrees(np.arctan2(dx, dy)), np.hypot(dx, dy)
    R = np.array(P['rays'], float)
    i = np.clip(np.searchsorted(R[:, 0], ang, side='right') - 1, 0, len(R) - 2)
    t = (ang - R[i, 0]) / (R[i + 1, 0] - R[i, 0])
    soft = ease((t - 0.45) / 0.55) * 0.6          # crisp on its left edge, running into the next one on its right
    much = R[i, 1] * (1 - soft) + R[i + 1, 1] * soft
    end = R[i, 2] * (1 - 0.5 * soft) + R[i + 1, 2] * 0.5 * soft
    much = np.where((ang < R[0, 0]) | (ang >= R[-1, 0]), 0, much)
    side = (ang - R[0, 0]) / (R[-1, 0] - R[0, 0])          # 0 on the left, 1 on the right
    wave = 0.5 + 0.5 * np.cos(2 * math.pi * (p / BEATS + 0.14 - 0.5 * (1 - side)))
    much = much * (0.82 * P['still'] + (0.66 + 0.34 * wave) * (1 - P['still']))
    u = r / end
    outer = np.clip(np.abs(side - P['heart']) * 2.4 - 0.45, 0, 0.75)
    g = np.interp(u, [0.2, 0.42, 0.62, 0.84, 0.95, 1.02], [0, 0.34, 0.80, 1, 0.62, 0]) * (1 - 0.55 * outer)
    e = np.interp(u, [0.1, 0.3, 0.52, 0.75, 0.9, 1.0, 1.12], [0.95, 1.0, 0.66, 0.2, 0.15, 0.7, 0]) + 0.5 * outer * np.interp(u, [0.3, 0.7, 1.08], [0.4, 1, 0])
    return much * g * P['dim'], np.clip(much * e, 0, 1) * P['dim']


def heavens(P, green, violet):
    """The sky as a picture: indigo night, paler over the far shore, with the aurora laid over it in twentieths."""
    s = np.interp(YY, *zip(*P['sky']))
    im = colours('nt_night', whole(s, 4))
    for x, y, step in P['stars']:
        if green[y, x] + violet[y, x] < 0.35:
            im[y, x] = colours('nt_night', np.array(step))
    for level, name, low, far in ((violet, 'nt_aurora_edge', 2.8, 5.0), (green, 'nt_aurora', 2.6, 6.4)):
        a = whole(np.clip(level, 0, 1), 20)[..., None]
        im = im * (1 - a ** 0.7) + colours(name, low + far * a[..., 0]) * a ** 0.7
    return im


def lake(im, P, green, violet):
    """The dark lake: the curtain turned over in it as soft upright columns of light, on the water's own ramps, in level bands: every second row fainter, slipped a little and broken here and there."""
    top, end = P['shore'], P['bank'] + 4
    sky_g, sky_e = green[16:30].max(0) ** 1.5, violet[2:20].mean(0)
    for y in range(top, end):
        q = y - top
        slip = (0, 0, 1, 1, 0, -1, -1)[q % 7]
        much = (1.0, 0.8)[q % 2] * np.interp(q, [0, 4, 9, end - top], [0.35, 1, 0.9, 0.5])
        gap = vn(XX[0] / 4.5, np.full(N, q * 1.3), 1.0, 4) > 0.74
        g, e = (whole(np.clip(np.where(gap, 0.4, 1) * much * np.roll(v, slip), 0, 1), 12) for v in (0.85 * sky_g, 1.0 * sky_e))
        row = colours('nt_aurora_water', whole(1.7 - 0.4 * q / (end - top) + 6.0 * g, 4))
        tint = colours('nt_aurora_edge', 1.6 + 5.0 * e)
        a = whole(np.clip(1.6 * e - 1.1 * g, 0, 0.6), 10)[:, None]
        im[y] = row * (1 - a) + tint * a
    return im


# ---- the land

def far_shore(T, P):
    """Black spruce along the far shore: hand-laid narrow crowns of unlike height, each widening steadily from a 1 px tip, over a low dark bank; then their dark in the first rows of water."""
    top = np.full(N, float(P['shore'] - 2))
    for x, tall, half in P['spruces']:
        for c in range(N):
            d = abs(c - x)
            if d <= half:
                top[c] = min(top[c], P['shore'] - 2 - tall + math.ceil(d * tall / (half + 0.6)))
    T.put((YY >= top) & (YY < P['shore']), 'nt_spruce', np.where((YY < top + 1) & (YY < P['shore'] - 3), 1.6, 0.4))
    T.put((YY >= P['shore']) & (YY < P['shore'] + np.ceil((P['shore'] - top) * 0.35)), 'nt_aurora_water', 0.5)


def pool(P, p):
    """The steps the fire adds to the ground: a soft pool round it, flat as the ground is."""
    x, y = P['fire']
    d = np.hypot((XX - x) / 31.0, (YY - y) / 11.5) + 0.16 * (vn(XX, YY * 2.0, 3.0, 8) - 0.5)
    return (5.4 + HEAT[p // 2]) * np.exp(-(1.15 * d) ** 2)


def ground(T, P, p):
    """The near shore: trodden earth and fine gravel, night violet at the edges, honey round the fire. Everybody's shade falls away from the fire."""
    edge = P['bank'] + 1.5 * (vn(XX, 0 * XX, 5.0, 3) - 0.5) * 2
    s = 1.2 + pool(P, p) + 0.5 * (vn(XX, YY * 2.2, 2.2, 6) > 0.66) - 0.5 * (vn(XX, YY * 2.2, 2.6, 12) > 0.72)
    for x, y, half, deep in P['shade']:
        s = s - deep * (np.hypot((XX - x) / half, (YY - y) / 1.7) < 1)
    T.put(YY >= edge, 'nt_watch_ground', whole(s, 2))
    T.put((YY >= edge) & (YY < edge + 1), 'nt_watch_ground', whole(0.6 + 0.35 * pool(P, p), 2))


# ---- the story, pose by pose: (first pose, body, head)

STORY = {
    'woman': ((0, 'hold', 'up'), (6, 'hold', 'level'), (10, 'sip', 'sip'), (17, 'hold', 'level'), (29, 'hold', 'up')),
    'man': ((0, 'stand', 'up'), (5, 'stand', 'level'), (10, 'reach', 'level'), (13, 'lay', 'level'), (17, 'stand', 'level'), (28, 'stand', 'up')),
    'child': ((0, 'point', 'up'), (5, 'rest', 'up'), (8, 'rest', 'level'), (25, 'rest', 'up'), (27, 'point', 'up')),
    'elder': ((0, 'hold', 'up'), (8, 'hold', 'level'), (19, 'sip', 'sip'), (24, 'hold', 'level'), (30, 'hold', 'up')),
}


def doing(who, p):
    return [s[1:] for s in STORY[who] if s[0] <= p][-1]


def steam(im, x, y, p, seed):
    """A curl of steam over a mug, 5 rows tall: soft, two columns wide, swaying a little, gone at the top."""
    for j in range(6):
        at = x + 0.9 * math.sin(0.9 * j - 2 * math.pi * p / 16 + seed) + 0.15 * j
        much = (0.50, 0.55, 0.44, 0.32, 0.20, 0.10)[j] * (0.85 + 0.15 * math.sin(2 * math.pi * (p / 16 - j / 6) + seed))
        for c in range(math.floor(at), math.floor(at) + 3):
            a = round(much * max(0.0, 1 - abs(c - at - 0.5) / 1.4) * 10) / 10
            if 0 <= c < N and a > 0:
                im[y - j, c] = im[y - j, c] * (1 - a) + colours('nt_mist', np.array(6.0 - 0.3 * j)) * a


def rimmed(im, T, foot):
    """The aurora's own light: the topmost pixels of hats and shoulders take a little green, skin less of it."""
    on = T.step >= 0
    up = on & ~np.vstack([np.zeros((1, N), bool), on[:-1]]) & (YY < foot - 8)
    much = np.where(T.name == T.index('nt_skin'), 0.10, 0.26)[..., None]
    im[up] = (im * (1 - much) + np.array(rgb('#4CE09A'), float) * much)[up]


def people(im, P, p):
    """Everyone round the fire, the far ones first, then the fire, then those nearest to us."""
    x, foot = P['fire']
    for who in ('man', 'fire', 'child', 'woman', 'elder'):
        T = Tones()
        if who == 'fire':
            pile(T, P)
            fire(T, x, foot, p)
            stick(T, P, p)
            T.lay(im)
            continue
        col, row, flip = P[who]
        body, head = doing(who, p)
        person(T, who, body, head, col, row, flip)
        T.lay(im)
        rimmed(im, T, row)
        if (who, body) in MUG:
            c, up = MUG[who, body]
            steam(im, col + (13 - c - 1 if flip else c), row - up, p, len(who))

# where the steam starts over each mug: (column, rows above the foot)
MUG = {('woman', 'hold'): (10, 10), ('elder', 'hold'): (10, 10), ('man', 'stand'): (8, 12)}


def pile(T, P):
    """A few sticks of split wood at the man's feet."""
    x, y = P['pile']
    T.sprite(['.nnnq.', 'mmmmmq', 'kkkkkk'], x, y, inks('nt_bark'))


def stick(T, P, p):
    """The stick that goes on the fire: in the hand, held into the flames, then lying in them until it has burnt."""
    col, row, _ = P['man']
    x, foot = P['fire']
    if 12 <= p < 13:
        T.sprite(['mnnoq'], col + 8, row - 1, inks('nt_bark'))
    elif 13 <= p < 17:
        for i in range(6):
            T.dot(col + 12 + i, row - 8 + i // 2, 'nt_bark', 2.4 if i > 3 else 5.4)
    elif 17 <= p < 24:
        for i in range(6):
            T.dot(x - 7 + i, foot - 6 + (i * 5 + 3) // 7, *(('nt_bark', 2.4) if p < 20 else ('nt_flame', 3.0 + (p - 20))))


# ---- the picture

PLAN = {
    True: dict(
        over=(43, -13), dim=1.0, still=0.0,
        heart=0.52,
        rays=((-68, 0.20, 45), (-63, 0.50, 50), (-57, 0.36, 50), (-52, 0.72, 52), (-47, 0.50, 51), (-42, 0.62, 49), (-38, 0.90, 48), (-33, 0.60, 45), (-29, 0.52, 43), (-24, 1.0, 43), (-19, 0.70, 42), (-15, 0.60, 40), (-11, 0.95, 40), (-5, 0.66, 40), (-1, 0.80, 39), (4, 1.0, 40), (10, 0.62, 39), (15, 0.74, 37), (20, 0.95, 37), (27, 0.58, 37), (32, 0.44, 35), (38, 0.66, 36), (45, 0.36, 35), (52, 0.22, 33), (59, 0, 31)),
        sky=[(0, 1.4), (14, 2.0), (24, 3.2), (32, 4.6)],
        stars=((3, 4, 8.5), (12, 9, 7), (7, 19, 8), (21, 3, 7.5), (17, 24, 7), (61, 25, 8), (29, 27, 6.5), (45, 28, 7.5)),
        spruces=((-1, 5, 3), (3, 7, 2), (7, 4, 2), (11, 5, 2), (14, 2, 2), (19, 3, 2), (23, 1, 3), (28, 2, 2), (31, 4, 2), (35, 2, 2), (40, 1, 3), (45, 3, 2), (48, 2, 2), (52, 5, 2), (56, 3, 2), (59, 7, 2), (63, 5, 2)),
        shore=33, bank=50, squeeze=1.9,
        fire=(31, 57), pile=(17, 61), man=(13, 57, False), woman=(1, 61, False), child=(38, 59, True), elder=(50, 61, True), top=22,
        shade=((5, 61.5, 8, 1.4), (15, 57.5, 5, 1.2), (46, 59.5, 6, 1.2), (58, 61.5, 8, 1.4)),
    ),
}
PLAN[False] = dict(
    PLAN[True], over=(58, -15), top=29, heart=0.90,
    rays=((-112, 0, 56), (-98, 0.16, 58), (-88, 0.34, 60), (-82, 0.24, 62), (-73, 0.52, 66), (-68, 0.40, 66), (-63, 0.72, 69), (-59, 0.55, 68), (-55, 0.90, 66), (-50, 0.60, 62), (-46, 0.75, 60), (-41, 0.95, 58), (-36, 0.60, 55), (-31, 0.75, 52), (-26, 0.95, 50), (-21, 0.62, 48), (-17, 0.85, 47), (-13, 0.60, 45), (-9, 1.0, 45), (-4, 0.70, 44), (-1, 0.62, 43), (3, 1.0, 44), (8, 0.66, 43), (12, 0.85, 42), (18, 0.6, 41), (24, 0.4, 40)),
    stars=((3, 4, 8.5), (11, 13, 7), (14, 2, 7.5), (30, 1, 7)),
)
PLAN[False]['dim'] = np.clip(np.maximum(np.maximum((16 - XX) / 18, (XX - 45) / 6), (YY - 23) / 9), 0.0, 1.0) * 0.78 + 0.22
# how still each place holds: wholly still round the digits, easing into the moving light at the sides and over the far shore
PLAN[False]['still'] = 1 - np.clip(np.maximum(np.maximum((10 - XX) / 6, (XX - 54) / 5), (YY - 27) / 4), 0, 1)


def frame_at(p, art):
    """One pose as a picture."""
    P = PLAN[art]
    green, violet = corona(P, p)
    im = heavens(P, green, violet)
    im = lake(im, P, green, violet)
    T = Tones()
    far_shore(T, P)
    ground(T, P, p)
    T.lay(im)
    people(im, P, p)
    S = Tones()
    sparks(S, *P['fire'], p, P['top'])
    S.lay(im)
    return im


# The 240 colours the picture was first fitted to, twelve digits each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([[int(c[i:i + 4], 16) for i in (0, 4, 8)] for c in re.findall('.{12}', '08BF127535090C8022804A800C8024803F800E80318057800EA32A5154800F8038805A8010803280458010804580618010804C80648010A023A04F8511805280688011950F0526B8128059806B80128060806E8012E23E066068148037675F74148068807080169E443166D816DA2A82537C17807080718019171CE840E319DA2C0C5FAD19F15CE073891B7A42525F121C0436DD5C2C1C297F2674291C752CE859B91D2275BB7E621E0625D05C621EF21A0355F61F80848086801F81395863A320CB4E5465E820DF6BA97773210C4EC87161211A8F72775E2216442B654B226F30EF620323801F804880240759B669E625804880468025FB65636C6526003B9267C62680A0807A80281822F3670628C18F2E8370295648066CF929BA5719796629D0721F703E29EE5D4170F42A433F476EB42ACE299472E62AF452916EEA2B7B24974C892C2D330D6C412C74353558672C82686C72F62D8D4660788D2ECF747474ED2F892F2A7C67304C802C75D63080A080948032C753877F5733026169781A336A3D3171C03384287E4F6D33AB4BF972EE34355D199A8935318DF17996370D77A97AF137262D5F797E378D6CC97A7A383545F980EC38AF586B77FE393A83E47CAA399143CB754739B2329382A23AE545EC69F63BC290A27EC33C073B3E781A3C586AC0A7443C80B08082803CF858C7834F3D149B6A7E473D52654A7C973DC34FC479123EFE343D88CF3F63264735913F682EB64FCE4001AFB09B8040808880A48040FF7B9D805A4183470479C143253C61846A439A879382E4439C76B8B6B843E55D5E7E774465300F812B44819DC1835A45493EAA7A4D45E9727381E74638539B7C9A46504A0687ED473B94E2851948F934F4899C4968692982004A074A807CBC4A4BA65284364A715FA380194AFA83B393724B8034804F804D457B1085604D7E41AF81044E0F571781104EB89A9CB56351223AAC8D7152624E27830C52808280BD80528C8D60880E52A0622E864153AAA4F28A3354CB7FFA881C558B50AD70C7569845FF862457733A9A4F61579659BF81FB581FB18F898E5887718C88C659EC48CA8EE25C1935E6364C5C9F509A879C5D323CA993135D588E1D9A445DA7607387AA5E436ED99D2C603582398C8260808F80C6806097B3D38ED8624B70318C71637F40844F7D63A74A315E80656D540F8C416680218049806744453F9C8567E67B19B033680861B78C436899BE0A902D697095838E8E6980D380A6806E809C80CF806E875837902E6EFE6D728E3B6F8A8149929B7080B780C8807280488F4C7772805BC56AF472DA65CA7F5C772F5FAD944A77E39C92B36878514B229D2978807C8088807884C9B296467A8048803A807C2786A3B4B47C80A880D8807E06770C95837EC485779A2180176BB0951D807B50854A8280805880B4808780C880CF8089B6D6099C918C802A8046808D806680BD808E68586848558F3A755D7E5D8F807880518090B47FD59C9C9380B780A08094806F06571B9A1AA71CC8C59B27E1DDA3569C58606C466C9C80BF34E261A052789E58F8A280A880B880A280D180CF80A44E96C45180A480C580AA80A78054803780AA97EA86ACE2AAE86D6E49FCAC80A880A280B08084807880B18036808580B28076805180B3808B806080B48E92A6D884B8805E803480B9807B80A080BB70F380B780BB807D804D80BCC9A4EDDAEDBE697FE038CEBE8082805A80BE80E180CB80BF80B0805D80C080CC80E280C380BC80B080C580C2805880CA80413A2EAECA808C805080CC80D080D880CC80FC80C280CD8078803880CF25AAFC7B39D080D9806F80D64D9A906CE5DA809A805480DC80BF809180DE80A5807880DF805780A280E18051802980E4E5B0BE8485E680D180A880E80AA0F547D0EC80BB809080F02CB8A041C0F4805E802680F4808480B880F680EF80E280F7806E802880F780CF80AA80FB63859C2CD5FF10D7A15F5EFF809E803080FF80AC803C80FF80CA805280FF80E1807A80FF80EA809780')])


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        pose = [hold(np.clip(frame_at(p, art), 0, 255).round()) for p in range(BEATS)]
        _CACHE[art] = np.stack([pose[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'watch')


if __name__ == '__main__':
    skies = {'night': [(0, pk.shade('nt_night', 1.4)), (25, pk.shade('nt_aurora', 2.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
