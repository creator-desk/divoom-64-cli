"""harbour-bridge-dawn: a tall cable-stayed bridge with two diamond towers crosses Charleston harbour at dawn, a tugboat below, gulls, joggers on the walkway; South Carolina, on a 64x64 LED panel.

The picture. Charleston harbour at dawn, seen from a waterfront balcony on the Charleston side, about 12 m above the water, looking east-north-east up the harbour. The harbour bridge crosses
from left to right at an angle: its near tower on the left, its far tower smaller on the right, each a tall diamond frame of pale concrete (two legs rising from one pier in the water, spreading
past the deck and meeting high above it, a single shaft on top), with fans of fine stays from each tower's head to the deck in two planes, evenly spaced along it. The deck is level; seen from
below and at an angle it runs as one straight line, nearest at the left edge. The sun is just under the horizon behind the far tower, off the panel to the right: the sky goes from mauve high up
through rose to gold low on the right, and the first light catches the towers' heads and the stays' upper ends. The harbour mirrors the sky, broken by slow ripples, a gold path of light under the
glow and the towers' long soft reflections; the far shore is a low dark line of trees. No fort or island battery is in view: they lie behind the camera, out toward the harbour mouth.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A small tug holds against the tide below the bridge, its bow wave and soft wake streaming past; two joggers run along
the walkway on the near side span toward the towers, one after the other at unlike gaps, passing behind the near tower's leg; two gulls wheel slowly under the main span and one above it.

The face. The sky holds the clock; the whole bridge stays below row 27 and the tug and gulls move only below row 28.

Scale (a person 1.7 m; the tug 27 m; a laughing gull 1.0 m across the wings; the towers 175 m tall, the main span 471 m, the deck 57 m above the water; the diamond 48 m across at its widest,
75 m up; the legs meet 128 m up). One pinhole camera per version at the same place, the eye 12 m above the water. Art: f = 132 px a metre at 1 m, horizon on row 45; the near tower 529 m away
(0.25 px a metre: 44 rows from water to top), the far tower 937 m (0.14: 25 rows); the tug 250 m (0.53: 14 px long), the gulls 25-60 m (6-8 px across). Face: f = 78, horizon on row 52: the
near tower 26 rows, the far one 15. The joggers run on the side span 300-420 m away, where a person is under a pixel tall at true scale: they are drawn 3-4 rows tall, a few times true size, so
that they read as people at all (the plan names them).

Ramps (sc_*) copied from the series' opener (rainbow_row_morning.py on southcarolina-a); added here: sc_bridge_concrete (the towers, deck and piers: cool blue-grey in shade, peach where the first
light reaches) and sc_bridge_cable (the stays)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'harbour-bridge-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "Harbour Bridge", "category": "creative",
        "description": "Charleston's harbour bridge at dawn: two diamond towers and their fans of cables over the harbour, rose and gold light, a tug holding below, gulls wheeling and joggers on "
                       "the walkway. #southcarolina #charleston #pixelart"}
# the series' text pairs: dark for pale day and sunrise skies, light for dusk, firelight, lamplight and night
TEXT = ('#0A1A48', '#561028')
TEXT_LIGHT = ('#FFF6EA', '#FFD27A')

pk.register_ramps({
    # ---- skies
    # sunrise looking toward the sun: night blue (0-1), mauve (2-3), rose (4-6), peach (7-8), cream gold (9-10)
    'sc_dawn': pk.make_ramp(['#2C2E5C', '#5E5486', '#A86E92', '#E8949A', '#FCC09E', '#FFEACC']),
    # the western sky at sunrise, away from the sun: hazy blue (0-2), lilac (3-5), rose (6-7), peach cream (8-10)
    'sc_dawn_west': pk.make_ramp(['#4A5A8E', '#7E8CBA', '#B2AED2', '#E0BCCC', '#F8D2C4', '#FFF0E2']),
    # soft hazy November blue, never hard cyan: deep (0-2), blue (3-5), pale haze (6-10)
    'sc_day': pk.make_ramp(['#22406E', '#3A64A0', '#5E8AC0', '#8EB0D6', '#C0D4E6', '#EEF2EE']),
    # low gold afternoon sky, the set's one light: dusk blue (0-1), lilac grey (2-3), apricot (4-5), honey gold (6-8), pale (9-10)
    'sc_honey': pk.make_ramp(['#3A3660', '#76647A', '#C08C6A', '#EAB466', '#FAD68A', '#FFF2CC']),
    # sunset coral and salmon: violet (0-1), plum (2-3), coral (4-6), salmon (7-8), pale gold (9-10)
    'sc_coral': pk.make_ramp(['#2E2050', '#6A3460', '#B4505E', '#EC7660', '#FCA882', '#FFDDB8']),
    # coral at the horizon to violet-blue overhead: night (0-1), violet blue (2-4), mauve (5-6), coral (8-10)
    'sc_dusk': pk.make_ramp(['#0E1030', '#221E52', '#3E3470', '#704C80', '#BA6A7A', '#F0A07A']),
    # night sky over lamps and fires: ink (0-2), night blue (3-5), stars (8-10)
    'sc_night': pk.make_ramp(['#060A1C', '#0E1434', '#1C2656', '#344274', '#7A88B2', '#EEF0FA']),
    # ---- water
    # tidal creek and harbour blue, slate in shade
    'sc_tidal': pk.make_ramp(['#0C1828', '#183048', '#2A4C6C', '#466E8E', '#7E9CB6', '#C6D6E0']),
    # the Atlantic's green-grey, greener toward the pier
    'sc_sea': pk.make_ramp(['#0C1A1C', '#1A3434', '#2C5250', '#4A766C', '#7EA294', '#C6DACC']),
    # clear mountain lake green (Jocassee, Table Rock's lake)
    'sc_lake': pk.make_ramp(['#08201E', '#10403A', '#1E6458', '#3A8C78', '#78B8A0', '#CCE8D8']),
    # tannin swamp water, tea-brown to black, the sky's reflection at 6-10
    'sc_blackwater': pk.make_ramp(['#080606', '#1A120C', '#2E2216', '#4A3A28', '#7A6E5E', '#B8B4AA']),
    # foam and spray: blue shade (0-2), pale (3-5), white (6-10); pink at sunrise by mixing toward sc_dawn
    'sc_foam': pk.make_ramp(['#2C3848', '#5A6878', '#8C9AA6', '#BCC6CC', '#E4E8E6', '#FFFFFA']),
    # ---- marsh and shore
    # spartina gone gold in November, the set's signature ground
    'sc_marsh_gold': pk.make_ramp(['#2A2414', '#5A4A1E', '#94782C', '#C8A23E', '#E8C870', '#FAEAB0']),
    # pluff mud, glossy grey-brown; sky glints at 8-10
    'sc_pluff': pk.make_ramp(['#141210', '#2A2620', '#463E34', '#6A5E50', '#968A7C', '#CCC4BA']),
    # sand, damp mid-brown (3-4) to pale (8-10): start dark
    'sc_sand': pk.make_ramp(['#2E2620', '#5A4A3A', '#8A7258', '#B49874', '#D8C09C', '#F4E6CC']),
    # bleached silver-grey driftwood, warm in the sun
    'sc_driftwood': pk.make_ramp(['#2A2828', '#545050', '#86807A', '#B4ACA2', '#DAD2C4', '#F8F2E6']),
    # oyster shell grey-white and rake beds
    'sc_oyster': pk.make_ramp(['#24242A', '#4A4A52', '#76767A', '#A6A29E', '#D2CCC2', '#F6F2EA']),
    # ---- trees
    'sc_live_oak': pk.make_ramp(['#0E140C', '#1C2816', '#30401E', '#4A5A2A', '#727C40', '#AEB078']),
    'sc_moss': pk.make_ramp(['#2A2E28', '#4C5448', '#727C6A', '#9AA08C', '#C0C2AE', '#E4E4D4']),
    # palmetto green, yellower and sharper than the oak: shade (0-3), green (4-6), lit (7-10)
    'sc_palmetto': pk.make_ramp(['#0E1C10', '#1E3A18', '#34601E', '#568A26', '#8EB43A', '#D0E07A']),
    'sc_cypress': pk.make_ramp(['#2A140C', '#5A2812', '#8E401A', '#BC6224', '#DE9044', '#F6C888']),
    'sc_pine': pk.make_ramp(['#081410', '#10261C', '#1C3C28', '#2C5434', '#4C744A', '#8AA87E']),
    'sc_maple': pk.make_ramp(['#2A0A12', '#5E121C', '#A01E24', '#D63C2C', '#F47C44', '#FFC08C']),
    'sc_hickory': pk.make_ramp(['#2E2210', '#644A14', '#A6801C', '#D8AE28', '#F4D260', '#FFF0B0']),
    'sc_russet': pk.make_ramp(['#24161A', '#4A2A22', '#7A4428', '#A8663A', '#CE9662', '#EED0A6']),
    # trunks: cypress and palmetto grey-brown, old leaf boots at 2-4
    'sc_bark': pk.make_ramp(['#141010', '#2C221E', '#4A3C34', '#6E5E50', '#9A8A78', '#CEC2B0']),
    # ---- stone and building
    # Rainbow Row's pastels: low saturation, chalky, warmed by the sun; cool violet-grey in shade (2-4), lit (6-8)
    'sc_plaster_pink': pk.make_ramp(['#3A2A40', '#6E4E66', '#A87482', '#D89C9C', '#F4C4B8', '#FFE8DC']),
    'sc_plaster_yellow': pk.make_ramp(['#38344A', '#76687A', '#B49A6E', '#E2C26C', '#F6DC98', '#FFF4D2']),
    'sc_plaster_mint': pk.make_ramp(['#283246', '#4C6070', '#709A8C', '#98BCA0', '#C6DCC2', '#EEF6E8']),
    'sc_plaster_blue': pk.make_ramp(['#262E50', '#485A80', '#7088AA', '#9CB2CA', '#C8D6E2', '#F0F4F2']),
    # tabby grey (oyster-shell concrete), old walls, kerbs, stone steps and trim
    'sc_tabby': pk.make_ramp(['#26242A', '#4C4848', '#787268', '#A49C8E', '#CAC2B2', '#EEE8DA']),
    'sc_brick': pk.make_ramp(['#2A1418', '#561E22', '#86342C', '#AE5440', '#D28466', '#F0BCA0']),
    # slate roofs and dark glass
    'sc_slate': pk.make_ramp(['#0C0E18', '#1C2030', '#30384C', '#4C566C', '#808CA0', '#C4CAD6']),
    'sc_granite': pk.make_ramp(['#22222A', '#46464E', '#706E72', '#9C9898', '#C6C2BC', '#EEEAE2']),
    # weathered wood: docks, piers, stands, tables, old doors
    'sc_wood': pk.make_ramp(['#16100E', '#30241C', '#504030', '#76644E', '#A49278', '#D4C8B0']),
    # wrought iron and Charleston green shutters (green-black), the roast's sheet, kettles, lamp posts
    'sc_iron': pk.make_ramp(['#06080A', '#101614', '#1E2A24', '#30443A', '#567062', '#94A89C']),
    # asphalt streets and roads: shade (0-3), grey in the sun (4-6), pale (7-10)
    'sc_asphalt': pk.make_ramp(['#16141C', '#2C2830', '#48424C', '#6A6268', '#968C8C', '#CAC2BC']),
    # ---- craft and food
    'sc_sweetgrass': pk.make_ramp(['#2A2C14', '#565A22', '#8A8A34', '#B8AC4E', '#DCCC7C', '#F6EAB8']),
    'sc_rush': pk.make_ramp(['#140E0A', '#2C1E14', '#4A3220', '#6E4C30', '#967050', '#C4A080']),
    'sc_palm_strip': pk.make_ramp(['#3A3424', '#6C6244', '#A09670', '#CCC29C', '#E8E0C4', '#FAF6E8']),
    'sc_burlap': pk.make_ramp(['#1E1610', '#3A2C1E', '#5E4A30', '#866C48', '#B09468', '#D8C49C']),
    'sc_fire': pk.make_ramp(['#2A0A0A', '#701A0E', '#C03C10', '#F07A1C', '#FFB848', '#FFEEA8']),
    # lamp and window gold: dim (0-3), amber (4-6), bright (7-10)
    'sc_lamp': pk.make_ramp(['#3A2018', '#8A4C20', '#D88E2C', '#FFC650', '#FFE6A0', '#FFFBEA']),
    # steam: blue-grey in shade (0-4), warm white in light (7-10)
    'sc_steam': pk.make_ramp(['#3A4252', '#66708A', '#98A0B2', '#C4C8CE', '#E6E4E0', '#FFFCF4']),
    'sc_peanut': pk.make_ramp(['#2E2016', '#5A4026', '#8A6A44', '#B49468', '#D6BC90', '#F2E2C4']),
    'sc_paper': pk.make_ramp(['#3A3026', '#6E5C48', '#A08A6C', '#C8B290', '#E4D4B6', '#F8F0DE']),
    # ---- animals
    # brown pelican: dark belly (0-2), grey-brown back (3-5), pale head (8-10)
    'sc_pelican': pk.make_ramp(['#14161C', '#2E3440', '#545C68', '#848A90', '#B8B6AE', '#F2EEDC']),
    # wood stork: black flight feathers (0-1), grey head (2-4), white (8-10)
    'sc_stork': pk.make_ramp(['#0C0C10', '#262830', '#50545C', '#8C9098', '#CCCED0', '#FAFAF6']),
    'sc_owl': pk.make_ramp(['#1A120C', '#3A2A1C', '#644A30', '#8E7050', '#BCA07C', '#EEE0C4']),
    'sc_dolphin': pk.make_ramp(['#141A22', '#2C3644', '#4E5A6A', '#7A8694', '#AEB6C0', '#E4E8EA']),
    'sc_hawk': pk.make_ramp(['#1E120E', '#44261A', '#764024', '#A8643A', '#D49868', '#F4D6B0']),
    'sc_gator': pk.make_ramp(['#0A0C08', '#1A1E14', '#2E3420', '#48502E', '#727650', '#A8A888']),
    'sc_dog': pk.make_ramp(['#1C140E', '#3E2C1C', '#6A4C2C', '#9A7444', '#C6A272', '#EED8B4']),
    # ---- people, boats, steel
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'sc_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'sc_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'sc_denim': pk.make_ramp(['#101C50', '#1E4084', '#3868B6', '#6A9CDA', '#AACCF0', '#EEF6FA']),
    'sc_cloth_red': pk.make_ramp(['#3A0C30', '#7A1232', '#BC1E2E', '#EA4434', '#FF8C6A', '#FFDCC6']),
    'sc_cloth_yellow': pk.make_ramp(['#5A2E3A', '#A86830', '#E8A630', '#FFD24A', '#FFEC94', '#FFFCDC']),
    'sc_cloth_green': pk.make_ramp(['#0C2826', '#145036', '#22783E', '#4AA448', '#96D07A', '#E4F4CC']),
    'sc_cloth_teal': pk.make_ramp(['#0E2C56', '#126482', '#1E9C9C', '#58CCB8', '#AAEAD4', '#F0FCEE']),
    'sc_cloth_plum': pk.make_ramp(['#22124E', '#4E2A7C', '#8048A8', '#B282CC', '#DEBCE6', '#F8EEF6']),
    # trawler paint: navy and teal (1-4), white hulls (8-10)
    'sc_hull': pk.make_ramp(['#0E1E26', '#1C3E48', '#2C6670', '#5E9A9C', '#B8D4D0', '#F8FAF4']),
    # nets: tarred green-brown
    'sc_net': pk.make_ramp(['#141A10', '#2A3420', '#465230', '#6A6E44', '#958E60', '#C4BC94']),
    # steel, black paint, tyres, bicycles, kettles' burners
    'sc_steel': pk.make_ramp(['#0A0C1E', '#1A203C', '#323C60', '#56688E', '#98A8C8', '#E2EAF4']),
})
FINE = ('sc_dawn', 'sc_dawn_west', 'sc_day', 'sc_honey', 'sc_coral', 'sc_dusk', 'sc_night', 'sc_tidal', 'sc_sea', 'sc_lake', 'sc_blackwater', 'sc_foam', 'sc_marsh_gold')   # quarter steps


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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per



pk.register_ramps({
    # the bridge's concrete: blue-grey shade (0-3), dove grey (4-5), peach in the first light (7-10)
    'sc_bridge_concrete': pk.make_ramp(['#1E2236', '#3C3E58', '#6A6880', '#A0949E', '#E0BCA8', '#FFE6CC']),
    # the stays: dark steel against the bright low sky (0-3), silver (4-6), sunlit peach (7-10)
    'sc_bridge_cable': pk.make_ramp(['#262438', '#4C4A64', '#7E7A92', '#B4A8B4', '#EEC8B4', '#FFEEDC']),
})

YY, XX = np.mgrid[0:N, 0:N].astype(float)
SS = 4                                             # supersampling for edges
_s = (np.arange(N * SS) + 0.5) / SS
SY, SX = np.meshgrid(_s, _s, indexing='ij')


def down(m):
    """A supersampled mask as coverage 0..1 per pixel."""
    return m.reshape(N, SS, N, SS).mean(axis=(1, 3))


def cov_poly(pts):
    """Coverage of a polygon of (col, row) corners."""
    on = np.zeros_like(SX, bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > SY) != (yj > SY)) & (SX < (xj - xi) * (SY - yi) / (yj - yi) + xi)
        j = i
    return down(on)


def cov_seg(a, b, w, keep=None):
    """Coverage of a straight stroke from a to b, w px wide; strokes under a pixel are drawn a pixel wide and fainter, so that they stay unbroken."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((SX - x0) * dx + (SY - y0) * dy) / max(1e-9, dx * dx + dy * dy), 0, 1)
    d = np.hypot(SX - x0 - t * dx, SY - y0 - t * dy)
    ww = max(w, 1.0)
    on = d <= ww / 2
    if keep is not None:
        on &= keep
    return down(on) * min(1.0, w / ww)


