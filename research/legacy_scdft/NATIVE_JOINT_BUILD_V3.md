# Fresh native joint build v3 owner

## Root cause and execution path

The version3producer is fixture-qualified, but the accepted material executable
was compiled with the v2driver and summarycollector. A new material manifest
cannot relabel that executable as joint-capable. The owning path is inverse
parent closure -> configured public QE/reference libraries -> fresh makeplan ->
19custom source compiles -> executable/cache qualification -> immutable build
result. Updating only the later material control would leave the wrong program.

In simple terms, a new driver file does not change an already-built executable.
The smallest coherent fix is a versioned build owner selecting cross-v3,
temperature_cross_projection_native_v3.mk, cross_projection_joint.f90 and
cross_projection_native_pass_v3.f90. Historical v2sources/receipts remain exact.
No shared build abstraction or fallback to old executables is added. The owner
retains the matched inverse parent, same configured absolute compilers, explicit
source/archive pins, strict arithmetic flags and source-only custom closure.

The exact19object makeplan must match console and selected source/object map;
no duplicate/legacy objects, unknown commands, missing reference archives,
Accelerate/framework or fast-math/FMA flags pass. Fresh output root rejects old
objects/modules/executables before building.902cachechecks must pass. Parent,
source, configured tool, library and manifest identities are rechecked after
compilation before publishing a build report. This is a source/build proof,
not material runtime, full operator or physical response qualification.

## Verification and resources

6focused tests PASS0.135s. Actual make-n mapping agrees with all19selected
objects; the joint collector precedes v3driver. Tests reject v2phase/driver and
old summary, legacy/duplicate objects, changed archives/sources, missing flags,
changed console,901cachechecks, widened guard, stale outputs and incorrect
parent temperature. Failed checks do not publish a build result. Compiler
execution is isolated in these owner tests; previous driver fixtures compile
and execute the actual new Fortran path with unequal blocks/tail controls.

Final repository gate follows. No actual material build has been admitted by
this source change. An eventual fresh build uses the existing60s guard,
120continuous normal-pressure seconds and3GiBgroup cap, and must charge the
whole guard including a failed attempt. Native accounting remains
35992.47109883124s/cap36500,507.528901sheadroom; no cap increase/paid compute/
Brave/Docker/OrbStack action. Source CI must be exact and green before native
build execution. Publish the fresh manifest/admission before launch.

Then independently recheck the persisted build output, bind a versioned full
material launcher/readback to the accepted executable, preserve first64kernel
controls and qualify complete H/G/p/squares. Cost/value admission precedes a
full sweep or campaign-ceiling extension. Full conditioning, observable,
4K/grid/reference/1%uncertainty and cold-start goal remain incomplete.

## Final source gate

macos_research_checks_v2.py984testsPASS192.454s, including all6new build-owner
tests and compiled native driver fixtures.687Python sources compiled with
py_compile(doraise=True); moment_refinement.py exit0; git diff --check PASS.
Native producer source CI46336315124 was still running at the last observation;
verify it and this build-owner source CI green before a material build. No
actual native build or material run is accepted by this source publication.
