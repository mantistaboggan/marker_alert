# Data tools

How `markers.json` is built:

1. `build.py` (uses `match.py`) reads the original 820 spreadsheet markers (`tools/base-markers.json`) and the HMdb CSV exports (`tools/hm/hm*.csv`, not stored in the repo; files sort in the order they were received: hm.csv, hm2.csv, …). It matches markers to HMdb by title and town, then appends the HMdb-only markers.
2. `classify.py write` adds each marker's categories (`k`): R Revolution, F French & Indian War, P Pre-Revolution, O Post-Revolution, C Civil War, 1 WWI, 2 WWII, I Interesting events, H Churches, L Local & family history, N Nature, T Town & city history, E Erie Canal, M Memorials & monuments, V Transportation, U Uncategorized.

Keep IDs stable: new HMdb files must be appended after the existing ones, so the IDs of saved spots and alerts stay the same.
Run from the repository root: `python3 tools/build.py && python3 tools/wiki_text.py write && python3 tools/classify.py write`.

`tools/wiki_text.py` adds sign text from Wikipedia's county lists of New York State historic markers (`tools/wikimarkers.json`, made by `tools/wparse.py` from the raw list pages) to HMdb markers that only have a title.

Manual category fixes go in `tools/overrides.json`, keyed by `hm<HMdb id>` or `id<marker id>`; they replace the automatic categories.
