# Nonlinear candidate001: metadata-reader failure before solving

[Manifest](temperature_candidate001_manifest.json) and admission published at
bbf196b before launch. [Failure record](temperature_candidate001_failure.json)
charges the terminal FAIL; no candidate or accepted readback was produced.

Guard8.555155666545033s, exit1, individual113639424B/group138510336B,
quiet120/hard90s/3GiB; all2212input pins unchanged; watcher terminal failed.
New guarded total28821.673175791595s of30000;remaining1178.326824208405s.
Historical11357.646588s separate. Preserve all failed source/input/raw artifacts.
No automatic retry occurred. Peak precedes solving and is not a measured
complete-candidate memory improvement.

## Verified root cause

The real fresh initialization metadata's fourth line is `' T'`: a leading-space
logical value emitted by the Fortran list-directed writer. The new driver
reads that line as a string and compares it directly with `'T'`. Its error stop
`Candidate initialization convention` occurs there, before old-gap loading or
either Newton solve. The small native fixture used a manually written `'T'`
without the space, so504passing tests did not cover the real serialization.
The independent Python reader already strips whitespace from this line.

In plain terms, the input says true in the format our writer normally uses;
the new reader rejects its padding. This implementation bug does not measure
the nonlinear candidate's convergence, branch or physical quality. The
initialization-true invariant remains appropriate and must stay enforced.

## Reviewable correction and next gate

Preserve the now-pinned failed driver/make/owner/tests unchanged. Add a source
version with only the necessary reader correction and matching source-build
owner paths. Trim surrounding whitespace before comparing the canonical T
flag, consistent with the existing Python reader; keep F and malformed values
rejected. This is smaller than removing the convention check or broadening
the schema to unneeded logical spellings.

First add a regression using a list-directed Fortran logical writer, so the
writer's actual serialization passes the new reader and demonstrably fails
the frozen old reader. Retain normal-root, stale beta/context/control, corrupt
coefficients, old-gap provenance and terminal-withholding controls. Trace the
adjacent metadata dimensions/padding/readback before source/build/full-suite/
compile/moment/diff/CI gates. Any new material attempt needs a fresh root,
explicit prospective corrected-source decision/manifest and publication before
launch; same two amplitudes/tolerances/hard90s, no algorithmic retuning.

No corrected runtime is admitted by this failure report. No full native
residual,2K equilibrium,conditioning,physical response or complete campaign
acceptance follows. The next concrete task is the serialization regression and
small source-versioned fix, not another kernel allocation.
