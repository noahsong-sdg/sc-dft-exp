# Conservative-factor probe001: provenance rejection, no numerical result

Public admission4b5faa4 followed successful exact-source CI46360889400 for
af7a70bae0312c8c7023ff897b458d1fce6ec6cd. Session61505 is terminal, exit1.
The fresh root contains the unchanged executed recipe and failure console.
`coarse_factor_material001_failure.json` records their identities and outcome.
No result JSON, factor scan, interval proof, new kernel or full run was produced.
The failure occurred in an explicit provenance check before the full C/Q scan.
Wall time and RSS were not serialized before failure; those costs are unknown,
not zero. This saved-analysis overhead is separate from the native ledger.

## Verified cause and execution path

The planned recipe mirrored the new stream owner's N-input check. Both required
chosen block inverse identities in `N_report.inputs`. Inspection of the frozen
producer in `ALL_ROUNDING_N_RESULT001.md` and `all_rounding_N001_result.json`
shows the actual structure: top-level inputs bind U, C, D0 and the accepted
resolvent manifest/result; each block's own `inputs` binds its archived matrix
and chosen inverse. The reader looked in the wrong level of the report.

In plain terms, the evidence existed, but the new code searched the wrong
part of the document. Earlier lifecycle tests mocked parent reconstruction;
they covered stale and interrupted runs without exercising this real report
schema. The rejection was therefore a consumer bug, not evidence of a changed
scientific factor or a failed arithmetic enclosure. The width/cost question
remains unanswered.

## Small correction and verification boundary

`joint_proof_stream.N_context` checks the three top-level factor identities and
the exact accepted resolvent manifest/result. It then requires exactly two
ordered blocks with matching state counts and verifies the actual matrix and
chosen inverse identities in each block's inputs. The stream owner calls this
at its existing admission boundary. Historical reports and numerical formulas
remain unchanged.

This keeps one explicit producer/consumer contract. Rewriting frozen evidence
would invalidate historical identity chains; a permissive missing-provenance
fallback would weaken the scientific requirement. Reading the existing nested
evidence is the smallest fix that preserves both reproducibility and rejection
of stale or mismatched factors.

The regression uses the frozen nested layout with no inverse at top level.
It accepts that layout and rejects a missing accepted parent, changed inverse,
swapped output blocks and missing matrix. A direct preflight of the actual
frozen report also passes after the fix; this checks provenance only and does
not run the complete proof or establish a norm. Adjacent source-record and
curvature-state checks remain in the ten-test focused suite.

No automatic retry is authorized. A new versioned pilot root, corrected recipe,
public prospective admission and exact corrected-source successful CI precede
any next saved-data attempt. The failed001 root/admission stay preserved.
No native sweep/proof guard or cap increase: native total36004.44660149794s,
cap36500s; historical total separate. Brave/Docker/OrbStack and unrelated
processes untouched. Full scientific goal remains incomplete.

## Exact final checks

`python3.13 -m unittest discover -s research -p test_joint_proof_stream.py`: ten
tests PASS in1.349s. `python3.13 research/macos_research_checks_v2.py`: all1,025
tests PASS in249.817s. All704 research Python files passed
`py_compile(doraise=True)`; `moment_refinement.py` exited0; `git diff --check`
passed. No separate typecheck configured. New corrected-source public CI follows
publication; the earlier af7a70b/4b5faa4 successes do not qualify the new bytes.
No further numerical/source edits followed the final gate.

Future saved attempts should also use an outer `/usr/bin/time -l` measurement
so terminal wall/RSS evidence survives a failure before result serialization.
That measurement was absent from001 and no cost is reconstructed retroactively.
