# LuKAT: league update, Dec 14 2026 (Week 9 vs SS)

*From the ESPN export of Dec 13 (Sunday night). Model rerun in `analysis/report.md`. Week 9 scenarios from a one-off script, not saved.*

## Where you really stand

| | |
|---|---|
| Seed | Still **#1**: 38-24-1 before Week 8 |
| All-play record | Best in the league |
| Top-2 seed (bye) | 87% |
| Title odds | 26% (29% after the free-agent move below) |
| BBB's title odds | 34% |
| SS's title odds | 29% |

**Last two weeks:**
- **Week 7:** lost 3-6 to BBB.
- **Week 8:** **4-4-1 vs Andy**, as of the export. You lost AST **93-94** and tied STL 30-30. Going in, the model gave you about 27%, so a tie beat the odds.

**Why it feels bad is mostly injuries, not the roster:**
- **Luka:** right calf contusion (hurt vs OKC). He'll miss at least Monday.
- **Kawhi:** has played only 2 games all season.
- **Powell:** in and out with a hamstring injury.
- **Mobley:** just back from the toe injury.

## Fix this first: Kawhi in the IR slot

The export lists Kawhi as **ACTIVE** (no injury tag), but he's still in your IR slot. On ESPN, a player in IR who isn't tagged OUT usually **blocks every add, drop and trade** until you move him.
- **What we know:** Kawhi's G League assignment and recall happened last week. He said he's aiming for **Dec 26 at Orlando**.
- **If ESPN shows the IR warning:** move him to the bench and drop one player. The model's lowest-rated player is **Dillon Brooks**. Nurkic is next.
- **If he's tagged OUT again:** leave him in IR.

## Week 9 vs Simon (SS)

**Simon's team:**
- **Key players:** SGA, Barnes, Bam, McDaniels and Herro. Jaylen Brown is OUT.
- **Strengths:** #1 in PTS, REB, AST and FG% on the season. He has the most games played in the league.

**Your odds by how many games Luka misses** (Pritchard back; his Sunday absence was for personal reasons, not an injury):

| Luka misses | Win chance |
|---|---|
| All week | 39% |
| 2 games | 47% |
| 1 game (Lakers say maybe back Wed) | **58%** |

**Where the week is decided (if Luka misses 1 game):**

| Category | Your odds |
|---|---|
| 3PM | 84% |
| BLK | 69% |
| AST | 67% |
| REB | 63% |
| STL | 62% |
| TO | 49% |
| FG% | 34% |
| FT% | 28% |
| PTS | 18% |

Don't chase PTS or FT%. Protect AST, REB and STL, and push TO and BLK.

**The move: drop Norman Powell, add Cameron Johnson (DEN, 3 games) or Tobias Harris (SA, 4 games).** That takes you from **58% to about 70%** this week.
- **Why Powell:** he played once and is tagged OUT again. Over the rest of the season the model already rates him at free-agent level (-0.06 categories).
- **Johnson:** 12.5 pts, 2.1 3PM, .827 FT, 1.2 TO.
- **Harris:** just back from a calf strain (1 game played), 13.4 pts, 5.4 reb, .854 FT. He's the model's best rest-of-season pickup: +1.14 categories.
- **Other good fits:** Robert Williams III (POR; BLK and FG%) and Peyton Watson (CLE, 4 games; BLK).

## Trades the model likes now

| Give | Get | From | Title odds |
|---|---|---|---|
| OG + Brooks | **Amen Thompson** | Juno (NYK) | 29% → 37% |
| Kyshawn + OG | **Alperen Sengun** | Juno | → 35% |
| OG + Brooks | Miles Bridges | Andrew (BCn) | → 34% |

KAT + OG for Cooper Flagg (Bryan) adds +0.87 playoff categories but costs regular-season categories. Only consider it once the bye is locked.

## Bottom line

You're 1st with the best underlying team, and the two bad weeks were Luka/Kawhi/Powell absences plus a 1-assist loss. Clear the Kawhi IR issue, swap Powell for a streamer, and pitch Juno on Amen Thompson.

## Is the schedule the problem? (checked against Weeks 1-8 game logs; script: `analysis/schedule_fit.py`)

**Games lost to a full lineup** (your player played but sat on the bench because all 10 slots were full): **1.8 a week**. That's the same as SS and about league average.

**Games started per week:** 37.1, 4th in the league. SS leads with 40.9.

**Recent weekly starts vs league average:**

| Week | Yours | League average | Why |
|---|---|---|---|
| 6 | 33 | 35.8 | Thanksgiving |
| 7 | 30 | 31.1 | |
| 8 | 27 | 27.0 | NBA Cup |

The whole league dropped in those weeks, so you were about average. Your own drop also came from injured players occupying roster spots: Luka, Kawhi, Powell, Mobley.

**Your roster is already spread out:** 15 players on 14 NBA teams. NBA game days come from arena and TV availability, not divisions. Wednesday is the busy night (about 8 games); Tuesday and Saturday are lightest (about 6.5).

**For the rest of the season, the NBA team barely matters:**
- Every team's games land on your open days 88-93% of the time.
- Fully healthy, your roster projects the most starts in the league (about 43.6 a week).

**Real fixes:**
1. Keep 1-2 roster spots for streaming. Fill them from OUT players with no return date (Powell now; Kawhi until about Dec 26).
2. Set lineups every day. On **Nov 1 no starters were set**: Luka (45/15/6), Podziemski and Pritchard all sat on the bench.
3. In the playoffs, add for schedule:
   - DAL, PHX and MEM play 12 games in weeks 20-22; CLE plays only 9.
   - Your thinnest playoff days: Mar 15, Mar 18 and Mar 26 (6+ open slots each).
