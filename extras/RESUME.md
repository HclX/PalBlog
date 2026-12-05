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
   ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s34d.json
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

## Session 37 state (2026-12-05, Sat, weekend pacing)
- Game RUNNING on 9999 (GUI, muted), explore, **s59 Blood Pool (1424,392)** in the NEW north sector. Not paused.
  Saves: `agent_play_ch3_s37c.json` (here, latest), s37b (west boardwalks, (256,864)), s37a (new NW ledge (832,880)). Launch with `--save ~/Projects/test/blog/agent_play_ch3_s37c.json`.
  Replays ch3_s37a/b/c.repal. Shots shots/s37_*.png (s37_lane1100 = the missed lane, s37_west_a = boardwalks, s37_north_a/b = north blocks + pillar row 1041-1045).
- FOUND (已验证 by single steps): from the north tip cell (1184,1008) `sw 3` -> (1136,1032) leads onto a lane NW (`nw` ~19) past red tile 1100/1101 to a big new ledge (832,880).
  Every older sweep had a BOX edge there. From the ledge: SW lane (528,1064) `sw 6`, then (368,1048) `nw 5` -> wooden boardwalks (288,1008) -> a large north region (y 250-1000, x 176-1700),
  mapped with TRYALL dfs (dfs37d/f; all cells merged into tools/maps/seen_59_all.json, 2312 cells; bfs59.py in the scratchpad reads dfs3*/seen_59.json).
- New north sector events: pillars 1041/1043/1044/1045 (row, tall in s37_north_b) at (1536-1584, 472-496); plate 1047 (1472,608) (the dfs walked over it: what it raised is NOT checked);
  pillars 1048/1050/1051 (1376-1408, 256-272) leading toward **object 1053 "white human skull" (1424,216)**; chest 1086 (1680,856) (not opened); red tiles 1089-1099;
  zombies 1072-1074, 1078, 1079; flames 1062, 1070, 1071, 1075-1077. Unseen ids left: 1042, 1046, 1049, 1052, 1054, 1055, 1087, 1088 (pillars/plate of the 1048 row? another chest?).
- Red tiles (lead 1, 已验证 nothing): 1125 at the stair head: `ne` blocked, `search` facing it = nothing. They line the path edges all over the new sector too (1089-1110): likely decoration/markers (猜测).
- Next: (1) is the 1048-1051 row tall? if not, find its plate (1052/1054?) and cross to the skull 1053; the skull may be the Crimson Demon King trigger (猜测): go FULL first.
  (2) open chest 1086. (3) check what plate 1047 raised (shot near 1041-1045).
- Lesson (已验证, 3rd time): dfs BOX edges hid the way on again (north tip sw, x0=360 west lane, y0=720 north). Also dfs.py can't resume: a rerun with the old seen file stops at once
  (frontier is lost). Seed a new run only with cells from BEFORE the area, and give a box well past the area.
