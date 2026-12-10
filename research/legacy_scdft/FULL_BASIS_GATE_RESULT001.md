# Full116 basis missing-energy gate001 result

PASS for full-basis Gram qualification and conditional threshold arithmetic.
The exact stored binary64 upper-triangular Q has positive diagonal on each58
block, so it is invertible and preserves the full Z span. Its candidate entries
come from floating Cholesky/inverse; its validity comes from exact outward
congruence of the accepted actual Gram. No exact whitening assumed.
Verified Gram eigenvalue intervals are[.9999999999994947,1.000000000000505]
and[.9999999999991688,1.0000000000008338]. No extra Gram/native build is needed
for this coordinate change. The qualified point/Gram formation scope is inherited.

The first48 Q columns depend only on the accepted48-direction prefix. Its
complete covariance bounds give prefix energy upper71.19626272575324 over both
sides; raw ||L||F² interval is[84.78013613140422,84.7801361342188]. With common
Gram lower a=.9999999999991688, the sufficient threshold is:

    tail20_energy_upper < a*(raw_lower-1)-prefix_upper
                        = 12.583873405581345 (conservative displayed lower).

Indeed for every fixed K, the family defect satisfies
||I-(I+ZKZ^T)(I-L)||F² >= Rlo-(prefix_upper+tail_upper)/a. A complete tail bound
below the threshold would extend the family Frobenius exclusion to all116
basis directions. A tail bound above it is inconclusive. No tail bound was
computed here, so no new exclusion is claimed. This does not establish an
operator-norm obstruction, absence of equilibrium or failure of every method.

Independent replay checks116 positive triangular diagonals,116rounded and
unrounded Gram rows,12exact original-Gram entry contractions, prefix trace via
independent linear-functional coefficients and the exact threshold witness.
The original replay001 failed because it substituted entrywise outward-rounded
matrix Gershgorin for the unrounded proof object. Replay002 independently
reconstructs unrounded intervals with exact center/radius products; all checks
PASS without a tolerance or changed primary bound. Both recipes remain public.

Primary whole12.04s/55525376B, additional saved work. Failed replay .61s/
28901376B; corrected replay2.28s/31801344B; all zero swaps. No nativecall/guard/
build/cap change;351actualreceipts,new41706.9638246228/42000s,remaining
293.0361753772013s. Production Python sources unchanged since qualified379bd7a
CI46468986770 (1135tests/757localcompile/momentPASS). Publication diff-checkPASS.
No material inverse/root/response accepted. Unrelated apps left untouched.

Next measure the complete20-direction tail using saved original G and exact
S*Q coefficient/error transport, with every column/orientation covered. Price
its interval amplification before any new kernel projection pass. A negative
Frobenius result changes the certificate route; it does not close the actual
reliable-response goal. Operator-norm/conditioning, current functional,4K,
grids/reference and public cold-start gates remain open.
