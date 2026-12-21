"""rio-grande-gorge: from the river at the bottom of the gorge near Taos, sheer basalt walls rise on both sides to a narrow slot of storm sky, a slender steel bridge spans the gap high
above, a bighorn on a ledge near the rim, the river at our feet; New Mexico, on a 64x64 LED panel.

The picture. We stand on the bank at the bottom of the Rio Grande Gorge, looking up the gorge. Two sheer basalt walls fill the left and right of the panel, rising from the river's banks to
the rims high above. Drawn in one-point perspective with the vanishing point at our eye, they lean in toward it, so the slot of storm sky between them is narrow: about a third of the width at
the top, narrowing downward until the far wall at the gorge's bend closes it. The walls are stacked basalt flows: upright column joints, which crowd toward the vanishing point, and level
ledges, which run toward it. The left wall takes the storm light on its upper part and has a lit lip along its rim. The right wall is in deep shade, with lit edges on its ledges and columns.
Both darken toward the bottom but keep their texture. High across the slot near the top, a slender steel bridge is a silhouette against the slate cloud. It has a one-row deck, a faint
Warren web under it with nothing under the deck on the slot's middle column, a chord only over the two piers, and slim tapered piers down the walls' faces, outside the slot. In the slot the
storm hangs: slate cloud overhead, a paler gap lower down toward the far end, and rain hanging in two curtains. A bighorn ram, a few pixels high, stands on a lit ledge jutting from the left
wall near the rim. It is dark against the lit wall, with its pale curled horn against the cloud. At our feet the river runs across the bottom of the panel: dark green-grey water with a few
pale ripples, between strips of boulders and talus along each wall's foot.

The light and the story (48 frames at 200 ms, on the shared three-frame beat). A shaft of sun slides down the lit wall's upper face and back once a loop, held still for three poses at each
end. The ripples drift a pixel every second pose along a 16-pixel repeat, so they come round once a loop. The ram stands, takes one step toward the slot and stands. Late in the loop it steps
back to its place, so the loop closes. Nothing flashes: there is no lightning.

The face. The clock and the date sit at the top, over the slot and the walls' upper parts. The rows under them are held under the light text pair's reach, and nothing there changes: the face's
shaft stays below row 28, and its bridge (row 29) and ram (row 42) sit lower than the art's.

Scale. The panel is drawn in screen space, not traced. Art: vanishing point at (32.5, 44); the rims slope 0.235 px across per row; the slot is 21 px wide at the top and closes at row 30; the
bridge's deck is on row 6, 22 px long; the river's edges slope 1.55 px per row from the vanishing point, the walls' feet 2.7. Face: vanishing point at (32.5, 52), slot closing at row 40.

Ramps: the series' nm_* from the opener (balloon-glow), with nm_gorge_storm (slate storm cloud and rain), nm_gorge_steel (the bridge's pale steel), nm_gorge_basalt (the lit wall),
nm_gorge_water (the river) and nm_gorge_talus (the banks). Helpers: `walls_geometry` (the panel's partition and each wall pixel's height and depth), `paint_walls`, `paint_floor`, `slot_sky`,
`rain`, `paint_bridge`, `ram_ledge`, the ram sprites and `text_hold`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rio-grande-gorge'
FRAMES, SPEED = 48, 200
META = {"title": "Rio Grande Gorge", "category": "nature",
        "description": "From the river at the bottom of the Rio Grande Gorge near Taos, sheer basalt walls rise to a narrow slot of storm sky, a slender steel bridge spans the gap high above and a bighorn stands on a ledge near the rim. "
                       "#newmexico #riogrande #pixelart"}
# the series' text pairs: dark for pale turquoise skies, light for dusk, lamplight and night
TEXT = ('#0B1640', '#4E1430')
TEXT_LIGHT = ('#FFF6EC', '#FFD08A')

pk.register_ramps({
    # ---- skies
    # turquoise day sky: deep cobalt (0-2), turquoise blue (3-5), pale turquoise (6-8), warm haze (9-10)
    'nm_day': pk.make_ramp(['#123C8C', '#1E64B0', '#2E92C8', '#62BED8', '#A8DEE4', '#EEF4E6']),
    # high-desert blue, deeper and clearer at altitude: ink blue (0-2), cobalt (3-5), blue (6-8), pale (9-10)
    'nm_desert_blue': pk.make_ramp(['#0C1A5C', '#14308A', '#2250B4', '#3E78D0', '#7EA8E2', '#D4E4F4']),
    # sunset: violet (0-2), rose (3-5), coral (6-8), gold (9-10)
    'nm_sunset': pk.make_ramp(['#2A1E5E', '#5E3478', '#B44E7A', '#EE7A5A', '#FFB45A', '#FFE6A0']),
    # deep violet dusk to turquoise: indigo violet (0-2), violet blue (3-5), steel blue (6-7), turquoise (8-10)
    'nm_dusk': pk.make_ramp(['#140E34', '#2A1E5C', '#3E3C86', '#3C6C9E', '#4EA2AE', '#A6DCCC']),
    # clear cold night: ink (0-2), night violet blue (3-5), stars (8-10)
    'nm_night': pk.make_ramp(['#06061A', '#0E0E30', '#1C1C4C', '#363A72', '#8088BA', '#F2F0FF']),
    # far ranges: dark violet silhouette (0-2), mauve (3-6), pale haze (7-10)
    'nm_haze': pk.make_ramp(['#161430', '#2C2450', '#4E3E6E', '#7E6A8E', '#B8A6B6', '#ECE0E0']),
    # lamplight and lit windows: dim (0-3), amber (4-6), bright (7-10)
    'nm_lamp': pk.make_ramp(['#3A1C20', '#8A4220', '#D8862A', '#FFC04A', '#FFE498', '#FFFBE6']),
    # cavern dark: rock out of the lamps' reach (0-4), warm limestone where they fall (5-10)
    'nm_cavern': pk.make_ramp(['#0C0A12', '#1E1820', '#3A2E30', '#5E4A42', '#8C7058', '#C8A47E']),
    # ---- adobe, earth and shade
    # adobe pink: violet shade (0-2), rose brown (3-5), adobe pink in sun (6-8), pale (9-10)
    'nm_adobe': pk.make_ramp(['#2E1E36', '#5A3442', '#8E5450', '#C47E68', '#E6AA8A', '#F8DCC4']),
    # tan earth, dirt and sand: violet shade (0-2), brown (3-5), tan in sun (6-8), dust (9-10)
    'nm_tan': pk.make_ramp(['#2A2236', '#56404A', '#8A6A5A', '#B8946E', '#DCBE92', '#F6E6C8']),
    # cool shadow laid over sunlit walls and sand: deep violet (0-2), violet blue (3-6), lilac (7-10)
    'nm_shade': pk.make_ramp(['#141230', '#262250', '#3E386E', '#5E5688', '#8A7EA6', '#BDB0C8']),
    # ---- plants
    # cottonwood gold: olive shade (0-2), ochre (3-4), gold (5-7), lemon lit (8-10)
    'nm_cottonwood': pk.make_ramp(['#2E2620', '#6A5020', '#B88A18', '#ECBE24', '#FFE070', '#FFF6C8']),
    # juniper and pinon, dark blue green
    'nm_juniper': pk.make_ramp(['#0C1618', '#16282A', '#24403A', '#3A5C48', '#62845E', '#A8BE94']),
    # sagebrush and chamisa leaves, grey green
    'nm_sage': pk.make_ramp(['#1E2430', '#3A4648', '#5E6E62', '#86967E', '#B2BEA0', '#E0E6CC']),
    # yucca leaves (0-7) and its cream flower stalk (8-10)
    'nm_yucca': pk.make_ramp(['#14201E', '#24402E', '#3E6438', '#6A8A44', '#A8B86A', '#E8EAB8']),
    # grass gold and a field at dusk: blue violet shade (0-2), olive brown (3-4), gold (5-7), straw (8-10)
    'nm_grass': pk.make_ramp(['#1A1A30', '#3A3436', '#6E5E3A', '#A88E48', '#D6BC6E', '#F4E6B0']),
    # ---- rock
    # gypsum white: blue lilac shade (0-3), lilac white (4-6), white (7-10)
    'nm_gypsum': pk.make_ramp(['#3A4074', '#6C74A6', '#A6AACC', '#D6D8E8', '#F4F2F0', '#FFFFFF']),
    # red rock bands: wine shade (0-2), brick (3-5), red orange lit (6-8), pale (9-10)
    'nm_red_rock': pk.make_ramp(['#2A1222', '#5E1E26', '#963428', '#C85A36', '#E8906A', '#F8C8A8']),
    # ochre and cream bands
    'nm_ochre': pk.make_ramp(['#2E2226', '#644630', '#A47A3A', '#D4AA52', '#EED08A', '#FAF0D0']),
    # grey granite
    'nm_granite': pk.make_ramp(['#1A1C2C', '#383C50', '#62667A', '#9094A2', '#C0C2C8', '#EEEEEA']),
    # pink granite, watermelon at sunset
    'nm_granite_pink': pk.make_ramp(['#2A1A2C', '#56303E', '#8C5258', '#C07E7C', '#E4AEA6', '#F8DED6']),
    # black basalt of the gorge's rim
    'nm_basalt': pk.make_ramp(['#0A0A12', '#18181F', '#2A2A32', '#44424A', '#6E6A70', '#A8A2A2']),
    # ---- water
    # the Rio Grande: deep teal (0-2), green teal (3-5), sky in the water (6-8), foam (9-10)
    'nm_river': pk.make_ramp(['#0A1820', '#14303A', '#20505A', '#3A7680', '#7AAAB0', '#D4E8E4']),
    # ---- chile and paint
    'nm_red_chile': pk.make_ramp(['#2A0A1A', '#600E22', '#A01826', '#D42C24', '#F46A44', '#FFC4A0']),
    'nm_green_chile': pk.make_ramp(['#0E1E14', '#1C3A1C', '#2E5E22', '#4E8A2C', '#8EBC56', '#DCEEA8']),
    # turquoise paint on doors and window frames
    'nm_turquoise': pk.make_ramp(['#0E2A3A', '#145A66', '#1E8C8E', '#3CBCB0', '#8EE2D2', '#E6FAF2']),
    # ---- balloons: the burner's flame, and fabric dim at dusk (0-3) and lit from inside (5-10)
    'nm_flame': pk.make_ramp(['#3A0E1E', '#8A2A14', '#E0641A', '#FFA830', '#FFE07A', '#FFFCE8']),
    'nm_fabric_red': pk.make_ramp(['#1C0C26', '#481834', '#902434', '#E04A30', '#FF9A4C', '#FFE6A6']),
    'nm_fabric_gold': pk.make_ramp(['#241A2E', '#5A3E36', '#A87A2A', '#F2B828', '#FFE068', '#FFF8D0']),
    'nm_fabric_orange': pk.make_ramp(['#221228', '#5C2A30', '#B0501E', '#F68420', '#FFBC58', '#FFEDB8']),
    'nm_fabric_blue': pk.make_ramp(['#0C0E30', '#1A2460', '#2E4C9A', '#4A84D0', '#96C2EE', '#EEF6FF']),
    'nm_fabric_teal': pk.make_ramp(['#0A1A28', '#143E4C', '#1E7478', '#36AC9C', '#86DCC0', '#E8FAE6']),
    'nm_fabric_purple': pk.make_ramp(['#140C2C', '#2E1A52', '#5C2C86', '#9A4CB4', '#D492D8', '#FAE2F4']),
    'nm_fabric_green': pk.make_ramp(['#0C1A1E', '#1A3C2A', '#2E6A30', '#5AA43A', '#AAD866', '#F0FAC8']),
    'nm_fabric_white': pk.make_ramp(['#1E1C34', '#4A465E', '#868092', '#C8BEB6', '#F4E6CE', '#FFFCF0']),
    # wicker baskets and woven things
    'nm_wicker': pk.make_ramp(['#1A1218', '#3A2624', '#664430', '#966A44', '#C49C6C', '#EED4AC']),
    # ---- animals
    'nm_horse_grey': pk.make_ramp(['#1A1A26', '#3A3A48', '#62606E', '#908C96', '#C2BEC2', '#F0EEEA']),
    'nm_roadrunner': pk.make_ramp(['#1A1418', '#3C2C28', '#6A5040', '#9A7A5E', '#C8AC8C', '#F2E6D2']),
    'nm_elk': pk.make_ramp(['#1E1218', '#46281E', '#7A4628', '#A86E3E', '#D0A070', '#F0D8B4']),
    'nm_pronghorn': pk.make_ramp(['#2A1A1A', '#5E3A24', '#9C6630', '#CC9248', '#EAC48A', '#FAF2E4']),
    'nm_bighorn': pk.make_ramp(['#1E1A20', '#423832', '#6E5E4E', '#9A8870', '#C6B69C', '#EEE6D8']),
    # ---- people: skin, hair, cloth, steel
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'nm_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'nm_hair': pk.make_ramp(['#140C16', '#2E1C22', '#583428', '#8A5A38', '#C08E5A', '#EED4A6']),
    'nm_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'nm_cloth_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'nm_cloth_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'nm_cloth_green': pk.make_ramp(['#0E2A30', '#14503E', '#1E7A4A', '#46A85A', '#94D28A', '#E4F6D6']),
    'nm_cloth_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'nm_cloth_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    'nm_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # ---- Rio Grande Gorge: the storm's slate cloud and rain, and the basalt talus
    # storm slate: ink cloud (0-2), slate (3-5), lit cloud edges and far light (6-10)
    'nm_gorge_storm': pk.make_ramp(['#14162A', '#24283E', '#383E56', '#565E72', '#868C9A', '#C6C6C2']),
    # basalt talus and benches: dark rubble (0-2), grey brown (3-5), sunlit with pale lichen (6-10)
    'nm_gorge_steel': pk.make_ramp(['#101216', '#262A30', '#40464E', '#686E76', '#A4AAB0', '#E2E6E8']),
    'nm_gorge_basalt': pk.make_ramp(['#141216', '#2A2526', '#463E3A', '#6A5E52', '#948470', '#C8BCA6']),
    'nm_gorge_water': pk.make_ramp(['#0E1414', '#1C2826', '#2E3E3A', '#4A5C54', '#7A8C80', '#C4CEC0']),
    'nm_gorge_talus': pk.make_ramp(['#121014', '#26201F', '#3E3430', '#5E5246', '#8A7C68', '#C2B6A0']),
})
FINE = ('nm_day', 'nm_desert_blue', 'nm_sunset', 'nm_dusk', 'nm_night', 'nm_haze', 'nm_river', 'nm_grass', 'nm_gorge_storm', 'nm_sage')      # ramps laid in quarter steps; the others in half steps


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
    """Round tones to whole steps, so that shapes stay crisp."""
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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.__dict__.update(self.__dict__)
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
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4, keep=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. keep: a mask of pixels never changed."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = [(y, x) for y, x in zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))) if keep is None or not keep[y + 1, x]]
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, float(i)) for i, ch in enumerate('jklmnopqrs')}, **more)


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])



def ridge(T, line, foot, step=1.2, base_lift=0.8, ramp='nm_haze', spurs=(), seed=3):
    """A far range's silhouette from a skyline of (x, row) points down to row `foot`, roughened a little along the crest; it lifts toward the haze at its foot. spurs: (x, row, length, slope)
    slanting ridges a quarter step lighter, so the face is not a flat cut-out."""
    top = curve(line, XX) + 0.7 * (vn(XX / 1.6, 0 * XX, 1.0, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY <= foot)
    lift = base_lift * np.clip((YY - top) / max(1.0, foot - float(np.min(top))), 0, 1)
    T.put(on, ramp, whole(step + lift, 4))
    for x0, y0, length, slope in spurs:
        for i in range(int(length)):
            x, y = x0 + i, y0 + i * slope
            if 0 <= int(round(x)) < N and 0 <= int(round(y)) < N and on[int(round(y)), int(round(x))]:
                T.dot(x, y, ramp, step + 0.5 + lift[int(round(y)), int(round(x))])
    return on


# ---- the gorge in one-point perspective, drawn on the panel: we stand at the river looking up the gorge, so the walls' level ledges and their rims are lines through the vanishing
# point at our eye level, and their upright joints are upright lines

def walls_geometry(P):
    """The panel's partition for a version: which pixels are sky in the slot, the left (lit) wall, the right (shaded) wall, the far wall that closes the gorge at its bend, the banks
    and the river; and for each wall pixel its height up the wall (0 at our eye, 1 at the rim) and its depth coordinate (larger is nearer)."""
    G = P['geo']
    vx, vy, k, foot, close = G['vp'][0], G['vp'][1], G['rim_slope'], G['foot_slope'], G['close_row']
    jitter = np.round(1.6 * (vn(0 * XX + 3.0, YY / 2.6, 1.0, 61) - 0.5) + 0.8 * (vn(0 * XX + 5.0, YY / 1.2, 1.0, 62) - 0.5))
    jr = np.round(1.6 * (vn(0 * XX + 9.0, YY / 2.4, 1.0, 63) - 0.5) + 0.8 * (vn(0 * XX + 11.0, YY / 1.3, 1.0, 64) - 0.5))
    xl = vx - k * (vy - YY) + jitter          # the left rim, for rows above the eye
    xr = vx + k * (vy - YY) + jr
    fl = vx - foot * (YY - vy)                # the walls' feet, for rows below the eye
    fr = vx + foot * (YY - vy)
    above = YY < vy
    # the far wall closing the slot: its top edge a ragged line across the gorge
    far_top = close + 1.2 * (vn(XX / 2.0, 0 * XX, 1.0, 65) - 0.5) + 0.06 * (XX - vx)
    sky = above & (XX > xl) & (XX < xr) & (YY < far_top)
    farwall = above & (XX > xl) & (XX < xr) & ~sky
    left = (above & (XX <= xl)) | (~above & (XX < fl))
    right = (above & (XX >= xr)) | (~above & (XX > fr))
    floor = ~above & ~left & ~right
    # the river between banks of boulders and talus, each bank a strip along a wall's foot
    nearer = np.clip((YY - vy) / (N - vy), 0, 1)
    ragged = lambda s1, s2: (0.4 + 1.6 * nearer) * (2.4 * (vn(0 * XX + s1, YY / 1.6, 1.0, s2) - 0.5) + 1.6 * (vn(0 * XX + s1, YY / 0.6, 1.0, s2 + 10) > 0.62))
    rl = vx - G['river_slope'] * (YY - vy) + ragged(21.0, 66)
    rr = vx + G['river_slope'] * (YY - vy) - ragged(23.0, 67)
    river = floor & (XX > rl) & (XX < rr) & (YY >= vy + 1)
    bank = floor & ~river
    # the walls' own coordinates: depth 1/u and height h, from u the distance to the vanishing point across
    u = np.maximum(np.abs(XX - vx), 0.6)
    h = (vy - YY) / u / (1.0 / k)
    return dict(sky=sky, far=farwall, left=left, right=right, river=river, bank=bank, u=u, h=h, xl=xl, xr=xr)


def shaft_on_wall(p, P):
    """The sun shaft on the lit wall's upper face at pose p: a soft slanting band whose middle slides down the wall and back once a loop, held at each end."""
    w = 0.5 - 0.5 * np.cos(2 * np.pi * np.clip((p - 3) / (BEATS - 6), 0, 1))
    r0, r1 = P['shaft_rows']
    mid = r0 + (r1 - r0) * w
    d = (YY - mid) + 0.55 * (XX - P['geo']['vp'][0] + 20)
    return np.exp(-(d / P['shaft_width']) ** 2)


