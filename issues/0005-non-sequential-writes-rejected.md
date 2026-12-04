# 0005: Non-sequential writes are rejected while checksumming

- Status: **open** (needs a policy decision)
- Type: bug
- Upstream: issue `opensciencegrid/xrootd-multiuser#62`, PR `#61` (open upstream)
- Opened: 2026-12-04

## Problem (imported from upstream #62)
Writers that seek back fail with `[3013] ... operation not supported` when
`checksumonwrite` is on. ROOT files need this pattern: data first, then the
header is patched with sizes/offsets (uproot via fsspec-xrootd, coffea-casa).
Server log: `multiuser_Write: Out-of-order writes not supported while running
checksum.`

## Options
1. Keep rejecting (current behaviour; also what 0002 applies to every write path).
2. Upstream PR #61: on an out-of-order write, drop the running checksum, delete
   the stored checksum xattrs (`ChecksumManager::Del`), and let the write
   succeed. The checksum is then computed on demand later.

With 0002 merged, the decision is made in one place,
`MultiuserFile::ChecksumAllowsWrite()`; option 2 would go there, plus the
xattr invalidation at Close(). Note: `kXR_pgRetry` resends after a page CRC
error are also out-of-order writes.

## Log
- 2026-12-04: imported.
