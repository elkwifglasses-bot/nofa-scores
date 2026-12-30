#!/usr/bin/env python3
"""nofa scores - bookkeeping for the daily task, so that the task only has to research and write texts.

  daily.py status                 what there is to do today (also resets the state of the previous run)
  daily.py add new.json           check, complete and rate researched matches
  daily.py sums [sums.json]       without a file: the matches that need a teaser (good ones of the last seven days and favourites);
                                  with {"<id>": "text"} ({} if none): store them and the researched matches
  daily.py links [links.json]     without a file: matches to look up; with {"<id>": "<11-character video id>"}: store them
  daily.py fixtures fx.json       [{"c","h","a","d","t","r"}], t = Swiss time or left out; {"drop": "<id>"} removes one
  daily.py previews [pv.json]     without a file: facts of the fixtures that need a preview; with {"<id>": "text"}: store them
  daily.py log --start <UTC> [--fx YYYY-MM-DD] [--note TEXT] [--fail] [--skipped]

new.json: [{"c","h","a","d","score":"2-1","hg":["12","45+2p"],"ag":["78og"], and where found, each as [home, away]:
"xg","bc","sot","sh","dis","var","pm" (penalties missed), "rc":[["54"],[]]; "derby":true, "src":[urls]; seldom: "r", "pos",
"so":true (decided on penalties), "rep":"few"}]. Goals: p = penalty, og = own goal, listed for the team it counts for.
Everything not given is stored as null (red cards as none). Nothing is written when a check fails. Prints no results.
"""
import argparse, datetime as dt, json, os, re, sys, tempfile, unicodedata
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rate

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
STATE = os.environ.get('NOFA_STATE') or os.path.join(tempfile.gettempdir(), 'nofa-daily-state.json')
# Teasers are written for the good matches of the last seven days (the Watch tab) and for these teams, previews for the five most
# promising fixtures and these teams
FAVOURITES = {'Liverpool', 'FC Basel', 'Inter'}
ORDER = ['sl', 'pl', 'll', 'sa', 'bl', 'l1', 'cl']
PL_CHANNEL = {'Arsenal': 'Arsenal', 'Aston Villa': 'Aston Villa', 'Bournemouth': 'AFC Bournemouth', 'Brentford': 'Brentford FC',
    'Brighton': 'Brighton and Hove Albion', 'Chelsea': 'Chelsea FC', 'Coventry': 'Coventry City', 'Crystal Palace': 'Crystal Palace',
    'Everton': 'Everton', 'Fulham': 'Fulham FC', 'Hull': 'Hull City', 'Ipswich': 'Ipswich Town', 'Leeds': 'Leeds United',
    'Liverpool': 'Liverpool FC', 'Man City': 'Man City', 'Man United': 'Manchester United', 'Newcastle': 'Newcastle United',
    "Nott'm Forest": 'Nottingham Forest', 'Sunderland': 'Sunderland AFC', 'Tottenham': 'Tottenham Hotspur'}
Q_NAME = {'FC Basel': 'Basel', 'Deportivo La Coruna': 'Deportivo'}
DAZN = {'sa': {'Inter', 'Milan', 'Juventus', 'Napoli', 'Roma', 'Lazio'}, 'll': {'Barcelona', 'Real Madrid', 'Atletico Madrid'},
        'l1': {'PSG', 'Marseille', 'Lyon', 'Monaco'}}
BANNED = [r'\d\s*[–-]\s*\d', r'\b(won(?!.t\b)|wins?|winners?|winning|victor\w*|lost|loses?|losing|defeat\w*|beat|beats|beaten|drew|draws?|equalis\w*|'
    r'comebacks?|upset|rout|hat-trick|scorers?|scored|scores?|scoring|goalless|scoreless|penalt\w*|spot-kicks?|thriller|late|last-gasp|one-sided)\b',
    r'\b(took|takes|taking|in) the lead\b', r'\bled\b', r'\b(no|one|two|three|four|five|six|seven|eight|nine|\d+) goals?\b', r'\bgoal-?fest\b']
