# Bounded exact phonon-weight cache001

Implemented as a separate serial helper; **not integrated into the scientific
solver and no speedup accepted**. Frozen accepted native sources remain intact.

The repeated scalar evaluations identified in
[reuse audit001](PHONON_WEIGHT_REUSE_AUDIT001.md) are the execution-path cause.
`phonon_weight_cache.f90:weight_pair` stores both native outputs under the exact
three64-bit input patterns. A beta bit-pattern or native kernel/zero_kelvin
change clears validity. A direct-mapped collision recomputes both native values
and replaces the entry. It changes neither kernel formulas nor the caller's
multiplication/summation order. The helper deliberately requires the actual
finite nonnegative-energy, positive-frequency domain; it is serial only.

There are65,536 entries. Array payload is2,883,584bytes (2.75MiB), plus small
allocation descriptors/context/counters. This is an allocation calculation,
not measured process RSS. Allocatable tables avoid a large automatic stack
array. No unbounded dictionary, approximate bins, checkpoint format changes or
new dependency is introduced. This is the smallest experiment that can test
whether exact repeated work is worth removing. Collision rate and lookup cost
may erase the benefit; a larger table is not pre-authorized by this result.

## Verification

Final repository gate:449tests in75.630s PASS;427top-level Python files
compiled; `python3 research/moment_refinement.py` and `git diff --check` PASS.
Native fixtures are part of the full suite. No separate configured typecheck.

`test_phonon_weight_cache.py`:2tests PASS, compiled with gfortran `-O2
-ffp-contract=off -fcheck=all`. Counted mock functions verify actual warm hits,
changed beta/kernel/zero_kelvin invalidation, clear/reset, replacement over
140,000 distinct keys in both traversal orders, domain rejection and the
3MiB array ceiling. These are mechanism checks, not native-physics tests.

Separately `phonon_weight_native_check.f90` linked directly to unmodified SCTK
`sctk_kernel_weight.f90`, SHA256
`be65635480e03d9e62c4ebffa7b943e040e5e64476ae3e3e4456e33fe58897be`.
It checked21,600 cold/warm output pairs bitwise, including finite-output checks,
three beta values, both kernel modes, both zero_kelvin settings, zero energies
and values around scaled0.001 and40 branches. Result:

```
NATIVE_CACHE_BITWISE_PASS 21600 10800 10800 2883584
```

The tiny support file supplies only kinds/constants/native-global declarations;
the two evaluated functions come from the pinned native source, not mocks.
To reproduce, set repository/source paths and compile in a fresh temporary
working directory (module files are written in the working directory):

```sh
gfortran -O2 -ffp-contract=off -fcheck=all \
  "$repo/research/phonon_weight_test_support.f90" \
  "$native_kernel_source" \
  "$repo/research/phonon_weight_cache.f90" \
  "$repo/research/phonon_weight_native_check.f90" -o cache-check.x
./cache-check.x
```

These short compilation/fixture checks are outside the guarded scientific
runtime ledger. No full study or material row replay ran in this step.
Next: fresh selected-row baseline/cache build and a preregistered guarded
material comparison with bitwise Z/image/map, hit/miss counts, elapsed runtime
and peak RSS. Only that result can support material integration or a forecast
for the2K/4K Z calculations. Physical-response, conditioning and1% gates remain
open.
