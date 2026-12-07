# Near-collapse angular control and uniform crossing bracket

Deliverable B of the [end-to-end plan](../INQUIRY_PLAN.md). **The three-wave result survives 16×32 → 24×48 angles.** All seven sampled finite-wave modes are positive at the lower endpoint; uniform remains below the two closest tested long-wave modes at both endpoints. This supports a uniform-limited interpretation of the sampled sector, not an accepted global Bsh or completion of the bulk/coating inquiry.

## Matched angular comparison

T/Tc=.2, ell/xi0=1, Qs=1.783; 64 graded cells to 10 xi0 and the same full 68-node frequency rule. Every background was independently reconverged. Lowest work-weighted eigenvalues:

| k xi0 | 16×32 | 24×48 | Observed change |
|---|---:|---:|---:|
| uniform | +2.7480027e-05 | +2.7451502e-05 | -0.1038% |
| 0.03125 | +2.8511914e-05 | +2.8483416e-05 | -0.1000% |
| 0.125 | +4.4998854e-05 | +4.4970734e-05 | -0.0625% |
| 0.5 | +0.00048742536 | +0.00048740249 | -0.0047% |

[16×32 response](inquiry_ell1_nearfold_quiet_waves_resumed.json), [24×48 response](inquiry_ell1_angular_waves.json) and [reconverged backgrounds](inquiry_ell1_angular_bracket_resumed.json). Mode overlaps exceed .999999999999. Field changes from242.129263822 to242.129227942mT (−.000035880mT). The finite/uniform separations at the three matched waves change by at most .00248%. These are observed sensitivities on one spatial grid, **not accuracy/error bounds**. The earlier 32→64-cell scattered fold shift was about .5606mT, much larger.

## Crossing and broader wave window

| Qs | Field (mT) | Uniform eigenvalue | Equilibrium residual |
|---|---:|---:|---:|
| 1.783 | 242.129227942 | +2.74515023e-5 | 9.34e-14 |
| 1.784 | 242.129290384 | −1.31414360e-5 | 3.36e-13 |

This brackets a **uniform zero in Qs**. Linear eigenvalue interpolation gives Qs≈1.783676263; field-slope interpolation gives1.783675996. These are guides, not certified roots. Slopes change sign across the interval, so endpoint fields do not bound Bsh: the field maximum lies inside this turning branch.

At the positive endpoint, kxi0=.00390625,.03125,.125,.5,1,2,4 all have positive eigenvalues. The additional k=.00390625,1,2,4 values are +2.74658666e-5,+.00240043117,+.00443252505,+.00241015557, respectively. They extend the searched band; only the original three finite probes have this matched angular control. No continuous-k or high-k-tail bound follows.

The [upper-endpoint response](inquiry_ell1_upper_waves.json) gives −1.31271007e-5 at k=.00390625 and −1.21117627e-5 at k=.03125. Their separations above uniform remain +1.43352e-8 and +1.02967e-6 (lower endpoint: +1.43642e-8 and +1.03191e-6). Thus no ordering reversal is observed. All three zeros share the Qs bracket; tiny interpolated root separations are not resolved crossing-order bounds. Untested waves, reentrant crossings and continuum sensitivity remain qualification questions.

## Cost, verification and decision

No source changes or new continuation/admission machinery. Reused the existing driver and embedded shared-response protocol, retaining the full Born vertex. Runtime assertions passed for exact inputs/rule, uniform replay, equilibrium, work-conjugate eigensystems and Ward closure (<5.51e-13). Artifact/source-hash, receipt and allocation checks plus final CI are reported in [PR27](https://github.com/noahsong-sdg/sc-dft-exp/pull/27). Historical coating `FIRST_LOSS.md` is unchanged.

[Background pair](inquiry_ell1_angular_bracket_resumed_receipt.json):43.71min/117.98MiB peak group RSS. [Seven-wave response](inquiry_ell1_angular_waves_receipt.json):35.84min/131.94MiB. [Upper response](inquiry_ell1_upper_waves_receipt.json):17.71min/120.95MiB. The [initial attempt](inquiry_ell1_angular_bracket_receipt.json) was pressure-stopped after11.18min when an unrelated renderer used about8.7GiB; its stale raw `running` status is not qualification. Its unqualified iterate was only a restart guess. The retry and responses passed the unchanged guard; Brave/unrelated work were untouched. All attempts are preserved/charged; admission waits are separate.

Continue toward the planned contrasting-temperature/reference comparison rather than finer Qs refinement here. This establishes a stronger low-temperature anchor, not a physical mechanism transition or publication result. The near-Tc GL sampled field split is only~20ppm; prioritize consequential approximation/disorder effects. Global/continuum and independent physical qualification, manuscript and original coupled coating gates remain open.

[Allocation](inquiry_allocation.json):12431.97s charged, 73968.03s (20.55h) remain of the prospective24h ceiling. Historical balances are unchanged.