BANNED_PV = [r'\b(streaks?|unbeaten|winless|in form|out of form|in a row|recent\w*|last (week|time|match|game|round)|injur\w*|suspen\w*|predict\w*)\b']
# A teaser says what kind of match it is (goals, expected goals, shots, drama as a whole) and never names a single event, the table,
# the number of goals or when something happens
BANNED_SUM = [r'\b(red|yellow|second) cards?\b', r'\b(cards?|sent off|sending[- ]off|dismiss\w*|ten men|10 men|var|video|referee\w*|offside|disallowed|overturned|'
    r'own goal|crossbar|woodwork)\b', r'\b(first|second|opening|closing|final) (half|minutes?|quarter|stages|whistle)\b',
    r'\b(half-?time|the break|stoppage|injury time|added time|dying|until the end|last minute|surpris\w*|shock\w*|underdogs?|giant-?kill\w*)\b',
    r'-placed\b', r'\b(top|bottom) (of|half|three|four|five)\b', r'\bleaders?\b']
ORD = {w: i + 1 for i, w in enumerate('first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth '
    'fifteenth sixteenth seventeenth eighteenth nineteenth twentieth'.split())}


def die(msgs):
    print('NOTHING STORED. Fix and run again:\n- ' + '\n- '.join([msgs] if isinstance(msgs, str) else msgs)); sys.exit(1)

def path(n): return os.path.join(ROOT, n + '.json')
def load(n): return json.load(open(path(n), encoding='utf-8'))
def save(n, o):
    s = json.dumps(o, ensure_ascii=False, separators=(',', ':')); json.loads(s)
    with open(path(n), 'w', encoding='utf-8') as f: f.write(s)
def state():
    try: return json.load(open(STATE))
    except (OSError, ValueError): return {'pending': [], 'added': []}
def set_state(s): json.dump(s, open(STATE, 'w'), ensure_ascii=False)
def utc(): return dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def day(n=0): return (dt.datetime.now(ZoneInfo('Europe/Zurich')).date() + dt.timedelta(days=n)).isoformat()
def plus(d, n): return (dt.date.fromisoformat(d) + dt.timedelta(days=n)).isoformat()
def plain(s): return unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode()
def slug(s): return re.sub(r'[^a-z0-9]+', '-', plain(s).lower()).strip('-')
def mid(c, m): return m.get('id') or '%s_%s_%s-%s' % (m['d'], c, slug(m['h']), slug(m['a']))
def goals(s): return [int(v) for v in re.findall(r'\d+', s)] if s else None
def teams(M, c): return {t for m in M if m['c'] == c for t in (m['h'], m['a'])}
def all_fx(F): return [(c, f) for c in F for f in F[c].get('matches', [])]


def table(M, c, before):
    """Position of every team from the stored results; before = (date, kickoff); same-day matches
    count only when their kickoff is known to be earlier. Sorted like the app's table."""
    T = {}
    for m in M:
        if m['c'] != c or (c == 'cl' and m['r'] > 8) or not m.get('s') or (m['d'], m.get('_t') or '99') >= before: continue
        g = goals(m['s'])
        for t, f, a in ((m['h'], g[0], g[1]), (m['a'], g[1], g[0])):
            r = T.setdefault(t, [0, 0, 0]); r[0] += 3 if f > a else f == a; r[1] += f - a; r[2] += f
    return {t: i + 1 for i, t in enumerate(sorted(T, key=lambda t: (-T[t][0], -T[t][1], -T[t][2], t)))}


def query(m):
    if m['c'] == 'bl': return None
    n = lambda t: re.sub(r"['’.]", '', plain(Q_NAME.get(t, t)))
    ch = {'sl': 'SRF Sport', 'cl': 'SRF Sport', 'pl': PL_CHANNEL.get(m['h'], m['h'])}.get(m['c'], 'DAZN Fussball')
    return '+'.join(('%s %s highlights %s' % (n(m['h']), n(m['a']), ch)).split())


def text_errors(i, t, lo, hi, pos, extra=()):
    n, e = len(t.split()), []
    if not lo <= n <= hi: e.append('%s: %d words, must be %d-%d' % (i, n, lo, hi))
    for p in BANNED + list(extra):
        for x in re.finditer(p, t, re.I): e.append('%s: not allowed: "%s"' % (i, x.group(0)))
    for x in re.finditer(r'\b(\w+)-placed', t):
        if x.group(1).lower() in ORD and ORD[x.group(1).lower()] not in pos: e.append('%s: "%s" is not a position of these teams' % (i, x.group(0)))
    return e


