# Guidelines for this repository

## XRootD version: 6.2 or later only (mandatory)

- **Build, test and package against XRootD 6.2 or later.** XRootD 5.x must not
  be used anymore (site notice). This applies to local builds, test servers,
  RPM builds and any CI.
- Do not use distribution packages that ship XRootD 5 (for example Ubuntu
  24.04's `libxrootd-*-dev` 5.6.9) or the `geonmo/xrootd` fork's `master`
  (5.6.9). Build XRootD from an upstream `xrootd/xrootd` tag `v6.2.x` or
  newer, or use the OSG 25 `xrootd` 6.2.x packages on EL9.
- Code changes may rely on XRootD 6 APIs. Do not add compatibility code for
  XRootD 5.
- The production reference is xrootd 6.2.2 (OSG 25), the same version
  `geonmo/xrootd-multiuser-posc` is built against.

## Related repositories

- Upstream: `opensciencegrid/xrootd-multiuser` (remote `upstream`).
- `geonmo/xrootd-multiuser-posc`: rename-on-close POSC plugin stacked below
  this plugin (`ofs.osslib ++ libXrdMultiuserPosc.so` before
  `ofs.osslib ++ libXrdMultiuser.so`). Changes to `Close()`, `Create()` or the
  open env handling here must stay compatible with it.