def blend(im, cov, col):
    a = np.clip(cov, 0, 1)[..., None]
    im[:] = im * (1 - a) + np.asarray(col, float) * a


def grow(m, r=1):
    """A coverage spread by r pixels each way (for gaps)."""
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if abs(dx) + abs(dy) <= r:
                out = np.maximum(out, np.roll(np.roll(m, dy, 0), dx, 1))
    return out


# ---- the camera: a pinhole at a waterfront balcony, looking level

class View:
    """World: X along the bridge (metres from the near tower toward the far one), Y up from the water, W across it (south, toward the camera, positive). The camera at (Xc, e, Wc) looks level
    along the yaw `alpha` (degrees from +X toward -W): f px a metre at 1 m, the horizon on row h, the axis on column cx."""

    def __init__(self, f, h, Xc=-420.0, Wc=330.0, e=12.0, alpha=30.5, cx=32.0, flip=False):
        a = np.radians(alpha)
        self.flip = flip
        self.d = np.array([np.cos(a), 0.0, -np.sin(a)])
        self.r = np.array([np.sin(a), 0.0, np.cos(a)])
        self.f, self.h, self.c, self.e, self.cx = f, h, np.array([Xc, e, Wc]), e, cx

    def p(self, X, Y, W):
        if self.flip:                               # the reflection: the same point mirrored in the water
            Y = -Y
        q = np.array([X, Y, W], float) - self.c
        z = q @ self.d
        return self.cx + self.f * (q @ self.r) / z, self.h - self.f * (Y - self.e) / z

    def z(self, X, Y, W):
        return (np.array([X, Y, W], float) - self.c) @ self.d

    def per(self, X, Y, W):
        return self.f / self.z(X, Y, W)