def cmd_status(_):
    set_state({'pending': [], 'added': []})
    M, F, R = load('matches')['matches'], load('fixtures'), load('runs')['runs']
    y, t, have = day(-1), day(), {m['id'] for m in M}
    todo = sorted((f['d'], c, f['h'], f['a']) for c, f in all_fx(F) if f.get('d') and plus(y, -7) <= f['d'] <= y and mid(c, f) not in have)
    old = [mid(c, f) for c, f in all_fx(F) if f.get('d') and f['d'] < plus(y, -7)]
    fx = max([r['fx'] for r in R if r.get('fx')], default=None) if not R or not R[0].get('fx') else R[0]['fx']
    a, b = (max(plus(fx, 1), t) if fx else day(7)), day(7)
    dates = []
    while a <= b and len(dates) < 8: dates.append(a); a = plus(a, 1)
    print('yesterday %s, today %s' % (y, t))
    print('MATCHES TO RESEARCH: %d' % len(todo)); [print('  %s %s  %s vs %s' % x) for x in todo]
    if not any(x[0] == y for x in todo): print('  (no fixture stored for yesterday: do the one-search check)')
    print('FIXTURE DATES TO READ (last read %s): %s' % (fx, ', '.join(dates) or 'none'))
    no_t = [mid(c, f) for c, f in all_fx(F) if f.get('d') in (t, day(1)) and not f.get('t')]
    if no_t: print('KICKOFF TIME MISSING: ' + ', '.join(no_t))
    if old: print('OLDER THAN 8 DAYS, drop: ' + ', '.join(old))


def cmd_add(a):
    new, F, M = json.load(open(a.file)), load('fixtures'), load('matches')['matches']
    fx = {mid(c, f): f for c, f in all_fx(F)}
    err, out = [], []
    for n in new:
        c, i = n['c'], mid(n['c'], n); who = '%s vs %s' % (n['h'], n['a'])
        for t in (n['h'], n['a']):
            if t not in teams(M, c): err.append('%s: unknown team name "%s"' % (who, t))
        f = fx.get(i, {}); r = n.get('r', f.get('r', F.get(c, {}).get('r') if f else None))
        if r is None: err.append(who + ': not in the fixtures for that date, give "r" (round) or correct the date')
        sc = goals(n.get('score')); hg, ag = n.get('hg'), n.get('ag')
        if not sc or hg is None or ag is None: err.append(who + ': needs score, hg and ag'); continue
        if [len(hg), len(ag)] != sc[:2]: err.append(who + ': the goal list does not add up to the final score; use another source or leave the match out')
        for g in hg + ag + sum(n.get('rc') or [], []):
            if not re.fullmatch(r'\d{1,3}(\+\d{1,2})?(p|og)?', str(g)): err.append('%s: minute "%s"' % (who, g))
        if not n.get('src'): err.append(who + ': src missing')
        for k in ('xg', 'bc', 'sot', 'sh', 'dis', 'var', 'pm', 'pos', 'rc'):
            if n.get(k) is not None and (not isinstance(n[k], list) or len(n[k]) != 2): err.append('%s: %s must be [home, away]' % (who, k))
        out.append(dict(n, id=i, r=r, s='%d – %d' % (len(hg), len(ag)), _t=n.get('t') or f.get('t') or ''))
    if err: die(err)
    ids = {m['id'] for m in out}
    pool = [m for m in M if m['id'] not in ids] + out
    res = []
    for n in out:
        P = {} if n['c'] == 'cl' and n['r'] > 8 else table(pool, n['c'], (n['d'], n['_t']))
        def side(k):
            v = lambda f: n[f][k] if n.get(f) else None
            gm = sorted(map(str, n['hg' if k == 0 else 'ag']), key=rate.minute)
            return {'gm': gm, 'xg': v('xg'), 'bc': v('bc'), 'sot': v('sot'), 'sh': v('sh'), 'rc': [str(x) for x in (v('rc') or [])],
                    'ps': sum(g.endswith('p') for g in gm), 'pm': v('pm') or 0, 'dis': v('dis'), 'var': v('var'),
                    'pos': v('pos') or P.get(n['h' if k == 0 else 'a'])}
        x = {'h': side(0), 'a': side(1), 'derby': bool(n.get('derby'))}
        if n.get('so'): x['so'] = True
        m = {'id': n['id'], 'c': n['c'], 'r': n['r'], 'd': n['d'], 'h': n['h'], 'a': n['a'], 's': n['s'], 'q': query(n), 'x': x, 'src': n['src']}
        m['rt'], m['w'] = rate.rate(dict(m, rep=n.get('rep')))
        res.append(m)
    st = state(); st['pending'] = [m for m in st['pending'] if m['id'] not in ids] + res; set_state(st)
    print('%d matches ready. Next: daily.py sums' % len(res))


