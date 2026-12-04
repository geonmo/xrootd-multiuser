# Guidelines for this repository

## XRootD version (mandatory)

- **Use XRootD 6.** Do not use XRootD 5 for builds, tests, packaging or CI.

## Related repositories

- Upstream: `opensciencegrid/xrootd-multiuser` (remote `upstream`).
- `geonmo/xrootd-multiuser-posc`: rename-on-close POSC plugin stacked below
  this plugin (`ofs.osslib ++ libXrdMultiuserPosc.so` before
  `ofs.osslib ++ libXrdMultiuser.so`). Changes to `Close()`, `Create()` or the
  open env handling here must stay compatible with it.

## Fork policy (independent of upstream)

- This fork is maintained independently of `opensciencegrid/xrootd-multiuser`.
  Do not wait for upstream: **every bug fix goes to the default branch
  (`master`)**. Site builds are made from `master`.
- Opening PRs upstream is optional and not part of the workflow.
- Upstream issues and PRs are still followed. `UPSTREAM.md` records each one
  with its fork status. Run `tools/upstream-sync.py` to find upstream items
  that are new or changed, and upstream commits not yet merged, then bring in
  what applies and update `UPSTREAM.md` in the same change.
- When a fix here addresses an upstream issue, name it in the commit message
  (e.g. "Fixes opensciencegrid/xrootd-multiuser#71") and record the commit in
  `UPSTREAM.md`.
