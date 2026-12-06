# Exact reuse and end-to-end cost gate

Part A of the [whole-inquiry plan](../INQUIRY_PLAN.md), not a superconducting stability result.

The traced path is `nb_scattering` / `cell_stack.Background` → `born_cell.evaluate` → `frequency` → `_bare`. A Born Newton trial already computes the complete angular mean and tangent needed by the next iteration. The previous loop discarded that result and computed it again after acceptance. Independent finite-wave calls also repeated the same wave-independent Born equilibrium. In simple terms, the solver repeatedly paid for calculations it had just finished.

The fix retains only an accepted trial's values, and supplies `frequency_waves` / `evaluate_waves` to share one equilibrium across requested waves. Every wave still computes its own characteristic tangent and implicit impurity vertex. There is no persistent cache, changed tolerance, frozen vertex, or altered physical model. Direct local reuse was chosen because it removes measured duplication without stale-profile cache policy or a new solver architecture. Existing single-wave defaults remain unchanged.

## Verified representative comparison

Same saved 64-cell scattered background, 24×48 angles, frequency indices 0,24,48 from the existing rule, and waves 0,.125,.5,1:

| Measurement | Original | Shared equilibrium and accepted-trial reuse |
|---|---:|---:|
| Guard wall time |207.278 s|58.041 s|
| Peak individual process RSS |129.33 MiB|115.13 MiB|
| Maximum difference across all compared response arrays |—|0|

This is a **3.57× representative speedup**, not a full-rule or whole-study forecast. The comparison includes mean, self-energy, response, phase, both current tangents and equilibrium current. Peak sampled process-group RSS was132.23/118.00 MiB respectively. One failed launch resolved a virtual-environment symlink to the system interpreter; it exited immediately, is retained in the allocation ledger and was corrected by invoking the absolute virtual-environment path. No numerical failure was hidden.

Records: [original](inquiry_reuse_baseline.json), [optimized](inquiry_reuse_after.json), their guard receipts, and [allocation](inquiry_allocation.json). All three optimized frequency comparisons were exactly equal to the frozen original arrays on this machine. This does not establish discretization accuracy.

## Replay

Use one BLAS thread and the repository environment. The original implementation is `research/srf/born_cell.py` at commit `d3253d378f4324461b36b590e3912dd3e0a1b7e1`. Materialize it as `/tmp/srf-inquiry/born_cell_before_reuse.py`; create that directory first. Execute `protocol_python` from the original record with `PROTOCOL` bound to the same string. It produces `/tmp/srf-inquiry/reuse_baseline_arrays.npz`. Then execute the optimized record's `protocol_python` in the same way. The arrays are reproducible derived outputs (about9.7MiB); their digest is recorded rather than adding a binary copy to Git. Wall times depend on host load. The executable protocols use the repository root as their working directory; `/tmp` paths are temporary locations, not external inputs. Guard execution and its resource limits are recorded separately.

## Verification scope

The focused 23-test run covered `research.test_srf_born_waves`, `research.test_srf_born_cell` and `research.test_srf_born_batching`: all passed. Controls include independent RK4/Fourier limits, conserving response, accepted/rejected Newton trials, failure propagation and changed-profile isolation. The required final repository CI/native fixtures/moment replay gate remains to be recorded at the final commit.

The next gate is a full-frequency-rule replay, including the existing kxi0=.125 result and a broader seven-wave search at the same qualified background. That will price the scientific search. Neither a speedup nor positive sampled modes establishes the first-loss field.
