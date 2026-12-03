> **3 December exploratory map: 250 nm is promising; validation remains partial.** At 539.596 mT and 1.85 K, both 250 nm scattering rates pass the coarse uniform/endpoints/three-wave screen. The qualified 186.711 nm baseline is reused. Both 150 nm points and the doubled-rate 186.711 nm point are unresolved, not unstable. Refining the doubled-rate 250 nm point retains positive uniform/endpoints/six Nb waves, then warning memory pressure stops only the owned study; coating band, final Nb wave, second refinement and angular control remain open. This phase used43.57 min, peak644.58 MiB;34 focused tests pass. No global Bsh/enhancement claim or scientific job running. [Map, evidence and next step](research/srf/EXPLORATORY_MAP.md).

> **539.596 mT survives the refined sampled wave envelope.** The24/48-cell,16x32-angle baseline has positive coupled uniform mode, both nonzero-wave endpoints and all16 finite-wave probes through kxi=4. Bulk negative witnesses are504.018 mT (coating, reused) and274.853 mT (Nb, fresh):35.579 mT tested-state separation, not a global Bsh/enhancement bound. A doubled-rate outer Newton trial exposed missing inner-Born backtracking; the focused fix passes31 regressions. The retry passed the formerly failing trial but memory pressure stopped it before equilibrium: no scattering verdict.67.56min charged, peak700.66MiB; no study running. Finish that contrast before a map. Milestone2 frozen. [Evidence, failure and replay](research/srf/CONSERVATIVE.md).

> **Conservative-field phase interrupted by memory pressure.** A fresh 48-cell/16x32 clean-Nb bulk control is negative at274.853475 mT (explicit kxi=.00390625, Ward defect7.55e-15). Only this control completed: the ~540 mT multilayer envelope and doubled-scattering contrast are unexecuted. The guard stopped only the owned study at macOS warning pressure;316.66 s charged, sampled peak597.16 MiB. Exact computed evidence and the unexecuted protocol are preserved; resume only on normal-pressure admission. No new Bsh/enhancement claim, Milestone2 frozen. [Evidence and remaining protocol](research/srf/CONSERVATIVE.md).

> **Both angular and depth controls reverse the near-crossing sign; the surface-resolved bulk stays unstable.** At fixed Qs=10.622177098, the old 20/40-cell,12x24-angle mode is positive; increasing angles alone to16x32 or24x48, or depth alone to24/48, makes it negative. A surface-width-matched bulk endpoint is negative at504.018 mT; the prior selected-mode positive joint candidate is547.692 mT. No global/converged Bsh or validated enhancement. A k->0+ endpoint from the existing background response follows positive/negative finite-wave modes, offering a cheaper branch check. Next use a conservative ~540 mT full-wave comparison and both bulk controls, then a stronger-scattering pilot. This batch34.11 min, peak968.38 MiB, zero process swaps; physics code unchanged. Milestone2 frozen, no archival. [Evidence and replay](research/srf/ENERGY.md).

> **Selected joint modes survive; the substrate crossing is grid-sensitive.** The20/40-cell,12x24-angle long-wave crossing is observed at548.409–548.484 mT. Joint24/48-cell,16x32-angle controls retain a positive candidate at547.692 mT and a negative long-wave mode at548.273 mT; the intervals do not overlap. All selected coating/substrate modes and coupled zero wave at the lower state are positive. No global or converged Bsh/enhancement. Next isolate angular/depth sensitivity and finish matched-grid first-loss/bulk controls before a d/ell map. This batch39.27 min, peak693.84 MiB, zero process swaps; production physics unchanged. Milestone2 frozen, no archival. [Evidence and replay](research/srf/ENERGY.md).

> **Current result: independent Gibbs-energy controls pass; the bulk critical-wave candidate is refined.** The nonuniform coupled energy Hessian agrees with the response within4.2e-8; freezing the Born self-energy fails by0.125. An interior kxi=0.648813 coating-bulk probe is positive at499.467 mT and negative at499.591 mT. The earlier42.797 mT separation survives its separate resolution controls. No global Bsh or validated material enhancement. Next: global first-loss minimization across both layers/bulk controls and joint convergence. Milestone2 stays frozen; no archival. [Evidence and critical path](research/srf/ENERGY.md).

