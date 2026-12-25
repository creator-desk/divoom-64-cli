"""ikaria-circle: one of the Greece series, held for 9 June 2029. On a village terrace on Ikaria after dark a round dance takes in one table after another, then the cook, then the waiter with his tray, until only a dog is left sitting and somebody holds out a hand. For a 64x64 LED panel.

The picture. A dark blue night over a terrace lit by bulbs on a wire: warm plaster, a stone floor that is brightest in the middle, two small blue tables with chairs. At the left, on a landing, a fiddler on a chair. At the right a kitchen door full of light, with steps. The round is an open one: six dancers at the back face us, one stands at each side, and its two ends turn in toward the middle, where a sand-coloured dog sits. Everybody wears the clothes of today, each in another colour.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Four people dance. The one at the left end holds out a hand; a bald man at the left table gets up and joins on, and then a grandmother. The one at the right end does the same; a woman in teal joins on, and then a girl, who leaves a place beside her and holds a hand up for it. The cook, who has been watching from the doorway in her apron, comes down the steps and takes that place. The waiter takes the grandmother's hand with one of his and keeps the tray up on the other. Ten dance. The dog looks left, right, left. The girl lets go, takes two steps and holds out a hand; the dog looks up and gives a paw.

How the loop closes. Nothing is cut and nothing fades: they go back the way they came, in overlapping walks on both sides. The waiter and the cook go back to work while the paw is still being shaken, then the grandmother, the girl, the bald man and the woman in teal sit down again, the four in the middle dance on, and somebody holds out a hand once more.

The step is the same for all: up on the toes with one foot put aside, and down again, half of the round a pose after the other half. Neighbours in the back row hold hands at shoulder height with the elbows low; at the two corners an arm hangs down to the hand of the one below. Each arm is a path of seven pixels from its own shoulder (the girl's six), checked by the build.

The face. The light text pair stands on the deep sky between the two house fronts, under the bulbs, which hang above the clock and do not blink. The heads begin at row 28; the fiddler and the kitchen door keep outside columns 10 to 54. The art version has the wire in two long curves across the terrace, higher houses with shutters, and hills.

Facts, each from a page that was read. Greek National Tourism Organisation, on the feasts of Ikaria: they fill the summer, the violin and the lute call locals and travellers to join hands in the island's dance. A Greek gastronomy guide, on the same feasts: the floor fills when the first bow sounds, the dancers hold each other tightly by the shoulders, the ring turns into a spiral that closes inward so that everybody fits, and helpers cook and wait on the guests. An online encyclopedia, on the Ikariotikos: violin, lute, bagpipe and lyra; it opens with a small kick of the left foot; every village has its own version. A music dealer's guide: a full-size violin is about 59 cm long.

Not found in a source: how wide such a round is; a waiter's tray (dealers' lists name 35 and 40 cm) and a tavern table (lists name 70 cm square and 75 cm high) come from search results, not from a page that was read.

Sizes. 7.5 px to the metre: grown-ups 13 px, the girl 11, the round 63 px or 8.4 m across, a table 5 px across and 5 high or 0.67 m, the violin 6 px or 0.80 m, a third over life size. The tray, 5 px, is nearly twice life size so that the glasses are seen, and the dog, 9 px or 1.2 m high as it sits, is larger than a real one, so that its ears, nose and tail can be told apart.

Where it departs from them. On Ikaria the dancers hold each other by the shoulders; here they hold hands, so that every arm can be seen. The step is simpler than the real one. It is no particular village, feast or tavern.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ikaria-circle'
FRAMES, SPEED = 48, 200
META = {"title": "The Circle Gets Bigger", "category": "creative",
        "description": "A village terrace on Ikaria after dark, bulbs on a wire and a violin playing. Four people dance. They hold out a hand to the next table, and to the one after that; then the cook comes down the kitchen steps in her apron, and then the waiter joins on, tray and all. Every chair is empty. Only the dog is left sitting, looking from one side to the other, until the smallest dancer steps out of the round and holds out a hand. "
                       "#greece #ikaria #dance #dog #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'gr_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'gr_aegeansky': pk.make_ramp(['#102660', '#1A4A96', '#2E78C6', '#62A8E2', '#A6D4F0', '#E8F6F6']),
    'gr_shallows': pk.make_ramp(['#0C3C44', '#14706A', '#34A488', '#80CEA4', '#CCEAC8', '#FAFEEC']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_peony': pk.make_ramp(['#5A1E48', '#A43C70', '#E0709C', '#F6A8C0', '#FCD8DE', '#FFFAF6']),
    'gr_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'gr_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'gr_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'gr_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'gr_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'gr_skinumber': pk.make_ramp(['#120C16', '#281A1E', '#483028', '#74523A', '#AC825E', '#E6C8A2']),
    'gr_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'gr_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'gr_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'gr_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'gr_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'gr_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'gr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'gr_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'gr_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'gr_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'gr_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'gr_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'gr_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'gr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'gr_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'gr_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'gr_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'gr_citylight': pk.make_ramp(['#141C3A', '#283254', '#4C4A66', '#A8785C', '#EDB868', '#FFEEB8']),
    'gr_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'gr_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'gr_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
    'gr_glasswarm': pk.make_ramp(['#2A2046', '#6A4450', '#B87A4C', '#ECB45C', '#FCDC98', '#FFF8E0']),
})
# drawn in quarter steps
FINE = ('gr_limewall', 'gr_aegeansky',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def skin(ramp, a, hair, h):
    return {'s': (ramp, a), 'z': (ramp, a + .5), 'n': (ramp, a - .6), 'e': ('gr_hair', .6), 'h': (hair, h), 'H': (hair, h + .8)}


#      heads of six rows, the middle column over the middle of the trunk: from the front, from the side (looking right)
FRONT = {'short': ['.hHh.', 'hhhhh', 'hsssh', 'seses', 'sssss', '.sss.'],
         'parting': ['..hHh', '.hhhh', 'hsssh', 'seses', 'sssss', '.sss.'],
         'tail': ['.hHh..', 'hhhhh.', 'hssshh', 'sesesh', 'sssssh', '.sss.h'],
         'curls': ['.hHhHh.', 'hhhhhhh', 'hhsssHh', 'hsesesh', '.sssss.', '..sss..'],
         'beard': ['.hHh.', 'hhhhh', 'hsssh', 'seses', 'sbbbs', '.bbb.'],
         'bald': ['.sss.', 'sszss', 'hsssh', 'heseh', 'sssss', '.sss.'],
         'bun': ['.hHh.', 'hhhhh', 'hsssh', 'seses', 'sssss', '.sss.']}
SIDE = {'tail': ['.hHh.', 'hhhhh', 'hhsss', 'hsses', 'hssss', 'hssss'],
        'bun': ['.hHh.', 'hhhhh', 'hhsss', 'hsses', 'sssss', '.ssss'],
        'bald': ['.sss.', 'sszss', 'hhsss', 'hsses', 'sssss', '.ssss'],
        'plaits': ['.hHh.', '.hhhh', 'hhsss', 'hhses', 'hssss', 'hssss']}
NOSE = 4                                                                  # the row of the nose pixel in a side head

#      arms as the pixels of one path from the shoulder to the hand, counted outward from the trunk's edge and down from the shoulder row; seven for grown-ups, six for the child
ARM = {'join': '1,0 1,1 1,2 2,2 3,2 3,1 3,0', 'offer': '1,0 1,1 2,1 3,1 3,0 4,0 5,0', 'walk': '1,0 1,1 1,2 2,2 3,2 3,1 3,0', 'tray': '1,0 1,1 2,1 3,1 4,1 5,1 5,0', 'table': '1,0 1,1 1,2 1,3 2,3 3,3 3,2',
       'hang': '1,0 1,1 2,1 2,2 2,3 2,4 1,4', 'hang wide': '1,0 1,1 2,1 2,2 2,3 3,3 3,4', 'cook hang': '0,0 1,0 1,1 1,2 1,3 1,4 1,5',
       'down': '1,0 2,0 2,1 2,2 1,2 1,3 1,4', 'far': '0,0 1,0 2,0 3,0 3,-1 4,-1 4,-2', 'cook far': '1,0 1,1 2,1 3,1 3,0 3,-1 3,-2', 'near': '0,2 0,3 1,3 2,3 2,4 3,4 4,4', 'over': '1,0 2,0 3,0 4,0 5,0 5,-1 5,-2',
       'child join': '1,0 1,1 2,1 3,1 3,0 3,-1', 'child high': '1,0 2,0 3,0 4,0 4,-1 4,-2', 'child hang wide': '1,0 2,0 2,1 2,2 3,2 3,3', 'child give': '1,0 1,1 2,1 3,1 4,1 5,1', 'child table': '1,0 1,1 1,2 2,2 3,2 3,1'}
ARM = {k: [tuple(map(int, q.split(','))) for q in v.split()] for k, v in ARM.items()}
for how, path in ARM.items():
    if len(path) != (6 if how.startswith('child') else 7) or any(abs(a - c) + abs(b - d) != 1 for (a, b), (c, d) in zip(path, path[1:])):
        raise ValueError(f'arm {how}: {len(path)} pixels, or not joined edge to edge')

LEGS = {'stand': ['q.Q', 'q.Q', 'k.K'], 'kick': ['q.Q', 'q.Q', 'k..K'], 'kick left': ['.q.Q', '.q.Q', 'k..K'], 'pace': ['q.Q', 'k.Q', '..K'], 'pace2': ['q.Q', 'q.K', 'k..']}

WHO = {
    'waiter': dict(skin('gr_skincoffee', 5.4, 'gr_hair', .8), hair='parting', c=('gr_cloth_white', 6.0), S=('gr_cloth_white', 4.6), q=('gr_denim', 1.6), k=('gr_hair', 1.0)),
    'gran': dict(skin('gr_skinlight', 5.4, 'gr_hair', 9.4), hair='bun', c=('gr_cloth_plum', 4.8), S=('gr_cloth_plum', 3.8), q=('gr_skinlight', 4.4), k=('gr_hair', 2.6), skirt=2, sleeve=6),
    'bald': dict(skin('gr_skinwheat', 5.6, 'gr_hair', 8.4), hair='bald', c=('gr_youngleaf', 4.8), S=('gr_youngleaf', 3.8), q=('gr_denim', 3.4), k=('gr_hair', 2.0), sleeve=6),
    'pink': dict(skin('gr_skinchestnut', 5.4, 'gr_hair', .8), hair='tail', turn=1, c=('gr_peony', 4.0), S=('gr_peony', 3.2), q=('gr_skinchestnut', 5.0), k=('gr_hair', 2.0), skirt=1),
    'beard': dict(skin('gr_skinolive', 5.4, 'gr_hair', 2.4), hair='beard', b=('gr_hair', 4.4), c=('gr_boatblue', 5.0), S=('gr_boatblue', 4.0), q=('gr_wool', 2.6), k=('gr_hair', 2.0)),
    'red': dict(skin('gr_skinlight', 5.4, 'gr_ginger', 3.8), hair='curls', c=('gr_paint_green', 5.6), S=('gr_paint_green', 4.4), q=('gr_skinlight', 4.6), k=('gr_hair', 2.6), skirt=2, sleeve=3),
    'coral': dict(skin('gr_skinumber', 5.8, 'gr_hair', .6), hair='short', c=('gr_tangerine', 4.8), S=('gr_tangerine', 3.8), q=('gr_denim', 3.0), k=('gr_hair', 1.0)),
    'teal': dict(skin('gr_skinwheat', 5.8, 'gr_hair', 3.4), hair='tail', c=('gr_cloth_teal', 5.6), S=('gr_cloth_teal', 4.4), q=('gr_denim', 3.6), k=('gr_hair', 2.0), sleeve=6),
    'cook': dict(skin('gr_skinolive', 5.0, 'gr_steel', 6.6), hair='bun', c=('gr_cloth_rust', 4.0), S=('gr_cloth_rust', 3.6), w=('gr_cloth_white', 7.4), q=('gr_denim', 2.6), k=('gr_hair', 2.0), stout=1, sleeve=6),
    'child': dict(skin('gr_skinchestnut', 5.6, 'gr_hair', .8), hair='plaits', c=('gr_cloth_yellow', 6.0), S=('gr_cloth_yellow', 5.0), q=('gr_skinchestnut', 5.0), k=('gr_coral', 4.6), skirt=1, small=1),
}


def head(T, L, x, s, view):
    """The head whose chin row is just above shoulder row s."""
    rows = (FRONT if view == 'front' else SIDE)[L['hair']]
    n, d = len(rows), {'front': 0, 'right': 1, 'left': -1}[view]
    T.sprite(rows, x - 2 - ('turn' in L or L['hair'] == 'curls'), s - 1, L, flip=d < 0 or 'turn' in L)
    if d:
        T.dot(x + 3 * d, s - n + NOSE, *L['s'])
    if L['hair'] == 'tail' and d:
        for b in (-3, -2, -1):
            T.dot(x - 3 * d, s + b, *L['h'])
    if L['hair'] == 'bun':
        for a, b in ((-1, -1), (0, -1), (1, -1)) if not d else ((-2 * d, -1), (-3 * d, -1), (-3 * d, 0), (-2 * d, 0)):
            T.dot(x + a, s - n + b, *L['h' if b else 'H'])


def arms(T, L, x, s, left, right):
    """Both arms as we see them; gives the rows and columns of the hands."""
    out = []
    for how, d in ((left, -1), (right, 1)):
        d = -d if how == 'near' else d                                   # a side dancer's near arm goes the same way as the far one
        path = ARM['child ' + how if L.get('small') and 'child ' + how in ARM else how] if how else ()
        for i, (a, b) in enumerate(path):
            T.dot(x + d * (1 + L.get('stout', 0) + a), s + b, *L['z' if i == len(path) - 1 else 'S' if i < L.get('sleeve', 2) else 's'])
        out.append((x + d * (1 + L.get('stout', 0) + a), s + b) if how else None)
    return out


def person(T, who, x, foot, view='front', legs='stand', left='join', right='join', up=0):
    """One person of 13 rows (the child 11): middle column x, soles on row foot, up: raised by a row on the toes."""
    L = WHO[who]
    small, stout = L.get('small', 0), L.get('stout', 0)
    under = LEGS[legs][small or stout:]                                   # the child and the cook have short legs, of two rows
    for j, row in enumerate(under):
        for i, ch in enumerate(row):
            if ch != '.':
                r, s = L[ch.lower()]
                T.dot(x - 1 - (legs == 'kick left') + i, foot + 1 - len(under) + j, r, s - ch.isupper() * .8)
    tall = 4 - small + stout
    s = foot + 1 - len(under) - tall - up
    for j in range(tall + up):
        w = 1 + stout + ('skirt' in L and j >= tall - L['skirt'] + up)
        T.put((YY == s + j) & (np.abs(XX - x) <= w), *L['w' if stout and j else 'c'])
        if stout and not j:
            T.put((YY == s) & (np.abs(XX - x) <= 1), *L['w'])
    T.dot(x, s, *L['n'])
    head(T, L, x + ('cook far' == left) - ('far' == right), s, view)
    return arms(T, L, x, s, left, right)


def seated(T, who, x, foot, d, how='table'):
    """The same person on a chair, turned to the table (d: 1 right, -1 left)."""
    L = WHO[who]
    small = L.get('small', 0)
    s = foot - 7 + small
    T.put((YY >= s) & (YY <= foot - 4) & (np.abs(XX - x) <= 1), *L['c'])
    for i in range(0, 3):
        T.dot(x + i * d, foot - 3, *(L['c'] if 'skirt' in L else L['q']))
    for j in (1, 2):
        T.dot(x + 2 * d, foot - j, *L['q'])
    T.dot(x + 2 * d, foot, *L['k'])
    T.dot(x + 3 * d, foot, *L['k'])
    head(T, L, x, s, 'right' if d > 0 else 'left')
    arms(T, L, x, s, *((None, how) if d > 0 else (how, None)))


# ---- the story, pose by pose (32 poses): (middle column, row of the soles, view, left arm, right arm), or 'sits'
N0 = 'stand'
WAY = {
    'pink': {0: (18, 42, 'front', 'hang wide', 'join'), 1: (18, 42, 'front', 'offer', 'join'), 5: (18, 42, 'front', 'join', 'join'), 27: (18, 42, 'front', 'hang wide', 'join')},
    'beard': {0: (27, 41, 'front', 'join', 'join')},
    'red': {0: (36, 41, 'front', 'join', 'join')},
    'coral': {0: (45, 42, 'front', 'join', 'hang'), 3: (45, 42, 'front', 'join', 'offer'), 7: (45, 42, 'front', 'join', 'join'), 28: (45, 42, 'front', 'join', 'hang')},
    'bald': {0: 'sits', 1: (12, 60, 'left', 'walk', 'hang'), 2: (12, 55, 'left', 'walk', 'hang'), 3: (11, 50, 'left', 'walk', 'hang'), 4: (9, 46, 'front', 'walk', 'hang'), 5: (9, 43, 'front', 'down', 'join'),
             27: (10, 47, 'front', 'walk', 'hang'), 28: (11, 52, 'front', 'walk', 'hang'), 29: (12, 57, 'front', 'walk', 'hang'), 30: 'sits'},
    'gran': {0: 'sits', 3: (2, 60, 'right', None, 'walk'), 4: (2, 55, 'right', None, 'walk'), 5: (2, 50, 'right', None, 'far'), 13: (2, 50, 'right', 'near', 'far'), 22: (2, 50, 'right', None, 'far'), 25: (2, 55, 'right', None, 'walk'), 26: (2, 60, 'right', None, 'walk'), 27: 'sits'},
    'teal': {0: 'sits', 3: (51, 60, 'left', 'walk', 'hang'), 4: (51, 55, 'left', 'walk', 'hang'), 5: (52, 50, 'left', 'walk', 'hang'), 6: (54, 46, 'front', 'walk', 'hang'), 7: (54, 43, 'front', 'join', 'hang'), 9: (54, 43, 'front', 'join', 'hang'), 12: (54, 43, 'front', 'join', 'down'), 20: (54, 43, 'front', 'join', 'hang'),
             28: (54, 47, 'front', 'walk', 'hang'), 29: (52, 52, 'front', 'walk', 'hang'), 30: (51, 57, 'front', 'walk', 'hang'), 31: 'sits'},
    'child': {0: 'sits', 6: (61, 59, 'left', 'join', None), 7: (59, 56, 'left', 'join', 'hang wide'), 8: (54, 55, 'left', 'join', 'hang wide'), 9: (49, 54, 'left', 'hang wide', 'high'),
              19: (47, 55, 'left', 'join', 'hang wide'), 20: (44, 56, 'left', 'give', 'hang wide'), 25: (48, 55, 'right', 'hang wide', 'join'), 26: (52, 55, 'right', 'hang wide', 'join'), 27: (57, 55, 'right', 'hang wide', 'join'), 28: (61, 57, 'left', 'join', None), 29: 'sits'},
    'cook': {0: (60, 30, 'front', 'cook hang', 'cook hang'), 9: (61, 34, 'front', 'cook hang', 'cook hang'), 10: (62, 38, 'front', 'cook hang', 'cook hang'), 11: (62, 43, 'front', 'cook hang', 'cook hang'), 12: (62, 47, 'front', 'cook hang', 'cook hang'), 13: (61, 50, 'left', 'cook far', 'near'),
             19: (61, 50, 'left', 'cook far', None), 20: (62, 47, 'front', 'cook hang', 'cook hang'), 21: (62, 43, 'front', 'cook hang', 'cook hang'), 22: (62, 38, 'front', 'cook hang', 'cook hang'), 23: (61, 34, 'front', 'cook hang', 'cook hang'), 24: (60, 30, 'front', 'cook hang', 'cook hang')},
    'waiter': {0: (20, 60, 'front', 'hang', 'tray'), 12: (18, 58, 'front', 'hang', 'tray'), 13: (16, 57, 'front', 'hang', 'tray'), 14: (14, 56, 'front', 'over', 'tray'), 22: (16, 57, 'front', 'hang', 'tray'), 23: (19, 59, 'front', 'hang', 'tray'), 24: (20, 60, 'front', 'hang', 'tray')},
}
PLACE = {'pink': (18, 42), 'beard': (27, 41), 'red': (36, 41), 'coral': (45, 42), 'bald': (9, 43), 'gran': (2, 50), 'teal': (54, 43), 'child': (49, 54), 'cook': (61, 50), 'waiter': (14, 56)}
ODD = {'pink', 'red', 'teal', 'cook', 'child'}
LEFTIES = {'beard', 'coral', 'teal'}
SEAT = {'gran': (2, 1), 'bald': (12, -1), 'teal': (51, 1), 'child': (61, -1)}
FOOT = 62


def dance(who, p):
    """The one small step everybody does: up on the toes and down again, half the round a pose after the other half."""
    return ((p + (who in ODD)) // 2) % 2


GLASS = {'g': ('gr_shallows', 7.6), 'G': ('gr_shallows', 5.6), 't': ('gr_steel', 7.4), 'T': ('gr_steel', 5.0)}


def people(T, p, seats):
    """Everybody on their feet (seats False), or everybody at a table (True)."""
    L = []
    for who, table in WAY.items():
        st = at_pose(table, p)
        L.append((FOOT if st == 'sits' else st[1], who, st))
    for f, who, st in sorted(L):
        if seats or st == 'sits':
            if seats and st == 'sits':
                seated(T, who, SEAT[who][0], FOOT, SEAT[who][1])
            continue
        x, foot, view, left, right = st
        there = (x, foot) == PLACE[who]
        up = dance(who, p) if there else 0
        h = person(T, who, x, foot, view, (('kick left' if who in LEFTIES else 'kick') if up else 'stand') if there or who == 'waiter' and x == 20 or who == 'cook' and foot == 30 else ('pace', 'pace2')[p % 2], left, right, up)
        if who == 'waiter':
            hx, hy = h[1]
            T.sprite(['g.g.g', 'G.G.G', 'ttttT'], hx - 2, hy - 1, GLASS)


CHAIR = {'w': ('gr_honeywood', 3.4), 'W': ('gr_honeywood', 4.4), 'd': ('gr_honeywood', 2.4)}


def furniture(T):
    for x, d in SEAT.values():
        T.sprite(['w...', 'w...', 'WWWW', 'd..d', 'd..d', 'd..d'], x - 1 if d > 0 else x - 2, FOOT, CHAIR, flip=d < 0)
    for x in (5, 54):
        T.sprite(['..g..', 'pp.pg', 'ttttt', '.T.T.', '.T.T.', '.T.T.', '.T.T.'], x, FOOT, {'t': ('gr_boatblue', 6.0), 'T': ('gr_boatblue', 2.8), 'p': ('gr_limewall', 7.6), 'g': ('gr_shallows', 7.0)})


DOG = {'d': ('gr_straw', 8.0), 'D': ('gr_dog', 4.4), 'm': ('gr_straw', 6.4), 'e': ('gr_hair', .4), 'c': ('gr_boatblue', 3.6), 'w': ('gr_straw', 9.2)}
DOGHEAD = {'right': ['.ddd..', 'DDded.', 'DDddde', '.ddmm.'], 'up': ['.dddd.', 'DDdede', 'DDddd.', '.dddd.']}
DOGBODY = ['..ccc.', '.mdww.', 'mdddw.', 'mdddw.', 'dddmw.']
LOOKS = {0: 'left', 3: 'right', 7: 'left', 10: 'right', 14: 'left', 17: 'right', 21: 'up', 25: 'right', 29: 'left'}
PAW = {0: 0, 22: 1, 25: 0}


def dog(T, p):
    x, foot = 32, 58
    look = at_pose(LOOKS, p)
    paw = at_pose(PAW, p)
    T.sprite(DOGBODY, x, foot, DOG)
    T.sprite(['m', 'm'] if p % 4 < 2 else ['m', '.'], x - 1, foot - (p % 4 >= 2), DOG)
    if paw:
        T.dot(x + 4, foot, *GROUND[:2])
        for a, b in ((5, 3), (6, 3), (6, 4)):
            T.dot(x + a, foot - b, *DOG['w'])
    T.sprite(DOGHEAD['up' if look == 'up' else 'right'], x + (0 if look != 'left' else -1), foot - 5, DOG, flip=look == 'left')


FIDDLE = {**skin('gr_skinolive', 5.4, 'gr_hair', 1.6), 'c': ('gr_shirtblue', 6.0), 'C': ('gr_shirtblue', 3.6), 'S': ('gr_shirtblue', 4.6), 'q': ('gr_wool', 2.4), 'k': ('gr_hair', 1.2), 'v': ('gr_cloth_rust', 4.0), 'V': ('gr_cloth_rust', 2.8), 'w': ('gr_honeywood', 3.4), 'W': ('gr_honeywood', 4.4), 'd': ('gr_honeywood', 2.4)}
FIDDLER = ['.hHh.......', 'hhhhh......', 'hhsss......', 'hsses......', 'ssssss.....', '.ssssvVv..v', '.ccCcvvvvvv', '.ccCCCCCz..', 'cccc.......', 'wccc.......', 'wqqqqq.....', 'WWWWqq.....', 'd..dqq.....', 'd..dkkk....']
#      his bow arm, seven pixels to the hand in a long sleeve, and the bow on one line in every stroke
STROKE = ['1,6 1,7 2,7 3,7 4,7 5,7 6,7', '1,6 1,7 1,8 2,8 3,8 4,8 5,8', '1,6 1,7 1,8 1,9 2,9 3,9 4,9', '1,6 1,7 1,8 2,8 3,8 4,8 5,8']


def fiddler(T, p, y):
    T.sprite(FIDDLER, 0, y, FIDDLE)
    top = y - len(FIDDLER) + 1
    path = [tuple(map(int, q.split(','))) for q in STROKE[p % 4].split()]
    hx, hy = path[-1]
    for i in range(1, 4):
        T.dot(hx + i, top + hy - i, 'gr_straw', 8.6)
    for a, b in path:
        T.dot(a, top + b, *FIDDLE['z' if (a, b) == path[-1] else 'S'])


SKY = ('gr_aegeansky', 0, .6, 1.4)
WALL = 'gr_wool'
GROUND = ('gr_driftsand', 4.2, 3.6, 1.6)


def front(T, on, top, light):
    """A plastered house front, brighter toward its foot, with a paler edge along the top."""
    T.put(on & (YY >= top) & (YY < 38), WALL, whole(np.interp(YY, (top, 30), light), 2))
    T.put(on & (YY == top), WALL, light[0] + 1.6)


def back(T, art):
    T.put(YY >= 0, SKY[0], whole(np.interp(YY, (0, 25, 34), SKY[1:]), 4))
    if art:
        # two dark hills beyond the terrace
        T.put(YY >= 21 + np.abs(XX - 41) * .3 + 1.2 * np.sin(XX * .7), 'gr_citylight', 1.4)
        T.put(YY >= 24 + np.abs(XX - 20) * .22 + np.sin(XX * .5), 'gr_citylight', .6)
        T.put(YY >= 26, 'gr_citylight', .6)
    # the taverna: lit fronts left and right, a low wall between them
    front(T, XX >= 0, 27, (4.0, 4.4))
    front(T, XX <= 10, 6 if art else 13, (2.6, 4.4))
    front(T, XX >= 53, 4 if art else 11, (2.6, 4.4))
    # the ground, lit from the bulbs
    d = np.hypot((XX - 32) / 36, (YY - 50) / 19)
    T.put(YY >= 38, GROUND[0], whole(np.interp(d, (0, .55, 1.15), GROUND[1:]), 2))
    # left: the landing where the fiddler sits; right: the kitchen door and the steps before it
    T.put((XX <= 10) & (YY >= 32) & (YY < 38), 'gr_greystone', 3.0)
    T.put((XX <= 10) & (YY == 32), 'gr_greystone', 5.6)
    T.put((XX >= 56) & (YY >= 15) & (YY <= 30), 'gr_boatblue', 3.6)
    T.put((XX >= 57) & (YY >= 16) & (YY <= 30), 'gr_glasswarm', 6.6)
    T.put((XX >= 56) & (YY >= 31) & (YY < 38), 'gr_greystone', np.where(YY % 2 == 1, 5.0, 4.0))
    if art:
        # upstairs, a shuttered window; at the foot of the picture nothing new
        T.put((XX >= 2) & (XX <= 6) & (YY >= 9) & (YY <= 14), 'gr_boatblue', np.where(XX == 4, 1.6, 3.0))
        T.put((XX >= 57) & (XX <= 61) & (YY >= 7) & (YY <= 11), 'gr_boatblue', np.where(XX == 59, 1.6, 3.0))


def wire(T, a, b, sag, first):
    """A wire from a to b that hangs down by sag, a warm bulb every five columns with a little glow below it."""
    glow = [], []
    for x in range(a[0], b[0] + 1):
        u = (x - a[0]) / (b[0] - a[0])
        y = round(a[1] + (b[1] - a[1]) * u + 4 * sag * u * (1 - u))
        T.dot(x, y, 'gr_hair', 2.6)
        if x % 5 == first:
            glow[0].append((x, y + 1))
    for x, y in glow[0]:
        T.dot(x, y, 'gr_lamp', 9.4)
        T.dot(x, y + 1, 'gr_lamp', 4.6)


def bulbs(T, art):
    if art:
        wire(T, (0, 2), (63, 1), 7, 2)
        wire(T, (10, 11), (53, 9), 7, 0)
    else:
        wire(T, (0, 0), (31, 0), 2.6, 2)
        wire(T, (31, 0), (63, 0), 2.6, 2)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    back(T, art)
    bulbs(T, art)
    fiddler(T, p, 31)
    dog(T, p)
    people(T, p, False)
    furniture(T)                                                          # nearer than anybody on their feet
    people(T, p, True)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the circle gets bigger')


if __name__ == '__main__':
    skies = {'the night sky': [(y, pk.shade('gr_aegeansky', s)) for y, s in ((0, 0), (24, 1.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
