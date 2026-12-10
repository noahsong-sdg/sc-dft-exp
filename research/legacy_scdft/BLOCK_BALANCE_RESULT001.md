# Constant two-side metric: exact exclusion001

For the previously accepted fixed block-corrected inverse Bnew, every positive
constant two-side Euclidean scaling fails the contraction criterion. This is a
saved-data proof, not a new kernel calculation or an equilibrium nonexistence claim.

Let E=I-Bnew J and S=diag(I,tI), t>0. Its two cross blocks F=E01 and G=E10 give

    ||S^-1 E S||2 >= max(t||F||2, ||G||2/t).

The accepted projected columns, restricted to opposite-side inputs, give squared
cross-block norm lower bounds3.713935623584228 and3.723725058021176. Actual Gram
upper1.0000002347904218 is retained. Their exact rational product is greater than
(19/10)^4; therefore the scaled norm exceeds1.9 for EVERY t>0. Same-side terms
are not discarded from an upper bound: this is a lower bound from restricted
inputs. Selected output rows2/18 cover67940/66867 opposite-side columns.

[Result](block_balance001_result.json) records the exact numerator/denominator,
outward displays and input hashes. [Independent validation](block_balance001_validation.json)
re-sums interval endpoint energies with a distinct struct-based streaming reader
and exact Fraction arithmetic. The main reader uses bounded array tiles. Both
bind the previously accepted full projected parent, its qualified sources and
before/after pins. The prospective [admission](BLOCK_BALANCE_ADMISSION001.md),
manifest, accepted parent and both copied recipes were downloaded-byte verified
at public commit c83f70c00695a2bf1a2c8c813ada1b424e702c36 before execution.
Main audit session78187 exited0; independent validator exited0.

Main audit9.044124458916485s internally,9.13s externally; internal peak39993344B,
external40779776B (~38.9MiB). Independent replay0.3543977909721434s internally,
0.41s externally,39190528B. These are additional unguarded workflow costs;
zero new kernels and no guarded producer.343 receipts remain fully charged:
41425.66046037292s of42000, historical11357.646588291973s separate.
Remaining574.3395396270789s. No retry, cap increase or new native run admitted.

Stop this constant-two-side metric route for this particular Bnew. General
state-dependent weights, other positive metrics, multi-step methods and other
inverses are not excluded. This proof is distinct from the96-direction family's
Frobenius floor. Neither establishes solver divergence, no equilibrium, or a
physical response. The scientific goal remains incomplete.
