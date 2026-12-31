# nofa scores – changelog

nofa scores is a spoiler-free watchability rating for football matches (Swiss Super League, Premier League, La Liga, Serie A, Bundesliga, Ligue 1, and from December 2026 the Champions League). It's an installable web app published from this repository with GitHub Pages. A daily scheduled task rates the previous day's matches and writes them to `data/`.

This file records how the app was built: one entry per day, newest first, with the pull request (#) or issue that holds the details. The daily data commits ("Ratings …", "Run log …") aren't listed individually. Nothing here gives away a result.

---

## 22 December 2026: v2.0

A new app on the same data; the daily task and the rating model are unchanged.

- **Three tabs:** Watch (best of the last seven days, coming up), Leagues (a box per match, a page per league and team) and Mine (own teams, watched). They replace Highlights, Matches, Season and Favourites; the calendar and the real league tables are gone.
- **Match card:** a match opens in place as one big card and the page moves so that it's fully visible. The score sits in the breakdown.
- **Good and weak matches** stand out equally; everything in between is grey.
- **Colours:** Kick-off (default), Floodlights, Golden boot, Sunday league and Away kit; Boxing Day still comes on by itself from 24 to 26 December.
- **Font:** Asap, and Asap Condensed for headlines, names and ratings.
- **Badges and flags** are pentagons, tilted like the logo.
- **Teasers instead of reports:** the text on a played match says what kind of match it is (goals, xG, shots, drama) and leads up to the advice: full match, highlights or skip. No number of goals, single events, table positions or timing. Recent good matches have their own text, all others get one built from their figures.
- **New today:** matches added by the day's run are marked "New" on Watch; `runs.json` now lists their ids.
- **Faster:** on a weak connection the matches stored on the phone are shown at once and the new ones follow; facts, portraits and comparisons are worked out once per data load; the team search only hides rows. Leftovers of the old app removed.
- **Calmer cards:** match, team and league cards take a lighter shade of the background; only the rating is in the colour for good or weak, the Highlights button is white. On match cards the rating sits in a rounded box, like the small ones in the lists.
- **Ratings in boxes:** good matches have a bright box with the number in a dark shade of the theme, average and weak ones a grey box. Team and league cards show their average the same way.
- **Dark and light:** every theme has a light version, chosen in a popup in Options (system default, light or dark; system default for new users), with the themes as circles below. New theme: Extra time (violet).
- **Icons:** all from Lucide, now on the tabs as well.
- **Undo:** saving and marking as watched show a short message with an undo button.
- **Easier to tap and read:** rounds in the chart are 44 px wide, the "New" tag is larger.
- **Top bar:** logo, bell and options are on all three tabs and stay in place while scrolling; a thin line separates the bar from the page.
- **My taste:** after 20 verdicts Mine says what you value more or less than the model, and a switch adjusts all ratings by up to 1.2 points. Calculated on the phone; `data/` stays as it is.
- **The season so far:** league and team pages show every match of the season as a square; the counts of good, average and weak ones below open a list, the matches not watched yet first.
- **One colour:** all themes share a calm grey-blue background (light grey in light); the theme's bright colour marks good matches only, average ones are grey, weak ones a fainter grey.
- **Deeper accents:** strong colours with white numbers in the light version (yellow keeps dark ones), slightly richer ones in the dark version.
- **More Christmas (24 to 26 December):** real Christmas red for good matches, twinkling fairy lights under the top bar, a satin ribbon with a bow across the corner of good ratings (gold, green, blue, pink or purple; every match keeps its colour), icicles on the cards, real snowflakes among the dots, and fir trees with a Merry Christmas at the end of every page.
- **Quiet weeks:** Watch always shows the last 7 days. With no good match left it lists the three that came closest and says why, instead of switching to the best of the season.
- **Sort by date:** on a league page, "Last 7 days" and "Coming up" (was "Next 7 days") can be sorted by rating or by date; the choice is remembered.
- **Safer highlights:** the button says "Search YouTube" when it opens a search, where results can show scores, and "Highlights" only when it opens the video itself. The daily update now looks for the video of every good match (except the Premier League) and never takes one whose title gives something away.
- **Shorter league pages:** "Best of the season" is gone (tap the number of good matches at the top); "Last 7 days" and "Coming up" show five matches, the rest on demand.
- **New rating model (30 December):** a match can be good for one reason. On top of the points for everything that happens comes a bonus for its biggest strength (chances and shots, goals, twists or drama, up to 2.0) and its second (up to 0.5); shots now count too. A fixed curve then turns the points into a bell curve around 6.1: 29 % of matches reach 7.0 (24 % before), 15 % stay below 4.5 (21 %). The whole season is re-rated; `p` keeps the old rating, so earlier verdicts for My taste still refer to the number shown then.
- **Predictions and previews know chances:** how many chances both teams' matches usually bring now counts more than their goals, and the preview says so when both are known for it.
- **Shorter Watch tab:** the best five matches of the last 7 days and any good match of your teams; a button shows the rest.
- **One meaning for the accent colour:** the average of a team or league is coloured from 7.0, like a match (before: the best third). My teams has an Edit button next to the heading instead of a box.
- **Less said twice:** team and league cards no longer repeat the best match and team, and Watched no longer has a bar of your verdicts (My taste shows them).
- **Stakes grow with the season:** points for the top and bottom of the table count half until the middle of the season, then more with every round, up to one and a half times on the last one (at most 0.9 instead of 0.6). Derbies always count 0.4. In the Champions League this runs over the league phase; ratings, predictions and the season so far follow the same rule.
- **Open cards stand out more:** a slightly stronger card colour, a deeper shadow and more space around it. All actions are in one row: highlights, a tick for "I've watched it", and the breakdown.
- **Watched matches stay on Watch:** they keep their place in Worth watching, dimmed and marked "Watched". There are still five matches you haven't watched, and the best of those is the open card.
- **Breakdown without spoilers** (the button with the three bars, was "Why 8.9?" in a menu): it first shows goals, twists, chances, drama and stakes with one to three squares; "Reveal details" brings the exact points and then the button for the final score, grouped by the same five factors.
- **Save for later is gone:** one thing less to look after; Watch says what to watch next.
- **The advice has its own line** on the match card, just above the buttons.
- **No more jumping to the top of a long card:** when something opens in it, the page moves only as far as needed to show it.
- **Tap the rating** on an open card to open or close its breakdown; the breakdown has its own button to close it at the bottom.
- **The season's good matches are open from the start** on league and team pages.
- **Flags on Watch:** tap one to see only that league in both lists. Leagues without a match in the last or next 7 days are grey.
- **Breakdown:** "At stake" is now called "Stakes".
- **Breakdown:** "Bell curve" is now called "Gaussian calibration" (only the label, the data keeps the old name).
- **Backup:** Options can save and load what the phone remembers (teams, watched matches, colours).
- **Previews** follow the new texts and end with a plan: keep the evening free, wait for the rating, or no need to plan around it.
- **Font** is part of the app now, no longer loaded from Google. The older badge shapes are gone.
- **Did you know?** One fact a day at the bottom of Watch, and a portrait (nickname and description) of each team and league on its page, both computed from the ratings.
- **Bell:** opens the log of the daily updates.
- **Logo and app icon:** the same rounded pentagon as the badges and flags; the app icon is grey on dark instead of green.
- **Start screen:** the pentagon starts grey, takes the theme's colour in front of the club badges and grows into the first match card (2.5 s; a tap skips it).
- **Taken over from v1:** favourite teams and, where it still exists, the chosen colour scheme.

---

## 21 December 2026

- **Previews:** the window of a match still to come can show a short spoiler-free preview above the prediction. The daily task writes it once the earlier rounds are finished, from the table and the ratings so far; it never mentions recent results.
- **Summaries and previews** are from now on written only for the top five on Highlights and for the favourites (Liverpool, FC Basel, Inter). A played match without a summary shows its prediction instead.
- **Daily task:** the bookkeeping (positions, search links, checks, storing, run log) moved into `scripts/daily.py`, which also checks every text for spoilers. Fotmob is now the first source for a match.
- **Direct highlights links:** a match can now store the id of its highlights video (`v`), and the app opens that video instead of a YouTube search.
- **Bundesliga highlights:** links for the matches DAZN Bundesliga puts on YouTube (two or three per matchday), added from matchday 8 on; the daily task looks up the new ones after each matchday.
- **Other leagues:** from the round of 18–20 December on, direct links for the Super League and Champions League (SRF Sport) and for the bigger matches in Serie A, La Liga and Ligue 1 (DAZN Fußball). Matches without one, and the Premier League, keep the YouTube search.
- **Filled play symbol:** a filled play symbol, in the same grey as the outlined one, marks a direct link to the video; the outlined one opens the YouTube search. Explained in the ⓘ text.

---

## 18 December 2026

- **Favourites on Highlights:** the Highlights cards get the favourite highlight too: a grey line on the favourite team's side, running the card's full height and bending round both corners, with a grey tint fading out before the name (both sides when both teams are favourites).

---

## 16 December 2026

- **Graph header:** the round graph on the Season league card and the graph in the team window are now headed "Match ratings" instead of "Graph".

---

## 14 December 2026

- **Boxing Day colour scheme:** berry red → frost blue on a deep pine top bar, gold for the selected tab and favourites. It comes on by itself from 24 to 26 December and is only offered in Options on those days. Picking another scheme then is remembered for the rest of that year's holidays and doesn't change the usual choice; from the 27th the usual scheme is back.
- **Boxing Day extras:** while the scheme is on, the logo wears a Santa hat (top bar and start screen) and light snow falls over the app (not with reduced motion); both go with the scheme.
- **Boxing Day decorations:** icicles of random widths, lengths and spacing hang from a ledge of snow over the bottom edge of the top bar, and a drift of snow lies over the top edge of the tab bar, hanging over it here and there; both are drawn afresh at random on every start.

---

## 10 December 2026

- **Scroll fades:** when a tab's list is longer than the screen, its top edge (under the header or fixed top part) and bottom edge (above the tab bar) fade into the background, and only while there is more to scroll in that direction.
- **Rating:** "decided early" (the -0.4 in the dullness deduction) now needs the eventual winner to have led by 2+ at half time, not just no late goals; 20 stored matches re-rated.

---

## 9 December 2026 – Champions League (#72–#77)

- **Date bar:** when moving between days (swipe or ‹ ›), the date flies out to one side and the new one in from the other, inside the bar's middle cell; with reduced motion it just fades.
- **Skipping empty days:** the date bar spins through the skipped dates (fast, then slowing; at most ten) until the next match day flies in and settles.
- **Season tab icon:** a line chart instead of the trophy, which now only stands for the Champions League.
- **All leagues card:** a CL switch left of the average takes Champions League matches and teams in or out of the whole card (average, graph and its 7-day windows, team and match picks, Matches, Table); on by default, remembered.
- **Team window (later the same day):** the competition under the club's name is a dropdown for clubs in two competitions (e.g. La Liga / Champions League) – it replaces the separate button. The "#x by avg rating" line is gone from every team window.
- **The Champions League joins the app.** Its pill comes last in every pill row (Matches, Season, Favourites); in the day view its section comes first on matchdays. A plain cup icon stands in for a flag.
- **Matchdays 1–6 backfilled** (99 matches, rated with the usual model): goals, penalties and red cards from UEFA's match data, shots and shots on target from UEFA's full-time reports (one match with Fotmob xG instead). Positions are the league-phase table before each matchday. Highlight searches look for SRF Sport.
- **Rounds:** MD1–MD8 for the league phase; knockout labels PO·1, R16·2, QF·1, SF·2, F (stored as rounds 9–17).
- **Season tab:** a Champions League card with its graph, the 36-team table and its matches, like the other leagues.
- **Team window:** the Champions League is its own window – a club's Champions League matches don't show in its domestic window, and averages and ranks stay per competition. Clubs in both get a button under the name to jump between the two.
- **Favourites:** clubs keep their domestic league, with a small cup icon if they also play in the Champions League; the Champions League pill lists every club in it. 15 new badges for clubs from outside the six leagues.
- **Predictions:** from the Champions League's own average (none before its second matchday). Second legs take the first leg into account (a tie within one goal adds stakes, a tie decided by three or more takes them away).
- **Two-legged ties:** the match window links to the other leg, without an aggregate.
- **Rating model:** extra time counts like normal time; a penalty shootout adds 0.6. The dullness penalty's few-chances part (−0.5, xG under 1.0) now also works without xG: no big chances, else fewer than 3 shots on target, else fewer than 12 shots – as strict as the xG rule on the stored matches.

---

## 6 December 2026

- The selected league pill gets an outline in the scheme's accent colour, so it's easy to see which league is on.

---

## 4 December 2026 – colour schemes

- **Six colour schemes** in Options, with football names: **Pitch** (green → red, the default, now on a mid-grey top bar), **Golden boot** (gold → periwinkle on navy), **Floodlights** (mint → electric blue), **Kick-off** (candy pink → blue), **Sunday league** (amber → sky blue) and **Grassroots** (lime → blue). Teal and amber are gone; a phone that had one of them falls back to Pitch.
- **Accent colour:** every scheme has a third colour, kept apart from the rating colours, for the selected tab, the stars of your teams (also in the Favourites tab and the calendar) and the edge line on their match rows. Grey for Pitch, cream for Golden boot (coral at first, too strong).
- Options shows each scheme as three rounded boxes – good, weak and accent – next to its name; the "More options are coming" line is gone.
- Calendar: no "Tap a day to see it" hint. Match window: no league positions under the team names.
- Favourite highlight: the fade now lies on top of the row (flag, badge, name), and it also shows in the team and league windows.
- Team window: the date and round above each match are centred, and the favourite highlight reaches up so the match sits in its middle. Overview headers read "Most and least exciting team" and "Most and least exciting match".
- League view (Season → Matches): centred headers above the matches, by sort order – the day ("Sat 5 Dec · 7 matches"), the round ("Round 14 · 10 matches") or the band from the Key ("Must watch", "Worth it", "Average", "Weak", "Skip"; upcoming matches get "… · upcoming").
- Team window Matches list: the same centred headers – the day and round above each match in the date orders, the Key bands in the rating orders.

---

## v1.0 – 3 December 2026

### What v1.0 contains

- **Highlights tab** (the app opens on it)
  - **Played:** the five best rated matches of the last seven days. **Upcoming:** the five best predicted matches of today and the next six days, with kickoff times. All leagues together.
  - One card per match, styled like the match window; the five cards always fit on one screen.
- **Matches tab**
  - One day at a time, opening on today, split by league; each league section can be hidden and stays hidden on every day.
  - Today / Yesterday / Tomorrow in the date bar; ‹ › jump to the next day with matches; the calendar picks any day, with a ★ on the days your teams play.
  - League pills filter the day; matches still to come show a predicted rating in a dashed box, in half points.
- **Match window**
  - Spoiler-free summary, rating breakdown and highlights link; the score only on request.
  - For matches still to come: the predicted rating and why (league average, goals, stakes). From 3 Dec on, played matches also show how good their prediction was.
- **Season tab**
  - An All-leagues card and one card per league, each with Overview, Matches and Table (swipe to switch).
  - Overview: graph of the average rating per round, most exciting and most boring team and match. Matches: sortable list with an "Upcoming" switch. Table: all teams by average rating.
- **Team window:** Overview (ratings graph of the last ten matches, most exciting and most boring match, the table around the team) and Matches (all its matches, including those still to come).
- **Favourites:** their own tab; everywhere else a ★ by the name and a grey line on your team's side of the row.
- **Look and feel**
  - Four colour schemes: green → red, gold → periwinkle (navy top), teal → orange (blue-violet top), amber → magenta (petrol top). Selected buttons are grey; the selected tab in the bottom bar takes the scheme colour.
  - Pills, tab buttons and search stay fixed while the list below them scrolls; the green box behind a tab follows a swipe.
  - Start screen with the pentagon logo lined up with Android's icon, the tagline and the version number.
- **Daily task**
  - Rates the previous day's matches each morning with `scripts/rate.py` and writes a spoiler-free summary for each.
  - Keeps the fixtures of the next seven days, with kickoff times; skips days without matches.

### Key decisions

- **Spoiler-free first.** No score, scorer or winner is shown anywhere unless asked for (Show score). Summaries describe context, chances and drama, never the outcome.
- **Rating model (0–10, `scripts/rate.py`).** Every match is scored the same way:
  - start at 3.0
  - goals, late goals, equalisers and lead changes, comebacks
  - a close or one-sided match
  - chances (xG, or a fallback)
  - drama: red cards, penalties, VAR
  - stakes: table position, derbies
  - caps for low-scoring and very high scores
  - **dullness penalty (#60):** goalless −0.6, combined xG under 1.0 −0.5, decided early −0.4; at most −1.2
- **Bands (#60):** 8.5+ must-watch · 7.0–8.4 good · 4.5–6.9 medium · 3.0–4.4 weak · below 3.0 skip. This season: 4% / 19% / 55% / 21% / 2%.
- **Predicted ratings (#21, #60).** The league average so far + 5 × (0.37 × goals in the two teams' matches against the league average + 0.9 × stakes), shown in half points in a dashed box so a prediction is never mistaken for a rating. Stretched ×5 so predictions reach the good and weak colours; sorting uses the exact value.
- **Days, not rounds.** Browsing is by day. Rounds appear under the flag and in the Season graphs, where each match counts towards the round it was originally assigned to.
- **Data stays in this repository** (`data/matches.json`, `data/fixtures.json`, `data/runs.json`), so the app needs no server.
- **Sprints.** Changes are collected, tested and pushed together, not one by one.

---

## Development history

### 3 December 2026 – after v1.0
- **#62** Fixes from the code review: fixtures matched to matches by id (a pairing can come round again), league graph rounds and next-round point, data checks on load, offline/slow-network fallback, focus in pop-ups, portrait lock, predictions capped at 9.5, no team averages in the prediction window, dead code removed.
- **#63** Version number taken off the start screen again.
- Rating model: the low-score cap (at most one goal and few chances → 3.5) removed; the dullness penalty covers those matches. 16 stored matches re-rated.
- Rating model and predictions: stakes zones per league – team in top/bottom 2 and both in top/bottom 3 in the Super League, 3 and 4 in the Bundesliga and Ligue 1, 3 and 5 in the 20-team leagues (all were 2 and 4). The 68 matches with per-team figures re-rated.

### 3 December 2026 – v1.0
- **#61** Highlights tab, the tab the app opens on: Played / Upcoming, the five best matches of the last or next seven days, as large cards that fit on one screen.
- **#52** The green box behind a tab follows the finger while swiping.
- **#60** Rating model: a dullness penalty, all past matches converted; weak band 3.0–4.4. Predictions stretched ×5 and shown in half points.
- New gold → periwinkle scheme on a navy top; teal and amber get blue-violet and petrol tops; the mono scheme is gone. Selected buttons back to grey.
- Pills, tab buttons and search stay fixed while scrolling; no Favourites section in Matches and Season any more. Favourite matches get a grey line on your team's side; the calendar marks your teams' days with a ★.
- "Upcoming" instead of "predicted" on labels for matches still to come.
- League card and team window: more room between their parts, one header for most exciting and most boring.
- Version number on the start screen.

### 2 December 2026
- **#51, #53–#57** Swipe, calendar and team-window sprint: swiping moves only the content below the tabs; the team window gets Overview / Matches tabs; single-day calendar that swipes between months.
- Matches tab: the day view by league with Today / Yesterday / Tomorrow tags, no sort menu, the info button in the top bar; played matches show how good their prediction was.
- Season: league cards get Overview / Matches / Table tabs.
- `scripts/rate.py`: the rating model as a script, used by the daily task (which now runs on a smaller model).

### 28 November 2026
- **#30** Date orders sort by day only (not kickoff time), then by rating or prediction; "Date ascending / descending" everywhere instead of "Oldest / Newest first"; Season match lists get an "Incl. pred." switch for the matches still to come (league and All-leagues cards; the graph is unaffected).
- **#28** Season match lists: round under the flag.
- **#27** Counts are simply the number of matches in the list (no "to come"); favourites follow the list's order (Season: by rating); the All-leagues graph leaves out seven-day blocks with fewer than 12 matches; Season with All leagues shows only the summary card.
- **#26** Built-in derby list for the predictions (incl. El Clásico, Der Klassiker, Le Classique). Before, derbies were only known from a flag on recent played matches, so none counted.
- **#25** Prediction window shows each team's average rating instead of its table position; the All-leagues graph gets the next seven days as a predicted point.
- **#24** Predicted ratings instead of bolts (closes #21):
  - a new prediction model, with a "why" breakdown
  - next round and next match as predicted points on the graphs
  - a League avg switch on the team graph
  - the team window lists matches still to come
  - a simpler score view: penalties awarded, higher figures in green, no positions, VAR awards or derby line
- **#23** Played and upcoming matches are treated the same (one list, one sort menu). Also:
  - Calendar: periods of up to 14 days, with the seven days on each side outlined.
  - Season: an All-leagues graph, quiet boxplots with a switch, swiping between leagues, a sortable match list with Show more.
  - No graph animation; one 12px style for headings and small buttons.

### 27 November 2026
- **#22** Browse by seven days instead of rounds (closes #20):
  - "Last seven days" / "Next seven days"
  - calendar periods
  - sort menu with day headers
  - round under the flag
  - Season graphs of the average rating per round, with a round window
  - the team graph no longer jumps when a point is tapped
  - fixtures can carry their own round
- **#19** Back to the green app icon and dark start screen, keeping the logo exactly aligned with Android's icon.
- **#18** Matches tab icon: the football turned like the logo (closes #13).
- **#17** New icon URLs so installed apps fetch the new icon.
- **#16** Tried a white start screen with a black-on-white icon (brought together #14 and #15). Replaced by #19 the same day.
- **#12** New logo: a single pentagon on a turned ball, with the header, start screen, favicon and app icons all updated.

### 26 November 2026
- **#11** Start screen, kickoff times and skipped runs:
  - a smoother start screen (closes #10)
  - kickoff times under the weekday for matches still to come (closes #3)
  - the daily task only runs fully when matches were scheduled the day before (closes #7)
- The backlog moved to GitHub issues (#1–#9).

### 25 November 2026
- **Season and teams**
  - A team window with a ratings graph on top of its match list, both collapsible.
  - Club badges: own geometric greyscale badges instead of real logos.
- **Match window:** Summary tab, buttons at the bottom, Show score first with a divider, "Highlights".
- **Look and options**
  - Colour schemes in Options (five schemes from one central colour set).
  - Rating boxes with one 3:2 shape everywhere.
  - Title screen with a faded wall of club badges.
- **Predictions:** flames, then lightning bolts, for promising upcoming matches.
- **Data:** spoiler-free summaries for every match from 17 Nov on; fixes to two breakdowns.

### 24 November 2026
- **Redesign:** green top section with the date bar, update status and calendar; tab bar with Matches, Season, Favourites and Options.
- **Match window ("scoreboard card"):** league, round, date, both teams and a large rating; Show score, Breakdown and highlights.
- **Season and Favourites**
  - Tap a team for its window.
  - Expandable team tables.
  - Animated adding and removing of favourites.
- **Calendar:** any day can be picked, including the coming days with their predictions.
- **App behaviour**
  - A start screen, animations and swiping between days.
  - Every pop-up dims the page and closes with a tap outside.
  - Updates arrive right away (network first, reload once).
- The "Outlook" folded into the week view, with predictions for the coming matches.

### 23 November 2026
- The app is published: first upload of the installable web app and the ratings from 22 November.
- Before that, the ratings came as a daily email digest, which was switched off once the app replaced it.

---

## Not merged (kept for reference)

- **#14** App icon: black pentagon on white (its branch `icon-black-white` still exists).
- **#15** Start screen alignment, folded into #16.

## Open backlog at v1.0

- #1 League table view you can switch to
- #2 Team graph: compare match rating with league position or points won
- #4 Reconcile the two colour scales
- #5 Consistent pop-up patterns
- #6 Date bar tags (this week / today …) — partly covered by "Last seven days" / "Next seven days"
- #8 Detailed statistical analysis, especially forecasting
- #9 Add the Champions League
