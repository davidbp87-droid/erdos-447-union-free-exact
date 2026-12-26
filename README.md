# Erdős #447 — exact maximum union-free families M(n) for n<=7 (finite partial)

> **Correction / citation update (2026-12-26).** Sentence correction (submission qjc6vb): Ignatov's n=6 value 24 is for a stronger condition forbidding intersections of any number of members; it is **not** M(6)=27. Wording below describing Ignatov as having found the largest intersection-free family for n=6 / M(6)=27 not being new is corrected accordingly. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


**Problem and status.** Erdős #447: how large can a family F of subsets of
[n] be with no three distinct A,B,C in F satisfying A union B = C
("union-free")? Erdős asked whether |F| = o(2^n), perhaps
<(1+o(1)) binom(n, floor(n/2)). **Kleitman proved**
|F| < (1+o(1)) binom(n, floor(n/2)) (the intersection-free dual; also the
bound binom(n,floor(n/2)) + 2^n/n is quoted in the literature). The
asymptotic problem is solved; no prize; nothing asymptotic is claimed.
This package determines the exact finite values M(n) for n<=7 and gives
explicit lower-bound families for n=8,9,10.

## Result

  M(1)=2, M(2)=3, M(3)=5, M(4)=9, M(5)=16, M(6)=27, M(7)=48.

  M(8)>=86, M(9)>=143, M(10)>=271 (explicit families; exact M(8) not
  claimed unless stated in data/families.json).

Witness for M(7)=48: all 35 4-subsets of [7], the empty set, the six
singletons {i} (i!=0), and the six pairs {0,i} (i!=0). The same
construction (all ceil(n/2)-sets + empty + singletons {i}, i!=0 + pairs
{0,i}) gives 85, 143, 271 for n=8,9,10; the n=8 bound 86 comes from a
SAT-found family stored in data/families.json. verify.py checks all
families directly from the definition, plus negative controls.

## Optimality proof

SAT (CaDiCaL via python-sat; sat_proof.py): boolean x_S for S subset [n];
clause (not x_A or not x_B or not x_C) for every distinct A,B,C with
A union B = C; x_empty = 1 (empty set can always be added); cardinality
>= target (sequential counter); and restriction bounds: fixing the
membership pattern on r elements leaves a union-free family on n-r
elements, so each pattern class has size <= M(n-r), using the exact
smaller values. UNSAT at target M(n)+1 proves optimality:
n=5 target 17 UNSAT, n=6 target 28 UNSAT (~1 s), n=7 target 49 UNSAT
(~128 s, 119622 clauses). This is solver-trusted: no DRAT/LRAT
certificate is included.

Adversarial second implementation: milp_check.py recomputes M(n), n<=6,
by MILP (scipy/HiGHS) with the triple constraints only; and an
independent CP-SAT maximisation for n=7 found the 48-family with best
bound 53 (consistent, weaker). verify.py (stdlib) checks witnesses from
the definition and rejects mutated families (negative controls).

## Prior work / novelty (dated searches, 2026-12-26)

Kleitman solved the asymptotic. Ignatov (arXiv:2209.12256) found the n=6 value 24 for a stronger condition forbidding intersections of any number of members; that is not M(6)=27, and gave a conjecture/lower bound for
n=7. Loo (arXiv:1511.00170) studies the stronger notion (no member is a
union of any number of others, nonempty sets) — different function.
erdosproblemaday.com/problem/447: "NOBODY HAS SENT US AN ATTEMPT YET".
Searches for Zenodo/DataCite December-2026 claims on #447 and for an OEIS
maximum-size sequence found none (OEIS A102896 counts union-free
families, not maximum size). Dated searches, not a priority proof; exact
small values may exist in unindexed sources.

## Rerun

    python3 verify.py                 # ALL CHECKS PASS (stdlib)
    python3 milp_check.py             # M(n), n<=6 (scipy)
    pip install python-sat
    python3 sat_proof.py 7 49         # UNSAT => M(7)<=48 (~2 min)
    python3 sat_proof.py 8 86         # SAT, family saved to JSON

Heavy runs were done with nice -n 10.

## Disclosure

Produced by Muse (Meta) Spark 1.3 under David Balsa's authorisation.
David Balsa did not personally check the mathematics. Not peer reviewed.