def paint_walls(T, Gm, p, P):
    """Both walls: stacked basalt flows with upright column joints and level ledges. The left wall takes the storm light on its upper part and the sliding shaft; the right wall is in
    deep shade with lit edges on its ledges and columns. Both darken toward the bottom but keep their texture, never flat black."""
    u, h = Gm['u'], Gm['h']
    t = np.clip(h, -0.4, 1.0)
    depth = 1.0 / u
    near = np.clip((u - 4) / 10, 0, 1)
    # columns: upright joints a few metres apart, at a fixed depth each, so they are upright lines that crowd toward the vanishing point
    col = (depth * 90.0 + 0.8 * vn(depth * 30.0, YY / 9.0, 1.0, 71)) % 1.0
    joint = (col < 0.2) * near
    colour = vn(depth * 45.0, YY / 5.0, 1.0, 72) - 0.5
    # ledges: level tops of the flows, lines through the vanishing point; each flow's tone a little its own
    flow = (t * 7.0 + 0.25 * vn(depth * 12.0, 0 * YY, 1.0, 73)) % 1.0
    ledge = (flow < 0.13)
    bed = vn(np.floor(t * 7.0), 0 * YY + 1.0, 1.0, 74) - 0.5
    sh = shaft_on_wall(p, P) * np.clip((t - 0.25) * 3, 0, 1) * (YY >= P.get('shaft_from', 0))
    lit = 3.7 + 3.4 * np.clip(t, 0, 1) ** 1.2 + 0.7 * colour + 0.6 * bed - 1.0 * joint + 1.5 * ledge * (0.4 + t) + 1.8 * sh + P.get('wall_lift', 0.0)
    lit = np.maximum(lit, 2.0 + 0.5 * colour)
    T.put(Gm['left'], 'nm_gorge_basalt', whole(lit, 2))
    edge = (colour > 0.05)
    shade = 3.0 + 1.6 * np.clip(t, 0, 1) + 0.6 * colour + 0.4 * bed - 0.6 * joint + ledge * edge * (1.8 + 1.0 * np.clip(t, 0, 1)) + 1.2 * ((col > 0.2) & (col < 0.3)) * near * edge
    shade = np.maximum(shade, 2.2 + 0.4 * colour)
    T.put(Gm['right'], 'nm_basalt', whole(shade + P.get('wall_lift', 0.0) * 0.6, 2))
    # each rim's lip: the left lit pale where the storm light catches it, the right a thinner light edge
    xl, xr = Gm['xl'], Gm['xr']
    lipl = Gm['left'] & (np.abs(XX - np.floor(xl)) < 0.5) & (YY < P['geo']['close_row'])
    lipr = Gm['right'] & (np.abs(XX - np.ceil(xr)) < 0.5) & (YY < P['geo']['close_row'])
    T.put(lipl, 'nm_gorge_basalt', whole(np.minimum(8.6, lit + 2.2), 2))
    T.put(lipr, 'nm_basalt', whole(shade + 1.6, 2))
    # the far wall at the bend, closing the slot: hazy with distance, toward the storm's grey
    fw = 4.2 + 0.8 * (vn(XX / 1.5, YY / 3.0, 1.0, 75) - 0.5) + 0.6 * ((YY + 0.3 * XX) % 4 < 0.8)
    T.put(Gm['far'], 'nm_gorge_storm', whole(fw, 4))


