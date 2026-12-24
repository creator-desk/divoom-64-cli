"""basement-show: Basement Show, a spare of Music II: Stage and Street. We stand in the crowd: along the bottom
are the dark backs of heads and open hands, and just beyond them a three-piece punk band plays in a low brick
basement, in warm red light from the left and acid green from the right. The singer, one side of her head shaved
and the rest a pink flop, leans into the microphone in a torn plaid shirt with a battered yellow guitar; the bass
player, with long beaded braids, sways with his eyes shut; a small, furious drummer sits behind a teal kit with
a dented cymbal. Round them: a washing machine with two amplifiers on it, egg boxes and a poster of shapes on the
wall, a copper boiler, a beam with a pillow tied round it, and a narrow stair with one more person squeezing in.

The story, once a loop: the singer jumps, bumps into the pillow, looks up at it, pats it and plays on. The washing
machine starts to spin and the amplifiers walk along its top; the bass player opens one eye, puts a boot against
them and pushes them back without missing a note. An old lady in a dressing gown and curlers comes down the stair
to complain, listens, nods, bounces with both hands up, and climbs the stair again with a thumb up.

How it keeps calm: there is no strobe. Everything moves on one beat of three frames, two that may change and one
that holds (the band on the first, the crowd and the old lady on the second), the light included, so no pixel
goes there, back and there again inside half a second. The bare bulb swings slowly and the two clamp lamps swell
once a loop.

The face keeps a plain dark ceiling behind the clock; the beam, the band and the crowd lie below it. The art
version shows the ceiling's boards and pipes, and more of the band."""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_kit as sk  # noqa: E402
from stage_kit import C, M, N, INK, lay, line, mix, moved, outlined, put, rect, shade, sprite  # noqa: E402

SLUG = 'basement-show'
FRAMES = 48
SPEED = 200
BEATS = FRAMES // 3
META = {"title": "Basement Show", "category": "creative",
        "description": "A punk band squeezed into a basement beside the washing machine, seen over a bouncing "
                       "crowd. Even the neighbour comes down to dance. #music #punk #pixelart"}

CEILING = [(0, '#17121F'), (14, '#1E1725'), (25, '#271C2A'), (40, '#3A2630')]
RED, GREEN, WARM = '#FF5238', '#A4F04C', '#FFC070'
DROP = 11                   # how much lower the band stands on the face


def at(table, b):
    """What a {first beat: value} table holds at beat b."""
    return table[max(a for a in table if a <= b)]


# ---- when things happen, in beats of three frames

SINGER = {0: 'sing', 2: 'crouch', 3: 'jump', 4: 'ouch', 5: 'look', 6: 'pat', 8: 'sing'}
PAT = {6: 0, 7: 1}
MACHINE = {0: 0, 5: 1, 13: 0}                     # it spins
WALK = {0: 0, 5: 1, 6: 2, 8: 3, 10: 2, 11: 1, 12: 0}         # how far the amplifiers have walked
BASS_EYE = {0: False, 8: True, 13: False}
BASS_FOOT = {0: False, 9: True, 13: False}
LADY = {0: None, 4: ('hips', -13), 5: ('hips', -7), 6: ('hips', 0), 7: ('wag', 0), 8: ('listen', 0), 9: ('nod', 0),
        10: ('low', 0), 11: ('up', 0), 12: ('low', 0), 13: ('thumb', 0), 14: ('thumb', -9), 15: None}
SWING = [0, 2, 3, 2, 0, -2, -3, -2]               # the bulb, a step a beat, twice a loop


def swing(k):
    """The bulb's place: half of each step on the beat's first frame, the rest on its second."""
    b, i = divmod(k, 3)
    a, z = SWING[(b - 1) % 8], SWING[b % 8]
    return z if i else round((a + z) / 2 + .01)


