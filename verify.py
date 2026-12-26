#!/usr/bin/env python3
"""Verify union-free families/constructions for Erdos #447. Stdlib only.
M(n) = max size of family F of subsets of [n] with no distinct A,B,C in F,
A union B = C. Checks: exact-value witnesses n<=7 (constructions),
lower-bound constructions n=8,9,10, negative controls."""
import itertools, json
from pathlib import Path

def is_union_free(fam):
    S = set(fam)
    assert len(S) == len(fam), 'duplicate sets'
    for a in fam:
        for b in fam:
            if a < b:
                c = a | b
                if c in S and c != a and c != b:
                    return False, (a, b, c)
    return True, None

def construction(n):
    """All ceil(n/2)-sets + empty + singletons {i}, i!=0 + pairs {0,i}, i!=0.
    Valid for n>=7 (checked directly below for n=7..12)."""
    k = (n + 1) // 2
    fam = [0] + [1 << i for i in range(1, n)] + [1 | (1 << i) for i in range(1, n)]
    fam += [sum(1 << i for i in S) for S in itertools.combinations(range(n), k)]
    return fam

def main():
    here = Path(__file__).parent
    data = json.loads((here / 'data' / 'families.json').read_text())
    # constructions
    for n in range(7, 13):
        fam = construction(n)
        ok, bad = is_union_free(fam)
        assert ok, (n, bad)
        print(f'construction n={n}: size {len(fam)} union-free OK')
    assert len(construction(7)) == 48 == data['M_exact']['7']
    assert len(construction(9)) == 143 and len(construction(10)) == 271
    # stored families
    for key, n in [('family_n7_masks', 7), ('family_n8_masks', 8)]:
        fam = data[key]
        ok, bad = is_union_free(fam)
        assert ok, (key, bad)
        print(f'{key}: size {len(fam)} union-free OK')
    assert len(data['family_n8_masks']) >= 86
    # small exact witnesses: empty + singletons + layer ceil(n/2) works n=5,6;
    # n=4 witness empty + singletons + co-singletons
    for n, fam in [
        (5, [0] + [1 << i for i in range(5)] +
            [sum(1 << i for i in S) for S in itertools.combinations(range(5), 3)]),
        (6, [0] + [1 << i for i in range(6)] +
            [sum(1 << i for i in S) for S in itertools.combinations(range(6), 3)]),
        (4, [0] + [1 << i for i in range(4)] + [(0b1111) ^ (1 << i) for i in range(4)]),
    ]:
        ok, bad = is_union_free(fam)
        assert ok, (n, bad)
        assert len(fam) == data['M_exact'][str(n)], (n, len(fam))
        print(f'witness n={n}: size {len(fam)} = M({n}) OK')
    # negative controls: adding {0} singleton to n=7 construction breaks it
    fam = construction(7) + [1]
    ok, bad = is_union_free(fam)
    assert not ok, 'negative control failed'
    fam = construction(8) + [0b11111111]
    ok, bad = is_union_free(fam)
    assert not ok, 'negative control 2 failed'
    print('negative controls OK')
    print('ALL CHECKS PASS')

if __name__ == '__main__':
    main()
