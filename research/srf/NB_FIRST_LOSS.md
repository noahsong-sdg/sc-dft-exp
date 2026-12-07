# First-loss inquiry: scientific decision and execution

This is Deliverable B of the [end-to-end plan](../INQUIRY_PLAN.md), not an accepted global superheating field.

The completed [full-rule lower-state comparison](EXACT_REUSE.md) is positive at seven sampled finite wavelengths and costs33min at about129MiB peak RSS. The next discriminating state is close to the64-cell scattered uniform-fold estimate, Qs~1.78366. Recompute equilibrium there, then compare the uniform mode with kxi0=.03125,.125,.5. The earlier wider lower-state band informs this economical screen; it does not qualify all wavelengths at the new state. Refine/expand only if the result justifies it.

## Value gate

The saved `nb_gl_wave.json` sampled GL roots at kappa_GL=1.28499113 predict a uniform threshold B/Bc~1.21433758 and an earlier sampled finite-wave threshold~1.21431327. Their relative field separation is about2.00e-5 (0.002%,20ppm), not a numerical error bound or an exactly minimized GL threshold. Do not spend the campaign certifying this tiny field difference. A low-temperature mechanism change could still be scientifically informative, but its significance must be assessed separately from the much larger candidate disorder-dependent field contrast. No physical transition is established.

## Interrupted run and root-cause fix

The first Qs1.783,64-cell,24×48-angle background was stopped by the unchanged host-pressure guard after1,766.05s. Sampled peak group RSS was124,239,872bytes (~118.48MiB); the receipt's killed leader `ru_maxrss` does not measure the scientific child's true peak. Three full evaluations finished (490.40,500.80,551.67s), but no qualified background or spectrum was returned. The raw JSON's `running` status is stale after termination; its [failure receipt](inquiry_ell1_nearfold_receipt.json) is authoritative. This is a resource interruption, not a negative physical result. Brave and unrelated workloads were not changed. The time is charged.

The execution path was `nb_scattering.main -> Background.solve -> transport/evaluate -> save`. Completed transport evaluations were saved, but accepted Newton states existed only inside `Background.solve` until convergence. Killing the process therefore lost the state needed to restart. In simple terms, the log survived but the useful work-in-progress did not.

The focused fix adds an optional accepted-state observer to `Background.solve`, passing a copied state and immutable residual history. The driver atomically saves only the latest iterate, explicitly unqualified. `--seed-iterate` permits that saved state only as an initial guess for a new solve; the normal seed path continues to reject unqualified data. Older interrupted files without an iterate are rejected rather than inventing recovery data. No Jacobian, cached spectrum or stale qualification is reused. This small local save is preferable to a new continuation framework or weakening the memory guard.

The existing driver also now supports `--ratio` and opt-in `--joint-waves`, preserving its original temperature and single-wave defaults. Temperature reaches equilibrium, transport and both field normalizations consistently. Joint evaluation records all requested competitors even after an early negative witness.

The64-cell16×32-angle retry passed120s normal-pressure admission but was pressure-stopped after18.88s, before completing its first evaluation. Its [raw record](inquiry_ell1_nearfold_screen.json) and [receipt](inquiry_ell1_nearfold_screen_receipt.json) supply no qualified state or spectrum; there is no accepted iterate to recover yet. Sampled group RSS was~106.72MiB. It is a different angular rule and cannot be relabelled as the interrupted24×48 control.

Further numerical launches stop for the current busy-host condition: two pressure interruptions do not justify repeatedly burning the allocation or weakening the guard. No related application was stopped. The remaining new numerical allowance is82,370.60s (22.88h), with4,029.40s charged including failures; historical balances remain intact. A momentary normal-pressure reading is not evidence that a long calculation will finish. When the host can sustain the existing policy, finish the cheaper background and selected finite-wave comparison before expensive angular qualification. The pressure interruptions leave the scientific hypothesis unresolved; they neither disprove it nor prove that the isolated computation exceeds laptop capacity.

Verification covers interruption/recovery from an accepted state, observer isolation from the live Newton state, persisted unqualified guesses and old files without recovery data; default/uniform/joint CLI paths; temperature/material separation; and pre-existing coupled Jacobian, current, fixed-field, failure and seed controls. Required final CI is recorded in the PR. The full scientific first-loss and continuum gates remain open.
