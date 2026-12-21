# Campus Computer Lab Help Desk

This CS-117 project uses fictional equipment records for Lab A. The help page shows students how to report a device problem to the lab assistant.

## Run the help page

Open a terminal in the folder containing `index.html`. With Python 3 installed, run

```sh
python -m http.server 8000 --bind 127.0.0.1
```

On Windows, `py` can replace `python`. Open [the help desk](http://localhost:8000/) in a browser. Press **Ctrl+C** in the terminal to stop the server.

## Files

- `index.html` contains the reporting steps and a sample printer issue.
- `style.css` controls the layout, colours and text size.
- `report.md` records design choices and lab results.