def paint_floor(T, Gm, p, P):
    """The ragged banks of boulders and talus along the walls' feet, and the river across the bottom: green-grey water, darker near the banks, with the slot's sky reflected down its
    middle as a pale wavering streak broken by ripples, slow current lines along its length, and a few boulders breaking the surface with foam on their upstream side."""
    G = P['geo']
    vy = G['vp'][1]
    nearer = np.clip((YY - vy) / (N - vy), 0, 1)
    boulders = vn(XX / (0.8 + 2.2 * nearer), YY / (0.6 + 1.6 * nearer), 1.0, 81)
    bank = 4.4 + 2.6 * boulders - 0.6 * nearer + 0.8 * (vn(XX / 0.7, YY / 0.7, 1.0, 82) > 0.7)
    T.put(Gm['bank'], 'nm_gorge_talus', whole(bank, 2))
    # the water's own coordinates: v across the river (-1 at the left bank, 1 at the right), from the river's half width on each row
    rs = np.maximum(G['river_slope'] * (YY - vy), 0.5)
    v = (XX - G['vp'][0]) / rs
    water = 5.9 - 1.6 * np.clip(np.abs(v), 0, 1) ** 1.5 - 0.6 * nearer + 0.3 * (vn(XX / 3.0, YY / 1.0, 1.0, 83) - 0.5)
    river = Gm['river']
    T.put(river, 'nm_gorge_water', whole(water, 2))
    # slow current lines along the river's length, toward the vanishing point, each broken into dashes that change twice a loop
    ph = 2.0 * p / BEATS
    rowh = _hash(0 * XX + 5.0, YY, 85)
    for cv in (-0.62, -0.38, 0.42, 0.66):
        on = river & (np.abs(v - cv) * rs < 0.5) & (((rowh * 3.0 + cv + ph) % 1.0) < 0.55)
        T.put(on, 'nm_gorge_water', whole(water + 1.2, 2))
    # the slot's storm sky reflected down the middle: a pale wavering streak converging to the vanishing point, broken by ripples that shift twice a loop
    wav = 0.10 * np.sin(YY / 2.3 + 1.0) + 0.05 * np.sin(YY / 0.9)
    width = 0.27 + 0.08 * (vn(0 * XX + 2.0, YY / 2.0, 1.0, 86) - 0.5)
    streak = river & (np.abs(v - wav) < width)
    breaks = ((_hash(0 * XX + 7.0, YY, 87) + XX * 0.37 + ph) % 1.0) < 0.2
    T.put(streak & ~breaks, 'nm_gorge_storm', whole(7.3 - 1.0 * nearer + 0 * XX, 4))
    T.put(streak & breaks, 'nm_gorge_water', whole(water + 0.6, 2))
    # a few boulders breaking the surface, pale foam on their upstream (far) side
    for bv, by, bw in P['boulders']:
        cx = G['vp'][0] + bv * G['river_slope'] * (by - vy)
        for dx in range(bw):
            x = int(round(cx)) + dx
            T.dot(x, by, 'nm_gorge_talus', 2.4 + 0.6 * dx)
            if dx < max(1, bw - 1):
                T.dot(x, by - 1, 'nm_gorge_water', 8.6)

