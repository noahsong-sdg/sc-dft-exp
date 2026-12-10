# Actual2K same-state velocity sensitivity001

The finer64 fourth-order velocity cache changes the actual2K response by
+8.476%relative to the original32 second-order velocity. The temperature-bound
rank58 gap, energies, weights, DOS, curvature, cell/band layout and symmetry
remain fixed. This is measured2K sensitivity, not an imported8.05K percentage,
physical stiffness or a derivative-continuum error bound.

| Code-unit diagnostic | Grid1 | Grid2 |
|---|---:|---:|
| Original32 second-order response |0.008147144891834011|0.008145565267962675|
| Finer64 fourth-order velocity on original32 nodes |0.008837701950816316|0.00883598518129944|
| Relative change |+8.47606208249%|+8.47602211294%|
| Refined omitted-support absolute upper |2.8998126121753055e-6|3.687348684870716e-6|

Paired-grid spread is0.019427406449404696%of the mean, versus0.019390560021550945%
before. This small correlated-grid spread coexists with the much larger velocity
sensitivity. Therefore it cannot establish the registered1%numerical accuracy.
The finer value is not declared the true answer: comparing different stencil
order AND spacing does not bound either one's continuum error. Next use the
existing32fourth-order cache to separate order from spacing at the ACTUAL2K
gap; no new electronic-band or native-kernel run is needed for that comparison.

[Result](velocity_2k001_result.json) contains guarded numerical JSON, exact
state/context hashes, full saved replay and both comparisons. [Validation](velocity_2k001_validation.json)
binds it to the original guarded JSON and independently checks reported changes
and outward support endpoints. The prior accepted native parent establishes
unchanged support/DOS/curvature/symmetries and only changed velocities. Its
single-state derivatives also change consistently; they are not held at old
velocity numbers. Native constant-gap controls replay with max error2.9837e-16.
All134807active2K states match their own beta78943.75620101669; no temperature,
Z, gap or geometry interpolation/substitution.

Fresh omitted-support sums use the accepted uniform-in-missing-gap theorem
on the REFINED moments. They are below0.032812%/0.041732%of the observed refined
responses (percent displays rounded up). These are exact STORED-functional
support enclosures, not raw moment construction, transcendental evaluation,
actual gap error, physical vertices or complete uncertainty budgets. Both
cached-band single-cell counts remain0; separate native other-band branches
remain12288per grid. No gap values are assigned on missing support.

## Verification, ownership and cost

Preflight verifies3670original2K,2548native-refinement and35scientific-cache pins,
exact geometry/assignment and compact state. Successful6.784084666s/128565248B;
first temporary preflight compared two active counts to a three-field padded
shape and stopped BEFORE output/guard. It was corrected to counts+[max(counts)];
failed preflight cost is additional and not fully timed. No runtime input changed.
Staging4702pins7.900973459s/31506432B. Runtime sources match qualifiedfdf992e:
CI46420431136SUCCESS1084tests192.002s/9platform skips/all3new ran/momentPASS;
local1084tests242.042s/no skips/733compile/moment/diffPASS. No separate typecheck.
No production code changes for this replay, so no repeated full source gate.

Public prospective admission/manifest bytes verified atcccdc201de2f50eb470df94decc1a2350ec6b65d
before launch66875. All three original public fenced recipes also match copied
files at08ee764. One20s guard after120continuous normal-pressure seconds.
GuardPASS0.9132909583859146s, individual170426368B(~162.53MiB). Sampled group
1114112B misses the short child's peak and is NOT the simultaneous group maximum.
Independent full persisted replay plus support sums9.548150209s internally,
9.61s externally/173752320B(~165.70MiB). Additional metadata validation cost is
recorded separately; tests/CI/preflight/staging/quiet/source/model/publication
are extra actual workflow costs, not zero or included in the guarded receipt.

macOScaffeinate execs guard in the Popen PID and forks an assertion child. The
one-off launch labelled the Popen PID as caffeinate and initially matched its
argument string as a candidate numerical child before recording the real child.
Preserve original log/observations. Liveps verified launcher34084->guard34428
and guard34428->caffeinate34429; actual numerical child38180 was subsequently
observed. Public [qualified ownership/account recipe](VELOCITY_2K_OWNERSHIP001.md)
corrects accounting roles without editing runtime inputs/recipes. Its bytes,
owner snapshot and exact concrete substitute were downloaded/verified atdf9002e
BEFORE account execution. Original uniqueness-rejecting account recipe was not
run. All four ACTUAL PIDs are gone; same launch handle is terminal0. A future
launcher should start the guard directly and attach scoped caffeinate-i-w to
its known PID, rather than assume Popen's caffeinate role or match argument
substrings. This is a bookkeeping correction, not a scientific run repeated.

All344terminal receipts reconcile. Whole guard charged and published at08ee764
BEFORE numerical stdout/readback. New41426.57375133131/cap42000, historical
11357.646588291973 separate, combined52784.22033962328, remaining573.426248668693s.
All4702pins unchanged before/after acceptance; original guard JSON equals complete
saved replay exactly. Raw/receipt/watch identities and original cache receipt
remain distinct. No new kernels, cap increase, retry or unrelated process changes.
Brave/Docker/OrbStack were untouched.

The scientific goal remains incomplete: derivative/grid reliability, conditioned
equilibrium/current functional and vertex assumptions,4K, matched reference,
scientific distinguishability and rights-cleared public cold start remain open.
