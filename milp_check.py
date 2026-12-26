#!/usr/bin/env python3
"""Second implementation: exact M(n) for n<=6 by MILP (scipy/HiGHS),
max sum x_S s.t. x_A+x_B+x_C<=2 for distinct A,B,C with A union B=C."""
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
for n in range(1, 7):
    N = 1 << n; rows = []
    for C in range(N):
        subs = [A for A in range(1, N) if A & C == A and A != C]
        for i, A in enumerate(subs):
            for B in subs[i+1:]:
                if A | B == C: rows.append((A, B, C))
    A = lil_matrix((len(rows), N))
    for r, (a, b, c) in enumerate(rows):
        A[r, a] = 1; A[r, b] = 1; A[r, c] = 1
    res = milp(c=-np.ones(N),
               constraints=LinearConstraint(A.tocsr(), -np.inf, 2*np.ones(len(rows))),
               bounds=Bounds(0, 1), integrality=np.ones(N),
               options={'time_limit': 300, 'mip_rel_gap': 0})
    print(f'n={n} M(n)={round(-res.fun)} status={res.message}')
