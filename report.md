# Campus Computer Lab Help Desk

## Design

The help desk gives students three steps to report a problem to the lab assistant. The example uses printer D203 to show how a device ID connects a report to the right record. I kept the instructions in `index.html` and the layout in `style.css` so either can change independently.

## Browser requests

**200 OK.** I opened `http://localhost:8000/index.html` in Edge. The server sent the page and its stylesheet in two separate responses. Both had status 200.

![The Network panel shows 200 for index.html and style.css](evidence/http-200.webp)

**404 Not Found.** I deliberately opened `http://localhost:8000/missing.html`. The file was absent, so the server returned 404. The reply confirms the server was reachable. Edge also requested the tab icon, `favicon.ico`, separately.

![Edge shows File not found and the Network panel records a 404 for missing.html](evidence/http-404.webp)

## Device records

I kept the original CSV and cleaned a copy. I removed the extra spaces around D202’s device type, kept the space in `Lab A`, used lowercase headers and standardized capitalization so matching values group together. Both D203 entries described the same printer in Lab A. I kept the row marked `Repair` and removed the one with a blank status. The seven source rows now represent six unique devices with no missing statuses.

I imported the cleaned CSV into the SQLite table `devices`. The Browse Data view showed six rows and four columns.

## SQL results

The three queries in `queries.sql` returned these results:

| Staff question | Verified result |
| --- | --- |
| Which devices need repair? | D203 (printer, Lab A) and D206 (desktop, Bilal) |
| Who has an active laptop? | D201 (Ali) and D204 (Hina) |
| How many devices have each status? | Active 3, Repair 2, Spare 1 |


## Backup estimator

I used 1 GB = 1024 MB and calculated seconds as total MB × 8 ÷ Mbps. My feature warns when a backup fits but leaves less than 10% free.

| Input at 20 Mbps | Prediction | Actual result |
|---|---|---|
| 200 + 300 + 500 MB, 2 GB | 1000 MB, 400 s, fits | 1000 MB, 400 s, fits |
| 0 files → 2, −100 → 500 MB plus 700 MB, 1 GB, speed 0 → 20 | Reject all three invalid entries, then 1200 MB, 480 s, insufficient space | Three retries, 1200 MB, 480 s, insufficient space |
| 500 + 450 MB, 1 GB | 950 MB, 380 s, fits with warning | 950 MB, 380 s, 74 MB free (7.23%), warning shown |

## Cloud and VM plan

Keep the live SQLite file locally for offline work. Close it before uploading dated backups to Google Drive. Drive and GitHub are SaaS because the providers maintain the applications. Test Linux tools in a local Ubuntu VM with a snapshot for rollback. A rented VM managed by the lab would be IaaS. In Lab 14 I shared a fictional report with one Viewer, then removed that account and checked that only the owner remained.

| Risk | Control |
|---|---|
| Unintended access | Restrict sharing to named viewers. |
| Corrupt backup | Retain dated copies. |
| Test tools change host files | Disable shared folders in the VM. |

## Troubleshooting

SQLite could not find the imported table because its name contained a leading space and a final period. I used `quote(name)` in `sqlite_master` to reveal both, renamed the table to `devices` and ran all three queries. Next time I would verify the table name in the import dialog.
