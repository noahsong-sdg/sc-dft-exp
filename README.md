# sc-dft-exp

> **Scope:** Active work is the microscopic SRF/Meissner/Born magnetic-stability inquiry for Nb-like low-intrinsic-kappa superconductors (`research/srf/` and `research/test_srf_*.py`).
> Earlier SCDFT/SCTK response benchmarks and anisotropic-gap stiffness studies are parked and archived under `research/legacy_scdft/` (with historical ledgers in `research/archive/`).

Public, commodity-hardware microscopic superconductivity research.

## End-to-end inquiry

How do temperature and nonmagnetic scattering change the first unstable field and wavelength of Nb-like low-intrinsic-kappa material, and when do common approximations get the answer wrong? What does that imply for the original scattering-coating/nonlocal-Nb stability question?

Follow [the complete inquiry plan](research/INQUIRY_PLAN.md) (authorized 6 December 2026) rather than another checkpoint loop. Its four deliverables are:

1. **Deliverable A:** Remove repeated exact Born/tangent work and measure the complete cost of shared-wave response.
2. **Deliverable B:** Determine the actual first unstable field and wavelength across the smallest informative temperature/scattering set; resolve the mechanism question and quantify consequential approximation errors.
3. **Deliverable C:** Qualify the conclusion-bearing points, explain the physics, and finish a public manuscript/replay suitable for independent assessment.
4. **Deliverable D:** Reopen the original dirty-coating/nonlocal-Nb question only with a novel, consequential, costed coupled comparison; finish it or document why that original goal remains unmet and the path is stopped.

A bulk result does not complete the coating calculation. No discovery, transition, or journal acceptance is promised. Diagnostics, sampled folds, and passing tests are prerequisites, not scientific completion.

## Current evidence & navigation

Current evidence: [matched 64-cell controls](research/srf/MATCHED_WIDTH_CONTROLS.md) retain 32.964 mT exploratory uniform-fold suppression at T/Tc = 0.2, versus 32.740 mT at 32 cells. Selected finite-wave controls pass. Global Bsh and a temperature-driven mechanism transition remain unestablished.

- [Current execution state](CAMPAIGN_STATE.md) and [operational mandate & guardrails](AGENTS.md)
- [Canonical inquiry plan](research/INQUIRY_PLAN.md) and [acceptance gates](research/TWO_WEEK_ACCEPTANCE.md)
- [Methods & SRF evidence](research/srf/NB_SCATTERING.md), [evidence index](research/srf/EVIDENCE.md), [prospective allocation](research/srf/inquiry_allocation.json)
- [Historical SRF roadmap/prior art](research/SRF_RESEARCH_PLAN.md) and [chronological research ledger](research/archive/RESEARCH_LEDGER.md)
- Parked SCDFT archive: `research/legacy_scdft/` ([status](research/legacy_scdft/docs/STATUS.md), [methods](research/legacy_scdft/docs/METHODS.md), [limitations](research/legacy_scdft/docs/LIMITATIONS.md))

## Quick checks

```sh
python3 -m unittest discover -s research -p 'test_srf_*.py' -v
python3 research/legacy_scdft/moment_refinement.py
```

The new inquiry has an announced 24 h numerical ceiling (`research/srf/inquiry_allocation.json`: A 1 h / B 8 h / C 10 h / D 5 h) and stage gates; all historical allowances remain separately preserved. One worker, one BLAS thread, modest memory (< 1 GiB target), existing owned-process resource guard, Brave and unrelated workloads untouched. Relevant code, data, failures, and costs stay public, with private host activity and rights-restricted inputs excluded.

The validated multilayer result is unfinished. No real RF gradient or Nb3Sn material-accuracy claim follows from the ideal weak-coupling model.