# the bridge's measures (metres)
SPAN = 471.0
DECK = 57.0          # the deck's top (the walkway) above the water
FASCIA = 3.6         # the deck girder's depth under it
HALF = 19.0          # the deck's half width; the walkway on the south edge
WAIST, WIDE = 56.0, 26.0     # the diamond's widest row, at the deck (which passes between the legs there), and its half width
MEET, TOP, FOOT = 128.0, 175.0, 8.0   # the legs meet; the shaft's top; the diamond's lowest point on its pier
APEX = 166.0         # where the stays converge on the shaft
STAYS = 6            # a fan: stays per side per plane
NEAR, FAR = 62.0, 228.0      # the shortest and longest stay along the deck from its tower
PIERS = (-250.0, -125.0, SPAN + 125.0, SPAN + 250.0)   # side-span piers, evenly spaced


def tower_parts(v, X, least=1.0):
    """A tower at X as projected strokes: (name, a, b, width px, height of each end). Each leg is one form: straight from where the legs meet down and out to its widest point at the
    deck, then straight in to the pier; both legs the same weight, at least `least` px so that a far one stays whole."""
    out = []
    w = max(least, 5.0 * v.per(X, 60, 0))
    for side in (-1, 1):                                   # -1 north (behind the deck), +1 south (in front)
        out.append((f'leg_low{side}', v.p(X, FOOT, 0), v.p(X, WAIST, side * WIDE), w, (FOOT, WAIST), side))
        out.append((f'leg_up{side}', v.p(X, WAIST, side * WIDE), v.p(X, MEET, 0), w, (WAIST, MEET), side))
    out.append(('shaft', v.p(X, MEET - 4, 0), v.p(X, TOP, 0), 6.5 * v.per(X, 150, 0), (MEET, TOP), 0))
    return out