> **Cell-integrated Born response now passes the coating full-phase control.** Exact characteristics, shared Born/gap/current cell averages and cell/link Maxwell closure pass independent kernel/RK4/quadrature controls. At the withdrawn candidate, 12/20-cell pilots close every unforced phase row to ~1e−13 in 103.35 s / 95.3 MiB. The forced response remains nonzero and depth-sensitive: no accepted Bsh or enhancement. Next couple/requalify the clean-Nb substrate and both bulk thresholds; Milestone 2 stays frozen. [Implementation, evidence and next step](research/srf/CELLS.md).

> **Milestone 3: prior coating candidate withdrawn as a qualified instability.** Replaying the original 64-cell near-null reproduces h=−4.71e−8 and retained rows<1.14e−13, but its omitted interior phase equation reaches 0.02779. The reduced discrete response is not a sufficient physical criterion. An independent finite-current Fourier Born benchmark now covers all response channels; faster local and mapped-spectral prototypes failed actual-film qualification and are not adopted. Replace the incomplete response formulation before any further thickness/mean-free-path optimization. The validated scientific goal remains open; Milestone 2 stays frozen and no archival is authorized. [Evidence and critical path](research/srf/BORN.md).

> **Milestone 2 turning-point control:** μ=16/24 local k=0 field maxima are1.375024885/1.375588023 Bc(0),an observed0.04095%spread. At each maximum the generalized zero mode aligns with the nonlinear branch tangent; independently reconverged field differences verify dB/dQs. [Evidence and reproduction](research/srf/SPECTRUM.md). Finite-k continuation/minimization and physical energy interpretation remain open; no dirty-coating result or archival.

