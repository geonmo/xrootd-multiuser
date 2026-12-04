# 0003: UserSentry in Connect()/Disc() logs misleading lines

- Status: **fixed** (`a5bb1bd`)
- Type: bug
- Upstream: issue `opensciencegrid/xrootd-multiuser#71` (no upstream PR merged;
  branch `fix/71-connect-disc-sentry` exists in this fork)
- Opened: 2026-12-04

## Problem
Connect() and Disc() built a UserSentry although they are only login/logout
notifications: one account lookup + uid switch per connection, and misleading
lines ("Anonymous client; no user set ..." at every HTTPS disconnect,
"Multiuser denying access ... <token subject>" for ztn). A failed switch also
skipped the wrapped OSS's Connect()/Disc().

## Fix
Forward both calls without a UserSentry.

## Verification (XRootD 6.2.2, same workload)
UserSentry log lines 25 -> 8 ("Switching FS uid" 20 -> 6, "Anonymous client" 5 -> 2;
the remaining lines come from real file operations).