def slot_sky(T, Gm, P):
    """The storm in the slot: slate cloud overhead, a paler gap lower down toward the far end, billows with lit lower edges."""
    S = P['sky']
    base = np.interp(YY, [a for a, _ in S['stops']], [b for _, b in S['stops']])
    gx, gy, gs, gr = S['gap']
    gap = gs * np.exp(-((XX - gx) ** 2 + ((YY - gy) * 1.3) ** 2) / gr ** 2)
    lobes = vn(XX / 4.0 + 0.3 * YY, YY / 2.6, 1.0, 41) * 0.75 + vn(XX / 2.0, YY / 1.4, 1.0, 45) * 0.25
    below = np.roll(lobes, -1, 0)
    rim = np.clip((lobes - below) * 5, 0, 1)
    s = base + gap + S['billow'] * ((lobes - 0.5) + 0.8 * rim)
    if 'text_cap' in S:
        cap, soft = S['text_cap']
        over = np.maximum(0, s - (cap - soft))
        held = (cap - soft) + soft * (1 - np.exp(-over / soft))
        s = np.where(YY <= 26, np.where(over > 0, held, s), s)
    T.put(Gm['sky'], 'nm_gorge_storm', whole(np.clip(s, 0, 10), 4))


def rain(im, Gm, P):
    """Rain hanging from the cloud in the slot: soft slanting streaks mixed toward the storm's grey."""
    R = P['rain']
    a = np.zeros((N, N))
    for x0, x1, lean, top, strength in R['curtains']:
        xs = XX - lean * (YY - top)
        inside = ease((xs - x0) / 2.0) * ease((x1 - xs) / 2.0) * ease((YY - top) / 3.0)
        streak = 0.6 + 0.4 * vn(xs / 1.4, YY / 10.0, 1.0, 43)
        a = np.maximum(a, inside * streak * strength)
    a = np.round(a * 8) / 8 * (Gm['sky'] | Gm['far'])
    col = colours('nm_gorge_storm', np.full((N, N), R['tone']))
    return im * (1 - a[..., None]) + col * a[..., None]


