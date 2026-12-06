# Demo media generator

Builds the screenshots and screen-recording videos for the demo case studies in `src/content/work`.
Everything is drawn from HTML, so there are no stock photos or real client data. Every screen carries a small "DEMO" marker.

## Requirements
Python 3.11+, `pip install playwright pillow`, Google Chrome (or run `playwright install chromium` and edit the `executable_path` in `run.py`), and `ffmpeg`.

## Usage
```bash
cd tools/demo-media
python3 run.py hvac-missed-call-text-back                # screenshots + video for one demo
python3 run.py hvac-missed-call-text-back --shots-only   # screenshots only
python3 run.py hvac-missed-call-text-back --check 3,8    # quick preview frames at 3 s and 8 s
python3 casestudies.py ../..                             # copy media into public/work and write the MDX files
```

- `specs/<slug>.py`: one file per demo, defining `SHOTS` (screenshots) and `VIDEO` (animated page, size, duration, poster time).
- `kit/kit.py`: reusable building blocks (dashboards, phones, websites, chat, kanban, calendar, charts).
- `kit/timeline.js`: deterministic animation timeline (`data-in`, `data-type`, `data-swap`, cursor and taps), so every video frame is exact.
- Output goes to `final/<slug>/` (git-ignored).

Note: `casestudies.py` overwrites the generated MDX files. Edit the copy in `casestudies.py`, or stop running it once you've hand-edited the MDX.