def stay_lines(v, X, plane):
    """The stays of the tower at X in one plane (+1 the south edge, -1 the north): (apex, deck end, distance along the deck), main span and side span, evenly spaced."""
    out = []
    for direction in (1, -1):
        for k in range(STAYS):
            d = NEAR + (FAR - NEAR) * k / (STAYS - 1)
            out.append((v.p(X, APEX, 0), v.p(X + direction * d, DECK, plane * HALF), d))
    return out


def deck_rows(v):
    """The deck's upper edge (the south barrier's top), the fascia's foot and the underside's far edge, as row functions of the column (straight lines: the deck is level)."""
    def line(Y, W):
        a, b = v.p(-600.0, Y, W), v.p(SPAN + 600.0, Y, W)
        k = (b[1] - a[1]) / (b[0] - a[0])
        return lambda c: a[1] + k * (c - a[0])
    return line(DECK + 1.1, HALF), line(DECK - FASCIA, HALF), line(DECK - FASCIA, -HALF)


def mix(a, b, t):
    t = np.asarray(t, float)[..., None] if np.ndim(t) else t
    return np.asarray(a, float) * (1 - t) + np.asarray(b, float) * t


# ---- the plan of each version

PLAN = {
    True: dict(f=132.0, h=45, sky=[(0, 3.4), (14, 4.2), (28, 5.2), (38, 6.4), (45, 7.6)], glow=(68, 44, 22, 2.0),
               tug=dict(x=27, foot=52), shore_seed=3, leg_least=1.0, leg_dark=0.0),
    False: dict(f=78.0, h=52, sky=[(0, 1.4), (25, 2.05), (36, 3.8), (46, 5.8), (52, 7.4)], glow=(68, 51, 18, 1.8),
                tug=dict(x=24, foot=57), shore_seed=3, leg_least=1.0, leg_dark=1.4),
}


