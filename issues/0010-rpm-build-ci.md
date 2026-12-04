# 0010: CI workflow to build RPMs for XRootD 6

- Status: **open**
- Type: enhancement
- Upstream: PR `opensciencegrid/xrootd-multiuser#77` (closed upstream without merge)
- Opened: 2026-12-04

## Notes
Upstream #77 built SRPM/RPMs on EL8/EL9 (AlmaLinux) from `rpm/xrootd-multiuser.spec`
with OSG 24 (XRootD 5). For this fork it would have to use XRootD 6 (OSG 25),
matching the spec (>= 6.2, < 7).
