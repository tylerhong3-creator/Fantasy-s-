# Lukawhi: rest-of-season analysis

Built from the ESPN export dated 2026-12-18 (scoring period 60, week 9 in progress). Re-run with `python3 analysis/run_analysis.py <export folder>`. All numbers come from the export only.

## Data checks

- Game logs (`counts_for_team=1`) vs `matchups.csv`: **80 of 90 team-weeks match exactly** (all 11 stat totals, games started, and FG%/FT% recomputed from makes/attempts). **10 mismatches**: see data_checks.csv.
- Completed weeks used for results: 1, 2, 3, 4, 5, 6, 7, 8. Week 9 is partial: its banked totals are added to the projection for the 2 remaining days (today's unfinished games count as final).
- FG% and FT% are always summed makes / summed attempts.
- Matchup periods 5-22 are derived, not confirmed by ESPN. Playoff weeks 20-22 = 2027-03-08 to 2027-03-28. Anything about playoff schedules (games per team in weeks 20-22) depends on those boundaries and is flagged ⚠️.
- Players in the export: 400; with usable rates: 398. Game-to-game noise was measured from 4136 game-log rows; model noise vs real week-to-week swings:

| category | empirical_to_model_sd_ratio |
|---|---|
| PTS | 1.09 |
| REB | 1.18 |
| AST | 1.20 |
| STL | 0.96 |
| BLK | 1.12 |
| 3PM | 0.97 |
| FG% | 1.07 |
| FT% | 1.17 |
| TO | 1.12 |

Ratios above 1 mean real weeks swing more than pure game-to-game noise; the model uses max(1, ratio).

## My team identity

Record 40-31-1 (seed 2); all-play 384-251-13 (best in the league).

This week (week 9, vs SS, partly played): expected 4.9 categories, 64% chance to win the matchup.

Model outlook with the current roster: **5.34 categories per regular week**, **4.73 per playoff week** vs the likely playoff field (BBB, SS, NYK, TT, CAL). Playoff odds 100%, top-2 seed (bye) 90%, title 33%.

Season simulation (20,000 runs, current rosters):

| team | record | proj final cat wins | playoffs | top-2 seed | title |
|---|---|---|---|---|---|
| BBB (Bryan) | 37-34-1 | 93 | 99% | 44% | 33% |
| LK (Tyler) | 40-31-1 | 99 | 100% | 90% | 33% |
| SS (Simon) | 44-28-0 | 94 | 99% | 55% | 22% |
| NYX2 (John) | 38-32-2 | 85 | 66% | 3% | 3% |
| BCn (Andrew) | 38-33-1 | 86 | 73% | 3% | 3% |
| NYK (Juno) | 35-37-0 | 84 | 46% | 1% | 2% |
| 76Er (Andy) | 39-33-0 | 86 | 71% | 4% | 2% |
| TT (Eric) | 34-37-1 | 83 | 46% | 1% | 2% |
| CAL (Calvin) | 19-52-1 | 71 | 0% | 0% | 0% |
| LS (Sam) | 32-39-1 | 72 | 1% | 0% | 0% |

| category | rank wk1-3 | my avg/week | won in my matchups | all-play W-L-T | all-play win% | proj win% (my schedule) | proj win% (playoffs) | proj win% vs field | group |
|---|---|---|---|---|---|---|---|---|---|
| PTS | 5 | 615.300 | 2/8 | 36-36-0 | 50% | 54% | 39% | 61% | SWING |
| REB | 3 | 231.100 | 6/8 | 54-18-0 | 75% | 84% | 60% | 76% | LOCK |
| AST | 4 | 152.100 | 7/8 | 46-23-3 | 66% | 58% | 50% | 56% | SWING |
| STL | 1 | 43.500 | 6/8 | 51-18-3 | 73% | 62% | 63% | 66% | SWING |
| BLK | 3 | 26.900 | 5/8 | 46-22-4 | 67% | 66% | 49% | 63% | SWING |
| 3PM | 2 | 76.500 | 5/8 | 55-16-1 | 77% | 75% | 73% | 77% | LOCK |
| FG% | 5 | 0.474 | 4/8 | 44-28-0 | 61% | 53% | 50% | 56% | SWING |
| FT% | 10 | 0.773 | 2/8 | 22-50-0 | 31% | 30% | 32% | 33% | SWING |
| TO | 7 | 78.600 | 3/8 | 30-40-2 | 43% | 52% | 58% | 47% | SWING |

Groups use the average of the regular-season and playoff projections: LOCK ≥ 70%, LOST CAUSE ≤ 30%, otherwise SWING.

**Who we are:** a deep, balanced Luka team. Strongest categories: 3PM (74%), REB (72%), STL (62%); locks: REB, 3PM. Weakest: FT% (31%), PTS (46%); no category is a lost cause. The categories that move the most per unit of talent are **AST**, **PTS** and **REB** (one good specialist ≈ +0.10, +0.09, +0.06 categories a week). **Aim for** players whose value comes from AST, PTS and REB. **Avoid paying for** STL or FT% specialists: the same quality of player adds only +0.04 / +0.05 a week there, because you already win them 62% / 31% of the time. Players who hurt FT% are acceptable if they bring AST or PTS: FT% is already your weakest category (31%), and an elite FT% specialist only moves it +0.05 a week, less than a specialist in AST (+0.10).

### Punt or stay balanced?

| strategy | moves | cats/reg week | cats/playoff week | matchup win % | still win punted cat |
|---|---|---|---|---|---|
| Current roster (no moves) |  | 5.34 | 4.73 | 73% |  |
| Balanced (best 2 waiver moves for all 9 cats) | add Collin Gillespie / drop Quentin Grimes; add Tobias Harris / drop Dillon Brooks | 5.47 | 4.96 | 77% |  |
| Punt PTS (best 2 waiver moves ignoring PTS) | add Collin Gillespie / drop Dillon Brooks; add Collin Murray-Boyles / drop Norman Powell | 5.31 | 4.86 | 73% | 30% |
| Punt REB (best 2 waiver moves ignoring REB) | add Collin Gillespie / drop Quentin Grimes; add Brook Lopez / drop Dillon Brooks | 5.44 | 4.98 | 76% | 87% |
| Punt AST (best 2 waiver moves ignoring AST) | add Brook Lopez / drop Davion Mitchell; add Collin Murray-Boyles / drop Quentin Grimes | 5.20 | 4.77 | 71% | 27% |
| Punt STL (best 2 waiver moves ignoring STL) | add Brook Lopez / drop Quentin Grimes; add Collin Gillespie / drop Dillon Brooks | 5.44 | 4.98 | 76% | 66% |
| Punt BLK (best 2 waiver moves ignoring BLK) | add Collin Gillespie / drop Quentin Grimes; add Tobias Harris / drop Dillon Brooks | 5.47 | 4.96 | 77% | 68% |
| Punt 3PM (best 2 waiver moves ignoring 3PM) | add Neemias Queta / drop Quentin Grimes; add Tre Jones / drop Dillon Brooks | 5.33 | 4.82 | 73% | 58% |
| Punt FG% (best 2 waiver moves ignoring FG%) | add Collin Gillespie / drop Quentin Grimes; add Tobias Harris / drop Dillon Brooks | 5.47 | 4.96 | 77% | 51% |
| Punt FT% (best 2 waiver moves ignoring FT%) | add Collin Gillespie / drop Quentin Grimes; add Neemias Queta / drop Dillon Brooks | 5.40 | 4.99 | 75% | 26% |
| Punt TO (best 2 waiver moves ignoring TO) | add Collin Gillespie / drop Quentin Grimes; add Tobias Harris / drop Dillon Brooks | 5.47 | 4.96 | 77% | 56% |

Each strategy gets the same tools (the two best waiver moves), chosen to maximise that strategy's target categories; the columns then count all 9 categories honestly.

**Verdict:** Punt REB scores best (5.44 vs balanced 5.47 per regular week). Consider it.

## Stats to target

| category | boost tested (≈ one good specialist) | extra cats / reg week | extra cats / playoff week | extra matchup wins ROS |
|---|---|---|---|---|
| AST | +7.0 AST per week | +0.099 | +0.098 | +0.23 |
| PTS | +19.8 PTS per week | +0.088 | +0.098 | +0.22 |
| REB | +8.5 REB per week | +0.060 | +0.079 | +0.16 |
| BLK | +1.7 BLK per week | +0.065 | +0.071 | +0.16 |
| TO | -2.7 TO per week | +0.065 | +0.065 | +0.15 |
| 3PM | +3.4 3PM per week | +0.054 | +0.053 | +0.14 |
| FG% | +2.3 extra made FG on the same attempts per week | +0.051 | +0.056 | +0.12 |
| FT% | +1.1 extra made FT on the same attempts per week | +0.050 | +0.051 | +0.10 |
| STL | +1.2 STL per week | +0.043 | +0.044 | +0.11 |

Boost = one standard deviation of that stat among the top 150 players, times 3.5 games a week.

**Focus on, in order:** 1. AST (+0.10/wk), 2. PTS (+0.09/wk), 3. REB (+0.06/wk), 4. BLK (+0.07/wk).

## Player rankings

Per-game values are rest-of-season blended rates. **z** = 9-cat value per game vs the top 150 players (FG%/FT% weighted by attempts). **ROS games** = remaining NBA games × availability. **VORP** = value above the 10th-best healthy free agent (z -2.26) × ROS games. **Cats vs best FA** = categories I'd lose (full simulation) if I swapped him for the best free agent for my team; near zero or negative = replaceable. **Playoff games** = NBA games in weeks 20-22 ⚠️ (derived week boundaries).

### My roster

| player | pos | GP | PTS | REB | AST | STL | BLK | 3PM | FG% | FT% | TO | z | ROS games | playoff games | VORP | cats vs best FA (reg) | cats vs best FA (playoffs) | best FA swap | RotoWire | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Luka Doncic | PG | 23 | 35.30 | 7.18 | 8.11 | 1.73 | 0.52 | 4.50 | 0.461 | 0.841 | 4.63 | 7.33 | 40 | 10 | 382 | +6.56 | +1.32 | Collin Gillespie |  |  |
| Kawhi Leonard | SF/PF | 2 | 25.23 | 6.44 | 3.25 | 2.01 | 0.53 | 2.39 | 0.471 | 0.902 | 1.96 | 6.00 | 0 | 11 | 0 |  |  |  |  | on IR slot: not projected (no return date in data); OUT: assumed back after week 10 (no date in data); small sample (2 GP) |
| Karl-Anthony Towns | C | 26 | 21.27 | 12.65 | 3.98 | 0.83 | 0.73 | 1.77 | 0.537 | 0.803 | 2.73 | 3.37 | 39 | 10 | 220 | +3.32 | +0.86 | Tobias Harris |  |  |
| Dyson Daniels | PG/SG | 26 | 10.19 | 7.81 | 5.78 | 2.60 | 0.36 | 0.34 | 0.499 | 0.596 | 1.57 | 2.71 | 45 | 11 | 222 | +3.04 | +0.81 | Collin Gillespie |  |  |
| Donovan Clingan | C | 27 | 11.40 | 11.09 | 2.17 | 0.54 | 1.98 | 0.88 | 0.546 | 0.642 | 1.27 | 1.28 | 43 | 10 | 152 | +2.83 | +0.70 | Tobias Harris |  |  |
| OG Anunoby | SF/PF | 22 | 16.50 | 5.49 | 2.16 | 1.36 | 0.81 | 2.24 | 0.434 | 0.851 | 1.76 | 0.61 | 38 | 10 | 110 | +0.39 | +0.04 | Tobias Harris |  |  |
| Kyshawn George | SG/SF | 28 | 16.24 | 4.96 | 4.37 | 1.00 | 1.17 | 2.29 | 0.454 | 0.789 | 2.62 | -0.32 | 38 | 10 | 73 | +0.73 | +0.05 | Collin Gillespie |  |  |
| Evan Mobley | PF/C | 17 | 17.29 | 8.41 | 3.49 | 0.66 | 1.26 | 1.40 | 0.551 | 0.600 | 1.77 | -0.40 | 36 | 9 | 67 | +0.76 | -0.02 | Tobias Harris |  |  |
| Jabari Smith Jr. | PF/C | 28 | 15.21 | 6.57 | 1.86 | 0.62 | 0.83 | 2.14 | 0.463 | 0.828 | 1.01 | -0.42 | 42 | 10 | 77 | +1.18 | +0.26 | Tobias Harris |  |  |
| Davion Mitchell | PG | 26 | 13.63 | 2.55 | 8.03 | 1.11 | 0.43 | 1.84 | 0.494 | 0.691 | 2.35 | -1.11 | 41 | 10 | 47 | +1.32 | +0.14 | Collin Gillespie |  | day-to-day: 75% for rest of this week |
| Brandin Podziemski | PG/SG | 25 | 15.89 | 5.05 | 3.88 | 1.08 | 0.31 | 2.44 | 0.471 | 0.737 | 1.83 | -1.16 | 45 | 11 | 49 | +0.91 | +0.38 | Collin Gillespie |  |  |
| Norman Powell | SG/SF | 17 | 21.87 | 3.04 | 2.36 | 1.14 | 0.22 | 2.66 | 0.458 | 0.794 | 2.05 | -1.63 | 39 | 10 | 25 | +0.62 | -0.29 | Collin Gillespie |  |  |
| Payton Pritchard | PG/SG | 25 | 14.65 | 3.17 | 4.50 | 0.72 | 0.12 | 2.40 | 0.436 | 0.861 | 1.43 | -2.48 | 41 | 11 | 0 | +0.12 | -0.01 | Collin Gillespie |  |  |
| Dillon Brooks | SG/SF | 27 | 17.92 | 3.44 | 2.12 | 0.72 | 0.11 | 2.11 | 0.474 | 0.807 | 1.69 | -3.19 | 40 | 12 | 0 | -0.70 | -0.26 | Collin Gillespie |  | day-to-day: 75% for rest of this week |
| Quentin Grimes | SG/SF | 25 | 13.16 | 3.34 | 3.08 | 0.82 | 0.29 | 1.97 | 0.458 | 0.798 | 1.79 | -3.49 | 43 | 10 | 0 | -0.68 | -0.52 | Collin Gillespie |  |  |

### Top available players (free agents / waivers)

| player | status | pos | GP | PTS | REB | AST | STL | BLK | 3PM | FG% | FT% | TO | z | RotoWire | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jalen Williams | FREEAGENT | SF/PF | 3 | 18.21 | 4.80 | 4.98 | 1.26 | 0.52 | 1.15 | 0.473 | 0.820 | 1.84 | 0.22 |  | OUT; OUT: assumed back after week 10 (no date in data); small sample (3 GP) |
| Matisse Thybulle | FREEAGENT | SF | 27 | 6.46 | 2.35 | 1.03 | 2.18 | 0.71 | 1.36 | 0.436 | 0.818 | 0.95 | -0.77 |  | DAY_TO_DAY; day-to-day: 75% for rest of this week |
| Tobias Harris | FREEAGENT | SF/PF | 3 | 13.02 | 5.85 | 2.31 | 1.11 | 0.49 | 1.17 | 0.472 | 0.858 | 1.25 | -1.11 |  | small sample (3 GP); minutes down (-8 last 15d) |
| Cason Wallace | FREEAGENT | PG/SG | 3 | 8.03 | 2.95 | 2.30 | 1.99 | 0.30 | 1.23 | 0.431 | 0.809 | 0.93 | -1.31 |  | OUT; OUT: assumed back after week 10 (no date in data); small sample (3 GP) |
| Collin Murray-Boyles | FREEAGENT | PF | 21 | 9.81 | 5.13 | 1.80 | 1.32 | 1.11 | 0.44 | 0.528 | 0.752 | 1.51 | -1.63 |  |  |
| Collin Gillespie | FREEAGENT | PG | 25 | 11.01 | 3.51 | 4.11 | 1.34 | 0.12 | 2.48 | 0.423 | 0.841 | 1.61 | -1.66 |  | DAY_TO_DAY; day-to-day: 75% for rest of this week |
| Paul Reed | FREEAGENT | PF/C | 21 | 9.93 | 5.98 | 1.78 | 1.17 | 0.88 | 0.31 | 0.585 | 0.683 | 1.27 | -1.69 |  | OUT; OUT: assumed back after week 10 (no date in data) |
| Tari Eason | FREEAGENT | SF/PF | 28 | 10.57 | 5.92 | 1.61 | 1.03 | 0.85 | 1.27 | 0.470 | 0.802 | 1.37 | -1.81 |  |  |
| CJ McCollum | FREEAGENT | PG/SG | 14 | 16.55 | 3.21 | 3.87 | 0.99 | 0.49 | 2.16 | 0.443 | 0.810 | 1.83 | -1.83 |  | OUT; OUT: assumed back after week 10 (no date in data) |
| Zach Edey | FREEAGENT | C | 23 | 10.24 | 8.32 | 0.98 | 0.46 | 1.22 | 0.12 | 0.604 | 0.828 | 1.50 | -1.86 |  |  |
| Kelly Oubre Jr. | WAIVERS | SG/SF | 25 | 13.26 | 3.94 | 1.16 | 1.04 | 0.76 | 1.59 | 0.479 | 0.757 | 0.93 | -1.92 |  |  |
| De'Anthony Melton | FREEAGENT | PG/SG | 24 | 10.74 | 3.57 | 2.97 | 1.56 | 0.52 | 1.99 | 0.395 | 0.833 | 1.86 | -1.97 |  | DAY_TO_DAY; day-to-day: 75% for rest of this week |
| Cameron Johnson | WAIVERS | SF/PF | 22 | 12.31 | 3.51 | 2.46 | 1.16 | 0.26 | 2.04 | 0.450 | 0.830 | 1.16 | -1.99 |  | minutes down (-6 last 15d) |
| Alex Caruso | FREEAGENT | PG/SG | 20 | 8.35 | 3.47 | 2.65 | 1.32 | 0.53 | 1.40 | 0.447 | 0.815 | 1.22 | -2.26 |  | DAY_TO_DAY; day-to-day: 75% for rest of this week |
| Brook Lopez | FREEAGENT | C | 26 | 11.82 | 4.67 | 1.61 | 0.56 | 1.07 | 1.60 | 0.481 | 0.771 | 1.06 | -2.33 |  |  |
| Derrick Jones Jr. | FREEAGENT | SF/PF | 24 | 10.26 | 4.01 | 1.13 | 1.00 | 0.80 | 1.35 | 0.528 | 0.697 | 1.00 | -2.52 |  | DAY_TO_DAY; day-to-day: 75% for rest of this week |
| Tre Jones | FREEAGENT | PG | 27 | 12.14 | 2.51 | 4.65 | 1.05 | 0.19 | 0.35 | 0.519 | 0.851 | 1.38 | -2.52 |  |  |
| Ryan Rollins | FREEAGENT | PG/SG | 27 | 13.14 | 4.20 | 4.52 | 1.24 | 0.36 | 1.91 | 0.432 | 0.784 | 2.45 | -2.54 |  |  |
| Robert Williams III | FREEAGENT | C | 21 | 6.17 | 6.81 | 0.99 | 0.60 | 1.25 | 0.06 | 0.667 | 0.682 | 0.85 | -2.60 |  |  |
| Neemias Queta | WAIVERS | C | 26 | 10.43 | 7.54 | 1.99 | 0.52 | 1.13 | 0.21 | 0.632 | 0.667 | 1.53 | -2.66 |  | DAY_TO_DAY; day-to-day: 75% for rest of this week |

## Trade recommendations

### Other teams at a glance

| team | record | proj cats/wk vs field | strong | weak | surplus (trade value they need least) |
|---|---|---|---|---|---|
| BBB (Bryan) | 37-34-1 | 5.05 | BLK, REB, FG%, STL, AST | 3PM | Walker Kessler, Dejounte Murray, Kel'el Ware |
| SS (Simon) | 44-28-0 | 4.75 | REB, FG%, PTS | AST, BLK | Jarrett Allen, Cedric Coward, Domantas Sabonis |
| NYK (Juno) | 35-37-0 | 4.57 | AST | 3PM, BLK | Ja Morant, Fred VanVleet, LeBron James |
| TT (Eric) | 34-37-1 | 4.44 | PTS, BLK, 3PM | TO, AST, STL | Paul George, Trey Murphy III, Kevin Durant |
| CAL (Calvin) | 19-52-1 | 4.44 | 3PM, FT%, TO | REB, AST, STL, PTS | Jaren Jackson Jr., Grayson Allen, Nikola Jokic |
| 76Er (Andy) | 39-33-0 | 4.28 | STL, TO | PTS, BLK, FT% | VJ Edgecombe, Day'Ron Sharpe, Isaiah Joe |
| NYX2 (John) | 38-32-2 | 4.26 | BLK | 3PM | Christian Braun, Jakob Poeltl, Victor Wembanyama |
| BCn (Andrew) | 38-33-1 | 4.18 | 3PM, FT% | FG%, REB, BLK, TO, STL | Lauri Markkanen, Devin Vassell, John Collins |
| LS (Sam) | 32-39-1 | 3.67 | AST | PTS, REB, BLK, STL | Kevin Porter Jr., Zach LaVine, Jalen Suggs |

1026 trade ideas passed the quick screen; the best 529 were fully simulated (156 help me and look acceptable to the other side). All of them are in trades_evaluated.csv.

**Trades are measured after the free first move: add Collin Gillespie, drop Quentin Grimes** (see Free-agent moves). So every gain below is on top of that pickup. Title odds after the pickup alone: 39%.

The 15 best acceptable trades by category score were each run through the full season simulation; the five below have the biggest title-odds gain, rounded to the nearest point; differences under about 1 point are simulation noise, so ties are ordered by category score (trade_shortlist_with_title_odds.csv has all 15).

**Score** = extra categories over the remaining regular season + 3 × extra categories in playoff weeks 20-22. **Their gain** = change in their expected categories per week vs the whole league (their own needs). **Acceptable** = value ratio ≥ 0.85 and they lose no more than 0.05 categories a week, or they gain 0.10+ a week with ratio ≥ 0.75. **Value ratio** = trade value they receive ÷ value they give, where trade value = (value above replacement)^1.5 × games (so one star is worth more than two average players); ≥ 0.9 is roughly even.

### 1. Give Evan Mobley + Dillon Brooks → get Deni Avdija (LS (Sam))

- **Me:** +0.75 categories over the regular season, +0.45 over playoff weeks, +0.18 expected matchup wins. Title odds 39% → 50%.
- **Categories that move for me:** up PTS, REB, AST, STL, BLK, FG%; down 3PM, FT%, TO.
- **Them:** +0.00 categories per week vs the league (up REB, BLK, FG%, TO; down PTS, AST, STL, 3PM); value ratio 3.59. Their playoff odds 0% → 0%, title odds 0% → 0%.
- **Roster:** I add Neemias Queta from waivers; they drop Bones Hyland.
- **Risks:** Evan Mobley: ESPN projects 78% of games; Dillon Brooks: DAY_TO_DAY; Neemias Queta: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (Evan Mobley and Dillon Brooks) for Deni Avdija. It fixes your REB, BLK and adds FG%, TO. By my numbers your team comes out ahead in weekly categories. Interested?"

### 2. Give OG Anunoby + Dillon Brooks → get Amen Thompson (NYK (Juno))

- **Me:** +1.04 categories over the regular season, +0.53 over playoff weeks, +0.32 expected matchup wins. Title odds 39% → 49%.
- **Categories that move for me:** up REB, AST, BLK, FG%; down PTS, STL, 3PM, FT%, TO.
- **Them:** -0.03 categories per week vs the league (up PTS, STL, 3PM, FT%; down REB, AST, BLK, FG%); value ratio 1.29. Their playoff odds 46% → 37%, title odds 2% → 2%.
- **Roster:** I add Neemias Queta from waivers; they drop Jordan Poole.
- **Risks:** Dillon Brooks: DAY_TO_DAY; Neemias Queta: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (OG Anunoby and Dillon Brooks) for Amen Thompson. It fixes your 3PM and adds PTS, STL. By my numbers your team comes out ahead in weekly categories. Interested?"

### 3. Give OG Anunoby + Dillon Brooks → get LeBron James (NYK (Juno))

- **Me:** +0.88 categories over the regular season, +0.53 over playoff weeks, +0.26 expected matchup wins. Title odds 39% → 49%.
- **Categories that move for me:** up REB, AST, BLK, FG%; down PTS, STL, 3PM, FT%, TO.
- **Them:** -0.01 categories per week vs the league (up PTS, STL, 3PM, FT%, TO; down AST, FG%); value ratio 1.00. Their playoff odds 46% → 44%, title odds 2% → 2%.
- **Roster:** I add Neemias Queta from waivers; they drop Jordan Poole.
- **Risks:** Dillon Brooks: DAY_TO_DAY; LeBron James: ESPN projects 78% of games; Neemias Queta: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (OG Anunoby and Dillon Brooks) for LeBron James. It fixes your 3PM and adds PTS, STL. By my numbers your team comes out ahead in weekly categories. Interested?"

### 4. Give OG Anunoby + Dillon Brooks → get Cedric Coward (SS (Simon))

- **Me:** -0.16 categories over the regular season, +0.72 over playoff weeks, +0.05 expected matchup wins. Title odds 39% → 48%.
- **Categories that move for me:** up REB, AST, BLK, FG%; down PTS, STL, 3PM, FT%, TO.
- **Them:** +0.08 categories per week vs the league (up PTS, STL, 3PM, FT%, TO; down REB, AST); value ratio 1.12. Their playoff odds 99% → 99%, title odds 19% → 16%.
- **Roster:** I add Neemias Queta from waivers; they drop Jalen Green.
- **Risks:** Dillon Brooks: DAY_TO_DAY; Neemias Queta: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (OG Anunoby and Dillon Brooks) for Cedric Coward. It adds PTS, STL to your team. By my numbers your team comes out ahead in weekly categories. Interested?"

### 5. Give OG Anunoby + Dillon Brooks → get Miles Bridges (BCn (Andrew))

- **Me:** +0.32 categories over the regular season, +0.70 over playoff weeks, +0.17 expected matchup wins. Title odds 39% → 47%.
- **Categories that move for me:** up REB, AST, BLK, FG%, TO; down PTS, STL, 3PM, FT%.
- **Them:** -0.04 categories per week vs the league (up PTS, STL, BLK, 3PM; down REB, AST, TO); value ratio 1.38. Their playoff odds 72% → 64%, title odds 3% → 2%.
- **Roster:** I add Neemias Queta from waivers; they drop Daniss Jenkins.
- **Risks:** Dillon Brooks: DAY_TO_DAY; Neemias Queta: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (OG Anunoby and Dillon Brooks) for Miles Bridges. It fixes your STL, BLK and adds PTS, 3PM. By my numbers your team comes out ahead in weekly categories. Interested?"

## Free-agent moves

| add | status | drop | reg cats | playoff cats | matchup wins | cats up | cats down | notes |
|---|---|---|---|---|---|---|---|---|
| Collin Gillespie | FREEAGENT | Quentin Grimes | +0.68 | +0.52 | +0.18 | AST, STL, 3PM | PTS, BLK, FG% | DAY_TO_DAY; day-to-day: 75% for rest of this week |
| Tobias Harris | FREEAGENT | Quentin Grimes | +0.72 | +0.45 | +0.21 | REB, STL, BLK, FT%, TO | AST, 3PM | small sample (3 GP) |
| Brook Lopez | FREEAGENT | Quentin Grimes | +0.30 | +0.47 | +0.11 | REB, BLK, FG%, TO | PTS, AST, STL, 3PM |  |
| Neemias Queta | WAIVERS | Quentin Grimes | -0.18 | +0.49 | +0.00 | REB, BLK, FG%, TO | PTS, AST, STL, 3PM, FT% | DAY_TO_DAY; day-to-day: 75% for rest of this week |
| Cameron Johnson | WAIVERS | Quentin Grimes | -0.05 | +0.33 | -0.03 | STL, TO | PTS, AST |  |

Each pickup is paired with the drop that leaves my team strongest. Waiver claims process on Sundays (24h waivers).

## Assumptions and limits

- **Rates:** this season gets weight GP/(GP+12) (10 games → 45%, 20 → 63%, 40 → 77%). The rest comes from a prior = 60% ESPN 2026-27 projection + 40% last season (last season's share shrinks if he played under 40 games). FG% and FT% shrink by attempts (prior worth 150 FGA / 60 FTA). Last-15/30-day splits are reported as trends, not used in the rates, to avoid overreacting to 5-7 game samples.
- **Availability:** each player plays ESPN-projected GP/82 of remaining games (capped 60-95%; 85% if no projection). OUT players have no return date in the export, so they are assumed out for the rest of week 9 and week 10. OUT with zero games this season, and anyone in an IR slot, are not projected at all. DAY_TO_DAY = 75% for the rest of this week.
- **Kawhi Leonard (my IR):** not counted anywhere above. If he returned in week 8 at his blended rates and I dropped Dillon Brooks, the model adds +1.93 regular-season categories and +0.62 playoff categories. That is a scenario, not a forecast: the export has no return date.
- **Lineups:** every day the 10 slots are filled by position eligibility, best players first; bench players only count on days a slot is open. Opponents are assumed to set optimal lineups and keep their current rosters.
- **Week-to-week noise:** game-to-game variance from the game logs, scaled up where real weekly swings were larger. Categories are treated as independent when converting to matchup win odds.
- **Playoffs:** opponent = average of the five strongest other teams by projection (BBB, SS, NYK, TT, CAL). ⚠️ Week 20-22 boundaries are derived, so games-per-team in those weeks may shift.
- **Trades:** Luka is never offered. OUT and IR players are left out of trades (no return dates). When I receive more players than I send, the weakest fit on my roster is cut; when I send more, I add the best free agent for my needs. Acceptance uses the partner's own category gain plus a value check; real managers may value players differently.
- **Small samples:** about 10 games into the season. Trends in the last 15 days are shown but not trusted on their own.
- **RotoWire rankings** are shown for reference only and are not used in any calculation.
