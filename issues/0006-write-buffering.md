# 0006: Buffer small sequential writes

- Status: **open**
- Type: enhancement
- Upstream: issue `opensciencegrid/xrootd-multiuser#64`, PR `#65` (Copilot, open upstream)
- Opened: 2026-12-04

## Request (imported from upstream #64)
A CephFS site saw many 16 KB write syscalls and high IOPS. Proposal: config
knob for a write buffer size (default 0); buffer writes smaller than the
buffer; on an out-of-sequence write or close, flush and stop buffering for the
rest of the file; mutex around the buffer.

## Notes
- PR #65 (240 lines) conflicts with this fork in `README.md`,
  `configs/60-osg-multiuser.cfg`, `src/multiuser.cpp`; not reviewed.
- The flush in Close() must run under the mapped user's UserSentry (0001).
- Interacts with 0002/0005 (checksum on the buffered data).
