# 0009: "Switching FS uid for user ..." is logged for every operation

- Status: **open**
- Type: enhancement
- Upstream: issue `opensciencegrid/xrootd-multiuser#4` (2018)
- Opened: 2026-12-04

## Notes
0003 removed the lines from Connect()/Disc(), but `UserSentry` still logs
`Switching FS uid for user <name>` for every path operation
(`src/UserSentry.hh`). Make it debug-only or add a trace level.
