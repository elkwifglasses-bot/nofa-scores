#!/usr/bin/env python3
"""nofa scores - Watchability rating (0-10), the model the daily task uses.

Usage
  python3 scripts/rate.py new.json > rated.json   # rate match objects (list) -> same list with "rt" and "w" filled in
  python3 scripts/rate.py --check data/matches.json  # re-rate stored matches, report how many differ (no scores printed);
                                                     # matches without per-team figures (x, before 23 Nov 2026) can't be
                                                     # re-rated and are counted separately

Input: match objects as stored in data/matches.json, with "c" and "x" (per-team figures: gm, xg, bc, sot, sh, rc, ps, pm,
dis, var, pos; x.derby; x.so true for a Champions League match decided on penalties). Optional "rep": "few" when only a match report described the chances (and said few / dull).
A match with no goal minutes for either team and no chance figures at all is left not rated (rt null, w []).
How it works: points for goals, late goals, twists, closeness, chances, drama and stakes; a bonus for what the match does best, so it
can be good for one reason (chances, goals, twists or drama); then a fixed curve that makes the ratings a bell curve.

Bands in the app: 8.5+ must-watch, 7.0-8.4 good, 4.5-6.9 medium, 3.0-4.4 weak, below 3.0 skip.
"""
import json, math, sys

LEAGUE_SIZE = {'cl': 36, 'sl': 12, 'pl': 20, 'll': 20, 'sa': 20, 'bl': 18, 'l1': 18}
# Stakes zones per league (3 Dec 2026): (team in top/bottom k, both teams in top/bottom kk)
STAKES_ZONES = {'cl': (8, 8), 'sl': (2, 3), 'bl': (3, 4), 'l1': (3, 4), 'pl': (3, 5), 'll': (3, 5), 'sa': (3, 5)}

# Rounds per season (30 Dec 2026): what the table puts at stake counts half until the middle of the season, then grows steadily to
# one and a half times on the last round. For the Champions League the league phase counts as the season; its knockouts stay at 1.
ROUNDS = {'cl': 8, 'sl': 38, 'pl': 38, 'll': 38, 'sa': 38, 'bl': 34, 'l1': 34}


def growth(c, r):
    n = ROUNDS.get(c, 38)
    if c == 'cl' and (r or 0) > n: return 1.0
    return 0.5 + max(0.0, min(1.0, 2 * (r or 0) / n - 1))


def stakes(derby, one, both, f):
    """Points for what is at stake: derby 0.4, a team at the top or bottom 0.2, both of them 0.4 (the table times growth f)."""
    return r1(min((0.4 if derby else 0) + f * ((0.2 if one else 0) + (0.4 if both else 0)), max(0.6, 0.6 * f)))


def minute(s):
    """'45+2p' -> (45, 2); '78og' -> (78, 0)."""
    t = ''.join(ch for ch in str(s) if ch.isdigit() or ch == '+')
    base, _, extra = t.partition('+')
    return int(base or 0), int(extra or 0)


def sign(v):
    return ('+' if v >= 0 else '-') + '%.1f' % abs(v)


def r1(v):  # round half up to one decimal
    return math.floor(v * 10 + 0.5 + 1e-9) / 10


def plural(n, word):
    return '%d %s%s' % (n, word, '' if n == 1 else ('es' if word.endswith('ch') else 's'))


def band(v, cuts):
    """cuts: list of (upper bound exclusive, points); last entry is the top band."""
    for ub, pts in cuts[:-1]:
        if v < ub:
            return pts
    return cuts[-1][1]


# The fixed curve (30 Dec 2026) that turns a match's points into its rating: set once from the 972 matches played by then, so that
# ratings follow a bell curve around 6.1 (about 30 % reach 7.0, 15 % stay below 4.5). It never moves with new matches.
CURVE = [(2, 1.3), (3, 2.7), (4, 4.2), (5, 5.2), (6, 5.9), (7, 6.4), (8, 7.0), (9, 7.5), (10, 8.0), (11, 8.5), (12, 9.0), (13, 9.5), (14.5, 9.9)]


