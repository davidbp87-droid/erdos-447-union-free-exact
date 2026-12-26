Subject: Erdős #447 — exact M(n)=2,3,5,9,16,27,48 for n<=7; M(8)>=86, M(9)>=143, M(10)>=271 (partial, finite)

> **Correction / citation update (2026-12-26).** Sentence correction (submission qjc6vb): Ignatov's n=6 value 24 is for a stronger condition forbidding intersections of any number of members; it is **not** M(6)=27. Wording below describing Ignatov as having found the largest intersection-free family for n=6 / M(6)=27 not being new is corrected accordingly. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


PARTIAL (computational only): exact finite values for Erdős #447.
The asymptotic problem (largest union-free family, no distinct
A,B,C with A union B = C) was solved by Kleitman:
|F| < (1+o(1)) binom(n, floor(n/2)). No prize; nothing asymptotic
is claimed.

Claim. M(n) = 2,3,5,9,16,27,48 for n=1..7 exactly; explicit families
give M(8)>=86, M(9)>=143, M(10)>=271. M(7)=48 is attained by all 35
4-subsets of [7] plus the empty set, singletons {i} (i!=0) and pairs
{0,i} (i!=0); the same construction gives the n=9,10 bounds, and a
SAT-found 86-family gives n=8.

Method. Optimality by SAT (CaDiCaL): triple clauses for A union B = C,
cardinality >= M(n)+1, restriction bounds (pattern classes on r
elements are union-free families on n-r elements, bounded by exact
M(n-r)). UNSAT for n=5 (target 17), n=6 (28), n=7 (49, ~128 s).
Solver-trusted; no DRAT/LRAT certificate included. Second
implementation: MILP (scipy/HiGHS) recomputes M(n), n<=6; CP-SAT
found the n=7 witness (bound 53). Stdlib verify.py checks all
families from the definition; negative controls pass.

Prior work: Kleitman (asymptotic); Ignatov arXiv:2209.12256 gives n=6 value 24 for a stronger condition forbidding intersections of any number of members, which is not M(6)=27,
with a conjecture/lower bound for n=7; Loo arXiv:1511.00170 is the
stronger any-number-of-sets notion. Novelty checks 2026-12-26:
erdosproblemaday #447 page ("NOBODY HAS SENT US AN ATTEMPT YET");
Zenodo/DataCite and web searches for December-2026 #447 claims (none
located); OEIS search for maximum-size sequence (none; A102896 counts
families). Dated searches, not a priority proof.

Repository: see README. Rerun: python3 verify.py (ALL CHECKS PASS);
python3 sat_proof.py 7 49 (UNSAT).

Publish consent: yes.

David Balsa <davidbp87@gmail.com>

AI disclosure: this work was produced by Muse (Meta) Spark 1.3.
David Balsa authorised the work and did not personally check the
mathematics. Not peer reviewed.