# ---- the bridge: high across the slot, a slender silhouette of pale steel against the cloud

def paint_bridge(T, Gm, P):
    """A level deck of one row from rim to rim, its ends resting a few pixels onto each wall; under it a fine Warren web, symmetrical about the slot's middle column with nothing under
    the deck on that column, deepest over the two piers; the piers slim tapered columns down the walls' faces to a ledge, outside the slot."""
    B = P['bridge']
    y = B['row']
    xl, xr = int(np.floor(Gm['xl'][y, 0])), int(np.ceil(Gm['xr'][y, 0]))
    x0, x1 = xl - B['rest'], xr + B['rest']
    xm = (x0 + x1) / 2.0
    pl, pr = xl - 1, xr + 1
    for x in range(x0, x1 + 1):
        T.dot(x, y, 'nm_gorge_steel', B['deck'])
        for yy in (y - 1, y + 1):
            if not Gm['sky'][yy, x]:
                T.step[yy, x] = min(T.step[yy, x], 4.5)      # a rim's pale lip stops short of the deck, so lip and deck make no plus
    for x in range(x0 + 1, x1):
        k = abs(x - xm)
        if k < 1:
            continue                       # the middle column stays open under the deck: no upright meets the deck there
        to_pier = min(abs(x - pl), abs(x - pr))
        if int(np.floor(k)) % 2 == 1:
            T.dot(x, y + 1, 'nm_gorge_steel', B['web'])
        if to_pier <= 2:
            T.dot(x, y + 2, 'nm_gorge_steel', B['web'] + 0.4)      # the chord, deepest over the piers
    for x, dx in ((pl, -1), (pr, 1)):
        for yy in range(y + 3, y + 3 + B['pier']):
            T.dot(x, yy, 'nm_granite', B['pier_tone'] - 0.15 * (yy - y))
            if yy >= y + 3 + B['pier'] // 2:
                T.dot(x + dx, yy, 'nm_granite', B['pier_tone'] - 1.0 - 0.15 * (yy - y))


