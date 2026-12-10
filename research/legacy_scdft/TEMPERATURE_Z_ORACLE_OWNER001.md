# Completed2K Z oracle ownership/readback — source ready, not run

The new native source requires an owner compatible with the accepted temperature
segment chain. The old portable_z_oracle.py expects older zsweep/guard records
and hardcoded8.05K metadata. Reusing that certificate would test the wrong
problem. A separate temperature_z_oracle_run.py binds accepted complete2K
source/pins to a fresh ten-object native build and exact original control/input.
Existing generic accepted() supplies terminal receipt/hash/closure checks.
No frozen historical owner or native source changed.

Independent Python readback decodes the pinned original native geometry and
selects first/last/first-positive-weight Fermi points on both grids. It checks
all six sample indices/labels/xi/dk, expected and actual payload halves, full-Z
export/checkpoint bytes and physical metadata, native beta/context/terminal
markers, output identities and unchanged source manifest/pins. Geometry parsing
is bounded to the6.52MB native initialization; no large coefficient copies.
A future recorded result must pass terminal generic accepted() before use.
No gap or response qualification follows from these six sampled full sums.

This preserves the existing independent uncached arithmetic and strict2K domain,
without widening the old certificate to new temperatures or adding a fallback.
Adjacent invariants reviewed: fresh build root/object closure, predecessor
completion/context, copied input bytes, original geometry pin membership,
whole-array export equality, sample selection from geometry rather than output
claims, native Fermi-average checks and terminal guard ownership.

Three readback testsPASS0.047s cover valid selection; wrong sample/value;
stale8.05K beta/context; incomplete checkpoint; changed export/metadata;
wrong geometry shape and foreign process owner. An initial stale-beta test
failed because its mutation used a different float spelling and changed no
bytes; the fixture now uses the actual saved spelling and asserts every
corruption differs before testing rejection. No material job failed or retried.
Full467testsPASS78.147s;444PythoncompilePASS;moment_refinement exit0;
diffcheckPASS; fresh ten-object native buildPASS2.080755124799907s. No separate
configured typecheck. Tests/build preparation outside guarded native ledger.

On actual pinned geometry, all six independent sample locations, labels and
xi/dk bytes reproduce the old native freeze_samples output exactly. This is a
layout cross-check, not a2K sum certificate or reuse of old Z. Source gate and
hashes: [machine evidence](temperature_z_oracle_owner_gate001.json).
[Prospective runtime protocol](TEMPERATURE_Z_ORACLE_PROTOCOL001.md) requires
complete accepted2K Z, public source CI and a fresh public pinned manifest.
No oracle material run has occurred. Guarded campaign total25955.82085233353s/
cap27900; remaining1944.1791476664694s after sweep segment005. No livejob.
