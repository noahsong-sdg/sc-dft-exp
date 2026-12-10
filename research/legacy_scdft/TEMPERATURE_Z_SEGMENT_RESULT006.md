# Actual 2 K ordered Z segment006 — accepted

Rows41217:49408 add8192 contiguous left rows; completion49408/66867.
Independent readback confirms exact2K beta78943.75620101669/context/counts,
finite checkpoint, zero uncomputed padding and byte-identical first41216left
values. Terminal guard PASS. Right sums remain partial.
Full_Z_qualified remains false; no new gap or physical response qualified.

Guard wall104.54869562480599s; fresh build2.0616672500036657s;
native setup/rows100.36593845766038s; cached row traversal
69.543269s. These are nested scopes, not additive timings.
Peak individual1659289600B;
2s sampled group1682931712B (1.567352GiB).
Forecast<210s/1.7GiB and hard240s/3GiB met. No retry used.

[Manifest](temperature_z_segment006_manifest.json) public in 288f25e
before launch; [result](temperature_z_segment006_result.json).
Frozen source8876026/local462tests77.108s,441Pythoncompile,moment,diffcheck,
fresh11objectbuild PASS; CI46218832202PASS. No source changes or source
tests repeated. Manifest validated at staging, guard launch and terminal
acceptance; independent checkpoint readback and closure pins PASS.

Guarded cumulative26060.369547958337s/cap27900s; remaining1839.6304520416634s.
Historical11357.646588s separate. No live job/watcher after acceptance.
Continue only under TEMPERATURE_Z_REMAINING_ADMISSION001.md.
Full-space conditioning, gap and response acceptance remain open.
