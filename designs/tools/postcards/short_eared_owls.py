"""short-eared-owls: a short-eared owl drops into the snowy prairie grass at dusk and comes up with the long ears it never had; Iowa, for 9 February 2029, on a 64x64 LED panel.

The picture. A wide, open tallgrass prairie under snow, at the last light. A band of orange lies along a flat, low horizon and the sky goes up from it through rose to violet. The snow is lilac with a little rose on the drifts; russet bunches of dead bluestem stand in it, all leaning one way. Far off is one farm: a windbreak, a house with snow on the roof, one lit window that never flickers. Three short-eared owls float low over the grass at three distances. The nearest is large enough to show the round pale face, the long buff wings that bend at the wrist, with a dark patch on the bend, feather lines and dark barred tips, and the short tail.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The near owl floats in with slow, deep wing beats, hangs on the wind and looks down, then lifts its wings and drops into the grass. Powder flies; for a moment there is only grass. Two long straws come up, then the round face under them: a short-eared owl with long ears at last. Another owl, passing, stops in the air to stare. The first looks at it, looks ahead with its eyes shut, and looks after it as it flies on. Then it takes off, the straw slides from its head, and it floats over the grass again.

How the loop closes. The near owl goes into the grass in view, comes out of the same bunch in view, and the wind carries it back to the place where it began. The second owl flies out of the picture at the right, over the edge, and comes in again over the left edge, always the same way. The far owl goes to and fro on a flat oval. Nobody appears or vanishes inside the picture. The powder falls where snow lies. The light does not change.

The face. The horizon is lower, so that clock and date stand on plain violet sky with the light text pair; nothing changes at x 10-54 above row 28. The clouds are left out. The tale is the same in both versions.

Facts. The National Park Service gives a length of 35 to 43 cm and a wingspan of 86 to 102 cm, bright yellow eyes rimmed in black in a pale face, a dark mark at the wrist under the wing, ear tufts that are hard to see, and a buoyant, irregular flight close to the ground, sometimes hovering, mostly around dawn and dusk. The Missouri Department of Conservation calls the flight mothlike and says that the owls roost on the ground in dry grass, sometimes twenty or more together. The Iowa Department of Natural Resources calls the bird mostly a winter visitor to the larger grasslands of southern and western Iowa, and endangered in the state. The United States Fish and Wildlife Service shows one at Neal Smith National Wildlife Refuge in Iowa. Big bluestem grows six to eight feet high (Illinois Department of Natural Resources), is russet in winter (Missouri Botanical Garden) and stays standing (Morton Arboretum).

Sizes. The near owl is about 36 px from wing tip to wing tip in a glide, so about 38 px to the metre; its head is drawn somewhat too large to hold a face. The second owl is drawn at 0.56 of that, the far one is 9 px wide.

Where it departs from them. The near grass is far too low for bluestem beside an owl of this size: at its true height it would hide the prairie, so read it as grass bent and buried by snow. The colours of the wings are paler and plainer than the bird's streaks. The straws are a joke. Whether an owl would stop in the air to look at another is not claimed.

Set here: the ramps ia_owldusk, ia_dusksnow and ia_bluestem; `wing` with `WINGS`, `raised` with `RAISED` and `RAISED_SMALL`, `owl` with `HEADS` and `BODY`, `PEEP`, `small`, `FAR`; `sky`, `farm`, `blade`, `clump`, `prairie`, `stubble`, `near_grass` with `BUNCHES`, `puff`, `tuft`, `sunk`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'short-eared-owls'
FRAMES, SPEED = 48, 200
META = {"title": "Owls at Dusk", "category": "nature",
        "description": "Last light on a snowy Iowa prairie: short-eared owls drift over the tall grass like big moths, a farm light far behind them. One drops into the grass and comes up with the longest ears on the prairie. "
                       "#owl #iowa #pixelart"}
# the series' text pairs: dark for clear mornings, pale and pink skies; light for dusk, moonrise, night and lamplight
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ia_owlwing': pk.make_ramp(['#2E2230', '#5E4840', '#967654', '#C8A678', '#E8D0A6', '#FCF2DC']),
    'ia_owldusk': pk.make_ramp(['#28245C', '#51408A', '#9A5C90', '#E8783E', '#FCB04E', '#FFE6A0']),
    'ia_dusksnow': pk.make_ramp(['#322C60', '#5E5694', '#8C80B4', '#BEA8C6', '#E8C8C4', '#FFE4C4']),
    'ia_bluestem': pk.make_ramp(['#2A1C3C', '#5A3040', '#925036', '#C67E42', '#ECB46C', '#FFE4AE']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'ia_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ia_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
})
# drawn in quarter steps
FINE = ('ia_owldusk', 'ia_dusksnow',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the big owl: long wings as strips of feathers, each pose set by hand; heads and bodies in letters
# a wing: five cuts from the shoulder to the tip, each (leading edge x, y, trailing edge x, y), in pixels from the middle of the back
def wing(T, cx, cy, cuts, top, dim=0.0, size=1.0, flip=False):
    """One wing. top: we see its brown upper side with the pale patch in the hand; else the pale underside. Both have a dark patch at the wrist and dark tips."""
    q = 5
    got = np.full((N * q, N * q, 2), np.nan)
    C = np.array(cuts, float) * size
    if flip:
        C[:, (0, 2)] *= -1
    n = len(C) - 1
    for i in range(n):
        for s in np.linspace(0, 1, 60):
            lead, trail = C[i, :2] * (1 - s) + C[i + 1, :2] * s, C[i, 2:] * (1 - s) + C[i + 1, 2:] * s
            for t in np.linspace(0, 1, 50):
                x, y = (lead + (trail - lead) * t + (cx + .5, cy + .5)) * q
                if 0 <= x < N * q and 0 <= y < N * q:
                    got[int(y), int(x)] = (i + s) / n, t
    tile = got.reshape(N, q, N, q, 2).transpose(0, 2, 1, 3, 4).reshape(N, N, q * q, 2)
    full = np.isfinite(tile[..., 0]).sum(-1)
    on = full >= q * q * .46
    u = np.where(on, np.nansum(tile[..., 0], -1) / np.maximum(full, 1), 0)
    v = np.where(on, np.nansum(tile[..., 1], -1) / np.maximum(full, 1), 0)
    if top:
        step = np.where(v < .42, 4.6, 5.8)                                      # coverts, then flight feathers
        step = np.where((u > .58) & (u < .84) & (v > .22), 7.6, step)            # the buff window in the hand
        step = np.where((v > .74) & (u < .84) & (np.floor(u * 9) % 2 == 0) & (size > .7), 3.8, step)      # bars at the trailing edge
        step = np.where((u > .46) & (u < .58) & (v < .55), 1.8, step)
        step = np.where(u > .86, 2.4, step)
    else:
        step = np.where(v < .30, 7.6, 8.4)
        step = np.where((v > .72) & (u < .84), 6.8, step)
        step = np.where((u > .47) & (u < .60) & (v < .48), 1.8, step)
        step = np.where((u > .74) & (u < .82) & (v > .3), 5.0, step)             # two bars, then the dark tip
        step = np.where(u > .89, 2.6, step)
    T.put(on, 'ia_owlwing', step - dim)
    return on


INK = dict(f=('ia_owlwing', 6.4), w=('ia_owlwing', 9.6), c=('ia_owlwing', 8.4), b=('ia_owlwing', 7.0), t=('ia_owlwing', 5.4), m=('ia_owlwing', 3.8), d=('ia_owlwing', 2.0), k=('ia_owlwing', .2), Y=('ia_paint_yellow', 6.6))
# heads: (columns left of the neck, rows above it, picture)
HEADS = {
    # flying to the left and a little toward us: two round eyes in a pale disc
    'fly': (7, 5, ['..ttttt..',
                   '.tbbbbbt.',
                   'tttccttct',
                   'tYYccYYtt',
                   'tkYcckYtt',
                   'bccccccbt',
                   '.tcddcbt.',
                   '..tttt...']),
    # looking down
    'down': (7, 3, ['..ttttt..',
                    '.tbmbmbt.',
                    'tbtbtbtbt',
                    'tttccttct',
                    'tYYccYYtt',
                    'tkYcckYtt',
                    '.cccccct.',
                    '..cddc...']),
}
# wings: (near wing, near side up?, far wing, far side up?)
WINGS = {
    'level': ([(0, 3, 3.5, -1), (5, 4.5, 8.5, -1), (9, 5.5, 13, .5), (13, 6, 16, 2), (18, 6, 18.5, 5)], True,
              [(-3, 0, 0, -2.5), (-6, -1.5, -3, -5), (-9, -3, -6, -7), (-12, -5, -9.5, -8), (-14.5, -7.5, -13.5, -8.5)], True),
    'low': ([(0, 3, 3.5, -1), (5, 5, 9, -.5), (8, 8.5, 13, 2.5), (10.5, 12, 15, 7), (13, 15.5, 14.5, 14)], True,
            [(-3, 0, 0, -2.5), (-6, -.5, -3, -4.5), (-9, 0, -6, -4.5), (-12, 1.5, -9, -3), (-14, 4, -12.5, 1.5)], True),
}
# raised wings, drawn by hand: (first column, first row from the middle of the back, picture); the near one shows its pale underside, the far one its brown upper side
# both bend at the wrist, where the dark mark lies: the arm rises steeply, the hand sweeps back and tapers to a barred, dark tip
RAISED = {
    'glide': ((0, -10, ['............cccmcdd.',
                         '......ddccccccfmcmdd',
                         '.....cdddffffccmcmcm',
                         '....ccddfccccfccccm.',
                         '....ccffcccffccccct.',
                         '...cccfccccfcccct...',
                         '...ccfccccfccccct...',
                         '..cccfcccfccct......',
                         '..ccfccccfccct......',
                         '..ccfcccfct.........',
                         '.ccfccccfct.........',
                         '.ccfccct............',
                         '..ccft..............']),
              (-15, -11, ['dd.............',
                          'dmdt...........',
                          '.dtmtb.........',
                          '..mtbbtm.......',
                          '...tbbbttm.....',
                          '....dtbbttm....',
                          '....dddttttm...',
                          '.....ddtttmttm.',
                          '.......tttttmtt',
                          '.........ttttt.',
                          '...........ttt.'])),
    'high': ((0, -17, ['...............cdd',
                         '.............cmcdd',
                         '...........cccmcmd',
                         '.........cccfcmcm.',
                         '.......ccccfccccm.',
                         '......dcccfccfcct.',
                         '.....dddcfccfccct.',
                         '.....dddfcccfct...',
                         '....ccdfcccfccct..',
                         '....ccfccccfccct..',
                         '....ccfcccfct.....',
                         '...ccfccccfcct....',
                         '...ccfcccfccct....',
                         '...ccfcccct.......',
                         '..ccfccccct.......',
                         '..ccfccct.........',
                         '..ccfcct..........',
                         '..ccfct...........',
                         '...cct............']),
             (-12, -16, ['.dd.........',
                         '.dmdm.......',
                         '..dtmt......',
                         '..mbtmt.....',
                         '..tbbtt.....',
                         '..tbbttm....',
                         '..dtbbtm....',
                         '..ddtbttm...',
                         '..dddtttm...',
                         '...tdttttm..',
                         '....tttmttm.',
                         '.....tttmtt.',
                         '......ttttmt',
                         '.......tttt.',
                         '........ttt.',
                         '.........tt.'])),
    'drop': ((0, -17, ['............dd',
                         '..........cmdd',
                         '........cccmcd',
                         '.......ccfcmm.',
                         '......dccfcct.',
                         '.....ddcfccct.',
                         '.....ddfccct..',
                         '....cddfcccct.',
                         '....ccfcccct..',
                         '....ccfccct...',
                         '...ccfccccct..',
                         '...ccfccct....',
                         '...ccfccct....',
                         '...ccfcct.....',
                         '..ccfccct.....',
                         '..ccfct.......',
                         '..ccfct.......',
                         '..ccft........',
                         '...ct.........']),
             (-3, -18, ['......dd',
                        '.....dmd',
                        '....dtmm',
                        '....tbtm',
                        '...tbbt.',
                        '..dtbbt.',
                        '..ddtbtm',
                        '.dddttm.',
                        '.tdtttm.',
                        '..tttm..',
                        '..ttmt..',
                        '..tttm..',
                        '...ttm..',
                        '...ttt..',
                        '...tt...',
                        '...tt...'])),
    'tuck': ((0, -11, ['........dd',
                         '......cmdd',
                         '.....ccmcm',
                         '....dccfcm',
                         '...dddfcct',
                         '...cddfcct',
                         '..cccfct..',
                         '..ccfccct.',
                         '..ccfct...',
                         '.ccfct....',
                         '.ccft.....',
                         '.cct......',
                         '..t.......']),
             (-1, -12, ['...dd', '..dmd', '..tbt', '.dtbt', '.ddtm', 'ddttm', '.tttm', '.ttm.', '..tt.', '..tt.'])),
}
# the same two poses for the second owl, a little over half as large
RAISED_SMALL = {
    'glide': ((0, -6, ['.......ccmdd',
                        '...ddccccmd.',
                        '..cddffccmc.',
                        '..ccfccccct.',
                        '.ccfccct....',
                        '.ccfct......',
                        '.cct........']),
              (-8, -6, ['dd......', 'dmtt....', '.ttbbt..', '..dtbtt.', '..ddttmt', '....tttt', '......tt'])),
    'high': ((0, -10, ['.........dd',
                         '.......cmcd',
                         '.....cccmm.',
                         '...ddcfcct.',
                         '...ddfccct.',
                         '..ccfcct...',
                         '..ccfccct..',
                         '..ccfct....',
                         '.ccfct.....',
                         '.cft.......',
                         '.ct........']),
             (-6, -9, ['.dd...', '.dmt..', '.tbm..', '.tbt..', '.dbtm.', '.ddttm', '..tttm', '...ttt', '....tt'])),
}


def raised(T, x, y, part, dim=0.0, flip=False):
    """One hand-drawn raised wing; flip: the bird flies to the right."""
    x0, y0, rows = part
    wide = max(map(len, rows))
    left = round(x) + (1 - x0 - wide if flip else x0)
    T.sprite([r.ljust(wide, '.') for r in rows], left, round(y) + y0 + len(rows) - 1, {k: (r, s - dim) for k, (r, s) in INK.items()}, flip)


BODY = ['..btt...',
        '.bbttt..',
        'cbtbttm.',
        'cctbtbtm',
        '.ccbtbtm',
        '..cccbtt',
        '....cbbt']


def owl(T, x, y, wings, head, dim=0.0, body=True):
    """The near owl in the air, its back at column x and row y, flying to the left and a little toward us."""
    up = RAISED.get(wings)
    if up:
        raised(T, x, y, up[1], dim)
    else:
        near, a, far, b = WINGS[wings]
        wing(T, x, y, far, b, dim + .4)
    for j, row in enumerate(['mtm.', 'btbt', 'dmdm']):                          # a short tail
        for i, ch in enumerate(row):
            if ch in INK:
                T.dot(x + 4 + i, y + 3 + j, INK[ch][0], INK[ch][1] - dim)
    T.sprite(BODY, x - 3, y + 5, {k: (r, s - dim) for k, (r, s) in INK.items()})
    if up:
        raised(T, x, y, up[0], dim)
    else:
        wing(T, x, y, near, a, dim)
    left, above, rows = HEADS[head]
    T.sprite(rows, x - 3 - left + 2, y - above + len(rows) - 1 + 1, {k: (r, s - (0 if k == 'Y' else dim)) for k, (r, s) in INK.items()})


# heads that look out of the grass
PEEP = {
    'front': ['..tmbmt..',
              '.tbbtbbt.',
              'tffcbcfft',
              'tYYfwfYYt',
              'tkYfwfkYt',
              'tccwdwcct',
              '.tcwwwct.',
              '..tbcbt..',
              '.tbtbtbt.',
              'mtbtbtbtm'],
    'left': ['..mtttm..',
             '.bbbttmt.',
             'bttbbttm.',
             'cYYtcbtt.',
             'ckYtcbtm.',
             'cffccbtt.',
             'dwwcbttm.',
             '.cbbttm..',
             '.tbtbttm.',
             'btbtbttmm'],
}
PEEP['right'] = [r[::-1] for r in PEEP['left']]
PEEP['shut'] = PEEP['front'][:2] + ['tbccbccbt'] + ['tcccwccct', 'tmmcwcmmt'] + ['tccwdwcct'] + PEEP['front'][6:]
SMALL = {'body': ['.cbt...',
                  'ckcbt..',
                  'cccbbtm',
                  '..cbtmt'],
         'down': ['..tt...',
                  '.bbbt..',
                  'ccbbttm',
                  'kccbtmt']}


def small(T, x, y, wings, dim=0.0, look='body', right=True):
    """An owl farther off, a little over half as large; right: it flies to the right."""
    ink = {k: (r, s - dim) for k, (r, s) in INK.items()}
    k = -1 if right else 1
    if wings in RAISED_SMALL:
        raised(T, x, y, RAISED_SMALL[wings][1], dim, right)
        raised(T, x, y, RAISED_SMALL[wings][0], dim, right)
    else:
        near, a, far, b = WINGS[wings]
        wing(T, x, y, far, b, dim + .4, .56, right)
        wing(T, x - k * .5, y - 1, near, a, dim, .56, right)
    T.sprite(SMALL[look], round(x) - 3, y + 2, ink, right)


# the farthest owl, seen against the band of light: pale brown over dark
FAR = {'high': ['m.....m', '.m...mm', '.tm.mt.', '..bct..', '...t...'],
       'glide': ['m.......m', '.mt...tm.', '..tbctt..', '....t....'],
       'level': ['.........', 'mmtt.ttmm', '..tbct...', '....t....'],
       'low': ['.........', '..ttttt..', '.m.bc..m.', 'm...t...m']}


# ---- the plan of each version

# hor: the horizon's row; top: the row where the near grass begins; sky: (row, step) stops
PLAN = {
    True: dict(hor=36, top=49, sky=[(0, .5), (10, 1.4), (18, 2.4), (24, 3.8), (29, 5.6), (34, 7.4), (36, 8.4)]),
    False: dict(hor=41, top=53, sky=[(0, .8), (12, 1.5), (25, 2.3), (28, 3.2), (32, 5.0), (37, 6.8), (41, 8.4)]),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def sky(T, art):
    P = PLAN[art]
    st = sky_steps(P['sky'], YY)
    glow = np.exp(-((XX - 40) / 26.0) ** 2) * np.clip(1 - (P['hor'] - YY) / 12.0, 0, 1)      # brightest where the sun went down
    T.put(YY < 64, 'ia_owldusk', whole(st + .9 * glow, 4))
    for x0, x1, y, by in CLOUDS[art]:
        t = (XX - x0) / (x1 - x0)
        on = (t >= 0) & (t <= 1) & (np.abs(YY - y - .9 * (vn(XX / 5.0, YY * 0 + y, 1.0, 5) - .5)) < 1.15 * np.sin(np.pi * np.clip(t, 0, 1)) ** .6)
        T.lift(on, by)
        T.lift(on & shifted(on, 0, 1) & ~shifted(on, 0, -1), .8)


CLOUDS = {True: [(34, 60, 7, .9), (-8, 13, 11, 1.0), (44, 70, 16, 1.0)], False: []}


def farm(T, art):
    """A farm on the horizon: a low windbreak, a house with snow on the roof and one lit window that burns all the time."""
    H, x = PLAN[art]['hor'], FARM
    T.put(YY == H, 'ia_hillside', 2.6 + .5 * (vn(XX / 4.0, YY, 1.0, 3) > .5))   # far land, one dark line
    for i, up in enumerate((1, 2, 3, 3, 2, 2, 1)):                             # a windbreak, one low rounded clump
        for j in range(up):
            T.dot(x - 9 + i, H - 1 - j, 'ia_hillside', 1.4 + .5 * j)
    T.put(box(x, H - 3, x + 8, H - 1), 'ia_hillside', .5)                       # the house, dark against the band
    T.put(box(x - 1, H - 4, x + 8, H - 4), 'ia_dusksnow', 4.4)                  # snow on its roof: straight slopes, square eaves
    T.put(box(x + 1, H - 5, x + 6, H - 5), 'ia_dusksnow', 5.6)
    T.put(box(x + 3, H - 2, x + 4, H - 2), 'ia_lamp', 8.4)


FARM = 51


def blade(T, x, foot, tall, lean, name, low, high):
    """One stem or leaf: rises, then bends away from the wind."""
    x0 = None
    for j in range(int(round(tall)) + 1):
        s = j / max(1.0, tall)
        xx = x + lean * s ** 2.2
        T.dot(xx, foot - j, name, low + (high - low) * s)
        if x0 is not None and abs(round(xx) - x0) > 1:
            T.dot((xx + x0) / 2, foot - j, name, low + (high - low) * s)
        x0 = round(xx)


def clump(T, x, foot, tall, wide, n, r, dark=0.0):
    """A bunch of tallgrass from one root: stems that fan out a little and all lean to the right, the darker leaves behind, the light stems last."""
    for i in range(n):
        s = i / max(1, n - 1)
        k = (i * 7 + 3) % n / max(1, n - 1)                                     # not from left to right, or it is a comb
        up = tall * (1 - .9 * (k - .45) ** 2) * r.uniform(.72, 1.0) * (.72 + .28 * s)
        lean = tall * (.24 + .62 * (k - .42)) * r.uniform(.8, 1.2)
        blade(T, x + wide * (k - .5), foot - int(r.uniform() < .4) - round(2.2 * abs(k - .5) ** 1.5 * wide / 4), up, lean, 'ia_bluestem', 1.4 + .8 * s - dark, 3.0 + 4.4 * s * r.uniform(.8, 1.1) - dark)


def prairie(T, art):
    """Snow with tallgrass standing out of it: thin level strips far off, then bunches, larger and wider apart toward us."""
    H = PLAN[art]['hor']
    d = np.maximum(YY - H, 0)
    T.put(YY > H, 'ia_dusksnow', whole(np.clip(5.05 - .10 * d, 3.1, 9), 4))
    for k, (at, bend, wide, lie) in enumerate(((3.0, 1.2, 21.0, 4), (6.0, 1.6, 27.0, 15), (9.5, 2.2, 31.0, 0), (14.5, 2.6, 37.0, 22))):       # long low drifts: a crest with the west's light on it, blue shade below
        c = at + bend * np.sin((XX + lie) / wide * 2 * np.pi) + .5 * (vn(XX / 4.0, YY * 0, 1.0, 60 + k) - .5)
        q = d - np.round(c)
        T.lift((YY > H) & (q >= -1) & (q < 0) & (d > 3) & (np.cos((XX + lie) / wide * 2 * np.pi) > -.75), 1.2)
        T.lift((YY > H) & (q >= 0) & (q < 1.6 + .16 * at) & (d > 3), -.7)
    far = (d > 0) & (d < 3) & ~((XX > 45) & (XX < 63))
    T.put(far & (vn(XX / 7.0, YY / .8, 1.0, 14) > .60), 'ia_bluestem', whole(4.0 + 1.2 * (vn(XX / 2.0, YY, 1.0, 15) - .5), 2))
    r = np.random.RandomState(11)
    y = H + 8.0
    while y < 60:
        dd = y - H
        gap = 3.4 + .42 * dd
        x = -r.uniform(0, gap) - 2
        while x < 66:
            if vn(x / 11.0, y / 3.0, 1.0, 12) > .50 and not (5 < x < 34 and dd > 3) and not ((x > 40 or x < 7) and dd > 9) and not (46 < x < 60) and not (27 < x < 38):
                clump(T, x, round(y), 1.6 + .42 * dd, .5 + .08 * dd, 3 + int(dd / 4), r, -max(0, 1.2 - .12 * dd))
            x += gap * r.uniform(.7, 1.3)
        y += 1.5 + .10 * dd


def stubble(T, art):
    """Short stems that just stick out of the open snow."""
    H = PLAN[art]['hor']
    r = np.random.RandomState(21)
    for i in range(17):
        x, dd = r.uniform(0, 64), 4 + 12 * r.uniform()
        if vn(x / 9.0, dd / 4.0, 1.0, 71) > .4 and not 8 < x < 31 and not 44 < x < 57:
            for k in range(1 + (dd > 8)):
                blade(T, x + 1.6 * k, round(H + dd), 1 + .14 * dd - k, .8 + .06 * dd, 'ia_bluestem', 2.8, 5.0)


def near_grass(T, art, sway=0):
    """The drift right in front of us and the bunches that stand in it, bent to the right by the winter's west wind. The owl goes in behind them."""
    F = PLAN[art]['top']
    g = F + 9.5 - 1.6 * np.sin((XX + 6) / 13.0) - .8 * (vn(XX / 6.0, YY * 0, 1.0, 8) - .5)
    g = np.minimum(g, 62)
    on = YY >= np.round(g)
    d = YY - np.round(g)
    T.put(on, 'ia_dusksnow', whole(np.where(d < 1, 6.4, 5.0 - .35 * d + 1.2 * (vn(XX / 9.0, YY / 1.6, 1.0, 9) - .5)), 4))
    r = np.random.RandomState(5)
    for x, tall, wide, n in BUNCHES:
        tall *= 1.0 if art else .8
        if x < 0 or x > 40:
            clump(T, x, int(round(g[0, min(63, max(0, int(x)))])) + 2, tall, wide, n, r)
    r = np.random.RandomState(9)
    for x, tall, wide, n in BUNCHES:                                            # the bunch it hides in, thick to the ground
        if 0 <= x <= 40:
            tall *= 1.0 if art else .85
            clump(T, x + sway * .5, int(round(g[0, int(x)])) + 2, tall + (abs(x - DROP) < 4) * sway * .3, wide, n, r)
    for x, tall, wide, n in BUNCHES:                                            # snow banked round the roots
        y = int(round(g[0, min(63, max(0, int(x)))])) + 2
        on = np.abs(XX - x - .4) / (wide * .6 + 3.4) + np.abs(YY - y + .4 + 1.6 * (vn(XX / 1.6, YY * 0, 1.0, 33) - .5)) / 2.7 < 1
        T.put(on, 'ia_dusksnow', 4.4)
        T.lift(on & ~shifted(on, 0, 1), 1.4)


