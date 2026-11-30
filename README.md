# sc-dft-exp

Public, commodity-hardware superconductivity research.

## Active question

Can an Nb3Sn–insulator–clean-niobium stack at approximately 2 K sustain a higher **ideal magnetic stability field** than either bulk material alone, once nonlocal clean-Nb response and coupled finite-wave-number instabilities are included?

The intended contribution is a low-temperature microscopic answer with quantified numerical uncertainty and measured Mac cost. Generic coating optimization already exists; the particular gap and its limits are documented in the [research plan](research/SRF_RESEARCH_PLAN.md).

The route is: independent nonlocal transport controls → published bare-Nb stability reproduction → coupled coating/substrate stability → bounded thickness comparison against both bulk controls. Early pilot results do not complete this goal.

- [Current execution state](CAMPAIGN_STATE.md)
- [Scientific roadmap and checked prior art](research/SRF_RESEARCH_PLAN.md)
- [Acceptance criteria](research/TWO_WEEK_ACCEPTANCE.md)
- [Evidence index](EVIDENCE.md), [limitations](LIMITATIONS.md), [research ledger](RESEARCH_LEDGER.md)
- [Execution prompt](TWO_WEEK_GOAL_PROMPT.md)

The earlier SCDFT/SCTK benchmarks and niobium stiffness campaign are parked and unfinished. Their methods, findings and public data remain in the repository. The pre-pivot overview is preserved in [the archive](research/archive/20261130_PRE_SRF_README.md). This direction does not claim an actual RF operating gradient or a new result before the calculation is validated.

Latest execution: [bare-Nb nonlinear pilot and normalization audit](research/srf/MEISSNER_002.md), following a [solver-reuse audit](research/srf/SOLVER_REUSE_AUDIT_002.md). Screening profiles are implemented; a qualified coupled instability threshold remains outstanding.
