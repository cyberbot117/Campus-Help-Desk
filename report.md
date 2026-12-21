# Campus Computer Lab Help Desk

## Design

The help desk gives students three steps to report a problem to the lab assistant. The example uses printer D203 to show how a device ID connects a report to the right record. I kept the instructions in `index.html` and the layout in `style.css` so either can change independently.

## Browser requests

**200 OK.** I opened `http://localhost:8000/index.html` in Edge. The server sent the page and its stylesheet in two separate responses. Both had status 200.

![The Network panel shows 200 for index.html and style.css](evidence/http-200.webp)

**404 Not Found.** I deliberately opened `http://localhost:8000/missing.html`. The file was absent, so the server returned 404. The reply confirms the server was reachable. Edge also requested the tab icon, `favicon.ico`, separately.

![Edge shows File not found and the Network panel records a 404 for missing.html](evidence/http-404.webp)

## Troubleshooting

Windows could not find Python when I tried `python`, and PowerShell did not recognize `py`. I later confirmed that the page loaded at `localhost:8000`. Next time, I would check `python --version` before starting the server.