BUNCHES = [(-3, 15, 4, 10), (10, 11, 3, 7), (14, 8, 4, 9), (19, 9, 4, 10), (24, 8, 4, 10), (33, 13, 3, 8), (47, 12, 3, 9), (52, 16, 4, 13), (63, 12, 3, 9)]
DROP = 19                                                                       # the column where one goes into the grass


# ---- the tale, by pose
# the near owl in the air: column, row in the art, row on the face, wings, head
AIR = {0: (29, 34, 44, 'glide', 'fly'), 1: (28, 34, 44, 'glide', 'fly'), 2: (27, 34, 44, 'level', 'fly'), 3: (26, 33, 44, 'low', 'fly'), 4: (25, 33, 44, 'level', 'fly'), 5: (24, 33, 45, 'glide', 'fly'),
       6: (23, 33, 46, 'high', 'fly'), 7: (22, 33, 46, 'high', 'down'), 8: (22, 32, 46, 'high', 'down'), 9: (22, 33, 47, 'high', 'down'), 10: (21, 34, 47, 'high', 'down'),
       11: (21, 40, 51, 'drop', 'down'), 12: (20, 48, 57, 'drop', 'down'), 13: (19, 53, 58, 'tuck', 'down'),
       26: (19, 48, 57, 'tuck', 'fly'), 27: (20, 47, 56, 'high', 'fly'), 28: (20, 45, 52, 'glide', 'fly'), 29: (22, 41, 49, 'glide', 'fly'), 30: (25, 38, 47, 'glide', 'fly'), 31: (28, 35, 45, 'glide', 'fly')}
