# 0004: Missing checksums trigger calculation of every known digest

- Status: **fixed** (`1685fcc`, build fix `4392b32`)
- Type: bug (performance)
- Upstream: PR `opensciencegrid/xrootd-multiuser#56` (open upstream; does not
  build against current upstream master)
- Opened: 2026-12-04

## Problem
When a file has no checksum xattrs, `ChecksumManager::Calc(..., doSet)`
calculated all known digests (MD5, CRC32, CKSUM, ADLER32, CVMFS), not just the
ones enabled in the config. Repeated if the xattrs cannot be written.

## Fix
Calculate `MultiuserFileSystem::EnabledDigests()`; fall back to all digests if
the OSS plugin was not loaded.

## Verification (XRootD 6.2.2, `xrootd.chksum ... adler32 md5`)
xattrs after one adler32 query on a file without any: 8 (incl. CKSUM, CRC32,
CVMFS) before, 4 (adler32, md5 + Human variants) after.
