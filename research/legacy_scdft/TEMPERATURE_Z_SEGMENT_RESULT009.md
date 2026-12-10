# Actual 2 K ordered Z segment009 — accepted

Rows65793:66867 add1075 contiguous left rows; completion66867/66867.
Independent readback confirms exact2K beta78943.75620101669/context/counts,
finite checkpoint, zero uncomputed padding and byte-identical first65792left
values. Terminal guard PASS. Right sums complete.
Full_Z_qualified remains false; no new gap or physical response qualified.

Guard wall64.85739491740242s; fresh build2.78291195910424s;
native setup/rows59.590216333046556s; cached row traversal
13.756223s. These are nested scopes, not additive timings.
Peak individual1672265728B;
2s sampled group1695399936B (1.578964GiB).
Forecast<210s/1.7GiB and hard240s/3GiB met. No retry used.

[Manifest](temperature_z_segment009_manifest.json) public in 107cd31
before launch; [result](temperature_z_segment009_result.json).
Frozen source8876026/local462tests77.108s,441Pythoncompile,moment,diffcheck,
fresh11objectbuild PASS; CI46218832202PASS. No source changes or source
tests repeated. Manifest validated at staging, guard launch and terminal
acceptance; independent checkpoint readback and closure pins PASS.

Guarded cumulative26356.905759708807s/cap27900s; remaining1543.0942402911933s.
Historical11357.646588s separate. No live job/watcher after acceptance.
Continue only under TEMPERATURE_Z_REMAINING_ADMISSION001.md.
Full-space conditioning, gap and response acceptance remain open.
