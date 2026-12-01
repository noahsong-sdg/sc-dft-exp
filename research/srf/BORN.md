# Milestone 3 — Born coating on clean Nb

Milestone 2 remains frozen at `78d90bd`, acceptance open. No new continuation/classification framework or archival. [Draft PR #4](https://github.com/noahsong-sdg/sc-dft-exp/pull/4).

**Root-cause repair; historical dirty map withdrawn.** The old kernel averaged nodal Born self-energies into constant cells, then imposed closure at vertices. This amplified artificial depth coupling with impurity strength: in plain terms, impurities made the grid resist variations that the material permits. At Gamma=320, the old depth tangent was 2.89585 versus Usadel 0.86100; parallel controls missed it. The old bulk candidate has corrected gap residual 0.12628 versus its original 1.68e-9. All historical Born sweep candidates are withdrawn, with immutable receipts preserved.

The fix uses pointwise collisions and second-order streaming of the correction to the exact clean trajectory, including its defect derivative. It preserves the clean map/limit and six-channel implicit tangent without substituting Usadel or weakening tolerances. Zero scattering dispatches to the unchanged clean kernel; substrate transport stays clean. Gamma=hbar/(2tau_imp Delta0)=pi xi0/(2ell); Maxwell normalization B²=−(2pi/sqrt(6)) integral j dq agrees with the independent reference. [Source-pinned diagnosis](born_spatial_diagnosis.json).

**Why field-only refinement failed.** At Qs=4.6, increasing/concentrating the grid from 16 cells/grading 4 to 32/grading 8 changes B from 0.86904 to 0.86692 Bc, just 0.24%, but flips both sampled real modes negative. Field convergence concealed a false stability decision.

**New bulk controls.** Gamma=52.36, T/Tc=.10278, kappa=27.76, grading 8, 6×12 angles, 16 frequencies, same domain and equations. Fields use the coating's own Bc(0).

| Cells | Qs | B/Bc | kxi0 | Smallest real eigenvalue |
|---|---:|---:|---|---|
| 32 | 4.2 | 0.8065764 | .8 / 1.6 | +.0006214 / +.0012815 |
| 32 | 4.4 | 0.8374390 | .8 / 1.6 | −.0020219 / −.0013544 |
| 48 | 4.2 | 0.8044009 | .4 / .8 | +.0004805 / +.0005623 |
| 48 | 4.25 | 0.8121958 | .2 / .4 / .8 | +.0001275 / −.0001414 / −.0000565 |

[32-cell bracket](born_bulk_bracket.json); [48-cell lower control](born_bulk_depth48.json); [48-cell upper control](born_bulk_upper48.json). At Qs=4.2 the field changes 0.27% and the shared k=.8 eigenvalue changes 9.5%, preserving its sign. The 48-cell pencil contains complex modes (44 at this lower endpoint); real-mode signs and tiny eigenpair backward errors do not establish a positive energy Hessian or global physical stability.

The independent local dirty/high-kappa reference is 0.797660 Bc at the matched 16-frequency cutoff, or 0.794223 with 512 frequencies. The 48-cell lower field is 0.85% above the matched reference. Finite Gamma/kappa, sampled k, depth, angular and Matsubara effects prevent interpreting agreement as an accuracy bound. No physical discovery, Nb3Sn prediction or validated Bsh map is claimed.

**Verification and reproduction.** [Final-source CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46717297044), source `583a3b0`: `python3 -m unittest discover -s research -p 'test_*.py' -v` passed 1,234 tests in 299.462 s (10 skipped), native fixtures and committed moment replay. The stale-seed/receipt regression passed separately (4.595 s); byte-compilation and source/seed hash checks passed. Kernel tests cover depth refinement and reconverged strong-scattering tangents.

Run single-thread BLAS with `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/born_bulk_spatial.py`; supply `--cells`, `--grading`, `--qs`, `--waves`, `--seed` and a fresh `--output`. Existing commands and receipts remain protected. Use these argument sets with the command above and fresh output paths:

```text
--cells 32 --grading 8 --qs 4.2 4.4 --seed research/srf/born_bulk_spatial_refined.json --output /tmp/srf-new-32.json
--cells 48 --grading 8 --qs 4.2 --waves .4 .8 --seed research/srf/born_bulk_seed48.json --output /tmp/srf-new-48-lower.json
--cells 48 --grading 8 --qs 4.25 --waves .2 .4 .8 --seed research/srf/born_bulk_depth48.json --output /tmp/srf-new-48-upper.json
```

The [seed](born_bulk_seed48.json) records interpolation of the 32-cell lower state as a reconverged Newton guess. System Python initially lacked NumPy; preparation was rerun in the project environment, with no scientific result lost.

**Decision: continue targeted qualification, not the multilayer map yet.** The 48-cell shared real-mode crossing is bracketed at Qs=4.2–4.25, B=0.80440–0.81220 Bc; this interval is not a global Bsh bound. At the upper endpoint, k=.4 is the lowest of the three samples, flanked by higher sampled values. The old 1.068 Bc candidate is withdrawn. Next decisive test: frequency sensitivity of the near-zero response at fixed concentrated grid, then a second near-zero depth control; angular/global-k and physical energy qualification remain open. The 32-cell pair cost 288.90 s, the 48-cell lower 369.14 s, and upper 448.14 s: 18m26s total/~315 MiB maximum RSS including compilation, zero swaps. Refinement is materially slower than the coarse pilot. No full-map time/accuracy estimate is justified yet.

References: [Kubo 2022 Born conventions](https://doi.org/10.1103/PhysRevApplied.17.014018); [Kubo 2021 dirty/Usadel field reference](https://doi.org/10.1088/1361-6668/abdedd). Static Nam-limit stiffness is checked; full AC Nam conductivity is not implemented.
