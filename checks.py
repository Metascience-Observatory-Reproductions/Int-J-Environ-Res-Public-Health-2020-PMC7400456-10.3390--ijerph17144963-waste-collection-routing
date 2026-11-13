"""Consistency checks on Table 9 that need no generator, plus a few stream checks, for
Wu, Tao & Yang (2020), Int. J. Environ. Res. Public Health 17(14), 4963.

Uses table9.csv (this paper) and earlier_ijerph17020458_table6.csv (Table 6 of Wu et al. 2020,
Int. J. Environ. Res. Public Health 17(2), 458). NumPy only.
"""
import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
T9 = list(csv.DictReader(open(HERE / 'table9.csv', encoding='utf-8')))
EARLY = list(csv.DictReader(open(HERE / 'earlier_ijerph17020458_table6.csv', encoding='utf-8')))
pts = T9[1:]
X = {0: 4.8, **{int(r['Point']): float(r['X Coordinate']) for r in pts}}
Y = {0: 4.74, **{int(r['Point']): float(r['Y Coordinate']) for r in pts}}
W = {int(r['Point']): float(r['Amount of Waste (kg)']) for r in pts}
PRI = {int(r['Point']): r['Priority'] for r in pts}
stream = np.random.RandomState(5489).random_sample(200000)

print('1. Ranges of the published values')
print(f"   waste: min {min(W.values())}, max {max(W.values())}, n {len(W)} (500 + 500*u gives [500, 1000))")
print(f"   X: min {min(X[k] for k in range(1,31))}, max {max(X[k] for k in range(1,31))}; "
      f"Y: min {min(Y[k] for k in range(1,31))}, max {max(Y[k] for k in range(1,31))} (5*u gives [0, 5))")
print(f"   Disposal Center: ({X[0]}, {Y[0]})")

print('\n2. Priority column')
hi = sum(1 for v in PRI.values() if v == 'High')
print(f"   {hi} High, {len(PRI) - hi} General")
h = np.array([PRI[k] == 'High' for k in range(1, 31)])
hits = []
for st in range(len(stream) - 30):
    w = stream[st:st + 30]
    a, b = w[h], w[~h]
    if a.max() < b.min() or a.min() > b.max():
        hits.append(st)
print(f"   30-draw windows in the first 200,000 draws of the seed-5489 stream where one threshold "
      f"separates High from General (table order): {len(hits)}")

print('\n3. Where the published coordinates sit in the stream (X from draw 8398, Y from draw 8430)')
slot = {0: 19}
for k in range(1, 31):
    slot[k] = 3 if k == 19 else (k - 1 if k <= 3 else k)
off = {k: j for k, j in slot.items()}
bad = []
for k in range(31):
    gx = 5 * stream[8398 + slot[k]]; gy = 5 * stream[8430 + slot[k]]
    if round(gx, 2) != X[k] or round(gy, 2) != Y[k]:
        bad.append(k)
        print(f"   row {k}: published ({X[k]}, {Y[k]}); draws in its slot give ({gx:.2f}, {gy:.2f})")
window = {round(5 * stream[p], 2) for p in range(8398, 8462)}
for k, col, v in [(21, 'X', X[21]), (24, 'X', X[24]), (24, 'Y', Y[24]), (29, 'X', X[29]), (29, 'Y', Y[29])]:
    where = [p for p in range(8398, 8462) if round(5 * stream[p], 2) == v]
    print(f"   point {k} {col} = {v}: appears among draws 8398-8461 at {where if where else 'no position'}")
print(f"   rows with at least one coordinate off the stream: {bad}")
print(f"   slots 3 and 19: point 19 = ({X[19]}, {Y[19]}) is in slot 3 (between points 3 and 4); "
      f"the Disposal Center = ({X[0]}, {Y[0]}) is in slot 19 (where point 19 would be)")

print('\n4. Collection times in Tables 12 and 13 against the published coordinates')
print('   model: time at a stop = (10/3 min per coordinate unit) x distance travelled + 5 min per earlier stop')
P = {k: (X[k], Y[k]) for k in range(31)}


