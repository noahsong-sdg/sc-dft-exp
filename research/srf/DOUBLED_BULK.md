> **Latest evidence:** [first-loss searches and depth/frequency controls](FIRST_LOSS.md) supersede this note’s next-step/status statement; results below remain historical evidence.

# Matched-scattering bulk control survives two resolution checks

**Continue to first-loss searches, rather than expanding the map.** At 1.85 K the 250 nm doubled-scattering multilayer retains its previously positive sampled envelope at **539.596211 mT**. A freshly equilibrated bulk coating at the same scattering rate has a negative finite-wave mode at **527.597414 mT** after a longer-domain check. The observed tested-state separation is **11.998797 mT**. This is not a superheating-field enhancement, a threshold bracket, or a material prediction.

| Calculation | Cells | Angles | Field, mT | Selected finite-wave eigenvalue |
|---|---:|---:|---:|---:|
| Bulk coating | 32 | 16×32 | 527.605234 | −0.0580613091 |
| Bulk, longer domain | 40 | 16×32 | 527.597414 | −0.0580622158 |
| Bulk, angular control | 32 | 24×48 | 527.605234 | −0.0580613091 |
| Multilayer, reused | 24/48 | 24×48 | 539.596211 | Nb +0.003839590; coating +0.009069548 |

The bulk negative wave is kξ=0.648813143; its uniform mode and nonzero-wave endpoint remain positive. All three bulk backgrounds satisfy the unchanged 2e-8 equilibrium tolerance; finite-wave eigen residuals are below 1.02e-12 and Ward defects below 1.27e-13. The multilayer angular row covers both weakest previously sampled waves (kξ=4), uniform response and both endpoints. Its full 16-wave band was checked at 16×32 angles, not repeated at 24×48.

## What the controls establish

Both materials use Gamma=6.1906426383, ell/xi=0.25373720, the same compressed frequency rule and clean material constants. Impurity renormalization is included in the Born response; the clean 89 nm London parameter is not rescaled a second time. The coefficient/field-unit algebra was independently checked against the clean-kappa convention; this is a consistency check, not experimental validation. The sqrt(2) profile stretch supplied only an initial guess for a fresh nonlinear equilibrium.

The longer-domain control preserves every original cell and adds eight remote cells, extending 239.735 to 565.505 xi. The field changes by −0.007820 mT and the remote boundary field falls from 2.704 to 0.000809 mT; the negative mode persists. The angular control changes only 16×32 to 24×48: the old profile already satisfies the new equilibrium equations at residual 1.07e-10, so no Newton update occurs. Identical reported fields therefore do not establish zero angular field error. These are separate controls, not a joint domain/angular limit. The bulk first cell is finer than the stack coating first cell; the meshes are not identical, and remaining depth/frequency errors are unbounded.

The existing clean-Nb negative witness at 274.853475 mT is reused from `cell_conservative_interrupted.json`; its completed background and selected mode are qualified despite interruption of the enclosing campaign. No new Nb computation was necessary.

## Cost, failures and next decision

One initial bulk attempt was interrupted by the owned-process memory guard before equilibrium; it supplies no physical verdict. The retry and two controls completed with zero reported process swaps. This batch charged 39.11 minutes, taking the map phase to **118.22/120 minutes**, with peak child RSS **0.591 GiB**. Brave and unrelated workloads were untouched. No scientific job remains running; no further kernels fit this phase's budget. Raw protocols and outputs, hashes, guard records and costs are in `bulk_doubled_receipt.json` and the four linked JSON artifacts.

The result justifies a separately costed first-loss search over field and wave number for the stack and matched bulk controls. An earlier unstable stack mode, remaining resolution sensitivity or a physical-model correction could overturn the apparent advantage. Largest sampled stack wave kξ=4 is not a proven global minimum. Independent model validation, interface realism and remaining depth/frequency controls are still required for a publishable claim; the evidence does not yet support a reliable total completion-cost estimate. Three map cells remain unresolved. Milestone 2 stays frozen.
