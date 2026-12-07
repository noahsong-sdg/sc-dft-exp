# Near-collapse first-loss comparison

Deliverable B of the [end-to-end plan](../INQUIRY_PLAN.md). **The background and three-wavelength screen are complete; all sampled modes remain positive, with the uniform mode lowest.** This is not a global superheating field or a completed bulk/coating inquiry.

## Scientific result

The [reconverged background](inquiry_ell1_nearfold_quiet.json) has T/Tc=.2, ell/xi0=1, Qs=1.783, 64 graded cells to 10 xi0, 16×32 angles and the full 68-node frequency rule. Field is **242.129264 mT**, background residual 8.87e-14 and field slope +0.240088 mT per Qs. The older 24×48-angle state supplied only an initial guess; equilibrium was independently reconverged. This exploratory angular rule does not replace the unfinished 24×48 control.

The [shared-response comparison](inquiry_ell1_nearfold_quiet_waves_resumed.json) reproduces the saved uniform operator/eigenvalue at the identical inputs. Uniform lowest eigenvalue is **+2.74800265e-5**.

| k xi0 | Wavelength (µm, model xi0) | Lowest work-weighted eigenvalue |
|---|---|---|
| 0.03125 | 8.422858 | +2.85119145e-05 |
| 0.125 | 2.105715 | +4.49988543e-05 |
| 0.5 | 0.526429 | +0.000487425363 |

No sampled finite wavelength preempts the uniform mode at this state. The nearest competitor exceeds the uniform eigenvalue by 1.03188795e-06. These eigenvalues use one fixed discretization/work normalization; their raw differences are not physical field separations or error bounds. Work-conjugacy asymmetry <1.6e-16, eigen-residual <8.8e-15, Born residual <4.71e-12 and Ward defect <5.51e-13. Such checks verify algebra/conservation, not continuum accuracy.

The [lower-state replay](EXACT_REUSE.md) was positive at seven finite waves with 24×48 angles, Qs=1.76, B=242.029947 mT. That wider band cannot qualify the new state. A global first-loss bracket and angular/continuum controls remain open.

## Memory diagnosis and actual cost

[Direct host evidence](inquiry_memory_reclaim.json) found 32 GiB RAM, about 8 GiB compressed memory and 4.6 GiB used swap initially. A verified idle OrbStack service occupied about 1 GiB: zero running/paused containers, no Linux/Kubernetes machines and no active build history entries. Graceful `orbctl stop` preserved all containers, images, volumes and configuration. Unused memory rose from approximately 329 to 1,361 MiB. This reversible release of an identified idle allocation avoids changing active work or purging global caches; snapshot differences include ordinary host variation.

The larger observed pressure surges coincided with unrelated renderers: roughly 8.8–9.6 GiB footprints, an 8.36 GiB GPU system-memory allocation in use and wired memory rising from about 3.7 to 11 GiB. These measurements overlap and must not be added. The batches finished naturally; Brave, renderers and other work were never stopped, paused or limited. This identifies the observed surges, not every historical interruption. Stopping the idle VM service cannot prevent future large renders from causing pressure.

One worker/BLAS thread and the unchanged guard gave: [background](inquiry_ell1_nearfold_quiet_receipt.json) 897.04 s/119.42 MiB peak group RSS; [successful response](inquiry_ell1_nearfold_quiet_waves_resumed_receipt.json) 517.55 s/121.48 MiB. The [75.38 s restart](inquiry_ell1_nearfold_reclaimed_receipt.json) and [405.47 s response](inquiry_ell1_nearfold_quiet_waves_receipt.json) were pressure-stopped. Their raw `running` statuses are stale; receipts govern. All failures are preserved/charged, admission waits separate. No source changes were needed for this resumption.

## Recovery fix and verification

Earlier, `nb_scattering -> Background.solve -> transport -> save` retained accepted Newton states only in memory: logs survived interruption, restart progress did not. The existing focused fix atomically saves copied, explicitly unqualified iterates. `--seed-iterate` permits only fresh reconvergence; ordinary seeds remain qualified and legacy files without iterates are rejected. This preserves equations/defaults without a continuation framework, stale spectra or weaker guard. Regression tests cover recovery, observer isolation and stale data.

Source CI at99524b8 passed 1,335 tests (10 skipped), native fixtures and moment replay. This response's runtime assertions verify input/rule consistency, uniform replay, residual, spectrum and Ward closure. Embedded protocols/hashes and receipts support replay; final artifact/ledger checks and commit CI are reported in the PR. Historical coating `FIRST_LOSS.md` is unchanged.

## Decision and next decisive work

Continue: the next decisive work is angular qualification, a branch-connected first-loss bracket and justified wave-window search, then the contrasting temperature anchor if valuable. This supports a uniform-like limiting sector among the tested competitors, not a mechanism transition. Avoid a dense map or optimization layer. The near-Tc GL sampled field split is only~20ppm; prioritize consequential physics over certifying that tiny difference.

[Allocation](inquiry_allocation.json): 5924.84 s charged of the prospective 24 h ceiling, including failures; 80475.16 s (22.35 h) remain. All historical balances are unchanged. Global/continuum first-loss, substantive novelty qualification, manuscript and original coupled coating gates remain open.