- Supplies: Li 318/379 (84%) 106/274 MP (39%), Ling'er 289/382 (76%) **17/362 MP (5%)**, Yueru L18 361/426 (85%) 181/235 MP (77%). Healer MP LOW: field heals from Yueru (`magic 299 <t> 2`) / Li 298.
  Bag: Spirit-Restoring Pill x5 (boss; consider 1-2 on Ling'er before the boss), Guanyin Talisman x1, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Meng Po's Soup x6, Marching Pill x12,
  Cleansing Talisman x3, Realgar x5, Nine-Node Calamus x3, Wind Spirit Talisman x2, Sea Salt x1, Garlic x1, Bone-Piercing Nail x1 (boss), Star-Draining Claw x2, Plum Blossom Dart x2, Silver Needle x4. $13273. No restock reachable.
  Fights are very frequent in the north sector (sweeps met ~10 per 6 min); Yueru reached L18 (level-up refills MP: grinding a little may refill Ling'er when she levels, 猜测).
- Standing instructions (main agent): weekends GUI + watchable pacing (tk.py, think captions), weekdays headless + fast; NO goto for travel (only to enter a target <=3 steps away);
  single steps / route.py / dfs.py TRYALL=1 BOX=...; supplies first; Bone-Piercing Nail + Spirit-Restoring Pills saved for the Crimson Demon King. Before the boss: everyone full,
  save, plan by hand (bt.py); if he appears while weak, stop and report. save/replay-export relative names. CHAPTER_END if the Demon King falls or we leave the Blood Pool.
  PR against main; scrub.py first. 老邢 approved s37 as ONE session on the red-tile leads; s37 found new ground, so the main agent decides with him what next.

## Session 36 state (2026-12-05, Sat early morning, weekend pacing)
- Game RUNNING on 9999 (GUI, muted), explore, **s59 Blood Pool (1600,1776)** at the stair head W of the start island, red tile 1125 at ne2. Not paused.
  Saves: `agent_play_ch3_s36b.json` (here, latest), s36a (on plate 993's block right after it went down). Launch with `--save ~/Projects/test/blog/agent_play_ch3_s36b.json`.
  Replays ch3_s36a/b.repal. Shots shots/s36_*.png (s36_tip = the missed step, s36_993 = new pillar bridge, s36_1125 = red tile at the stair head).
- ALL PLATES DONE (已验证). Plate 993: from the ridge tip (1040,1576) single `se` steps go DOWN onto the "lower ground" (walk read se 1 / sw 2 there all along);
  every older sweep, including my own s36 TRYALL with BOX y<=1580, stopped one row short. Route: ridge junction (1104,1544) `sw 4` -> tip (1040,1576) `se 8` -> (1168,1640),
  then `sw 1, se 9, sw 1` -> (1280,1728) beside 993. The dfs stepped on 993: pillars 986-991 rose (rule "plate raises the ids just below" held a 6th time).
  Pillar bridge (walk cells y-32): (1312,1696) `ne` x6 -> (1408,1648) -> chest island; chest 1081 = Soul-Reviving Incense (`talk 1081` opens chests). The island only links back to the bridge.
- Open: no exit, no Crimson Demon King yet. SIX red tiles 1120-1125 (Object·Mechanism, not interactable, static over 400 ticks, talk/search = nothing) ring the start island:
  1120 (1856,1744), 1121 (1744,1688), 1122 (1824,1872), 1123 (1616,1848), 1124 (1840,1800), 1125 (1616,1768, on the stair head). Other red tiles: 1113-1119 west/south, 1100 north.
  Island sweep dfs36f (TRYALL, x1440-1824 y1664-1832): 84 cells, no exit. Ideas: (1) watch the red tiles after each story beat / time; (2) the north tip (1232,984) + red tile 1100;
  (3) unseen ids 1041-1055, 1070-1080, 1086-1108 (an exit or boss event may hide there); (4) stand next to each red tile and try every direction (they may be stepping pads now).
- Lesson (已验证): a dfs BOX edge hides exits as well as a missing TRYALL. Put the box 2+ rows beyond the area, and read walk= at every tip cell by hand.
- Tools: pal.choose frugal is now the DEFAULT (PAL_FRUGAL=0 = spend freely); frugal still casts 328/337 on a dangerous pack (danger-tagged or 4+) when MP allows.
  bfs over all dfs seen files: scratchpad bfs59.py; seen files dfs31..dfs36f; drawseen.py renders them. `save`/`replay-export` relative names only.
- Li L18 (s36): MP max 274, learned Vital Restoration 299 (40 MP, +500 HP one ally); he also has Spirit Renewal 298 (18 MP, +220). Field heal: `magic 298 <target> 0`.
- Supplies: Li 379/379 (100%) 220/274 MP (80%), Ling'er 382/382 (100%) 154/362 MP (43%), Yueru 379/409 (93%) 78/225 MP (35%). Bag: Spirit-Restoring Pill x5 (boss),
  Guanyin Talisman x1 (+150), Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Meng Po's Soup x6, Marching Pill x12, Cleansing Talisman x3, Realgar x5, Nine-Node Calamus x3,
  Wind Spirit Talisman x2, Bone-Piercing Nail x1 (boss), Star-Draining Claw x2, Plum Blossom Dart x2, Silver Needle x4. $11851. No restock reachable.
- Standing instructions (main agent): weekends GUI + watchable pacing (tk.py, think captions), weekdays headless + fast; NO goto for travel (only to enter a target <=3 steps away);
  single steps / route.py / dfs.py TRYALL=1 BOX=...; supplies first; Bone-Piercing Nail + Spirit-Restoring Pills saved for the Crimson Demon King. Before the boss: everyone full,
  save, plan by hand (bt.py); if he appears while weak, stop and report. save/replay-export relative names. CHAPTER_END if the Demon King falls or we leave the Blood Pool.
  PR against main; scrub.py first.