def curve(t):
    t = min(max(t, CURVE[0][0]), CURVE[-1][0])
    for (a, u), (b, v) in zip(CURVE, CURVE[1:]):
        if t <= b:
            return r1(u + (v - u) * (t - a) / (b - a))


def strengths(goals, ch, drama, twists, shots):
    """How much a match stands out (0-1) in each of four ways to be good; ch, drama and twists in rating points."""
    cl = lambda v: max(0.0, min(1.0, v))
    c = cl((ch - 0.3) / 0.6)
    if shots is not None:
        c = max(c, cl((shots - 27) / 11))
    return {'chances': c, 'goals': 1.0 if goals >= 6 else 0.5 if goals == 5 else 0.0,
            'twists': cl(twists - 1), 'drama': cl((drama - 0.4) / 0.6)}


def finish(w, goals, shots):
    """Bonus for the biggest strength (up to 2.0) and the second (up to 0.5), then the curve. w: the points so far; adds its lines."""
    sm = lambda *k: sum(float(p[1]) for p in w if p[0].split(' (')[0] in k)
    s = strengths(goals, sm('Chances'), sm('Drama', 'Penalty shootout'), sm('Late goals', 'Equalisers & lead changes', 'Comeback'), shots)
    for (k, v), top in zip(sorted(s.items(), key=lambda e: -e[1]), (2.0, 0.5)):
        if r1(top * v) > 0:
            w.append(['Strength: ' + k, sign(r1(top * v)), 'biggest strength' if top == 2.0 else 'second strength'])
    t = r1(sum(float(p[1]) for p in w))
    rt = curve(t)
    if r1(abs(rt - t)) > 0:
        w.append(['Bell curve', sign(rt - t), 'total %.1f' % t])
    return rt, w


def chances(x, rep):
    h, a = x['h'], x['a']
    both = lambda k: h.get(k) is not None and a.get(k) is not None
    if both('xg'):
        v = round(h['xg'] + a['xg'], 2)
        # under 1.5 -0.5 / 1.5-2.5 0 / 2.5-3.5 +0.3 / 3.5-4.5 +0.6 / over 4.5 +0.9
        pts = -0.5 if v < 1.5 else 0.0 if v <= 2.5 else 0.3 if v <= 3.5 else 0.6 if v <= 4.5 else 0.9
        lab = 'xG %.1f' % v
        return pts, lab, lab
    if both('bc'):
        v = h['bc'] + a['bc']; lab = plural(v, 'big chance')
        return band(v, [(2, -0.5), (4, 0.0), (6, 0.3), (8, 0.6), (None, 0.9)]), lab, lab
    if both('sot'):
        v = h['sot'] + a['sot']; lab = '%d on target' % v
        return band(v, [(6, -0.5), (9, 0.0), (12, 0.3), (15, 0.6), (None, 0.9)]), lab, lab
    if both('sh'):
        v = h['sh'] + a['sh']; lab = plural(v, 'shot')
        return band(v, [(18, -0.5), (25, 0.0), (31, 0.3), (37, 0.6), (None, 0.9)]), lab, lab
    if rep == 'few':
        return -0.5, 'report: few chances', 'report: few chances'
    return 0.0, None, None


