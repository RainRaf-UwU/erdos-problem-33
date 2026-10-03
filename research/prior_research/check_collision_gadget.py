import collections
import json
import math
from pathlib import Path

import numpy as np

out = Path('outputs/collision_checks')
out.mkdir(exist_ok=True)
results = []
for j in (2, 3):
    d = 2 ** (2 * j)
    N = d ** 4
    K = math.floor(d*d / j**0.25)
    a0 = N // 4
    G = [a0 + d*t for t in range(K)]
    counts = np.zeros(N+1, dtype=np.uint16)
    squares = np.arange(math.isqrt(N)+1, dtype=np.int64) ** 2
    for a in G:
        ss = squares[:math.isqrt(N-a)+1]
        counts[a+ss] += 1
    positive = counts.copy()
    positive[G] -= 1
    # At these small scales the exact paper restriction has 0 < N/(2K0) < 1.
    # Thus restricted multiplicities are positive-square multiplicities.
    J = positive[N//2:3*N//4+1].astype(np.int64)
    unrestricted_J = counts[N//2:3*N//4+1]
    assert np.array_equal(J, unrestricted_J)
    assert int(counts.sum()) == sum(math.isqrt(N-a)+1 for a in G)
    tails = {}
    for M in (2,4,8,16,32):
        tails[str(M)] = int(np.sum(J[J>M]*(J[J>M]-1)//2))
    pairs = int(np.sum(J*(J-1)//2))
    prefix_runs = [[1,a0-1,0]] + [
        [a,G[t+1]-1 if t+1<K else N,t+1] for t,a in enumerate(G)
    ]
    for left,right,c in prefix_runs:
        assert sum(a<=left for a in G)==c
        assert sum(a<=right for a in G)==c
    record = {
        'j':j,'d':d,'N':N,'K':K,'set':G,
        'solver_status':'explicit arithmetic gadget; no optimization',
        'covers_1_to_N':False,
        'within_j_at_least_64_theorem_range':False,
        'prefix_count_runs_inclusive':prefix_runs,
        'all_multiplicity_histogram':{
            str(k):int(v) for k,v in enumerate(np.bincount(counts[1:])) if v
        },
        'restricted_J_histogram':dict(sorted(collections.Counter(map(int,J)).items())),
        'total_representations':int(counts.sum()),
        'J_pair_collisions':pairs,'J_pair_collisions_over_N':pairs/N,
        'J_tail_pair_collisions':tails,
        'J_growing_cutoff':N**(1/16),
        'J_growing_tail':int(np.sum(J[J>N**(1/16)]*(J[J>N**(1/16)]-1)//2)),
        'maximum_J_restricted_multiplicity':int(J.max()),
        'maximum_J_bound':2*N**(1/8)/j**0.25+4,
    }
    assert int(J.max()) <= record['maximum_J_bound']
    np.savez_compressed(out/f'gadget_j{j}_multiplicities.npz',zero_square=counts,positive_square=positive)
    (out/f'gadget_j{j}.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
    results.append({k:record[k] for k in ['j','N','K','total_representations','J_pair_collisions_over_N','J_tail_pair_collisions','maximum_J_restricted_multiplicity']})
(out/'gadget_summary.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(json.dumps(results,indent=2))
