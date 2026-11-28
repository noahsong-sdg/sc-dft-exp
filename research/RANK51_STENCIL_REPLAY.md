# Same-gap, same-support stencil diagnostic

Rank51response changes only3–4ppm from rank38 but its two quadratures disagree
by2.737%. Before spending more native compute, use existing32-grid second- and
fourth-order velocity caches to isolate stencil sensitivity of that same gap.
This is not the already published imposed1.5meV-gap comparison.

## Input evidence before outcomes

Strict assignment readback against fresh-gap-init001 passes for public32second
and fourth caches. It fails shape matching for both48/64fourth and64second
caches: no direct gap reuse there. All cases and hashes are preserved in
rank51_derivative_cache_mapping001.json. No interpolation/tolerance relaxation.

The original second-order moment cache and public-capacity32 baseline have
bitwise equal raw/averaged payloads and headers, plus assignment payload.
The prospective manifest binds both copies. Between originalsecond andfourth32,
raw/averaged xi0/dx0/DOS/curvature are bitwise equal. Assigned energies, weights,
curvature and band/cell indices are also equal; see
rank51_stencil_input_invariants001.json. Only velocity derivatives and their
first/second moments change. The rank51gap is unchanged, including its native
single-state branch; its response need not be unchanged when velocity changes.

## Traced reader issue and smallest versioned fix

The frozen anisotropic_moment_analysis.py hardcodes results/moment for both
receipt and console. Public fourth-order native runs use results/response.
Thus staging the strict historical reader cannot consume this valid context.
In plain terms it looks in the wrong run-label folder. Do not copy receipts,
relabel the historical native run or edit a source pinned by accepted results.

anisotropic_moment_analysis_v2.py retains that numerical body and imports the
same pure numerical/schema functions; it accepts an explicit moment/response
label, defaultresponse, with no fallback search. Its CLI exposes the label.
This versioned125line reader is chosen to preserve historical source hashes
and scientific behavior while binding the right receipt/log; a broad producer
or schema migration would add unrelated work. Tests use actual persisted file
schemas, exercise the single-state branch, compare both labels against the
legacy numerical result, and reject missing/wrong/failed receipts, changed
inputs and invalid/path-traversal labels. Numerical body text was compared
against the original after substituting only the receipt/log paths.

## Prospective fourth001

Use the v2reader on the existing public-fourth-response32 cache, unchanged
rank51candidate and fresh-init geometry.1867pins,60seconds/quiet120/3GiB,
job-only idle-sleep prevention. No kernel or new native executable. Staging
5.438248832710087s is separate workflow cost; an earlier staging attempt failed
on the hardcoded receipt folder before outputs existed, prompting the fix.

Compare to rank51_response_replay001_result.json: each combined response,
signed stencil-relative change, grid spread relative to the mean, and averaging
bound. Accept no continuum1%certificate from stencil agreement; a large change
falsifies adequacy of this discretization for a1%claim. The old full48/tiny-Q
approximation remains diagnostic. No mass fitting or physical length accepted.

Chargebefore25110.70120195983s/25200,remaining89.29879804017037s. Only60s
analysis admitted; worst leaves29.29879804017037s. No retry, kernel pass, solver
pilot or budget expansion. Require final full source gate before launch.

## Verification qualification

Focused actual-file/numerical10testsPASS.066s;364Python compilePASS;
moment_refinement exit0. First full local376suite failed one unchanged native
fixture (108.557s), and narrow3test rerun failed a different subcase (6.207s).
macOS crash record identifies code-signature rejection; see
MACOS_FIXTURE_SIGNATURE_FINDING.md. No newreader numerical test failed.
Require complete public Linux CI before launch, reporting local full-suite
failures separately. No full Mac suite success is claimed.

Final qualification: the second full Mac run376testsPASS88.773s; no source
changes between failed and passing runs. The earlier signature failures remain
in the record. Public sourcef236073 CI46198561738PASS (complete Linux suite
and moment replay).364Python compilePASS; source body comparison and focused
10Mac testsPASS. All required gates for this reader now pass; admit the staged
saved-cache analysis only.