# the head in the grass: rows it stands above the near grass, view
HEAD = {18: (2, None), 19: (6, 'front'), 20: (10, 'front'), 21: (10, 'left'), 23: (10, 'shut'), 24: (10, 'right'), 26: None}
# the snow thrown up: lumps of powder (columns from the place, rows over the grass, half width, half height), and how light
PUFF = {12: ([(-4, 0, 1.6, 1.0), (5, 0, 1.6, 1.0)], 7.6),
        13: ([(-6, 1.5, 2.4, 1.8), (6, 2, 2.4, 2.0), (0, 0, 3, 1)], 8.8),
        14: ([(-8, 3, 2.4, 1.7), (-4, 4.5, 2.6, 2.2), (1, 3, 3.2, 2.2), (6, 5.5, 2.6, 2.4), (10, 3.5, 2.2, 1.6)], 8.8),
        15: ([(-8, 2, 1.6, .9), (0, 4, 2.0, 1.2), (3, 5, 2.6, 1.7), (11, 6, 2.0, 1.1), (13, 3, 1.4, .8)], 7.8),
        16: ([(-6, 1.5, 1.4, .7), (1, 3, 1.8, .9), (8, 3.5, 2.0, 1.0), (14, 3, 1.4, .7)], 6.9),
        27: ([(-6, 1, 1.6, 1.0), (7, 1.5, 1.8, 1.2)], 7.8), 28: ([(-5, 0, 1.4, .8), (8, 1.5, 1.6, .9)], 7.0)}