def facts(m):
    """What a teaser may use, plus the advice it has to lead to (as in verdict in index.html)."""
    h, w = (m.get('x') or {}).get('h') or {}, (m.get('x') or {}).get('a') or {}
    tot = lambda k: None if h.get(k) is None or w.get(k) is None else round(h[k] + w[k], 1)
    n, d = sum(goals(m['s'])), len((h.get('rc') or []) + (w.get('rc') or [])) + sum((s.get(k) or 0) for s in (h, w) for k in ('ps', 'pm', 'dis', 'var'))
    return {'id': m['id'], 'home': m['h'], 'away': m['a'], 'day': dt.date.fromisoformat(m['d']).strftime('%A'), 'rating': m['rt'],
        'derby': bool((m.get('x') or {}).get('derby')), 'expected_goals_total': tot('xg'), 'shots_total': tot('sh'),
        'goals': 'few' if n < 2 else 'some' if n < 4 else 'many', 'drama': 'none' if not d else 'a little' if d == 1 else 'a lot',
        'advice': 'full match' if m['rt'] >= 8 else 'highlights are enough' if m['rt'] >= 7 else 'highlights at most' if m['rt'] >= 4.5 else 'skip'}


def fav(m): return bool({m['h'], m['a']} & FAVOURITES)
def top5(L, key):
    """The first five by key, highest first, and whatever ties with the fifth."""
    L = sorted(L, key=key, reverse=True)
    return [m for m in L if len(L) < 6 or key(m) >= key(L[4])]


def need_sums(M, new):
    """Rated matches without a teaser: the good ones of the last seven days (the list on Watch, pickWeek in index.html) and new
    matches of the favourites. For all others the app builds a text from the figures (describe in index.html)."""
    return [m for m in M if m['rt'] is not None and not m.get('sum') and (m['rt'] >= 7 and m['d'] >= day(-7) or m['id'] in new and fav(m))]


def cmd_sums(a):
    st, D, F = state(), load('matches'), load('fixtures'); n0 = len(D['matches'])
    new, all_ = {m['id'] for m in st['pending']}, {m['id']: m for m in D['matches']}
    for m in st['pending']:
        for k in ('v', 'sum'):
            if all_.get(m['id'], {}).get(k): m[k] = all_[m['id']][k]
        all_[m['id']] = m
    need = need_sums(list(all_.values()), new)
    if not a.file:
        print('TEASERS TO WRITE: %d' % len(need)); [print(json.dumps(facts(m), ensure_ascii=False)) for m in need]; return
    S = json.load(open(a.file))
    err = ['no teaser for ' + m['id'] for m in need if m['id'] not in S]
    used = {m['sum'].lower(): i for i, m in all_.items() if m.get('sum')}
    for i, t in S.items():
        if i not in all_: err.append(i + ': no such match'); continue
        err += text_errors(i, t, 15, 34, [], BANNED_SUM)
        if used.setdefault(t.lower(), i) != i: err.append('%s: the same text as %s' % (i, used[t.lower()]))
    if err: die(err)
    for i, t in S.items(): all_[i]['sum'] = t
    if new or S:
        D['matches'] = sorted(all_.values(), key=lambda m: (m['d'], m['c'], m['id'])); D['updated'] = utc()
        for c in F: F[c]['matches'] = [f for f in F[c]['matches'] if mid(c, f) not in all_]
        save('matches', D); store_fx(F)
    st['added'] = sorted(set(st['added']) | new); st['pending'] = []; set_state(st)
    print('Stored. %d matches before, %d now, %d teasers.' % (n0, len(all_), len(S)))


