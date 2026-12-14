import sys, collections, numpy as np, pandas as pd
sys.path.insert(0, '/home/user/Fantasy-s-/analysis')
from fantasy import MY_TEAM_ID, PLAYOFF_PERIODS, Data, Model, blend_rates, zscores, estimate_dispersion, match_day
from season import Season
d = Data(sys.argv[1]); Z = zscores(blend_rates(d)); m = Model(d, Z)
S = Season(m); ab = d.abbrev
pid = {r['name']: p for p, r in m.Z.iterrows()}
# Realistic availability: Luka back wk9 (miss ~1), Kawhi back from wk 11 (Dec 28) at health, Pritchard healthy
for mp in d.future_periods:
    if mp >= 9: m.avail[pid['Luka Doncic']][mp] = m.Z.loc[pid['Luka Doncic'], 'health'] * (0.75 if mp == 9 else 1)
    m.avail[pid['Kawhi Leonard']][mp] = m.Z.loc[pid['Kawhi Leonard'], 'health'] if mp >= 11 else 0
    m.avail[pid['Payton Pritchard']][mp] = m.Z.loc[pid['Payton Pritchard'], 'health']
fut = [mp for mp in d.future_periods if mp >= 9]
reg = [mp for mp in fut if mp not in PLAYOFF_PERIODS]
# 1) projected started games per week, every team (current rosters)
rows = {}
for t in d.teams:
    R = S.base[t]
    st = {mp: sum(m.starts(R, mp).values()) for mp in fut}  # counts days filled; ignores avail scaling
    exp = {mp: sum(n * m.avail[p][mp] for p, n in m.starts(R, mp).items()) for mp in fut}
    rows[ab[t]] = dict(reg_per_wk=np.mean([exp[mp] for mp in reg]), playoff_per_wk=np.mean([exp[mp] for mp in PLAYOFF_PERIODS]))
print(pd.DataFrame(rows).T.sort_values('reg_per_wk', ascending=False).round(1))
# 2) my daily load: expected healthy players playing each day vs 10 slots
mine = S.base[MY_TEAM_ID]
dow = lambda sp: pd.Timestamp(d.league['current_date'][:10]) + pd.Timedelta(days=sp - d.cur_sp)
load = []
for mp in fut:
    for day in d.period_days[mp]:
        teams = d.day_teams.get(day, frozenset())
        n = sum(m.avail[p][mp] for p in mine if m.team[p] in teams)
        load.append(dict(mp=mp, day=day, date=dow(day).date(), dow=dow(day).day_name()[:3], nba_games=len(teams)//2, my_players=n, open=max(0, 10 - n), overflow=max(0, n - 10)))
L = pd.DataFrame(load)
print('\nper weekday (reg season wk9-19): avg my players playing, open slots, overflow')
print(L[L.mp.isin(reg)].groupby('dow')[['nba_games', 'my_players', 'open', 'overflow']].mean().round(1))
print('reg season totals/wk: open', round(L[L.mp.isin(reg)].open.sum()/len(reg),1), 'overflow', round(L[L.mp.isin(reg)].overflow.sum()/len(reg),1))
print('\nplayoff weeks daily:'); print(L[L.mp.isin(PLAYOFF_PERIODS)][['mp','date','dow','nba_games','my_players','open','overflow']].round(1).to_string(index=False))
# 3) NBA teams whose games land on my open days (usable games) wk9-19 and playoffs
team_days = collections.defaultdict(list)
for _, r in L.iterrows():
    for t in d.day_teams.get(r.day, ()): team_days[t].append(r)
out = []
for t, rs in team_days.items():
    rs = pd.DataFrame(rs)
    rg = rs[rs.mp.isin(reg)]; po = rs[rs.mp.isin(PLAYOFF_PERIODS)]
    use = lambda x: float(np.minimum(1, x.open).sum())
    out.append(dict(team=t, reg_games=len(rg), reg_usable=round(use(rg),1), reg_pct=round(use(rg)/max(1,len(rg))*100), po_games=len(po), po_usable=round(use(po),1)))
O = pd.DataFrame(out).sort_values('reg_usable', ascending=False)
print('\nNBA teams ranked by games that would land on your open slots:'); print(O.to_string(index=False))
# my players' own teams
print('\nmy players:', sorted({(m.Z.loc[p,'name'], m.team[p]) for p in mine}, key=lambda x: x[1]))
