# Lukawhi: rest-of-season analysis

Built from the ESPN export dated 2026-12-15 (scoring period 57, week 9 in progress). Re-run with `python3 analysis/run_analysis.py <export folder>`. All numbers come from the export only.

## Data checks

- Game logs (`counts_for_team=1`) vs `matchups.csv`: **90 of 90 team-weeks match exactly** (all 11 stat totals, games started, and FG%/FT% recomputed from makes/attempts).
- Completed weeks used for results: 1, 2, 3, 4, 5, 6, 7, 8. Week 9 is partial: its banked totals are added to the projection for the 5 remaining days (today's unfinished games count as final).
- FG% and FT% are always summed makes / summed attempts.
- Matchup periods 5-22 are derived, not confirmed by ESPN. Playoff weeks 20-22 = 2027-03-08 to 2027-03-28. Anything about playoff schedules (games per team in weeks 20-22) depends on those boundaries and is flagged ⚠️.
- Players in the export: 399; with usable rates: 397. Game-to-game noise was measured from 3835 game-log rows; model noise vs real week-to-week swings:

| category | empirical_to_model_sd_ratio |
|---|---|
| PTS | 1.08 |
| REB | 1.19 |
| AST | 1.20 |
| STL | 0.96 |
| BLK | 1.12 |
| 3PM | 0.96 |
| FG% | 1.07 |
| FT% | 1.18 |
| TO | 1.11 |

Ratios above 1 mean real weeks swing more than pure game-to-game noise; the model uses max(1, ratio).

## My team identity

Record 40-31-1 (seed 2); all-play 384-251-13 (best in the league).

This week (week 9, vs SS, partly played): expected 4.6 categories, 53% chance to win the matchup.

Model outlook with the current roster: **5.25 categories per regular week**, **4.62 per playoff week** vs the likely playoff field (BBB, SS, NYK, CAL, TT). Playoff odds 100%, top-2 seed (bye) 83%, title 26%.

Season simulation (20,000 runs, current rosters):

| team | record | proj final cat wins | playoffs | top-2 seed | title |
|---|---|---|---|---|---|
| BBB (Bryan) | 37-34-1 | 93 | 99% | 43% | 35% |
| SS (Simon) | 44-28-0 | 96 | 100% | 67% | 29% |
| LK (Tyler) | 40-31-1 | 98 | 100% | 83% | 26% |
| NYK (Juno) | 35-37-0 | 84 | 60% | 1% | 3% |
| BCn (Andrew) | 38-33-1 | 86 | 76% | 2% | 3% |
| 76Er (Andy) | 39-33-0 | 86 | 78% | 3% | 2% |
| NYX2 (John) | 38-32-2 | 83 | 56% | 1% | 1% |
| TT (Eric) | 34-37-1 | 80 | 29% | 0% | 1% |
| CAL (Calvin) | 19-52-1 | 71 | 0% | 0% | 0% |
| LS (Sam) | 32-39-1 | 73 | 1% | 0% | 0% |

| category | rank wk1-3 | my avg/week | won in my matchups | all-play W-L-T | all-play win% | proj win% (my schedule) | proj win% (playoffs) | proj win% vs field | group |
|---|---|---|---|---|---|---|---|---|---|
| PTS | 5 | 615.300 | 2/8 | 36-36-0 | 50% | 44% | 28% | 51% | SWING |
| REB | 3 | 231.100 | 6/8 | 54-18-0 | 75% | 89% | 67% | 83% | LOCK |
| AST | 4 | 152.100 | 7/8 | 46-23-3 | 66% | 62% | 51% | 60% | SWING |
| STL | 1 | 43.500 | 6/8 | 51-18-3 | 73% | 66% | 61% | 66% | SWING |
| BLK | 3 | 26.900 | 5/8 | 46-22-4 | 67% | 68% | 48% | 64% | SWING |
| 3PM | 2 | 76.500 | 5/8 | 55-16-1 | 77% | 68% | 71% | 71% | SWING |
| FG% | 5 | 0.474 | 4/8 | 44-28-0 | 61% | 55% | 50% | 58% | SWING |
| FT% | 10 | 0.773 | 2/8 | 22-50-0 | 31% | 24% | 25% | 26% | LOST CAUSE |
| TO | 7 | 78.600 | 3/8 | 30-40-2 | 43% | 49% | 59% | 46% | SWING |

Groups use the average of the regular-season and playoff projections: LOCK ≥ 70%, LOST CAUSE ≤ 30%, otherwise SWING.

**Who we are:** a deep, balanced Luka team. Strongest categories: REB (78%), 3PM (70%), STL (64%); locks: REB. Weakest: FT% (25%), PTS (36%); lost causes: FT%. The categories that move the most per unit of talent are **AST**, **PTS** and **BLK** (one good specialist ≈ +0.10, +0.09, +0.06 categories a week). **Aim for** players whose value comes from AST, PTS and BLK. **Avoid paying for** STL or FT% specialists: the same quality of player adds only +0.04 / +0.04 a week there, because you already win them 64% / 25% of the time. Players who hurt FT% are acceptable if they bring AST or PTS: FT% is already your weakest category (25%), and an elite FT% specialist only moves it +0.04 a week, less than a specialist in AST (+0.10).

### Punt or stay balanced?

| strategy | moves | cats/reg week | cats/playoff week | matchup win % | still win punted cat |
|---|---|---|---|---|---|
| Current roster (no moves) |  | 5.25 | 4.62 | 71% |  |
| Balanced (best 2 waiver moves for all 9 cats) | add Tobias Harris / drop Jusuf Nurkic; add Collin Gillespie / drop Dillon Brooks | 5.42 | 4.81 | 75% |  |
| Punt PTS (best 2 waiver moves ignoring PTS) | add Collin Gillespie / drop Dillon Brooks; add Tobias Harris / drop Norman Powell | 5.26 | 4.75 | 72% | 26% |
| Punt REB (best 2 waiver moves ignoring REB) | add CJ McCollum / drop Jusuf Nurkic; add Collin Gillespie / drop Dillon Brooks | 5.36 | 4.79 | 73% | 80% |
| Punt AST (best 2 waiver moves ignoring AST) | add Brook Lopez / drop Jusuf Nurkic; add Tobias Harris / drop Davion Mitchell | 5.21 | 4.55 | 71% | 24% |
| Punt STL (best 2 waiver moves ignoring STL) | add Brook Lopez / drop Jusuf Nurkic; add CJ McCollum / drop Dillon Brooks | 5.34 | 4.82 | 73% | 64% |
| Punt BLK (best 2 waiver moves ignoring BLK) | add Collin Gillespie / drop Jusuf Nurkic; add Tobias Harris / drop Dillon Brooks | 5.42 | 4.81 | 75% | 69% |
| Punt 3PM (best 2 waiver moves ignoring 3PM) | add Tobias Harris / drop Dillon Brooks; add CJ McCollum / drop Jusuf Nurkic | 5.39 | 4.81 | 74% | 69% |
| Punt FG% (best 2 waiver moves ignoring FG%) | add Collin Gillespie / drop Jusuf Nurkic; add Tobias Harris / drop Dillon Brooks | 5.42 | 4.81 | 75% | 50% |
| Punt FT% (best 2 waiver moves ignoring FT%) | add Collin Gillespie / drop Dillon Brooks; add Brook Lopez / drop Jusuf Nurkic | 5.38 | 4.83 | 74% | 28% |
| Punt TO (best 2 waiver moves ignoring TO) | add Collin Gillespie / drop Dillon Brooks; add CJ McCollum / drop Jusuf Nurkic | 5.36 | 4.79 | 73% | 54% |

Each strategy gets the same tools (the two best waiver moves), chosen to maximise that strategy's target categories; the columns then count all 9 categories honestly.

**Verdict: stay balanced.** No punt beats the balanced plan (best punt: Punt 3PM, 5.39 vs 5.42 categories a regular week and 4.81 vs 4.81 in the playoffs). Your swing categories are close enough that giving one away costs more than it frees up. (For BLK, FG% the best 'punt' moves are the same as the balanced moves, so those aren't real punts.)

## Stats to target

| category | boost tested (≈ one good specialist) | extra cats / reg week | extra cats / playoff week | extra matchup wins ROS |
|---|---|---|---|---|
| AST | +6.9 AST per week | +0.099 | +0.096 | +0.25 |
| PTS | +19.9 PTS per week | +0.091 | +0.093 | +0.23 |
| BLK | +1.7 BLK per week | +0.062 | +0.072 | +0.16 |
| TO | -2.7 TO per week | +0.064 | +0.064 | +0.15 |
| REB | +8.4 REB per week | +0.037 | +0.070 | +0.11 |
| FG% | +2.3 extra made FG on the same attempts per week | +0.050 | +0.056 | +0.12 |
| 3PM | +3.3 3PM per week | +0.050 | +0.047 | +0.13 |
| FT% | +1.1 extra made FT on the same attempts per week | +0.044 | +0.047 | +0.09 |
| STL | +1.2 STL per week | +0.041 | +0.042 | +0.11 |

Boost = one standard deviation of that stat among the top 150 players, times 3.5 games a week.

**Focus on, in order:** 1. AST (+0.10/wk), 2. PTS (+0.09/wk), 3. BLK (+0.06/wk), 4. TO (+0.06/wk).

## Player rankings

Per-game values are rest-of-season blended rates. **z** = 9-cat value per game vs the top 150 players (FG%/FT% weighted by attempts). **ROS games** = remaining NBA games × availability. **VORP** = value above the 10th-best healthy free agent (z -2.37) × ROS games. **Cats vs best FA** = categories I'd lose (full simulation) if I swapped him for the best free agent for my team; near zero or negative = replaceable. **Playoff games** = NBA games in weeks 20-22 ⚠️ (derived week boundaries).

### My roster

| player | pos | GP | PTS | REB | AST | STL | BLK | 3PM | FG% | FT% | TO | z | ROS games | playoff games | VORP | cats vs best FA (reg) | cats vs best FA (playoffs) | best FA swap | RotoWire | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Luka Doncic | PG | 21 | 34.89 | 7.28 | 8.15 | 1.80 | 0.55 | 4.35 | 0.459 | 0.844 | 4.57 | 7.61 | 41 | 10 | 412 | +6.44 | +1.18 | Collin Gillespie |  | day-to-day: 75% for rest of this week |
| Kawhi Leonard | SF/PF | 2 | 25.24 | 6.44 | 3.25 | 2.02 | 0.53 | 2.39 | 0.471 | 0.903 | 1.96 | 6.08 | 0 | 11 | 0 |  |  |  |  | on IR slot: not projected (no return date in data); OUT: assumed back after week 10 (no date in data); small sample (2 GP) |
| Karl-Anthony Towns | C | 24 | 21.37 | 12.63 | 3.98 | 0.88 | 0.75 | 1.79 | 0.534 | 0.799 | 2.74 | 3.39 | 41 | 10 | 235 | +2.94 | +0.82 | Tobias Harris |  |  |
| Dyson Daniels | PG/SG | 25 | 10.15 | 7.72 | 5.72 | 2.54 | 0.37 | 0.35 | 0.498 | 0.588 | 1.62 | 2.42 | 46 | 11 | 218 | +2.82 | +0.78 | Tobias Harris |  |  |
| Donovan Clingan | C | 25 | 11.42 | 11.23 | 2.12 | 0.54 | 1.95 | 0.93 | 0.542 | 0.634 | 1.29 | 1.15 | 44 | 10 | 154 | +2.67 | +0.55 | Tobias Harris |  |  |
| OG Anunoby | SF/PF | 20 | 16.59 | 5.46 | 2.16 | 1.41 | 0.86 | 2.28 | 0.436 | 0.849 | 1.74 | 0.99 | 40 | 10 | 134 | +0.68 | +0.07 | Tobias Harris |  |  |
| Evan Mobley | PF/C | 14 | 17.44 | 8.38 | 3.51 | 0.73 | 1.33 | 1.37 | 0.550 | 0.608 | 1.75 | -0.01 | 38 | 9 | 91 | +1.35 | +0.05 | Brook Lopez |  |  |
| Kyshawn George | SG/SF | 26 | 16.39 | 5.01 | 4.41 | 0.95 | 1.15 | 2.36 | 0.458 | 0.789 | 2.68 | -0.38 | 39 | 10 | 78 | +0.93 | +0.05 | Brook Lopez |  |  |
| Jabari Smith Jr. | PF/C | 26 | 15.30 | 6.50 | 1.88 | 0.65 | 0.79 | 2.23 | 0.460 | 0.823 | 1.03 | -0.49 | 44 | 10 | 82 | +1.09 | +0.08 | Tobias Harris |  |  |
| Davion Mitchell | PG | 25 | 13.57 | 2.46 | 7.98 | 1.11 | 0.41 | 1.86 | 0.494 | 0.689 | 2.33 | -1.24 | 43 | 10 | 48 | +1.73 | +0.02 | Brook Lopez |  |  |
| Brandin Podziemski | PG/SG | 23 | 15.65 | 5.05 | 3.87 | 1.02 | 0.32 | 2.47 | 0.470 | 0.724 | 1.71 | -1.31 | 47 | 11 | 49 | +1.06 | +0.22 | Collin Gillespie |  |  |
| Norman Powell | SG/SF | 15 | 22.09 | 3.15 | 2.43 | 1.18 | 0.20 | 2.63 | 0.463 | 0.791 | 2.05 | -1.42 | 41 | 10 | 39 | +0.66 | -0.22 | Collin Gillespie |  |  |
| Jusuf Nurkic | C | 8 | 9.01 | 9.21 | 5.37 | 1.16 | 0.53 | 0.56 | 0.517 | 0.597 | 2.61 | -2.34 | 37 | 10 | 1 | -1.02 | -0.33 | Tobias Harris |  |  |
| Payton Pritchard | PG/SG | 24 | 14.62 | 3.20 | 4.46 | 0.68 | 0.12 | 2.41 | 0.435 | 0.878 | 1.42 | -2.53 | 43 | 11 | 0 | +0.33 | +0.01 | Collin Gillespie |  | day-to-day: 75% for rest of this week |
| Dillon Brooks | SG/SF | 25 | 17.97 | 3.55 | 2.15 | 0.68 | 0.11 | 2.17 | 0.473 | 0.794 | 1.75 | -3.46 | 42 | 12 | 0 | -0.76 | -0.25 | Collin Gillespie |  |  |

### Top available players (free agents / waivers)

| player | status | pos | GP | PTS | REB | AST | STL | BLK | 3PM | FG% | FT% | TO | z | RotoWire | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jalen Williams | FREEAGENT | SF/PF | 3 | 18.21 | 4.80 | 4.98 | 1.26 | 0.52 | 1.15 | 0.473 | 0.820 | 1.84 | 0.20 |  | OUT; OUT: assumed back after week 10 (no date in data); small sample (3 GP) |
| Matisse Thybulle | FREEAGENT | SF | 25 | 6.81 | 2.36 | 1.03 | 2.19 | 0.75 | 1.43 | 0.439 | 0.818 | 0.98 | -0.49 |  |  |
| Tobias Harris | FREEAGENT | SF/PF | 1 | 13.40 | 5.36 | 2.44 | 0.97 | 0.56 | 1.27 | 0.472 | 0.854 | 1.13 | -1.22 |  | small sample (1 GP) |
| Cason Wallace | FREEAGENT | PG/SG | 3 | 8.03 | 2.95 | 2.30 | 1.99 | 0.30 | 1.23 | 0.431 | 0.809 | 0.93 | -1.30 |  | OUT; OUT: assumed back after week 10 (no date in data); small sample (3 GP) |
| Collin Gillespie | FREEAGENT | PG | 25 | 11.01 | 3.51 | 4.11 | 1.34 | 0.12 | 2.48 | 0.423 | 0.841 | 1.61 | -1.67 |  | DAY_TO_DAY; day-to-day: 75% for rest of this week |
| Paul Reed | FREEAGENT | PF/C | 21 | 9.93 | 5.98 | 1.78 | 1.17 | 0.88 | 0.31 | 0.585 | 0.683 | 1.27 | -1.75 |  | OUT; OUT: assumed back after week 10 (no date in data) |
| CJ McCollum | FREEAGENT | PG/SG | 14 | 16.56 | 3.21 | 3.87 | 0.99 | 0.49 | 2.16 | 0.443 | 0.811 | 1.82 | -1.86 |  | OUT; OUT: assumed back after week 10 (no date in data) |
| Zach Edey | FREEAGENT | C | 21 | 10.41 | 8.46 | 1.03 | 0.46 | 1.24 | 0.10 | 0.607 | 0.818 | 1.54 | -1.88 |  |  |
| De'Anthony Melton | FREEAGENT | PG/SG | 24 | 10.74 | 3.57 | 2.97 | 1.56 | 0.52 | 1.99 | 0.395 | 0.833 | 1.86 | -1.96 |  |  |
| Kelly Oubre Jr. | FREEAGENT | SG/SF | 23 | 12.82 | 4.03 | 1.20 | 1.04 | 0.80 | 1.45 | 0.473 | 0.771 | 0.96 | -2.04 |  |  |
| Alex Caruso | FREEAGENT | PG/SG | 19 | 8.49 | 3.49 | 2.70 | 1.33 | 0.55 | 1.45 | 0.448 | 0.815 | 1.26 | -2.16 |  | minutes up (+6 last 15d) |
| Brook Lopez | FREEAGENT | C | 24 | 12.03 | 4.79 | 1.64 | 0.59 | 1.05 | 1.58 | 0.489 | 0.771 | 1.07 | -2.20 |  |  |
| Tari Eason | FREEAGENT | SF/PF | 26 | 10.34 | 5.92 | 1.56 | 1.01 | 0.81 | 1.23 | 0.458 | 0.807 | 1.42 | -2.31 |  |  |
| Meleek Thomas | FREEAGENT | SG | 20 | 11.95 | 2.60 | 1.80 | 1.25 | 0.20 | 2.20 | 0.472 | 0.700 | 1.10 | -2.37 |  |  |
| Derrick Jones Jr. | FREEAGENT | SF/PF | 23 | 10.58 | 4.12 | 1.19 | 1.05 | 0.81 | 1.40 | 0.519 | 0.693 | 1.04 | -2.40 |  |  |
| Robert Williams III | FREEAGENT | C | 19 | 6.24 | 6.80 | 1.02 | 0.61 | 1.30 | 0.06 | 0.675 | 0.682 | 0.78 | -2.44 |  |  |
| Ryan Rollins | FREEAGENT | PG/SG | 25 | 12.90 | 4.21 | 4.44 | 1.23 | 0.35 | 1.90 | 0.428 | 0.777 | 2.29 | -2.57 |  |  |
| Kris Dunn | WAIVERS | PG/SG | 24 | 6.42 | 3.66 | 3.57 | 1.60 | 0.36 | 0.68 | 0.460 | 0.777 | 1.43 | -2.62 |  |  |
| Tre Jones | FREEAGENT | PG | 25 | 12.04 | 2.56 | 4.49 | 1.05 | 0.20 | 0.37 | 0.511 | 0.847 | 1.32 | -2.65 |  |  |
| Rui Hachimura | FREEAGENT | SF/PF | 21 | 13.66 | 5.38 | 1.45 | 0.81 | 0.31 | 2.09 | 0.475 | 0.698 | 1.09 | -2.72 |  |  |

## Trade recommendations

### Other teams at a glance

| team | record | proj cats/wk vs field | strong | weak | surplus (trade value they need least) |
|---|---|---|---|---|---|
| BBB (Bryan) | 37-34-1 | 5.16 | BLK, REB, FG%, STL, AST | 3PM, FT% | Walker Kessler, Kel'el Ware, Cooper Flagg |
| SS (Simon) | 44-28-0 | 4.90 | REB, FG% | 3PM, FT% | Jarrett Allen, Cedric Coward, Collin Murray-Boyles |
| NYK (Juno) | 35-37-0 | 4.64 | AST, PTS | 3PM, BLK | LeBron James, Ja Morant, Fred VanVleet |
| CAL (Calvin) | 19-52-1 | 4.50 | 3PM, FT%, TO | REB, AST, STL | Jaren Jackson Jr., Grayson Allen, Nikola Jokic |
| TT (Eric) | 34-37-1 | 4.30 | PTS, FT% | TO, AST, STL | Paul George, Trey Murphy III, Austin Reaves |
| 76Er (Andy) | 39-33-0 | 4.22 | STL, TO | PTS, BLK, FT% | Isaiah Joe, Moussa Diabate, Day'Ron Sharpe |
| BCn (Andrew) | 38-33-1 | 4.18 | 3PM, FT%, PTS | FG%, BLK, TO, REB, STL | Lauri Markkanen, Devin Vassell, John Collins |
| NYX2 (John) | 38-32-2 | 4.03 | BLK | 3PM, REB, PTS | Brandon Ingram, Ace Bailey, Christian Braun |
| LS (Sam) | 32-39-1 | 3.83 | TO, AST, 3PM | REB, PTS, BLK, STL, FG% | Kevin Porter Jr., Kyrie Irving, Ausar Thompson |

1496 trade ideas passed the quick screen; the best 540 were fully simulated (170 help me and look acceptable to the other side). All of them are in trades_evaluated.csv.

**Trades are measured after the free first move: add Tobias Harris, drop Jusuf Nurkic** (see Free-agent moves). So every gain below is on top of that pickup. Title odds after the pickup alone: 29%.

The 15 best acceptable trades by category score were each run through the full season simulation; the five below have the biggest title-odds gain, rounded to the nearest point; differences under about 1 point are simulation noise, so ties are ordered by category score (trade_shortlist_with_title_odds.csv has all 15).

**Score** = extra categories over the remaining regular season + 3 × extra categories in playoff weeks 20-22. **Their gain** = change in their expected categories per week vs the whole league (their own needs). **Acceptable** = value ratio ≥ 0.85 and they lose no more than 0.05 categories a week, or they gain 0.10+ a week with ratio ≥ 0.75. **Value ratio** = trade value they receive ÷ value they give, where trade value = (value above replacement)^1.5 × games (so one star is worth more than two average players); ≥ 0.9 is roughly even.

### 1. Give OG Anunoby + Dillon Brooks → get Amen Thompson (NYK (Juno))

- **Me:** +2.20 categories over the regular season, +0.66 over playoff weeks, +0.58 expected matchup wins. Title odds 29% → 40%.
- **Categories that move for me:** up REB, AST, STL, FG%; down PTS, BLK, 3PM, FT%, TO.
- **Them:** -0.05 categories per week vs the league (up PTS, 3PM, FT%; down REB, AST, FG%); value ratio 1.30. Their playoff odds 60% → 49%, title odds 3% → 2%.
- **Roster:** I add Collin Gillespie from waivers; they drop Jordan Poole.
- **Risks:** Collin Gillespie: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (OG Anunoby and Dillon Brooks) for Amen Thompson. It fixes your 3PM and adds PTS, FT%. By my numbers your team comes out ahead in weekly categories. Interested?"

### 2. Give OG Anunoby + Norman Powell → get Alperen Sengun (NYK (Juno))

- **Me:** +1.34 categories over the regular season, +0.77 over playoff weeks, +0.44 expected matchup wins. Title odds 29% → 40%.
- **Categories that move for me:** up REB, AST, FG%; down PTS, STL, 3PM, FT%, TO.
- **Them:** -0.05 categories per week vs the league (up PTS, STL, 3PM, FT%, TO; down REB, AST, BLK, FG%); value ratio 0.87. Their playoff odds 60% → 50%, title odds 3% → 2%.
- **Roster:** I add Collin Gillespie from waivers; they drop Jordan Poole.
- **Risks:** Alperen Sengun: DAY_TO_DAY; Collin Gillespie: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (OG Anunoby and Norman Powell) for Alperen Sengun. It fixes your 3PM and adds PTS, STL. By my numbers your team comes out ahead in weekly categories. Interested?"

### 3. Give Karl-Anthony Towns + Payton Pritchard → get Scottie Barnes (SS (Simon))

- **Me:** +1.11 categories over the regular season, +0.59 over playoff weeks, +0.31 expected matchup wins. Title odds 29% → 37%.
- **Categories that move for me:** up PTS, AST, STL, BLK; down REB, 3PM, FG%, FT%, TO.
- **Them:** -0.00 categories per week vs the league (up REB, 3PM, FG%, FT%, TO; down PTS, AST, STL, BLK); value ratio 0.87. Their playoff odds 100% → 100%, title odds 29% → 25%.
- **Roster:** I add Collin Gillespie from waivers; they drop Jalen Green.
- **Risks:** Payton Pritchard: DAY_TO_DAY; Collin Gillespie: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (Karl-Anthony Towns and Payton Pritchard) for Scottie Barnes. It fixes your 3PM, FT% and adds REB, FG%. By my numbers your team comes out ahead in weekly categories. Interested?"

### 4. Give OG Anunoby + Payton Pritchard → get Devin Booker (NYX2 (John))

- **Me:** +1.12 categories over the regular season, +0.80 over playoff weeks, +0.27 expected matchup wins. Title odds 29% → 36%.
- **Categories that move for me:** up PTS, AST, STL, 3PM, FG%, FT%; down REB, BLK, TO.
- **Them:** -0.02 categories per week vs the league (up STL, BLK, 3PM, TO; down PTS, AST, FG%); value ratio 0.99. Their playoff odds 57% → 61%, title odds 1% → 0%.
- **Roster:** I add Collin Gillespie from waivers; they drop Jonathan Kuminga.
- **Risks:** Payton Pritchard: DAY_TO_DAY; Collin Gillespie: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (OG Anunoby and Payton Pritchard) for Devin Booker. It fixes your 3PM and adds STL, BLK. By my numbers your team comes out ahead in weekly categories. Interested?"

### 5. Give Karl-Anthony Towns + OG Anunoby → get Cooper Flagg (BBB (Bryan))

- **Me:** +0.22 categories over the regular season, +0.97 over playoff weeks, +0.07 expected matchup wins. Title odds 29% → 36%.
- **Categories that move for me:** up PTS, AST, STL, 3PM, FT%; down REB, BLK, FG%, TO.
- **Them:** +0.12 categories per week vs the league (up PTS, REB, 3PM, FT%; down AST, STL, BLK, TO); value ratio 0.84. Their playoff odds 99% → 100%, title odds 34% → 28%.
- **Roster:** I add Collin Gillespie from waivers; they drop Rudy Gobert.
- **Risks:** Collin Gillespie: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (Karl-Anthony Towns and OG Anunoby) for Cooper Flagg. It fixes your 3PM, FT% and adds PTS, REB. By my numbers your team comes out ahead in weekly categories. Interested?"

## Free-agent moves

| add | status | drop | reg cats | playoff cats | matchup wins | cats up | cats down | notes |
|---|---|---|---|---|---|---|---|---|
| Tobias Harris | FREEAGENT | Jusuf Nurkic | +1.02 | +0.33 | +0.26 | PTS, 3PM, FT%, TO | REB, AST, FG% | small sample (1 GP) |
| Collin Gillespie | FREEAGENT | Jusuf Nurkic | +0.79 | +0.33 | +0.17 | PTS, STL, 3PM, FT%, TO | REB, AST, BLK, FG% | DAY_TO_DAY; day-to-day: 75% for rest of this week |
| Brook Lopez | FREEAGENT | Jusuf Nurkic | +0.56 | +0.36 | +0.13 | PTS, BLK, 3PM, FT%, TO | REB, AST, STL |  |
| CJ McCollum | FREEAGENT | Jusuf Nurkic | +0.49 | +0.34 | +0.10 | PTS, 3PM, FT%, TO | REB, AST, FG% | OUT; OUT: assumed back after week 10 (no date in data) |
| Tristan da Silva | FREEAGENT | Jusuf Nurkic | +0.41 | +0.19 | +0.07 | PTS, 3PM, FT%, TO | REB, AST, STL, BLK, FG% |  |

Each pickup is paired with the drop that leaves my team strongest. Waiver claims process on Sundays (24h waivers).

## Assumptions and limits

- **Rates:** this season gets weight GP/(GP+12) (10 games → 45%, 20 → 63%, 40 → 77%). The rest comes from a prior = 60% ESPN 2026-27 projection + 40% last season (last season's share shrinks if he played under 40 games). FG% and FT% shrink by attempts (prior worth 150 FGA / 60 FTA). Last-15/30-day splits are reported as trends, not used in the rates, to avoid overreacting to 5-7 game samples.
- **Availability:** each player plays ESPN-projected GP/82 of remaining games (capped 60-95%; 85% if no projection). OUT players have no return date in the export, so they are assumed out for the rest of week 9 and week 10. OUT with zero games this season, and anyone in an IR slot, are not projected at all. DAY_TO_DAY = 75% for the rest of this week.
- **Kawhi Leonard (my IR):** not counted anywhere above. If he returned in week 8 at his blended rates and I dropped Dillon Brooks, the model adds +2.72 regular-season categories and +0.81 playoff categories. That is a scenario, not a forecast: the export has no return date.
- **Lineups:** every day the 10 slots are filled by position eligibility, best players first; bench players only count on days a slot is open. Opponents are assumed to set optimal lineups and keep their current rosters.
- **Week-to-week noise:** game-to-game variance from the game logs, scaled up where real weekly swings were larger. Categories are treated as independent when converting to matchup win odds.
- **Playoffs:** opponent = average of the five strongest other teams by projection (BBB, SS, NYK, CAL, TT). ⚠️ Week 20-22 boundaries are derived, so games-per-team in those weeks may shift.
- **Trades:** Luka is never offered. OUT and IR players are left out of trades (no return dates). When I receive more players than I send, the weakest fit on my roster is cut; when I send more, I add the best free agent for my needs. Acceptance uses the partner's own category gain plus a value check; real managers may value players differently.
- **Small samples:** about 10 games into the season. Trends in the last 15 days are shown but not trusted on their own.
- **RotoWire rankings** are shown for reference only and are not used in any calculation.
