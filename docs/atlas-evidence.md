# Atlas evidence for pressure closure

This read-only consumer retrieves evidence for the Atlas pressure-closure
regression. It checks the archive handoff against the Test receipts and
maps the observed FAIL and PASS to RAVEL observation codes. A stale seal
returns an unavailable packet and two UNKNOWN observations. Missing or
malformed structured inputs can also cause an unsuccessful call, which
must be treated as UNKNOWN. No strategy is installed or promoted.

Follow [the Atlas import and correction procedure](https://github.com/epi13/mncs-atlas/blob/2d2fbd1/docs/NATIVE_ARCHIVE.md).
Use the same trusted store and library roots. From the Atlas checkout,
with RAVEL beside it, run the following.

```bash
(
  cd "$root/store" || exit 1
  mncs-gen10 call "$base/../RAVEL/mncs/workspace/ravel/atlas_evidence.mncs" \
    --module mncs.ravel.atlas_evidence.v1 --function pressure_closure_context \
    --args-json '[]' --library "$base/src" "${libs[@]}" --grant-structured atlas_input \
    --grant-fs "fs_root=$PWD" --step-budget 80000000
)
```

In the isolated run, the native caller recovered the 932-byte packet with
prior verdict 2 and corrected verdict 1. Adding one space to after.json in
a disposable copy produced an empty packet and verdicts 3 and 3.
