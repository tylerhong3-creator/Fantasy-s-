import sys, os, numpy as np
sys.path.insert(0, '/home/user/Fantasy-s-/analysis')
from fantasy import (CATS, STATS, SI, MY_TEAM_ID, PLAYOFF_PERIODS, Data, Model, blend_rates, zscores,
                     estimate_dispersion, calibrate, matchup_win_prob)
from season import Season
d = Data(sys.argv[1])
Z = zscores(blend_rates(d)); m = Model(d, Z)
m.disp = estimate_dispersion(d, m); m.calib, _ = calibrate(d, m)
S = Season(m); S.set_strong()
pid = {r['name']: p for p, r in m.Z.iterrows()}
K, J, P, N = (pid[n] for n in ['Kawhi Leonard', 'Jrue Holiday', 'Payton Pritchard', 'Jusuf Nurkic'])
KRET = int(sys.argv[2]) if len(sys.argv) > 2 else 9
for mp in d.future_periods:
    m.avail[K][mp] = m.Z.loc[K, 'health'] if mp >= KRET else 0.0
fut = d.future_periods
mine = list(S.base[MY_TEAM_ID])
fa = m.Z[(m.Z.fantasy_team_id == 0) & (m.Z.injury_status != 'OUT')].sort_values('z_total', ascending=False).index[:40]

def period_cats(roster, mp):
    me = S.wk(MY_TEAM_ID, mp, roster)
    opps = [d.opponent(MY_TEAM_ID, mp)] if d.periods[mp]['type'] == 'regular' else S.strong[:5]
    pr_tot = 0.0; mw = 0.0
    for o in opps:
        pr = m.cat_probs(me, S.wk(o, mp, S.base[o]))
        pr_tot += sum(pr.values()) / len(opps); mw += matchup_win_prob(pr)[0] / len(opps)
    return pr_tot, mw

def evaluate(roster, stream=False):
    reg = po = mw = 0.0
    for mp in fut:
        if stream and mp > d.cur_mp:
            c, w = max(period_cats(roster + [f], mp) for f in fa)
        else:
            c, w = period_cats(roster, mp)
        if d.periods[mp]['type'] == 'regular': reg += c; mw += w
        else: po += c
    return reg, po, mw

def nurk_upside():
    """Nurkic at his current per-minute rates over 26 min (off the minutes restriction)."""
    r = m.Z.loc[N]; d2 = d.players.set_index('player_id').loc[N] if hasattr(d, 'players') else None
    return r

base = [p for p in mine]  # Kawhi on IR = not active
rows = []
def add(label, roster, stream=False):
    rows.append((label,) + evaluate(roster, stream))
add('Kawhi back, drop Jrue', [p for p in mine if p != J])
add('Kawhi back, drop Pritchard', [p for p in mine if p != P])
add('Kawhi back, drop Nurkic', [p for p in mine if p != N])
add('Kawhi back, drop Jrue+Pritchard, stream 1 spot', [p for p in mine if p not in (J, P)], True)
add('Kawhi back, drop Jrue+Nurkic, stream 1 spot', [p for p in mine if p not in (J, N)], True)
# Nurkic upside: scale his season per-minute counting stats to 26 min
saved = m.rate[N].copy()
import pandas as pd
pl = pd.read_csv(os.path.join(sys.argv[1], 'players.csv')).set_index('player_id').loc[N]
mins = pl['s27_MIN'] / pl['s27_GP']; scale = 26 / mins
m.rate[N] = np.array([pl['s27_' + s] / pl['s27_GP'] * scale for s in STATS])
S._wk.clear()
print('Nurkic upside rates/g:', dict(zip(STATS, m.rate[N].round(2))))
add('[Nurkic @26 min] Kawhi back, drop Jrue', [p for p in mine if p != J])
add('[Nurkic @26 min] Kawhi back, drop Pritchard', [p for p in mine if p != P])
add('[Nurkic @26 min] Kawhi back, drop Nurkic', [p for p in mine if p != N])
add('[Nurkic @26 min] drop Jrue+Pritchard, stream', [p for p in mine if p not in (J, P)], True)
m.rate[N] = saved; S._wk.clear()
b = rows[0]
print(f"{'scenario':58s} reg_cats  po_cats  score(reg+3po)  matchup_wins")
for r in rows:
    print(f"{r[0]:58s} {r[1]:8.2f} {r[2]:8.2f} {r[1]+3*r[2]:10.2f} {r[3]:8.2f}")
print('model per-game rates (blended):')
for n in ['Jusuf Nurkic', 'Jrue Holiday', 'Payton Pritchard']:
    p = pid[n]; print(n, round(m.Z.loc[p, 'z_total'], 2), dict(zip(STATS, m.rate[p].round(2))))
