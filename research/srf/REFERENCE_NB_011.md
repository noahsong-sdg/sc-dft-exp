# Bare-Nb reference pilot 011 — incomplete gate

## Decision

Continue only with the missing finite-wave reference control before claiming a qualified stack enhancement. No scientific job remains running. The existing ~11.60% selected stack/bulk-coating separation is unchanged; this pilot does not certify it. The original validated goal remains unfinished.

## Verified numerical observations

At T/Tc=0.2, kappa_GL=0.7 (kappa0=0.7310923628), 64 spatial cells over 8 xi0 with grading2, 16×16 angles and64 Matsubara terms, the retained bare-Nb state was interpolated only as an initial guess and re-solved self-consistently. Zero-wave determinant signs change from positive at Qs=1.5125 to negative at1.51875. Their fields are respectively1.37591176165 and1.37591681390 Bc(0), or1.43803470628 and1.43803998664 Bc(T). Equilibrium Bc(T)/Bc(0)=0.956800107564 from the independent real-energy condensation-energy calculation. Nonlinear residuals at these states are3.59e-9 and2.46e-10.

These field endpoints do **not** bracket the maximum field: a zero-wave crossing occurs at a turning point. Determinant signs alone neither establish positive definiteness nor exclude missed/even crossings. No finite-wave evaluation completed. The205-second alarm interrupted the first finite-wave control after207.422s; the receipt retains every completed state and mode. This is an incomplete control, not a passing reference test.

## Independent primary reference and conventions

[Kubo, arXiv2606.10420v3](https://arxiv.org/html/2606.10420v3), Figure2(a), plots Bsh(T)/Bc(T), not Bsh/Bc(0). The PDF page3 was rendered with pdftoppm and visually inspected: the T/Tc=.2, kappa_GL=.7 point is on the approximate1.44 scale. Our1.438 result is consistent with that plotted scale; no numerical table was extracted and no subpercent agreement or error bound follows. The figure labels rounded kappa0=.732; this is not an exact parameter identity to our convention. The paper reports no earlier finite-wave instability in its tested low-kappa regime; our corresponding check remains unfinished. Headline approximations treating Bc(T) as Bc(0) are unsuitable as precise acceptance targets.

The reference is clean, spherical, weak-coupling equilibrium Meissner stability, not an RF loss or realistic dirty/strong-coupling material prediction. A mismatch in current normalization, mode sector or boundary conventions could still invalidate interpretation. The existing independent near-Tc and normal-state controls remain useful but do not replace this low-temperature gate.

## Cost and shortest next test

Actual runner207.422s; external wall207.60s, peak RSS195,788,800 bytes (~186.72MiB), zero swaps. Compilation is included. The saved receipt is small and no installation was required. Preserve Brave, Docker and unrelated workloads. Charge228s including20s development/test allowance: phase1193/1200s,7s remain; the older5s remainder stays separate. Cumulative native charge45672.9638246228s. No further scientific job fits this remainder.

The cheapest decisive next computation is to reuse the saved Qs1.5125 profile and evaluate a small finite-wave set before further root refinement. Its cost is not yet tightly measured; this pilot provides no basis for a full-goal completion estimate. If a finite wave appears earlier, inspect spatial/angular convergence and operator conventions before interpreting any stack enhancement. If sampled signs agree, finish matched resolution/reference controls; sampled modes still do not prove global stability.

## Code and verification

The runner saves converged states before mode calculations and rejects existing output. A regression exposed that importing bcs_reference before the existing-output check masked that check in a minimal replay directory. Moving only that helper import after the check is the smallest fix; changing dependency packaging would broaden scope unnecessarily. Numerical kernels and public physical behavior are unchanged. The receipt hashes the executed version; nb_reference_011_executed.py.txt preserves those exact bytes, while the executable runner includes the subsequent import-order fix. Both failed and retry test logs are retained. Full source checks are recorded after public CI completes.


Final source gate: [GitHub CI](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46540177772) passed at f7cf1f3: 1194 tests in 178.422s. Required native compiler checks and committed moment replay passed. Local initial12-test run:11passed/1failed (import ordering); focused stale-receipt retry1passed in2.319s. Byte compilation and git diff --check passed. No separate typecheck target. Code verification does not qualify the unfinished physical reference.