def times(route, unrounded=None):
    pos = unrounded or P
    t, prev, out = 0.0, 0, {}
    for k, n in enumerate(route[1:-1]):
        t += math.dist(pos[prev], pos[n]) * 10 / 3
        out[n] = t + 5 * k
        prev = n
    return out


# route sequences and the published (bin: time) pairs, transcribed from Tables 12 and 13.
# Table 12 route 1 ({6,24,9,021,24,9,0}) is garbled in the paper and left out.
TABLES = {
    'Table 13': [([0, 27, 5, 11, 0], {27: 16.92}), ([0, 15, 1, 30, 16, 0], {15: 11.38}),
                 ([0, 10, 8, 20, 12, 0], {10: 8.22}), ([0, 7, 29, 14, 24, 0], {7: 15.70}),
                 ([0, 25, 28, 3, 0], {25: 17.59}), ([0, 17, 22, 19, 23, 0], {17: 14.73}),
                 ([0, 2, 4, 21, 9, 0], {2: 12.93, 4: 30.04}), ([0, 26, 18, 13, 0], {26: 3.52}),
                 ([0, 6, 0], {6: 10.69})],
    'Table 12': [([0, 15, 11, 7, 0], {15: 11.38, 7: 35.65}), ([0, 8, 4, 12, 0], {4: 29.03}),
                 ([0, 25, 14, 0], {25: 17.59}), ([0, 27, 6, 28, 0], {27: 16.92, 6: 29.74}),
                 ([0, 5, 26, 10, 0], {26: 17.95, 10: 28.62}), ([0, 3, 2, 0], {2: 28.62})],
}
G = {0: (5 * stream[8398 + 19], 5 * stream[8430 + 19])}
for k in range(1, 31):
    G[k] = (5 * stream[8398 + slot[k]], 5 * stream[8430 + slot[k]])
G.update({k: P[k] for k in (21, 24, 29)})   # off-stream rows keep their published values
n_pairs = n_r = n_u = n_close = 0
for tab, routes in TABLES.items():
    for route, pub in routes:
        tr, tu = times(route), times(route, G)
        for b, v in pub.items():
            n_pairs += 1
            r_ok = round(tr[b], 2) == v
            u_ok = round(tu[b], 2) == v
            n_r += r_ok
            n_u += u_ok
            n_close += abs(tr[b] - v) <= 0.0101
            if not r_ok:
                print(f"   {tab} route {route}, bin {b}: published {v}, model {tr[b]:.3f}")
print(f"   {n_r} of {n_pairs} published times equal the model at 2 decimals using the printed (rounded) "
      f"coordinates; {n_close} are within 0.01; with unrounded generated coordinates {n_u} of {n_pairs}")

print('\n5. Earlier version: Table 6 of 10.3390/ijerph17020458 (published January 2020, same first author)')
same_xy = sum(1 for r in EARLY[1:] if float(r['X Coordinate']) == X[int(r['Point'])] and float(r['Y Coordinate']) == Y[int(r['Point'])])
print(f"   coordinates identical in {same_xy} of 30 points; Depot there is ({EARLY[0]['X Coordinate']}, "
      f"{EARLY[0]['Y Coordinate']}), the Disposal Center here is ({X[0]}, {Y[0]})")
rounded = sum(1 for r in EARLY[1:] if round(0.6 * W[int(r['Point'])], 3) == float(r['Amount of Waste']))
unr = sum(1 for r in EARLY[1:]
          if round(0.6 * (500 + 500 * stream[2710 + int(r['Point']) - 1]), 3) == float(r['Amount of Waste']))
print(f"   its waste amount = 0.6 x this paper's printed amount (3 decimals) for {rounded} of 30 points; "
      f"0.6 x the unrounded draw for {unr} of 30")
print('   (that paper says "the waste amount in original data is processed by multiplied by 60%")')
