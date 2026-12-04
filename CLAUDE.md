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
- Issues are tracked as files under `issues/` (see `issues/README.md`), not
  GitHub Issues. Upstream issues that need work here are imported there.
- Upstream issues and PRs are still followed. `UPSTREAM.md` records each one
  with its fork status and fork issue. Run `tools/upstream-sync.py` to find upstream items
  that are new or changed, and upstream commits not yet merged, then bring in
  what applies and update `UPSTREAM.md` in the same change.
- When a fix addresses an issue, name it in the commit message (e.g.
  "Fixes issues/0005", plus the upstream issue if there is one), and record the
  commit in the issue file, `issues/README.md` and `UPSTREAM.md`.
- Do not comment on upstream issues the repository owner filed; comment on
  other people's upstream issues only when a fix here is worth sharing, and ask
  first.
