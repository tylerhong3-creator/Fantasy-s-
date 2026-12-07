# Lukawhi: rest-of-season analysis

Built from the ESPN export dated 2026-12-07 (scoring period 49, week 8 in progress). Re-run with `python3 analysis/run_analysis.py <export folder>`. All numbers come from the export only.

## Data checks

- Game logs (`counts_for_team=1`) vs `matchups.csv`: **70 of 70 team-weeks match exactly** (all 11 stat totals, games started, and FG%/FT% recomputed from makes/attempts).
- Completed weeks used for results: 1, 2, 3, 4, 5, 6, 7. Week 8 is partial: its banked totals are added to the projection for the 6 remaining days (today's unfinished games count as final).
- FG% and FT% are always summed makes / summed attempts.
- Matchup periods 5-22 are derived, not confirmed by ESPN. Playoff weeks 20-22 = 2027-03-08 to 2027-03-28. Anything about playoff schedules (games per team in weeks 20-22) depends on those boundaries and is flagged ⚠️.
- Players in the export: 400; with usable rates: 398. Game-to-game noise was measured from 3381 game-log rows; model noise vs real week-to-week swings:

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
| TO | 1.15 |

Ratios above 1 mean real weeks swing more than pure game-to-game noise; the model uses max(1, ratio).

## My team identity

Record 38-24-1 (seed 1); all-play 348-209-10 (best in the league).

This week (week 8, vs 76Er, partly played): expected 4.8 categories, 59% chance to win the matchup.

Model outlook with the current roster: **5.35 categories per regular week**, **4.56 per playoff week** vs the likely playoff field (BBB, SS, CAL, NYK, TT). Playoff odds 100%, top-2 seed (bye) 96%, title 26%.

Season simulation (20,000 runs, current rosters):

| team | record | proj final cat wins | playoffs | top-2 seed | title |
|---|---|---|---|---|---|
| BBB (Bryan) | 35-28-0 | 96 | 100% | 63% | 34% |
| SS (Simon) | 37-26-0 | 93 | 99% | 35% | 26% |
| LK (Tyler) | 38-24-1 | 102 | 100% | 96% | 26% |
| NYK (Juno) | 30-33-0 | 86 | 83% | 3% | 7% |
| NYX2 (John) | 36-25-2 | 86 | 89% | 4% | 3% |
| TT (Eric) | 28-35-0 | 81 | 50% | 0% | 2% |
| CAL (Calvin) | 17-45-1 | 75 | 10% | 0% | 1% |
| 76Er (Andy) | 32-31-0 | 80 | 37% | 0% | 1% |
| BCn (Andrew) | 31-31-1 | 78 | 25% | 0% | 1% |
| LS (Sam) | 28-34-1 | 75 | 8% | 0% | 0% |

| category | rank wk1-3 | my avg/week | won in my matchups | all-play W-L-T | all-play win% | proj win% (my schedule) | proj win% (playoffs) | proj win% vs field | group |
|---|---|---|---|---|---|---|---|---|---|
| PTS | 5 | 644.100 | 2/7 | 33-30-0 | 52% | 44% | 19% | 45% | SWING |
| REB | 3 | 238.000 | 5/7 | 46-17-0 | 73% | 81% | 58% | 78% | SWING |
| AST | 3 | 160.400 | 7/7 | 43-17-3 | 71% | 69% | 55% | 65% | SWING |
| STL | 1 | 45.300 | 6/7 | 45-15-3 | 74% | 68% | 61% | 69% | SWING |
| BLK | 3 | 28.400 | 5/7 | 45-16-2 | 73% | 69% | 51% | 65% | SWING |
| 3PM | 2 | 80.100 | 4/7 | 50-13-0 | 79% | 72% | 74% | 74% | LOCK |
| FG% | 5 | 0.473 | 4/7 | 38-25-0 | 60% | 52% | 46% | 55% | SWING |
| FT% | 9 | 0.777 | 2/7 | 22-41-0 | 35% | 33% | 30% | 32% | SWING |
| TO | 7 | 81.300 | 3/7 | 26-35-2 | 43% | 47% | 63% | 47% | SWING |

Groups use the average of the regular-season and playoff projections: LOCK ≥ 70%, LOST CAUSE ≤ 30%, otherwise SWING.

**Who we are:** a deep, balanced Luka team. Strongest categories: 3PM (73%), REB (69%), STL (64%); locks: 3PM. Weakest: PTS (31%), FT% (32%); no category is a lost cause. The categories that move the most per unit of talent are **AST**, **PTS** and **REB** (one good specialist ≈ +0.08, +0.09, +0.05 categories a week). **Aim for** players whose value comes from AST, PTS and REB. **Avoid paying for** STL or 3PM specialists: the same quality of player adds only +0.04 / +0.04 a week there, because you already win them 64% / 73% of the time. PTS is your softest spot (31%); fix it only with players who also help AST or PTS.

### Punt or stay balanced?

| strategy | moves | cats/reg week | cats/playoff week | matchup win % | still win punted cat |
|---|---|---|---|---|---|
| Current roster (no moves) |  | 5.35 | 4.56 | 72% |  |
| Balanced (best 2 waiver moves for all 9 cats) | add Collin Gillespie / drop Jusuf Nurkic; add Brook Lopez / drop Jrue Holiday | 5.42 | 4.77 | 74% |  |
| Punt PTS (best 2 waiver moves ignoring PTS) | add Devin Vassell / drop Norman Powell; add Collin Gillespie / drop Jrue Holiday | 5.36 | 4.67 | 73% | 31% |
| Punt REB (best 2 waiver moves ignoring REB) | add Collin Gillespie / drop Jusuf Nurkic; add Devin Vassell / drop Jrue Holiday | 5.46 | 4.71 | 75% | 73% |
| Punt AST (best 2 waiver moves ignoring AST) | add Brook Lopez / drop Jusuf Nurkic; add Zach Edey / drop Davion Mitchell | 5.13 | 4.60 | 67% | 26% |
| Punt STL (best 2 waiver moves ignoring STL) | add Brook Lopez / drop Jrue Holiday; add Tristan da Silva / drop Jusuf Nurkic | 5.39 | 4.63 | 73% | 59% |
| Punt BLK (best 2 waiver moves ignoring BLK) | add Collin Gillespie / drop Jusuf Nurkic; add Devin Vassell / drop Jrue Holiday | 5.46 | 4.71 | 75% | 68% |
| Punt 3PM (best 2 waiver moves ignoring 3PM) | add Kris Dunn / drop Jrue Holiday; add Dominick Barlow / drop Norman Powell | 5.23 | 4.63 | 70% | 57% |
| Punt FG% (best 2 waiver moves ignoring FG%) | add Collin Gillespie / drop Jusuf Nurkic; add Devin Vassell / drop Jrue Holiday | 5.46 | 4.71 | 75% | 46% |
| Punt FT% (best 2 waiver moves ignoring FT%) | add Brook Lopez / drop Jrue Holiday; add Collin Gillespie / drop Jusuf Nurkic | 5.42 | 4.77 | 74% | 36% |
| Punt TO (best 2 waiver moves ignoring TO) | add Collin Gillespie / drop Jusuf Nurkic; add Brook Lopez / drop Jrue Holiday | 5.42 | 4.77 | 74% | 56% |

Each strategy gets the same tools (the two best waiver moves), chosen to maximise that strategy's target categories; the columns then count all 9 categories honestly.

**Verdict:** Punt REB scores best (5.46 vs balanced 5.42 per regular week). Consider it.

## Stats to target

| category | boost tested (≈ one good specialist) | extra cats / reg week | extra cats / playoff week | extra matchup wins ROS |
|---|---|---|---|---|
| AST | +7.0 AST per week | +0.083 | +0.094 | +0.22 |
| PTS | +19.9 PTS per week | +0.093 | +0.080 | +0.22 |
| REB | +8.4 REB per week | +0.050 | +0.089 | +0.15 |
| BLK | +1.7 BLK per week | +0.060 | +0.072 | +0.16 |
| TO | -2.7 TO per week | +0.063 | +0.060 | +0.14 |
| FG% | +2.3 extra made FG on the same attempts per week | +0.052 | +0.060 | +0.11 |
| FT% | +1.1 extra made FT on the same attempts per week | +0.047 | +0.048 | +0.10 |
| 3PM | +3.3 3PM per week | +0.042 | +0.049 | +0.11 |
| STL | +1.2 STL per week | +0.039 | +0.043 | +0.10 |

Boost = one standard deviation of that stat among the top 150 players, times 3.5 games a week.

**Focus on, in order:** 1. AST (+0.08/wk), 2. PTS (+0.09/wk), 3. REB (+0.05/wk), 4. BLK (+0.06/wk).

## Player rankings

Per-game values are rest-of-season blended rates. **z** = 9-cat value per game vs the top 150 players (FG%/FT% weighted by attempts). **ROS games** = remaining NBA games × availability. **VORP** = value above the 10th-best healthy free agent (z -2.19) × ROS games. **Cats vs best FA** = categories I'd lose (full simulation) if I swapped him for the best free agent for my team; near zero or negative = replaceable. **Playoff games** = NBA games in weeks 20-22 ⚠️ (derived week boundaries).

### My roster

| player | pos | GP | PTS | REB | AST | STL | BLK | 3PM | FG% | FT% | TO | z | ROS games | playoff games | VORP | cats vs best FA (reg) | cats vs best FA (playoffs) | best FA swap | RotoWire | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Luka Doncic | PG | 21 | 34.89 | 7.28 | 8.15 | 1.80 | 0.55 | 4.35 | 0.459 | 0.844 | 4.57 | 7.59 | 43 | 10 | 422 | +6.41 | +1.14 | Collin Gillespie |  |  |
| Kawhi Leonard | SF/PF | 2 | 25.24 | 6.44 | 3.25 | 2.02 | 0.53 | 2.39 | 0.471 | 0.903 | 1.96 | 6.08 | 0 | 11 | 0 |  |  |  |  | on IR slot: not projected (no return date in data); OUT: assumed back after week 9 (no date in data); small sample (2 GP) |
| Karl-Anthony Towns | C | 21 | 21.34 | 12.62 | 4.06 | 0.87 | 0.72 | 1.86 | 0.531 | 0.782 | 2.84 | 2.96 | 43 | 10 | 223 | +3.62 | +0.82 | Collin Gillespie |  |  |
| Dyson Daniels | PG/SG | 22 | 10.45 | 7.55 | 5.70 | 2.52 | 0.38 | 0.38 | 0.510 | 0.580 | 1.55 | 2.55 | 48 | 11 | 228 | +3.17 | +1.05 | Collin Gillespie |  |  |
| Donovan Clingan | C | 23 | 11.62 | 11.24 | 2.07 | 0.57 | 2.04 | 0.98 | 0.546 | 0.634 | 1.27 | 1.45 | 46 | 10 | 168 | +2.84 | +0.58 | Brook Lopez |  |  |
| OG Anunoby | SF/PF | 18 | 16.43 | 5.39 | 2.18 | 1.44 | 0.88 | 2.07 | 0.435 | 0.854 | 1.82 | 0.83 | 42 | 10 | 127 | +0.68 | +0.41 | Devin Vassell |  | day-to-day: 75% for rest of this week |
| Evan Mobley | PF/C | 12 | 17.77 | 8.41 | 3.59 | 0.71 | 1.40 | 1.44 | 0.554 | 0.635 | 1.73 | 0.63 | 36 | 9 | 101 | +0.54 | +0.44 | Devin Vassell |  | OUT: assumed back after week 9 (no date in data) |
| Jabari Smith Jr. | PF/C | 23 | 15.39 | 6.43 | 1.87 | 0.68 | 0.83 | 2.25 | 0.473 | 0.814 | 1.09 | -0.24 | 46 | 10 | 90 | +1.86 | +0.35 | Tristan da Silva |  |  |
| Davion Mitchell | PG | 21 | 13.91 | 2.45 | 7.92 | 1.16 | 0.43 | 1.94 | 0.509 | 0.684 | 2.25 | -0.73 | 45 | 10 | 66 | +1.67 | +0.07 | Collin Gillespie |  |  |
| Kyshawn George | SG/SF | 23 | 16.82 | 4.75 | 4.45 | 0.83 | 1.02 | 2.42 | 0.463 | 0.794 | 2.59 | -0.75 | 42 | 10 | 60 | +0.42 | +0.12 | Devin Vassell |  |  |
| Norman Powell | SG/SF | 13 | 21.93 | 3.24 | 2.46 | 1.28 | 0.21 | 2.60 | 0.457 | 0.790 | 2.01 | -1.22 | 39 | 10 | 37 | -0.69 | +0.06 | Devin Vassell |  | OUT: assumed back after week 9 (no date in data) |
| Brandin Podziemski | PG/SG | 19 | 15.64 | 4.80 | 3.76 | 1.06 | 0.37 | 2.43 | 0.458 | 0.741 | 1.67 | -1.35 | 49 | 11 | 41 | +1.21 | +0.14 | Brook Lopez |  |  |
| Jrue Holiday | PG/SG | 22 | 13.83 | 4.05 | 4.75 | 1.13 | 0.25 | 2.30 | 0.447 | 0.864 | 2.15 | -1.38 | 43 | 10 | 35 | -0.38 | -0.19 | Devin Vassell |  | day-to-day: 75% for rest of this week |
| Payton Pritchard | PG/SG | 23 | 14.46 | 3.24 | 4.44 | 0.67 | 0.12 | 2.42 | 0.434 | 0.878 | 1.40 | -2.52 | 46 | 11 | 0 | +0.01 | +0.06 | Devin Vassell |  |  |
| Jusuf Nurkic | C | 5 | 9.13 | 9.01 | 5.26 | 1.02 | 0.45 | 0.60 | 0.502 | 0.603 | 2.25 | -2.84 | 40 | 10 | 0 | -0.81 | -0.27 | Collin Gillespie |  |  |

### Top available players (free agents / waivers)

| player | status | pos | GP | PTS | REB | AST | STL | BLK | 3PM | FG% | FT% | TO | z | RotoWire | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jalen Williams | FREEAGENT | SF/PF | 3 | 18.21 | 4.80 | 4.98 | 1.26 | 0.52 | 1.15 | 0.473 | 0.820 | 1.84 | 0.17 |  | OUT; OUT: assumed back after week 9 (no date in data); small sample (3 GP) |
| Kevin Porter Jr. | WAIVERS | PG/SG | 2 | 13.54 | 4.63 | 5.80 | 1.62 | 0.37 | 0.93 | 0.450 | 0.858 | 2.29 | -0.38 |  | small sample (2 GP) |
| Devin Vassell | FREEAGENT | SG/SF | 22 | 12.55 | 3.78 | 2.89 | 1.40 | 0.46 | 1.95 | 0.421 | 0.846 | 0.83 | -0.57 |  |  |
| Matisse Thybulle | FREEAGENT | SF | 23 | 6.66 | 2.30 | 1.01 | 2.09 | 0.80 | 1.46 | 0.437 | 0.811 | 0.97 | -0.84 |  |  |
| Cason Wallace | FREEAGENT | PG/SG | 3 | 8.03 | 2.95 | 2.30 | 1.99 | 0.30 | 1.23 | 0.431 | 0.809 | 0.93 | -1.36 |  | OUT; OUT: assumed back after week 9 (no date in data); small sample (3 GP) |
| Collin Gillespie | FREEAGENT | PG | 22 | 10.99 | 3.61 | 4.03 | 1.34 | 0.13 | 2.40 | 0.419 | 0.838 | 1.57 | -1.78 |  |  |
| Paul Reed | FREEAGENT | PF/C | 21 | 9.93 | 5.98 | 1.78 | 1.17 | 0.88 | 0.31 | 0.585 | 0.683 | 1.27 | -1.81 |  | DAY_TO_DAY; day-to-day: 75% for rest of this week |
| Zach Edey | WAIVERS | C | 18 | 10.31 | 8.47 | 0.97 | 0.44 | 1.36 | 0.11 | 0.603 | 0.812 | 1.59 | -1.87 |  | minutes down (-4 last 15d) |
| CJ McCollum | FREEAGENT | PG/SG | 14 | 16.56 | 3.21 | 3.87 | 0.99 | 0.49 | 2.16 | 0.443 | 0.811 | 1.82 | -1.87 |  | OUT; OUT: assumed back after week 9 (no date in data) |
| Alex Caruso | FREEAGENT | PG/SG | 17 | 8.52 | 3.35 | 2.68 | 1.39 | 0.56 | 1.48 | 0.459 | 0.817 | 1.24 | -1.91 |  | minutes up (+5 last 15d) |
| Brook Lopez | FREEAGENT | C | 22 | 12.53 | 4.96 | 1.65 | 0.53 | 1.08 | 1.67 | 0.492 | 0.771 | 1.13 | -2.05 |  |  |
| Kelly Oubre Jr. | FREEAGENT | SG/SF | 20 | 12.84 | 3.90 | 1.22 | 1.02 | 0.75 | 1.34 | 0.484 | 0.779 | 0.96 | -2.16 |  |  |
| Robert Williams III | FREEAGENT | C | 17 | 6.57 | 6.86 | 1.05 | 0.65 | 1.29 | 0.06 | 0.679 | 0.687 | 0.80 | -2.19 |  |  |
| Meleek Thomas | FREEAGENT | SG | 19 | 12.26 | 2.58 | 1.79 | 1.26 | 0.21 | 2.32 | 0.476 | 0.700 | 1.16 | -2.20 |  | DAY_TO_DAY; day-to-day: 75% for rest of this week |
| De'Anthony Melton | FREEAGENT | PG/SG | 21 | 10.65 | 3.62 | 3.00 | 1.52 | 0.48 | 1.96 | 0.389 | 0.834 | 1.84 | -2.28 |  |  |
| Kris Dunn | FREEAGENT | PG/SG | 22 | 6.68 | 3.79 | 3.64 | 1.64 | 0.38 | 0.72 | 0.469 | 0.777 | 1.45 | -2.32 |  |  |
| Cameron Johnson | FREEAGENT | SF/PF | 18 | 12.51 | 3.58 | 2.42 | 1.08 | 0.22 | 2.05 | 0.454 | 0.826 | 1.21 | -2.32 |  |  |
| Derrick Jones Jr. | FREEAGENT | SF/PF | 21 | 10.55 | 4.09 | 1.17 | 1.05 | 0.86 | 1.36 | 0.518 | 0.705 | 1.05 | -2.34 |  |  |
| Peyton Watson | FREEAGENT | SF/PF | 19 | 12.76 | 4.66 | 2.23 | 0.90 | 1.44 | 1.40 | 0.453 | 0.679 | 1.67 | -2.54 |  |  |
| Dominick Barlow | FREEAGENT | PF/C | 6 | 8.62 | 5.19 | 0.98 | 0.92 | 0.94 | 0.25 | 0.568 | 0.715 | 0.69 | -2.55 |  |  |

## Trade recommendations

### Other teams at a glance

| team | record | proj cats/wk vs field | strong | weak | surplus (trade value they need least) |
|---|---|---|---|---|---|
| BBB (Bryan) | 35-28-0 | 5.16 | BLK, REB, FG%, STL, AST | 3PM | Walker Kessler, Kel'el Ware, Anthony Davis |
| SS (Simon) | 37-26-0 | 4.89 | REB, FG% | 3PM, FT%, AST | Jarrett Allen, Cedric Coward, Shai Gilgeous-Alexander |
| CAL (Calvin) | 17-45-1 | 4.76 | 3PM, FT%, TO | AST, STL, REB | Alex Sarr, Grayson Allen, Julian Champagnie |
| NYK (Juno) | 30-33-0 | 4.70 | AST, PTS, REB | 3PM, BLK | Ja Morant, LeBron James, Fred VanVleet |
| TT (Eric) | 28-35-0 | 4.38 | PTS, FT% | TO, AST | Paul George, Trey Murphy III, Austin Reaves |
| NYX2 (John) | 36-25-2 | 4.12 | BLK | 3PM, REB | Brandon Ingram, Christian Braun, Josh Hart |
| 76Er (Andy) | 32-31-0 | 4.00 | TO, STL | BLK, PTS, AST, FT%, REB | Zion Williamson, VJ Edgecombe, Isaiah Hartenstein |
| LS (Sam) | 28-34-1 | 3.88 | TO, 3PM, AST | REB, BLK, PTS, STL, FG% | Kyrie Irving, Ausar Thompson, Jalen Smith |
| BCn (Andrew) | 31-31-1 | 3.80 | 3PM, FT% | FG%, TO, STL, REB, PTS | Darius Garland, Keyonte George, Jayson Tatum |

865 trade ideas passed the quick screen; the best 517 were fully simulated (187 help me and look acceptable to the other side). All of them are in trades_evaluated.csv.

**Trades are measured after the free first move: add Collin Gillespie, drop Jusuf Nurkic** (see Free-agent moves). So every gain below is on top of that pickup. Title odds after the pickup alone: 26%.

The 15 best acceptable trades by category score were each run through the full season simulation; the five below have the biggest title-odds gain, rounded to the nearest point; differences under about 1 point are simulation noise, so ties are ordered by category score (trade_shortlist_with_title_odds.csv has all 15).

**Score** = extra categories over the remaining regular season + 3 × extra categories in playoff weeks 20-22. **Their gain** = change in their expected categories per week vs the whole league (their own needs). **Acceptable** = value ratio ≥ 0.85 and they lose no more than 0.05 categories a week, or they gain 0.10+ a week with ratio ≥ 0.75. **Value ratio** = trade value they receive ÷ value they give, where trade value = (value above replacement)^1.5 × games (so one star is worth more than two average players); ≥ 0.9 is roughly even.

### 1. Give OG Anunoby + Jrue Holiday → get Franz Wagner (BBB (Bryan))

- **Me:** +1.77 categories over the regular season, +1.06 over playoff weeks, +0.47 expected matchup wins. Title odds 26% → 39%.
- **Categories that move for me:** up PTS, REB, AST, BLK, FG%; down STL, 3PM, FT%, TO.
- **Them:** +0.04 categories per week vs the league (up STL, 3PM, FT%, TO; down PTS, REB, AST, BLK, FG%); value ratio 0.98. Their playoff odds 100% → 100%, title odds 34% → 32%.
- **Roster:** I add Brook Lopez from waivers; they drop Rudy Gobert.
- **Risks:** OG Anunoby: DAY_TO_DAY; Jrue Holiday: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (OG Anunoby and Jrue Holiday) for Franz Wagner. It fixes your 3PM and adds STL, FT%. By my numbers your team comes out ahead in weekly categories. Interested?"

### 2. Give OG Anunoby + Jrue Holiday → get LeBron James (NYK (Juno))

- **Me:** +1.29 categories over the regular season, +0.81 over playoff weeks, +0.34 expected matchup wins. Title odds 26% → 36%.
- **Categories that move for me:** up PTS, REB, AST, BLK, FG%, TO; down STL, 3PM, FT%.
- **Them:** +0.08 categories per week vs the league (up REB, STL, BLK, 3PM, FT%; down PTS, AST, FG%); value ratio 1.14. Their playoff odds 84% → 88%, title odds 6% → 8%.
- **Roster:** I add Brook Lopez from waivers; they drop Jordan Poole.
- **Risks:** OG Anunoby: DAY_TO_DAY; Jrue Holiday: DAY_TO_DAY; LeBron James: ESPN projects 78% of games.
- **Pitch:** "You'd get two starters (OG Anunoby and Jrue Holiday) for LeBron James. It fixes your BLK, 3PM and adds REB, STL. By my numbers your team comes out ahead in weekly categories. Interested?"

### 3. Give Karl-Anthony Towns + Jrue Holiday → get Scottie Barnes (SS (Simon))

- **Me:** +0.62 categories over the regular season, +0.70 over playoff weeks, +0.20 expected matchup wins. Title odds 26% → 36%.
- **Categories that move for me:** up PTS, STL, BLK, TO; down REB, AST, 3PM, FT%.
- **Them:** +0.02 categories per week vs the league (up REB, 3PM, FG%, FT%, TO; down PTS, STL, BLK); value ratio 0.91. Their playoff odds 100% → 100%, title odds 26% → 22%.
- **Roster:** I add Brook Lopez from waivers; they drop Jalen Green.
- **Risks:** Jrue Holiday: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (Karl-Anthony Towns and Jrue Holiday) for Scottie Barnes. It fixes your 3PM, FT% and adds REB, FG%. By my numbers your team comes out ahead in weekly categories. Interested?"

### 4. Give OG Anunoby + Jrue Holiday → get Amen Thompson (NYK (Juno))

- **Me:** +1.74 categories over the regular season, +0.77 over playoff weeks, +0.50 expected matchup wins. Title odds 26% → 35%.
- **Categories that move for me:** up PTS, REB, BLK, FG%, TO; down AST, STL, 3PM, FT%.
- **Them:** +0.02 categories per week vs the league (up STL, 3PM, FT%; down PTS, REB, AST, FG%, TO); value ratio 1.96. Their playoff odds 84% → 82%, title odds 6% → 8%.
- **Roster:** I add Brook Lopez from waivers; they drop Jordan Poole.
- **Risks:** OG Anunoby: DAY_TO_DAY; Jrue Holiday: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (OG Anunoby and Jrue Holiday) for Amen Thompson. It fixes your 3PM and adds STL, FT%. By my numbers your team comes out ahead in weekly categories. Interested?"

### 5. Give OG Anunoby + Jrue Holiday → get Kevin Durant (TT (Eric))

- **Me:** +1.52 categories over the regular season, +0.78 over playoff weeks, +0.41 expected matchup wins. Title odds 26% → 34%.
- **Categories that move for me:** up PTS, REB, BLK, FG%, FT%; down AST, STL, 3PM, TO.
- **Them:** +0.01 categories per week vs the league (up STL, 3PM, TO; down PTS, REB, AST, BLK, FG%); value ratio 0.92. Their playoff odds 51% → 59%, title odds 2% → 2%.
- **Roster:** I add Brook Lopez from waivers; they drop Brayden Burries.
- **Risks:** OG Anunoby: DAY_TO_DAY; Jrue Holiday: DAY_TO_DAY.
- **Pitch:** "You'd get two starters (OG Anunoby and Jrue Holiday) for Kevin Durant. It fixes your TO and adds STL, 3PM. By my numbers your team comes out ahead in weekly categories. Interested?"

## Free-agent moves

| add | status | drop | reg cats | playoff cats | matchup wins | cats up | cats down | notes |
|---|---|---|---|---|---|---|---|---|
| Collin Gillespie | FREEAGENT | Jusuf Nurkic | +0.81 | +0.27 | +0.15 | PTS, STL, 3PM, FT%, TO | REB, AST, BLK, FG% |  |
| Devin Vassell | FREEAGENT | Jusuf Nurkic | +0.96 | +0.04 | +0.19 | PTS, STL, 3PM, FT%, TO | REB, AST, FG% |  |
| Brook Lopez | FREEAGENT | Jusuf Nurkic | +0.34 | +0.21 | +0.01 | PTS, BLK, 3PM, FT%, TO | REB, AST, STL |  |
| Tristan da Silva | FREEAGENT | Jusuf Nurkic | +0.43 | +0.02 | +0.03 | PTS, 3PM, FT%, TO | REB, AST, STL, FG% |  |
| Zach Edey | WAIVERS | Jusuf Nurkic | -0.48 | +0.27 | -0.15 | BLK, FG%, FT%, TO | AST, STL, 3PM |  |

Each pickup is paired with the drop that leaves my team strongest. Waiver claims process on Sundays (24h waivers).

## Assumptions and limits

- **Rates:** this season gets weight GP/(GP+12) (10 games → 45%, 20 → 63%, 40 → 77%). The rest comes from a prior = 60% ESPN 2026-27 projection + 40% last season (last season's share shrinks if he played under 40 games). FG% and FT% shrink by attempts (prior worth 150 FGA / 60 FTA). Last-15/30-day splits are reported as trends, not used in the rates, to avoid overreacting to 5-7 game samples.
- **Availability:** each player plays ESPN-projected GP/82 of remaining games (capped 60-95%; 85% if no projection). OUT players have no return date in the export, so they are assumed out for the rest of week 8 and week 9. OUT with zero games this season, and anyone in an IR slot, are not projected at all. DAY_TO_DAY = 75% for the rest of this week.
- **Kawhi Leonard (my IR):** not counted anywhere above. If he returned in week 8 at his blended rates and I dropped Jrue Holiday, the model adds +2.79 regular-season categories and +0.99 playoff categories. That is a scenario, not a forecast: the export has no return date.
- **Lineups:** every day the 10 slots are filled by position eligibility, best players first; bench players only count on days a slot is open. Opponents are assumed to set optimal lineups and keep their current rosters.
- **Week-to-week noise:** game-to-game variance from the game logs, scaled up where real weekly swings were larger. Categories are treated as independent when converting to matchup win odds.
- **Playoffs:** opponent = average of the five strongest other teams by projection (BBB, SS, CAL, NYK, TT). ⚠️ Week 20-22 boundaries are derived, so games-per-team in those weeks may shift.
- **Trades:** Luka is never offered. OUT and IR players are left out of trades (no return dates). When I receive more players than I send, the weakest fit on my roster is cut; when I send more, I add the best free agent for my needs. Acceptance uses the partner's own category gain plus a value check; real managers may value players differently.
- **Small samples:** about 10 games into the season. Trends in the last 15 days are shown but not trusted on their own.
- **RotoWire rankings** are shown for reference only and are not used in any calculation.
