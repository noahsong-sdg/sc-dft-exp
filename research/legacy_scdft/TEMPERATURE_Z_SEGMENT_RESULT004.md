# Actual 2 K ordered Z segment004 — accepted

Rows24833:33024 add8192 contiguous left rows; completion33024/66867.
Independent readback confirms exact2K beta78943.75620101669/context/counts,
finite checkpoint, zero uncomputed padding and byte-identical first24832left
values. Terminal guard PASS. Right sums remain partial.
Full_Z_qualified remains false; no new gap or physical response qualified.

Guard wall108.05131129175425s; fresh build1.9624559581279755s;
native setup/rows104.08063379209489s; cached row traversal
72.283302s. These are nested scopes, not additive timings.
Peak individual1613758464B;
2s sampled group1629339648B (1.517441GiB).
Forecast<210s/1.7GiB and hard240s/3GiB met. No retry used.

[Manifest](temperature_z_segment004_manifest.json) public in 503052c
before launch; [result](temperature_z_segment004_result.json).
Frozen source8876026/local462tests77.108s,441Pythoncompile,moment,diffcheck,
fresh11objectbuild PASS; CI46218832202PASS. No source changes or source
tests repeated. Manifest validated at staging, guard launch and terminal
acceptance; independent checkpoint readback and closure pins PASS.

Guarded cumulative25850.915561458878s/cap27900s; remaining2049.084438541122s.
Historical11357.646588s separate. No live job/watcher after acceptance.
Continue only under TEMPERATURE_Z_REMAINING_ADMISSION001.md.
Full-space conditioning, gap and response acceptance remain open.
