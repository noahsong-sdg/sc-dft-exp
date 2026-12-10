# Fixed32-direction inverse family: Frobenius certificate excluded

The qualified saved-data audit and separate exact scalar replay agree: every B=I+ZKZᵀ in the declared fixed32-direction family has squared Frobenius defect at least **18.152465316541278**, above the required one. Stop this family's Frobenius-certificate attempt; do not spend time fitting K in the hope that it will remove this obstruction.

## Evidence and derivation

The accepted complete moment result covers all134807columns/528tiles/33792exact controls and both persisted rechecks. The audit rechecked its standard3779-pin accepted closure and reconstructed the selected transforms and actual Gram lower from the original parents. All input pins match before/after. Exact qualified helper source815af9c4ae2bcb35d2a71004dbf07f94623edde3 passed [CI46402074973](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46402074973):1070tests162.965s/9platform skips, all four new tests ran/pass, momentPASS. Local1070tests232.598s/no skips,723compile doraise/moment/diffPASS; no separate typecheck. Public prospective recipe/manifest and accepted result bytes were downloaded and matched before execution atb73587d110293e2e18958be19d2a19c00e503bed.

For L=AD and P=ZH⁻¹Zᵀ, H=ZᵀZ, (I-P)(I-B(I-L))=(I-P)L. Thus every candidate has squared Frobenius defect at least R-tr(H⁻¹C), where R=||L||F²,C=(ZᵀL)(ZᵀL)ᵀ. Using qualified H>=aI>0 and C>=0 gives the conservative lower R_lower-tr(C)_upper/a_lower. This uses the actual Gram, without exact whitening or a commutation assumption.

Inputs: R in[84.78013613140422, 84.7801361342188]; trace(C) upper66.62765517132476; a=0.9999997652095893. The result JSON records exact numerator/denominator for the trace and lower bound. Separate replay reconstructs these from the public accepted full C/R data and binary64 Gram lower, verifies the exact integer comparison numerator>=denominator, and checks outward float bounds and result hashes.

## What this does and does not settle

This is a mathematical obstruction to the Frobenius certificate for THIS FIXED selected basis, not merely a loose upper bound that coefficient optimization can tighten. It does not prove an operator norm at least one, exclude an equilibrium, or invalidate every inverse/basis. The helper's scope regression explicitly has squared Frobenius obstruction1.125 while operator norm is0.75<1.

The selected basis was constructed from leading16directions per side. The accepted original Gram calculation has absolute radii up to3.34e-10 and currently supports only the selected candidates already tested. Before commissioning larger moment passes, the next cheap question is which additional selected directions can be positively certified from those existing original Gram intervals. If larger candidates are not viable, measure whether a more accurate Gram arithmetic path would resolve its numerical enclosure rather than assuming that the stored factor is singular. No larger basis, new moments, cap increase or producer retry is admitted by this result. A larger basis and a spectral/weighted route are distinct candidates requiring their own evidence and cost decisions.

No inverse was adopted, no equilibrium-error radius was certified, and no current/functional/temperature/grid/reference/one-percent uncertainty or rights-cleared public cold-start gate is closed. The physical campaign remains incomplete.

## Laptop cost and exact artifacts

Audit terminal0:72.86855208268389s internal/72.95s outer,81543168B peak RSS (~77.77MiB). Separate scalar replay0.0041991667822003365s/28344320B. These are additional UNGUARDED saved analyses, no kernels or new guard allocation. All model/planning/tests/CI/publication/quiet costs are also additional, not zero. Guard ledger40794.46045278991/cap41000 unchanged; remaining205.5395472100936s. Brave/Docker/OrbStack and unrelated processes left alone.

[Audit result](inverse_irreducible_floor001_result.json), [independent validation](inverse_irreducible_floor001_validation.json), [prospective recipe/manifest](INVERSE_IRREDUCIBLE_FLOOR_ADMISSION001.md), [analysis manifest](inverse_irreducible_floor001_analysis_manifest.json), [complete moments](INVERSE_MOMENT_FULL_RESULT001.md), [method/control derivation](INVERSE_IRREDUCIBLE_FLOOR001.md).