# ---- the ram: a few pixels on a lit ledge near the left rim, facing the slot, the curled horn in silhouette against the cloud

RAM_STAND = ['.....hh..',
             '....hkkh.',
             '.....hhbm',
             'wbbbbbbb.',
             'wbbbbbb..',
             '.d.d..d.d']
RAM_STRIDE = RAM_STAND[:5] + ['d..d.d..d']
RAM_ART = RAM_FACE = {'stand': RAM_STAND, 'stride': RAM_STRIDE}
RAM_INK = dict(b=('nm_bighorn', 1.6), s=('nm_bighorn', 2.0), d=('nm_bighorn', 1.8), w=('nm_bighorn', 9.4), m=('nm_bighorn', 8.4), h=('nm_bighorn', 7.8), k=('nm_bighorn', 1.2))


def ram_at(p):
    """The ram's (pose, shift) at pose p: it stands, steps once toward the slot, stands, and later steps back to where it began, so the loop closes."""
    if p in (8, 9):
        return 'stride', 1 if p == 9 else 0
    if 10 <= p < 22:
        return 'stand', 1
    if p in (22, 23):
        return 'stride', 1 if p == 22 else 0
    return 'stand', 0


def ram_ledge(T, P):
    """The lit ledge the ram stands on, jutting a little from the left wall into the slot."""
    R = P['ram']
    for x in range(R['x'] - 1, R['x'] + 11):
        T.dot(x, R['foot'] + 1, 'nm_gorge_basalt', 7.4 if x < R['x'] + 8 else 6.0)
        T.dot(x, R['foot'] + 2, 'nm_gorge_basalt', 3.6)


