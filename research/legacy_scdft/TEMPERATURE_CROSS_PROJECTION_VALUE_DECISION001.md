# Decision: one saved-kernel layout benchmark before new H kernels

Current block correction needs H=C D A, not old P. Before regenerating kernels,
test only a rank-major test-factor layout using the same pinned reference BLAS.
The old measured full-pass contraction CPU242s is a substantial fraction of its
713.84s guard time; kernel CPU443s remains even if contraction becomes cheap.
Current709.28s headroom is insufficient for the previously qualified full-pass
forecast. No full H pass or cap increase follows from this benchmark.

Choose one fresh90s total compile/run/readback, saved first64-row real kernel
planes,2K/rank58 matched C/D/state,8 ordered repeats per implementation. Exact
source CI and public manifest/admission precede launch. Independent full output
comparison,18 original-oriented coefficient controls, deterministic repeats,
state/context/closure and terminal source/receipt checks are required.

If the candidate is not materially faster, do not adopt it or regenerate H
kernels on a speedup premise. If faster, assess a new full-path forecast and
whether the completed H would buy a decisive error-bound test; selected tiles
alone cannot establish either. No approximate compression, new tolerance,
reciprocity assumption, extra threads or vendor BLAS substitution is involved.

Before35790.71774099892s/cap36500 leaves709.282259001076s. Worst90s gives
35880.71774099892s and619.282259001076s remaining. Historical11357.646588s
separate;entire guard including comparison/failure is charged. No automatic
retry/resume/extension. Preparation/tests/postprocessing/model/publication/quiet
costs additional. One owned heavy job or quiet watcher,120continuous normal
pressure seconds,3GiB RSS/workspace,one-thread BLAS/OpenMP,scoped caffeinate,
unchanged disk/file/log stops. Brave/Docker/OrbStack/unrelated jobs untouched.
This decision admits preparation, not launch. Scientific goal remains incomplete.
