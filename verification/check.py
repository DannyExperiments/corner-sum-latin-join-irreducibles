"""Independent discrete reproduction. Run from the claim directory, without -O."""
from argparse import ArgumentParser
from heapq import heappop, heappush
from itertools import combinations, product
import json
from math import prod
from pathlib import Path

AXES = range(3)


def shifted(x, r, d):
    return x[:r] + (x[r] + d,) + x[r + 1:]


def bounds(x, r, n):
    a, b = x[:r] + x[r + 1:]
    return max(0, a+b-n), min(a, b)


def faces(n):
    return {x: prod(x)//n for x in product(range(n+1), repeat=3) if 0 in x or n in x}


def enumerate_lattice(n):
    # Only use the prescribed faces and all six local inequalities.
    interior = list(product(range(1, n), repeat=3))
    c = faces(n)
    constraints = []
    for x in interior:
        incoming, outgoing = [], []
        for r in AXES:
            low, high = bounds(x, r, n)
            incoming.append((shifted(x, r, -1), low, high))
            if x[r] == n-1:
                outgoing.append((shifted(x, r, 1), low, high))
        constraints.append((incoming, outgoing))

    def visit(i):
        if i == len(interior):
            yield tuple(c[x] for x in interior)
            return
        x = interior[i]
        incoming, outgoing = constraints[i]
        lower = max(c[q] + low for q, low, high in incoming)
        upper = min(c[q] + high for q, low, high in incoming)
        for q, low, high in outgoing:
            lower = max(lower, c[q]-high)
            upper = min(upper, c[q]-low)
        for h in range(lower, upper+1):
            c[x] = h
            yield from visit(i+1)

    return set(visit(0))


def extremes(x, n):
    i, j, k = x
    low, high = bounds(x, 2, n)
    return max(k*low, i*j-(n-k)*high), min(k*high, i*j-(n-k)*low)


def block_distance(p, x, n, orders):
    costs = []
    for order in orders:
        v = p
        total = 0
        for r in order:
            low, high = bounds(v, r, n)
            d = x[r]-v[r]
            total += d*(low if d < 0 else high)
            v = shifted(v, r, d)
        costs.append(total)
    return min(costs)


def distance(p, n):
    # Nonnegative integral reduced costs from the polynomial xyz.
    reduced = {p: 0}
    queue = [(0, p)]
    while queue:
        value, u = heappop(queue)
        if value != reduced[u]:
            continue
        for r, d in product(AXES, (-1, 1)):
            v = shifted(u, r, d)
            if 0 <= v[r] <= n:
                low, high = bounds(u, r, n)
                w = n*(high if d == 1 else -low) + prod(u)-prod(v)
                assert w >= 0
                new = value + w
                if new < reduced.get(v, float('inf')):
                    reduced[v] = new
                    heappush(queue, (new, v))
    assert all((v + prod(x)-prod(p)) % n == 0 for x, v in reduced.items())
    return {x: (v+prod(x)-prod(p))//n for x, v in reduced.items()}


def check_h(c, n, p):
    h = {x: sum((-1)**sum(mask)*c[tuple(v-m for v, m in zip(x, mask))]
                for mask in product((0, 1), repeat=3))
         for x in product(range(1, n+1), repeat=3)}
    prefix = dict(h)
    for r in AXES:
        for x in h:
            if x[r] > 1:
                prefix[x] += prefix[shifted(x, r, -1)]
    assert all(prefix.get(x, 0) == value for x, value in c.items())
    marks = []
    for x in product(range(1, n), repeat=3):
        for r in AXES:
            low, high = bounds(x, r, n)
            totals = [sum(v for y, v in h.items()
                          if y[r] == plane and all(y[t] <= x[t] for t in AXES if t != r))
                      for plane in (x[r], x[r]+1)]
            if not (totals[0] < high and totals[1] > low):
                break
        else:
            marks.append(x)
    assert marks == [p]


def classified(n, orders):
    grid = list(product(range(n+1), repeat=3))
    inside = list(product(range(1, n), repeat=3))
    maxes = {x: extremes(x, n)[1] for x in grid}
    by_pair = {}
    for p in inside:
        shortest = distance(p, n)
        six = {x: block_distance(p, x, n, orders) for x in grid}
        for h in range(*extremes(p, n)):
            c = {x: min(maxes[x], h+six[x]) for x in grid}
            assert all(v == min(maxes[x], h+shortest[x]) for x, v in c.items()), (n, p, h, 'clipped distance')
            if n <= 4:
                assert all(c[x] == y for x, y in faces(n).items())
                check_h(c, n, p)
            by_pair[p, h] = tuple(c[x] for x in inside)
    assert len(set(by_pair.values())) == len(by_pair)
    if n <= 4:
        for (p, h), c in by_pair.items():
            for (q, g), d in by_pair.items():
                assert all(a >= b for a, b in zip(c, d)) == (g+block_distance(q, p, n, orders) <= h)
    return by_pair


def check_lattice(n, by_pair):
    lattice = enumerate_lattice(n)
    ji = set()
    for c in lattice:
        count = sum(c[:i] + (x+1,) + c[i+1:] in lattice for i, x in enumerate(c))
        if count >= 2:
            # Two distinct feasible unit increases have numerical meet c.
            continue
        # Compute the Bruhat join of all strictly lower elements directly.
        # In a finite lattice c is irreducible iff that join exists and differs from c.
        strict = [a for a in lattice if a != c and all(i >= j for i, j in zip(a, c))]
        if strict and tuple(map(min, zip(*strict))) != c:
            ji.add(c)
    if n <= 3:
        # Enumerate the defining joins themselves over all distinct pairs.
        decomposable = {tuple(map(min, zip(a, b))) for a, b in combinations(lattice, 2)
                        if any(i < j for i, j in zip(a, b)) and any(i > j for i, j in zip(a, b))}
        bottom = tuple(map(max, zip(*lattice))) if n > 1 else ()
        assert ji == lattice - decomposable - {bottom}
    assert ji == set(by_pair.values()), (n, 'full lattice')
    return len(lattice)


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--model', type=Path, default=Path('verification/model.json'))
    parser.add_argument('--max-order', type=int, default=7)
    args = parser.parse_args()
    model = json.loads(args.model.read_text())
    orders = model['axis_orders']
    for n in range(1, args.max_order+1):
        pairs = classified(n, orders)
        size = check_lattice(n, pairs) if n <= 4 else 'distance-only'
        print(f'n={n} lattice={size} distinct_pairs={len(pairs)}', flush=True)