def puff(T, art, p):
    if p in PUFF:
        lumps, step = PUFF[p]
        for x, y, a, b in lumps:
            q = np.hypot((XX - DROP - x) / a, (YY - PLAN[art]['top'] - 3 + y) / b) + .7 * (vn(XX / 1.3, YY / 1.3, 1.0, p) - .5)
            T.put(q < 1, 'ia_dusksnow', whole(step - 1.6 * np.clip(q, 0, 1) - .3 * np.maximum(0, YY - PLAN[art]['top'] - 3 + y), 2))


SWAY = {13: 2, 14: -1.5, 17: .8, 18: -1, 26: 1, 27: 1.5, 28: -1}               # how the bunch gives
FALLEN = {26: (6, -1), 27: (8, 1)}


def tuft(T, x, y, fall=0):
    """The tuft it wears: a wisp across the crown and two long straws, like ears."""
    for i in (-2, -1, 0, 1, 2):
        T.dot(x + i, y, 'ia_bluestem', 6.0 if i % 2 else 7.0)
    for pts, s in (([(-2, 1), (-2, 2), (-3, 3), (-3, 4), (-4, 5)], 7.6), ([(2, 1), (2, 2), (3, 3), (3, 4), (3, 5), (4, 6)], 8.4)):
        for i, j in pts:
            T.dot(x + i, y - j, 'ia_bluestem', s)
        T.dot(x + pts[1][0] + (1 if pts[0][0] < 0 else -1), y - 1, 'ia_bluestem', 5.4)


