import json, math, random
from pathlib import Path

root = Path(__file__).resolve().parents[1]
rng = random.Random(3301)
min_row_margin = float('inf')
min_column_margin = float('inf')
row_cases = column_cases = 0
for _ in range(12000):
    n = rng.randrange(1, 100000)
    q = rng.choice([1, 2, 3, 5, 7, 9, 15, 21, 35, 105, 1009])
    H = rng.choice([0.01, 1, math.sqrt(n), q * math.sqrt(n), n])
    r = rng.randrange(q)
    w = sum((n-m+H)**(-0.5) for m in range(1,n+1) if m % q == r)
    lower = 2/q*(math.sqrt(n+H)-math.sqrt(H))-H**(-0.5)
    min_row_margin = min(min_row_margin, w-lower)
    assert w >= lower-1e-9
    row_cases += 1
    a = rng.randrange(1,n+1)
    d = n-a
    u = (r-a) % q
    roots = sum(v*v % q == u for v in range(q))
    c = sum((d+H-k*k)**(-0.5) for k in range(math.isqrt(d)+1) if k*k % q == u)
    upper = roots*(math.pi/(2*q)+H**(-0.5))
    min_column_margin = min(min_column_margin, upper-c)
    assert c <= upper+1e-9
    column_cases += 1

records = []
for rec in json.loads((root/'outputs/interval_covers.json').read_text()):
    n = rec['n']
    aset = rec['set']
    representations = [0]*(n+1)
    for a in aset:
        for k in range(math.isqrt(n-a)+1):
            representations[a+k*k] += 1
    assert all(representations[1:])
    prefix = []
    c=0
    ass = set(aset)
    for m in range(1,n+1):
        c += m in ass
        prefix.append(c)
    for q in [1,3,5,7,9,15,21,35,105]:
        H=q*math.sqrt(n)
        delta=(1+2/math.pi)*math.sqrt(q)*n**(-.25)+math.sqrt(q)/2*n**(-.75)
        lower=((math.sqrt(n+H)-math.sqrt(H))/math.sqrt(n)-q/(2*math.sqrt(n*H)))/(1+2*q/(math.pi*math.sqrt(H)))
        counts = [sum(a%q == b for a in aset) for b in range(q)]
        y=[math.pi/(4*math.sqrt(n))*c for c in counts]
        roots=[sum(v*v %q == b for v in range(q)) for b in range(q)]
        convolution=[sum(roots[(r-b)%q]*y[b] for b in range(q)) for r in range(q)]
        assert min(convolution) >= lower-1e-9
        assert min(convolution) >= 1-delta-1e-9
        if q in [3,5,7]:
            s=sum(y)
            assert min(y) >= 1/q-(q-1)/q*(s-1)-delta-1e-9
            assert max(y) <= 1/q+(q+1)/q*(s-1)+delta+1e-9
        histogram = {str(k):representations[1:].count(k) for k in sorted(set(representations[1:]))}
        tails = {str(k):sum(math.comb(d,2) for d in representations[1:] if d>k)
                 for k in [2,3,4,8,16,32]}
        records.append({'N':n,'q':q,'set':aset,'all_prefix_counts':prefix,
            'all_representation_multiplicities':representations[1:],
            'multiplicity_histogram':histogram,'collision_tail_contribution':tails,
            'E':sum(d-1 for d in representations[1:]),
            'root_kernel':roots,'residue_counts':counts,'R_y':convolution,
            'L_exact':lower,'delta':delta,'cover_solver_status':rec['status']})
out={'row_cases':row_cases,'column_cases':column_cases,
     'min_row_margin':min_row_margin,'min_column_margin':min_column_margin,
     'finite_cover_cases':records,
     'interpretation':'Endpoint and inequality checks only; no new optimization or asymptotic claim.'}
(root/'outputs/collision_checks').mkdir(exist_ok=True)
(root/'outputs/collision_checks/finite_mod_stability_checks.json').write_text(json.dumps(out,indent=2))
print(json.dumps({k:v for k,v in out.items() if k!='finite_cover_cases'}))
print('finite_cover_cases',len(records))
