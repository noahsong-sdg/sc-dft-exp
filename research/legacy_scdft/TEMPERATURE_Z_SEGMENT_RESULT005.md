# Actual 2 K ordered Z segment005 — accepted

Rows33025:41216 add8192 contiguous left rows; completion41216/66867.
Independent readback confirms exact2K beta78943.75620101669/context/counts,
finite checkpoint, zero uncomputed padding and byte-identical first33024left
values. Terminal guard PASS. Right sums remain partial.
Full_Z_qualified remains false; no new gap or physical response qualified.

Guard wall104.90529087465256s; fresh build2.2606539158150554s;
native setup/rows100.48826366709545s; cached row traversal
69.58657s. These are nested scopes, not additive timings.
Peak individual1679458304B;
2s sampled group1708818432B (1.591461GiB).
Forecast<210s/1.7GiB and hard240s/3GiB met. No retry used.

[Manifest](temperature_z_segment005_manifest.json) public in 38c3352
before launch; [result](temperature_z_segment005_result.json).
Frozen source8876026/local462tests77.108s,441Pythoncompile,moment,diffcheck,
fresh11objectbuild PASS; CI46218832202PASS. No source changes or source
tests repeated. Manifest validated at staging, guard launch and terminal
acceptance; independent checkpoint readback and closure pins PASS.

Guarded cumulative25955.82085233353s/cap27900s; remaining1944.1791476664694s.
Historical11357.646588s separate. No live job/watcher after acceptance.
Continue only under TEMPERATURE_Z_REMAINING_ADMISSION001.md.
Full-space conditioning, gap and response acceptance remain open.
