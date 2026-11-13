"""Regenerate Table 9 of Wu, Tao & Yang (2020), Int. J. Environ. Res. Public Health 17(14), 4963,
from NumPy's legacy Mersenne Twister seeded with 5489 (MATLAB's startup generator), and compare
every cell with table9.csv.

Recipe (MATLAB notation; NumPy's RandomState(5489).random_sample() equals MATLAB's rand):
    rng('default'); rand(2710,1);  waste = 500 + 500*rand(30,1);      % Amount of Waste (kg)
    rand(8398-2740,1);             xy    = 5*rand(32,2);              % X and Y Coordinate

Writes compare.csv; exits non-zero unless every claimed cell equals the published value at the
printed precision (two decimals; the paper drops trailing zeros).
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WASTE_OFFSET = 2710          # 0-based stream position of the first waste draw
XY_OFFSET = 8398             # first draw of the X column; the Y column starts 32 draws later
SLOTS = 32                   # draws per coordinate column

stream = np.random.RandomState(5489).random_sample(XY_OFFSET + 2 * SLOTS)

# Row of Table 9 -> slot (0..31) of the coordinate columns it matches. Slots 0-2 and 4-18 and 20-30
# are rows 1-3, 4-18 and 20-30 in order (row k is slot k-1 up to row 3, slot k after that). Two rows
# are out of order: point 19 sits in slot 3 and the Disposal Center in slot 19. Slot 31 is unused.
SLOT = {0: 19}
for k in range(1, 31):
    SLOT[k] = 3 if k == 19 else (k - 1 if k <= 3 else k)

# Published coordinate cells that do not equal the draw in their slot: (row, column). They are
# reported in compare.csv and in the summary but are not claimed.
NOT_CLAIMED = {(21, 'X Coordinate'), (24, 'X Coordinate'), (29, 'X Coordinate'),
               (24, 'Y Coordinate'), (29, 'Y Coordinate')}

rows = list(csv.DictReader(open(HERE / 'table9.csv', encoding='utf-8')))
cols = ['X Coordinate', 'Y Coordinate', 'Amount of Waste (kg)']
out, n_ok, n_claimed, unclaimed = [], 0, 0, []
for r in rows:
    k = 0 if r['Point'] == 'Disposal Center' else int(r['Point'])
    gen = {'X Coordinate': 5 * stream[XY_OFFSET + SLOT[k]],
           'Y Coordinate': 5 * stream[XY_OFFSET + SLOTS + SLOT[k]]}
    if k:
        gen['Amount of Waste (kg)'] = 500 + 500 * stream[WASTE_OFFSET + k - 1]
    o = {'Point': r['Point'], 'Priority': r['Priority'], 'stream_slot': SLOT[k]}
    for c in cols:
        pub = r[c]
        if c not in gen:                       # the Disposal Center has no waste amount ("—")
            o.update({f'{c}_published': pub, f'{c}_generated': '', f'{c}_diff': ''})
            continue
        g = float(gen[c])
        d = float(pub) - g
        o.update({f'{c}_published': pub, f'{c}_generated': repr(g), f'{c}_diff': '0' if d == 0 else f'{d:.2e}'})
        same = round(g, 2) == float(pub)        # printed value = generated value rounded to 2 decimals
        if (k, c) in NOT_CLAIMED:
            if same:
                print(f'unexpected match for unclaimed cell: point {k}, {c}')
                sys.exit(1)
            unclaimed.append((k, c, pub, round(g, 2)))
        else:
            n_claimed += 1
            n_ok += same
            if not same:
                print(f'MISMATCH point {k}, {c}: published {pub}, generated {g!r}')
    out.append(o)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for name in cols:
    cells = [o for o in out if o[f'{name}_generated'] != '']
    ok = sum(1 for o in cells if round(float(o[f'{name}_generated']), 2) == float(o[f'{name}_published']))
    print(f'{name}: {ok} of {len(cells)} published cells equal the generated value')
for k, c, pub, g in unclaimed:
    print(f'  not reproduced: point {k}, {c}: published {pub}, draw in its slot gives {g}')
print(f'\n{n_ok} of {n_claimed} claimed cells reproduced ({len(unclaimed)} listed cells not reproduced).')
sys.exit(0 if n_ok == n_claimed else 1)
