# Daily task: highlights links

`daily.py links` lists what to look up; look up nothing else. Store with `daily.py links links.json` (`{"<match id>": "<11-character YouTube id>"}`).

**Rules.** Home team, away team, competition, season and round (or a publication date within 3 days after the match) must all fit: old meetings of the same teams come up in every search. Never guess an id. Only the channels named here; no live streams, previews, simulations, interviews, shorts or whole-round compilations. **The title must be neutral:** never store a video whose title gives away the score, the winner, a scorer or what happened ("Comeback …", "… 2-1 …"); Lukas sees the title when the video opens. A match without a suitable video keeps its search link. Never copy anything about a video's content, title headline, preview image or description into notes or messages. Videos being unavailable where the task runs is expected and no reason to leave one out. Never get around a block, don't sign in, don't fetch YouTube's feeds.

## SEARCH list: one WebSearch (mode "extended") per match, all in parallel

- **sl, cl – SRF Sport** (posts every match). Query `SRF Sport Highlights <Home> <Away> Runde <N> Super League 2026/27 YouTube`; cl: `SRF Sport Highlights Champions League <Home> <Away> <Monat YYYY> YouTube`. German full club names ("Grasshopper Club Zürich", "BSC Young Boys"). Right result: youtube.com/watch with a description like "Viel Spass mit den Highlights des Spiels <Home> gegen <Away> aus Runde <N> der Super League 2026/27 auf SRF Sport" (cl: "Die Königsklasse auf SRF Sport! …"). "… auf blue Sport" is another channel.
- **sa, ll, l1 – DAZN Fußball** (posts the bigger matches). Query `<Home> <Away> <N>. Spieltag <Serie A | LALIGA | Ligue 1> DAZN Highlights YouTube <Monat YYYY> Spielverlauf`, German club names (AS Rom, Juventus Turin, SSC Neapel, Inter Mailand, Olympique Lyon …). Right result: youtube.com/watch with a German description like "Am <N>. Spieltag der Serie A …" or "Am <N>. Spieltag von LALIGA …", a few days old at most. French, Italian, Spanish or Japanese DAZN videos are other channels.

## BUNDESLIGA PLAYLIST: only when it says "look up"; one attempt per run

DAZN Bundesliga puts two or three matches of each matchday on YouTube, in the playlist "Bundesliga 2026/27", newest first: https://www.youtube.com/playlist?list=PLeqRmizbIEdA

- **First choice, the cloud browser** (`mcp__remote-browser__browser_navigate` and the others, via ToolSearch). Open the playlist. If videos are hidden as unavailable: "More actions" → "Show unavailable videos", then read the list as a snapshot, not a screenshot. Stop at the first entry of an older matchday. Accept nothing beyond declining cookies. WebFetch cannot read the playlist.
- **Without a browser:** at most 2 WebSearches (extended), e.g. `Am <N>. Spieltag der Bundesliga empfängt DAZN Highlights YouTube`. Only youtube.com/watch results clearly from DAZN Bundesliga for this matchday.
- Titles look like "SC Freiburg – VfB Stuttgart | Bundesliga | 14. Spieltag | DAZN Highlights" (or "… vs. … | Matchday 14 | …").

Run-log note, only when something was looked up: `Highlights links: sl 5, sa 4, bl 3 (browser)`; for bl say "(browser)" or "(search)".
