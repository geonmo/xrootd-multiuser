# Guidelines for this repository

## XRootD version (mandatory)

- **Use XRootD 6.** Do not use XRootD 5 for builds, tests, packaging or CI.

## Related repositories

- Upstream: `opensciencegrid/xrootd-multiuser` (remote `upstream`).
- `geonmo/xrootd-multiuser-posc`: rename-on-close POSC plugin stacked below
  this plugin (`ofs.osslib ++ libXrdMultiuserPosc.so` before
  `ofs.osslib ++ libXrdMultiuser.so`). Changes to `Close()`, `Create()` or the
  open env handling here must stay compatible with it.
