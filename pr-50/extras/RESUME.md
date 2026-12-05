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

## Session 35 state (2026-12-05, Sat morning, weekend pacing)
- Game RUNNING on 9999 (GUI, muted), explore, **s59 Blood Pool (816,1832)** on chest 1084's block (SW). Not paused.
  Save: `agent_play_ch3_s35c.json` (here, latest, party full HP; s35b = before one more fight; the s35a save FAILED: `save` now needs a RELATIVE name, it lands in ~/.local/share/RePal/agent_out/, copy it here).
  Launch it with `--save ~/Projects/test/blog/agent_play_ch3_s35c.json`. Replays ch3_s35a/b/c.repal. Shots shots/s35_*.png.
- FOUND (已验证 by single steps, no goto): plate 1011's block (848,1720) walks `se` x12 down a path (walk read 9, old sweeps just never went there) -> (1040,1816),
  then `sw` x7 -> plate 1014 (928,1872), pressed. Pillar 1012 rose (shot s35_row1012: 1006/1009/1012 all tall; rule "plate raises a few ids below" held a 5th time).
  Walked over the pillar tops from the south strip (688,1880) `ne` x7 -> (800,1824), `se` -> (816,1832) = chest 1084 block. Chest 1084: Guanyin Talisman #61 (HP+150).
- Pillar tops (已验证 on 1006/1009/1012): the walk cell of a TALL pillar is its event (x, y-32), e.g. 1006 (688,1912) -> walked at (688,1880). So lone pillar 994 (1296,1544)
  is just the ridge-edge cell (1296,1512), not a bridge (all steps round it fail, dfs35d).
- Closed (已验证 TRYALL dfs): the plate-1014 block + path (x880-1088, y1720-1888) has no other exit; east of x1730 at y1400-1520 is open blood; SE block next to the flat stones
  986-991 (dfs35a) does not step onto them. Chest 1081 sits on an ISLAND block whose wooden stairs only reach the flat stones (shot s35_chestblock).
  Plate 993's block + a "lower block" (x~1000-1280, y~1580-1690, shots s35_ridgew/s35_1005e/s35_1011e) are cliff-walled on the N, W and SW sides; the 993 block's wooden ramp
  climbs NW to it. No way in found yet. Only unpressed plate left: 993. Red tiles (Object·Mechanism) float in blood beside paths: 1114 (beside the east column), 1115 (stair foot),
  1116/1119 (channel N of chest 1084); unchanged after 1014.
- Next ideas: (1) did 1014 change anything else? (re-look at the flat stones 986-991 and red tiles); (2) TRYALL sweeps of areas only swept WITHOUT TRYALL in s31-s33
  (whole west region, south strip): a stair link may hide there like today's path; (3) where the lower block meets the ridge junction (1104,1544) / 1005 block.
- Tools: `save`/`replay-export` take relative names only. bfs over all dfs seen files: scratchpad bfs59.py (`python3 bfs59.py x0 y0 x1 y1` -> route.py args); cells keep (x/16+y/8) parity.
  dfs seen files s35: scratchpad dfs35a..f. route.py honours PAL_FRUGAL=1 (pass it: Li's MP drained in trash fights before I set it).
- Supplies: Li 362/362 (100%) 23/266 MP (9%!), Ling'er 382/382 (100%) 154/362 MP (43%), Yueru 409/409 (100%) 78/225 MP (35%). Field heals: Ling'er `magic 300 0 1`
  (Five-Qi Harmony, whole party, 40 MP, 已验证 s35), 297; Yueru `magic 299 <t> 2`; consider 1-2 Spirit-Restoring Pills on Li before the boss.
  Bag: Guanyin Talisman x1 (new, HP+150), Spirit-Restoring Pill x5, Marching Pill x12, Meng Po's Soup x6, Soul-Ransom Lantern x1, Soul-Reviving Incense x1, Cleansing Talisman x3,
  Realgar x5, Nine-Node Calamus x3, Wind Spirit Talisman x2, Bone-Piercing Nail x1 (boss), Star-Draining Claw x2, Plum Blossom Dart x2, Silver Needle x4. $11509. No restock reachable.
- Standing instructions (main agent): weekends GUI + watchable pacing (tk.py), weekdays fast; NO goto for travel (it teleports; only to enter a target <=3 steps away);
  single steps / route.py / dfs.py TRYALL=1 BOX=...; a time-limited BOXed DFS once per new area before calling a dead end; supplies first; Bone-Piercing Nail saved for the
  Crimson Demon King. Before the boss: everyone full, save, plan by hand (bt.py); if he appears while we're weak, stop and report.
  CHAPTER_END if the Demon King falls or we leave the Blood Pool. PR against main, scrub.py first. Don't touch the PalBlog-blog worktree or _posts.

