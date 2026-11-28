# Fixed sixty-column inverse diagnostic

The prior54-column inverse was rejected: its tested complete defect rows all
exceeded1, even though its three selected directions were removed accurately.
The original64-row training spectrum had nine resolved directions under its
original1e-10relative eigenvalue cutoff. Six were omitted from that candidate.
The new training-only preparation completes those six directions, without
changing the cutoff, kernel, state or fresh holdouts.

This distinct native/readback/owner variant appends nine trial/action columns
to the original51, rather than modifying frozen three-column producers. The
control header and exact file sizes reject old three-column data. It retains
the same small solve and streamed coefficient/row diagnostic, with no new kernel
sweep. This is the smallest coherent extension: rerunning the whole solver or
forming a dense134807-square Jacobian is unnecessary for this gate.

Qplus=[Q,trial9], Uplus=[U,Atrial9], Pplus=[P;extraP9];
M=I-Qplus^T D Uplus, W=M^{-1}, C=W(Pplus-Qplus^T).
With B=I+Uplus W Qplus^T D and J=I-AD,
I-BJ=(A+Uplus C)D, for this fixed finite operator.
The reader separately checks every3600small matrix entry with scalar math.fsum,
both inverse products, singular-value Frobenius identity, sampled C entries,
and every element/norm of nine saved complete defect rows. It also requires
original training baseline norms to agree with the frozen predecessor.

Training rows1/32/64; fresh heldouts left66/16717/50150 and right2/16985/50955
were registered before the new actions or candidate. Any tested complete row
>=1 rejects this candidate for unweighted infinity contraction; no full sweep
then. A sampled pass alone cannot certify a full-space norm, outward arithmetic,
gap radius or physical superconducting response. Never tune directions/cutoff
on these heldouts or relabel them untouched after viewing them.

Native toy fixtures form B explicitly then I-BJ, independently of the row
identity. They compare both baseline/enriched rows and small matrices, and
reject corrupted outputs, old header, truncated old3-column trials, trailing
controls and stale owner outputs/inputs. No full material admission yet; the
complete nine-input A/P pass and source gate must first be accepted.

## Prospective material001 only

Complete nine-input A/P parent is now accepted:507.71250912500545s/997.31MiB,
1962closure pins,81action/81bilinear controls. Source449248e CI46152668968PASS.
New diagnostic0011966pins,240s/quiet120/3GiB, fresh standalone compiler/native
run/readback only, no kernel regeneration. Prior54diagnostic30.27s/312.83MiB;
60-column actual runtime/RSS unmeasured. Charged23143.187411254123s/25200 leaves
2056.812588745877s; worst240 leaves1816.812588745877s. Parentstage4.621996500063688s
separate workflow cost. Stop on guard/provenance/numeric failure; no automatic
retry, fullnorm sweep, inverse adoption or budget expansion. Brave/other study
untouched. Fixed pass/rejection rules above remain unchanged.

Source final gate:340testsPASS58.871s including native fixture builds;323Python
sources compilePASS; moment_refinement exit0; git diff --check PASS. No separate
configured typecheck.

## Material001 accepted as arithmetic; candidate rejected

TerminalPASS34.69732995843515s/350666752B (~334.42MiB),1966staged/1982closure
pins, exact guard receipt/watcher/manifest/output hashes checked. Sourcec383d27
CI46153768533PASS. Every3600Mentry, both inverse products,360sampledCcomponents
and every element/norm of nine saved complete rows PASS. Merror8.304468224196171e-14,
inverseerror1.8223030044823283e-13, Cerror1.249000902703301e-16, rowerror
3.122502256758253e-17. Small singular ratio2349.238100378954 is not a full-space
condition estimate. [Result](resolved_inverse001_result.json).

| Global row | Set | Original51 defect | New60 defect |
|---|---|---:|---:|
| 1 | training | 272.463383305 | 24.6402012889 |
| 32 | training | 205.75858845 | 18.6549040912 |
| 64 | training | 123.741233289 | 11.1934359801 |
| 66 | held out | 170.202905244 | 15.4022036009 |
| 16717 | held out | 247.834121128 | 22.7827064637 |
| 50150 | held out | 219.161431389 | 19.7345986181 |
| 66869 | held out | 275.966255744 | 25.4928279747 |
| 83852 | held out | 231.085927619 | 20.474349703 |
| 117822 | held out | 228.042177585 | 20.6993240661 |

All tested rows remain11.19–25.49, above1: **REJECT this candidate for unweighted
infinity contraction. No full norm sweep, adopted inverse or physical response.**
The three shared training rows improved only about4.1% vs rejected54candidate.
The fresh heldouts are now validation history; never relabel them untouched.
Charge23177.884741212558s/25200 leaves2022.1152587874418s. No heavy owner running.

### Read-only diagnosis and its limits

A separately timed scalar math.fsum postread reconstructs the six omitted raw
vectors using the frozen original training spectrum, adds its stored leading
three, and checks E60*v for all nine saved rows/directions. Every81component is
<=1.0759248702318932e-14. Raw resolved-component norm / new row2norm ranges
2.42e-14–1.67e-13. This is consistent with removal of the selected right
directions; the remaining row2norms are still nonzero. It is not evidence that
a full-space approximation is accurate, or a causal proof of the remaining
error's source. Raw reconstructed Gram error2.58e-7 is reported, not hidden.

[Postread](resolved_inverse001_direction_postread.json) binds/hashes all inputs
before/after, reports every81component for baseline and candidate, row2norms,
4.84767625015229s workflow time and168493056B (~160.69MiB) peak Python RSS.
No kernel run, modified inputs or native/material ledger charge. This workflow
time remains separate from guarded native/material time, not free total cost.

Reproduce from repository root with PYTHONPATH=research: use
resolved_sensitivity_prepare.omitted_directions(spectrum,134807), append its
vectors after defect_spectrum_readback.matrix(spectrum/'sensitivity-directions.bin',134807,3).
For each enriched-rows.bin/baseline-rows.bin read matrix(path,9,134807), transpose
to nine rows, then math.fsum(a*b for a,b in zip(row,v)) for every vector. Row2norm
is sqrt(fsum(x*x for x in row)); raw overlap diagnostic is norm(components)/
row2norm. Input identities and reconstruction diagnostics must match the JSON.

Next investigate the updated residual on the original64training rows using
retained kernels and accepted60-column U/C; no new kernel pass is needed for
that diagnosis. Do not assume additional old-spectrum directions fix it: all
nine chosen directions already disappear from the measured updated residual.
No new adaptive enrichment/full sweep or resource expansion admitted here.
