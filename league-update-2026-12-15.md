# LuKAT: league update, Dec 15 2026 (Week 9 vs SS, Tuesday)

*From the ESPN export of Dec 15. Model rerun in `analysis/report.md`.*

## Standings

**Week 8 ended a 2-7 loss to Andy.** The Sunday-night export showed 4-4-1; the final totals swung after that.

**You're now the #2 seed:**

| | |
|---|---|
| Your record | 40-31-1 in categories, 5-3 in matchups |
| Simon (#1) | 44-28 |
| All-play record | 2nd best |
| Top-2 seed (bye) | 83% |
| Title | 26% (29% after adding Tobias Harris) |
| Bryan's title odds | 35% |
| Simon's title odds | 29% |

## Week 9 vs Simon

- **Score now:** 3-6 after Monday. On Monday all 10 of your starters played (Powell 34, Davion 14 ast, Daniels 7/15/11).
- **Model:** **53% to win** (ESPN's simple projection says 4-5).

| Category | Your odds |
|---|---|
| AST | 87% |
| REB | 87% |
| 3PM | 82% |
| BLK | 69% |
| STL | 59% |
| TO | 38% |
| FT% | 18% |
| FG% | 9% |
| PTS | 7% |

**Your path to 5 categories:** REB + AST + 3PM + **BLK + STL**. Points, FG% and FT% are gone this week, so don't chase them.

## The move: drop Brooks, add Kelly Oubre Jr. (IND, plays Wed/Thu/Sun)

- **Win odds:** 53% → **about 59%**.
- **Oubre's line:** 12.7 pts, 1.0 stl, 1.0 blk, only 0.8 TO, .481 FG. He helps the categories that decide the week: STL, BLK, TO.
- **Why Brooks goes:** this week he only feeds PTS (lost at 7%) and 3PM (already won at 82%). Removing him costs the least of anyone on your roster (4.55 → 4.44 categories).
- **Alternative:** the model rates Luguentz Dort (ATL; steals, low TO) slightly higher, at 61%. He's a weaker player overall (9.6 pts on 38% FG), so Oubre is the safer pick.

## Trades (title odds 29% after the Harris pickup)

| You give | You get | From | Title odds |
|---|---|---|---|
| OG + Brooks | Amen Thompson | Juno (NYK) | 40% |
| OG + Powell | Alperen Sengun | Juno (NYK) | 40% |
| KAT + Pritchard | Scottie Barnes | Simon (SS) | 37% |
| OG + Pritchard | Devin Booker | John (NYX2) | 36% |

The OG + Powell deal uses Powell while he's coming off a 34-point game.

## Update Dec 19: Kawhi out until at least the All-Star break; Nembhard-for-Pritchard offer

**Kawhi.** He's now expected out at least until the All-Star break (period 18). Keep him in the IR slot, where he costs no active spot, so no one has to be cut "when he returns." He still matters for the title: the model gives 26% title odds if he never returns and about 52% if he's back around period 19 at reduced availability. Plan the regular season without him, but don't drop him.

**Offer: Andrew Nembhard (76Er) for Payton Pritchard.** Haliburton re-aggravated his left hamstring and will miss extended time.

Model (`analysis/nembhard_trade.py`, Dec 15 export):

| Scenario | Regular-season cats, keep → trade | Playoff cats/wk, keep → trade |
|---|---|---|
| Hali back now, Nembhard at model rates | 57.81 → 57.52 | 4.62 → 4.55 |
| Hali out through P13 (mid-Jan), model rates | 58.74 → 58.34 | same |
| Hali out through P13, Nembhard at 2025-26 line (16.9/7.7, .442) | 58.74 → 58.62 | same |
| Hali out through P15 (end of Jan), 2025-26 line | 58.74 → 58.78 | same |

Playoff categories, keep → trade:

| Category | Keep | Trade |
|---|---|---|
| AST | 51% | 60% |
| TO | 59% | 53% |
| PTS | 28% | 24% |
| 3PM | 71% | 68% |
| FG% | 50% | 50% |
| FT% | 25% | 24% |

Bye odds don't change (83-86%). The trade also slightly lowers Andy's playoff odds (−3 to −6 points), so it doesn't help a rival.

**Verdict:** About even. Nembhard wins you AST but costs you TO, PTS and 3PM in roughly equal measure. It only breaks even if Haliburton is out about 6+ weeks and Nembhard returns to last season's line. Pritchard is hot right now (19.0 ppg, .571 FG over the last 15 days) and has 11 playoff games to Nembhard's 10.

## Dec 19: last two days of week 9 vs SS (Dec 18 export)

**Fix:** ESPN's in-progress matchup totals in this export were stale (LK 367 PTS vs the real 548). `Data.current_partial` now uses the counted game logs whenever they're further along. Every model run since the week started had been seeing stale banked totals.

**State after Friday:** 5-4.

| Category | LK | SS | Outlook |
|---|---|---|---|
| PTS | 548 | 594 | swing |
| STL | 28 | 35 | swing |
| TO | 75 | 77 | swing |
| REB, AST, 3PM | | | locks |
| BLK | 20 | 19 | ~80% |
| FG%, FT% | | | likely lost |

**Games left:**
- Saturday: SS has just 2 games (Carter, da Silva). LK has 5 (Luka, Clingan, Daniels, Grimes, Powell).
- Sunday: SS fills ~10 slots. LK has 8 players with games.

**Model, win probability:**

| Plan | Win % |
|---|---|
| Grimes Saturday, then nothing | 64% |
| Grimes Saturday → Tobias Harris Sunday | 70.5% |
| Grimes Saturday → Brook Lopez or Peyton Watson Sunday | 70% |
| Grimes Saturday → Collin Gillespie Sunday (DTD) | 68% |
| Thybulle (DTD) Saturday → Harris Sunday | 72% |
| Dort both days | 70% |

Oubre is on waivers, so he can't be added.

**Plan:** Start all five Saturday players. Clingan and Daniels were on the bench Friday. On Sunday morning, drop Grimes and add Harris. For the rest of the season, Gillespie (12 playoff games) and Harris are the model's top free-agent adds.
