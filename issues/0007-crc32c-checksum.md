# 0007: CRC32C checksum support

- Status: **open** (candidate)
- Type: enhancement
- Upstream: PR `opensciencegrid/xrootd-multiuser#66` (jthiltges, uses
  `XrdOucCRC::Calc32C`), supersedes PR `#63`
- Opened: 2026-12-04

## Notes
- PR #66 merges cleanly onto this fork (checked 2026-12-04).
- Test vector: CRC32C("123456789") = `e3069283`.