> **Milestone 2 in progress:** [constrained-spectrum note](research/srf/SPECTRUM.md) and [draft PR #3](https://github.com/noahsong-sdg/sc-dft-exp/pull/3). Gauss–Legendre μ=12/16/24 still gives +,+,− for the selected k=0 pencil mode at Qs=1.51875. Sampled near-Tc zero-mode changes agree with independent GL controls at .98/.99 Tc, but the collocation spectrum is not a qualified energy Hessian. Branch continuation, angular convergence and wave minimization remain open; no dirty-coating result or archival.

> **Active milestones (supersede the checkpoint loop):** (1) Gauss–Legendre μ quadrature with unchanged periodic φ rule, RK4/GL controls and μ-only bare-Nb study; (2) physically normalized eigenvalue continuation and wave minimization; (3) dirty/scattering coating on nonlocal clean Nb, with both bulk controls. No further midpoint/parity acceptance runs. Existing clean-film enhancements are exploratory and not publishable material predictions. Archive parked pre-SRF files only after milestones 1–2 pass. See [milestone-one note](research/srf/QUADRATURE.md).

> **Checkpoint026:** isolated128-frequency substrate kxi_Nb=.25returned no signature before the95sparent deadline; owned worker stopped with status124. No new physical sign inferred; prior coupled result retained. [Failure, costs and next decision](research/srf/SUBSTRATE_026.md). Science95.05s/~185MiB,zero swaps;phase116/120s,4s remain;prior31soverrun remains charged;no scientific job running.

> **Checkpoint025:** bare-Nb endpoint field spread0.000109%is an observation,not a bound;coating comparator lies~84%above Nb sample scale. Prioritize consequential stack controls over more coarse Nb bisection.128-frequency **coupled k=0sign positive**;substrate mode timed out. [Assessment,deadline fix and full costs](research/srf/FIELD_PRIORITY_025.md). Science210.15s/~185MiB;charge231sagainst200s,**31soverrun** fully recorded. Parent worker deadline added/regression tested;no scientific job running.

> **Checkpoint024:** at retained coarseQs1.5171875,k=0andkxi0=.0625signatures both negative. Their sampled intervals narrow to**1.515625–1.5171875**, but ordering remains unresolved. [Evidence and next decision](research/srf/ORDER_024.md). Science29.27s/~185MiB,zero swaps;phase50/60s,10s remain;older remainders separate;no scientific job running.

> **Checkpoint023:** coarse3-state/8-wave search finds first observed negative signs for kxi0=0,.015625,.03125,.0625in Qs**1.515625–1.51875**; larger sampled waves stay positive. Crossing order unresolved. AdaptiveQs1.5171875profile converged; signatures timed out. [Evidence, fix, costs and next two-signature test](research/srf/WAVE_SEARCH_023.md). Total science269.83s;phase290/300s,10s remain; older remainders separate; no scientific job running.

> **Checkpoint022 acceptance decision:** joint kxi0=.5loaded/zero-field pair positive; two representative joint-wave controls complete. **Bare-Nb reference not accepted yet:** angular uncertainty and threshold minimization over wave remain open. Continue with a bounded threshold/wave search, not more isolated favorable signs. [Evidence, gate assessment and revised critical path](research/srf/REFERENCE_DECISION_022.md). Science102.95s/~185MiB, zero swaps; phase123/160s,37s remain; older remainders separate; no scientific job running.

> **Checkpoint021:** joint96-cell/32×32sampled k=0bracket **1.5125–1.51875** retained; positive lower kxi0=.125loaded/zero-field pair complete. Reference convergence/global wave search and stack validation remain open. [Evidence and next gate](research/srf/JOINT_BRACKET_021.md). Science338.45s/~182MiB, zero swaps; phase359/420s,61s remain; older remainders separate; no scientific job running.

> **Checkpoint020:** joint96-cell/32×32state at Qs1.5125 retains positive k=0sign; field1.43720115Bc(T),-0.03757% vs64cells/32×32. No joint upper endpoint or finite-wave pair yet; no certified threshold/stack enhancement. [Evidence and next gate](research/srf/JOINT_020.md). Science227.65s/~187MiB, zero swaps; phase248/360s,112s remain; older remainders separate; no scientific job running.

> **Checkpoint019:** common positive32×32state Qs1.5125 retains positive matched loaded/zero-field signs at kxi0=.125/.5, consistent with lower-angular loaded checks. Next gate is joint spatial/angular refinement; no certified threshold or stack enhancement. [Evidence and cost/value decision](research/srf/COMMON_MODES_019.md). Science109.57s/~187MiB, zero swaps; phase130/160s,30s remain; older30s/53s/33s/4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint018:**32×32k=0sign is positive at Qs1.5125, restoring sampled bracket **1.5125–1.51875**. Angular16/24/32brackets remain nonmonotonic; field scale~1.438Bc(T), not certified convergence. [Evidence and common-state next test](research/srf/LOWER_018.md). Science109.04s/~186MiB, zero swaps; phase130/160s,30s remain; older53s/33s/4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint017:**32×32-angle signs are negative at both Qs1.51875/1.525; the24×24bracket fails further angular refinement. Field shift at lower point~−0.0214%, so small field changes do not establish threshold convergence. [Evidence and revised route](research/srf/ANGLES_017.md). Science226.60s/~184MiB, zero swaps; phase247/300s,53s remain; older33s/4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint016:** at shifted angular positive endpoint Qs1.51875, kxi0=.0625 and.125 both retain positive loaded/zero-field relative signs. The missing.125 baseline is complete; global wave search and angular convergence remain open. [Evidence and next gate](research/srf/SMALL_WAVES_016.md). Science46.89s; phase67/100s,33s remain; older4s/5s/7s/5s separate; no scientific job running.

> **Checkpoint015:**24×24-angle k=0 sign is negative at Qs1.525, restoring a shifted sampled bracket **1.51875–1.525** (~1.4381Bc(T)). Angular convergence and finite waves near that shifted crossing remain open. [Evidence and next test](research/srf/ANGULAR_BRACKET_015.md). Total science115.58s/~185MiB; loaded kxi0=.125 positive but matched baseline timed out, zero swaps; phase136/140s,4s remain, older5s/7s/5s separate; no scientific job running.

> **Checkpoint014:** spatial refinement retains the inherited zero-wave sign bracket;24×24angular refinement has positive signs at both endpoints, so the old bracket is not angularly converged. [Evidence and revised next test](research/srf/UPPER_ENDPOINTS_014.md). Science200.40s total/~185MiB, zero swaps; charge215s across180s+40s allocations,5s extension remainder, older7s/5s separate; no scientific job running.

> **Checkpoint013:** isolated96-cell spatial and24×24-angle bare-Nb controls preserve positive sampled signs at kxi0=0,.125,.5 below the old crossing. Fixed-Q fields shift−0.03763%/−0.000345%; refined upper solve timed out, so crossing convergence remains open. [Evidence and next test](research/srf/REFINEMENT_013.md). Science283.44s/~184MiB, zero swaps; new300s pilot charged fully, older7s/5s separate; no scientific job running.

> **Checkpoint012:** all six saved-state bare-Nb finite waves (.0625,.125,.25,.5,1,2)/xi0 retain positive signs against matched zero-field baselines. No sampled earlier instability found; reference convergence and stack enhancement remain unqualified. [Result and next gate](research/srf/FINITE_WAVES_012.md). Science99.52s/~189MiB, zero swaps; new120s pilot fully charged, older7s/5s separate. No scientific job running.

> **Checkpoint011:** bare-Nb zero-wave sign change narrowed to Qs1.5125–1.51875, fields ~1.4380 Bc(T), consistent with the primary figure’s approximate scale. The finite-wave control timed out: reference gate remains open; no certified enhancement. [Results and costs](research/srf/REFERENCE_NB_011.md). Phase **1193/1200s**, **7s remain**, older5s separate; no scientific job running.

> **Checkpoint 010 code verification:** [CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46538288072) passed at `c5cfb1b`: 1,194 tests in 303.955 s, required native compiler checks and moment replay. Scientific reference qualification remains open.

> **Checkpoint 010:** matched128-frequency selected-point separation remains **11.60%**; coating signs stay positive and bulk sign negative. A separate 50% domain extension preserves those tested signs and changes fields by less than0.00002%. Observed controls, not a certified enhancement. [Evidence and next reference gate](research/srf/CUTOFF_DOMAIN_010.md). Phase **965/1,200s**, **235s remain**; no scientific job running.

> **Checkpoint 009 code verification:** [CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46535410947) passed at `8d080a1`: 1,194 tests in 257.844 s, required native compiler checks and moment replay. This does not certify the physical enhancement.

> **Checkpoint 009:** matched 64-frequency comparison and neighboring modes retain an **11.61–11.79% apparent separation**: sampled stack bracket 2.82426–2.82890 versus crossed bulk point 2.53048. Lower stack state retains positive signs at all tested layer waves and coupled k=0. Not a certified enhancement. [Results and limits](research/srf/MATCHED_MODES_009.md). New phase **402/1,200 s**, **798 s remain**; no scientific job running.

> **Checkpoint 008 code verification:** [CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46532914392) passed at `b616f97`: 1,194 tests in 209.621 s, required native compiler checks and moment replay. Scientific cutoff sensitivity and incomplete controls remain open.

> **Checkpoint 008:** finer-grid 32-frequency local crossing: **2.82638–2.82753**. Doubling frequency cutoff changes a mode sign; a single coating-mode 64-frequency bracket is **2.82426–2.82890**, not a full threshold. Higher-cutoff bulk comparison remains incomplete. [Evidence, timeouts and next decision](research/srf/LOCAL_FREQUENCY_008.md). New phase **595/600 s**, **5 s remain**; prior 15-second remainder consumed separately. No scientific job running.

> **Checkpoint007 code verification:** [CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46527456902) passed at `e75b30a`: 1,194 tests in303.108s, required native compiler checks and moment replay. The numerical timeout remains an incomplete scientific control.

> **Checkpoint007:** finer36/72-cell,24×24 angular control retains positive sampled signs at Qs7.5 (five waves) and7.5375 (four waves); final upper k=3 check timed out. The lower point remains11.26%above the selected crossed bulk-coating point. No new instability bracket or certified enhancement. [Results and failure](research/srf/FINE_ANGULAR_007.md). New180s phase fully charged; old15s remainder remains separate. No scientific job running.

> **Checkpoint006 verification:** [CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46525344973) passed at `8fe4155`: 1,194 tests in256.689s, native compiler checks and moment replay. Source/seed hashes verified for both new receipts. Code checks do not establish physical accuracy.

> **Checkpoint006:** angular16×16→24×24 and local-wave controls retain an apparent approximately11% separation, but reveal a missed coarse-grid k=2.5 coating mode. Small field shifts do not establish threshold convergence. [Corrected interpretation and next test](research/srf/ANGULAR_006.md). Phase **585/600s**, **15s remain**; no scientific job running.

> **Checkpoint 005 code gate passed:** [CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46523775924) at `86998be`: **1,194 tests in 196.104 s**, required native compiler checks and committed moment replay passed. This verifies code regressions, not physical accuracy.

> **Checkpoint 005:** matched surface-grid and 1.5× depth controls retain an apparent **11.7–12.8%** stack advantage over bulk coating in the ideal clean model. Finer sampled brackets: stack 2.8224–2.8315 versus coating 2.5103–2.5274 Bc,Nb(0). Not a certified error bound or material prediction. [Results, limitations and next test](research/srf/MATCHED_GRID_005.md). New authorized phase charged **441/600 s**, **159 s remain**; no scientific job running.

> **Checkpoint 004 code verification:** [CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46520602672) passed at `f09e38c`: 1,193 tests, native compiler checks and reference replay. Low-temperature matched-grid scientific runs remain pending budget authorization.

> **Checkpoint 004 — 30 November:** near-Tc discrepancy greatly reduced with surface-focused nodes; independent GL and microscopic sampled intervals overlap. Matched low-temperature stack/control execution is prepared, not yet run. Fifteen focused checks pass. [Evidence, measured costs, failures and limitations](research/srf/REFERENCE_004.md).

> **Checkpoint 003 code verification:** [CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46517740695) passed at `b6d7052`: 1,188 tests, compiler checks and moment replay. This does not close the scientific convergence gate.

> **Checkpoint 003 — 30 November:** linearized transport and coupled ideal-stack scans implemented; three thicknesses compared against both bulk controls. Candidate enhancement remains provisional because an independent near-Tc reference exposes unresolved depth sensitivity. Seventeen focused checks pass. Failures, costs, model boundaries and raw receipts: [STABILITY_003.md](research/srf/STABILITY_003.md).

> **Checkpoint 002 — 30 November:** nonlinear bare-Nb screening profiles converge; refined fixed-Qs field 1.37934 Bc(0) = 1.44161 Bc(T), consistent with the reference's plotted scale. No independently qualified instability threshold yet. Reuse audit found no ready-to-run Mac clean-substrate stability solver. Twelve solves: 124.454 s; conservatively charged 132 s; retained allowance now 91.0361753772 s. Details: research/srf/MEISSNER_002.md.

> **Executed 30 November:** [transport qualification 001](research/srf/TRANSPORT_QUALIFICATION_001.md) passes the tested independent controls. Five-run pilot: 64.512 s, 1.734 MiB maximum numerical-process RSS, zero swaps. Continue to nonlinear bare-Nb reproduction; no stability or coating result yet. Conservatively charged 70 s; retained allowance now 223.0361753772 s.

> **Direction updated 30 November 2026.** The active project is the low-temperature Nb3Sn–insulator–clean-Nb coupled magnetic-stability calculation. See [the canonical plan](research/SRF_RESEARCH_PLAN.md) and current campaign state. The earlier material below is historical evidence, not an instruction to resume the parked SCDFT campaign.

# Evidence manifest

This public snapshot was transcribed from retained, independently reviewed
records. The large readback and machine-local execution trees are not copied
into this repository. Their content hashes are published here so a later
portable evidence release can be checked against the same records.

| Record | SHA-256 |
|---|---|
| Corrected scalar-panel independent report | `05f5101812b86523ce443f857ac1f2855767b9c1fc3a5539ae763a5f8736cce3` |
| Scalar-panel independent raw readback | `d93d9e64bfc22fda9280772e3423a315c5bb0623f8ec70c2154a1221882c9b02` |
| Native benchmark technical brief | `b0ec19c44507141b3d1654a52cf6d87cb3b9be47dac5a4c4622c954e823b2b27` |
| Native stage-22 status and repair index | `d0ca5b40050aeff4f132d8b5ccb3406645854ca4d70d450e64f23a09ab3dc25d` |
| Scientific preregistration | `451c5e68b3ee721c216c84eb6f5d8c47ef84b6ca48ea8b18157b545a0fd299bb` |

The hashes establish identity, not public availability or independent
reproduction. That distinction is why the repository describes itself as a
progress record rather than a complete reproduction package.

