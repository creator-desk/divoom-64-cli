"""country-cricket: a match on a dry country oval late on a summer afternoon, watched from folding chairs and the tray of a ute in the shade of a big gum; Australia, held for 2029, on a 64x64 LED panel.

The picture. More place than sport. From the foot of a great gum at the right edge the ground opens out: a straw oval with a little green left in it, a paler pitch, one whitewashed boundary line, a wire fence, a bleached paddock with sheep and a farm dam, a line of paddock trees and far blue hills. The near ground lies in the gum's shade: an old man with a mug and a woman
on folding chairs, a child on the tray of a blue-green ute beside an esky with a thermos on it. On the grass are a bowler, an umpire in a teal shirt, a batter in pads and helmet, somebody on the boundary, in the art a wicketkeeper as well, and two magpies that walk about as if they owned the place.

The story, once a loop (48 frames at 200 ms, on a three-frame beat). The bowler runs in and bowls short; the batter hooks it high. Every head follows it, over the cloud and over the fence, into the paddock. A puff of dust, the sheep look round, and the umpire lifts both arms for six. While the fielder climbs through the wire and hunts in the grass, a magpie struts up the ground
to the crease, looks the batter up and down and pecks at the pitch. The ball comes back and bounces beside the bird, which hops, inspects that too, and walks home.

How the loop closes. The ball that is thrown in is the ball that is bowled: the bowler picks it up, walks back past the umpire to the mark, turns and runs in again. The fielder comes back through the same gap in the wire, and the magpie walks home the way it came.

The ball. Two pixels square and dark cherry all the way, always against something pale: the pitch, the paddock, the lit cloud. On the face its flight stays left of column 9 as long as it is above row 28.

Light. The view is to the south-south-east in January, late in the afternoon: the sun is low in the west, off the picture at the right, so creams are lit from the right and every shadow runs to the left, about twice as long as whoever casts it. `cast` lays each sprite's own shadow on the grass.

Scale. The eye is about 3.5 m above the oval, on a bank, with a long lens. At the batter's end that gives about 4 px a metre on the face. The ground is drawn to that; whatever stands on it is larger. The batter is 12 rows (15 in the art) where 7 would be true, the bowler 11 where 5 would be, the fielder at the fence 8 where 3 would be; the magpies are 9 px long, bill included (10 in the art), where 2 would be, so that
they can be seen to walk (the bird is about 0.4 m long). The wicket is 5 rows by 5 columns, twice true size beside its pitch and about right beside the batter. The seated man is 17 rows, hat included, and close to us. The ute is 29 px long, a small one.
The length of the pitch is foreshortened: it runs away from us at about 35 degrees off the line of sight.

The cricket. The bat is held low and behind in the stance and lifted behind the shoulder as the ball comes; a hook is played with a level bat off the back foot and sends the ball behind the batter's leg side, which for a right-hander facing right is away from us. A ball over the boundary on the full is six, and the umpire signals it with both arms raised. The non-striker and the other fielders are left out.
The seated people are close to us at the right. No team, no badge, no lettering, no real ground.

The drawing. It is made with the gum and the sun at the left and turned round as a whole at the end, so the columns in the tables count from the right edge of the panel; River Red Gums, shown the day before, has its great trunk at the left.

The face. Horizon on row 30, twelve rows lower than in the art, clock and date on plain blue with the light text pair, the cloud in the left column behind the ball's flight. The art lifts the horizon, opens the oval, draws the batter and one magpie larger by hand and adds the wicketkeeper.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'country-cricket'
FRAMES, SPEED = 48, 200
META = {"title": "Country Cricket", "category": "creative",
        "description": "Late sun on a dry country oval at tea time, folding chairs and a ute in the shade of a big gum. A six sails over the fence and wakes the sheep, and a magpie inspects the pitch while a fielder hunts for the ball. "
                       "#australia #cricket #pixelart"}
# the series' text pairs: light for the violet top of a sunrise or sunset, storm, dusk and night; dark for morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- ground
    'au_sand': pk.make_ramp(['#402E54', '#725262', '#A67C6E', '#D0A67E', '#F0CF9E', '#FFF0CC']),
    'au_drygrass': pk.make_ramp(['#3A2C3C', '#6C5442', '#A6854C', '#D4B264', '#F0D690', '#FEF2C8']),
    # ---- plants
    'au_gum': pk.make_ramp(['#1C2636', '#36443E', '#5C6A4C', '#8A9266', '#BEBE8E', '#EEE8C4']),
    'au_gumbark': pk.make_ramp(['#342C4A', '#665468', '#A08482', '#CEB2A0', '#EED8BC', '#FFF6E0']),
    # ---- made things
    'au_timber': pk.make_ramp(['#1E1628', '#3E2C36', '#6A4A40', '#9A7054', '#CAA076', '#F0D4A6']),
    'au_oldboard': pk.make_ramp(['#22202E', '#423E48', '#6C6866', '#989286', '#C6BEAA', '#F2EAD2']),
    'au_iron': pk.make_ramp(['#1E2438', '#3E485A', '#6C7880', '#9CA4A0', '#CECAB6', '#F8EED2']),
    'au_canvas': pk.make_ramp(['#443C64', '#7C7288', '#B2A298', '#DCC8A8', '#F6E6C6', '#FFFAE6']),
    'au_glass': pk.make_ramp(['#101C36', '#22385A', '#426484', '#749AB0', '#B2CCCE', '#ECF4EA']),
    'au_lamp': pk.make_ramp(['#381A36', '#7A3638', '#C26C34', '#F2A648', '#FFD684', '#FFF5D6']),
    'au_paint_red': pk.make_ramp(['#340E2E', '#6E1A34', '#AC2E34', '#DC5040', '#F69470', '#FFD8B8']),
    'au_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'au_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'au_paint_rose': pk.make_ramp(['#42204C', '#82406A', '#C06882', '#E896A0', '#FAC4BC', '#FFEADC']),
    'au_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    # ---- living things
    'au_magpie': pk.make_ramp(['#0A0C20', '#181E3A', '#343E60', '#8088A0', '#D0D0D0', '#FCF8EC']),
    'au_dog': pk.make_ramp(['#22142A', '#502C30', '#8A5038', '#BC8052', '#E2B482', '#FAE4BC']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'au_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'au_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'au_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'au_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'au_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'au_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    # ---- new here
    'au_teasky': pk.make_ramp(['#2B5092', '#3E689C', '#86A4AE', '#DCC49C', '#FBCF86', '#FFEDBE']),
    'au_farhill': pk.make_ramp(['#2C3A70', '#4C5E92', '#7884A8', '#AAA6B0', '#DEC4AC', '#FDE4BA']),
    'au_outfield': pk.make_ramp(['#2A2442', '#4C3F4E', '#84704A', '#C09A50', '#E6C272', '#FDE9B2']),
    'au_pitch': pk.make_ramp(['#46385A', '#7A6470', '#AE927E', '#DABB90', '#F2DCB0', '#FFF6DC']),
    'au_scrub': pk.make_ramp(['#1E2A3C', '#304646', '#4C6450', '#74865A', '#A8A86C', '#E2D69A']),
    'au_utepaint': pk.make_ramp(['#142A48', '#1E5068', '#3A7E8C', '#74AAA6', '#B8D2BC', '#F2F4DC']),
    'au_couch': pk.make_ramp(['#262A44', '#464A4C', '#747444', '#A29650', '#D0C27C', '#F6EBBE']),
    'au_goldcloud': pk.make_ramp(['#5E5C92', '#8E80A8', '#C89CA2', '#F0BC94', '#FFDCA2', '#FFF3D0']),
})
FINE = ('au_teasky',)   # quarter steps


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

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version: rows and columns of the drawing. Everything is drawn with the gum and the sun at the left; `scene` turns the finished picture round, so column x is shown at 63 - x

# hor: the first row of the ground; fence: the row the far fence stands on; oval: the boundary's middle, half width and half height; shade: the row the gum's shade begins; pitch: the batter's wicket and the bowler's wicket
PLAN = {
    False: dict(hor=30, fence=35, oval=(33, 41.8, 43, 5.4), shade=48.0, pitch=((47, 44), (21, 40)), sky=[(0, 0.2), (12, 0.7), (23, 1.4), (26, 2.4), (30, 5.6)],
                hill=[(0, 24.6), (7, 23.6), (15, 25.4), (24, 26.8), (33, 25.6), (43, 25.0), (50, 26.4), (57, 25.6), (64, 27.0)],
                near=[(0, 28), (12, 27.4), (22, 28.4), (34, 28.6), (46, 27.6), (56, 28.6), (64, 28.0)],
                cloud=[(61.6, 9.6, 4.8, 4.2), (57.6, 14.0, 4.2, 3.8), (63.0, 15.5, 5.6, 5.0), (56.4, 20.8, 6.2, 4.2), (62.6, 21.4, 6.0, 5.4)],
                leaves=[(4, 2, 10, 4.6), (17, 0, 9, 3.4), (30, -1, 9, 2.8), (43, -1.6, 7, 2.4), (11, 8, 3.4, 3.8), (15, 13.4, 1.8, 3.0), (3, 11, 4, 3.4)]),
    True: dict(hor=18, fence=24, oval=(33, 36.2, 44, 10.2), shade=47.0, pitch=((49, 42), (24, 33)), sky=[(0, 0.6), (5, 1.6), (10, 3.4), (14, 5.2), (18, 7.0)],
               hill=[(0, 12.0), (7, 11.0), (14, 13.0), (22, 14.0), (31, 13.8), (40, 12.8), (49, 14.4), (57, 13.6), (64, 14.8)],
               near=[(0, 15.6), (12, 15), (22, 16.2), (34, 16.4), (46, 15.4), (56, 16.4), (64, 15.8)],
               cloud=[(52, 8.0, 8.6, 4.4), (43.6, 10.4, 6, 2.4), (60, 9.0, 6, 3.6), (56, 4.6, 5.2, 3.4)],
               leaves=[(4, 1, 11, 5), (18, 0, 9, 3.6), (30, -1.6, 7, 2.8), (12, 7, 3.6, 4), (17, 6.4, 2.0, 3.4), (2, 10, 4, 3.4)]),
}


def sky(T, art):
    P = PLAN[art]
    up = YY < P['hor']
    st = sky_steps(P['sky'], YY)
    T.put(up, 'au_teasky', whole(st, 4))
    # one heap of cloud, sunlit on its left and top, lilac below
    on, tone = np.zeros((N, N), bool), np.zeros((N, N))
    for x, y, a, b in P['cloud']:
        u, v = (XX + 0.5 - x) / a, (YY + 0.5 - y) / b
        r = np.hypot(u, np.where(v > 0, v * 1.5, v)) + 0.35 * (vn(XX, YY, 2.6, 21) - 0.5)
        here = r < 1
        tone = np.where(here, np.maximum(tone * 0.6, 6.6 - 1.7 * u - 2.1 * v), tone)
        on |= here
    on |= shifted(on, 1, 0) & shifted(on, -1, 0)
    tone = np.where(tone > 0, tone, 6.4)
    T.put(on & up, 'au_goldcloud', whole(np.clip(tone + 0.6, 3.6, 9.0), 2))


def hills(T, art):
    P = PLAN[art]
    up = YY < P['hor']
    top = curve(P['hill'], XX + 0.5)
    fold = vn(XX / 5.0 + YY / 4.0, YY / 7.0, 1.0, 31) - 0.5
    T.put(up & (YY + 0.5 > top), 'au_farhill', whole(3.3 + 1.2 * fold + 0.16 * (YY - top), 2))
    # a broken line of paddock trees at the hills' foot
    crown = curve(P['near'], XX + 0.5) + 2.0 * (vn(XX / 3.4, 0 * XX, 1.0, 33) - 0.35)
    on = up & (YY + 0.5 > crown)
    T.put(on, 'au_scrub', whole(4.6 - 0.9 * (YY - crown) + 1.6 * (vn(XX / 1.8, YY / 1.4, 1.0, 34) - 0.5), 2))


def pitch(art):
    """The pale strip between the wickets, and a little beyond each."""
    (x1, y1), (x0, y0) = PLAN[art]['pitch']
    dx, dy = (x1 - x0) * 0.07, (y1 - y0) * 0.07
    w0, w1 = 1.0, 1.5 if art else 1.2
    return poly([(x0 - dx, y0 - dy - w0 + 0.9), (x1 + dx, y1 + dy - w1 + 0.6), (x1 + dx - 3, y1 + dy + w1 + 0.9), (x0 - dx - 2, y0 - dy + w0 + 0.9)])


def shaded(art):
    """The shade of the great gum: its near edge is ragged, with patches of sun let through and loose leaf shadows beyond."""
    P = PLAN[art]
    edge = P['shade'] + 2.6 * (vn(XX / 7.0, 0 * XX, 1.0, 41) - 0.5) + 1.2 * (vn(XX / 2.4, 0 * XX, 1.0, 42) - 0.5) + 0.02 * XX
    on = YY + 0.5 > edge
    hole = (vn(XX / 3.6, YY / 1.5, 1.0, 43) > 0.80) & (YY < edge + 12) & ((XX > 46) | (YY > 59))
    loose = (vn(XX / 3.0, YY / 1.0, 1.0, 44) > 0.72) & (YY + 0.5 > edge - 2.4)
    return (on & ~hole) | loose


def grass(T, art):
    P = PLAN[art]
    d = YY - P['hor']
    # the paddock beyond the fence: bleached, streaked with taller stalks and a rosy bare patch or two
    T.put(d >= 0, 'au_drygrass', whole(6.4 - 0.12 * d + 1.5 * (vn(XX / 6.0, YY / 1.1, 1.0, 51) - 0.5), 2))
    T.put((d >= 0) & (YY < P['fence']) & (vn(XX / 5.0, YY / 1.3, 1.0, 52) > 0.76), 'au_pitch', whole(5.2 + 0 * XX, 2))
    # the oval: mown, a little greener, in broad soft patches
    big = vn(XX / 13.0, YY / 3.6, 1.0, 53) - 0.5
    fine = vn(XX / 3.2, YY / 1.0, 1.0, 54) - 0.5
    oval = YY > P['fence']
    T.put(oval, 'au_outfield', whole(6.0 + 1.6 * big + 1.0 * fine, 2))
    T.put(oval & (vn(XX / 11.0, YY / 3.0, 1.0, 55) + 0.3 * fine > 0.56), 'au_couch', whole(6.0 + 1.0 * fine, 2))      # where the hose reaches it is still a little green
    T.put(oval & (big + 0.5 * fine > 0.16), 'au_drygrass', whole(5.6 + 1.2 * fine, 2))
    T.put(pitch(art), 'au_pitch', whole(7.0 + 0.8 * fine, 2))
    x, y, a, b = P['oval']                                                   # the boundary: one whitewashed line, drawn column by column so that it never breaks
    far = b * np.sqrt(np.clip(1 - ((XX + 0.5 - x) / a) ** 2, 0, 1))
    T.put((YY == np.floor(y - far)) | (YY == np.floor(y + far)), 'au_cloth_white', 7.4)


def dam(T, art):
    """A farm dam in the paddock: a flat sliver of sky with a trodden rim."""
    P = PLAN[art]
    x, y, a, b = (13, P['hor'] + 1.6, 5.4, 1.0) if not art else (19, P['hor'] + 2.0, 6.0, 1.2)
    r = np.hypot((XX + 0.5 - x) / a, (YY + 0.5 - y) / b)
    T.put((r < 1.35) & (YY >= P['hor']), 'au_pitch', 4.0)
    T.put(r < 1, 'au_teasky', whole(4.0 + 1.0 * (YY - y), 4))


POSTS = {True: (9, 19, 29, 39, 47, 57), False: (9, 19, 29, 39, 57)}           # unevenly set, so that no post stands under a sheep or, on the face, against the batter's helmet


def fence(T, art):
    """The paddock fence: thin posts and two wires."""
    y = PLAN[art]['fence']
    off = np.min([np.abs(XX - x) for x in POSTS[art]], axis=0)                    # columns to the nearest post
    straw = T.isa('au_drygrass', 'au_pitch', 'au_teasky') & (off > 0)
    for x in POSTS[art]:
        T.put(box(x, y - 3, x, y), 'au_timber', 3.4 + 0.8 * (x % 3 == 0))
    T.lift(straw & (YY == y - 3), -1.6)
    T.lift(straw & (YY == y - 1) & (off > 1), -1.6)                          # the lower wire stops short of the posts: a post with a wire through it is a cross


def tree(T, art):
    """The great gum at the left edge: only its foot and lower trunk are in the picture, a limb and hanging sprays of leaves along the top."""
    lean = np.interp(YY, [0, 14, 40, 56, 63], [3.0, 4.2, 5.4, 6.4, 9.0]) + 0.7 * (vn(YY / 6.0, 0 * YY, 1.0, 61) - 0.5)
    on = (XX + 0.5 < lean)
    u = (XX + 0.5) / lean
    bark = 5.6 - 3.4 * u + 1.2 * (vn(XX / 1.5, YY / 7.0, 1.0, 62) - 0.5)
    T.put(on, 'au_gumbark', whole(bark, 2))
    strip = on & (vn(XX / 1.3 + 0.08 * YY, YY / 9.0, 1.0, 63) > 0.66)
    T.put(strip, 'au_timber', whole(3.6 - 1.0 * u, 2))
    rng = np.random.RandomState(7)
    P = PLAN[art]
    limb = np.interp(XX, [0, 8, 22, 40], [6.5, 4.0, 1.6, -1.0])
    T.put((np.abs(YY + 0.5 - limb) < 1.0 - 0.02 * XX) & (XX < 40), 'au_gumbark', whole(3.4 - 0.9 * (YY + 0.5 - limb), 2))
    for cx, cy, a, b in P['leaves']:
        for k in range(int(a * b * 1.5)):                                     # sickle leaves that hang: short strokes, the upper ones in the light
            r, t = np.sqrt(rng.rand()), rng.rand() * 2 * np.pi
            x, y = cx + a * r * np.cos(t), cy + b * r * np.sin(t)
            st = 2.6 - 0.5 * (y - cy) / b * 2 - 0.05 * (x - cx) + 1.6 * (rng.rand() - 0.5)
            s = rng.choice([-1, 0, 1])
            for j in range(3):
                T.dot(x + s * j * 0.5, y + j, 'au_gum', float(np.clip(st - 0.3 * j, 0.6, 3.8)))


# ---- the people and animals, drawn by hand in letters

def ink(skin, hat='au_canvas', hats=(7.6, 5.2), hair=('au_hair', 1.4)):
    """A player's letters: creams lit from the left (W, w, u), pads, gloves, bat, and this one's own skin and hat."""
    return {'W': ('au_cloth_white', 8.6), 'w': ('au_cloth_white', 6.4), 'u': ('au_cloth_white', 3.8), 'P': ('au_cloth_white', 9.6), 'p': ('au_cloth_white', 2.6), 'G': ('au_cloth_green', 5.0),
            'B': ('au_paint_cream', 6.0), 'b': ('au_timber', 6.6), 'K': ('au_cloth_white', 2.0), 'R': ('au_paint_red', 1.8), 'g': ('au_iron', 4.4), 'e': ('au_hair', 0.4),
            's': ('au_skin', skin + 1.0), 'S': ('au_skin', skin), 'h': hair, 't': (hat, hats[0]), 'T': (hat, hats[1])}


BATTER = {
    'stance': ['...TTT......',
               '.ttTTTT.....',
               '.gseSTT.....',
               '.gssS.......',
               '...WWww.....',
               '..WWWwwu....',
               '..WWGGuu....',
               '...wGGBu....',
               '..PPp.PBB...',
               '..PPp.PPBB..',
               '..PPp.PPpBB.',
               '.KKK..KKK...'],
    'lift': ['...TTT.....B',
             '.ttTTTT...BB',
             '.gseSTT..BB.',
             '.gssS...BB..',
             '...WWwwGG...',
             '..WWWwwGG...',
             '..WWwwuu....',
             '..WWwwuu....',
             '.PPp..PPp...',
             '.PPp..PPp...',
             '.PPp..PPp...',
             'KKK...KKK...'],
    'hit': ['.........TTT....',
            '.......ttTTTT...',
            'BB.....gseSTT...',
            'BBBB...gssS.....',
            '..BBBGGWWWww....',
            '....bGGWWWwwu...',
            '.........WWuu...',
            '........WWwuu...',
            '.......PPp.PPp..',
            '......PPp..PPp..',
            '......PPp...PPp.',
            '.....KKK....KKK.'],
    'follow': ['.BB.........',
               '.BBB........',
               '..BBB.TTT...',
               '...GGTTTTtt.',
               '...GGWTSesg.',
               '....WWWSssg.',
               '....WWWw....',
               '....WWwwu...',
               '....WWwuu...',
               '...PPp.PPp..',
               '..PPp..PPp..',
               '..PPp...PPp.',
               '..KKK...KKK.'],
    'watch': ['...TTT......',
              '..TTTTtt....',
              '...TTSesg...',
              '....SSsg....',
              '...WWww.....',
              '..WWWwwu....',
              '..WWWwwGG...',
              '...WWwu.B...',
              '..PPp.PPB...',
              '..PPp.PPBB..',
              '..PPp.PPBB..',
              '..KKK.KKBB..'],
    'look': ['...TTT......',
             '.ttTTTT.....',
             '.gsSTTT.....',
             '.gseS.......',
             '...WWww.....',
             '..WWWwwu....',
             '.GGWWwwu....',
             '.BB.WWuu....',
             '.BB.PPpPPp..',
             '.BB.PPpPPp..',
             '.BB.PPpPPp..',
             '.BB.KKKKKK..'],
}

BATTER_NEAR = {
    'stance': ['....TTTT.......',
               '...tTTTTT......',
               '.ttTTTTTT......',
               '..gseSSTT......',
               '..ggssSS.......',
               '...gssS........',
               '....WWWww......',
               '...WWWWwwu.....',
               '...WWWwwwu.....',
               '...WWwGGuuB....',
               '....wwGGuuBB...',
               '...PPPp.PPPBB..',
               '...PPPp.PPPpBB.',
               '...PPPp.PPPp.BB',
               '..KKKK..KKKK...'],
    'lift': ['....TTTT......B',
             '...tTTTTT....BB',
             '.ttTTTTTT...BB.',
             '..gseSSTT..BB..',
             '..ggssSS..BB...',
             '...gssS..GG....',
             '....WWWwwGG....',
             '...WWWWWwwu....',
             '...WWWwwwu.....',
             '...WWWwwuu.....',
             '...WWWwwuu.....',
             '..PPPp.PPPp....',
             '..PPPp..PPPp...',
             '.PPPp...PPPp...',
             'KKKK....KKKK...'],
    'hit': ['..........TTTT......',
            '.........tTTTTT.....',
            '........TTTTTTT.....',
            '..BB....gseSSTT.....',
            '..BBB...ggssSS......',
            '...BBB...gssS.......',
            '....BBBGG.WWWww.....',
            '......bGGWWWWwwu....',
            '.........wwWWwwu....',
            '..........WWWwuu....',
            '.........PPPwuPPp...',
            '........PPPp.PPPp...',
            '.......PPPp...PPPp..',
            '.......PPPp...PPPp..',
            '......KKKK....KKKK..'],
    'follow': ['.BB............',
               '.BBB...........',
               '..BBB.TTTT.....',
               '...BBTTTTTt....',
               '...GGTTTTTTtt..',
               '...GGTTSSesg...',
               '....wWSSssgg...',
               '....WWWSssg....',
               '....WWWWww.....',
               '....WWWWwwu....',
               '.....WWWwuu....',
               '....PPPpPPPp...',
               '...PPPp.PPPp...',
               '...PPPp..PPPp..',
               '..PPPp...PPPp..',
               '..KKKK...KKKK..'],
    'watch': ['...TTTT........',
              '..TTTTTt.......',
              '..TTTTTTtt.....',
              '..TTSSesg......',
              '...SSssgg......',
              '....Sssg.......',
              '...WWWww.......',
              '..WWWWwwu......',
              '..WWWWwwuGG....',
              '..WWWwwuuGG....',
              '...WWwwu..B....',
              '..PPPpPPPpBB...',
              '..PPPpPPPpBB...',
              '..PPPpPPPpBB...',
              '..KKKKKKKKBB...'],
    'look': ['....TTTT.......',
             '...tTTTTT......',
             '.ttTTTTTT......',
             '..gsSSSTT......',
             '..gseSSS.......',
             '...gssS........',
             '....WWWww......',
             '...WWWWwwu.....',
             '.GGWWWwwwu.....',
             '.GG.WWwwuu.....',
             '.BB..WWwuu.....',
             '.BB.PPPpPPPp...',
             '.BB.PPPpPPPp...',
             '.BB.PPPpPPPp...',
             '.BB.KKKKKKKK...'],
}
KEEPER = {
    'crouch': ['..ttTT.',
               '.ttttTT',
               '..seSS.',
               '..sSS..',
               '..WWww.',
               'GGWuwwu',
               'GGuWwuu',
               '.PPpPPp',
               '.KK.KK.'],
    'up': ['..tttT.',
           '.ttttTs',
           '..SSSes',
           '...SSs.',
           '..WWww.',
           '.WWWwwu',
           'W.WWwwu',
           'GPPpPPG',
           '.PPpPPp',
           '.KK.KK.'],
}
BOWLER = {
    'run1': ['...ttt....',
             '.tttttTT..',
             '..hSSes...',
             '...SSs....',
             '..WWww.R..',
             '.WWWwwuS..',
             'S.WWwuS...',
             '.SWWwu....',
             '..WWwuu...',
             '.WW...uu..',
             '.K.....KK.'],
    'run2': ['...ttt....',
             '.tttttTT..',
             '..hSSes...',
             '...SSs....',
             '..WWww....',
             '.WWwwwu...',
             'S.WWwu.SSR',
             'S.WWwu....',
             '..uWWw....',
             '.uu.WW....',
             '.K..KK....'],
    'bowl': ['.......R..',
             '.......S..',
             '..ttt..S..',
             'tttttT.w..',
             '.hSSesWw..',
             '..SSsWWw..',
             '.WWWWWw...',
             'S..WWwu...',
             'S..WWwu...',
             '...WWwuu..',
             '..WW...uu.',
             '.WW.....u.',
             'KK......KK'],
    'follow': ['....ttt...',
               '..tttttTT.',
               '...hSSes..',
               '..WWSSs...',
               '.WWWWw....',
               '.WWWwwS...',
               '.WWwu..S..',
               '..WWuu....',
               '.WW..uu...',
               '.KK...KK..'],
    'stand': ['...ttt....',
              '.tttttTT..',
              '..hSSes...',
              '...SSs....',
              '..WWWww...',
              '.WWWWwwu..',
              'S.WWWwu.S.',
              '.SWWWwuS..',
              '..WW.uu...',
              '..WW.uu...',
              '..KK.KK...'],
    'up': ['..ttt.T...',
           '.ttttTs...',
           '.thSSes...',
           '...SSs....',
           '..WWWww...',
           '.WWWWwwu..',
           'S.WWWwu.S.',
           '.SWWWwuS..',
           '..WW.uu...',
           '..WW.uu...',
           '..KK.KK...'],
    'bend': ['..WWWttt..',
             '.WWWWttTT.',
             '.WWWwwSe..',
             '.WWwuw.s..',
             '..WWu.S...',
             '..WWuu.S..',
             '..WW.uuS..',
             '..KK.KKR..'],
    'walk1': ['...ttt....',
              '.tttttTT..',
              '..hSSes...',
              '...SSs....',
              '..WWww.R..',
              '.WWWwwuS..',
              'S.WWwuS...',
              '.SWWwu....',
              '..WW.uu...',
              '.WW..uu...',
              '.KK...KK..'],
    'walk2': ['...ttt....',
              '.tttttTT..',
              '..hSSes...',
              '...SSs....',
              '..WWww....',
              '.WWwwwu...',
              'S.WWwu.SSR',
              'S.WWwu....',
              '...WWu....',
              '...WWu....',
              '...KKK....'],
}

UMPIRE = {
    'stand': ['...ttt...',
              '.tttttTT.',
              '..SSes...',
              '...Sss...',
              '..BBBb...',
              '.BBBBbb..',
              'B.BBBb.b.',
              'B.DDDd.b.',
              '.SDD.ddS.',
              '..DD.dd..',
              '..KK.KK..'],
    'mid': ['....ttt....',
            '..tttttTT..',
            '...SSes....',
            'S...Sss...S',
            'B.BBBBbbb.b',
            'BBBBBBbbbbb',
            '.B.BBBb..b.',
            '...DDDd....',
            '...DD.dd...',
            '...DD.dd...',
            '...KK.KK...'],
    'vee': ['....ttt....',
            'S..ttttt..S',
            'B..SSes...b',
            '.B..Sss..b.',
            '..BBBBbbb..',
            '...BBBb....',
            '...BBBb....',
            '...DDDd....',
            '...DD.dd...',
            '...DD.dd...',
            '...KK.KK...'],
    'six': ['.S..ttt..S.',
            '.B.ttttt.b.',
            '..BSSes.b..',
            '..B.Sss.b..',
            '...BBBbb...',
            '...BBBb....',
            '...BBBb....',
            '...DDDd....',
            '...DD.dd...',
            '...DD.dd...',
            '...KK.KK...'],
}

FIELDER = {
    'stand': ['..ttt..',
              '.ttttT.',
              '.SSes..',
              '..WWw..',
              '.WWWwu.',
              'W.WWu.u',
              'S.W.u.S',
              '..K.K..'],
    'run1': ['...ttt.',
             '..ttttT',
             '..SSes.',
             '..WWw.S',
             'SWWWuuS',
             'S.WWu..',
             '.W...u.',
             'K....K.'],
    'run2': ['...ttt.',
             '..ttttT',
             '..SSes.',
             '..WWw..',
             '.WWWuuS',
             'S.WWu.S',
             'Su.W...',
             '.K.K...'],
    'climb': ['......ttt',
              '..WWWtttT',
              '.WWWwwSe.',
              '.WWu.w...',
              '.WW..S...',
              '.K....S..'],
    'over': ['......ttt',
             '..WWWtttT',
             '..WWwwSe.',
             '..W.u.S..',
             '.W..u.S..',
             'K...K....'],
    'hunt1': ['..WWttt',
              '.WWWttT',
              '.WWwSe.',
              '.W.u.S.',
              '.K.K.S.'],
    'hunt2': ['.ttWW..',
              'tttWWw.',
              '.eSwwu.',
              '.S.W.u.',
              '.S.K.K.'],
    'puzzled': ['..ttt..',
                '.ttttT.',
                '.SSes..',
                'S.WWw.S',
                'SWWWwuS',
                '..WWu..',
                '..W.u..',
                '..K.K..'],
    'found': ['R......',
              'S.ttt..',
              'Stttt..',
              '.WseSh.',
              '.WWWw..',
              '..WWwu.',
              '..WWu.S',
              '..W.u.S',
              '..K.K..'],
    'throw': ['...ttt..',
              '..ttttT.',
              'S..seSh.',
              '.SWWWw..',
              '...WWwu.',
              '...WWu.S',
              '..W..u.S',
              '.K....K.'],
}

SHEEP = {
    'graze': ['...WWw..',
              '.WWWWWw.',
              'fwwwwwuu',
              'f.k..k..'],
    'look': ['.ff.....',
             'fFF.WWw.',
             '.FFWWWWw',
             '..wwwwuu',
             '..k..k..'],
}

MAGPIE = {
    'stand': ['.....kk..',
              '....kkkbb',
              '.kkWWk...',
              '.kkWkkk..',
              'kWkkkk...',
              '...l.l...',
              '...l.l...'],
    'walk': ['.....kk..',
             '....kkkbb',
             '.kkWWk...',
             '.kkWkkk..',
             'kWkkkk...',
             '...l.l...',
             '..l...l..'],
    'peck': ['.k.......',
             '.Wkk.....',
             '..kkkWW..',
             '..kkkkWk.',
             '..kkkkkkk',
             '..l.l...b',
             '..l.l...b'],
    'up': ['.......b.',
           '....kkb..',
           '....kkk..',
           '.kkWWk...',
           '.kkWkkk..',
           'kWkkkk...',
           '...l.l...',
           '...l.l...'],
    'hop': ['.....kk..',
            'k...kkkbb',
            'kkkWWk...',
            '.kkWkkk..',
            '.Wkkkk...',
            '...l.l...',
            '.........'],
}
MAGPIE_NEAR = {
    'stand': ['......kk..',
              '.....kkkbb',
              '.....kkk..',
              '..kkWWk...',
              '.kkkWWkk..',
              '.kkkkkkk..',
              'kWkkkk....',
              '...l.l....',
              '...l.l....'],
    'walk': ['......kk..',
             '.....kkkbb',
             '.....kkk..',
             '..kkWWk...',
             '.kkkWWkk..',
             '.kkkkkkk..',
             'kWkkkk....',
             '...l.l....',
             '..l...l...'],
    'peck': ['k.........',
             'kWk.......',
             '.Wkkk.....',
             '..kkkkWW..',
             '..kkkkkWW.',
             '..kkkkkWkk',
             '...kkkkkkk',
             '...l.l...b',
             '...l.l...b'],
    'up': ['........b.',
           '.....kkb..',
           '.....kkk..',
           '.....kkk..',
           '..kkWWk...',
           '.kkkWWkk..',
           '.kkkkkkk..',
           'kWkkkk....',
           '...l.l....',
           '...l.l....'],
    'hop': ['......kk..',
            '.....kkkbb',
            'k....kkk..',
            'kkkkWWk...',
            '.kkkWWkk..',
            '.kkkkkkk..',
            '.Wkkkk....',
            '...l.l....',
            '..........'],
}
FEATHERS = {'k': ('au_magpie', 0.8), 'W': ('au_magpie', 9.2), 'b': ('au_magpie', 7.0), 'l': ('au_magpie', 1.4)}
WOOL = {'W': ('au_canvas', 8.0), 'w': ('au_canvas', 6.0), 'u': ('au_canvas', 3.4), 'f': ('au_hair', 2.0), 'F': ('au_hair', 3.6), 'k': ('au_hair', 1.8)}

MAN = {
    'level': ['...ttttt......',
              '...tttttt.....',
              '.TTTTTTTTTT...',
              '...aSSSSS.....',
              '...aSSSeSs....',
              '...aSSSSS.....',
              '...aaSSaa.....',
              '....Saaa......'],
    'mid': ['...tttt.......',
            '..tttttTTTT...',
            '.TTTTTTSS.....',
            '...aSSSSS.....',
            '...aSSSeSs....',
            '...aSSSSS.....',
            '...aaSSaa.....',
            '....Saaa......'],
    'up': ['..ttt...TT....',
           '.ttttTTT......',
           '..tTTSSS......',
           '.TTaSSeSs.....',
           '...aSSSS......',
           '...aSSaa......',
           '...aaaa.......',
           '.....SS.......'],
    'body': ['.q.BBAbb......',
             '.qBBBAbbb.....',
             '.qBBBAAbb.mm..',
             '.qBBBBAASSmm..',
             '.qDDDDDDDD....',
             '.qqqqqqDDDD...',
             '.q.....qDDd...',
             '.q.....q.Dd...',
             '.q.....q.KKK..'],
    'toast': ['.q.BBAbb..mm..',
              '.qBBBAAbb.mm..',
              '.qBBBBAAASS...',
              '.qBBBBBb......',
              '.qDDDDDDDD....',
              '.qqqqqqDDDD...',
              '.q.....qDDd...',
              '.q.....q.Dd...',
              '.q.....q.KKK..'],
}
WOMAN = {
    'level': ['....hhhhh.....',
              '.hhhhhhhhh....',
              '.hhhhhSSSS....',
              '.hh.hhSSeS....',
              '....hhSSSSs...',
              '.....hSSmS....'],
    'mid': ['...hhhhh......',
            'hhhhhhhhh.....',
            'hhhhhSSSS.....',
            'hh.hhSSeS.....',
            '...hhSSSSs....',
            '....hSSmS.....'],
    'up': ['...hhhhh......',
           '.hhhhSSSS.....',
           '.hhhhSSeS.....',
           '.hh.hSSSSs....',
           '.hh.hSSmS.....',
           '.....SS.......'],
    'body': ['.....SS.......',
             '.q.BBBbb......',
             '.qBBBBBbb.....',
             '.qBBBSBbb.....',
             '.qBBBSSSSS....',
             '.qDDDDDDDD....',
             '.qqqqqqDDDD...',
             '.q.....qDDd...',
             '.q.....q.Dd...',
             '.q.....q.KKK..'],
}
WOMAN['clap'] = WOMAN['body'][:2] + ['.qBBBBBbb.SS..',
                                     '.qBBBBSSSSS...',
                                     '.qBBBBB.......'] + WOMAN['body'][5:]
KID = {
    'level': ['..hhhh...',
              '.hhhhhh..',
              '.hhSSSS..',
              '.hSeSeS..',
              '..SSSSs..'],
    'up': ['..hhhh...',
           '.hhhSSS..',
           '.hhSSeSs.',
           '.hhSSSS..',
           '...SSS...'],
    'body': ['..YYYy...',
             '.YYYYyy..',
             'Y.YYYy.y.',
             '.SDDDDS..',
             '..DS.DS..',
             '..SS.SS..',
             '..KK.KK..'],
}

KID['point'] = ['..YYYy...', '.YYYYy...', 'Y.YYYy...', '.SDDDDd..'] + KID['body'][4:]           # one hand on the knee, the other arm is drawn over it in scene()

ESKY = ['....mm',
        '....gG',
        '....gG',
        'cccccc',
        'cccccc',
        'CCCCCC',
        'CCCCCC']
UTE = ['...............RRRRRRr........',
       '..............RggRgggr........',
       '.............cRggRggggr.......',
       '.............cRggRggggr.......',
       '.............cRRRRRRRRRRRRRR..',
       'oooooooooooooORRRRRnRRRRRRRRl.',
       'vVVVVVVVVVVVVORRRRRRRRrkkkRRR.',
       'vVVVVVVVVVVVVOrrrrrrrrkkkkkrr.',
       'vVvVVVVVVVvVVOrrrrrrrrkkKkkxx.',
       '.......kkkkk..........kkkkk...',
       '.......kkKkk...........kkk....',
       '.......kkkkk..................',
       '........kkk...................']


LEG = {
    'BATTER': ink(8.0, 'au_denim', (3.4, 1.8)),
    'BATTER_NEAR': ink(8.0, 'au_denim', (3.4, 1.8)),
    'KEEPER': ink(5.2, 'au_canvas', (8.0, 5.0)),
    'BOWLER': ink(3.6, 'au_canvas', (8.0, 5.0), ('au_skin', 2.4)),
    'FIELDER': ink(2.6, 'au_canvas', (8.0, 5.0), ('au_skin', 1.8)),
    'UMPIRE': dict(ink(7.6, 'au_canvas', (8.6, 5.6), ('au_hair', 8.6)), B=('au_cloth_teal', 4.6), b=('au_cloth_teal', 2.8), D=('au_denim', 2.2), d=('au_denim', 1.0), K=('au_hair', 1.0)),
    'SHEEP': WOOL, 'MAGPIE': FEATHERS, 'MAGPIE_NEAR': FEATHERS,
    'MAN': {'t': ('au_sand', 5.4), 'T': ('au_sand', 3.4), 'a': ('au_hair', 8.4), 'S': ('au_skin', 2.8), 's': ('au_skin', 4.2), 'e': ('au_hair', 0.0), 'B': ('au_paint_yellow', 3.6), 'b': ('au_paint_yellow', 2.6), 'A': ('au_paint_yellow', 5.4),
            'q': ('au_paint_red', 2.6), 'm': ('au_canvas', 7.0), 'D': ('au_denim', 4.6), 'd': ('au_denim', 3.2), 'K': ('au_timber', 2.2)},
    'WOMAN': {'h': ('au_hair', 1.2), 'S': ('au_skin', 6.4), 's': ('au_skin', 7.4), 'm': ('au_skin', 5.0), 'e': ('au_hair', 0.0), 'B': ('au_paint_rose', 4.6), 'b': ('au_paint_rose', 3.4),
              'q': ('au_paint_blue', 3.6), 'D': ('au_canvas', 4.6), 'd': ('au_canvas', 3.2), 'K': ('au_paint_red', 3.6)},
    'KID': {'h': ('au_dog', 4.4), 'S': ('au_skin', 7.6), 's': ('au_skin', 8.6), 'e': ('au_hair', 0.4), 'Y': ('au_cloth_green', 4.8), 'y': ('au_cloth_green', 3.6), 'D': ('au_denim', 3.6), 'd': ('au_denim', 2.4), 'K': ('au_paint_red', 4.0)},
    'ESKY': {'c': ('au_canvas', 5.4), 'C': ('au_paint_blue', 4.0), 'g': ('au_iron', 7.0), 'G': ('au_iron', 4.6), 'm': ('au_paint_red', 4.4)},
    'UTE': {'R': ('au_utepaint', 4.2), 'r': ('au_utepaint', 2.8), 'g': ('au_glass', 4.6), 'c': ('au_iron', 2.6), 'o': ('au_oldboard', 4.8), 'O': ('au_iron', 1.6), 'v': ('au_utepaint', 2.0), 'V': ('au_utepaint', 3.2),
            'n': ('au_utepaint', 2.2), 'l': ('au_lamp', 7.0), 'k': ('au_hair', 0.8), 'K': ('au_iron', 5.0), 'x': ('au_iron', 3.4)},
}


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        hills(T, art)
        grass(T, art)
        dam(T, art)
        s = shaded(art) & (YY > PLAN[art]['fence'])
        T.step[s] = np.where(T.isa('au_outfield', 'au_couch')[s], 0.42 * T.step[s] - 0.1, 0.42 * T.step[s] - 0.3)
        T.name[s & T.isa('au_drygrass', 'au_couch')] = T.index('au_outfield')
        tree(T, art)
        _STILL[art] = T
    return _STILL[art]


def put(T, who, kind, x, foot, flip=False, shade=0.0, legend=None):
    """One figure standing on row `foot`, with its long shadow on the grass to the right. When it is turned round its lit and shaded letters change places, so the sun stays at the left."""
    leg = dict(legend or LEG[who])
    rows = globals()[who][kind] if isinstance(kind, str) else kind
    if flip and who != 'SHEEP':
        for a, b in (('W', 'u'), ('t', 'T')):
            if a in leg and b in leg:
                leg[a], leg[b] = leg[b], leg[a]
    if shade:
        cast(T, rows, x, foot, flip, shade)
    return T.sprite(rows, x, foot, leg, flip)


def cast(T, rows, x, foot, flip, by):
    """The shadow of a sprite laid on the ground: each row lies 1.9 columns farther to the right for each row of height, and slightly away from us."""
    on = np.zeros((N, N), bool)
    for j, row in enumerate(rows):
        up = len(rows) - 1 - j
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch not in '.R':
                for d, e in ((0, 0), (1, 0), (0, 1), (1, 1)):
                    q, r = int(round(x + i + 1.9 * up + d)), int(round(foot - 0.13 * up)) - e * (len(rows) > 9)
                    if 0 <= q < N and 0 <= r < N:
                        on[r, q] = True
    on &= T.isa('au_outfield', 'au_couch', 'au_drygrass', 'au_pitch') & (T.step > 4.2)
    T.lift(on, -by)


SPOT = {False: dict(bat=(40, 44), umpire=(15, 40), bowl=42, stumps=((51, 43), (25, 40)), fielder=(56, 38), hunt=34, sheep=[(48, 33), (31, 32)], bird=(46, 24, 32), other=(55, 46), man=(6, 63), woman=(19, 63), ute=(34, 62)),
        True: dict(bat=(37, 42), umpire=(13, 33), bowl=35, stumps=((52, 41), (24, 33)), fielder=(56, 27), hunt=23, sheep=[(48, 22), (31, 22)], bird=(45, 20, 28), other=(7, 43), man=(6, 63), woman=(19, 63), ute=(34, 62))}

BATS = {p: 'watch' for p in range(BEATS)}
BATS.update({0: 'stance', 1: 'stance', 2: 'stance', 3: 'lift', 4: 'hit', 5: 'follow', 6: 'follow'})
BATS.update({p: 'look' for p in range(13, 22)})
BATS.update({p: 'stance' for p in range(28, 32)})
RUN = {0: (5, 'run1', 0), 1: (13, 'run2', 0), 2: (20, 'bowl', 0), 3: (25, 'follow', 0), 4: (25, 'stand', 0), 24: (24, 'bend', 0), 25: (24, 'stand', 0), 26: (21, 'walk1', 1), 27: (17, 'walk2', 1), 28: (13, 'walk1', 1), 29: (9, 'walk2', 1), 30: (6, 'walk1', 1), 31: (5, 'stand', 0)}
RUN.update({p: (25, 'up', 0) for p in range(6, 13)})
RUN.update({p: (25, 'stand', 0) for p in list(range(13, 24)) + [5]})
SIGNAL = {12: 'mid', 13: 'vee', 18: 'vee', 19: 'mid'}
SIGNAL.update({p: 'six' for p in range(14, 18)})
OUT = {10: (55, 0, 'run2'), 11: (54, 0, 'run1'), 12: (54, 0, 'climb'), 13: (54, 1, 'over'), 14: (55, 1, 'hunt1'), 15: (55, 1, 'hunt2'), 16: (55, 1, 'puzzled'), 17: (55, 1, 'hunt1'), 18: (56, 1, 'found'), 19: (55, 1, 'throw'),
       20: (56, 1, 'stand'), 21: (54, 1, 'over'), 22: (54, 0, 'climb'), 23: (55, 0, 'run2')}
# the magpie: how far it has walked from its own patch (0) to the crease (1), and its drawing
STRUT = {p: (0.0, 'stand') for p in range(BEATS)}
STRUT.update({1: (0.0, 'peck'), 2: (0.0, 'peck'), 4: (0.0, 'peck'), 7: (0.12, 'walk'), 8: (0.3, 'stand'), 9: (0.45, 'walk'), 10: (0.62, 'stand'), 11: (0.8, 'walk'), 12: (0.9, 'stand'), 13: (1.0, 'stand'), 14: (1.0, 'up'), 15: (1.0, 'up'), 16: (1.0, 'peck'),
              17: (1.0, 'stand'), 18: (1.0, 'peck'), 19: (1.0, 'up'), 20: (1.0, 'stand'), 21: (1.0, 'stand'), 22: (1.15, 'hop'), 23: (1.1, 'stand'), 24: (1.1, 'peck'), 25: (1.1, 'up'), 26: (0.85, 'walk'), 27: (0.7, 'stand'), 28: (0.5, 'walk'), 29: (0.35, 'stand'), 30: (0.15, 'walk')})
FLIGHT = {False: {3: (35, 40), 4: (37, 34), 5: (46, 31), 6: (56, 21), 7: (59, 14), 8: (60, 9), 9: (61, 8), 10: (61, 14), 11: (61, 23), 20: (49, 30), 21: (39, 34), 22: (32, 43), 23: (31, 42)},
          True: {3: (33, 35), 4: (34, 28), 5: (43, 20), 6: (49, 11), 7: (53, 6), 8: (56, 4), 9: (58, 5), 10: (59, 9), 11: (60, 16), 20: (49, 21), 21: (39, 26), 22: (32, 36), 23: (31, 35)}}
PECKS = (3, 9, 10, 20, 21, 27)                                              # the second magpie minds its own business
LAND = {False: (60, 33), True: (60, 22)}


def wicket(T, x, foot, near):
    """Three stumps and their bails: the near one with grass between the stumps, the far one closed up by distance."""
    if near:
        for i in (0, 2, 4):
            T.put(box(x + i, foot - 3, x + i, foot), 'au_paint_cream', 7.6 if i < 4 else 5.0)
        T.put(box(x, foot - 4, x + 4, foot - 4), 'au_paint_cream', 6.4)
    else:
        for i, st in enumerate((7.6, 3.4, 6.4)):
            T.put(box(x + i, foot - 3, x + i, foot), 'au_paint_cream', st)


def ball(T, x, y):
    T.put(box(x, y, x + 1, y + 1), 'au_paint_red', 1.4)


def scene(p, art):
    S = SPOT[art]
    T = still(art).copy()
    x, foot = LAND[art]
    # the paddock
    for i, (sx, sf) in enumerate(S['sheep']):
        awake = 12 + i <= p < 21 + i
        put(T, 'SHEEP', 'look' if awake else 'graze', sx, sf, flip=awake, shade=1.6)
    fx, away, kind = OUT.get(p, (56, 0, 'stand'))
    if away:
        put(T, 'FIELDER', kind, fx, S['hunt'], shade=1.6)
    if 12 <= p < 15:
        for dx, dy, st in {12: [(0, 0, 8), (1, 0, 9), (0, -1, 8), (1, -2, 7), (-1, -1, 7), (2, -1, 7)], 13: [(-1, -2, 7), (1, -3, 7), (2, -1, 7.4)], 14: [(-1, -3, 6.6), (2, -3, 6.6)]}[p]:
            T.dot(x + dx, foot + dy, 'au_drygrass', st)
    front = T.copy()
    fence(front, art)
    T = front
    if not away:
        put(T, 'FIELDER', kind, fx, S['fielder'][1] - (2 if 11 <= p <= 12 or p == 22 else 0), shade=2.5)
    # the middle
    ux, uf = S['umpire']
    sign = SIGNAL.get(p, 'stand')
    put(T, 'UMPIRE', sign, ux - (sign != 'stand'), uf, shade=2.5)
    (x1, y1), (x0, y0) = S['stumps']
    wicket(T, x0, y0, False)
    wicket(T, x1, y1, True)
    kind = BATS[p]
    if art:
        put(T, 'KEEPER', 'crouch' if p < 5 or p > 28 else 'up', 57, 41, shade=2.5)
    put(T, 'BATTER_NEAR' if art else 'BATTER', kind, S['bat'][0] - (5 if kind == 'hit' else 0), S['bat'][1], shade=2.5)
    if p in FLIGHT[art]:
        ball(T, *FLIGHT[art][p])
    bx, kind, back = RUN[p]
    put(T, 'BOWLER', kind, bx, S['bowl'], back, shade=2.5)
    far, kind = STRUT[p]
    row, home, crease = S['bird']
    put(T, 'MAGPIE_NEAR' if art else 'MAGPIE', kind, home + round(far * (crease - home)), row, 25 < p < 31, shade=2.5)
    ox, of = S['other']
    put(T, 'MAGPIE', 'peck' if p in PECKS else 'stand', ox, of, shade=2.5)
    # the shade: chairs, the ute, the child on its tray
    head = 'up' if 7 <= p < 11 else 'mid' if p in (6, 11, 12) else 'level'
    late = 'up' if 8 <= p < 12 else 'mid' if p in (7, 12, 13) else 'level'
    put(T, 'MAN', MAN[head] + MAN['toast' if 14 <= p < 19 else 'body'], *S['man'])
    put(T, 'WOMAN', WOMAN[late] + WOMAN['clap' if 13 <= p < 19 else 'body'], *S['woman'])
    vx, vf = S['ute']
    put(T, 'UTE', UTE, vx, vf)
    put(T, 'ESKY', ESKY, vx + 7, vf - 8)
    put(T, 'KID', KID['up' if 6 <= p < 12 else 'level'] + KID['point' if 7 <= p < 12 else 'body'], vx - 1, vf - 4)
    if 7 <= p < 12:                                                       # the child points after the ball
        for dx, dy, name, st in ((6, -6, 'au_cloth_green', 3.6), (7, -7, 'au_cloth_green', 3.6), (8, -7, 'au_cloth_green', 3.6), (9, -8, 'au_skin', 8.4)):
            T.dot(vx - 1 + dx, vf - 4 + dy, name, st)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im[:, ::-1]                                                    # drawn with the gum at the left, shown with it at the right


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'match')


if __name__ == '__main__':
    skies = {'late': [(y, pk.shade('au_teasky', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
