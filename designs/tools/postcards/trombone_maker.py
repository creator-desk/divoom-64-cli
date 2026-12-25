"""trombone-maker: at a bench in Elkhart a maker fits the slide to a new brass trombone, polishes the bell and tries one long note, and everything loose in the room answers; for the Indiana series, held for May 2029, on a 64x64 LED panel.

The picture. A plank wall in plum brown, one blue-green lamp on a long cord, its light falling as a wide cone on the end of the bench. Behind the bench stands a man of sixty, bald, with a fringe and a moustache of grey, brown skin, a cream shirt and a dark green apron. He holds the horn in profile across the picture: bell, bow behind him, two silver inner tubes, two brass outer tubes with a round end. On the bench lie a pale blue cloth, curls of brass, and on a folded blanket a brown and white hound with long ears and a blue-green collar, asleep. Three small tools hang on a rail. The art version adds, on the pegs of a board, one bell section and two slides of the next horns, not yet polished.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He pushes the slide home, rubs the bell four strokes long, and a glint runs down its rim. Horn up, eyes shut, cheeks round, and the slide goes out and stays out. The lamp swings away from the bell, the curls hop, the tools shiver one after another, and the ears of the dog lift and stream straight back, side by side, while it sleeps on. One curl hops higher each time and comes down on the nose of the dog. The note ends; ears and lamp fall back, each in its own time. The dog lifts its head by a row, opens one eye, and its sigh blows the curl home to the others.

How the loop closes. The maker looks at the horn: something is still not quite right. He draws the slide out again, and the first frame is the moment in which he pushes it back in. The curl lies where it lay, the cloth is back on the bench, the lamp hangs still.

The face. The light text pair stands on the dark top of the wall. The lamp hangs beside the text at column 56, so that its cord moves only right of column 54, and its shade begins at row 28. Man, horn, dog and bench keep the size they have in the art version, five rows lower; the drawers are cut by the lower edge and the board with the pegs is left out, and the small tools hang beside the date.

Facts, each from a page that was read or from the summary of a search. The Metropolitan Museum of Art, catalogue entry of a tenor trombone in B-flat of about 1914: 118.6 cm long with the slide closed, bell 17.7 cm across (read in a search summary, the page itself did not open). PALNI Pressbooks, a university text on brass technique: the left hand carries the weight at the braces beside the mouthpiece, the right moves the slide by its brace between thumb and fingers, seven positions that lie about three to just over four inches apart, so some 60 cm in all, and the bell does not rest on the shoulder. Research Catalogue, on rebuilding trombones of 1840: the slide only works when its tubes are completely round, straight and parallel, and bells are filed and then finely polished. Acoustical Society of America, on brass making: polishing by hand with a strip of cloth is called ragging and is still done where the wheel does not reach. Indiana Public Media, on Elkhart: in the 1970s an estimated 40 percent of the band instruments of the world were made there (search summary). National Beagle Club: at most 15 inches at the shoulder, ears long, broad, with a rounded tip, set level with the eye. Photographs on Wikimedia Commons were looked at for facts of shape only.

Sizes. The closed horn is 27 px for 1.19 m, 23 px to the metre. The slide goes out by 7 px, 0.31 m, about half of what a player can do: as far as this arm reaches. At the bench, where the dog lies before it, it moves by 2 px. The bell is 7 rows, 0.31 m, one and a half times life, or it would not shine. The man is seen from the crown to the hip in 26 rows and the dog lies 20 px long, both about a third larger than the horn's scale, so that head, hands and ears can be read.

Where it departs from them. In life the bell lies beside the slide on the left of the player, in a plane nearly square to it; here it is turned up above the slide so that both are seen. The spacing of the tubes is wider than life. At rest he holds the horn well forward, bow at his near shoulder, so that it does not close round him like a harness. No sound moves a lamp like this.

Set here: `horn_at`, `bell_part` and `slide_part`, a horn in columns and rows from the lips, whose outer slide alone moves; `elbow`, which stops the build when a hand is out of reach.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'trombone-maker'
FRAMES, SPEED = 48, 200
META = {"title": "The First Note", "category": "creative",
        "description": "Elkhart, Indiana, in the evening, one lamp over the workbench. A maker fits the slide to a new brass trombone, rubs the bell until it shines, puts the horn to his lips and tries one long, long note. The lamp swings, the brass curls hop along the bench, the tools shiver on the wall and the ears of a sleeping dog stand straight back like flags. Then it is quiet. The dog opens one eye, sighs, and sleeps on. The maker thinks something is still not quite right. "
                       "#indiana #trombone #workshop #dog #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_petrol': pk.make_ramp(['#0C2230', '#12465A', '#1E7086', '#4EA0AE', '#A0D0D2', '#E8F6F0']),
    'in_benchbrass': pk.make_ramp(['#1C1A12', '#4C3C16', '#94721E', '#D2A636', '#F4DA7C', '#FFFBDE']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'in_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'in_shavings': pk.make_ramp(['#8A5E3E', '#C09058', '#E6BE84', '#F8DEB0', '#FFF2D6', '#FFFEF6']),
    'in_greathall': pk.make_ramp(['#2A1C2A', '#5E3E32', '#9A6E40', '#D2A456', '#F6D68C', '#FFF6D6']),
    'in_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'in_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'in_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'in_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'in_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'in_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'in_cedar': pk.make_ramp(['#0E1826', '#1E3434', '#365240', '#5C7450', '#94A076', '#DCDCBC']),
})
# drawn in quarter steps
FINE = ('in_benchbrass', 'in_greathall',)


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


# ---- the plan of each version: the row of the man's crown, the row where the bench top begins, the lamp's hook and the row of its shade
PLAN = {False: dict(crown=29, bench=55, hook=56, shade=28), True: dict(crown=24, bench=50, hook=53, shade=15)}
MAN = 10                                                                      # first column of his head
DOG = 43                                                                      # column of the dog's nose

# ---- what happens, pose by pose (32 poses)
# the horn: how it is held ('low' before the chest, 'mid', 'lips'), and how far the slide is out
HOLD = {0: 'low', 10: 'mid', 11: 'lips', 24: 'mid', 25: 'low'}
SLIDE = {0: 2, 1: 1, 2: 1, 3: 0, 14: 1, 15: 3, 16: 5, 17: 7, 22: 5, 23: 2, 24: 0, 29: 1, 31: 2}
# the right hand: on the slide's brace, or with the cloth at the bell (rows up and down)
CLOTH = {0: None, 4: 0, 5: 2, 6: 0, 7: 2, 8: None}
GLINT = {0: None, 5: 0, 6: 1, 7: 2, 8: 3, 9: 4, 10: None, 26: 1, 27: 3, 28: None}
NOTE = (13, 21)                                                               # first and last pose of the long note
EARS = {0: 'down', 13: 'lift', 14: 'out', 15: 'flag', 16: 'flap', 17: 'flag', 18: 'flap', 19: 'flag', 20: 'flap', 21: 'flag', 22: 'out', 23: 'lift', 24: 'down'}
SWING = {0: 0, 14: 1, 15: 2, 16: 3, 19: 2, 21: 3, 23: 2, 24: 1, 25: 0, 26: -1, 28: 0}
EYE = {0: 'shut', 25: 'open', 27: 'sigh', 28: 'shut'}


def room(T, p, art):
    """The plank wall in plum brown, the lamp's light on it, the bench."""
    P = PLAN[art]
    top = P['bench']
    base = np.interp(YY, (0, 12, 25, 31, 44), (.4, .8, 1.4, 2.3, 2.9)) if not art else np.interp(YY, (0, 10, 24, 44), (.8, 1.4, 2.2, 2.8))
    cx = P['hook'] + .5 * at_pose(SWING, p)
    down = np.clip((YY - P['shade'] - 4) / (top - P['shade'] - 4), 0, 1)
    side = np.abs(XX - cx) / (5 + 34 * down)
    glow = np.where(YY > P['shade'] + 4, 1.9 * np.clip(1.25 - side, 0, 1) * (1 - .25 * down), 0)
    dim = .7 * np.clip((26 - XX) / 14, 0, 1) * np.clip((YY - P['shade'] + 2) / 6, 0, 1)      # darker behind the brown head
    T.put(YY < top, 'in_greathall', whole(base + glow - dim, 4))
    seam = (YY < top) & (YY >= (30 if not art else 0)) & (XX % 11 == 4)
    T.lift(seam, -.5)
    T.put((YY >= top) & (YY < top + 4), 'in_darkwood', whole(np.interp(XX, (0, 30, 50, 63), (5.6, 6.6, 7.6, 7.2)) - .3 * (YY == top + 2), 2))
    T.put(YY == top, 'in_darkwood', whole(np.interp(XX, (0, 30, 50, 63), (6.6, 7.6, 8.6, 8.2)), 2))
    T.put(YY >= top + 4, 'in_darkwood', 3.8)
    T.put(YY == top + 4, 'in_darkwood', 1.6)
    for x0, x1 in ((3, 19), (23, 39), (43, 59)):
        T.put((YY >= top + 6) & (XX >= x0) & (XX <= x1) & (YY <= top + 12), 'in_darkwood', 4.6)
        T.put((YY == top + 6) & (XX >= x0) & (XX <= x1), 'in_darkwood', 5.6)
        T.put((YY == top + 8) & (np.abs(XX - (x0 + x1) / 2) <= 1), 'in_darkwood', 1.8)


