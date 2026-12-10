# Fresh2K Ritz computation accepted; seed route rejected

The [prospective manifest](temperature_mode001_manifest.json) was published at
8b4655d before launch. [Terminal result](temperature_mode001_result.json)
accepts the computation and serialization, **not a usable conventional seed**.
The independent post-guard readback and2194closurepins PASS. No selected mode
was emitted (selected_index=0); gap_seed_qualified=false. No gap solve launched.

## Evidence and interpretation

All51Q columns equal the admitted trial bytes; every saved2K image equals
exactly-once normalization of the complete ordered2K sums by -(1+Z)^-1.
The fresh native nonsymmetric Ritz calculation completed. Its full spectrum
has41real modes and10complex entries. No real positive mode passes the native
conventional-channel test. Independent full-image residual recombination is
implemented/tested for a selected mode, but there is NONE here; do not claim
independent residual recomputation for every Ritz mode.

Two native spectrum diagnostics explain why selecting by eigenvalue alone is
unacceptable. The largest real Ritz eigenvalue is3.05655512763022, with reported
relative residual0.0168161655172232 and opposite-sign Fermi averages. Another
positive mode has eigenvalue1.5364230948718058, same-sign Fermi averages, but
reported residual0.07263681996308156 and channel=-1 (ambiguous). Both fail the
owning seed criteria. These are projected diagnostics, not converged physical
eigenvalues, Tc estimates or proof that a2K conventional solution is absent.

Verified consequence: the old8.05K Q-only trial geometry, even with freshly
qualified2K images and Z, does not supply the required seed at rank51. Changing
beta/context labels or importing an old eigenmode certificate would be invalid.
Keep lambda>1, residual<=1e-9 and definite conventional Fermi support unchanged.
Do not relabel computation acceptance as seed adequacy.

## Costs and source qualification

Guard83.39377904171124s, individual process peak1212940288B, sampled group
1240219648B (~1.155GiB),2s sampling; hard180s/3GiB, quiet120, no retry.
Native setup plus Ritz61.51795066706836s. Post-guard independent recheck
2.0611392501741648s/process peak40075264B is separate from the guarded total.
New guarded campaign total28813.11802012505s of30000;remaining1186.88197987495s.
Historical11357.646588s remains separate. No end-to-end response cost or matched
memory speedup follows. All owners/watchers terminal.

Source701a9e5, [CI46230202010](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46230202010)
PASS;493offline tests154.473s,455Pythoncompile/moment/staged diffPASS;
fresh14object source build5.500632666sPASS. No separate configured typecheck.
Source/input/runtime files are now frozen. The result publication changes only
records; it does not require repeating the unchanged source suite.

## Next scientific decision

Stop this seed route at the registered boundary. Do not automatically enrich
51directions, loosen tolerances or allocate another kernel sweep. The unchanged
reduced nonlinear driver correctly requires an accepted same-context seed and
cannot consume this result.

A distinct candidate-generation route worth tracing next is nonlinear
temperature continuation from the saved8.05K stationary gap, with the current2K
occupation and freshly computed operator. The old gap could be an initial
iterate only; it would not transfer a certificate or establish2K stationarity.
Such a route requires a separate explicit protocol, source/stale-state tests,
nonzero-branch checks, resource decision, and eventual complete native residual
and conditioning. No new runtime is admitted by this suggestion. Compare its
cost/information gain with fresh basis enrichment before choosing. Physical
current, grids,4K,1% uncertainty, comparison and public cold-start gates remain
open; the full campaign goal is incomplete.