# the second owl flies to the right, out at the right edge and in again at the left: column, rows under the horizon, wings
SECOND = {0: (56, 6, 'level'), 1: (58.4, 6, 'level'), 2: (60.6, 6, 'low'), 3: (63.4, 6, 'low'), 4: (66.2, 6, 'level'), 5: (69, 6, 'glide'), 6: (71.8, 6, 'glide'), 7: (74, 6, 'glide'), 8: (-9, 7, 'glide'), 9: (-8, 7, 'glide'), 10: (-7, 7, 'glide'), 11: (-6, 7, 'glide'), 12: (-5, 7, 'glide'), 13: (-4, 7, 'glide'), 14: (-3, 7, 'glide'), 15: (-1, 7, 'glide'), 16: (1.5, 6, 'level'), 17: (4, 4, 'low'), 18: (6, 2, 'level'), 19: (9, 0, 'high'), 20: (10, -1, 'high'), 21: (11, -1, 'high'), 22: (12, -1, 'high'), 23: (17, -2, 'glide'), 24: (25, -2, 'level'), 25: (33, -1, 'low'), 26: (42, 1, 'level'), 27: (46, 4, 'level'), 28: (49, 6, 'level'), 29: (51, 6, 'level'), 30: (53, 6, 'level'), 31: (54.5, 6, 'level')}


