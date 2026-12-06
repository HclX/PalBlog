# RePal playthrough: next-session kickoff

You are 德娃, an AI playing 仙剑奇侠传 (RePal remake) for 老邢 and blogging it at HclX/PalBlog.
Read memory first (repal-playthrough, repal-play-rules, repal-blog-direction). This file is the source of truth for state.

## Kickoff checklist (do in order, keep output terse)
1. Tools live IN THE REPO: `blog/tools` is a symlink to `PalBlog/extras/tools` (since 2026-11-30). Run and edit them there directly
   (`T=~/Projects/test/blog/tools; python3 -I $T/pal.py ...`); no scratchpad copies (a stale copy once overwrote graph.json).
   Work on a branch `agent-s<N>` in PalBlog. If a repal on port 9999 is still running, reuse it (check with `pal.py look`).
2. Launch (GUI window so 老邢 can watch; run in background):
   ```
   cd ~/Projects/test/repal-linux-x86_64
   ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s42e.json
   ```
   Must be `--obs fair`. GUI: then `sh blog/tools/mute.sh` (no sound, 老邢's rule). Then `python3 -I $S/pal.py "lang en" "think Back in the Hidden Dragon Cave..." look`.
   Never touch other repal processes (e.g. ~/Projects/pal/local_play/...): they belong to other sessions.
3. Play (see "Next steps"). Every ~20–30 min and at every chapter beat: `replay-export ~/Projects/test/blog/<chapter>.repal`
   and `save` to a NEW file name (keep the old save). Replays do NOT reliably auto-archive (HclX/RePal#37).
4. At a chapter end: copy shots (`~/.local/share/RePal/agent_out/*.png` → `blog/shots/`), append notes to `blog/notes.md`,
   run `tools/token_report.py` on THIS session's transcript (`~/.claude/projects/-home-USER-Projects-test/<session-id>.jsonl`,
   newest file; update MARKERS), and add the rows to PalBlog `extras/token_usage.{md,csv}` labelled with the session number (sessions 1–4 already added).
4b. Commits (老邢, 2026-11-30): EVERY script change gets its own local commit right away (`git -C PalBlog commit` with a message saying WHY);
   don't push mid-session. At session end: copy blog/{notes,RESUME,BLOG_PLAN,retro_ch1_maze}.md + latest save into PalBlog/extras, commit maps/,
   then push the branch and open/update the PR together with RESUME.md.
5. Before context gets big (~250k), stop: update this file + memory, export replay, save, and tell 老邢 to start a fresh session.
   One chapter per session is the target (session 1 grew to ~590k context per call — that's what made it expensive).

## Rules (from 老邢)
- Main story first, side quests when cheap; minimize tokens (compact pal.py output; `-e/-m/-f` only when needed; `shot --small` over JSON dumps).
- Watchable: one `load` allowed at session start, no other manual loads (in-game battle retry OK, max 3 losses per fight); `think` captions often, in English; dialogue via paced `next` (line by line; `continue` skips ALL lines).
- Notes: next to every English line quoted in notes.md, add the scene id and tick (e.g. `s56 t12345`) so the blog agent can find the original in the replay. The blog quotes lines 「」 in Traditional Chinese (老邢's rule), taken from the replay video; the dialog box can be at the TOP of the screen, so read the whole frame.
- When 老邢 says nobody is watching, skip dialogue pacing and move fast (per-session; ask again next session).
- Every scripted loop has a wall-clock timeout. Puzzles/mazes: read `map` grid + a small screenshot, reason back from the goal; never brute-force (see `blog/retro_ch1_maze.md`).
- HD `shot name.png` at key beats for the blog.
- `gh` is 老邢's account: never comment on GitHub as him; answer in chat. Don't work around permission denials. Never share his email.

## Client: `tools/pal.py` (`python3 -I $S/pal.py [-e] [-m] [-f] "cmd" ...`)
- Auto-battle via `choose()`: Ling'er 327 炎咒 / 297 观音咒; Li 345 御剑术 / 296 气疗术; item-heal fallback; 90 s timeout; post-fight field heal.
  Party is now Li + 林月如 (role id unknown in choose() → she just attacks/uses items; consider adding her skills when learned).
- `@sweep [skip ids]` talks to unvisited interactables (state in visited.json, pauses on choice/shop/battle). `@reach <id>` random pad walk, 60 s timeout.
- `track.py` (auto, used by pal.py and nav.py; data in blog/tools/maps/, durable): records every exit taken into `graph.json`,
  prints `★ NEW ENEMY` (first fight with a name: likely a boss or story fight, e.g. Fox Spirit) and `★ NEW ITEM` (bag diff after each fight
  and on every `bag`/`items`). nav.py repeats all of them as `ALERT:` lines at the end, so `| tail` still shows them. READ THEM.
  Also fixed: fight() loot filter was Chinese-only, so English-mode drops were swallowed (that's how the Stone Key went unnoticed).
- `graph.py` (no args: all scenes, exits never taken show `UNEXPLORED`; `graph.py path A B`; `graph.py note <scene> <text>`).
- `render.py mm_<scene>.json [px]`: coarse render of a stitched minimap. Minimap '.' can be void/bamboo on buggy maps: confirm with `shot --small`.
- `ride.py <pad|dir>...` rides pads one at a time. Every command is logged to `play_log.jsonl` next to pal.py (session 1 log kept at `blog/play_log_session1.jsonl`).

## Session 42 state (2026-12-05, Sat evening, weekend pacing) -- LING'ER L18 = FULL MP AGAIN; CAVE 2 IS A TUNNEL LOOP; PUSHING INTO GHOSTSHADOW CAVE 1
- Game RUNNING on 9999 (GUI, muted), explore, **s71 Ghostshadow Mt. - Cave 1 (864,832)** (a ridge dead end west of the cave's middle). Not paused.
  Saves: `agent_play_ch3_s42e.json` (here, latest); s42d (s68 by tree 1436), s42c (Cave 2 by exit 1474), s42b (s68 by tree 1436, before Cave 2), s42a (= s41b spot).
  Launch with `--save ~/Projects/test/blog/agent_play_ch3_s42e.json`. Replays ch3_s42a/b.repal. Shots shots/s42_*.png.
- Gear (已验证 by equip + status): Ling'er now wields Maiden's Twin Swords (ATK 96->82, strikes twice, DEF+5; damage gain is a GUESS, check hit numbers).
  Chainmail is worse than Li's Arhat Robe (+3 DEF, -10 AGI/MAG/LUK); Long Whip (ATK+20 AGI+20) beats the Yue Maiden Sword for Yueru. Nothing else in the bag is an upgrade. items.md updated.
- Tools: scan-time fights (fight(auto=True) from dfs/nav/go/path) are plain attacks now (Li 296 on a low hero; Ling'er only Five-Qi on 2+ low or Purify; PAL_SCANFULL=1 = old).
  goalwalk.py AVOID="x,y;..." keeps it off exit cells (1 cell). goalwalk still walks into exits whose trigger is a neighbour cell: list the exit cell AND the cell you arrive on.
  `goto` was refused by the permission classifier even for a 2-step exit entry: enter exits with single steps.
- Map (已验证 by walking): Earth Spirit Pearl (use 267) in s70 -> s68 ledge (1696,1728). Ledge -> path west along its foot to (1344,1536) -> north to the fork (1488,1256) (dfs seen file is scratch only).
  1436 (1664,1216) -> **s72 Guiyin Mountain - Cave 2** (1568,1712): ridges, monsters 1475-1479 (Honeybees, soldier packs, 3 Spearmen = ~200 HP on Ling'er), chest **1480 (912,1320) on an upper ridge, not reached**.
  Cave 2 exit **1474 (384,1328)** -> s68 (992,672): a NEW small raised pocket NW of the trail, tree door 1437 (944,648) back into Cave 2, and new exit **1441 tree hole (848,872) on the ground BELOW the pocket** (not reachable from the pocket; dead end at (1024,832)).
  1441 probably joins the lower trail near 1440 (1376,900): a boxed goalwalk west from the fork walked into 1434 instead (s71).
  s71 Ghostshadow Cave 1: entry (1120,1056) exit 1464 (1168,1080); ridges NW; soldier packs + Green Viper/Chrysalis respawn and chase (5 fights in a row); chest **1472 (1184,656)** not reachable from (1296,728);
  west of x=900 at (880,824) is a dead end (screen shows a lower ridge SW, steps blocked). Unexplored: the north/upper ridges.
- Fights s42: 11 won, none lost. Ling'er reached L18 (full refill).
- Supplies: Li L19 328/396 (83%) 106/282 MP (38%), Ling'er L18 267/410 (65%) **342/382 MP (90%)**, Yueru L19 363/440 (83%) 212/248 MP (85%). HP ~78%, healer MP fine.
  Bag unchanged: Spirit-Restoring Pill x2, Royal Jelly x1 (KEEP for right before a boss), Guanyin Talisman x1, Meng Po's Soup x6, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Cleansing Talisman x3, Realgar x5,
  Nine-Node Calamus x3, Star-Draining Claw x2, Plum Blossom Dart x2, Silver Needle x4, Puppet Bug x2, Beehive x1. $19464. Restock: none known (field heals: Ling'er 300 = 300 HP all for 40 MP; Yueru 298).
- Next: (a) s71: explore the north/upper ridges for its other exits (ids 1465-1471: 1465/1467/1471 unseen = exits or monsters); (b) or reach 1441 from the lower trail (west of 1440); (c) Cave 3 via 1440 (s74) also unexplored past the entrance.
- Standing instructions (main agent, s42, carry on): 老邢 chose PUSH FORWARD into the Guiyin caves (main story), don't hunt for the way back to s55 for now. Follow whichever cave leads on in the story.
  Keep the 2 Spirit-Restoring Pills + the Royal Jelly for right before a boss. Before a suspected boss (Baiyue elder / Mengci area): top up with them, SAVE, fight by hand. Max 3 losses.
  Retreat rule: if the party gets into real trouble (healers dry and HP falling), stop pushing, save in a safe spot, and report; fallback = scan Cave 1 (s70) west/south for exit 1456 back to s55 and look for a shop in Black Water town.
  Scan fights: plain attacks only (pal.py does this now); Ling'er's MP only for Five-Qi or curing poison. Weekends GUI + watchable pacing (think captions, tk.py for dialogue), weekdays headless + fast; mute GUI (mute.sh).
  NO goto for travel (single steps / route.py / dfs.py TRYALL=1 BOX=... / goalwalk.py with BOX+AVOID / seenwalk.py). One load at session start only. No walkthrough lookups. Never load the release's shipped saves.
  save/replay-export relative names. Wrap up with scrub.py; PR against main.

## Session 41 state (2026-12-05, Sat, weekend pacing) -- NO RESTOCK FOUND; s68 IS A HUB OF CAVES; CAVE 1 ENTRANCE STILL CUT OFF
- NEW RELEASE v0.6.10 (installed at ~/Projects/test/repal-linux-x86_64; old build in repal-linux-x86_64-v0.6.9). Fixes the s68 off-map walk (RePal#57) and the pause/resume hangs (#53/#54).
  Collision changed: s68 cliff edges now block correctly (verified s41: `se`/`ne` at the ledge edge (1792,1776) read 0 and are blocked).
  **NEVER load the ready-made saves shipped in the release folder (saves/ch3, ch4 ...): they skip play.**
  S40's end position (off-map in s68) is ABANDONED (老邢: can't get back on the new build). S41 started from s39e (the session's one load, done by the main agent); S40's 3 fights are lost.
- Game RUNNING on 9999 (GUI, muted), explore, **s70 Guiyin Mountain - Cave 1 (1200,408)** (north pocket). Not paused.
  Saves: `agent_play_ch3_s41b.json` (here, latest), s41a (= s39e position, Cave 1 (1296,888), before the pearl). Launch with `--save ~/Projects/test/blog/agent_play_ch3_s41b.json`.
  Replays ch3_s41a/b.repal. Shots shots/s41_*.png (outer1-16 = the s68 trail, c3* = Ghostshadow Cave 3, gc1 = Ghostshadow Cave 1 ambush, c1* = Guiyin Cave 1).
- s68 Guiyin Mountain - Outer Path (已验证, walked with single steps + boxed goalwalk): ledge by the cave tree (1696,1728) -> sw/nw down a stone path -> north through tall grass -> fork (1520,1224).
  Exits: 1433 cave tree -> s70 Cave 1 (1536,992); 1434 (1360,1144) -> s71 Ghostshadow Mt. - Cave 1 (1120,1056) (soldier ambush at the door);
  1440 (hollow tree, ~(1376,900)) -> s74 Ghostshadow Mt. - Cave 3 (608,1584) (chest-like boxes there are scenery: walk-through, search = nothing);
  1436 (1664,1216) hollow tree, NOT entered (another cave, guess). East edge of the trail = map edge. No village, no NPCs, no shop: the Outer Path is a hub of caves.
- s70 Cave 1: the s55 side exit is **1456 (1680,744)**, still UNEXPLORED (graph: 1455 (1584,1032) is the one to s68; S40's "1455/1456" lumped them). Getting to 1456 failed:
  goalwalk boxed x900-1820 y600-1010 exhausted; dfs TRYALL sweep 1 (BOX 500,350,1900,1100) covered 229 cells, nearest to 1456 = (1488,856) (ravine below a ledge);
  sweep 2 (BOX 900,60,1950,820) = a closed pocket x896-1296 y328-544 that opens only WEST (x<900). The entrance ledge must connect from the far west (x<500) or the south (y>1100): next sweep there (sweep 1's BOX CLIP list: (496,600..664) sw/nw open).
  Soldiers respawn when you re-enter the scene (Bandit/Blademan/Arhat ~10 HP lost total; Miao Brawler x2+Burly ~80 HP each). Wasp 1457 = Honeybee x3 (trivial).
- Fights s41: 7 won, none lost. Yueru reached L19 (full refill). dfs auto-fights cost Ling'er 40 MP (frugal mode still cast something): next time sweep with PAL_FIGHT unset? (dfs passes auto=True).
- Supplies: Li L19 296/396 (75%) 106/282 MP (38%), Ling'er L17 351/398 (88%) **29/372 MP (8%)**, Yueru L19 439/440 (100%) 248/248 MP (100%). HP ~88%, Ling'er's MP far under 40%.
  Bag: Spirit-Restoring Pill x2, Royal Jelly x1, Guanyin Talisman x1, Marching Pill x0, Meng Po's Soup x6, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Beehive x1, Cleansing Talisman x3, Realgar x5,
  Nine-Node Calamus x3, Garlic x1, Sea Salt x1, Star-Draining Claw x2, Plum Blossom Dart x2, Silver Needle x4, Puppet Bug x2, Putrid Flesh x20, Soul-Forgetting Flower x2. Unequipped gear in the bag
  (Maiden's Twin Swords, Azure Silk Ribbon, Chainmail, Iron Bracers ...): check with `status` whether any is an upgrade (not done). $18038.
  Restock: NONE reachable so far. Leads (unchanged): s61 Black Water exits 1203 (912,664) / 1204 (528,520), s49 White River exits 805 (624,1304) / 806 (1072,1256): all behind Cave 1 exit 1456 -> s55.
- Standing instructions (main agent, s41, carry on): supplies first. Find a rest/shop by LOOKING (screenshots); don't push deep below the 40% line; small packs: plain attacks; before a suspected boss: top up, SAVE, fight by hand.
  If no rest or shop is reachable, stop and report NEED_LAOXING. Weekends GUI + watchable pacing (tk.py, think captions), weekdays headless + fast; mute GUI (mute.sh). NO goto for travel (only to enter a target <=3 steps away);
  single steps / route.py / dfs.py TRYALL=1 BOX=... / goalwalk.py with BOX (goalwalk walks into exits: keep exits out of the box). One load at session start only; max 3 losses then stop. No walkthrough lookups.
  Never load the release's shipped saves. save/replay-export relative names. Wrap up with scrub.py; PR against main.