TOOLS = {'w': ('in_honeywood', 4.6), 'W': ('in_honeywood', 3.2), 's': ('in_steel', 6.0), 'S': ('in_steel', 4.4), 'r': ('in_cloth_rust', 4.0), 'b': ('in_shavings', 4.0)}
RACK = ((['w', 'w', 'w', 'r', 'r', 'r'], 1), (['.w.', '.w.', '.w.', 'bbb', 'bbb'], 3), (['s', 's', 's', 's', 's', 's', 'S'], 7))


def rack(T, p, art):
    """A rail with small tools; during the note they tremble by one pixel, one after the other."""
    y = 18 if not art else 15
    T.put((YY == y) & (XX <= 8), 'in_darkwood', 5.0)
    T.put((YY == y + 1) & (XX <= 8), 'in_greathall', .8)
    for i, (rows, x) in enumerate(RACK):
        shake = (p + i) % 3 == 0 if NOTE[0] + 1 <= p <= NOTE[1] else 0
        T.sprite(rows, x + shake, y + len(rows), TOOLS)


SHADE = {'k': ('in_petrol', 1.6), 'd': ('in_petrol', 3.0), 'l': ('in_petrol', 4.6), 'g': ('in_benchbrass', 9.4), 'G': ('in_benchbrass', 7.6)}