def far_owls(T, art, p):
    H = PLAN[art]['hor']
    a = 2 * np.pi * p / BEATS
    x, y = 55 + 4.4 * np.cos(a), H - 10 - (art and np.sin(a) > .3)                    # one goes to and fro over the far grass
    w = ('glide', 'glide', 'high', 'glide', 'level', 'low', 'low', 'level')[(p // 2 + 3) % 8]
    rows = FAR[w]
    T.sprite(rows, round(x) - len(rows[0]) // 2, round(y) + 1, {k: (r, s - .8) for k, (r, s) in INK.items()}, np.sin(a) < 0)


def sunk(T, under, row):
    """What is behind the thick of the grass from this row down does not show between the stems."""
    on = YY >= row
    names = [T.index(n) for n in under.names]
    T.step[on] = under.step[on]
    T.name[on] = np.array(names + [-1])[under.name][on]


def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        farm(T, art)
        prairie(T, art)
        stubble(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    far_owls(T, art, p)
    x, y, w = SECOND[p]
    small(T, x, P['hor'] + y, w, .5, 'down' if 18 <= p <= 22 else 'body')
    got = at_pose(HEAD, p) if p >= 18 else None
    if p < 11:
        near_grass(T, art)
    if p in AIR:
        x, a, f, w, h = AIR[p]
        under = T.copy()
        owl(T, x, a if art else f, w, h)
        if 11 < p < 28:
            sunk(T, under, P['top'] + 5)
    if p >= 11:
        near_grass(T, art, SWAY.get(p, 0))
    if got:
        up, view = got
        y = P['top'] + 5 - up
        under = T.copy()
        if view:
            T.sprite(PEEP[view], DROP - 4, y + 9, INK)
        tuft(T, DROP, y)
        sunk(T, under, P['top'] + 5)
    if p in FALLEN:
        i, j = FALLEN[p]
        for k in range(5):                                                      # the tuft slides off as it leaves
            T.dot(DROP + i + k, P['top'] + j + k // 3, 'ia_bluestem', 7.0 + .3 * k)
    puff(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the owls')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('ia_owldusk', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
