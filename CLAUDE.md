# Guidelines for this repository

## XRootD version (mandatory)

- **Use XRootD 6.** Do not use XRootD 5 for builds, tests, packaging or CI.

## Related repositories

- Upstream: `opensciencegrid/xrootd-multiuser` (remote `upstream`).
- `geonmo/xrootd-multiuser-posc`: rename-on-close POSC plugin stacked below
  this plugin (`ofs.osslib ++ libXrdMultiuserPosc.so` before
  `ofs.osslib ++ libXrdMultiuser.so`). Changes to `Close()`, `Create()` or the
  open env handling here must stay compatible with it.

## Branch policy

- **Every bug fix must be applied to the default branch (`master`) of this
  fork.** Site builds are made from `master`.
- When a fix is separable and addresses an upstream issue, also put it on its
  own branch based on `upstream/master` (one issue per branch, e.g.
  `fix/71-connect-disc-sentry`) and open a PR against
  `opensciencegrid/xrootd-multiuser` with `Fixes #<issue>` in the body.
- Issues the repository owner filed upstream do not need an extra comment with
  the PR number; `Fixes #<issue>` links them.
