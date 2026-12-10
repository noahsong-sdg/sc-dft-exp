# Kernel cost: reusable serial scratch candidate

The material direct pilot's whole guard30.89s contains only0.454156s timed
kernel CPU and0.203630s projection/summary CPU. Console SCTK total30.32s CPU /
30.57s WALL corroborates substantial work outside those sections, but is not a
phase-by-phase startup profile. Full v4's measured kernel524.91s remains a better
full-run anchor than scaling a short prefix alone. Neither the existing saved
projection boxes nor the new partial64LEFT controls qualify a complete accurate
116-direction projection: the existing full-basis screen shows amplified marginal
uncertainty, while the accurate new controls cover only a prefix.

Actual path: temperature_compact_driver initializes native/QE/interactions and
loads the matched state; direct_projection_native_pass_v1 calls build_tile for
32LEFT states; build_tile expands a symmetry slab as needed, then loops over
every RIGHT state, computes both ordered phonon contributions and a shared
Coulomb contribution. calc_Kel_cached memoizes the Chebyshev table keyed by
abs(x)+abs(xp). On every call, including a cache hit, it still evaluates
Vc1=MATMUL(table,Vc0) followed by DOT_PRODUCT(wmf,Vc1).

The accepted cached_kel.f90 declares Vc1(nmf) and mf1(nmf) as automatic arrays.
The actual accepted direct build's cached_kel.o has two malloc branch relocations
at0x130/0x164 inside calc_Kel_cached (function starts0xc4), and two normal-path
free sites. Historical read-only sample001/002 from an earlier build also show
allocator activity under this function; those short samples do not establish a
current whole-run time fraction. Source/control and object facts, not samples
alone, identify repeated temporary allocation as a concrete remaining cost.

A single full state-pair sweep has66867*67940=4,542,943,980 calls, hence two
unconditional array allocations per Coulomb evaluation are a potentially large
avoidable overhead. This is a source-derived call count, not measured allocation
telemetry. Reusing scratch could help; it is not evidence of a particular speedup.

## Smallest candidate

New portable_gap/cached_kel_workspace_v1.f90 preserves the frozen accepted source.
It moves only the two scratch vectors into private module allocatables, allocated
and resized with the existing frequency/shape context. The function's arithmetic,
cache keys, replacement policy, table, matrix product, final dot product, and
frequency/weight invalidation behavior are unchanged. cache_bytes includes the
extra16*nmf persistent bytes. Existing caches already have mutable serial state;
this does not introduce a concurrent-call contract. The registered driver requires
nproc1. It is not a general thread-safe cache.

In plain terms, the old function requests and releases two small working buffers
billions of times; the candidate reuses them. This preserves the numerical path
rather than reassociating w^T*T*Vc or changing libraries, either of which would
require a different rounding/error qualification. It directly addresses the
observed allocation path with a small, reviewable source change. It adds only a
small bounded persistent workspace and is not a cure for all memory pressure.

Regression:1,708 bitwise output checks against the frozen cache, across seven
changing shapes, same-shape changed frequencies, changed weights/couplings,
repeated keys, actual hash collisions and reset/reuse. The test checks cache-hit
agreement and exact workspace-byte accounting. Focused unittest PASS0.684s.
Both versions are compiled with O2/ffp-contract=off/fcheck=all. A separate same-flag
assembly check with synthetic module interfaces finds two malloc/two free sites
in the old hot function and zero in the candidate. The first extraction included
later context routines and was discarded; final extraction stops at the next
.globl and excludes begin_kel_context. Counts are static sites, not dynamic totals
or a claim about possible allocations inside compiler/library internals.

No new material run, source-built material executable, speedup, full projection,
contraction/root certificate or response is accepted here. The candidate is not
yet selected by a material build. Next require exact-source CI and a prospective
value/budget decision for controlled measurement before changing the accepted
material path. Guarded ledger348/new41661.403493497986s/42000s stays unchanged,
remaining338.59650650201365s; no cap increase or full sweep admitted.

Final local gate: macos_research_checks_v2.py1120testsPASS225.568s; whole225.89s/
185303040B maximumRSS/0swaps. All750research Pythonfiles py_compile(doraise=True)
PASS; moment_refinement.pyPASS; staged diff whitespace PASS. No separate
typecheck configured. Public exact-source CI remains pending publication.
