# Upstream tracking

This fork is maintained independently of
[opensciencegrid/xrootd-multiuser](https://github.com/opensciencegrid/xrootd-multiuser).
Fixes land on `master` here without waiting for upstream. Upstream issues and
PRs are still followed so that their bug reports and fixes can be brought in.

- Upstream code merged into this fork through: `1227627` (upstream `master`,
  2026-07-17). Every upstream issue/PR closed before that is already reflected
  in this fork's history and is not listed below.
- Run `tools/upstream-sync.py` to list upstream issues/PRs that are new or whose
  upstream state differs from the table, and upstream commits not yet merged.
  Then update this file.

Fork status values: **fixed** / **merged** (with the fork commit), **open**
(not addressed yet), **external** (handled outside this repository),
**n/a** (does not apply to this fork), **superseded**, **needs-info**.

## Issues

| Upstream | Upstream state | Title | Fork status | Notes |
|---|---|---|---|---|
| #75 | open | checksumonwrite stores a wrong checksum for pgWrite, aio Write, WriteV | fixed `2481bb2` | Only reachable when the OSS below advertises `XRDOSS_HASPGRW`/async (e.g. XrdOssCsi, XrdPss); the default disk OSS makes OFS turn these into `Write()`. Reproduced with XrdOssCsi on XRootD 6.2.2. |
| #74 | open | Interrupted transfers leave truncated files (POSC disabled) | external | Implemented as a separate plugin: `geonmo/xrootd-multiuser-posc`. |
| #72 | open | Close() and handle operations run with the daemon's fsuid (Lustre rc=-13) | fixed `1a08764` | Verified with strace on XRootD 6.2.2: close now runs with the mapped fsuid. |
| #71 | open | UserSentry in Connect()/Disc() logs misleading lines | fixed `a5bb1bd` | UserSentry log lines 25 -> 8 for the same workload. |
| #70 | open | root protocol TPC with the multiuser plugin | open | Feature request. |
| #68 | closed | Make g_minimum_uid / g_minimum_gid configurable | fixed (upstream #69) | In the merged base. |
| #67 | closed | NSS/SSSD-only users vs local /etc/passwd | n/a | Question; answered upstream. |
| #64 | open | Buffer sequential writes | open | Upstream PR #65 not merged here. |
| #62 | open | Non-sequential writes rejected while checksumming (ROOT files) | open | Needs a policy decision: keep rejecting, or abandon the checksum and invalidate stored ones (upstream PR #61). |
| #60 | open | "XRootD MultiUser seems like failing" | needs-info | Looks like a user mapping / account issue, not a plugin bug. |
| #41 | open | Support for supplementary groups | fixed (upstream #44, #47) | Already in the code (`getgrouplist` + `setgroups`); upstream never closed the issue. |
| #7 | open | Fails with xrootd-5 unless built as `libXrdMultiuser-5.so` | n/a | Fork targets XRootD 6; plugin is built as `libXrdMultiuser-6.so`. |
| #6 | open | `xrootd.fslib throttle libXrdMultiuser.so` not supported | open | Old (xrootd 4); not re-tested. |
| #5 | open | "Failed to lookup UID: Success" | fixed (upstream) | Message now reports `strerror(retval)`. |
| #4 | open | Logs too frequently | open | Partly addressed by #71; "Switching FS uid" is still logged per operation. |

## Pull requests

| Upstream | Upstream state | Title | Fork status | Notes |
|---|---|---|---|---|
| #76 | open | Feed every write path into checksum-on-write | merged `2481bb2` | Conflict with #73 resolved by keeping both. |
| #73 | open | Run Close() and all file-handle operations as the mapped user | merged `1a08764` | |
| #77 | closed | GitHub Actions workflow to build RPMs | open | Closed upstream without merge. Could be useful for this fork's own RPM builds (XRootD 6). |
| #69 | merged | Make minimum UID/GID configurable | merged (base) | In `1227627`. |
| #66 | open | CRC32C via `XrdOucCRC::Calc32C` | open | Candidate. Merges cleanly. |
| #65 | open | Write buffering | open | Conflicts in 3 files; not reviewed. |
| #63 | open | CRC32C (Copilot) | superseded | By #66. |
| #61 | open | Handle non-sequential writes | open | See issue #62. Overlaps #76 (`ChecksumAllowsWrite()`). |
| #56 | open | Limit checksum calculation to enabled checksums | merged `1685fcc` | Did not build against current master; fixed in `4392b32`. |