# ---- the plan of each version

PLAN = {
    True: dict(
        geo=dict(vp=(32.5, 44.0), rim_slope=0.235, foot_slope=2.7, river_slope=1.55, close_row=30.0),
        sky=dict(stops=[(0, 3.0), (10, 4.0), (20, 5.6), (30, 7.0)], gap=(33, 22, 1.6, 6), billow=1.1),
        rain=dict(curtains=[(26, 30, 0.25, 15, 0.45), (35, 39, 0.3, 17, 0.5)], tone=4.6),
        shaft_rows=(2.0, 22.0), shaft_width=3.5,
        bridge=dict(row=6, rest=2, deck=8.4, web=6.8, pier=3, pier_tone=5.6),
        ram=dict(x=19, foot=15), wall_lift=1.4,
        boulders=[(-0.5, 55, 2), (0.42, 59, 3), (-0.18, 62, 3), (0.3, 50, 1)],
    ),
}
PLAN[False] = dict(PLAN[True],
                   geo=dict(vp=(32.5, 52.0), rim_slope=0.235, foot_slope=2.9, river_slope=1.6, close_row=40.0),
                   sky=dict(stops=[(0, 2.8), (12, 3.4), (26, 4.6), (40, 6.2)], gap=(33, 33, 1.4, 5), billow=1.0, text_cap=(5.75, 0.9)),
                   rain=dict(curtains=[(28, 31, 0.25, 29, 0.45), (35, 38, 0.3, 30, 0.5)], tone=4.6),
                   shaft_rows=(30.0, 40.0), shaft_width=3.0, shaft_from=28,
                   bridge=dict(row=29, rest=2, deck=8.4, web=6.8, pier=3, pier_tone=5.6),
                   ram=dict(x=15, foot=42), wall_lift=2.2, boulders=[(-0.5, 58, 2), (0.42, 61, 2), (0.3, 56, 1)])


