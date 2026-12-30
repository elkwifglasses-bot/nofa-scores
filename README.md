# nofa scores

Spoiler-free watchability ratings (0–10) for matches in the Super League, Premier League, La Liga, Serie A, Bundesliga, Ligue 1 and Champions League, season 2026–27.

The app is a single page (`index.html`) that reads two data files. GitHub Pages publishes it as is; there is nothing to build.

Current version: **v2.0** (22 Dec 2026), a new app on the same data. The last v1 is commit `102eef8`. How the app was built, version by version: [CHANGELOG.md](CHANGELOG.md).

## Files

| File | What it is |
|---|---|
| `index.html` | The app: Watch (the tab it opens on: the good matches of the last seven days, best first, and the three most promising of the next seven), Leagues (the last seven days as one coloured box per match; each league has its own page, and so does each team) and Mine (saved matches, own teams, watched matches; stored on the phone); Options (colours, badges) and the daily updates (bell) are on Watch. A match opens in place as a card, one at a time. `DERBIES` in it is also read by `scripts/daily.py` |
| `data/matches.json` | Every match with its rating, breakdown and (from 23 Nov 2026) per-team figures `x`: `{ "season", "updated", "matches": [ ... ] }` |
| `data/fixtures.json` | Upcoming fixtures per league for at least the next seven days, used for the predictions: `{ "<league>": { "c", "r", "matches": [ { "h", "a", "d", "t", "r", "id"?, "pv"? } ] } }`; a fixture is matched to a stored match by its id, which the app builds from the date and teams in the same format as a match id (`"2026-12-06_sl_lausanne-sion"`) unless the fixture carries its own `id`, so the same pairing can come round again later in the season; a fixture's own `r` is its round, so a league can have two rounds in one week (the league's `r` applies to fixtures without one); `t` is the kickoff time in Swiss time (`"18:00"`), left out while not known (the app then shows "n/a"); `pv` (optional) is the spoiler-free preview shown in the window of a match still to come |
| `data/runs.json` | Log of the daily update runs (start, end, ok, matches added per league), shown under the bell: `{ "runs": [ { "d", "start", "end", "ok", "added", "ids", "note", "skipped" } ] }`; `ids` are the matches the run added, marked "New" on Watch that day; `skipped: true` marks a day with nothing scheduled, where the update stopped before any research |
| `scripts/rate.py`, `scripts/daily.py` | The rating model, and the bookkeeping of the daily task: what to research, checks, positions, storing, run log (`python3 scripts/daily.py -h`) |
| `docs/` | Instructions the daily task reads only when it needs them: Champions League, highlights links |
| `fonts/` | Asap and Asap Condensed (SIL Open Font License, `OFL.txt`), reduced to the Latin characters |
| `manifest.webmanifest`, `icons/` | Make the page installable as an app (name, icon, full screen) |
| `sw.js` | Offline cache: the app still opens without a connection, with the last data it saw |

## Match format

```json
{ "id": "2026-11-22_sa_atalanta-inter", "c": "sa", "r": 12, "d": "2026-11-22",
  "h": "Atalanta", "a": "Inter", "rt": 9.2, "s": "4 – 4",
  "w": [["Starting score", "3.0"], ["Goals", "+3.2"]],
  "q": "Atalanta+Inter+highlights+DAZN+Fussball" }
```

League codes: `sl` Super League, `pl` Premier League, `ll` La Liga, `sa` Serie A, `bl` Bundesliga, `l1` Ligue 1, `cl` Champions League. Champions League rounds: 1–8 league phase, 9/10 play-offs, 11/12 round of 16, 13/14 quarter-finals, 15/16 semi-finals (first/second leg), 17 final; clubs from the six leagues use the same names as in their league; `x.so: true` marks a match decided on penalties. `rt` is `null` for matches not played or not rated yet. `q` is the YouTube search for the highlights (`null` for the Bundesliga). `v` (optional, from 21 Dec 2026) is the id of the highlights video on YouTube: when it's there, the app opens that video directly instead of the search. Bundesliga matches only have a highlights link when DAZN Bundesliga has put the match on YouTube (two or three per matchday). `p` is the rating before the model of 30 Dec 2026 (matches played until then). Team names are stored in full; the page shortens them for display.

## Daily update

Each morning the scheduled task first checks whether any of the leagues had a match scheduled yesterday; if not, it only logs a skipped run. Otherwise it adds yesterday's matches to `data/matches.json` (and keeps `data/fixtures.json` filled with every league's fixtures for at least the next seven days, rounds included) and commits the data files. Every good match of the last seven days (7.0 or higher) and every match of the favourites (`FAVOURITES` in `scripts/daily.py`) gets a teaser (`sum`): 15–34 words that say what kind of match it is (goals, expected goals, shots, drama as a whole) and lead up to the advice (full match, highlights, skip), without the number of goals, single events, the table or when something happens. `daily.py` rejects texts that break this. For all other matches the app builds such a text from the figures (`describe` in `index.html`). The five most promising fixtures and the favourites get a preview (`pv`, 15–34 words: what to expect and whether to plan for it), which never mentions recent results or the table; for the others the app builds one (`ahead`). GitHub Pages republishes within a minute or two, and the app picks up the new data the next time it is opened.

## Preview locally

```
python3 -m http.server 8000
```

then open http://localhost:8000.
