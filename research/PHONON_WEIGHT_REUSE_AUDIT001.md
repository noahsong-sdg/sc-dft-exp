# Exact phonon-weight reuse audit001

Status: metadata opportunity identified; no cache implemented or speedup accepted.
The scientific response goal remains open.

## Owning execution path and cause

`selected_field_row.f90:evaluate_row` visits all partners in order. For bands6–7
it evaluates native Zweight and Kweight for each of three phonon frequencies,
then performs the original weighted additions. Repeated partner energies and
frequencies produce identical function arguments. The functions depend on beta,
the three real arguments, scdft_kernel and zero_kelvin. The coupling and partner
weight affect the surrounding sums, not these function values. In plain terms,
the same expensive scalar answers are calculated repeatedly even though their
multipliers differ.

The accepted selected-field16-evaluation payload contains2,671,296 calls to each
function but55,280 distinct exact `(abs(x),abs(xp),omega)` tuples at fixed beta
and native flags. The ratio48.323 is an ideal unbounded call-count reduction,
**not measured runtime acceleration**. Each row contains166,956 calls and only
5,632–6,497 distinct partner-energy/frequency pairs. All inspected frequencies
were finite and positive; all energies finite. No approximate binning was used.
[Counts and input identities](phonon_weight_repetition001.json).
Inputs were validated against the accepted parent closure before and after the
metadata audit; the count itself took0.924s, outside the guarded solver ledger.
No new kernel, gap, equilibrium or response calculation ran.

## Temperature boundary

Native `sctk_kernel_weight.f90:calc_Zsf` and `calc_Kel` use energy arguments and
mf/nmf/wmf/nci (plus emin for calc_Zsf), with no beta dependence. Native mf/wmf
initialization and `energy_grid` also have no beta dependence. Thus the unscaled
Coulomb component can be shared only with identical geometry, bands, quadrature
and screened inputs. The phonon weights explicitly depend on beta. Total Z,
the normalized pairing operator, occupations and Jacobian cannot be shared by
relabeling an8.05K artifact as2K or4K. Existing checkpoint readers correctly
compare beta bitwise. Current saved Z contains the total, not separate channels.

Existing zsf_workspace already caches the calc_Zsf basis. Repeating that work
would not address the remaining phonon evaluations.

## Smallest next experiment

Add a separate serial bounded cache helper; leave frozen qualified sources
unchanged. Use exact bitwise argument keys and explicit beta/kernel/zero_kelvin
context. Preserve native cold evaluations and all surrounding multiplication and
summation order. A65,536-entry direct-mapped table holding three64-bit arguments,
two results and validity needs approximately3MiB. Collisions replace entries,
never approximate values. Actual hit rate must be measured: the ideal count
above does not include capacity or collisions.

Before any material use, compare cold/warm native values bitwise, including
small/zero energy, saturation boundaries, changed beta and both global flags;
exercise collisions and verify the allocation bound. Then replay the frozen
selected material rows, requiring bitwise Z/image/map agreement, and time
matched baseline/cache runs. Record hit/miss counts, complete runtime and peak
RSS. Reject the optimization if it fails equality or does not improve measured
cost. Do not project selected-row speedup directly onto full Z or response.

The existing full Z took roughly2,000 guarded seconds. Only733.79seconds remain
in the currently admitted26,100second campaign tranche. A new full-temperature
study requires a measured forecast and explicit admission under the existing
conditional resource policy; this audit does not admit it.