def cmd_links(a):
    D = load('matches'); by = {m['id']: m for m in D['matches']}
    if a.file:
        L = json.load(open(a.file)); err = []
        for i, v in L.items():
            if i not in by or by[i]['c'] == 'pl': err.append(i + ': no such match, or Premier League')
            if not re.fullmatch(r'[\w-]{11}', v): err.append(i + ': not a video id')
        used = {m['v']: m['id'] for m in D['matches'] if m.get('v')}
        err += ['%s: this video already belongs to %s' % (i, used[v]) for i, v in L.items() if used.get(v, i) != i]
        if len(set(L.values())) != len(L): err.append('the same video is given for two matches')
        if err: die(err)
        for i, v in L.items(): by[i]['v'] = v
        D['updated'] = utc(); save('matches', D); print('%d links stored.' % len(L)); return
    added, out = set(state()['added']), []
    for m in D['matches']:
        if m.get('v') or not (m['id'] in added or m['d'] == day(-2)): continue
        p = [((m.get('x') or {}).get(k) or {}).get('pos') for k in 'ha']
        big = m['c'] in DAZN and ({m['h'], m['a']} & DAZN[m['c']] or all(v and v <= 6 for v in p)) and (m['rt'] or 0) >= 4.5
        # Every good match too, except in the Premier League: no channel that plays in Switzerland has titles without the score
        if m['c'] in ('sl', 'cl') or big or (m['c'] in DAZN and (m['rt'] or 0) >= 7): out.append(m)
    print('SEARCH (one each): %d' % len(out)); [print('  %s  round %s' % (m['id'], m['r'])) for m in out]
    bl = [m for m in D['matches'] if m['c'] == 'bl']; r = max(m['r'] for m in bl); bl = [m for m in bl if m['r'] == r]
    open_bl = [f for f in load('fixtures').get('bl', {}).get('matches', []) if f.get('r') == r and f['d'] <= day()]
    go = not open_bl and len(bl) >= 7 and max(m['d'] for m in bl) >= day(-3) and sum(1 for m in bl if m.get('v')) < 2
    print('BUNDESLIGA PLAYLIST: ' + ('look up matchday %d: %s' % (r, ', '.join(m['id'] for m in bl if not m.get('v'))) if go else 'skip'))


def store_fx(F):
    for c in F:
        F[c]['matches'].sort(key=lambda f: (f.get('d') or '9', f.get('t') or '99', f['h']))
        if F[c]['matches']: F[c]['r'] = F[c]['matches'][0].get('r', F[c].get('r'))
    save('fixtures', F)


def cmd_fixtures(a):
    F, M, L = load('fixtures'), load('matches')['matches'], json.load(open(a.file))
    have, err, n = {m['id'] for m in M}, [], 0
    for f in L:
        if f.get('drop'):
            for c in F: F[c]['matches'] = [x for x in F[c]['matches'] if mid(c, x) != f['drop']]
            continue
        c = f.get('c')
        if c not in ORDER: err.append('unknown league %s' % c); continue
        for t in (f['h'], f['a']):
            if t not in teams(M, c): err.append('%s: unknown team name "%s"' % (c, t))
        if not re.fullmatch(r'\d{4}-\d\d-\d\d', f['d']): err.append('date ' + f['d'])
        if f.get('t') and not re.fullmatch(r'\d\d:\d\d', f['t']): err.append('time ' + f['t'])
        if not isinstance(f.get('r'), int): err.append('%s vs %s: round missing' % (f['h'], f['a']))
        if err or mid(c, f) in have: continue
        E = F.setdefault(c, {'c': c, 'r': f['r'], 'matches': []})
        same = [x for x in E['matches'] if x['h'] == f['h'] and x['a'] == f['a'] and x.get('r') == f['r']]
        E['matches'] = [x for x in E['matches'] if x not in same]
        g = {k: f[k] for k in ('h', 'a', 'd', 't', 'r') if f.get(k)}
        if same and same[0].get('d') == f['d']: g = dict(same[0], **g)
        E['matches'].append(g); n += 1
    if err: die(err)
    store_fx(F); print('%d fixtures added or updated.' % n)


