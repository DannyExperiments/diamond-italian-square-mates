"""Independent finite audit: enumerate line words, compatible slices, and plane multisets."""
from itertools import combinations, combinations_with_replacement, permutations


def line_words():
    words = set()
    for support_size in (1, 3, 5):
        for support in combinations(range(5), support_size):
            row = [0] * 5
            for offset, col in enumerate(support):
                row[col] = (-1) ** offset
            words.add(tuple(row))
    return words


words = line_words()
prefixes = {row[:k] for row in words for k in range(6)}
diamond = []
for k in range(5):
    layer = []
    for i in range(5):
        for j in range(5):
            start = abs(i-j)
            end = 4-abs(i+j-4)
            layer.append((-1)**(k-start) if start <= k <= end else 0)
    diamond.append(tuple(layer))


def matrices(rows=()):
    if len(rows) == 5:
        yield sum(rows, ())
        return
    for row in words:
        extended = rows + (row,)
        if all(column in prefixes for column in zip(*extended)):
            yield from matrices(extended)


planes = []
total = 0
for m in matrices():
    total += 1
    if all(sum(x*y for x,y in zip(m,e)) == 1 for e in diamond):
        planes.append(m)

balanced = latin = signed = 0
for mset in combinations_with_replacement(range(len(planes)), 5):
    cols = list(zip(*(planes[k] for k in mset)))
    if any(sum(col) != 1 for col in cols):
        continue
    balanced += 1
    contains_negative = any(min(col) < 0 for col in cols)
    for order in set(permutations(mset)):
        if all(col in words for col in zip(*(planes[k] for k in order))):
            if contains_negative:
                signed += 1
            else:
                latin += 1
print(dict(asms=total, transversals=len(planes), signed_transversals=sum(-1 in p for p in planes),
    multisets_tested=sum(1 for _ in combinations_with_replacement(range(len(planes)),5)),
    balanced_multisets=balanced, ordered_latin=latin, ordered_signed=signed))
