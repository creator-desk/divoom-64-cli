"""midnight-chairlift: one of the Sweden series, for 25 June 2028. A sun deck high over a lake in the far north, sunglasses all along the row, a chairlift bringing up the next guest; the big clock on the wall has both hands straight up, and one of the row has come in pyjamas and a nightcap and sleeps on his feet. For a 64x64 LED panel.

The picture. Full sun. At the left a pale gold sun, low, its path broken on a long blue lake; lilac hills that open in a wide U; a birch-green slope that climbs to a flat deck of new wood. A rope runs up to a flat wheel on a tube, and two chairs hang from it, a small one far down and a large one close by. At the right the plain green wooden house of the lift with a white roof edge and one round clock: a dark stroke from the middle to the top, no numerals. In front of it four people in a row: a woman in teal with dark hair to the chin, coral earrings and sky-blue lenses who turns to whoever comes up, a red-haired man in coral with a small silver camera in both hands, his dark glasses up on his hair, a white-haired woman in yellow with the same lenses in a white frame, and a man of about twenty-five, chestnut hair and rosy cheeks, in soft yellow pyjamas with a light blue collar and a few light blue dots, a plain blue nightcap with a white brim whose tail hangs down beside his cheek, no glasses, his eyes shut. Everybody smiles.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Everything says noon: the light, the glasses. It is midnight: the big clock has both hands up, and one of the row is dressed for bed. The film opens with the sleeper at the right, upright, eyes shut, while the woman in teal leans toward the chair with a smile and the man in coral takes a picture of the sleeper. The chair arrives. The guest gets off, looks at the row, and walks out along the deck to the left, hands in the pockets. The empty chair, seat and bar folded up, goes round the wheel and sinks behind the crest. The woman in yellow looks up at the big clock, and so does the woman in teal; then she looks at her friends, puts her glasses up on her hair and looks at the sun: it is up. She turns back to the sleeper, who has not stirred: only the end of his nightcap swings, a breath in twelve frames. The next chair comes near, she leans toward it again, and the camera comes up.

How the loop closes. The next chair has grown larger all the while and is where the first one was. The rope moves one chair's distance in a loop, so nothing jumps; every guest wears the same plum jacket, which is the one thing not true to life. Whoever arrives also leaves, on foot, and in view.

The face. The sky behind the clock is one even deep blue and nothing moves above row 28. Sun, lift, house and people are whole below it. In the art version the horizon is fourteen rows higher, and the lake is long.

Facts, each from a page or leaflet that was read. Swedish Tourist Association: the station at the top of the chairlift in Abisko lies about 900 m above the sea, with views over Torneträsk, Lapporten and the Abisko valley; the sun does not set there from around 25 May to mid-July; the lift is an open two-seater; the ride takes 20 to 40 minutes. The station's own summer page: it has a sun deck, and from 12 June to 19 July the lift also runs in the evening, 20:00 to 01:30, so midnight on the lift is in the timetable (seen for one year, not yet for 2028). Swedish Meteorological and Hydrological Institute: the lake's mean level is 341 m, its length about 69 km; the deck is therefore some 560 m above it. A calendar of the sun for Abisko: on 25 June the sun stands 45.0 degrees high at 12:47, its highest. From that the lowest point follows by calculation, not from a page: about 1.8 degrees above a flat horizon, due north, 47 minutes after the clocks' midnight.

Not found in a source of that kind: the size of this lift's chairs. A dealer in old chairs gives 2.7 m for the whole frame of a double chair; ours has 19 to 20 px, the hanger shortened.

Sizes. About 10 px to the metre for the people: 17 px for everyone in the row, one more with thick hair, two with a nightcap. The clock on the wall is 11 px, nearly twice life. The sun is 10 px with its rim. The slope, the lake and the hills have no common scale with the deck.

Where it departs from life. The U-shaped valley and the lake lie in different directions from the real station and are put behind each other here. The house, the wheel and the colours are ours and nobody's likeness; there is no name on anything. The sun stands still for these ten seconds, as it nearly does. The chair stops at the deck for the guest.

Set here for the series: the ramp `sv_sunnynight`, a blue that goes to gold without going pink, for daylight at midnight.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'midnight-chairlift'
FRAMES, SPEED = 48, 200
META = {"title": "Midnight, Sunglasses", "category": "cartoon",
        "description": "June at a chairlift in the far north of Sweden. Full sun, dark glasses, a long blue lake far below, and the next guest just coming up. A perfectly ordinary noon, until you see the clock on the wall. It is midnight, and one of the row has come in a nightcap. "
                       "#sweden #midnightsun #chairlift #june #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'sv_birchgold': pk.make_ramp(['#26381E', '#5A7228', '#9CAA34', '#DCCA4C', '#F8EA90', '#FFFCE0']),
    'sv_birchbark': pk.make_ramp(['#2A262C', '#6A646A', '#A8A4A6', '#D6D4D2', '#F0EEEA', '#FFFEFA']),
    'sv_lilacnight': pk.make_ramp(['#444478', '#706EA2', '#A49CC6', '#D2C4DC', '#F2E0E4', '#FFF8F0']),
    'sv_sunnynight': pk.make_ramp(['#224284', '#4A84CA', '#B0C4D4', '#F4D08C', '#FFE49C', '#FFFAE0']),
    # ---- carried over through Kansas's opener from earlier series, colours unchanged
    'sv_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'sv_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'sv_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'sv_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'sv_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'sv_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'sv_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'sv_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'sv_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'sv_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sv_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'sv_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sv_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sv_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sv_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'sv_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sv_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'sv_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'sv_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'sv_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('sv_birchgold', 'sv_lilacnight', 'sv_sunnynight', 'sv_limewall', 'sv_icemorning', 'sv_slate',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


SKY, FAR, LAKE, SLOPE, WOOD, HOUSE = 'sv_sunnynight', 'sv_lilacnight', 'sv_icemorning', 'sv_birchgold', 'sv_honeywood', 'sv_paint_green'
DECK, FOOT, OPEN = 58, 61, 30
CREST = ((0, 10, 24, 43), (54, 51, 47, 46))

#      the story by pose, counted from the moment the chair is at the deck; the film opens at pose 30, just before it
GREET = {0: 1, 2: 0, 23: 1}      # she leans a pixel toward whoever comes with the chair
CAMERA = {0: 1, 3: 0, 26: 1}
SWING = 4      # poses the tail of the nightcap hangs to one side: a breath takes twice as many
MOODS = {'ada': {0: 'left', 9: '', 14: 'up', 20: 'left'}, 'cia': {0: '', 12: 'up', 15: 'friend', 17: 'sun', 21: 'friend', 24: ''}}
STAND = {0: None, 2: 'R', 6: 'L', 7: (6, 60), 8: (2, 60), 9: (0, 60), 10: (-5, 60), 11: None}


def shore(art):
    return 43 - 14 * art


def land(T, q, art):
    hz = shore(art)
    T.put(YY < 64, SKY, whole(np.interp(YY, (0, 8, 18, 28), (.6, 1.2, 3.2, 6.4)) if art else np.interp(YY, (0, 26, 29, 36, 42), (0, 0, 1.4, 3.6, 6.4)), 4))
    d = np.hypot(XX - 7.5, YY - hz + 10.5)
    T.put(d < 5.1, SKY, 7)
    T.put(d < 4.4, SKY, 7.8)
    T.put(d < 3.6, SKY, 10)
    a = hz - np.interp(XX, (0, 3, 8, 14, 22, 27, 33, 38, 48, 55, 63), (4, 3, 1, 0, 1, 3, 7, 9, 11.4, 11.4, 9))
    T.put((YY >= a) & (YY < hz + 1), FAR, whole(2.6 + .6 * (YY - a < 1.5), 2))
    T.put(YY > hz, LAKE, whole(np.interp(YY, (hz + 1, hz + 11), (5, 2.6)), 2))
    for i, (x, w) in enumerate(((7, 4), (8, 5), (5, 3), (10, 3), (7, 6), (6, 2), (9, 4), (8, 2), (5, 4))):      # the sun's path on the water, in loose dashes
        x += (q // 8 % 2) * (i % 3 == 0)
        T.put((YY == hz + 1 + i) & (XX >= x - w // 2) & (XX < x - w // 2 + w), SKY, 8.4 if i % 2 else 7.4)


def slope(T):
    s = np.interp(XX, *CREST)
    T.put(YY >= s, SLOPE, whole(3.4 + 1.6 * (vn(XX, YY * 1.3, 2.2, 5) - .5), 1))
    T.put((YY >= s) & (YY < s + 1), SLOPE, 5)
    T.sprite(['.bb.', 'bbBB', 'bBBB', '.wB.', '.w..'], 17, 49, {'b': (SLOPE, 6), 'B': (SLOPE, 4), 'w': ('sv_birchbark', 8)})      # a small birch


def station(T, art):
    """The plain wooden house at the top: boards, a flat roof, the round clock."""
    on = (XX >= 43) & (YY >= 29) & (YY < DECK)
    T.put(on, HOUSE, whole(3.4 - .6 * (XX % 4 == 3) + .5 * (XX == 43), 2))
    T.put((XX >= 41) & (YY >= 27) & (YY <= 28), 'sv_limewall', np.where(YY == 27, 8.4, 6))
    d = np.hypot(XX - 53, YY - 35)
    T.put(d < 5.3, 'sv_hair', .6)
    T.put(d < 4.3, 'sv_cloth_white', 9.6)
    T.put((XX == 53) & (YY >= 32) & (YY <= 35), 'sv_hair', .4)


def deck(T):
    r = (XX >= 24) & (XX < 43)
    T.put(r & (YY >= 53) & (YY < DECK), WOOD, 3.4)
    T.put(r & (YY == 53), WOOD, 6)
    T.put(YY >= DECK, WOOD, 5)
    T.put(YY == DECK, WOOD, 6.6)
    T.put(YY == 61, WOOD, 4.2)


def shadow(T, x, foot, n):
    """The long shadow of a low sun on the left, over the boards to the right."""
    for y in (foot, foot + 1):
        on = (YY == y) & (XX >= x + y - foot) & (XX < x + n + 2 * (y - foot))
        T.lift(on & (T.name == T.index(WOOD)), -1.6)


# ---- people
#      holiday glasses: two mirrored lenses 3 px wide, the upper row light, and a bridge; a smile of three with its corners up
HEAD = {'': ['..hhhh.', '.hhhhhh', '.sssshh', 'lllflll', '.KKsKK.', 'nosssos', '.smmmss', '.sssss.'],
        'up': ['..hhhh.', '.hhhhhh', 'lllflll', '.KKsKK.', 'nssssss', '.osssos', '.smmmss', '.sssss.'],
        'eyes': ['..hhhh.', 'lllflll', '.KKhKK.', '.sssshh', '.sesses', 'nosssos', '.smmmss', '.sssss.'],
        'bob': ['.hhhhh.', 'hhhhhhh', 'hssssSh', 'lllflll', 'hKKsKKh', 'hssssSh', 'hmsssmh', 'rsmmmSr', '..sss..'],      # hair to the chin, earrings; the mouth one tone darker than the skin
        'bob left': ['.hhhhh.', 'hhhhhhh', 'hsssShh', 'llflllh', 'KKsKKKh', 'hsssSSh', 'hmssmSh', 'rsmmsSr', '..sss..'],
        'bob up': ['.hhhhh.', 'hhhhhhh', 'llflllh', 'KKsKKKh', 'hsssSSh', 'hmssmSh', 'hsmmsSh', 'rssssSr', '..sss..'],
        'hair': ['..hhhh.', '.lKflKw', '.KKhKKh', '.sssshh', '.sesses', 'nmsssms', '.smmmss', '.sssss.']}      # the dark pair, pushed up
#      the sleeper: eyes shut under a plain blue nightcap that folds over to the left; END is the last piece of its tail with the bobble, and swings
CAP = ['...CCCC...', '..CCCCCCc.', 'CCCcCCCCCc', 'Cc.wwwwwww', 'Cc.hhhssss', '...hssssss', '...seesees', '...rmsssmr', '...ssmmmss', '....sssss.']
END = ['.C', 'ww', 'wW']
BODY = ['.jjjjJ.', '.jjjjJ.', '.jjjjJ.', '.jjjjJ.', '.tttTT.', '.uu.UU.', '.tt.TT.', '.uu.UU.', 'kkk.kkk']
PYJAMAS = ['JbbbbbJ', 'JjbwjjJ', 'JjjjjbJ', 'JjjwjjJ', '.jjjJJ.', '.bj.JJ.', '.jj.JJ.', '.jj.Jb.', 'kkk.kkk']
ARMN = 6
#      an arm from the shoulder, x toward the body: hanging, or bent before the chest
ARMS = {'hang': [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5)], 'camera': [(0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3)]}


def look(skin, hair, jacket, frame=('sv_cloth_yellow', 8), trousers=('sv_denim', 3)):
    return {'s': skin, 'n': skin, 'm': (skin[0], skin[1] - 1.5), 'e': ('sv_hair', .4), 'h': hair, 'j': jacket, 'J': (jacket[0], jacket[1] - 1), 't': trousers, 'T': (trousers[0], trousers[1] - 1),
            'u': trousers, 'U': (trousers[0], trousers[1] - 1), 'k': ('sv_hair', 2), 'K': ('sv_slate', .6), 'l': ('sv_steel', 5.4), 'w': frame, 'f': frame}


ADA = look(('sv_skincoffee', 5.6), ('sv_hair', .6), ('sv_cloth_teal', 4.6))
ADA.update({'f': ADA['s'], 'S': ('sv_skincoffee', 5), 'm': ('sv_skincoffee', 4.4), 'r': ('sv_coral', 5.6), 'l': ('sv_boatblue', 8), 'K': ('sv_boatblue', 5.6)})      # sky-blue lenses: orange and rose ones glow on her skin like eyes
BO = look(('sv_skinlight', 5.4), ('sv_ginger', 4), ('sv_coral', 4.6), ('sv_cloth_white', 9))
CIA = look(('sv_skinwheat', 5.6), ('sv_hair', 9), ('sv_cloth_yellow', 6), ('sv_cloth_white', 9))
CIA.update({'o': ('sv_skinwheat', 5), 'l': ('sv_boatblue', 7.6), 'K': ('sv_boatblue', 5)})
DAN = look(('sv_skinlight', 6.2), ('sv_hair', 5.4), ('sv_cloth_yellow', 8))
DAN.update({'m': ('sv_skinlight', 4), 'J': ('sv_cloth_yellow', 6.8), 'e': ('sv_hair', 3), 'b': ('sv_boatblue', 7), 'w': ('sv_cloth_white', 9.6), 'W': ('sv_cloth_white', 7.4), 'C': ('sv_boatblue', 5.6), 'c': ('sv_boatblue', 4), 'r': ('sv_coral', 6.6)})      # soft yellow pyjamas; the shut eyes in brown, or they are dark glasses at arm's length
GUEST = look(('sv_skinlight', 5.4), ('sv_hair', 3.4), ('sv_cloth_plum', 5), ('sv_cloth_white', 9))
GUEST.update({'m': ('sv_skinlight', 3), 'c': ('sv_slate', 2), 'C': ('sv_tangerine', 5), 'g': ('sv_steel', 8)})
W = {'g': ('sv_steel', 7), 'G': ('sv_steel', 8.6), 'l': ('sv_boatblue', 8.4), 'b': ('sv_boatblue', 6)}


def arm(T, x, y, s, does, look):
    a = ARMS[does]
    if len(a) != ARMN:
        raise ValueError(f'an arm of {len(a)} pixels')
    for i, (dx, dy) in enumerate(a):
        T.dot(x + s * dx, y + dy, *look['s' if i > ARMN - 2 - (does == 'camera' or look in (ADA, DAN)) else 'J'])


def person(T, x, look, mood='', flip=False, lean=0, drop=0, left='hang', right='hang', body=BODY):
    top = FOOT - 16
    shadow(T, x + 5, FOOT, 7)
    T.sprite(body, x, FOOT, look)
    T.sprite([r[::-1].replace('Kl', 'lK') for r in HEAD[mood]] if flip else HEAD[mood], x - lean, top + 7 + drop, look)      # the light spot stays at the left
    for side, c in ((0, left), (6, right)):
        if c:
            arm(T, x + side, top + 8, 1 if not side else -1, c, look)


#      the chair from the side at four distances: hanger, orange back and seat, bar and footrest; the guest sits, thighs level, shins down
CHAIR = ['....c......', '....c......', '...c.hhhh..', '...c.hhhhh.', '...c.hhsss.', '...c.hwwlK.', '...c.hssKK.', '...c.hsmsss', '...c.hssmm.', '...CC.sss..',
         '...CCjjjj..', '...CCjJjjgg', '...CCjJJss.', '...CCjjjjg.', '...cCttttt.', '....CCtttt.', '.....cc.tt.', '........tt.', '........kkk', '.......cccc']
OPENED = ['....c......', '....c......'] + ['...c.......'] * 7 + ['...CC......', '...CCC.....', '...CCC.....', '...CCC.....', '...CCC.....', '...cc......']      # bar and seat folded up
NEAR = ['..c.....', '.c......', '.c..hhh.', '.c..hhh.', '.c..wKK.', '.c..sss.', '.cCCss..', '.cCCjjj.', '.cCCjjj.', '.cCCjsg.', '..CCtttt', '..CCCttt', '......tt', '......tt', '......kk']
MID = ['c......', 'c......', 'c......', 'c..hhh.', 'c..hKK.', 'cC.sss.', 'cCCjjj.', 'cCCjjj.', 'cCCtttt', '.CCCCtt', '.....tt', '.....kk']
SMALL = ['c.....', 'c.....', 'c.....', 'c..hh.', 'c..sK.', 'cC.jj.', 'cCCttt', '.CCCCt', '.....t']
LEAVING = ['...c...', '..c....', '..c....', '..c....', '..CC...', '..CCC..', '..CCC..', '..CCC..', '..cc...']


def rope(x):
    return 43 - 9 * x / 23


def lift(T, q):
    """The rope, the wheel on its tube, and the chairs: one every loop, so that each goes on where the one ahead of it was."""
    for i, y in ((14, 50), (14, 49), (15, 48), (15, 47), (15, 46), (15, 45), (16, 44), (16, 43), (16, 42), (17, 41), (17, 40), (17, 39), (18, 38), (18, 37), (18, 36)):      # the rope down the other side, behind the crest
        T.dot(i, y, 'sv_slate', 4)
    if 11 < q < 17:
        T.sprite(LEAVING, 13 - (q - 12) // 2, 44 + 3 * (q - 12), GUEST)
    slope(T)
    for i in range(23):
        T.dot(i, round(rope(i)), 'sv_slate', 2)
    for t in (q - 64, q - 32):      # a small chair comes in only when the hanger of the one ahead is clear of its rider
        if -40 < t < -7:
            r, x = (SMALL, min(0, -4 + t + 39)) if t < -20 else (MID, (t + 20) // 3) if t < -14 else (NEAR, 1 + (t + 14) // 4)
            T.sprite(r, x, round(rope(x + r[0].index('c'))) + len(r) - 1, GUEST)


def chair(T, q):
    """The chair at the deck, its footrest a hand over the boards: the guest in it, then empty with the bar up."""
    t = q if q < 25 else q - 32
    if t < 12:
        x = 6 + (t // 2 if t < 0 else max(0, t - 9))
        r = CHAIR if t < 2 else OPENED
        for y in range(round(rope(x + 4)), 42):
            T.dot(x + 4, y, *GUEST['c'])
        T.sprite(r, x, 40 + len(r), GUEST)


def wheel(T):
    T.put((XX >= 21) & (XX <= 22) & (YY > 34) & (YY < DECK + 1), 'sv_steel', np.where(XX == 21, 7, 5))
    T.sprite(['..ccccc.', 'cCCCCCcc', '.cccccc.'], 18, 35, {'c': ('sv_slate', 3), 'C': ('sv_steel', 7)})


PROFILE = ['..hhhh.', '.hhhhhh', '.ssshhh', '.lKwwhh', '.KKsshh', 'nssmsh.', '.mmsss.', '..sss..']
STILL = ['.jjjjJ.', '.jjjjJ.', '.jjjjJ.', '.jjjjJ.', '..ttTT.', '..ttTT.', '..ttTT.', '..ttTT.', '.kkkkk.']
STRIDE = ['.jjjjJ.', '.jjjjJ.', '.jjjjJ.', '.jjjjJ.', '..ttTT.', '..ttTT.', '.tt.TT.', '.tt..TT', 'kkk.kkk']


def guest(T, q):
    s = at_pose(STAND, q)
    if s is None:
        return
    x, foot = s if isinstance(s, tuple) else (10 if s == 'R' else 9, FOOT)
    right = s == 'R'
    shadow(T, x + 5, foot, 6)
    T.sprite(STRIDE if isinstance(s, tuple) and q % 2 == 0 else STILL, x, foot, GUEST, flip=right)
    T.sprite(PROFILE, x, foot - 9, GUEST, flip=right)
    for i in range(ARMN - 1):      # the hand is in the jacket's pocket
        T.dot(x + (2 if right else 4), foot - 8 + i, *GUEST['J'])


def row(T, q):
    m = {k: at_pose(v, q) for k, v in MOODS.items()}
    person(T, 26, ADA, {'left': 'bob left', 'up': 'bob up'}.get(m['ada'], 'bob'), flip=m['ada'] == 'up', lean=at_pose(GREET, q))
    c = at_pose(CAMERA, q)
    person(T, 35, BO, 'hair', flip=bool(c), left='camera' if c else 'hang', right='camera' if c else 'hang')
    if c:
        T.sprite(['GGGG', 'gglb', 'gggg'], 37, FOOT - 6, W)      # held in both hands, the lens toward the sleeper
    person(T, 44, CIA, {'up': 'up', 'sun': 'eyes'}.get(m['cia'], ''), flip=m['cia'] in ('', 'up'))
    shadow(T, 61, FOOT, 7)
    T.sprite(PYJAMAS, 56, FOOT, DAN)
    T.sprite(CAP, 53, FOOT - 9, DAN)
    T.sprite(END, 53 - q // SWING % 2, FOOT - 11, DAN)
    for x in (56, 62):
        arm(T, x, FOOT - 8, 1, 'hang', DAN)
        T.dot(x, FOOT - 6, 'sv_cloth_yellow', 5.6)      # the fold at the elbow


def scene(p, art):
    q = (p + OPEN) % BEATS
    T = Tones()
    land(T, q, art)
    lift(T, q)
    station(T, art)
    deck(T)
    chair(T, q)
    wheel(T)
    guest(T, q)
    row(T, q)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'midnight, sunglasses')


if __name__ == '__main__':
    skies = {'the blue over the lake': [(y, pk.shade(SKY, s)) for y, s in ((0, 0), (25, 0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