SECTION = ['..kkkk....'] + ['.s....b...'] * 8 + ['.....ssb..', '.....ssb..', '....sssbb.', '...ssssbbd']
SLIDES = ['.kk.'] + ['s..b'] * 13 + ['s...']
RAW = {'k': ('in_benchbrass', 5.4), 's': ('in_benchbrass', 4.8), 'b': ('in_benchbrass', 3.8), 'd': ('in_benchbrass', 2.8)}


def pegs(T, art):
    """Only in the art version: a board with pegs, and over them the parts of the next horns, not yet polished: one bell section, two slides."""
    if not art:
        return
    T.put((YY >= 1) & (YY <= 3) & (XX >= 8) & (XX <= 38), 'in_darkwood', np.where(YY == 1, 5.0, 4.0))
    T.put((YY == 4) & (XX >= 8) & (XX <= 38), 'in_darkwood', 1.8)
    for x, y, rows in ((9, 2, SECTION), (24, 2, SLIDES), (32, 4, SLIDES)):
        T.sprite(rows, x, y + len(rows) - 1, RAW)
        for i in (0, 1):                                                       # the peg under the bow
            T.dot(x + len(rows[0]) // 2 - 1 - (rows is SECTION) + i, y + 1, 'in_honeywood', 7.0)


def lamp(T, p, art):
    P = PLAN[art]
    d, y = at_pose(SWING, p), P['shade']
    for r in range(0, y):
        T.dot(P['hook'] + round(d * r / y), r, 'in_darkwood', 1.0)
    for j, row in enumerate(['...kd...', '..kddl..', '.kkdddl.', 'kkkddddl', '.GggggG.']):
        for i, ch in enumerate(row):
            if ch in SHADE:
                T.dot(P['hook'] - 4 + i + d, y + j, *SHADE[ch])


# ---- the horn, in columns and rows from the lips: x forward, y down; it leans by `lean` rows a column
BELL = ((1, 0), (2, 0), (3, 0), (4, 0), (5, 1), (6, 1), (7, 2), (8, 3))
HORN = {'low': (24, 17, .14), 'mid': (21, 14, .16), 'lips': (18, 6, .1)}              # column of the lips, rows below the crown, lean
UP, GAP = -5, 3                                                               # the bell's tube above the upper slide tube, the lower tube below it


def horn_at(p, art):
    x, y, lean = HORN[at_pose(HOLD, p)]
    return x, PLAN[art]['crown'] + y, lean


def tube(T, x0, x1, y, at, ramp, step):
    ox, oy, lean = at
    for x in range(x0, x1 + 1):
        T.dot(ox + x, oy + np.floor(y + lean * x + .5), ramp, step)


def bell_part(T, p, art):
    """Bell, its tube, the bow behind the player and the tube that comes back to the slide."""
    at = ox, oy, lean = horn_at(p, art)
    b = 'in_benchbrass'
    tube(T, -9, 1, UP, at, b, 6.4)
    tube(T, -9, 2, GAP, at, b, 5.4)
    a, z = (int(np.floor(y - 9 * lean + .5)) for y in (UP, GAP))
    for y in range(a + 1, z):                                                 # the bow: one round line, whatever the lean
        T.dot(ox - (10 if y in (a + 1, z - 1) else 11), oy + y, b, np.interp((y - a) / (z - a), (0, .3, .6, 1), (7.2, 8.4, 8.0, 5.0)))
    for x, h in BELL:
        for r in range(-h, h + 1):
            t = 6.0 if h == 0 else np.interp(r / h, (-1, -.4, .2, 1), (7.6, 8.6, 6.0, 3.8))
            tube(T, x, x, UP + r, at, b, t + (.8 if x == 8 else 0))
    n = at_pose(GLINT, p)
    if n is not None:
        for k in (0, 1):
            tube(T, 8 - (k and n in (1, 3)), 8 - (k and n in (1, 3)), UP - 3 + min(6, round(1.4 * n) + k), at, b, 10)


def slide_part(T, p, art):
    """Mouthpiece, the two inner tubes in silver, the outer slide in brass, which alone moves."""
    at = ox, oy, lean = horn_at(p, art)
    e = at_pose(SLIDE, p)
    b, s = 'in_benchbrass', 'in_steel'
    tube(T, 0, 0, 0, at, s, 9.4)                                               # the mouthpiece: a cup two rows high, then the pipe
    if at_pose(CLOTH, p) is None:                                             # while he polishes his arm is over it
        tube(T, 0, 0, 1, at, s, 8.4)
    tube(T, 1, 2 + e, 0, at, s, 7.6)
    tube(T, 2, 2 + e, GAP, at, s, 6.4)
    for y in range(1, GAP):
        tube(T, 2, 2, y, at, b, 5.0)
        tube(T, 3 + e, 3 + e, y, at, b, 6.0)
    tube(T, 3 + e, 14 + e, 0, at, b, 7.8)
    tube(T, 3 + e, 14 + e, GAP, at, b, 6.2)
    a, z = (int(np.floor(y + lean * (14 + e) + .5)) for y in (0, GAP))
    for y in range(a + 1, z):                                                 # the round bow at the far end
        T.dot(ox + 15 + e, oy + y, b, 7.2)


# ---- the man of sixty, in profile, seen to the hip behind the bench
HIM = {'n': ('in_skinchestnut', 5.4), 's': ('in_skinchestnut', 5.0), 'l': ('in_skinchestnut', 6.2), 'L': ('in_skinchestnut', 7.0), 'd': ('in_skinchestnut', 4.0), 'm': ('in_skinchestnut', 3.8), 'M': ('in_skinchestnut', 4.5), 'e': ('in_hair', .4),
       'h': ('in_hair', 8.6), 'H': ('in_hair', 7.6), 'c': ('in_cloth_white', 7.0), 'C': ('in_cloth_white', 5.4), 'a': ('in_cedar', 3.4), 'A': ('in_cedar', 2.2), 'k': ('in_cedar', 4.8)}
# the moustache hangs from the nose and droops, in the darker tone of his own hair: a level light bar reads as teeth
HEAD = ['...lLl...', '..lLLss..', '.lllssss.', 'hlsssses.', 'hhdsssssn', 'hHdssssHH', '.HssssHM.', '..sssss..', '..dddd...']
BLOW = ['...lLl...', '..lLLss..', '.lllssss.', 'hlssssms.', 'hhdsssssn', 'hHdssssHH', '.HsslsHs.', '..ssssss.', '..ddsss..']
BODY = ['..cccccc..', '.ccckcccc.', 'cccckaaac.', 'cccckaaac.', 'cccaaaaaa.', 'ccaaaaaaa.', 'ccaaaaaaa.', 'ccaaaaaaa.', 'CcaaaaaaA.', 'CcaaaaaaA.', 'CcaaaaaaA.', 'CcaaaaaaA.', 'CaaaaaaaA.', 'CaaaaaaaA.', 'AaaaaaaaA.', 'AaaaaaaaA.', 'AaaaaaaaA.', 'AaaaaaaaA.']
BONE = 7.7
NEAR, FAR = (13.5, 12.5), (8.6, 11.5)                                         # the two shoulders, in columns and rows below the crown


RAG = {'v': ('in_shirtblue', 6.0), 'V': ('in_shirtblue', 4.2)}


def elbow(a, c, bone=BONE):
    """The elbow between shoulder and hand: both bones keep their length; it hangs below the line, or behind it."""
    r = np.hypot(c[0] - a[0], c[1] - a[1])
    if r > 2 * bone:
        raise ValueError(f'hand {c} is {r:.1f} from the shoulder, the arm is {2 * bone:.1f} long')
    h = np.sqrt(bone ** 2 - r * r / 4)
    ux, uy = (c[0] - a[0]) / r, (c[1] - a[1]) / r
    m = (a[0] + c[0]) / 2, (a[1] + c[1]) / 2
    return max(((m[0] - uy * h * k, m[1] + ux * h * k) for k in (1, -1)), key=lambda q: q[1] - .4 * q[0])


def limb(T, a, c, tones, wide, low=N):
    e = elbow(a, c)
    for (p0, p1), step in zip(((a, e), (e, c)), tones):
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        t = np.clip(((XX - p0[0]) * dx + (YY - p0[1]) * dy) / (dx * dx + dy * dy), 0, .84 if p1 is c else 1)
        T.put((np.hypot(XX - p0[0] - t * dx, YY - p0[1] - t * dy) <= wide) & (YY <= low), 'in_cloth_white', step)


def hands(p, art):
    """Where the two hands are: the left at the brace by the mouthpiece, the right on the slide's brace or with the cloth on the bell."""
    ox, oy, lean = horn_at(p, art)
    rub = at_pose(CLOTH, p)
    left = (ox + 2.7, oy + 2.0) if at_pose(HOLD, p) == 'lips' else (ox + .8, oy + .1)      # below the pipe when he plays, else round the mouthpiece
    x = 3.3 + at_pose(SLIDE, p)
    right = (ox + x, oy + 1.6 + lean * x) if rub is None else (ox + 6.0, oy + UP + 1.6 + rub + lean * 7)
    return left, right


def man(T, p, art):
    top = PLAN[art]['crown']
    left, right = hands(p, art)
    if at_pose(HOLD, p) != 'low':
        bell_part(T, p, art)
    lean_in = at_pose(HOLD, p) == 'low'                                        # at work his shoulders come forward by two pixels, his head by one
    low = left[1] if at_pose(CLOTH, p) is not None else top + 13.9 if at_pose(SLIDE, p) == 7 else N      # no scrap of sleeve below the hand or the near arm
    limb(T, (FAR[0] + 2 * lean_in, top + FAR[1] + .5 * lean_in), left, (4.4, 5.4), 1.05, low)                   # the far arm, its upper half behind the chest
    T.sprite(BODY, MAN - 3 + 1, top + 9 + len(BODY) - 1, HIM)
    playing = at_pose(HOLD, p) == 'lips' and p >= NOTE[0] and p <= NOTE[1]
    T.sprite(BLOW if playing else HEAD, MAN + lean_in, top + 8 + lean_in, HIM)
    if at_pose(HOLD, p) == 'low':
        bell_part(T, p, art)
    slide_part(T, p, art)
    for x, y, k in ((0, 0, 's'), (0, 1, 's'), (-1, 0, 's'), (-1, 1, 'd'), (1, 0, 's')):
        T.dot(np.floor(left[0]) + x, np.floor(left[1]) + y - 1, *HIM[k])
    limb(T, (NEAR[0] + 2 * lean_in, top + NEAR[1] + .5 * lean_in), right, (7.2, 7.8), 1.35)
    hx, hy = np.floor(right[0]), np.floor(right[1])
    if at_pose(CLOTH, p) is not None:
        T.sprite(['vvv.', 'vvvv', 'vvvV', '.vVV', '..V.'], hx, hy + 3, RAG)
    for x, y, k in ((-1, 0, 's'), (0, 0, 'l'), (0, -1, 'l'), (-1, 1, 's'), (0, 1, 's'), (1, -1, 's')):
        T.dot(hx + x, hy + y, *HIM[k])


# ---- the dog, asleep with its chin on a folded blanket, brown and white, long ears
FUR = {'b': ('in_dog', 3.6), 'r': ('in_dog', 4.6), 'w': ('in_dog', 9.0), 'W': ('in_dog', 7.6), 'n': ('in_hair', .8), 'e': ('in_hair', .8), 'E': ('in_dog', 1.8), 'k': ('in_petrol', 6.6)}
LIE = ['....................', '....................', '.............rrrr...', '............rbbbbb..', '......wwwkrbbbbbbbb.', '..wwwwwwwkbbbbbbbbbw', '...WWwWWWWWWbbbWWbb.']
SKULL = ['....rrrr.', '..wwrrrrr', '.wwrrrrrr', 'nwwwwrrrr', 'nwwwwwww.', '.wwwwww..']
LID = {'shut': ((3, 2, 'E'), (4, 2, 'E')), 'open': ((4, 1, 'e'), (4, 2, 'e'))}
EAR = {'down': [(6, 1), (7, 1), (6, 2), (7, 2), (8, 2), (6, 3), (7, 3), (8, 3), (7, 4), (8, 4), (7, 5), (8, 5)],
       'lift': [(6, 1), (7, 1), (7, 2), (8, 2), (8, 3), (9, 2), (9, 3), (10, 3)],
       'out': [(7, 1), (8, 1), (7, 2), (8, 2), (9, 2), (10, 2), (9, 3), (10, 3), (11, 3)],
       'flag': [(x, 2) for x in range(6, 12)] + [(x, 3) for x in range(6, 11)],
       'flap': [(x, 2) for x in range(6, 11)] + [(x, 3) for x in range(6, 12)]}
# the far ear is rooted on the crown, two rows thick, and streams back to a tip one row thick
FARTHER = {'out': [(8, 0), (9, 0), (10, 0)], 'flag': [(x, 0) for x in range(6, 9)] + [(x, -1) for x in range(7, 11)],
           'flap': [(x, 0) for x in range(6, 10)] + [(x, -1) for x in range(7, 11)]}


def dog(T, p, art):
    y = PLAN[art]['bench'] - 8                                                 # row 0 of its grid
    T.put((YY >= y + 7) & (YY <= y + 8) & (XX >= DOG) & (XX <= 62), 'in_petrol', np.where(YY == y + 7, 5.4, 3.6))
    T.sprite(LIE, DOG, y + 6, FUR)
    lid = 'shut' if at_pose(EYE, p) == 'shut' else 'open'
    y -= lid == 'open'                                                        # awake, it lifts its head by a row
    T.sprite(SKULL, DOG, y + 5, FUR)
    for x, r, k in LID[lid]:
        T.dot(DOG + x, y + r, *FUR[k])
    e = at_pose(EARS, p)
    for x, r in FARTHER.get(e, ()):
        T.dot(DOG + x, y + r, 'in_dog', 1.8)
    for x, r in EAR[e]:
        T.dot(DOG + x, y + r, 'in_dog', 2.2 if (x, r - 1) in EAR[e] else 3.2)


# ---- curls of brass on the bench: column, delay of the hop, shape
CURLS = ((23, 0, 'a'), (28, 1, 'c'), (30, 3, 'b'), (34, 2, 'a'))
CURL = {'a': ['.gg.', 'g..G'], 'b': ['gg.', '.Gg'], 'c': ['.g', 'G.'], 'r': ['gg', 'G.']}
HOP = (0, 1, 2, 1)
GOLD = {'g': ('in_benchbrass', 8.6), 'G': ('in_benchbrass', 6.6)}
# the one that travels: column, rows above the bench top. The note throws it on the dog's nose, the dog's sigh blows it home
ROVER = {0: (39, -1), 14: (39, 0), 15: (39, 1), 16: (39, 0), 17: (39, 1), 18: (39, 2), 19: (40, 4), 20: (41, 7), 21: (43, 8), 22: (43, 7), 23: (43, 6), 25: (43, 7), 27: (41, 8), 28: (40, 1), 29: (39, -1)}


def curls(T, p, art):
    top = PLAN[art]['bench']
    if at_pose(CLOTH, p) is None:                                             # the polishing cloth waits on the bench
        T.sprite(['.vvvv..', 'vvvVVVv'], 0, top + 1, RAG)
    for x, d, k in CURLS:
        up = HOP[(p + d) % 4] if NOTE[0] + 1 <= p <= NOTE[1] else 0
        T.sprite(CURL[k], x, top + 1 + d % 2 - up, GOLD)
    x, up = at_pose(ROVER, p)
    T.sprite(CURL['r'], x, top - up, GOLD)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    room(T, p, art)
    pegs(T, art)
    rack(T, p, art)
    lamp(T, p, art)
    man(T, p, art)
    dog(T, p, art)
    curls(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the first note')


if __name__ == '__main__':
    skies = {'the plum wall': [(y, pk.shade('in_greathall', s)) for y, s in ((0, .4), (12, .8), (25, 1.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
