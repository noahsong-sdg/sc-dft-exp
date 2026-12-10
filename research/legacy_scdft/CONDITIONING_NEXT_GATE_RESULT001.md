# Next conditioning gate from existing nonlinear bounds

The already accepted fixed-inverse nonlinear bound is not the present obstacle.
Combining K<=6576.877437640801 with the earlier radius2.89675178658963e-8Ry and
STORED corrected-residual norm upper1.1907421022376036e-9Ry gives a sufficient
planning ceiling q0<=0.958798627728632. This is conditional on using that stored
norm as eta, ignoring its missing evaluation-error enclosure. It is not an
accepted root radius or a bound for a different inverse.

The exact rational self-map threshold is1-eta/r-K*r/2; strict contraction needs
q0<1-K*r. The self-map threshold is smaller. Nonlinearity consumes only
0.00009525790733833511 of the q allowance here. At q0=.95, remaining additional
eta margin is2.54874405924520e-10Ry; at.96 the margin is negative. Thus merely
obtaining q0<1 is insufficient at this radius. These examples allocate neither
the complete1% response budget nor kernel/grid/physical uncertainty.

The current fixed inverse is rigorously excluded from its one-step Euclidean
criterion: accepted projected row18 proves its actual norm>1.9. Its complete
stored-kernel K does not transfer to a new116-direction inverse. The recent
full Gram and paired bitwise projection pilot qualify inputs and arithmetic,
not the new inverse or its nonlinear transport. Another full projection run
would therefore be premature without the explicit small-system inverse,
formation-error closure and route from its outputs to both q0 and K. Do not
repeat the nonlinear calculation or the excluded fixed-inverse norm sweep.

Next work must trace that proposed replacement mathematically against saved
full Gram/native projection conventions before pricing native work. A full
basis alone need not remove the prior96-direction Frobenius obstruction;
ordinary point eigenvalues or small residuals cannot substitute for a controlled
full-space inverse. Alternative norms or multi-step methods remain possible,
but need their own complete remainder and nonlinear error argument.

This endpoint replay checked public records and their identical state binding,
not all microscopic parents again. Exact Fraction inequalities and before/after
file identities passed. Public prospective recipe downloaded byte for byte at
d62cba20be55f0da56b50ed9275f5ce1f3e65c58 before execution. Whole0.10s,
53035008B RSS (50.58MiB), zero swaps; internal0.029230667s. This exceeds the
<40MiB planning estimate, primarily while loading existing complete-proof JSON;
it remains small and adds no persistent process. This is extra unguarded work.
No production source changed; existing qualified exact arithmetic helpers are
reused. Recipe compile and final diff check pass; no redundant full source suite.

Ledger350/new41706.7020919146/42000s remains unchanged;293.2979080853984s left.
No new native job/build/cap increase is admitted. Conditioning, current and
functional qualification,4K, derivative/electronic/energy grids, matched
reference,1% accuracy and public cold start are still open. Goal incomplete.

## Independent high-precision endpoint replay

This independent Decimal computation checks the public endpoint arithmetic,
not the raw scientific source premises. Execute after this recipe is public.

```python
import json,resource,time
from decimal import Decimal as D,localcontext
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');began=time.perf_counter()
x=json.loads((R/'conditioning_next_gate001_result.json').read_text());t=json.loads((R/'conditioning_target001_result.json').read_text());p=json.loads((R/'joint_proof_stream001_result.json').read_text())
with localcontext() as ctx:
 ctx.prec=100
 r=D.from_float(t['target_gap_radius_Ry']);eta=D.from_float(t['stored_vector_norm2_interval'][1]);K=D.from_float(p['measured']['stored_kernel_nonlinear_upper'])
 ceiling=min(1-eta/r-K*r/2,1-K*r)
 assert D.from_float(x['sufficient_q0_ceiling_lower'])<=ceiling
 rational=D(x['ceiling_exact']['numerator'])/D(x['ceiling_exact']['denominator']);assert abs(rational-ceiling)<D('1e-95')
 for row,q in zip(x['scenarios'],map(D,('0.9','0.95','0.96'))):
  margin=r-q*r-K*r*r/2-eta;contraction=1-q-K*r
  assert D.from_float(row['additional_eta_margin_Ry'][0])<=margin<=D.from_float(row['additional_eta_margin_Ry'][1])
  assert D.from_float(row['strict_contraction_margin'][0])<=contraction<=D.from_float(row['strict_contraction_margin'][1])
  assert row['planning_selfmap_pass']==(margin>=0) and row['planning_contraction_pass']==(contraction>0)
result=dict(independent_100_digit_decimal_endpoint_replay=True,revalidates_raw_microscopic_parents=False,actual_eta_certified=False,conditioned_equilibrium_verified=False,wall_s=time.perf_counter()-began,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True)
out=R/'conditioning_next_gate001_validation.json';assert not out.exists();out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
```

Independent100-digit Decimal replay PASS after exact public recipe byte verification
at ae31c143c9b371fe8cd37f9ee9d698880185881c. All three self-map and contraction
margin intervals contain its independently computed values; exact rational
ceiling agrees within1e-95. Whole0.02s/17481728B/zero swaps, additional unguarded
work. This checks endpoint arithmetic, not microscopic premises or a root.
