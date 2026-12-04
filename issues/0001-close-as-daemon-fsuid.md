# 0001: Close() and handle operations run with the daemon's fsuid

- Status: **fixed** (`1a08764`)
- Type: bug
- Upstream: issue `opensciencegrid/xrootd-multiuser#72`, PR `#73` (open upstream)
- Opened: 2026-12-04

## Problem
`MultiuserFile::Close()` and every other operation on an open handle (Read,
Write, pg*, ReadV/WriteV, Fstat, Fsync, Ftruncate, Fchmod) and
`MultiuserDirectory::Close()` ran with the daemon's fsuid/fsgid. Lustre sends
the caller's fsuid in the MDS close RPC and rejects it (`mdc close failed:
rc = -13`); the VFS ignores the error, the handle stays on the MDT, and deleted
files become orphans (site: ~200 TiB gap between `du` and quota).

## Fix
Upstream PR #73: resolve the identity once at Open()/Opendir(), then switch
with only setfsuid/setfsgid/setgroups for every handle operation.

## Verification
- Site (xrootd 5.9.7, Lustre, bpftrace): close fsuid 981 (xrootd) rc=-13 ->
  mapped uid rc=0; in production since 2026-10-21.
- XRootD 6.2.2, strace, local disk: close of the uploaded file ran with
  fsuid 103 (daemon) before, 2001 (mapped user) after.
