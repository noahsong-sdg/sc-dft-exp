# Milestone 3 — Born coating on clean Nb

Milestone 2 is frozen at `78d90bd`, acceptance open; no parked files were archived. [Draft PR #4](https://github.com/noahsong-sdg/sc-dft-exp/pull/4).

**Method.** In Delta0 units, Gamma=hbar/(2tau_imp Delta0)=pi xi0/(2ell). `response_born` solves the spatial equations Sigma_omega=Gamma〈g〉, Sigma_D=Gamma〈f〉 for each positive Matsubara frequency. The exact cell-integrated variational maps retain normal, anomalous and conjugate-anomalous channels in both Fourier harmonics. `(I−Gamma K)deltaSigma=Gamma P` closes the implicit tangent, including impurity feedback in current. Rate zero dispatches to the unchanged clean kernel; separate film transport preserves the clean nonlocal substrate. No Dynes parameter or fitted dirty penetration depth is substituted.

**Convergence repair.** Cold zero-current guesses stalled at low frequency on a saved positive-gap profile; the background Jacobian agrees with finite differences to 1.65e-7. In simple terms, initialization put Newton in a poor basin. Descending frequencies now reuse the neighboring converged self-energy with analytic BCS frequency scaling. This preserves equations, residual tolerance and tangent. A positivity-only guard did not fix it; unscaled reuse regressed strong-scattering tests. The focused initialization change repairs the saved profile without weakening acceptance or changing transport models.

**Verification.** 26 focused tests pass in 26.268 s; two retry/threshold checks pass in 3.277 s. These cover bitwise zero-rate dispatch, all-output clean limits, Anderson invariance, reconverged implicit tangents and the dirty-film/clean-substrate Jacobian. At Gamma = 20/80/320, current/Usadel ratios are 0.91576/0.97554/0.99358; zero-current finite-wave gap-tangent errors decrease 1.31%/0.393%/0.104%. Static stiffness matches the infinite Matsubara/Nam-limit expression to the tested cutoff tolerance; this is not full AC Nam conductivity. [Final-source CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46706014875):1,231 tests in 234.602 s, 10 skipped, GNU Fortran 13.3, moment replay passed.

**Exploratory sweep.** 1.85 K (T/Tc,Nb=.2), ideal zero-thickness insulator; 6×12 angles, 16 frequencies, 8 film/16 substrate cells. Fields below are sampled candidates in Bc,Nb(0), not converged Bsh or error bounds. Bulk-film outputs are multiplied by 2.7. Thickness uses clean xi0,Nb; ell uses clean xi0,film.

| ell/xi0,film | Bulk film | d=3 | d=10 | d=20 |
|---|---:|---:|---:|---:|
| 1 | 2.5409 | 2.0350 | 2.8288 | 3.0608 |
| 0.1 | 2.6278 | 1.5063 | 2.3120 | 3.2092 |
| 0.03 | 2.8847 | unresolved | unresolved | unresolved |

Bare-Nb candidate: 1.3943, k=0. The ell=.1,d=20 film candidate selects the largest sampled kxi0,film = 0.8: its k minimum is unbracketed. Other completed stack candidates select substrate kxi0,Nb = 0.0625 or film kxi0,film = 0.4. Larger fields do not yet establish an enhancement.

[Original receipt](born_sweep.json): all 13 cases attempted, 29m21s, ~293 MiB peak RSS including compilation, zero swaps; eight candidates/five unresolved. The [matched retry](born_sweep_retry.json) took 18m35s/~300 MiB/zero swaps, repaired both Born-status4 cases, and left three unresolved; ten of 13 cases now have sampled candidates. Remaining failures involve outer Newton convergence or an unresolved spectral zero. Producing commits are `ccfde64` (original) and `01dcfb5` (retry); source hashes were checked against each commit. Original evidence remains immutable; the retry links it by SHA256 and rejects stale settings. Use the matching producing checkout to reproduce the historical run; for a fresh run use `VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python research/srf/born_sweep.py`, then `--retry-failed`; existing receipts are protected.

**Field-level countercheck.** The independent [local dirty/high-kappa calculation](dirty_bulk_reference.py) gives 0.79285/0.79422 Bc(0) on 171/341 alpha points (512 frequencies); 256 frequencies/171 points gives 0.79458. The three checks cost 5.30 s and are [source-pinned](dirty_bulk_reference.json). This is consistent with the published T→0 value 0.795, but substantially below the coarse finite-Gamma = 52 bulk candidate 1.06842. Different limits prevent treating the difference as an error bound; it blocks interpreting the candidate map as validated enhancement. Delta_bulk=1 is a stated low-temperature reference assumption.

**Acceptance remains open.** Frozen finite-k/energy qualification, spatial/domain/frequency/angular convergence, wave minimization and material assumptions remain unresolved. Recommendation: **revise** around the dirty bulk field benchmark before expanding the sweep. The cheapest decisive work is isolating units/profile discretization and establishing the matched Born→Usadel field limit. These are ideal weak-coupling candidates, not real-cavity predictions or a publishable Bsh map.

References: [Kubo 2022 Eq.(2), Born conventions](https://doi.org/10.1103/PhysRevApplied.17.014018); [Kubo 2021, independent dirty/Usadel reference](https://doi.org/10.1088/1361-6668/abdedd).
