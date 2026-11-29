"""Usage: python3 verification/check_construction.py object/construction.json [--limit 37]."""
import argparse
import json
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path


def diamond(n):
    # Zero-based row i of plane k, filled left-to-right from the nearer edge.
    planes = []
    for k in range(n):
        plane = []
        for i in range(n):
            left, right = abs(i-k), n-1-abs(n-1-i-k)
            plane.extend(0 if j < left or j > right else 1-2*((j-left) % 2)
                         for j in range(n))
        planes.append(plane)
    return planes


def labels(n, slope):
    # Explicit physical sequence traversed by the even representatives of Z/(2n).
    order = [min(2*u, 2*n-1-2*u) for u in range(n)]
    ids = [0]*(n*n)
    for t in range(n):
        for u, i in enumerate(order):
            ids[n*i+order[(slope*u+t) % n]] = t
    return ids


def layers(n, ids):
    return [[int(t == value) for value in ids] for t in range(n)]


def signed(n, data):
    if n == 7:
        # Read A1 in Theorem 7.7 directly as single symbols and two replacement cells.
        board = ''.join(('1432567', '5371624', '4047153', '6725431',
                         '7563202', '2416375', '3154726'))
        planes = layers(7, [int(x)-1 for x in board])
        for i, j, triplet in [(2,1,(2,4,6)), (4,5,(1,2,4))]:
            for symbol, sign in zip(triplet, (1,-1,1)):
                planes[symbol-1][7*i+j] = sign
        return planes
    cert = data['signed_eleven' if n == 11 else 'signed_thirteen' if n == 13 else 'signed_large']
    ids = labels(n, cert['slope'])
    planes = layers(n, ids)
    a, b = cert['add_plane'], cert['subtract_plane_mod_n'] % n
    if 'positive_edges' in cert:
        edges = cert['positive_edges']
    else:
        vertices = cert['zero_based_cycle']
        edges = list(zip(vertices, vertices[1:] + vertices[:1]))
    earlier = set()
    for i, j in edges:
        earlier.add(ids[n*j+i])
        for p, coeff in ((a,1),(b,-1)):
            planes[p][n*i+j] += coeff
            planes[p][n*j+i] -= coeff
    earlier.discard(a)
    schedule = sorted(earlier) + [a,b] + sorted(set(range(n)) - earlier - {a,b})
    if sorted(schedule) != list(range(n)):
        raise ValueError('Invalid vertical ordering')
    return [planes[t] for t in schedule]


def line(entries):
    level = 0
    for value in entries:
        level += value
        if level not in (0,1):
            raise ValueError('Nonalternating line')
    if level != 1:
        raise ValueError('Incomplete line')


def inspect(n, d, planes, expect_signed):
    for cube in [d, planes]:
        for p in cube:
            for i in range(n):
                line(p[n*i:n*(i+1)])
                line(p[i::n])
        for vertical in zip(*cube):
            line(vertical)
    if any(-1 in p for p in planes) != expect_signed:
        raise ValueError('Unexpected Latin/signed status')
    for p in planes:
        support = [(q, v) for q, v in enumerate(p) if v]
        for e in d:
            if sum(e[q]*v for q, v in support) != 1:
                raise ValueError('Incorrect plane inner product')


def triangles(upper):
    # Start at 0..4, repeatedly choose a shorter strictly increasing interlacing row.
    if not upper:
        yield [()]
        return
    for lower in combinations(range(5), len(upper)-1):
        if all(upper[i] <= x <= upper[i+1] for i, x in enumerate(lower)):
            for rows in triangles(lower):
                yield rows+[upper]


def five():
    d = diamond(5)
    total, candidates = 0, []
    for tri in triangles(tuple(range(5))):
        total += 1
        p = [int(j in y)-int(j in x) for x,y in zip(tri,tri[1:]) for j in range(5)]
        if all(sum(a*b for a,b in zip(e,p)) == 1 for e in d):
            def mask(v):
                return sum(1<<i for i,x in enumerate(p) if x == v)
            candidates.append((mask(1), mask(-1)))
    frontier = {(0,False):1}
    for _ in range(5):
        nxt = Counter()
        for (on, signed_before), multiplicity in frontier.items():
            for plus,minus in candidates:
                if not on & plus and on & minus == minus:
                    nxt[(on ^ plus ^ minus, signed_before or bool(minus))] += multiplicity
        frontier = nxt
    full = (1<<25)-1
    return [total, len(candidates), sum(bool(m) for p,m in candidates),
            frontier[(full,False)], frontier[(full,True)]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('construction', type=Path)
    parser.add_argument('--limit', type=int, default=37)
    args = parser.parse_args()
    data = json.loads(args.construction.read_text())
    if data['signed_large']['minimum_order'] != 17:
        raise ValueError('Incorrect large family threshold')
    fig4 = ['+0000+0000+0000+', '0+00+-+00+-+00+0',
            '00+00+-++-+00+00', '000+00+00+00+000']
    if diamond(4) != [[{'+':1,'0':0,'-':-1}[x] for x in p] for p in fig4]:
        raise ValueError('Figure 3 mismatch')
    counts = five()
    if counts != [429,14,4,240,0]:
        raise ValueError(counts)
    tested, pair_count = [], 0
    for n in range(1,args.limit+1):
        if gcd(n,6) != 1:
            continue
        tested.append(n)
        d = diamond(n)
        inspect(n, d, layers(n, labels(n, data['latin_slope'])), False)
        pair_count += n*n
        if n >= 7:
            inspect(n, d, signed(n, data), True)
            pair_count += n*n
    damaged = layers(5, labels(5, data['latin_slope']))
    for p in damaged:
        for i in range(5):
            q = i*5
            p[q], p[q+2] = p[q+2], p[q]
    try:
        inspect(5, diamond(5), damaged, False)
    except ValueError as exc:
        if str(exc) != 'Incorrect plane inner product':
            raise
    else:
        raise ValueError('Deliberate permutation swap escape')
    print(json.dumps(dict(orders=tested, plane_inner_products=pair_count,
                          five_counts=counts, damage_detected=True)))


if __name__ == '__main__':
    main()
