# Issues

This fork tracks its issues as files here instead of GitHub Issues.

- One file per issue: `NNNN-short-slug.md`, numbered in order.
- Header fields: `Status` (open / fixed / wontfix / n/a), `Type`
  (bug / enhancement / question), `Upstream` (upstream issue/PR, if any),
  `Opened`.
- Write upstream references as code (`` `opensciencegrid/xrootd-multiuser#62` ``)
  so no back-reference is created on the upstream issue.
- When an issue is fixed: set `Status: **fixed** (<commit>)`, describe the fix
  and how it was verified, update the table below and `UPSTREAM.md`.
- Name the issue in the commit message, e.g. `Fixes issues/0005`.

| # | Title | Status | Type | Upstream |
|---|---|---|---|---|
| [0001](0001-close-as-daemon-fsuid.md) | Close() and handle operations run with the daemon's fsuid | fixed `1a08764` | bug | #72, PR #73 |
| [0002](0002-checksumonwrite-other-write-paths.md) | checksumonwrite ignores pgWrite, aio Write and WriteV | fixed `2481bb2` | bug | #75, PR #76 |
| [0003](0003-connect-disc-usersentry-logs.md) | UserSentry in Connect()/Disc() logs misleading lines | fixed `a5bb1bd` | bug | #71 |
| [0004](0004-checksum-only-enabled-digests.md) | Missing checksums trigger calculation of every known digest | fixed `1685fcc` | bug | PR #56 |
| [0005](0005-non-sequential-writes-rejected.md) | Non-sequential writes are rejected while checksumming | open | bug | #62, PR #61 |
| [0006](0006-write-buffering.md) | Buffer small sequential writes | open | enhancement | #64, PR #65 |
| [0007](0007-crc32c-checksum.md) | CRC32C checksum support | open | enhancement | PR #66 |
| [0008](0008-root-protocol-tpc.md) | root:// third-party copy with the multiuser plugin | open | enhancement | #70 |
| [0009](0009-per-operation-switch-log.md) | "Switching FS uid" logged for every operation | open | enhancement | #4 |
| [0010](0010-rpm-build-ci.md) | CI workflow to build RPMs for XRootD 6 | open | enhancement | PR #77 |
| [0011](0011-throttle-fslib-chaining.md) | `xrootd.fslib throttle libXrdMultiuser.so` fails | open | question | #6 |
