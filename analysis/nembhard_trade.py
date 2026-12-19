import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fantasy import CATS, STATS, MY_TEAM_ID, Data, Model, blend_rates, zscores, estimate_dispersion, calibrate
from season import Season
X = sys.argv[1]
d = Data(X); Z = zscores(blend_rates(d)); m = Model(d, Z)
m.disp = estimate_dispersion(d, m); m.calib, _ = calibrate(d, m)
pid = {r['name']: p for p, r in m.Z.iterrows()}
K, P, N, H = (pid[n] for n in ['Kawhi Leonard', 'Payton Pritchard', 'Andrew Nembhard', 'Tyrese Haliburton'])
pl = pd.read_csv(os.path.join(X, 'players.csv')).set_index('player_id')
fut = d.future_periods
ANDY = int(m.Z.loc[N, 'fantasy_team_id'])
def setup(kawhi_back, hali_out_thru, nemb_boost):
    for mp in fut:
        m.avail[K][mp] = (0.8 * m.Z.loc[K, 'health']) if (kawhi_back and mp >= 19) else 0.0
        m.avail[H][mp] = 0.0 if mp <= hali_out_thru else m.Z.loc[H, 'health']
        m.avail[P][mp] = m.Z.loc[P, 'health']
    m.rate[N] = base_N.copy()
    S = Season(m); S._wk.clear(); m._day_cache.clear() if hasattr(m, '_day_cache') else None
    if nemb_boost:  # with Hali out, Nembhard back to his 2025-26 starter line (the season Hali missed)
        s26 = np.array([pl.loc[N, 's26_' + s] / pl.loc[N, 's26_GP'] for s in STATS])
        orig_week = m.week
        def week(roster, mp, team_id=None, _o=orig_week):
            if N in roster and mp <= hali_out_thru:
                m.rate[N] = s26
            else:
                m.rate[N] = base_N
            if hasattr(m, '_day_cache'): m._day_cache.clear()
            return _o(roster, mp, team_id=team_id)
        m.week = week
    S.set_strong()
    return S
base_N = m.rate[N].copy()
print('model Nembhard rate', dict(zip(STATS, base_N.round(2))))
print('model Pritchard rate', dict(zip(STATS, m.rate[P].round(2))))
print(f"{'scenario':60s} reg_cats po_cats/wk  bye  title  | AST FG% TO FT% PTS 3PM (po)")
for kb in (False, True):
    for ho, nb in ((9, False), (13, False), (13, True), (15, True)):
        S = setup(kb, ho, nb)
        mine = list(S.base[MY_TEAM_ID]); andy = list(S.base[ANDY])
        tr = {MY_TEAM_ID: [p for p in mine if p != P] + [N], ANDY: [p for p in andy if p != N] + [P]}
        for lab, ov in (('keep Pritchard', None), ('trade for Nembhard', tr)):
            e = S.my_eval(override=ov); mc = S.monte_carlo(override=ov, n=8000)
            pw = e['po_weeks'] or 1
            cp = e['cat_po']
            tag = f"Kawhi {'back P19' if kb else 'OUT'}; Hali out thru P{ho}; Nemb {'s26' if nb else 'model'}"
            print(f"{tag:42s} {lab:18s} {e['reg_cats']:7.2f} {e['po_cats']/pw:6.2f} {mc[MY_TEAM_ID]['top2']:5.2f} {mc[MY_TEAM_ID]['title']:5.2f} | "
                  + ' '.join(f"{cp[c]/pw:.2f}" for c in ['AST','FG%','TO','FT%','PTS','3PM']), f"andy po{mc[ANDY]['playoffs']:.2f}")
        m.week = Model.week.__get__(m)
