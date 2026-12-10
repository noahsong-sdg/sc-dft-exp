# Original Coulomb bodies: all26 acquired and independently rehashed

The response-only public recipe deliberately omits Coulomb matrices. The older
public_gap_coulomb_inputs.json pins26retained hashes/URLs but explicitly does not
claim remote body verification. Its HEAD-only evidence remains unchanged.
The author data page still linked the benchmark release when inspected29Nov2026:
https://mkawamura.ynu.ac.jp/data/ . No redistribution permission is inferred.
The raw bodies stay local and are not committed or rehosted.

Prospective pilot manifest0fae4a0 fetched pwscf.vel1 from its original host in
6.566845375s;55,378,012bytes matched the retained hash and independent rehash.
Its measured throughput supported one all26acquisition, prospective manifest
00f4323 public before launch. Existing fetch_public_response_inputs.py was used
unchanged with its300s acquisition deadline and64KiB streaming blocks. No native
job,cap increase,automatic retry or browser interaction was added.

All26bodies freshly downloaded169.723848541s; total1,439,828,312bytes. Each
per-file size/SHA256 equals the historical retained input manifest. Independent
second-pass hashlib streaming rehash of every body PASS0.588225s/27,164,672B
process peak. Original fetch peak RSS was not instrumented; observed process
sample30,960KiB is not a guaranteed peak. Fetch exit0, no failure/retry. Raw
receipt retained at raw/public-gap-coulomb-download-002/acquisition-receipt.json.
Result public_gap_coulomb_download002_result.json records all identities and
parent/source/manifest bindings. Files were checked complete before adding that
receipt. This is acquired-data integrity, not native numerical qualification.

Reproduce acquisition from repo root with Python>=3.12 and a fresh destination:

```sh
python3 research/fetch_public_response_inputs.py research/raw/my-public-coulomb \
  --manifest research/public_gap_coulomb_inputs.json
```

Record your own receipt/environment/cost and verify all26sizes and SHA256s against
the manifest. Historical absolute paths/receipts are evidence of this execution,
not portable authorization or proof that future downloads succeeded. The parent
manifest's old false remote-body field is historical; this new result supplies
the independently measured later evidence. It is not silently rewritten.

All acquisition/hash/wait/model/publication costs are outside guarded native
seconds, not zero workflow cost. Pilot+full downloads176.290693916s; independent
full rehash0.588225s additional; pilot rehash wall/RSS not instrumented. Disk free
before full download69,682,436KiB; the new full raw body set is1.440GB decimal.
The pilot adds55.378MB separately. No claim of first-principles upstream generation,
redistribution clearance,compatible regenerated Z/kernel/basis,full fresh gap
workflow or accepted physical response. Those remaining gates require their own
evidence; numerical tolerances and native campaign allowance are unchanged.
