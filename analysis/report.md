# Lukawhi: rest-of-season analysis

Built from the ESPN export dated 2026-12-13 (scoring period 55, week 8 in progress). Re-run with `python3 analysis/run_analysis.py <export folder>`. All numbers come from the export only.

## Data checks

- Game logs (`counts_for_team=1`) vs `matchups.csv`: **70 of 80 team-weeks match exactly** (all 11 stat totals, games started, and FG%/FT% recomputed from makes/attempts). **10 mismatches**: see data_checks.csv.
- Completed weeks used for results: 1, 2, 3, 4, 5, 6, 7. Week 8 is partial: its banked totals are added to the projection for the 0 remaining days (today's unfinished games count as final).
- FG% and FT% are always summed makes / summed attempts.
- Matchup periods 5-22 are derived, not confirmed by ESPN. Playoff weeks 20-22 = 2027-03-08 to 2027-03-28. Anything about playoff schedules (games per team in weeks 20-22) depends on those boundaries and is flagged ⚠️.
- Players in the export: 400; with usable rates: 398. Game-to-game noise was measured from 3720 game-log rows; model noise vs real week-to-week swings:

| category | empirical_to_model_sd_ratio |
|---|---|
| PTS | 1.11 |
| REB | 1.15 |
| AST | 1.20 |
| STL | 0.98 |
| BLK | 1.13 |
| 3PM | 0.98 |
| FG% | 1.05 |
| FT% | 1.23 |
| TO | 1.16 |

Ratios above 1 mean real weeks swing more than pure game-to-game noise; the model uses max(1, ratio).

## My team identity

Record 38-24-1 (seed 1); all-play 348-209-10 (best in the league).

This week (week 8, vs 76Er, partly played): expected 4.5 categories, 50% chance to win the matchup.

Model outlook with the current roster: **5.15 categories per regular week**, **4.59 per playoff week** vs the likely playoff field (BBB, SS, CAL, NYK, TT). Playoff odds 100%, top-2 seed (bye) 87%, title 26%.

Season simulation (20,000 runs, current rosters):

| team | record | proj final cat wins | playoffs | top-2 seed | title |
|---|---|---|---|---|---|
| BBB (Bryan) | 35-28-0 | 95 | 100% | 48% | 34% |
| SS (Simon) | 37-26-0 | 97 | 100% | 63% | 29% |
| LK (Tyler) | 38-24-1 | 100 | 100% | 87% | 26% |
| NYK (Juno) | 30-33-0 | 84 | 66% | 1% | 4% |
| NYX2 (John) | 36-25-2 | 84 | 75% | 1% | 2% |
| BCn (Andrew) | 31-31-1 | 82 | 55% | 0% | 2% |
| 76Er (Andy) | 32-31-0 | 83 | 62% | 1% | 1% |
| CAL (Calvin) | 17-45-1 | 76 | 10% | 0% | 1% |
| TT (Eric) | 28-35-0 | 80 | 31% | 0% | 1% |
| LS (Sam) | 28-34-1 | 72 | 1% | 0% | 0% |

| category | rank wk1-3 | my avg/week | won in my matchups | all-play W-L-T | all-play win% | proj win% (my schedule) | proj win% (playoffs) | proj win% vs field | group |
|---|---|---|---|---|---|---|---|---|---|
| PTS | 5 | 644.100 | 2/7 | 33-30-0 | 52% | 51% | 28% | 49% | SWING |
| REB | 3 | 238.000 | 5/7 | 46-17-0 | 73% | 84% | 64% | 81% | LOCK |
| AST | 3 | 160.400 | 7/7 | 43-17-3 | 71% | 51% | 49% | 57% | SWING |
| STL | 1 | 45.300 | 6/7 | 45-15-3 | 74% | 64% | 62% | 66% | SWING |
| BLK | 3 | 28.400 | 5/7 | 45-16-2 | 73% | 69% | 48% | 64% | SWING |
| 3PM | 2 | 80.100 | 4/7 | 50-13-0 | 79% | 71% | 73% | 71% | LOCK |
| FG% | 5 | 0.473 | 4/7 | 38-25-0 | 60% | 53% | 49% | 59% | SWING |
| FT% | 9 | 0.777 | 2/7 | 22-41-0 | 35% | 24% | 27% | 26% | LOST CAUSE |
| TO | 7 | 81.300 | 3/7 | 26-35-2 | 43% | 48% | 59% | 48% | SWING |

Groups use the average of the regular-season and playoff projections: LOCK ≥ 70%, LOST CAUSE ≤ 30%, otherwise SWING.

**Who we are:** a deep, balanced Luka team. Strongest categories: REB (74%), 3PM (72%), STL (63%); locks: REB, 3PM. Weakest: FT% (25%), PTS (40%); lost causes: FT%. The categories that move the most per unit of talent are **AST**, **PTS** and **BLK** (one good specialist ≈ +0.10, +0.08, +0.06 categories a week). **Aim for** players whose value comes from AST, PTS and BLK. **Avoid paying for** STL or FT% specialists: the same quality of player adds only +0.04 / +0.04 a week there, because you already win them 63% / 25% of the time. Players who hurt FT% are acceptable if they bring AST or PTS: FT% is already your weakest category (25%), and an elite FT% specialist only moves it +0.04 a week, less than a specialist in AST (+0.10).

### Punt or stay balanced?

| strategy | moves | cats/reg week | cats/playoff week | matchup win % | still win punted cat |
|---|---|---|---|---|---|
| Current roster (no moves) |  | 5.15 | 4.59 | 68% |  |
| Balanced (best 2 waiver moves for all 9 cats) | add Tobias Harris / drop Jusuf Nurkic; add Collin Gillespie / drop Dillon Brooks | 5.30 | 4.76 | 71% |  |
| Punt PTS (best 2 waiver moves ignoring PTS) | add Collin Gillespie / drop Norman Powell; add Tobias Harris / drop Dillon Brooks | 5.20 | 4.71 | 70% | 34% |
| Punt REB (best 2 waiver moves ignoring REB) | add CJ McCollum / drop Jusuf Nurkic; add Collin Gillespie / drop Dillon Brooks | 5.22 | 4.74 | 69% | 74% |
| Punt AST (best 2 waiver moves ignoring AST) | add Brook Lopez / drop Jusuf Nurkic; add Tobias Harris / drop Payton Pritchard | 5.25 | 4.71 | 70% | 32% |
| Punt STL (best 2 waiver moves ignoring STL) | add Brook Lopez / drop Jusuf Nurkic; add CJ McCollum / drop Norman Powell | 5.14 | 4.79 | 67% | 57% |
| Punt BLK (best 2 waiver moves ignoring BLK) | add Collin Gillespie / drop Jusuf Nurkic; add Tobias Harris / drop Dillon Brooks | 5.30 | 4.76 | 71% | 72% |
| Punt 3PM (best 2 waiver moves ignoring 3PM) | add Tobias Harris / drop Dillon Brooks; add Tre Jones / drop Norman Powell | 5.17 | 4.57 | 69% | 56% |
| Punt FG% (best 2 waiver moves ignoring FG%) | add Collin Gillespie / drop Jusuf Nurkic; add Tobias Harris / drop Dillon Brooks | 5.30 | 4.76 | 71% | 48% |
| Punt FT% (best 2 waiver moves ignoring FT%) | add Brook Lopez / drop Dillon Brooks; add Collin Gillespie / drop Jusuf Nurkic | 5.25 | 4.77 | 70% | 27% |
| Punt TO (best 2 waiver moves ignoring TO) | add Collin Gillespie / drop Dillon Brooks; add Tobias Harris / drop Jusuf Nurkic | 5.30 | 4.76 | 71% | 55% |

Each strategy gets the same tools (the two best waiver moves), chosen to maximise that strategy's target categories; the columns then count all 9 categories honestly.

**Verdict:** Punt FT% scores best (5.25 vs balanced 5.30 per regular week). Consider it.

## Stats to target

| category | boost tested (≈ one good specialist) | extra cats / reg week | extra cats / playoff week | extra matchup wins ROS |
|---|---|---|---|---|
| AST | +7.0 AST per week | +0.098 | +0.098 | +0.26 |
| PTS | +19.9 PTS per week | +0.085 | +0.092 | +0.22 |
| BLK | +1.7 BLK per week | +0.063 | +0.071 | +0.17 |
| REB | +8.4 REB per week | +0.050 | +0.081 | +0.15 |
| TO | -2.7 TO per week | +0.063 | +0.062 | +0.15 |
| 3PM | +3.3 3PM per week | +0.061 | +0.049 | +0.16 |
| FG% | +2.3 extra made FG on the same attempts per week | +0.053 | +0.058 | +0.13 |
| FT% | +1.1 extra made FT on the same attempts per week | +0.044 | +0.046 | +0.09 |
| STL | +1.2 STL per week | +0.041 | +0.042 | +0.11 |

Boost = one standard deviation of that stat among the top 150 players, times 3.5 games a week.

**Focus on, in order:** 1. AST (+0.10/wk), 2. PTS (+0.08/wk), 3. BLK (+0.06/wk), 4. REB (+0.05/wk).

## Player rankings

Per-game values are rest-of-season blended rates. **z** = 9-cat value per game vs the top 150 players (FG%/FT% weighted by attempts). **ROS games** = remaining NBA games × availability. **VORP** = value above the 10th-best healthy free agent (z -2.39) × ROS games. **Cats vs best FA** = categories I'd lose (full simulation) if I swapped him for the best free agent for my team; near zero or negative = replaceable. **Playoff games** = NBA games in weeks 20-22 ⚠️ (derived week boundaries).

### My roster

| player | pos | GP | PTS | REB | AST | STL | BLK | 3PM | FG% | FT% | TO | z | ROS games | playoff games | VORP | cats vs best FA (reg) | cats vs best FA (playoffs) | best FA swap | RotoWire | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Luka Doncic | PG | 21 | 34.89 | 7.28 | 8.15 | 1.80 | 0.55 | 4.35 | 0.459 | 0.844 | 4.57 | 7.64 | 39 | 10 | 391 | +5.97 | +1.28 | Collin Gillespie |  | OUT: assumed back after week 9 (no date in data) |
| Kawhi Leonard | SF/PF | 2 | 25.24 | 6.44 | 3.25 | 2.02 | 0.53 | 2.39 | 0.471 | 0.903 | 1.96 | 6.08 | 0 | 11 | 0 |  |  |  |  | on IR slot: not projected (no return date in data); small sample (2 GP) |
| Karl-Anthony Towns | C | 23 | 21.49 | 12.62 | 4.03 | 0.90 | 0.77 | 1.84 | 0.530 | 0.798 | 2.79 | 3.46 | 42 | 10 | 244 | +3.32 | +0.92 | Tobias Harris |  |  |
| Dyson Daniels | PG/SG | 24 | 10.23 | 7.52 | 5.57 | 2.58 | 0.36 | 0.36 | 0.499 | 0.581 | 1.61 | 2.35 | 46 | 11 | 220 | +2.37 | +0.80 | Tobias Harris |  |  |
| Donovan Clingan | C | 25 | 11.42 | 11.23 | 2.12 | 0.54 | 1.95 | 0.93 | 0.542 | 0.634 | 1.29 | 1.14 | 44 | 10 | 157 | +2.49 | +0.61 | Tobias Harris |  | minutes up (+4 last 15d) |
| OG Anunoby | SF/PF | 19 | 16.58 | 5.47 | 2.14 | 1.43 | 0.89 | 2.23 | 0.434 | 0.854 | 1.80 | 0.99 | 41 | 10 | 138 | +0.61 | +0.06 | Tobias Harris |  |  |
| Evan Mobley | PF/C | 14 | 17.44 | 8.38 | 3.51 | 0.73 | 1.33 | 1.37 | 0.550 | 0.608 | 1.75 | -0.04 | 39 | 9 | 92 | +1.51 | +0.12 | Tobias Harris |  |  |
| Kyshawn George | SG/SF | 25 | 16.69 | 4.90 | 4.42 | 0.95 | 1.18 | 2.43 | 0.460 | 0.794 | 2.67 | -0.16 | 40 | 10 | 89 | +0.97 | +0.14 | Tobias Harris |  | day-to-day: 75% for rest of this week |
| Jabari Smith Jr. | PF/C | 25 | 15.26 | 6.46 | 1.82 | 0.67 | 0.81 | 2.26 | 0.465 | 0.815 | 1.06 | -0.41 | 44 | 10 | 88 | +1.27 | +0.10 | Tobias Harris |  |  |
| Brandin Podziemski | PG/SG | 22 | 16.00 | 5.02 | 3.84 | 1.05 | 0.33 | 2.51 | 0.475 | 0.727 | 1.61 | -0.89 | 48 | 11 | 71 | +1.42 | +0.38 | Tobias Harris |  |  |
| Davion Mitchell | PG | 24 | 13.67 | 2.41 | 7.81 | 1.12 | 0.42 | 1.86 | 0.498 | 0.689 | 2.28 | -1.21 | 44 | 10 | 51 | +1.51 | +0.04 | Tobias Harris |  |  |
| Norman Powell | SG/SF | 14 | 21.63 | 3.16 | 2.44 | 1.23 | 0.21 | 2.54 | 0.457 | 0.792 | 2.01 | -1.48 | 39 | 10 | 35 | -0.06 | -0.23 | Tobias Harris |  | OUT: assumed back after week 9 (no date in data) |
| Payton Pritchard | PG/SG | 24 | 14.62 | 3.20 | 4.46 | 0.68 | 0.12 | 2.41 | 0.435 | 0.878 | 1.42 | -2.51 | 40 | 11 | 0 | -0.37 | +0.04 | Tobias Harris |  | OUT: assumed back after week 9 (no date in data) |
| Jusuf Nurkic | C | 7 | 9.38 | 9.22 | 5.34 | 1.12 | 0.40 | 0.59 | 0.526 | 0.597 | 2.54 | -2.57 | 38 | 10 | 0 | -1.14 | -0.31 | Tobias Harris |  |  |
| Dillon Brooks | SG/SF | 24 | 18.02 | 3.59 | 2.10 | 0.70 | 0.12 | 2.20 | 0.476 | 0.796 | 1.77 | -3.29 | 43 | 12 | 0 | -0.79 | -0.23 | Tobias Harris |  |  |

### Top available players (free agents / waivers)

| player | status | pos | GP | PTS | REB | AST | STL | BLK | 3PM | FG% | FT% | TO | z | RotoWire | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jalen Williams | FREEAGENT | SF/PF | 3 | 18.21 | 4.80 | 4.98 | 1.26 | 0.52 | 1.15 | 0.473 | 0.820 | 1.84 | 0.19 |  | OUT; OUT: assumed back after week 9 (no date in data); small sample (3 GP) |
| Matisse Thybulle | FREEAGENT | SF | 24 | 6.75 | 2.37 | 1.06 | 2.14 | 0.77 | 1.44 | 0.437 | 0.818 | 1.00 | -0.67 |  |  |
| Tobias Harris | FREEAGENT | SF/PF | 1 | 13.40 | 5.36 | 2.44 | 0.97 | 0.56 | 1.27 | 0.472 | 0.854 | 1.13 | -1.22 |  | small sample (1 GP) |
| Cason Wallace | FREEAGENT | PG/SG | 3 | 8.03 | 2.95 | 2.30 | 1.99 | 0.30 | 1.23 | 0.431 | 0.809 | 0.93 | -1.33 |  | OUT; OUT: assumed back after week 9 (no date in data); small sample (3 GP) |
| Paul Reed | FREEAGENT | PF/C | 21 | 9.93 | 5.98 | 1.78 | 1.17 | 0.88 | 0.31 | 0.585 | 0.683 | 1.27 | -1.79 |  | OUT; OUT: assumed back after week 9 (no date in data) |
| CJ McCollum | FREEAGENT | PG/SG | 14 | 16.56 | 3.21 | 3.87 | 0.99 | 0.49 | 2.16 | 0.443 | 0.811 | 1.82 | -1.85 |  | OUT; OUT: assumed back after week 9 (no date in data) |
| Zach Edey | FREEAGENT | C | 20 | 10.42 | 8.54 | 1.00 | 0.44 | 1.28 | 0.10 | 0.605 | 0.815 | 1.58 | -1.93 |  |  |
| Kelly Oubre Jr. | FREEAGENT | SG/SF | 23 | 12.82 | 4.03 | 1.20 | 1.04 | 0.80 | 1.45 | 0.473 | 0.771 | 0.96 | -2.05 |  | minutes up (+4 last 15d) |
| Collin Gillespie | FREEAGENT | PG | 24 | 10.63 | 3.49 | 4.11 | 1.32 | 0.12 | 2.35 | 0.416 | 0.838 | 1.63 | -2.05 |  |  |
| Alex Caruso | FREEAGENT | PG/SG | 19 | 8.49 | 3.49 | 2.70 | 1.33 | 0.55 | 1.45 | 0.448 | 0.815 | 1.26 | -2.17 |  | minutes up (+5 last 15d) |
| Brook Lopez | FREEAGENT | C | 24 | 12.03 | 4.79 | 1.64 | 0.59 | 1.05 | 1.58 | 0.489 | 0.771 | 1.07 | -2.20 |  |  |
| Cameron Johnson | FREEAGENT | SF/PF | 20 | 12.54 | 3.54 | 2.52 | 1.07 | 0.27 | 2.08 | 0.452 | 0.827 | 1.23 | -2.20 |  |  |
| De'Anthony Melton | FREEAGENT | PG/SG | 23 | 10.50 | 3.64 | 3.00 | 1.57 | 0.48 | 1.91 | 0.388 | 0.829 | 1.88 | -2.24 |  |  |
| Meleek Thomas | FREEAGENT | SG | 20 | 11.95 | 2.60 | 1.80 | 1.25 | 0.20 | 2.20 | 0.472 | 0.700 | 1.10 | -2.39 |  |  |
| Derrick Jones Jr. | FREEAGENT | SF/PF | 23 | 10.58 | 4.12 | 1.19 | 1.05 | 0.81 | 1.40 | 0.519 | 0.693 | 1.04 | -2.42 |  |  |
| Robert Williams III | FREEAGENT | C | 19 | 6.24 | 6.80 | 1.02 | 0.61 | 1.30 | 0.06 | 0.675 | 0.682 | 0.78 | -2.46 |  |  |
| Tari Eason | FREEAGENT | SF/PF | 25 | 10.19 | 5.89 | 1.52 | 0.98 | 0.75 | 1.21 | 0.457 | 0.807 | 1.43 | -2.61 |  |  |
| Andrew Wiggins | FREEAGENT | SF/PF | 24 | 11.04 | 3.44 | 1.92 | 0.87 | 0.84 | 1.51 | 0.447 | 0.819 | 1.00 | -2.63 |  | minutes down (-6 last 15d) |
| Tre Jones | FREEAGENT | PG | 24 | 12.02 | 2.55 | 4.51 | 1.08 | 0.18 | 0.38 | 0.510 | 0.844 | 1.33 | -2.67 |  |  |
| Rui Hachimura | WAIVERS | SF/PF | 21 | 13.66 | 5.38 | 1.45 | 0.81 | 0.31 | 2.09 | 0.475 | 0.698 | 1.09 | -2.72 |  |  |

## Trade recommendations

### Other teams at a glance

| team | record | proj cats/wk vs field | strong | weak | surplus (trade value they need least) |
|---|---|---|---|---|---|
| BBB (Bryan) | 35-28-0 | 5.19 | BLK, REB, AST, FG%, STL | 3PM | Walker Kessler, Kel'el Ware, Anthony Davis |
| SS (Simon) | 37-26-0 | 4.92 | REB, FG% | 3PM, FT% | Jarrett Allen, Cedric Coward, Shai Gilgeous-Alexander |
| CAL (Calvin) | 17-45-1 | 4.86 | 3PM, FT%, TO | STL, AST, REB | Grayson Allen, Nikola Jokic, Stephen Curry |
| NYK (Juno) | 30-33-0 | 4.58 | AST, PTS | 3PM, BLK | Fred VanVleet, LeBron James, Ja Morant |
| TT (Eric) | 28-35-0 | 4.29 | PTS, 3PM, FT% | TO, AST, STL | Trey Murphy III, Austin Reaves, Joel Embiid |
| 76Er (Andy) | 32-31-0 | 4.23 | STL, TO | PTS, BLK, FT% | Zion Williamson, VJ Edgecombe, Day'Ron Sharpe |
| NYX2 (John) | 36-25-2 | 4.06 | BLK | 3PM, REB | Brandon Ingram, Jakob Poeltl, Christian Braun |
| BCn (Andrew) | 31-31-1 | 3.99 | 3PM, FT% | FG%, AST, BLK, REB, TO, STL | John Collins, Lauri Markkanen, Devin Vassell |
| LS (Sam) | 28-34-1 | 3.66 | TO, 3PM, AST | REB, PTS, BLK, STL, FG% | Kevin Porter Jr., Kyrie Irving, Ausar Thompson |

791 trade ideas passed the quick screen; the best 503 were fully simulated (125 help me and look acceptable to the other side). All of them are in trades_evaluated.csv.

**Trades are measured after the free first move: add Tobias Harris, drop Jusuf Nurkic** (see Free-agent moves). So every gain below is on top of that pickup. Title odds after the pickup alone: 29%.

The 15 best acceptable trades by category score were each run through the full season simulation; the five below have the biggest title-odds gain, rounded to the nearest point; differences under about 1 point are simulation noise, so ties are ordered by category score (trade_shortlist_with_title_odds.csv has all 15).

**Score** = extra categories over the remaining regular season + 3 × extra categories in playoff weeks 20-22. **Their gain** = change in their expected categories per week vs the whole league (their own needs). **Acceptable** = value ratio ≥ 0.85 and they lose no more than 0.05 categories a week, or they gain 0.10+ a week with ratio ≥ 0.75. **Value ratio** = trade value they receive ÷ value they give, where trade value = (value above replacement)^1.5 × games (so one star is worth more than two average players); ≥ 0.9 is roughly even.

### 1. Give OG Anunoby + Dillon Brooks → get Amen Thompson (NYK (Juno))

- **Me:** +1.61 categories over the regular season, +0.60 over playoff weeks, +0.37 expected matchup wins. Title odds 29% → 37%.
- **Categories that move for me:** up PTS, REB, AST, BLK, FG%; down 3PM, FT%, TO.
- **Them:** -0.04 categories per week vs the league (up PTS, STL, 3PM, FT%; down REB, AST, FG%); value ratio 1.52. Their playoff odds 67% → 59%, title odds 4% → 4%.
- **Roster:** I add CJ McCollum from waivers; they drop Jordan Poole.
- **Risks:** CJ McCollum: OUT.
- **Pitch:** "You'd get two starters (OG Anunoby and Dillon Brooks) for Amen Thompson. It fixes your 3PM and adds PTS, STL. By my numbers your team comes out ahead in weekly categories. Interested?"

### 2. Give Kyshawn George + OG Anunoby → get Alperen Sengun (NYK (Juno))

- **Me:** +0.95 categories over the regular season, +0.64 over playoff weeks, +0.30 expected matchup wins. Title odds 29% → 35%.
- **Categories that move for me:** up PTS, REB, AST, FG%; down STL, BLK, 3PM, FT%, TO.
- **Them:** +0.01 categories per week vs the league (up STL, BLK, 3PM, FT%, TO; down PTS, REB, AST, FG%); value ratio 1.15. Their playoff odds 67% → 64%, title odds 4% → 4%.
- **Roster:** I add CJ McCollum from waivers; they drop Jordan Poole.
- **Risks:** Kyshawn George: DAY_TO_DAY; CJ McCollum: OUT.
- **Pitch:** "You'd get two starters (Kyshawn George and OG Anunoby) for Alperen Sengun. It fixes your BLK, 3PM and adds STL, FT%. By my numbers your team comes out ahead in weekly categories. Interested?"

### 3. Give OG Anunoby + Dillon Brooks → get Miles Bridges (BCn (Andrew))

- **Me:** +0.91 categories over the regular season, +0.75 over playoff weeks, +0.24 expected matchup wins. Title odds 29% → 34%.
- **Categories that move for me:** up REB, AST, TO; down PTS, STL, 3PM, FT%.
- **Them:** -0.05 categories per week vs the league (up PTS, STL, BLK, 3PM; down REB, AST, TO); value ratio 1.48. Their playoff odds 55% → 52%, title odds 1% → 1%.
- **Roster:** I add CJ McCollum from waivers; they drop Daniss Jenkins.
- **Risks:** CJ McCollum: OUT.
- **Pitch:** "You'd get two starters (OG Anunoby and Dillon Brooks) for Miles Bridges. It fixes your STL, BLK and adds PTS, 3PM. By my numbers your team comes out ahead in weekly categories. Interested?"

### 4. Give Karl-Anthony Towns + OG Anunoby → get Cooper Flagg (BBB (Bryan))

- **Me:** -0.77 categories over the regular season, +0.87 over playoff weeks, -0.21 expected matchup wins. Title odds 29% → 34%.
- **Categories that move for me:** up PTS, AST, STL, FT%; down REB, BLK, 3PM, FG%, TO.
- **Them:** +0.09 categories per week vs the league (up REB, 3PM, FT%; down AST, STL, BLK); value ratio 0.91. Their playoff odds 100% → 100%, title odds 33% → 28%.
- **Roster:** I add CJ McCollum from waivers; they drop Rudy Gobert.
- **Risks:** CJ McCollum: OUT.
- **Pitch:** "You'd get two starters (Karl-Anthony Towns and OG Anunoby) for Cooper Flagg. It fixes your 3PM and adds REB, FT%. By my numbers your team comes out ahead in weekly categories. Interested?"

### 5. Give Kyshawn George + Dillon Brooks → get Jalen Brunson (LS (Sam))

- **Me:** +0.65 categories over the regular season, +0.36 over playoff weeks, +0.16 expected matchup wins. Title odds 29% → 33%.
- **Categories that move for me:** up PTS, AST, STL, FT%, TO; down REB, BLK, 3PM, FG%.
- **Them:** -0.01 categories per week vs the league (up REB, BLK, FG%; down PTS, AST, FT%, TO); value ratio 1.15. Their playoff odds 1% → 1%, title odds 0% → 0%.
- **Roster:** I add CJ McCollum from waivers; they drop Jared McCain.
- **Risks:** Kyshawn George: DAY_TO_DAY; Jalen Brunson: DAY_TO_DAY; CJ McCollum: OUT.
- **Pitch:** "You'd get two starters (Kyshawn George and Dillon Brooks) for Jalen Brunson. It fixes your REB, BLK, FG%. By my numbers your team comes out ahead in weekly categories. Interested?"

## Free-agent moves

| add | status | drop | reg cats | playoff cats | matchup wins | cats up | cats down | notes |
|---|---|---|---|---|---|---|---|---|
| Tobias Harris | FREEAGENT | Jusuf Nurkic | +1.14 | +0.31 | +0.26 | PTS, BLK, 3PM, FT%, TO | REB, AST, FG% | small sample (1 GP) |
| Brook Lopez | FREEAGENT | Jusuf Nurkic | +0.49 | +0.35 | +0.09 | PTS, BLK, 3PM, FT%, TO | REB, AST, STL, FG% |  |
| Collin Gillespie | FREEAGENT | Jusuf Nurkic | +0.72 | +0.24 | +0.12 | PTS, STL, 3PM, FT%, TO | REB, AST, BLK, FG% |  |
| CJ McCollum | FREEAGENT | Jusuf Nurkic | +0.34 | +0.30 | +0.07 | PTS, BLK, 3PM, FT%, TO | REB, AST, FG% | OUT; OUT: assumed back after week 9 (no date in data) |
| Tristan da Silva | FREEAGENT | Jusuf Nurkic | +0.61 | +0.17 | +0.09 | PTS, 3PM, FT%, TO | REB, AST, STL, FG% |  |

Each pickup is paired with the drop that leaves my team strongest. Waiver claims process on Sundays (24h waivers).

## Assumptions and limits

- **Rates:** this season gets weight GP/(GP+12) (10 games → 45%, 20 → 63%, 40 → 77%). The rest comes from a prior = 60% ESPN 2026-27 projection + 40% last season (last season's share shrinks if he played under 40 games). FG% and FT% shrink by attempts (prior worth 150 FGA / 60 FTA). Last-15/30-day splits are reported as trends, not used in the rates, to avoid overreacting to 5-7 game samples.
- **Availability:** each player plays ESPN-projected GP/82 of remaining games (capped 60-95%; 85% if no projection). OUT players have no return date in the export, so they are assumed out for the rest of week 8 and week 9. OUT with zero games this season, and anyone in an IR slot, are not projected at all. DAY_TO_DAY = 75% for the rest of this week.
- **Kawhi Leonard (my IR):** not counted anywhere above. If he returned in week 8 at his blended rates and I dropped Dillon Brooks, the model adds +2.80 regular-season categories and +0.80 playoff categories. That is a scenario, not a forecast: the export has no return date.
- **Lineups:** every day the 10 slots are filled by position eligibility, best players first; bench players only count on days a slot is open. Opponents are assumed to set optimal lineups and keep their current rosters.
- **Week-to-week noise:** game-to-game variance from the game logs, scaled up where real weekly swings were larger. Categories are treated as independent when converting to matchup win odds.
- **Playoffs:** opponent = average of the five strongest other teams by projection (BBB, SS, CAL, NYK, TT). ⚠️ Week 20-22 boundaries are derived, so games-per-team in those weeks may shift.
- **Trades:** Luka is never offered. OUT and IR players are left out of trades (no return dates). When I receive more players than I send, the weakest fit on my roster is cut; when I send more, I add the best free agent for my needs. Acceptance uses the partner's own category gain plus a value check; real managers may value players differently.
- **Small samples:** about 10 games into the season. Trends in the last 15 days are shown but not trusted on their own.
- **RotoWire rankings** are shown for reference only and are not used in any calculation.
