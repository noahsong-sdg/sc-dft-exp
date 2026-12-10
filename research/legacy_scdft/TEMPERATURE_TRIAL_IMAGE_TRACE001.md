# Temperature-specific trial images — execution trace, no production admission

Verified source facts for the next dependency after qualified2K Z:

- portable_gap/basis_production_driver.f90 and basis_enrichment_driver.f90
  explicitly set8.05K, allocate16trial columns, compute fresh linear_weights,
  build32-left-row tiles, apply each orientation via DGEMV, retain raw ordered
  image checkpoints, and normalize by1+Z only after the full sweep.
- portable_gap/tc_subspace.f90 writes basis.bin as Q followed by AQ. Its
  continuation reader loads both and correctly rejects a changed beta/context.
  Its max_basis64 can hold51 fresh columns when source='-'. It checks finite
  values and Q orthogonality before Ritz extraction. Never pass an8.05K source
  directory as a2K continuation or copy old AQ with edited metadata.
- The51column source associated with portable_reduced_gap004_manifest.json is
  raw/portable-occupation-prepare-003/basis. Its combined payload110878080B
  contains55439040B of Q then the same amount of old images. Source metadata,
  full-file identity and original geometry must be qualified before extracting
  Q alone as explicitly cross-temperature trial vectors, not an operator.
- reduced_nonlinear_core.f90 solves delta=U*c and
  c=Q^T*occupation_ratio(delta;beta), approximating the fresh linearized operator
  as U*Q^T. occupation_ratio divides the finite-gap thermal factor by the
  same-beta zero-gap factor. Thus fresh zero-gap images are required; old beta,
  occupations, images, eigenvalues or Jacobians cannot be relabeled.
- reduced_nonlinear_driver.f90 separately checks basis/mode beta/context,
  native geometry, positive seed lambda>1 and independent mode residual<=1e-9.
  That seed requirement is a real owning-path dependency; do not silently reuse
  the8.05K selected-mode certificate at2K. Candidate projected residual alone
  never replaces the full native nonlinear residual or conditioning.

Prospective economical hypothesis: rebuild all51trial images together so tile
construction is shared, then assess a fresh mode/candidate and full residual.
Existing production timings cover16columns.51column cost, memory, mode quality,
nonlinear adequacy and needed enrichment are unknown. A bounded representative
pilot and independently reconstructed uncached actions must precede production
admission. Do not multiply old time by51/16 as a measured forecast or assume
that skipping historical enrichment makes the new basis sufficient. Preserve
old source readers and checkpoints; use a separate explicit2K path if admitted.
No2Kgap,4Kproduction, extra compute budget or approximate response is authorized
by this trace. Full-space conditioning and physical1% response remain separate.
