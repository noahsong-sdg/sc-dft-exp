# Higher cutoff and distant-boundary controls — checkpoint 010

**Decision: continue toward independent low-temperature reference qualification.** The selected-point separation survives another frequency doubling and a separate boundary-distance control. The observed numerical effects remain much smaller than the roughly 12% separation, but they are not proven error bounds. The validated scientific goal remains unfinished.

## Verified results at fixed surface momentum

All fields below use Bc,Nb(0). Both comparisons use 24×24 angular quadrature. Stack Qs=7.5375 in Nb units; bulk-coating Qs=0.748125 in coating units. Bulk fields are multiplied by 2.7. These are comparisons between selected self-consistent states, not fully minimized critical fields.

| Frequency terms / domain | Stack field | Bulk-coating field | Selected-point separation |
|---|---:|---:|---:|
| 64 / original | 2.824263545 | 2.530476054 | 11.61% |
| 128 / original | 2.824920724 | 2.531194427 | 11.60% |
| 64 / extended | 2.824263498 | 2.530475604 | 11.61% |

For 64→128 frequency terms, the stack field changes **+0.0233%** and its coating-mode signs at k xi_Nb=2.5 and2.75 remain positive. The bulk field changes **+0.0284%** and its k xi_coat=0.25 mode remains negative. Both nonlinear solves reach residual below6e-12. The new higher-cutoff comparison therefore retains the selected positive-coating/negative-bulk mode contrast. Substrate signs, coupled k=0 and wider-wave coverage at128 were not computed; the corresponding64-frequency results remain checkpoint009 evidence, not newly measured128-frequency results. No128-frequency upper crossing endpoint was sought.

For the domain control at64 frequencies, the substrate boundary moves from8 to12 xi_Nb, and the bulk-coating boundary from8 kappa_coat to12 kappa_coat (222.069305→333.103958 xi_coat). The coating thickness and its grid are unchanged. **Every original node is retained exactly**; four tail nodes are appended. The substrate tail nodes are9,10,11,12; bulk nodes are appended in steps of kappa_coat. Tail gap seeds are bulk values and tail momentum seeds zero, followed by a new self-consistent solve. Original far-boundary nodes become interior unknowns. This isolates boundary distance from near-surface/interface spacing rather than rescaling the entire mesh.

The stack field changes about **−0.00000165%**, with coating k=2.5/2.75 signs still positive. The bulk field changes about **−0.0000178%**, with k=0.25 still negative. The changed bulk-grid operator has a separately evaluated positive zero-field sign. Domain-control residuals are about1.1e-9. These tiny observed field differences may include nonlinear stopping/discretization effects; they are not certified boundary-error bounds. The added tail cells are not independently refined. Extended-domain substrate/coupled mode signs were not computed, so this is a targeted coating-mode domain control rather than a full requalification of every mode.

The 32→64 frequency change previously shifted a critical mode sign despite a small field shift. The present64→128 selected-state signs persist and field increments shrink, which is useful evidence. It does not justify assuming a converged asymptotic extrapolation or quoting1% accuracy. The retained64-frequency crossing bracket remains a sampled result on that cutoff and grid.

## Execution path and why these tests

The known consequential sensitivity was Matsubara cutoff, so that was tested first while depth, angles, geometry and physical conventions were held fixed. Retained64-frequency states initialize128-frequency nonlinear gap/Maxwell solves; only the candidate coating modes and crossed bulk mode are then evaluated. Re-solving the same64-frequency profiles or tightening another root would not test this dependency.

The separate domain runner uses the existing arbitrary-node transport and collocation derivatives. It appends a distant tail, recomputes derivative matrices on that owned mesh, updates the length passed to transport and constructs a state with the matching new gap/potential dimensions. Old-node preservation and mesh size/endpoint invariants are checked before solving. In simple terms, the near-surface calculation stays at the same resolution while the artificial far wall is moved away. A uniform mesh rescale would confound those changes. No kernel fix, scientific default change or new solver infrastructure was introduced.

Source/input SHA-256 identities match all published receipts. Each converged profile is persisted before mode work and every completed mode is saved. Both stages completed without timeout or failure. Earlier timeout receipts remain untouched.

## Meaning and next decisive gate

The laptop can perform these representative coupled calculations with modest memory, and the selected-state contrast has survived the tested angular, depth, local/wider-wave, frequency and domain controls. That supports continuing the ideal-model investigation. It does **not** establish a physical Nb3Sn enhancement, actual cavity performance or the fully validated magnetic-stability result.

The most valuable next task is an **independent low-temperature single-material reference under explicitly matched field, current, temperature and kappa conventions**, before spending more time tightening roots. Near-Tc GL agreement is existing component evidence; it does not independently validate the low-temperature comparison. Use that reference to decide whether remaining isolated depth/cutoff controls and global mode minimization are worth completing. A convention mismatch or failed reference could invalidate the entire comparison, whereas another small bracket refinement would not address it.

Still open: a fully minimized pair of bulk/stack thresholds, an independently qualified bare-Nb comparison, additional identical-state depth/angular checks at the highest cutoff, mode coverage outside the documented2D sector, and physical-model uncertainty. Finite wave samples and determinant parity can miss instabilities. Clean isotropic weak coupling and ideal specular/insulating interfaces omit strong coupling, scattering and defects. No rigorous error bound or material-level discovery is claimed. A full-goal time estimate is still unsupported; these measured control costs only establish representative Mac feasibility.

Science **542.183 s**; charged increment **563 s** including20s development/check allowance. Existing phase now **965/1,200 s**, **235 s remain**; the older five-second remainder is separate and was not added. Cumulative native charge **45444.9638246228 s**. Peak stage RSS **185.38 MiB**, zero swaps. One scientific job at a time; Brave, Docker and unrelated workloads untouched. No scientific process remains running. Native compilation/setup is included; no installation or large download. Stage timers and ledger: costs_010.json.

## Reproduce and verify

With existing gfortran and Python/NumPy, from the repository root of a disposable checkout after moving aside the corresponding committed outputs:

```sh
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/cutoff_control_010.py
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 research/srf/domain_control_010.py
```

Both runners are independently executable from the retained64-frequency inputs. Output overwrite is refused. The domain receipt contains the extended nodes; source hashes and saved states permit an exact audit of the geometry and seed construction.

Focused checks: `python -m unittest research.test_srf_matched_grid research.test_srf_stability -v` passed (12 tests in7.323s, including sixteen stale-receipt subcases and native compiler/runtime-checked fixtures). Byte-compilation of both runners and `git diff --check` passed. The actual domain run also passed original-node preservation and endpoint/size checks. Full required regression/compiler/replay gate [passed in CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46538288072) at `c5cfb1b`: 1,194 tests in 303.955 s, required compiler checks and moment replay; no separate typecheck target is configured. Passing checks are not physical-accuracy evidence.

Reference pointer rechecked 30 November: [Kubo v3](https://arxiv.org/html/2606.10420v3) uses Bc(T) in Figure 2, Bc0 for its dimensionless field equations, and approximates the two in the Nb headline estimate. Any precise next comparison must state its denominator explicitly; no new reference agreement is claimed here.