def slow(k, phase):
    """A lamp's slow swell, once a loop, that only changes on the beat."""
    return round(6 * sk.breath(k // 3 * 3, FRAMES, phase)) / 6


# ---- colours of the figures, as fixed colours

def tone(ramp, step):
    return C(shade('st_' + ramp, step))


def legend(**parts):
    return {ch: tone(*v) if isinstance(v, tuple) else C(v) for ch, v in parts.items()}


PINK = {'P': C('#E8468C'), 'Q': C('#FF8CB4'), 'p': C('#9C2464')}
EYE, MOUTH = '#1A0C18', '#7A1C30'

SING = {**legend(f=('skin_a', 7.4), F=('skin_a', 5.4), s=('hair_brown', 4.0), S=('hair_brown', 5.4), e=EYE, m=MOUTH,
                 t='#D8586A', w='#FFF4E4', b=('hair_brown', 3.0)), **PINK}
SING_HEAD = {
    'sing': ['....QQPPP..',
             '..QQQPPPPP.',
             '.SPQPPPPPPp',
             '.SSPPPPPPPp',
             '.SsfPPPPPPp',
             '.SsfffPPPPp',
             '.sfeffefPPp',
             '..feffefFPp',
             '..fffffffPp',
             '..fmmmffFp.',
             '..fmtmfF.p.',
             '...fffF....'],
    'soft': ['....QQPPP..',
             '..QQQPPPPP.',
             '.SPQPPPPPPp',
             '.SSPPPPPPPp',
             '.SsfPPPPPPp',
             '.SsfffPPPPp',
             '.sfeffefPPp',
             '..feffefFPp',
             '..fffffffPp',
             '..ffmmffFp.',
             '..fffffF.p.',
             '...fffF....'],
    'ouch': ['...........',
             '..QQQPPPPP.',
             '.SPQQPPPPPP',
             '.SSPPPPPPPp',
             '.SsfPPPPPPp',
             '.SsfffPPPPp',
             '.sbbffbbPPp',
             '..fbffbfFPp',
             '..fffffffPp',
             '..ffmmmfFp.',
             '..ffmtmF.p.',
             '...fffF....'],
    'look': ['....QPPPP..',
             '..SQPPPPPP.',
             '.SsffPPPPPp',
             '.sfweffwePp',
             '.sfwwffwwPp',
             '..fffffffPp',
             '..ffffffFPp',
             '..ffmmffFPp',
             '..ffffffFpp',
             '...fffFF.p.',
             '...fFFF....',
             '...fffF....'],
    'grin': ['....QPPPP..',
             '..SQPPPPPP.',
             '.SsffPPPPPp',
             '.sfeffefPPp',
             '.ffeffefPPp',
             '..fffffffPp',
             '..fmfffmFPp',
             '..ffmmmfFPp',
             '..ffffffFpp',
             '...fffFF.p.',
             '...fFFF....',
             '...fffF....']}

GUITAR = ['.......................',
          '.....................oo',
          '..................ooyyy',
          '................nnnyyy.',
          '.............nnnNNNoo..',
          '..yy.......nnnNNN......',
          '.yyyy...nnnNNN.........',
          '.YyyyynnnNNNyy.........',
          '.yyyycccNNNyyyy........',
          'yywyyccccckyyy.........',
          'yyyyyykkcckyY..........',
          'yywwyycccckyY..........',
          'yyyyyyycccyYY..........',
          '.yyyyyyyyyYY...........',
          '..YYYY.YYYY............']
GUITAR_KEY = legend(y=('cloth_gold', 6.6), Y=('cloth_gold', 4.4), w=('sand', 4.0), c=('cloth_white', 8.4), k='#2A2230',
                    n=('wood', 7.6), N=('wood', 4.8), o=('chrome', 8.0))


def limb(points, cell, width=2):
    out = {}
    for (xa, ya), (xb, yb) in zip(points, points[1:]):
        for x, y in line(xa, ya, xb, yb):
            for i in range(width):
                out[(x + i, y)] = cell
    return out


def plaid(x, y):
    a, b = x % 4 == 1, y % 4 == 2
    return C('#5A1026' if a and b else '#8E1C30' if a or b else '#E04438')


def singer(k):
    """The singer, the top left of her head at (0, 0): (cells, what her head is doing)."""
    b = k // 3
    pose = at(SINGER, b)
    beat = b % 2
    lean = {'sing': -beat, 'crouch': 0, 'jump': 0, 'ouch': 0}.get(pose, 0)
    low = {'crouch': 3, 'jump': -5, 'ouch': 2, 'pat': -1}.get(pose, beat if pose == 'sing' else 0)
    head = {'sing': 'soft' if beat else 'sing', 'crouch': 'soft', 'jump': 'sing', 'ouch': 'ouch', 'look': 'look',
            'pat': 'grin'}[pose]
    skin, dark = SING['f'], SING['F']
    fig = {}
    # jeans, then the shirt: open over a dark vest, a hole at the elbow and a ragged hem
    rect(fig, 2, 24, 9, 40, tone('black', 4.4))
    body = {(x, y): plaid(x, y) for y in range(12, 25) for x in range(0 if y > 12 else 2, 12 if y > 12 else 10)}
    for y in range(12, 25):
        for x in (5, 6):
            body[(x, y)] = tone('black', 2.6)
    body[(5, 12)] = body[(6, 12)] = skin
    body[(5, 11)] = body[(6, 11)] = dark
    for q in ((0, 24), (2, 24), (3, 24), (9, 24)):
        body.pop(q)
    body[(9, 14)] = body[(10, 15)] = body[(9, 15)] = dark               # torn at the shoulder
    fig.update(body)
    fig.update(moved(sprite(SING_HEAD[head], SING), lean, 0))
    fig.update(moved(sprite(GUITAR, GUITAR_KEY), -1, 13))
    # the fretting hand on the neck, the other at the strings, on the beam, or held to her head
    far = {**{q: plaid(*q) for q in limb([(11, 14), (14, 18)], skin)}, **limb([(14, 18), (14, 20)], skin)}
    fig.update(far)
    if pose == 'pat':
        up = at(PAT, b) - 1                          # on tiptoe, or the pillow is out of reach
        near = {**{q: plaid(*q) for q in limb([(0, 12), (-3, 7)], skin)}, **limb([(-3, 6), (-2, -1 - up)], skin)}
        near.update({(-3, -2 - up): skin, (-2, -2 - up): skin, (-1, -2 - up): skin, (0, -2 - up): skin})
    elif pose == 'ouch':
        near = {**{q: plaid(*q) for q in limb([(0, 12), (-3, 7)], skin)}, **limb([(-3, 6), (0, 1)], skin, 2)}
        near.update({(1, 0): skin, (2, 0): skin, (2, 1): skin})
    else:
        swipe = 0 if beat else 3
        near = {**{q: plaid(*q) for q in limb([(-1, 13), (-3, 18)], skin)}, **limb([(-2, 19), (4, 20 + swipe)], skin)}
        near[(-3, 17)] = skin                                             # the hole in the elbow
    fig.update(near)
    return moved(fig, 0, low)


BASS = legend(f=('skin_d', 7.4), F=('skin_d', 5.4), h=('hair_black', 4.6), H=('hair_black', 8.4), j=('hair_black', 2.6),
              l='#2A1018', m='#7A2C2C', e=EYE, w='#FFF4E4', g=('brass', 8.4), t=('cloth_white', 7.6), T=('cloth_white', 5.6))
BASS_HEAD = ['...hHhHh...',
             '..hHhHhHh..',
             '.hHhhHhhHh.',
             '.hHhfffhHh.',
             '.hhfffffhh.',
             '.hfffffffh.',
             '.hfllfllFh.',
             '.hfffffffh.',
             '.hfffFfFFh.',
             '.hffmmmfFh.',
             '.hhfffFFhh.',
             '....fFF....']


def braid(x, top, n, sway):
    out = {}
    for i in range(n):
        dx = round(sway * (i / n) ** 1.5)
        out[(x + dx, top + i)] = BASS['h' if i % 3 == 2 else 'H']
        out[(x + dx + 1, top + i)] = BASS['j' if i % 3 == 2 else 'h']
    dx = round(sway)
    out[(x + dx, top + n)] = out[(x + dx + 1, top + n)] = BASS['g']         # a brass bead
    return out


BASS_BODY = ['..vv........',
             '.vVvv..vvv..',
             '.vvvvvvvvV..',
             '.vvvvvvvV...',
             'vvvvkkkvV...',
             'vvvvvvvvV...',
             'vvvvkkkvVV..',
             'vvvvvvvvVV..',
             '.vvvvvvVV...',
             '..VVVVVV....']


def bassist(k):
    """The bass player, the top left of his head at (0, 0)."""
    b = k // 3
    lean = (0, 1, 0, -1)[b % 4]
    skin, dark = BASS['f'], BASS['F']
    fig = {}
    foot = at(BASS_FOOT, b)
    denim = tone('denim', 5.4)
    if not foot:
        rect(fig, 2, 24, 5, 40, denim)
    rect(fig, 5, 24, 9, 40, denim)
    body = {(x, y): BASS['t' if x < 8 else 'T'] for y in range(13, 25) for x in range(2, 10)}
    for q in ((4, 13), (5, 13), (6, 13), (7, 13), (5, 14), (6, 14)):
        body[q] = skin
    for y in (11, 12):
        for x in (4, 5, 6):
            body[(x, y)] = dark
    for q in ((0, 14), (1, 13), (1, 14), (1, 15), (0, 15), (10, 13), (10, 14), (11, 14), (11, 15), (10, 15)):
        body[q] = skin if q[0] < 5 else dark
    fig.update(body)
    tilt = moved(sprite(BASS_HEAD, BASS), lean, 0)
    if at(BASS_EYE, b):
        tilt.update({(3 + lean, 5): BASS['w'], (4 + lean, 5): BASS['e'], (3 + lean, 6): BASS['w'], (4 + lean, 6): BASS['e'],
                     (2 + lean, 4): BASS['h'], (3 + lean, 3): BASS['f'], (3 + lean, 4): BASS['l'], (4 + lean, 3): BASS['l']})
    fig.update(braid(0 + lean, 7, 10, -lean * 2 - .6))
    fig.update(braid(10 + lean, 7, 10, -lean * 2 + .6))
    fig.update(tilt)
    fig.update(braid(1 + lean, 10, 12, -lean * 2))
    fig.update(braid(8 + lean, 10, 11, -lean * 2))
    # the bass: a steep neck and a violet body at the hip
    key = legend(v=('cloth_violet', 7.0), V=('cloth_violet', 4.8), k='#241A30')
    neck = {}
    for x, y in line(7, 22, 14, 2):
        neck[(x, y)] = tone('wood', 7.4)
        neck[(x + 1, y)] = tone('wood', 4.8)
    for x, y in ((14, 1), (15, 1), (14, 0), (15, 0), (15, -1), (14, 2), (15, 2), (16, -1)):
        neck[(x, y)] = key['v']
    for x, y in ((13, 0), (13, 2), (17, 1), (16, 2)):
        neck[(x, y)] = tone('chrome', 8)
    fig.update(moved(sprite(BASS_BODY, key), -1, 18))
    fig.update(neck)
    fig.update(limb([(11, 15), (12, 17), (10, 13 + (b % 2) * 1)], dark))
    pluck = b % 2
    fig.update(limb([(-1, 15), (-3, 19), (2, 21 + pluck)], skin))
    if foot:                                           # a red boot against the amplifiers, wherever they are
        toe = at(WALK, b) - 4
        leg = {**limb([(4, 28), (toe + 3, 24)], denim, 3), **limb([(4, 27), (toe + 3, 23)], denim, 3)}
        boot = sprite(['.srR.', '.srrr', 'ssrrr', 'ssrrr', 'ssrr.', '.srr.'],
                      legend(s='#F4E4D0', r=('cloth_red', 5.6), R=('cloth_red', 8.0)))
        fig.update(outlined({**leg, **moved(boot, toe, 18)}))
    return fig


DRUM = legend(y=('hair_blond', 6.6), Y=('hair_blond', 8.8), j=('hair_blond', 4.2), r=('cloth_teal', 6.4), f=('skin_b', 7.4),
              F=('skin_b', 5.2), b='#4A2410', e=EYE, m=MOUTH, t='#C84C5C', w='#FFF4E4', k=('cloth_violet', 5.8), K=('cloth_violet', 4.4))
DRUM_HEAD = ['..y..y.y..',
             '.yYyyYyyy.',
             'jyYYyyyyyj',
             'yyYyyyyyyj',
             'rrrrrrrrrr',
             'ybbffffbbj',
             'yffbffbffj',
             '.ffeffefF.',
             '.ffeffefF.',
             '.fffmmmFF.',
             '..ffmtmF..',
             '...fFFF...']


def drummer(k):
    """The drummer, the top left of her head at (0, 0), and her sticks."""
    b = k // 3
    beat = b % 2
    skin = DRUM['f']
    fig = {(x, y): DRUM['k' if x < 7 else 'K'] for y in range(12, 22) for x in range(1 if y > 12 else 2, 9 if y > 12 else 8)}
    fig.update(moved(sprite(DRUM_HEAD, DRUM), 0, beat))
    stick = tone('sand', 9.0)
    for side in (0, 1):                                 # one stick high over her head, the other on the skins
        if beat != side:
            arm = limb([(0, 13), (-3, 11), (-3, 7)], skin)
            tip = [(-2, 6), (2, -5)] if side == 0 else [(-2, 6), (-1, -5)]
        else:
            arm = limb([(0, 13), (-3, 15), (-1, 18)], skin)
            tip = [(0, 18), (4, 20)]
        arm.update({q: stick for q in line(*tip[0], *tip[1])})
        if side:
            arm = {(9 - x, y): p for (x, y), p in arm.items()}
        fig.update(arm)
    return fig


def kit(k):
    """Two teal toms and a dented cymbal, in the drummer's own coordinates."""
    beat = (k // 3) % 2
    out = {}
    for x0, y0, w in ((2, 20, 11),):
        px = {}
        rect(px, 10, 10, 9 + w, 10, tone('cloth_white', 8.4))
        rect(px, 10, 11, 9 + w, 17, lambda x, y: tone('cloth_teal', (5.2, 6.6, 7.4, 6.4, 5.8, 5.2, 4.6, 4.4, 4.0, 3.6, 3.4)[x - 10]))
        rect(px, 10, 15, 9 + w, 15, tone('chrome', 6.0))
        out.update(outlined(moved(px, x0 - 10, y0 - 10)))
    stand = {(12, y): tone('chrome', 5.0) for y in range(18, 34)}
    cy = 16
    cym = {}
    for i in range(-4, 5):
        y = cy + (1 if i > 1 else 0) * beat - (1 if i < -1 else 0) * beat
        if i in (1, 2):                                 # the dent
            y += 1
        cym[(12 + i, y)] = tone('brass', 8.8 if i < 0 else 7.0)
        cym[(12 + i, y + 1)] = tone('brass', 4.6)
    cym[(12, cy - 1)] = tone('brass', 9.5)
    out.update(outlined(stand))
    out.update(outlined(cym))
    return out


LADY_KEY = legend(f=('skin_b', 7.6), F=('skin_b', 5.6), g=('hair_grey', 7.4), G=('hair_grey', 5.0), e=EYE, m='#9C3A3C', b='#6A4A50',
                  c=('cloth_blue', 7.4), C=('cloth_blue', 5.4), w=('cloth_white', 8.6), W=('cloth_white', 6.2))
LADY_KEY.update({'h': C('#D04880'), 'H': C('#9C2C5C'), 'p': C('#FF8CB4'), 'P': C('#D04880')})
CURLS = ['.pp.pp.pp.',
         'gpPgpPgpPG',
         'ggggggggGG']
LADY_HEAD = {
    'cross': CURLS + ['gbbffffbbG', 'gffbffbffG', '.ffeffefF.', '.fffffffF.', '.fffmmfFF.', '..fmffmF..'],
    'plain': CURLS + ['gffffffffG', 'gfbbffbbfG', '.ffeffefF.', '.fffffffF.', '.fffmmfFF.', '..fffffF..'],
    'nod': ['..........'] + CURLS + ['gffffffffG', '.bbbffbbb.', '.fffffffF.', '.ffmffmFF.', '..ffmmfF..'],
    'glad': CURLS + ['gfbbffbbfG', 'gffffffffG', '.ffeffefF.', '.PffffffP.', '.ffmffmFF.', '..ffmmfF..'],
    'back': CURLS + ['gggggggGGG', 'ggpPgpPgGG', 'gggggggGGG', '.ggggggGG.',  '..ggggGG..', '...fFFF...']}
GOWN = ['..wwffwW..',
        '.cwwwwwwC.',
        'cccwwwwcCC',
        'ccccwwccCC',
        'cccccwccCC',
        '.ccccwcCC.',
        '.hhhhhhhH.',
        '.cccccchC.',
        '.ccccchcCC',
        'cccccchcCC',
        'cccccccCCC',
        'cccccccCCC',
        'cccccccCCC',
        'wwwwwwwwWW',
        '..FF..FF..',
        '.ppP..ppP.']

def lady(pose):
    """The old lady from upstairs, the top left of her head at (0, 0)."""
    head = {'hips': 'cross', 'wag': 'cross', 'listen': 'plain', 'nod': 'nod', 'up': 'glad', 'low': 'glad', 'thumb': 'back'}[pose]
    fig = moved(sprite(GOWN, LADY_KEY), 0, 9)
    if pose == 'thumb':
        for (x, y) in list(fig):
            if x in (3, 4, 5, 6, 7) and y < 22 and y != 15:
                fig[(x, y)] = LADY_KEY['c']
    dy = 1 if pose == 'low' else 0
    fig.update(moved(sprite(LADY_HEAD[head], LADY_KEY), 0, dy))
    sleeve, skin, dark = LADY_KEY['c'], LADY_KEY['f'], LADY_KEY['C']
    # her arms: about three and a half pixels to the elbow and as much again to the wrist, in every pose
    if pose != 'up' and pose != 'low':                  # the far one hangs in front of the belt
        fig.update({(x, y): dark for y in range(11, 18) for x in (8, 9)})
        fig.update({(8, 18): skin, (9, 18): LADY_KEY['F'], (7, 19): skin, (8, 19): skin, (9, 19): LADY_KEY['F']})
    if pose in ('hips', 'listen', 'nod'):
        fig.update({(-1, 11): sleeve, (-2, 12): sleeve, (-1, 12): sleeve, (-3, 13): sleeve, (-2, 13): sleeve, (-2, 14): sleeve,
                    (-1, 15): skin, (0, 15): skin})
    if pose == 'wag':
        fig.update(limb([(-1, 11), (-3, 13)], sleeve))
        fig.update(limb([(-3, 10), (-3, 9)], skin))
        fig.update({(-3, 8): skin, (-3, 7): skin, (-3, 12): sleeve, (-2, 12): sleeve, (-3, 11): sleeve, (-2, 11): sleeve})
    elif pose in ('up', 'low'):
        for s in (0, 1):
            high = (s == 0) == (pose == 'up')             # one hand up, the other at her chest, in turn
            arm = limb([(0, 11), (-2, 8), (-1, 5)] if high else [(0, 11), (-1, 14), (1, 13)], dark if s else sleeve)
            arm.update(moved(sprite(['f.f', 'fff', 'fff'], LADY_KEY), *((-1, 2) if high else (1, 10))))
            fig.update(outlined({(9 - x if s else x, y): p for (x, y), p in arm.items()}))
    elif pose == 'thumb':
        arm = limb([(0, 12), (-3, 10), (-1, 8)], sleeve)
        arm.update(sprite(['.f..', '.f..', 'fffF', 'fffF', 'fffF'], LADY_KEY, -1, 3))
        fig.update(outlined(arm))
    return fig


NEWCOMER = ['...oooo...',
            '..oOOooo..',
            '.oOooooou.',
            '.uuuuuuuu.',
            '.hffffffh.',
            '.hfeffefh.',
            '.hfeffefh.',
            '..mfffmF..',
            '..fmmmFF..',
            '...ffFF...',
            '.qqqqqqqQ.',
            'qqqqqqqqqQ',
            'qqqqqqqqqQ',
            'qqqqqqqqqQ']
NEWCOMER_KEY = legend(o=('drum', 6.4), O=('drum', 8.4), u=('drum', 4.6), h=('hair_black', 4.0),
                      f=('skin_c', 7.4), F=('skin_c', 5.6), e=EYE, m='#8A3030', q=('cloth_teal', 5.0), Q=('cloth_teal', 3.8))

# ---- the machine and the amplifiers


def washer(k):
    """The washing machine, 13 wide; its window's load turns, and it shakes while it spins."""
    b = k // 3
    spin = at(MACHINE, b)
    px = {}
    rect(px, 0, 0, 12, 25, lambda x, y: tone('cloth_white', 6.6 - x * .16))
    rect(px, 0, 0, 12, 0, tone('cloth_white', 8.4))
    rect(px, 0, 4, 12, 4, tone('cloth_white', 4.0))
    rect(px, 1, 2, 4, 2, tone('cloth_blue', 4.0))
    px[(8, 2)] = C('#9CF04A' if spin else '#4A6A3C')
    px[(10, 2)] = px[(11, 2)] = tone('chrome', 4.0)
    for y in range(5, 18):
        for x in range(13):
            r = math.hypot(x - 6, y - 11)
            if r <= 5.3:
                px[(x, y)] = tone('chrome', 7.2 if x + y < 17 else 4.6)
            if r <= 4.2:
                a = (math.atan2(y - 11, x - 6) / (2 * math.pi) + (b % 4) / 4 * spin) % 1
                wet = y >= 10 if not spin else r > 1.2
                px[(x, y)] = C(('#F0607C', '#54B4E8', '#F4C84C', '#54B4E8')[int(a * 4)] if wet and r > .6 else '#1C2848')
    return moved(px, (0, 1)[b % 2] if spin else 0, 0)


def amp(w, h, light, dark):
    """An amplifier: a plain grille, a row of knobs and a small red pilot lamp."""
    px = {}
    rect(px, 0, 0, w - 1, h - 1, tone('black', 4.8))
    rect(px, 0, 0, w - 1, 0, tone('black', 8.0))
    for y in range(3, h - 1):
        for x in range(1, w - 1):
            px[(x, y)] = C(light if (x + y) % 2 else dark)
    for x in range(2, w - 3, 2):
        px[(x, 1)] = tone('brass', 7.5)
    px[(w - 2, 1)] = C('#FF5A48')
    return px


def pile(k):
    """The two amplifiers on the machine, walking towards the edge while it spins."""
    b = k // 3
    walk = at(WALK, b)
    spin = at(MACHINE, b) and not at(BASS_FOOT, b)
    big, small = amp(12, 10, '#5E4A42', '#46342F'), amp(10, 7, '#3C5E5C', '#2C4848')
    hop = 1 if spin and b % 2 else 0
    out = outlined(moved(big, walk, -10))
    out.update(outlined(moved(small, 1 + walk, -17 - hop)))
    return out


# ---- the room

def brick(x, y):
    row = y // 3
    joint = y % 3 == 2 or (x + (4 if row % 2 else 0)) % 8 == 7
    return M('st_brick', 1.4 if joint else 2.5 + .5 * ((x + 4 * (row % 2)) // 8 * 7 + row * 5) % 1.5, .8)


def room(art):
    f = {}
    beam = 10 if art else 25
    for y in range(N):
        for x in range(N):
            put(f, x, y, brick(x, y))
    if art:
        ceiling(f, beam)
    else:
        sk.sky(f, CEILING, 0, beam - 1)
    up = 0 if art else DROP
    stair(f, beam, up)
    # the beam, and its lit lower edge
    rect(f, 0, beam, N - 1, beam + 2, lambda x, y: M('st_wood', 3.2 - .3 * (y - beam) - (.6 if (x * 3 + y * 11) % 17 < 3 else 0), .5))
    rect(f, 0, beam + 2, N - 1, beam + 2, M('st_wood', 4.8, .5))
    rect(f, 0, beam + 3, 52, beam + 3, M('st_brick', .6, .3))
    if art:
        eggboxes(f, 12, 16, 12, 17)
        poster(f, 2, 15)
        boiler(f, 42, 14, 34)
    else:
        boiler(f, 42, 29, 42)
        eggboxes(f, 12, 31, 12, 14)
    for x, colour, way in ((8, RED, 1), (49, GREEN, -1)):
        lay(f, clamp_lamp(x, beam + 2, colour, way))
    return f


def ceiling(f, beam):
    """Boards and joists seen from below, with pipes along them."""
    rect(f, 0, 0, N - 1, beam - 1, lambda x, y: M('st_wood', 1.5 if x % 9 else .8, .5))
    def pipe(y, ramp, x0, x1, hi):
        rect(f, x0, y - 1, x1, y + 2, C('#120C18'))
        rect(f, x0, y, x1, y, M(ramp, hi, .3))
        rect(f, x0, y + 1, x1, y + 1, M(ramp, hi - 2.4, .3))
    pipe(6, 'st_chrome', 0, 63, 4.0)
    pipe(2, 'st_hair_copper', 0, 45, 4.8)
    rect(f, 44, 0, 47, 9, C('#120C18'))                    # it turns down to the boiler
    for y in range(2, 10):
        put(f, 45, y, M('st_hair_copper', 4.8, .3))
        put(f, 46, y, M('st_hair_copper', 2.8, .3))
    for x, y in ((12, 1), (33, 1), (22, 5), (56, 5)):      # the clips
        rect(f, x, y, x + 1, y + 3, M('st_chrome', 3.6, .3))


def stair(f, beam, up):
    """A narrow stair going up and away between two walls, with the hall's light at its top."""
    top = beam + 3
    foot = 47 + up
    rect(f, 51, top, 63, N - 1, C('#140E1A'))
    rect(f, 52, top, 63, N - 1, lambda x, y: C(mix('#5A3640', '#2A1A28', min(1, max(0, (y - top) / 24)))))
    for i in range(12):
        y = foot - 3 * i
        if y < top + 3:
            break
        x0, x1 = 53 + i // 3, 63 - i // 3
        rect(f, x0, y, x1, y, C(mix('#5E3A34', '#D89850', min(1, i / 9))))
        rect(f, x0, y + 1, x1, y + 2, C(mix('#24161F', '#5E382E', min(1, i / 9))))
    rect(f, 55, top, 61, y + 2, C('#F2BC70'))                      # the lit hall, and a banister
    rect(f, 55, top, 61, top, C('#A8683C'))
    for x, y in line(52, foot - 10, 54, top + 3):
        put(f, x, y, C('#A87048'))


def clamp_lamp(x, y, colour, way):
    """A clamp lamp under the beam: a dark shade and its coloured glass, turned to the band."""
    rows = ['cc...', 'kKk..', '.kKk.', '.kGgk', '..gGg']
    px = sprite(rows, {'c': tone('chrome', 6), 'k': tone('black', 5), 'K': tone('black', 7), 'g': C(colour),
                       'G': C(mix(colour, '#FFFFFF', .55))})
    return outlined({(x + way * i, y + j): p for (i, j), p in px.items()})


def boiler(f, x, y0, y1):
    rect(f, x - 1, y0, x + 9, y1, C('#1A0E18'))
    rect(f, x, y0, x + 8, y1, lambda a, b: M('st_hair_copper', (1.8, 2.8, 4.0, 3.4, 2.8, 2.4, 2.0, 1.6, 1.4)[a - x], .4))
    rect(f, x, y0 + 3, x + 8, y0 + 3, M('st_hair_copper', 1.6, .4))


def eggboxes(f, x0, y0, w, h):
    """Grey-green egg boxes stuck on the wall: rows of little cups."""
    rect(f, x0 - 1, y0 - 1, x0 + w, y0 + h, C('#1A1018'))
    for y in range(h):
        for x in range(w):
            put(f, x0 + x, y0 + y, M('st_tile', (3.6, 2.6, 1.5)[(x % 3 + y % 3) if x % 3 + y % 3 < 2 else 2], .7))


def poster(f, x, y):
    """A poster with shapes only: a sun over two waves."""
    rect(f, x, y, x + 7, y + 8, C('#B89860'))
    for i in range(8):
        put(f, x + i, y + 6 + (i // 2) % 2, C('#3C6C8C'))
    for q in ((3, 1), (4, 1), (2, 2), (3, 2), (4, 2), (5, 2), (2, 3), (3, 3), (4, 3), (5, 3)):
        put(f, x + q[0], y + q[1], C('#B83838'))


PILLOW = ['ww...wwwwwwww...ww',
          'wwwwwtwwwwwwtwwwww',
          '.wwdwtwwwdwwtwwdw.',
          '.wwwwtwdwwwwtdwww.',
          '.wdwwtwwwwdwtwwww.',
          '.wWwwtwWdWwwtwWdw.',
          'wWWWWtWWWWWWtWWWWW',
          'sss.sssssssssss.ss']
PILLOW_KEY = legend(w='#A4BCE0', W='#7C94C4', s='#4C5488', t='#54609C', d='#ECF2FA')


def pillow(art, squash):
    """The pillow tied round the beam with tape; it bulges at the sides while a head is in it."""
    grid, y = (PILLOW, 8) if art else (PILLOW[:2] + PILLOW[3:], 25)
    if squash:
        grid = grid[:3] + grid[5:] if art else grid
        last = len(grid) - 1
        grid = ['.' + row + '.' if j < last - 2 else (row[1] + row + row[-2]).replace('.', 'W') for j, row in enumerate(grid)]
    return outlined(sprite(grid, PILLOW_KEY, 23 if squash else 24, y))


# ---- the crowd: backs of heads and open hands

def hair(ramp, lo=2.2, hi=3.6, top=5.0):
    return {'h': tone(ramp, lo), 'H': tone(ramp, hi), 'L': tone(ramp, top)}


CROWD_SKIN = {'a': ('skin_a', 4.4), 'c': ('skin_c', 4.4), 'e': ('skin_e', 5.0), 'b': ('skin_b', 4.4), 'd': ('skin_d', 4.8)}
HEADS = {
    'curls': ['....HHLHH.....',
              '..HHLHHHLHH...',
              '.HLHHhHHHHLH..',
              '.HHHhHHhHHHH..',
              'HLHhHHhHHhHHH.',
              'HHHHhHHHHHhHH.',
              'hHhHHhHhHHHHh.',
              'hhHhhHHhHhHhh.',
              '.hhHhhhHhhhh..',
              '..hhhhhhhhh...',
              '...hfffffh....',
              '....fffff.....'],
    'bunches': ['....HHhHH....',
                '..HLLHhHHHh..',
                '.HLLHHhHHHHh.',
                '.HLHHHhHHHHh.',
                '.HHHHHhHHHHh.',
                'HHHHHHhHHHHHh',
                'HHHHHHhHHHHHh',
                'rrHHHHhHHHHrr',
                'rrhHHhhhHHhrr',
                'HHh.hfffh.HHh',
                'HHHh.fff.HHHh',
                'HHHh.fff.HHHh',
                'hHh..fff..Hhh'],
    'crop': ['...HHHHHH...',
             '..HHLLHHHh..',
             '.HHLHHHHHhh.',
             '.HHHHHHHHhh.',
             '.HHHHHHHHhh.',
             'fHHHHHHHhhhf',
             'ffHHHHHhhhff',
             '.fhHHHHhhhf.',
             '..hhhhhhhh..',
             '..ffffffff..',
             '...ffffff...',
             '...ffffff...'],
    'scarf': ['...HHHHH...',
              '..HLLHHHH..',
              '.HLLHHHHHh.',
              '.HLHHHHHhh.',
              '.HHHHHHhHh.',
              'fHHHHHhHHhf',
              'fhhHHhHHhhf',
              '..fhhhhhf..',
              '..HHLLHHf..',
              '.HHhffHHh..',
              '.hhffffhh..',
              '...fffff...'],
    'bobble': ['.....wWw.....',
               '....wWWWw....',
               '....wwWww....',
               '..HLLHHHHHh..',
               '.HLLHHHHHHHh.',
               '.uuuuuuuuuuu.',
               'HLLHHHHHHHHHh',
               'HLHHHHHHHHHhh',
               'HLHLHLHLHLHhh',
               'HLHLHLHLHLHhh',
               'hhhhhhhhhhhhh',
               '.jjjjjjjjjjj.',
               '..jjfffffjj..',
               '...ffffff....'],
    'tail': ['...HHLHHH...',
             '..HLLHHHHh..',
             '.HLHHHHHHhh.',
             '.HHHrrrHHhh.',
             '.HHHHLHHHhh.',
             '.HHHLHHHHhh.',
             'fHHHLHHhHhhf',
             '.hHHLHHhhhh.',
             '..hHHHHhhh..',
             '..fHHHHhff..',
             '...HHHHh....',
             '...hHHhh....']}
# name, x, top row in the art version, hair, skin, shirt, which beats it is up on, how far it bounces
CROWD = [('crop', -3, 55, 'hair_brown', 'a', 'cloth_teal', 0, 1), ('tail', 55, 54, 'hair_copper', 'b', 'cloth_gold', 1, 1),
         ('bunches', 21, 51, 'hair_blond', 'b', 'denim', 1, 1), ('curls', 8, 51, 'hair_brown', 'd', 'cloth_red', 0, 2),
         ('scarf', 33, 53, 'cloth_red', 'e', 'cloth_violet', 0, 2), ('bobble', 43, 51, 'cloth_violet', 'a', 'cloth_teal', 0, 1)]
HAND = ['..f.f..',
        'f.f.f..',
        'f.f.f.f',
        'ffffffF',
        '.ffffF.',
        '..fffF.',
        '...fF..',
        '...fF..',
        '..qqqQ.',
        '..qqqQ.',
        '..qqqQ.',
        '..qqqQ.',
        '..qqqQ.',
        '..qqqQ.']
# x, top row in the art version, skin, flipped, the beats it is up on
HANDS = [(19, 45, 'd', False, 0, 'cloth_red'), (37, 48, 'b', False, 1, 'denim'), (49, 47, 'd', True, 0, 'cloth_violet')]


def crowd(k, art):
    """[(cells, whether they are a head)] of the crowd, the farthest first. It moves a frame after the
    band, so that less of the picture changes at once."""
    b, out = (k - 1) // 3 % BEATS, []
    low = 0 if art else 4
    for x, y, skin, flip, beat, sleeve in HANDS:
        ramp, step = CROWD_SKIN[skin]
        key = {'f': tone(ramp, step + 1.4), 'F': tone(ramp, step - .4), 'q': tone(sleeve, 3.2), 'Q': tone(sleeve, 2.4)}
        px = sprite(HAND, key)
        if flip:
            px = {(6 - a, c): p for (a, c), p in px.items()}
        out.append((moved(px, x, y + low + (0 if b % 2 == beat else 2)), False))
    for name, x, y, ramp, skin, shirt, beat, far in CROWD:
        key = hair(ramp, *((1.5, 2.3, 3.2) if ramp.startswith('cloth') else (1.5, 2.2, 3.1)))
        key.update(legend(s=('hair_brown', 2.6), S=('hair_brown', 1.8), u=('cloth_gold', 3.4), w=('cloth_white', 3.2), W=('cloth_white', 4.6), j=('hair_brown', 1.8)))
        key.update({'f': tone(CROWD_SKIN[skin][0], CROWD_SKIN[skin][1] - 1.4), 'r': tone('cloth_red', 5)})
        px = sprite(HEADS[name], key)
        w = len(HEADS[name][0])
        for j in range(len(HEADS[name]), 18):
            inset = max(0, len(HEADS[name]) + 1 - j) * 2
            for i in range(-1 + inset, w + 1 - inset):
                px[(i, j)] = tone(shirt, 2.6 if i < w * .6 else 2.0)
        out.append((moved(px, x, y + low + (0 if b % 2 == beat else far)), True))
    return out


# ---- light and a frame

def gels(px, red, green, crowd=False):
    """A figure's lit edges: red down its left side, green down its right, never on the gaps between
    fingers, curls or strings. In the crowd the light comes over the heads, so their tops take it."""
    out = {}
    body = {q for q, p in px.items() if p[1] != INK}
    crown = min(y for _, y in body)
    for (x, y), p in px.items():
        c = p[1]
        if (x, y) in body:
            left = not any((x - i, y) in body for i in (1, 2, 3, 4))
            right = not any((x + i, y) in body for i in (1, 2, 3, 4))
            if crowd:
                if y < crown + 8 and ((x, y - 1) not in body or (left if x < 32 else right)):
                    c = mix(c, RED if x < 32 else GREEN, .40 + .22 * (red if x < 32 else green))
            elif left and not right:
                c = mix(c, RED, .36 + .24 * red)
            elif right and not left:
                c = mix(c, GREEN, .32 + .24 * green)
        out[(x, y)] = C(c)
    return out


def frames(art):
    still = room(art)
    up = 0 if art else DROP
    beam = 10 if art else 25
    wire, spots = sk.string([(0, beam + 4), (25, beam + 4), (51, beam + 4)], 2, 6)
    for q in wire:
        still[q] = C('#2A1A24')
    lay(still, pillow(art, False))
    out = []
    for k in range(FRAMES):
        b, late = k // 3, (k - 1) // 3 % BEATS        # the band's beat, and everyone else's
        red, green = slow(k, .0), slow(k, .5)
        f = dict(still)
        lit, throw = sk.bulbs(spots, lambda i, j: .55 + .35 * slow(j, i * .25 % 1), 5, 1.4)
        lay(f, lit(k))
        who = at(LADY, late)
        if who:
            pose, dy = who
            px = gels(outlined(moved(lady(pose), 53, 18 + up + dy)), red, green)
            lay(f, {q: p for q, p in px.items() if q[1] >= beam + 3 and q[0] >= 49})
        bop = late % 2
        lay(f, gels(outlined(moved(sprite(NEWCOMER, NEWCOMER_KEY), 54, 38 + up + bop)), red, green))
        lay(f, gels(outlined(moved(washer(k), -4, 41 + up)), red, green))
        lay(f, gels(moved(pile(k), -4, 41 + up), red, green))
        lay(f, gels(outlined(moved(drummer(k), 40, 19 + up)), red, green))
        lay(f, gels(moved(kit(k), 40, 22 + up), red, green))
        lay(f, gels(outlined(moved(bassist(k), 12, 20 + up)), red, green))
        jump = at(SINGER, b) == 'jump'
        lay(f, pillow(art, jump))
        lay(f, gels(outlined(moved(singer(k), 28, 20 + up + (2 if not art and jump else 0))), red, green))
        mic = {(26, 31 + y): tone('chrome', 5.6) for y in range(0, 30)}
        mic.update({(26, 30): tone('chrome', 7), (27, 30): tone('chrome', 8), (27, 29): tone('chrome', 8.6), (28, 29): tone('chrome', 9),
                    (28, 30): tone('chrome', 7), (28, 28): tone('chrome', 9), (27, 28): tone('chrome', 8)})
        lay(f, outlined(moved(mic, 0, up)))
        hook, hang = (17, 8) if art else (4, 12)
        for x, y in line(hook, 0, hook + swing(k), hang):
            put(f, x, y, C('#0E0A14' if art else '#4A3A48'))
        lay(f, bulb(hook + swing(k), hang + 1))
        for px, head in crowd(k, art):
            px = outlined(px)
            lay(f, gels(px, red, green, True) if head else px)
        if not art:                                           # nothing beside the clock may change
            f.update({q: p for q, p in still.items() if sk.near_calm(*q)})
        lamp = sk.glow(17 + swing(k), 11, 16, 2.4)
        left, right = sk.glow(8, 24 + up, 34, 3.2), sk.glow(50, 24 + up, 34, 2.8)

        def held(g):
            return lambda x, y, j: g(x, y, 0) if art or y > 27 else 0
        lights = [(held(lambda x, y, j: left(x, y, 0) * (.7 + .3 * red)), RED),
                  (held(lambda x, y, j: right(x, y, 0) * (.7 + .3 * green)), '#88D84C'),
                  (held(lambda x, y, j: throw(x, y, k)), WARM)]
        if art:
            lights.append((lambda x, y, j: lamp(x, y, 0), WARM))
        out.append({q: hold(c) for q, c in sk.render(f, lights, k, .13).items()})
    return out


def bulb(x, y):
    return outlined({(x, y): tone('brass', 5), (x - 1, y + 1): C('#FFD880'), (x, y + 1): C('#FFF8DC'), (x + 1, y + 1): C('#FFD880'),
                     (x - 1, y + 2): C('#FFE8A8'), (x, y + 2): C('#FFFFF0'), (x + 1, y + 2): C('#FFE8A8'), (x - 1, y + 3): C('#F4BC60'), (x, y + 3): C('#FFD880'), (x + 1, y + 3): C('#F4BC60')},
                    C('#7A4A30'))


KEEP = {INK} | {sk.paint_kit.stops_colour(CEILING, y).upper() for y in range(25)}     # no bands behind the clock


# The 215 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1180 7180 7780 125F 0C73 185F 130B 7E3A 823A 1570 8BAC 8D70 1A47 0ED0 192A 1B80 1780 2380 1C80 2880 4880 2280 9F80 9A80 2512 12C9 10A4 27D5 1E74 2DEC 2A88 1A80 2511 2B80 4780 9980 2C80 4880 4880 2D50 1731 1324 2E16 2816 3616 2F0D B06C A60D 3080 1A80 4C80 35F5 3C54 5156 394F 1D97 1DB5 3A69 1E74 1480 3B80 6280 BC80 3C80 5E80 5C80 3C80 6C80 8C80 3D37 255D 31DB 3D80 2180 5D80 3F2C 2571 20F4 40D3 4127 5758 41E6 98E6 66B3 4480 5F80 9880 4680 C780 B580 46AB 3491 2F65 47DC 2C0C 2682 4A41 24FC 1273 4A4D 25C8 1FF5 4A80 3A80 4880 4C80 5480 8880 4CA1 4F24 5B37 4D53 2ECC 39E9 4D80 4480 5080 4E80 2A80 7180 5080 1880 1280 512B 6634 3A06 5180 A680 622A 5480 6080 9C80 5480 B480 E880 5575 2B29 29A3 5580 1080 232B 581C 3535 3E81 58FF C6FF 8580 5ACB 74BD 3CD8 5B36 3A43 1AE5 5BBA 333F 2689 5DC4 6892 8207 5E80 4A80 4280 5EF7 59DE 5E80 6080 9280 E080 6119 B480 5E4C 6275 1EAA 148C 6295 96CC 92C8 64D5 76FF 50AA 64EC 8524 3F52 64F5 4E31 5345 66D7 6F78 8950 6780 3980 8C80 67DF 40B2 2A8E 6BC1 148E 288E 6BC3 232A 14D8 6BF2 761D 8E77 6C00 D0FF 76FF 6C6B 3379 1A97 6E8C 951D 41ED 6F86 4A77 1F7F 7080 3E80 9580 70CF AA0F 8298 7296 8B6E 5392 74FC 7248 69EB 7646 3446 2D15 774B 7DB9 963C 7978 2B14 179B 7A66 4866 3064 7A80 1C80 3080 7C53 7134 815A 7C80 9480 C480 7D1A 9FFA 530A 7E0C 8781 3195 7ED3 72CE 31E9 8462 3061 2204 8560 4B79 3037 8680 5180 A880 875A 8544 780B 8922 389C 3113 8980 6080 2680 8A08 AF20 86A4 8A68 5A80 7468 8A88 4155 1E85 8ABE 9993 398C 8CB4 1C46 300D 8D80 9880 B180 8D82 A666 6DFC 8E9E 85E3 3A05 925A 8794 9065 928D 533E 4558 9372 B714 7663 946F A3F2 3DD4 9470 BA60 6503 956F 651B 3C2E 95FE 570D 364A 9692 5B5A 14AC 9880 A380 BA80 98DA 3711 2609 991E 3EC8 34EA 9AFF 68C1 5925 9C80 2480 6480 9EB3 5929 6A3A A06F 7E08 59DA A080 9325 57B9 A080 F080 4B80 A180 6A80 BF80 A480 BC80 E080 A4FC B68A 8188 A5BA C6D1 7447 A5E3 9846 4023 A63E 441D 35CF A65A 6FC8 4711 A7E6 B441 3903 A980 7B80 3080 A9BA 9C21 A0CC A9CE A1BF 2DD2 AB6C 3CCA 299C AC80 2480 3280 AD2E 749C 8F6C AD4C B25A 49EF AD9D 6B11 3FF4 ADC8 50C1 4085 ADCC 7AC6 44F2 AECD 492B 1D3E AED0 786D 24E2 B12F 4D88 2AAB B1D0 5702 60A8 B4A2 4F16 78C4 B580 7480 1780 B63F A83F A8B1 B704 CB75 88E9 B7DB C1DB D22F B86E A256 4B66 B880 38EF 381E B8FE 98D3 60FA BC80 7480 4B80 BD03 5564 40E2 BD5F 78F7 3E66 BE05 6EFA 7CD4 BE80 2E80 3880 BF0E DFD5 A980 BF57 E719 9270 C157 B9E0 B98D C1DB B2DB AF1F C3AA 4F0E 2E4D C3EA CBE7 5C91 C576 CF9E 40C8 C6E7 895C 4B39 C72F 821B 562F C7D0 6053 887A C86D 4E12 6132 CAC8 3BB4 3A99 CB8D BDC5 645B CD80 8880 5480 CE80 D680 E180 CF30 DE77 74A1 CF64 C548 3BB4 D080 4880 8080 D285 8E69 6DFE D3EF 5FA7 3D6C D56C 446D 3F3A D5E4 63A3 2CBD D765 8D2C 43B9 D84B D04D 7E72 D880 9880 5080 D8BD 5ABE 6E25 DC80 B480 5580 DD80 E380 EA80 E038 80E2 75A1 E083 4478 3881 E2F5 6EBC 454D E31B A11F 9679 E577 A71C 7377 E580 B380 3E80 E680 AC80 2F80 E880 4680 8C80 EA80 DB80 C880 EB6B F0FC F856 EC80 BE80 4C80 EDEC 8580 47CD F080 6080 7C80 F280 BC80 7080 F2B8 8098 33CD F380 BC80 9780 F380 D380 9A80 F3D2 E853 D54D F480 C880 4C80 F499 7D58 599B F4B6 BBEC 60A6 F5A9 4E25 38A9 F7A4 DD80 9002 F944 8F65 6DC7 F993 9BAC 7FCD FA21 D02F 6D6D FCFD D883 8012 FDE9 B0AD A288 FE21 59AF 4980 FF33 E889 A9C5 FF80 6C87 7054 FF80 755B 82E8 FF80 8C80 B480 FF80 F680 E080 FF80 FF80 F080'.split()]).reshape(-1, 3)


@functools.lru_cache(maxsize=None)
def hold(colour):
    """The nearest of the held colours; the kept ones stay."""
    if colour in KEEP:
        return colour
    near = ((np.array(sk.rgb(colour)) - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin()
    return sk.hexc(HELD[near] // 256)


@functools.lru_cache(maxsize=None)
def prepare():
    """Both versions' frames, with the odd pixel that would flicker held still."""
    return sk.settle({art: frames(art) for art in (False, True)}, KEEP)


def paint(v):
    sk.press(v, prepare()[v.art])


if __name__ == '__main__':
    _, problems, code = sk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, keep=KEEP, skies={'the ceiling': CEILING})
    sk.finish(problems, code)
