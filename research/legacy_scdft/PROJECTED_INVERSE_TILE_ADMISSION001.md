# Two saved-column interval material arithmetic pilot001

Question: do the qualified block formulas retain useful arithmetic widths on
actual complete LEFT columns0/63 with basis formation, normalization, trueD and
Gram uncertainties? Six independent exact original-kernel projection controls
and two square controls passed before this admission. No RIGHT/full-input
coverage or fitted inverse follows. Diagnostic K has only57/115 diagonal .25,
K[57,115]=-.125 and K[115,57]=.0625; all other entries zero. This fixed dyadic
probe exercises late directions and nonsymmetry without fitting material data.
The independent readback must rederive the sparse polynomial using exact
rational interval expressions, and check frozen K and unchanged inputs.

One fresh root raw/projected-inverse-tile-001;60s whole guard,120continuous
normal-pressure seconds/20min quiet ceiling;3GiB group/workspace,1.5GiB reserve,
256MiB file/16MiB console, single-thread environment and scoped caffeinate.
Forecast<2s/<96MiB arithmetic excluding guard quiet/hash/readback overhead.
All350 prior receipts must be rehashed and their totals reconciled before
staging. Reserve60s within42000s cap, currently293.2979080853984s remaining.
No cap increase/full pass/build/candidate adoption. Publish/download-verify
root-identical run manifest and this exact recipe BEFORE launch. Charge entire
terminal receipt including failures/cleanup and publish/download-verify BEFORE
numerical acceptance. Preserve any failure; do not restart on observation timeout.

Helper source379bd7a/CI46468986770 passed1135tests including116directions and
all5newtests; qualified unchanged native executable/source identities retained
in interval_transport_defect_pilot001_validation.json. The runner below is a
one-off composition of that qualified API, with no scientific-input modification.
Material entries/raw result stay local; public provenance/width/cost only.
Brave/Docker/OrbStack/unrelated processes untouched. Scientificgoal incomplete.

```python
import json,sys,time,resource
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from projected_inverse_columns_v1 import bounds
start=time.perf_counter();root=Path.cwd();m=json.loads((root/'run-manifest.json').read_text());t=json.loads(Path(m['tile']['path']).read_text())
k=[[0.]*116 for _ in range(116)]
k[57][57]=k[115][115]=.25;k[57][115]=-.125;k[115][57]=.0625
r=bounds(m['executable']['path'],t['raw_square'],t['v'],t['z'],t['gram'],k,t['derivative'],timeout_s=5)
r.update(columns=t['columns'],K=k,diagnostic_K_only=True,material_inverse_selected=False,helper_wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
(root/'raw-column-bounds.json').write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
print('Diagnostic column arithmetic finished; no material inverse/root accepted')
```