def chance_pts(m): return sum(float(p[1]) for p in m['w'] if p[0].startswith('Chances'))
def chance_team(ms, t):
    """How many more chances than usual in the league a team's matches have, in rating points (cpm in index.html)."""
    v = [chance_pts(m) for m in ms if t in (m['h'], m['a'])]; lg = sum(map(chance_pts, ms)) / len(ms)
    return (sum(v) + 3 * lg) / (len(v) + 3) - lg


def predictions(M, F):
    """Predicted ratings of the fixtures, the same calculation as predictInto in index.html (derbies are read from there)."""
    html = open(os.path.join(ROOT, '..', 'index.html'), encoding='utf-8').read()
    block = re.search(r'const DERBIES = \{(.*?)\n  \};', html, re.S).group(1)
    known = {c: re.findall(r"\['([^']+)', '([^']+)'\]", line) for c, line in re.findall(r'^\s*(\w\w): (.*)$', block, re.M)}
    out = {}
    for c in F:
        ms = [m for m in M if m['c'] == c and m['rt'] is not None]
        if not ms: continue
        T, G, derby = {}, {}, {frozenset(p) for p in known.get(c, [])}
        for m in ms:
            if (m.get('x') or {}).get('derby'): derby.add(frozenset((m['h'], m['a'])))
            g = goals(m['s'])
            for t, f, a in ((m['h'], g[0], g[1]), (m['a'], g[1], g[0])):
                r = T.setdefault(t, [0, 0, 0]); r[0] += 3 if f > a else f == a; r[1] += f - a; r[2] += f; G.setdefault(t, []).append(f + a)
        flat = [v for g in G.values() for v in g]; lg = sum(flat) / len(flat); lr = sum(m['rt'] for m in ms) / len(ms)
        tab = sorted(T, key=lambda t: (-T[t][0], -T[t][1], -T[t][2], t)); n = len(tab)
        pos = lambda t: tab.index(t) + 1 if t in T else -(-n // 2)
        gpm = lambda t: (sum(G.get(t, [])) + 3 * lg) / (len(G.get(t, [])) + 3)
        k, kk = rate.STAKES_ZONES.get(c, (3, 5))
        for f in F[c]['matches']:
            p = (pos(f['h']), pos(f['a'])); r = f.get('r', F[c].get('r')); gf = rate.growth(c, r)
            tb = (0.2 if min(p) <= k or max(p) > n - k else 0) + (0.4 if max(p) <= kk or min(p) > n - kk else 0)
            st = min((0.4 if frozenset((f['h'], f['a'])) in derby else 0) + gf * tb, max(0.6, 0.6 * gf))
            if c == 'cl' and r in (10, 12, 14, 16):
                g = next((goals(m['s']) for m in ms if m['r'] == r - 1 and m['h'] == f['a'] and m['a'] == f['h']), None)
                if g: st += 0.3 if abs(g[0] - g[1]) <= 1 else -0.3 if abs(g[0] - g[1]) >= 3 else 0
            v = lr + 5 * 1.5 * (chance_team(ms, f['h']) + chance_team(ms, f['a'])) / 2 + 5 * 0.2 * ((gpm(f['h']) + gpm(f['a'])) / 2 - lg) + 5 * 0.75 * (st - (0.03 + 0.14 * gf))
            out[mid(c, f)] = int(max(1, min(9.5, v)) * 10 + 0.5) / 10
    return out


def cmd_previews(a):
    F, M = load('fixtures'), load('matches')['matches']
    P = {c: table(M, c, ('9999', '')) for c in F}
    fx = {mid(c, f): (c, f) for c, f in all_fx(F)}
    if a.file:
        S, err = json.load(open(a.file)), []
        for i, t in S.items():
            if i not in fx: err.append(i + ': no such fixture'); continue
            c, f = fx[i]; err += text_errors(i, t, 15, 34, [], BANNED_PV + BANNED_SUM)
        if err: die(err)
        for i, t in S.items(): fx[i][1]['pv'] = t
        store_fx(F); print('%d previews stored.' % len(S)); return
    out, now = [], dt.datetime.now(ZoneInfo('Europe/Zurich')).strftime('%H:%M')
    pred = predictions(M, F)
    up = [i for i, (c, f) in fx.items() if i in pred and f.get('d') and (day(), now) <= (f['d'], f.get('t') or '99') and f['d'] <= day(6)]
    want = set(top5(up, lambda i: pred[i])) | {i for i in fx if fav(fx[i][1])}
    for i, (c, f) in fx.items():
        if i not in want: continue
        # only once the earlier rounds are finished and both teams have no other match before it, so that the positions stay right
        if f.get('pv') or not f.get('d') or not (day(), now) <= (f['d'], f.get('t') or '99') or f['d'] > day(7): continue
        if any(x.get('d') and x['d'] < f['d'] and (x.get('r', 0) < f.get('r', 0) or {x['h'], x['a']} & {f['h'], f['a']}) for x in F[c]['matches']): continue
        rows = [m for m in M if m['c'] == c and m.get('rt') is not None]
        info = lambda t: {'pos': None if c == 'cl' and f['r'] > 8 else P[c].get(t),
            'avg_rating': (lambda v: round(sum(v) / len(v), 1) if v else None)([m['rt'] for m in rows if t in (m['h'], m['a'])]),
            'goals_per_match_both_teams': (lambda v: round(sum(v) / len(v), 1) if v else None)([sum(goals(m['s'])) for m in rows if t in (m['h'], m['a'])])}
        met = [m['rt'] for m in rows if {m['h'], m['a']} == {f['h'], f['a']}]
        v = pred.get(i); full = rows and min(chance_team(rows, f['h']), chance_team(rows, f['a'])) > .06
        out.append({'id': i, 'prediction': v, 'advice': 'his team, he watches it anyway' if fav(f) else 'keep the evening free' if (v or 0) >= 7 else 'wait for the rating' if (v or 0) >= 5.5 else 'no need to plan around it',
                    'day': dt.date.fromisoformat(f['d']).strftime('%A'), 'round': f.get('r'), 'kickoff': f.get('t'), f['h']: info(f['h']), f['a']: info(f['a']),
                    'earlier_meetings_this_season_ratings': met, 'teams_in_table': len(P[c]), **({'both_known_for': 'matches full of chances - mention it'} if full else {}),
                    'league_avg_rating': round(sum(m['rt'] for m in rows) / len(rows), 1)})
    print('PREVIEWS TO WRITE: %d' % len(out)); [print(json.dumps(o, ensure_ascii=False)) for o in out]


def cmd_log(a):
    R, st, by = load('runs'), state(), {m['id']: m['c'] for m in load('matches')['matches']}
    if st['pending'] and not a.fail: die('there are matches without stored teasers: run sums first')
    ad = {}
    for c in ORDER:
        n = sum(1 for i in st['added'] if by.get(i) == c)
        if n: ad[c] = n
    e = [x for p in BANNED[:1] for x in re.findall(p, re.sub(r'\d{4}-\d\d-\d\d|\d+[–-]\d+ (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)', '', a.note))]
    if e: die('the note looks as if it holds a score')
    prev = next((r['fx'] for r in R['runs'] if r.get('fx')), None)
    o = {'d': day(-1), 'start': a.start, 'end': utc(), 'ok': not a.fail, 'added': ad, 'ids': [i for i in st['added'] if i in by], 'fx': a.fx or prev, 'note': a.note}
    if a.skipped: o['skipped'] = True
    R['runs'] = [o] + [r for r in R['runs'] if r.get('start') != a.start][:59]; save('runs', R)
    print('Logged: added %s, fx %s' % (ad or 'none', o['fx']))


p = argparse.ArgumentParser(); s = p.add_subparsers(dest='cmd', required=True)
s.add_parser('status')
for n in ('add', 'fixtures'): s.add_parser(n).add_argument('file')
for n in ('sums', 'links', 'previews'): s.add_parser(n).add_argument('file', nargs='?')
l = s.add_parser('log'); l.add_argument('--start', required=True); l.add_argument('--fx'); l.add_argument('--note', default='')
l.add_argument('--fail', action='store_true'); l.add_argument('--skipped', action='store_true')
if __name__ == '__main__':
    a = p.parse_args(); globals()['cmd_' + a.cmd](a)