def sky_steps(P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    gx, gy, gr, up = P['glow']
    return s + up * np.exp(-((XX - gx) / gr) ** 2 - ((YY - gy) / (0.55 * gr)) ** 2)


def sky_colour(P, rows, cols):
    """The sky's colour at fractional rows (for the mirror), its glow included."""
    s = np.interp(rows, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    gx, gy, gr, up = P['glow']
    s = s + up * np.exp(-((cols - gx) / gr) ** 2 - ((rows - gy) / (0.55 * gr)) ** 2)
    return colours('sc_dawn', whole(np.clip(s, 0, 10), 4))


def shore_line(P):
    """The far shore's top row by column: low rounded tree clumps, a little higher on the right (Mount Pleasant), never a flat or stepped skyline."""
    h = P['h']
    x = np.arange(N, dtype=float)
    lump = 1.3 * vn(x / 5.0, 0 * x, 1.0, P['shore_seed']) + 0.5 * vn(x / 2.2, 0 * x + 5, 1.0, P['shore_seed'] + 1)
    return h + 0.4 - lump - 0.6 * np.clip((x - 24) / 20, 0, 1)


def backdrop(art):
    """Sky, far shore and still water: an RGB image."""
    P = PLAN[art]
    h = P['h']
    im = colours('sc_dawn', whole(np.clip(sky_steps(P), 0, 10), 4))
    top = shore_line(P)
    cover = np.clip(YY + 1 - top[None, :], 0, 1) * (YY <= h + 1)
    haze = np.clip(0.30 + 0.25 * np.exp(-((XX - 64) / 18) ** 2), 0, 1)
    tree = mix(colours('sc_pine', whole(1.0 + 0.6 * (vn(XX, YY, 1.5, 9) - 0.5), 2)), colours('sc_dusk', 2.4), 0.5)
    tree = mix(tree, im, haze)
    blend(im, cover, tree)
    water = YY > h + 1
    rows = 2 * h - YY                         # the sky's mirror
    depth = np.clip((YY - h) / (N - h), 0, 1)
    mirror = sky_colour(P, rows, XX + 0.0)
    rip = vn(XX / (5 + 6 * (1 - depth)), YY / 0.7, 1.0, 31)
    base = colours('sc_tidal', whole(3.4 - 1.4 * depth + 0.9 * (rip - 0.5), 4))
    w = mix(mirror, base, np.clip(0.34 + 0.34 * depth + 0.2 * (rip - 0.5), 0, 1)) * (1 - 0.15 * depth[..., None])
    im[water] = w[water]
    # the shore's own dark mirror just under it
    ref = water & (YY <= h + 3)
    im[ref] = mix(im, tree, 0.45)[ref]
    # the bridge's long soft reflection, broken by ripples: whole rows slid by a pixel or two
    solid, _ = paint_bridge(None, art, flip=True)
    k = np.zeros((N, N))
    for y in range(h + 2, N):
        dx = int(np.round(1.6 * (vn(y * 0.7, 3.0, 1.0, 41) - 0.5) * (1 + (y - h) / 10)))
        k[y] = np.roll(solid[y], dx) * 0.5 * np.clip(1 - (y - h - 2) / 14.0, 0, 1) * (0.55 + 0.45 * (vn(XX[y] / 2, y / 0.8, 1.0, 43) > 0.35))
    im[:] = mix(im, colours('sc_tidal', 1.2), k)
    return im


def glitter_bars(art):
    """The gold path under the glow: thin level dashes 2-4 px long in a column under the light, one row in two so that none touch, (x0, x1, row, phase), fixed; their light moves over them."""
    P = PLAN[art]
    h = P['h']
    out = []
    rng = np.random.default_rng(5 if art else 6)
    for y in range(h + 3, N, 2):
        t = (y - h) / (N - h)
        centre = P['glow'][0] - 11 - 3 * t
        half = 3 + 4 * t
        ln = int(rng.integers(2, 5))
        x0 = int(round(centre + rng.uniform(-half, half) - ln / 2))
        out.append((x0, x0 + ln - 1, y, float(rng.uniform(0, 1))))
    return out


def glitter(im, art, p):
    """Light moving over the fixed dashes: each brightens and dims once a loop, slowly, on its own phase, softer toward the viewer and close to the water's own tone."""
    P = PLAN[art]
    h = P['h']
    for x0, x1, y, ph in glitter_bars(art):
        u = 0.5 + 0.5 * np.cos(2 * np.pi * (p / BEATS + ph))
        t = (y - h) / (N - h)
        for x in range(max(0, x0), min(N, x1 + 1)):
            im[y, x] = mix(im[y, x], colours('sc_dawn', whole(8.0 + 0.8 * u, 4)), (0.18 + 0.22 * u) * (1 - 0.55 * t))


def concrete_step(Y):
    """The concrete's tone by height: blue-grey shade low down, warming to peach where the first light reaches the towers' heads."""
    return 2.6 + 4.2 * ease((np.asarray(Y, float) - 70.0) / 105.0)


def right_edge(c):
    """The part of a coverage on its sun side (right), where its right neighbour is less covered."""
    return np.clip(c - np.roll(c, -1, axis=1), 0, 1)


def paint_bridge(im, art, flip=False):
    """Paint the bridge over im back to front. flip: its reflection, as one coverage of everything solid (returned, nothing painted)."""
    P = PLAN[art]
    v = View(P['f'], P['h'], flip=flip)
    if im is None:
        im = np.zeros((N, N, 3))
    top_row, fascia_row, under_row = deck_rows(v)
    solid = np.zeros((N, N))
    lo, hi = np.minimum(top_row(SX), under_row(SX)), np.maximum(top_row(SX), under_row(SX))
    band = (SY >= lo) & (SY <= hi)
    deck = down(band)
    above = SY < top_row(SX)                      # stays stop at the deck's upper edge

    def paint(cov, ramp, step, lit=0.0, mirrored=True):
        nonlocal solid
        if flip:
            if mirrored:
                solid = np.maximum(solid, cov)
            return
        st = np.broadcast_to(np.asarray(step, float), (N, N))
        blend(im, cov, colours(ramp, whole(np.clip(st, 0, 10), 2)))
        if lit:
            e = right_edge(cov)
            blend(im, e * cov, colours(ramp, whole(np.clip(st + lit, 0, 10), 2)))

    def height_rows(a, b, Ya, Yb):
        """The world height seen on each row along a stroke from a to b."""
        return concrete_step(np.interp(YY + 0.5, sorted([a[1], b[1]]), [Ya, Yb] if a[1] < b[1] else [Yb, Ya]))

    # side-span piers, from the water to the deck's underside: T junctions only
    for X in PIERS:
        a, b = v.p(X, 0, HALF - 6), v.p(X, DECK - FASCIA, HALF - 6)
        paint(cov_seg(a, b, 4.5 * v.per(X, 30, 0)), 'sc_bridge_concrete', 2.4, mirrored=False)
    for X in (0.0, SPAN):
        parts = tower_parts(v, X, P['leg_least'])
        dark = P['leg_dark']
        far = 0.75 if X else 1.0
        # the north legs, behind the deck: stopped a pixel short of it above and below
        for name, a, b, w, (Ya, Yb), side in parts:
            if side == -1:
                c = cov_seg(a, b, w) * (1 - grow((deck > 0.5) * 1.0, 1))
                paint(c, 'sc_bridge_concrete', height_rows(a, b, Ya, Yb) - 0.4 - dark, lit=1.0)
        if not flip:
            # the stays: fine lines in two planes from the head to the deck's edges, evenly spaced, fading with distance, stopped at the deck
            for plane, strength in ((-1, 0.05), (1, 0.55)):
                for apex, end, d in stay_lines(v, X, plane):
                    c = cov_seg(apex, end, 0.5, keep=above)
                    t = np.hypot(XX + 0.5 - apex[0], YY + 0.5 - apex[1])
                    c = c * strength * far * np.clip(t / 3.0, 0.3, 1.0)
                    Y = APEX - (APEX - DECK) * np.clip((YY + 0.5 - apex[1]) / max(1e-6, end[1] - apex[1]), 0, 1)
                    blend(im, c, colours('sc_bridge_cable', whole(np.clip(3.4 + 4.2 * ease((Y - 80) / 90), 0, 10), 2)))
        for name, a, b, w, (Ya, Yb), side in parts:
            if side == 0:
                paint(cov_seg(a, b, w), 'sc_bridge_concrete', height_rows(a, b, Ya, Yb) - dark, lit=1.2)
    # the deck: the walkway barrier's lit top, the fascia, the underside in shade; stopped a pixel short of each south leg
    gap = 1.0
    rail = down(band & (SY < top_row(SX) + 1.0))
    fascia = down(band & (SY >= top_row(SX) + 1.0) & (SY < fascia_row(SX)))
    under = down(band & (SY >= fascia_row(SX)))
    paint(under * gap, 'sc_bridge_concrete', 1.2, mirrored=False)
    paint(fascia * gap, 'sc_bridge_concrete', 3.0, mirrored=False)
    paint(rail * gap, 'sc_bridge_concrete', 5.6, mirrored=False)
    for X in (0.0, SPAN):
        c0, r0 = v.p(X, 0, 0)
        w = 22 * v.per(X, 0, 0)
        hgt = FOOT * v.per(X, 0, 0)
        pier = cov_poly([(c0 - w / 2, r0 - hgt * (1 if not flip else -1)), (c0 + w / 2, r0 - hgt * (1 if not flip else -1)), (c0 + w / 2, r0), (c0 - w / 2, r0)])
        paint(pier, 'sc_bridge_concrete', 2.2, lit=1.4)
        for name, a, b, ww, (Ya, Yb), side in tower_parts(v, X, P['leg_least']):
            if side == 1:
                # the near leg runs unbroken in front of the deck, a step lighter than the deck where it crosses it, so that no plus forms
                c = cov_seg(a, b, ww)
                paint(c, 'sc_bridge_concrete', height_rows(a, b, Ya, Yb) + 0.2 - P['leg_dark'] + 1.8 * (deck > 0.3), lit=1.2)
    return solid, v


# ---- sprites, written in letters

def ink(rows, legend):
    """A sprite's colours: {(i, j): rgb} from letter rows and {letter: (ramp, step)}."""
    out = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                ramp, st = legend[ch]
                out[(i, j)] = colours(ramp, st)
    return out


def stamp(im, spr, x0, foot, h_rows, flip=False, alpha=1.0, under=None):
    """Lay a sprite with its last row on row `foot`; flip mirrors it; under: a mask of pixels it may not cover (what stands in front)."""
    w = max(i for i, _ in spr) + 1
    for (i, j), c in spr.items():
        x, y = int(x0 + (w - 1 - i if flip else i)), int(foot - h_rows + 1 + j)
        if 0 <= x < N and 0 <= y < N and (under is None or not under[y, x]):
            im[y, x] = mix(im[y, x], c, alpha)


# an invented harbour tug seen from the side, bow to the left: a dark waterline, a red hull with a raised bow and a black fender, a white deckhouse with a stepped wheelhouse on it, its windows one
# short dark bar, a plain short stack aft and a bare mast with no yard (no cross). No name, number or mark.
TUG_ART = ['......m.......',
           '.....wwwh.....',
           '.....HGGhs....',
           '...HHHHHHhs...',
           'Rr.HHHHHHh....',
           'RRRRRRRRRRRRr.',
           '.RRRRRRRRRRRRr',
           '..KKKKKKKKKKK.']
TUG_FACE = ['...m.....',
            '..wwhs...',
            'r.HGGh...',
            'RRRRRRRr.',
            '.KKKKKKK.']
TUG_INK = dict(m=('sc_steel', 2.2), w=('sc_hull', 8.4), H=('sc_hull', 7.8), h=('sc_hull', 9.2), G=('sc_slate', 1.2), s=('sc_steel', 1.6),
               F=('sc_steel', 0.6), R=('sc_cloth_red', 2.4), r=('sc_cloth_red', 3.6), K=('sc_steel', 0.4))

# gulls facing right, seen from the side and a little below: wings raised in a shallow V, each one joined line with a dark tip, the white head and pale bill low at the leading
# end of the body, the grey tail at the other. Two poses, never rotated.
GULL = {
    'glide': ['kw.....wk',
              '.www.www.',
              '..tbbb...',
              '.....bh..'],
    'up':    ['k.......k',
              'ww.....ww',
              '.www.www.',
              '..tbbb...',
              '.....bh..'],
}
GULL_INK = dict(k=('sc_stork', 2.0), w=('sc_stork', 6.8), t=('sc_stork', 4.6), b=('sc_stork', 9.4), h=('sc_bridge_cable', 8.0))


# joggers on the walkway, tiny at the bridge's scale: a skin or hair pixel over a pixel of muted clothing, feet on the walkway; their steady pace along it shows them running
JOGGERS = [dict(head=('sc_skin', 3.0), body=('sc_cloth_teal', 2.6), off=0),
           dict(head=('sc_hair', 3.6), body=('sc_cloth_red', 3.0), off=9),
           dict(head=('sc_skin', 7.0), body=('sc_denim', 2.6), off=21)]
# gull paths: an ellipse each, (centre x, centre row, half width, half height, phase, sprite scale), one lap a loop
GULLS = {True: [(36.0, 13.0, 6.0, 2.0, 0.0), (54.0, 6.0, 4.0, 1.5, 0.55), (7.0, 55.0, 4.0, 0.8, 0.3)],
         False: [(58.0, 33.0, 2.0, 1.0, 0.2), (50.0, 58.0, 3.0, 0.5, 0.6)]}
TUG_DEPTH = 250.0


def tug_place(art):
    P = PLAN[art]
    v = View(P['f'], P['h'])
    rows = TUG_ART if art else TUG_FACE
    return P['tug']['x'], int(round(P['h'] + v.e * v.f / TUG_DEPTH)), rows


def wake(im, art, p):
    """The tug holds against the tide: its bow wave and a soft wake streaming past it to the right, foam in short dashes moving a pixel a pose and fading away from the stern."""
    x, foot, rows = tug_place(art)
    w = len(rows[0])
    for j, (dy, reach) in enumerate(((0, 14 if art else 9), (1, 10 if art else 6))):
        y = foot + dy
        if y >= N:
            continue
        for i in range(reach):
            xx = x + w + i - (0 if dy == 0 else 1)
            if 0 <= xx < N:
                a = (0.5 - 0.15 * j) * (1 - i / reach) * (0.55 + 0.45 * np.cos(2 * np.pi * (i - p) / 6.0))
                im[y, xx] = mix(im[y, xx], mix(colours('sc_foam', 7.0), colours('sc_dawn', 8.0), 0.4), max(0.0, a))
    # the bow wave, steady, and a pale line along the waterline
    for i, dy, a in ((-1, 0, 0.6), (-2, 0, 0.3), (0, 1, 0.35)):
        if 0 <= x + i < N and foot + dy < N:
            im[foot + dy, x + i] = mix(im[foot + dy, x + i], colours('sc_foam', 7.4), a)


def gull_at(art, p, i):
    cx, cy, ax, ay, ph = GULLS[art][i]
    a = 2 * np.pi * (p / BEATS + ph)
    x, y = cx + ax * np.cos(a), cy + ay * np.sin(a)
    flip = np.sin(a) > 0                     # heading left while on the lower half of its lap
    pose = ('glide', 'glide', 'up', 'up', 'glide', 'glide', 'glide', 'glide')[(p // 2 + 3 * i) % 8]
    return int(round(x)), int(round(y)), flip, pose


def scene(art, p):
    P = PLAN[art]
    im = BACK[art].copy()
    glitter(im, art, p)
    x, foot, rows = tug_place(art)
    wake(im, art, p)
    stamp(im, ink(rows, TUG_INK), x, foot, len(rows))
    paint_bridge(im, art)
    # joggers on the main span's walkway, from behind the near tower's south leg toward the far tower, dimming with distance
    v = View(P['f'], P['h'])
    top_row, _, _ = deck_rows(v)
    lows = [(a, b) for name, a, b, w, _, side in tower_parts(v, 0.0) if side == 1 and name.startswith('leg_low')]
    x0 = int(np.ceil(lows[0][1][0])) + 1
    for J in JOGGERS:
        k = (p + J['off']) % BEATS
        xj = x0 + k
        fade = min(1.0, k / 2.0) * (1.0 - 0.6 * k / BEATS) * min(1.0, (BEATS - 1 - k) / 6.0)
        foot = int(np.floor(top_row(xj + 0.5))) - 1
        if 0 <= xj < N:
            for y, (ramp, st) in ((foot, J['body']), (foot - 1, J['head'])):
                im[y, xj] = mix(im[y, xj], colours(ramp, st), fade)
    for i in range(len(GULLS[art])):
        gx, gy, flip, pose = gull_at(art, p, i)
        rows = GULL[pose]
        stamp(im, ink(rows, GULL_INK), gx - 4, gy + len(rows) - 1, len(rows), flip=flip)
    return im


BACK = {}


def frame_at(p, art):
    if art not in BACK:
        BACK[art] = backdrop(art)
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('sc_dawn', i / 10))) for t in TEXT_LIGHT for i in range(0, 21)) >= 4.55
    skies = {'harbour dawn': [(y, pk.shade('sc_dawn', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
