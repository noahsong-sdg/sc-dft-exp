# Bounded balanced product tree001

Problem: the original nonlinear residual's long ordinary reduction has a coarse
rounding allowance that becomes too large under the conservative B norm. This
is a certification problem, not measured inaccurate physics. In plain terms,
allowing every rounding error to accumulate in sequence leaves too much doubt.

The92line balanced_product_tree_v1 module provides start_tree, push_product and
finish_tree. Each input leaf is one rounded a*x product; vector outputs share
the same ordered input count. Occupied carry bins contain complete power-of-two
subtrees. The final merge pads each missing RIGHT subtree with exact zero,
preserving the complete padded binary tree. A flat occupied-bin sum would not
necessarily have the priced depth. The type's private state prevents external
count/bin mutations. Explicit start resets prior state; partial, repeated,
skipped or excess input coverage cannot produce a completed result.

The module checks finite inputs/products/sums, dimensions, complete coverage,
binary64 format, nearest rounding and gradual underflow. Strict compiler flags,
nonaliasing arguments and immutability of a future kernel/input owner are still
required. Error stops do not promise transactional preservation of partial bins;
the eventual owner must reject failed runs, never adopt partially written state.
The source implements arithmetic only, with no kernel IO, normalization, gap
subtraction, frozen B application, action powers, or material receipt ownership.

For67940outputs and66867leaves the bins allocate67940*18*8=9783360B (~9.33MiB).
This is a scratch-size calculation, not whole-process material RSS. A32output
LEFT tile tree is small. Per-leaf call/check costs and any actual tile adapter
must be measured before material admission; no claimed speedup follows here.

This is the smallest reusable arithmetic component needed for the proposed
single nonlinear RHS. It preserves the137probe path and frozen factor choices.
The existing scalar price predicts B-amplified input allowance1.4139915918645125e-10Ry,
conditional on stored K and arithmetic premises; see BALANCED_RESIDUAL_PRICE_RESULT001.
This implementation has not measured that allowance on a material action.

Focused4tests PASS1.260s: independent explicit full padded-tree bitwise equality
and exact Fraction error checks for every length1..65 and both actual side
lengths66867/67940 (one output); zero and rounded subnormal products; explicit
restart from old bins; nonfinite/overflow/shape/rounding/underflow and stale,
partial, excess coverage rejection. These fixtures do not generate real kernels.

Qualification: source ae102eacd58896f108e77430c0ac986d91f5c471; exact CI
46487268923 SUCCESS,1158tests203.848s/10platform skips; all4new native tests
ran, moment replay PASS. Local1158tests258.170s/whole258.48s,184827904B
(~176.27MiB),zero swaps;763projectPython compile and moment replay PASS.
No separate application build/typecheck is configured; native fixtures compiled
and ran under-O2,-ffp-contract=off,-fcheck=all. Whitespace check PASS.
The committed source/changed execution paths were reviewed after publication.
No numerical requirement, data-compatibility or security gap found within this
arithmetic component; whole-owner/nonaliasing/compiled/material gates remain.
Qualification records: balanced_product_tree001_local_checks.json and
balanced_product_tree001_public_ci.json. No material job/guard/cap increase;
351receipt ledger remains41706.9638246228/42000s,293.0361753772013s left.
Brave/Docker/OrbStack/unrelated processes untouched. Both owned local test
sessions are terminal; no restarted job. These source checks are additional
campaign overhead, not material kernel time.
Next: qualify a tile adapter/sign/normalization and complete powered eta error
transport before the immutable material owner and bounded timing admission.
The scientific response goal remains incomplete; no kernel or native budget
increase is implied by source qualification.
