# 2 K reduced nonlinear candidate002

Both fixed starting amplitudes converged to the same positive reduced gap.
This qualifies a candidate for a full native residual check, not a converged
full-space equilibrium gap, conditioning bound or superconducting response.

Source0c3c34f and CI46232470558PASS; prospective manifest/admission published
5917c7b before launch. Corrected whitespace reader only; failed001 preserved
and charged. No numerical tolerance, amplitude or iteration changes.

| Initial scale | Newton steps | Coefficient residual | Fermi means (meV) |
|---|---:|---:|---|
| 1 meV | 4 | 1.5612511283791264e-16 | 1.1144167109076017, 1.1119961856316598 |
| 2 meV | 5 | 5.179884299266746e-15 | 1.114416710908851, 1.111996185632908 |

Minimum positive-weight Fermi gap0.8574220745704102meV; relative cross-start
maximum gap spread1.1376826143787557e-12, below registered1e-8.
Independent Python readback recomputed both initial projections, coefficient
nonlinear equations, Uc reconstruction, Fermi metrics, support and agreement.
2241closurepins accepted; terminal guard and unchanged inputs PASS.
These checks do not apply the full native kernel to the candidate.

Guarded wall28.32618866721168s; peak individual181665792B and sampled group
209895424B (200.17MiB). Single-thread saved-array solve; no native kernel init.
Post-guard independent readback6.323082374874502s/52756480B is additional.
New campaign charged28849.999364458807s/cap30000s; remaining1150.000635541193s.
Historical11357.646588s remains separate. No whole-workflow memory/cost claim.

Unchanged source gate:516testsPASS97.409s;462PythoncompilePASS;moment replay
PASS;fresh2objectbuildPASS0.758815416s; public CI PASS. This publication changes
records only; git diff --check required. All source/runtime manifests preserved.

Next: source-versioned2K full residual, bounded memory and ordered checkpoints,
independent nonlinear occupations and selected complete kernel sums. No runtime
admission, cap increase, 4 K work or response acceptance follows from this result.
Machine record: temperature_candidate002_result.json.