def scene(art, p=0):
    P = PLAN[art]
    Gm = walls_geometry(P)
    T = Tones()
    slot_sky(T, Gm, P)
    paint_walls(T, Gm, p, P)
    paint_floor(T, Gm, p, P)
    paint_bridge(T, Gm, P)
    ram_ledge(T, P)
    kind, dx = ram_at(p)
    T.sprite((RAM_ART if art else RAM_FACE)[kind], P['ram']['x'] + dx, P['ram']['foot'], RAM_INK)
    uncross(T)
    return T, Gm


def text_hold(im):
    """On the face, the rows under the clock and the date are held under the light text pair's reach, so both stay legible over the walls as over the sky."""
    cap = colours('nm_gorge_storm', np.array(5.75)) @ np.array([0.299, 0.587, 0.114])
    lum = im @ np.array([0.299, 0.587, 0.114])
    k = np.where((YY <= 26) & (lum > cap), cap / np.maximum(lum, 1), 1.0)
    return im * k[..., None]


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T, Gm = scene(art, p)
    T.lay(im)
    im = rain(im, Gm, PLAN[art])
    return im if art else text_hold(im)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'gorge')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_day', i / 10))) for t in TEXT for i in range(44, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    skies = {'storm in the slot': [(y, pk.shade('nm_gorge_storm', s)) for y, s in PLAN[False]['sky']['stops']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
