# Active scientific acceptance gates

Objective: reliable superconducting response calculations on this laptop, with
public progress. This is not closed by the previous bounded diagnostic audit.

## Prospective material case

Primary observable: the static, transverse long-wavelength screening stiffness
and penetration depth of clean, nonmagnetic bulk niobium, including the normalized
temperature dependence. Initial temperature targets are 2, 4 and 8.05 K. The
retained 8.05 K stationary problem is a reproduction anchor, not an authorized
substitute for the other temperatures or their Z/kernel contexts.

The scientific decision is whether a finite-temperature anisotropic gap changes
the normalized response enough to distinguish it from a justified isotropic or
constant-gap approximation using the same microscopic inputs. Report a physical
length only after current normalization and functional assumptions are qualified.
This is an intended beneficiary/use case for method/material researchers, not
verified demand or novelty.

Prospective numerical target: at most 1% relative numerical uncertainty in each
accepted stiffness and normalized ratio, with separately allocated solver,
conditioning, energy/electronic/response-grid, interpolation and derivative
contributions. This is a chosen resolution target, not an achieved bound. An
observed grid difference alone is insufficient. A claimed distinction must exceed
the combined justified uncertainties; a null distinction is allowed. Experimental
sample/model discrepancy is separate and must not be absorbed by fitting a factor.

## Requirement-to-evidence map

| Gate | Evidence required | Current status |
|---|---|---|
| Public source-only native path | Fresh custom modules/executable from inspectable licensed source; pinned public QE/SCTK; no historical objects/modules; full recipe and cost | Source-only checkpoint driver built; fresh own-array initialization and complete ordered full residual runtime qualified at8.05K; physical response path remains open |
| Compatible reusable inputs | Public acquisition or rights-cleared release; geometry, temperature, kernel, Z, Coulomb and band contexts verified; reconstruction/invalidation tested | Fresh Mac geometry exported from pinned public band/phonon data; all26 original Coulomb bodies freshly acquired and independently matched to retained hashes (PUBLIC_GAP_COULOMB_ACQUISITION002.md); compatible full cold-start Z/kernel/basis workflow and rights/physical interpretation remain incomplete |
| Converged equilibrium gap | Independent full residual, conditioning/error transport, basis/setup and relevant grid controls at each accepted temperature | Fresh8.05K base and actual inverse-corrected point pass both original full residual thresholds with complete source/state lineage; correction lowers max residual3.97x and negative step fails max; compressed inverse diagnostic has0.4807 unrelated one-probe defect; full-space conditioning/error transport and4K remain open; fresh2K rank58 passes both original full-residual thresholds with independent complete controls (FRESH_STATIONARITY_2K.md), without a conditioned solution-error bound; see FRESH_STATIONARITY_805K.md, INVERSE_MATERIAL_805K.md and CORRECTION_ACTION_805K.md |
| Correct response functional | Derivation of small-Q response and units, normal-state cancellation and zero-gap/zero-Q limits, consistent treatment of mass/vertex and SCDFT approximations | Incomplete |
| Directional/state mapping | Qualified Q0-to-directional layout or independently derived linear-response route; no silent gap remapping | Incomplete |
| Numerical reliability | Registered 1% target met by evidence covering all relevant contributions; independent formulation/analytic checks; held-out controls | Incomplete; imposed-gap grid diagnostics are not this evidence |
| Physical interpretation | Reference with matched conventions/approximations and sample conditions; uncertainty/mismatch explained; no tuned normalization | Incomplete |
| Laptop accessibility | Fresh accepted-result wall/memory/storage/setup costs, reuse boundaries and failures, usable resource limits | Fresh source-build and8.05K full-residual guarded wall/RSS recorded; whole accepted-response setup/runtime/storage and energy costs remain open |
| Scientific decision | Report distinguishability or lack of it under the accepted uncertainty budget and its validation domain | Not achieved |
| Public reproduction | Runnable source/input procedure, tests, figures, environment and verified public artifacts | Partial; earlier diagnostic path only |

The active goal remains incomplete while any necessary gate is missing. A source
build, a passing fixture, public documentation or an honest negative checkpoint
is progress, not a replacement for the requested physical result.