def rate(m):
    x = m.get('x') or {}
    h, a = x.get('h') or {}, x.get('a') or {}
    gl = sorted([(minute(s), 'h') for s in (h.get('gm') or [])] + [(minute(s), 'a') for s in (a.get('gm') or [])])
    has_stats = any(t.get(k) is not None for t in (h, a) for k in ('xg', 'bc', 'sot', 'sh'))
    if h.get('gm') is None and a.get('gm') is None and not has_stats:
        return None, []
    w = [['Starting score', '3.0']]
    T = 3.0

    def add(label, v, what):
        nonlocal T
        if abs(v) < 1e-9:
            return
        T += v
        w.append([label, sign(v), what])

    nh, na = len(h.get('gm') or []), len(a.get('gm') or [])
    add('Goals', 0.4 * (min(nh, 4) + min(na, 4)), plural(nh + na, 'goal'))

    # 2 + 3: walk the goals in order
    sh_, sa_ = 0, 0
    late, late_n, eq_n, lc_n, eqlc = 0.0, 0, 0, 0, 0.0
    deficit = {'h': 0, 'a': 0}
    at75 = None
    for (mn, ex), t in gl:
        if mn >= 75 and at75 is None:
            at75 = abs(sh_ - sa_)
        before = abs(sh_ - sa_)
        was_level_not_00 = sh_ == sa_ and (sh_ + sa_) > 0
        if t == 'h': sh_ += 1
        else: sa_ += 1
        is_eq = sh_ == sa_
        is_lc = was_level_not_00  # go-ahead goal after an equaliser
        for k, d in (('h', sa_ - sh_), ('a', sh_ - sa_)):
            deficit[k] = max(deficit[k], d)
        if mn >= 75:
            late_n += 1
            late += (0.6 if before <= 1 else 0.2) + (0.2 if is_eq or is_lc else 0)
        elif is_eq or is_lc:
            eqlc += 0.5
            if is_eq: eq_n += 1
            else: lc_n += 1
    if at75 is None:
        at75 = abs(sh_ - sa_)
    capped = late > 1.5 + 1e-9
    add('Late goals', min(late, 1.5), plural(late_n, 'goal') + ' from 75′' + (', capped at 1.5' if capped else ''))
    parts = ([plural(eq_n, 'equaliser')] if eq_n else []) + ([plural(lc_n, 'lead change')] if lc_n else [])
    add('Equalisers & lead changes', min(eqlc, 1.0), ' · '.join(parts))

    # 4 comeback: largest deficit a team overturned
    best, what = 0.0, ''
    for k, res in (('h', sh_ - sa_), ('a', sa_ - sh_)):
        d = deficit[k]
        if d >= 2 and res >= 0:
            v = (1.2 if res > 0 else 0.8) if d >= 3 else (0.8 if res > 0 else 0.5)
            if v > best:
                best, what = v, 'from %s down to %s' % (d if d < 3 else '3+' if d > 3 else 3, 'win' if res > 0 else 'draw')
    if best:
        what = what.replace('from 3+ down', 'from 3+ down')
    add('Comeback', best, what)

    margin = abs(sh_ - sa_)
    # score at half time (goals up to 45+ stoppage), for the 'decided early' dullness rule
    ht_h = sum(1 for (mn, ex), t in gl if mn <= 45 and t == 'h')
    ht_a = sum(1 for (mn, ex), t in gl if mn <= 45 and t == 'a')
    cl, cw = 0.0, []
    if margin <= 1: cl += 0.5; cw.append('margin 0–1')
    if at75 <= 1: cl += 0.2; cw.append('close at 75′')
    add('Close match', cl, ' · '.join(cw))
    add('One-sided', -0.5 if margin >= 3 else 0.0, 'margin 3 or more')

    cp, clab, cwhat = chances(x, m.get('rep'))
    if clab:
        add('Chances (%s)' % clab, cp, cwhat)

    # 8 drama
    rc = len(h.get('rc') or []) + len(a.get('rc') or [])
    pen = sum((t.get('ps') or 0) + (t.get('pm') or 0) for t in (h, a))
    dis = sum(t.get('dis') or 0 for t in (h, a))
    var = sum(t.get('var') or 0 for t in (h, a))
    dr = min(1.5, 0.4 * rc + 0.3 * pen + 0.2 * dis + 0.2 * var)
    names, whats = [], []
    for n, one, many, lab in ((rc, 'red card', 'red cards', 'red card'), (pen, 'penalty', 'penalties', 'penalty'),
                              (dis, 'disallowed goal', 'disallowed goals', 'disallowed goal'), (var, 'VAR award', 'VAR awards', 'VAR award')):
        if n:
            names.append(lab + (' ×%d' % n if n > 1 else ''))
            whats.append('%d %s' % (n, one if n == 1 else many))
    if dr:
        add('Drama (%s)' % ', '.join(names), dr, ' · '.join(whats))
    # Champions League knockouts (#72): extra time counts like normal time (goal minutes past 90 are late goals);
    # a penalty shootout (x.so true) adds drama on top, outside the drama cap
    if x.get('so'):
        add('Penalty shootout', 0.6, 'decided on penalties')

    # 9 stakes
    size = LEAGUE_SIZE.get(m.get('c'), 20)
    ph, pa = h.get('pos'), a.get('pos')
    one = both = False; sn = []
    if x.get('derby'): sn.append('derby')
    # top/bottom zones per league (STAKES_ZONES): Super League 2 / 3, Bundesliga and Ligue 1 3 / 4, the 20-team leagues 3 / 5
    k, kk = STAKES_ZONES.get(m.get('c'), (3, 5))
    wh = []
    if ph and pa:
        if any(p <= k or p > size - k for p in (ph, pa)):
            one = True; sn.append('top/bottom %d' % k); wh.append('team in %s %d' % ('top' if min(ph, pa) <= k else 'bottom', k))
        if (ph <= kk and pa <= kk) or (ph > size - kk and pa > size - kk):
            both = True; sn.append('both top/bottom %d' % kk); wh.append('both in %s %d' % ('top' if ph <= kk and pa <= kk else 'bottom', kk))
    if x.get('derby'): wh.insert(0, 'derby')
    st = stakes(x.get('derby'), one, both, growth(m.get('c'), m.get('r')))
    if st:
        add('Stakes (%s)' % ', '.join(sn), st, ' · '.join(wh))

    # (the low-score cap, which cut matches with at most one goal and few chances to 3.5, was removed on 3 Dec 2026;
    #  the dullness penalty below covers those matches)
    # 10 dullness (#60): goalless -0.6, few chances (combined xG under 1.0, or the fallbacks below) -0.5, decided early (no late goals, not close, and the eventual winner already led by 2+ at half time) -0.4;
    # at most -1.2
    dl, dw = 0.0, []
    if nh + na == 0: dl -= 0.6; dw.append('goalless')
    # few chances (#60): xG under 1.0; without xG the first figure both teams have (9 Dec 2026): no big chances, fewer than 3 shots
    # on target, fewer than 12 shots (set from the stored matches: as strict as xG under 1.0)
    have = lambda k: h.get(k) is not None and a.get(k) is not None
    if have('xg'):
        if h['xg'] + a['xg'] < 1.0: dl -= 0.5; dw.append('xG under 1.0')
    elif have('bc'):
        if h['bc'] + a['bc'] == 0: dl -= 0.5; dw.append('no big chances')
    elif have('sot'):
        if h['sot'] + a['sot'] < 3: dl -= 0.5; dw.append('under 3 on target')
    elif have('sh'):
        if h['sh'] + a['sh'] < 12: dl -= 0.5; dw.append('under 12 shots')
    ht_decided = (sh_ > sa_ and ht_h - ht_a >= 2) or (sa_ > sh_ and ht_a - ht_h >= 2)
    if late_n == 0 and cl == 0 and ht_decided: dl -= 0.4; dw.append('decided early')
    dl = max(dl, -1.2)
    if dl:
        w.append(['Dull match', sign(dl), ' · '.join(dw)])
    # 11 strengths and curve (30 Dec 2026)
    return finish(w, nh + na, h['sh'] + a['sh'] if have('sh') else None)


def main():
    if sys.argv[1:2] == ['--check']:
        ms = json.load(open(sys.argv[2]))['matches']
        diff, n, skipped = [], 0, 0
        for m in ms:
            if m.get('rt') is None:
                continue
            if not m.get('x'):
                skipped += 1
                continue
            n += 1
            rt, w = rate(m)
            if rt != m['rt']:
                diff.append((m['id'], m['rt'], rt, [e[0] for e in m['w']], [e[0] for e in w]))
        print('checked:', n, 'differ:', len(diff), '| not checkable (no x):', skipped)
        for d in diff[:int(sys.argv[3]) if len(sys.argv) > 3 else 0]:
            print(d)
        return
    ms = json.load(open(sys.argv[1]))
    for m in ms:
        m['rt'], m['w'] = rate(m)
        m.pop('rep', None)
    json.dump(ms, sys.stdout, ensure_ascii=False)


if __name__ == '__main__':
    main()
