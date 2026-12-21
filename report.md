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

Result screenshots: [Query 1](evidence/query1-results.png), [Query 2](evidence/query2-results.png), [Query 3](evidence/query3-results.png).

## Troubleshooting

DB Browser disabled the CSV import option because no database was open. I opened a blank `campus_help_desk.db`, imported `devices_clean.csv` and checked that all six rows appeared under the four correct headings. The imported table name also contained a leading space and a final period. I checked its exact name with `SELECT quote(name) FROM sqlite_master WHERE type = 'table';`, renamed it to `devices`, and successfully ran all three queries. Next time I would check the database name and table name before importing.
