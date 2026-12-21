# Daily task: Champions League

Read only when `daily.py status` lists a `cl` match, or when a `cl` fixture has to be added.

- **Names:** clubs from the six leagues keep their league spelling ("Man United", "Atletico Madrid", "Bayern", "PSG" …); the others as stored: "AEK Athens", "Bodo/Glimt", "Club Brugge", "Fenerbahce", "Feyenoord", "Galatasaray", "LASK", "PSV", "Porto", "Sabah", "Shakhtar", "Slavia Praha", "Slovan Bratislava", "Sporting CP", "Viking".
- **Round `r`:** league phase 1–8; knockouts (first/second leg) 9/10 play-offs, 11/12 round of 16, 13/14 quarter-finals, 15/16 semi-finals, 17 final.
- **Extra time:** goal minutes as shown ("105", "120+1"). Decided on penalties: `"so": true`; shootout goals are not goals.
- **If Fotmob and ESPN have nothing:** UEFA's match data: `match.uefa.com/v5/matches?competitionId=1&seasonYear=2027&fromDate=<date>&toDate=<date>` (match ids), then `match.uefa.com/v5/matches/<id>?nc=<today>` (goals, penalties, own goals, red cards) and `uefa.com/newsfiles/UCL/2027/<id>_FR.pdf` (attempts, attempts on target).
- **Texts for a second leg:** may say whether the tie is still open or already decided going in; never the first-leg score, the aggregate or who goes through.
