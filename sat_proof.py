import sys,time,itertools
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType
n=int(sys.argv[1]);target=int(sys.argv[2])
N=1<<n; clauses=[]
for C in range(N):
    subs=[A for A in range(1,N) if A&C==A and A!=C]
    for i,A in enumerate(subs):
        for B in subs[i+1:]:
            if A|B==C: clauses.append([-(A+1),-(B+1),-(C+1)])
clauses.append([1])  # empty set in family (var s+1)
top=N
Mknown={1:2,2:3,3:5,4:9,5:16,6:27,7:48}
for r in (1,2,3):
    if n-r not in Mknown: continue
    for elems in itertools.combinations(range(n),r):
        for pat in range(1<<r):
            sel=[s+1 for s in range(N) if all(((s>>elems[j])&1)==((pat>>j)&1) for j in range(r))]
            enc=CardEnc.atmost(lits=sel,bound=Mknown[n-r],top_id=top,encoding=EncType.seqcounter)
            clauses+=enc.clauses; top=max(top,enc.nv)
enc=CardEnc.atleast(lits=list(range(1,N+1)),bound=target,top_id=top,encoding=EncType.seqcounter)
clauses+=enc.clauses
print(f'n={n} target={target} clauses={len(clauses)} vars~{enc.nv}',flush=True)
t0=time.time()
with Cadical195(bootstrap_with=clauses) as s:
    sat=s.solve()
    print(f'SAT={sat} time={time.time()-t0:.1f}',flush=True)
    if sat:
        model=set(s.get_model())
        fam=[v-1 for v in range(1,N+1) if v in model]
        print('family size',len(fam),fam); open(f'family_{n}_{target}.json','w').write(__import__('json').dumps(fam))
