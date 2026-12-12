# Data tools

How `markers.json` is built:

1. `build.py` (uses `match.py`) reads the original 820 spreadsheet markers and the HMdb CSV exports (`hm/hm*.csv`). It matches markers to HMdb by title and town, then appends the HMdb-only markers.
2. `classify.py write` adds each marker's categories (`k`): R Revolution, F French & Indian War, P Pre-Revolution, O Post-Revolution, C Civil War, 1 WWI, 2 WWII, I Interesting events, H Churches, U Uncategorized.

Keep IDs stable: new HMdb files must be appended after the existing ones, so the IDs of saved spots and alerts stay the same.
