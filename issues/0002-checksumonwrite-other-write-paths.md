# 0002: checksumonwrite ignores pgWrite, aio Write and WriteV

- Status: **fixed** (`2481bb2`)
- Type: bug
- Upstream: issue `opensciencegrid/xrootd-multiuser#75`, PR `#76` (open upstream)
- Opened: 2026-12-04

## Problem
With `multiuser.checksumonwrite on`, only `Write(buf, off, len)` fed the
running checksum. pgWrite, the aio variants and WriteV were forwarded to the
wrapped file, so a file uploaded through them got the checksum of an empty
stream (adler32 `00000001`). The out-of-order check was also only in Write().

## Scope (measured)
OFS only calls the OSS pgWrite/aio paths when the OSS advertises
`XRDOSS_HASPGRW` / async support. The default disk OSS (`XrdOssSys`) returns
`XRDOSS_HASNAIO` and no `HASPGRW` (XRootD 5.6.9 and 6.2.2), and OFS turns
writev into per-element `write()`. So with multiuser directly on the disk OSS
the bug is not reachable; it is with an OSS such as XrdOssCsi or XrdPss below.

## Fix
Upstream PR #76: shared `ChecksumAllowsWrite()` / `ChecksumAfterWrite()` used
by every write path; aio and WriteV are done synchronously while a checksum is
running. Merged together with 0001 (both kept: checksum steps around a call
made under the mapped user's UserSentry).

## Verification (XRootD 6.2.2, `ofs.osslib ++ libXrdOssCsi.so` below multiuser)
| upload path | before | after |
|---|---|---|
| pgWrite (`XRD_CPUSEPGWRTRD=1`) | `00000001` (wrong) | `01454036` (correct) |
| write | correct | correct |
