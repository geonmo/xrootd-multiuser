# 0011: `xrootd.fslib throttle libXrdMultiuser.so` fails

- Status: **open** (re-test needed)
- Type: question
- Upstream: issue `opensciencegrid/xrootd-multiuser#6` (2019, xrootd 4)
- Opened: 2026-12-04

## Notes
Reported with xrootd 4.9 when the plugin was an fslib. The plugin is now loaded
with `ofs.osslib ++`, so the report may no longer apply. Re-test on XRootD 6
before doing anything.
