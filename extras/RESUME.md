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
   ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s32b.json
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

## Session 32 state (2026-12-05, Sat morning, weekend pacing)
- Game RUNNING on 9999 (GUI, muted), explore, **s59 Blood Pool (896,1184)** (west, just N of the lower block with plate 1024). Not paused.
  Saves: `agent_play_ch3_s32b.json` (here, latest), s32a (SW, (432,1512)). Replays ch3_s32a..c.repal. Shots shots/s32_*.png.
- FAIR-PLAY CHECK (已验证 by single steps): the island's W wooden steps work with plain steps: from the ledge (1488,1720) `se 6` -> (1584,1768), `nw 6` back.
  walkable_dist reads 0 on stair/bridge cells, that's why s31 thought steps were blocked. The east loop stairs and pillar row 1033/1035/1036 are also step-walkable
  (s31's `goto 1536 1328` not needed): plateau (1504,1584) `ne 7`, `ne 3`, `nw 7` -> (1552,1448); `se 3, ne 2, se 1, ne 1`, `nw 4` -> (1568,1408); `ne 2`, `nw 7` -> upper ridge (1488,1336).
  The lower block with plate 1024 also connects by steps (dfs walked from it into the west region).
- PILLAR RULE (已验证 by sight + walking): a row of ALL-TALL pillars is a walkable bridge: 6 tall pillars 997..1003 (800..880,1520..1560) cross from the west region
  to a south block with plate 1005 (pressed s32; no visible change). Flat (low) stones / sunk ones break a row.
- West rows: upper 1015(flat) 1020 1025(tall) 1030(sunk, not drawn) -> zombie ledge (engine: "different region"); lower 1016(flat) 1021 1026(tall) -> block with plate 1032
  (shares the cell with 1026). Id groups of 5 (pillars 1015+5k..1018+5k, plate 1019+5k) fit 1019/1024/1029 (猜测): plate 1019 (1344,1280) should raise 1015/1016
  and finish both rows. 1019 sits on a high block NW of the east ridge (seen from (1488,1336), shot s32_e7); NO ROUTE FOUND YET.
- Other open plates: 1011 (848,1656) on a block S of plate 1005 (zombie 1060 there; pillars 1006-1010 unseen = probably its bridge), 1040 (1552,1256, behind red tile 1115),
  1032 (end of the lower row), 993?. Red tiles 1109-1113 in the west (496,1080)/(432,1176)/(528,1256)/(448,1280)/(640,1312), 1114/1115/1120-1125 east: trigger unknown.
  Pillars 986-991 by chest 1081 still low. Zombies 1057/1060/1065/1068 wander (fights).
- Chests: 1083 (592,1320) Bone-Piercing Nail #155 (throw 250 dmg, keep for the boss); 1082 (304,1608) Cleansing Talisman. 1081 (1424,1640) still closed (on a block).
- Li L17 (exp from s32 fights; MP max 266).
- Supplies: Li 307/362 (85%) 236/266 MP (89%), Ling'er 279/372 (75%) 157/353 MP (44%), Yueru 393/393 (100%) 16/217 MP (7%).
  Bag: Spirit-Restoring Pill x5, Marching Pill x12, Meng Po's Soup x6, Soul-Reviving Incense x1, Cleansing Talisman x3, Realgar x5, Nine-Node Calamus x3, Wind Spirit Talisman x10,
  Bone-Piercing Nail x1, Star-Draining Claw x2, Plum Blossom Dart x2, Silver Needle x4. $9130. No restock reachable (A-Bao s52, no way out found).
  Note: pal.py auto-fights when PAL_NOFIGHT isn't exported; route/seenwalk fights cost Ling'er ~150 MP this session. Keep PAL_FRUGAL=1 and use talismans.
- Tools: new `tools/seenwalk.py X Y seen.json...` walks over dfs-seen cells and replans on blocks. dfs seen files: scratchpad dfs31/, dfs32a/ (ridge+west), dfs32b/c/ (lower block, south).
  `save` takes a RELATIVE name over TCP (lands in ~/.local/share/RePal/agent_out/).
- Standing instructions (main agent): weekends GUI + watchable pacing (tk.py), weekdays fast; legit movement only (single steps; engine `goto x y` can cross void; verify any
  goto-made route by steps and say so); a time-limited DFS once per new area before calling a dead end; supplies first; use a couple of pills on Li/Yueru only if needed;
  before the Crimson Demon King: everyone full, save, plan by hand (bt.py), throwables (Bone-Piercing Nail 250, Star-Draining Claw 180, Plum Blossom Dart 90, Wind Spirit Talisman);
  if he shows up and we're weak, stop and report. CHAPTER_END if the Demon King falls or we leave the Blood Pool. PR against main, scrub.py first. Don't touch the PalBlog-blog worktree or _posts.

## Session 31 state (2026-12-05, Sat early morning, weekend pacing)
- Game RUNNING on 9999 (GUI, muted), explore, **s59 Blood Pool (1024,1136)**, NW part of the pool, on the ledge with plate 1029. Not paused.
  Saves: `agent_play_ch3_s31c.json` (here, latest), s31b (same area, right after the DFS sweep), s31a (east, (1344,1520)). Replays ch3_s31a/b.repal.
- NO EXIT FOUND YET (verified only for the areas walked; the pool is big: event ids 986..1125, many never seen). Don't fight the Crimson Demon King before it shows up anyway.
- Blood Pool layout (verified by walking / engine goto):
  * Start island (1760,1792) -> stairs at its W end (engine `goto 1552 1760`, single steps from (1584,1768) were blocked) -> ledge (1488,1720) -> `ne 9` -> bridge `nw 8` -> plateau.
  * East: plate 996 (1296,1432) pressed; pillar row 1033/1035/1036 walkable, 1037/1038 not; red tile 1115 (1584,1320) blocks the foot of stairs going NE (talk/search on it = nothing).
    Stairs SE from (1632,1408) loop back to the bridge plateau. Stone row 986-991 (987 missing) + chest 1081 (1424,1640) on a block: not connected from the ledge.
  * West/North (found by dfs.py: 262 cells, x192..1344, y1024..1584, done=True): from (1344,1520) a long way W and N. Plates 1029 (992,1136) and 1024 (976,1224) pressed.
    Two pillar rows lead E to other ledges: upper 1015/1020/1025/1030 (toward zombie NPC 1065 + blue flame 1064), lower 1016/1021 (toward a ledge with an UNPRESSED plate).
    Each row now shows 1 low stone + 2 tall pillars (shots s31_r1/r2, s31_pillars2_hd); after plates the count of tall ones went up, so plates RAISE pillars (猜测: tall = bridge at ledge height).
    Re-stepping a pressed plate changed nothing visible (one-shot, like the tomb; 猜测).
  * Red "interlocking" tiles 1114/1115/1120-1125: same region per engine ("could not reach", not "different region") but blocked; trigger unknown.
  * Plates not reached: 993 (W of the first ledge, ~(1376,1720)?), 1019 (1344,1280), 1040 (1552,1256, behind red tile 1115), the one on the lower-row ledge. Lead: id blocks of 5 (1015..1034) look like row/plate groups.
- Random encounters here: White Impermanence x2 + Ghost Lantern. Won in ONE round twice: Li Wind Spirit Talisman (item 67), Ling'er Samadhi Fire 328 (16 MP), Yueru item 67.
- Supplies: Li 327/346 (95%) 0/255 MP, Ling'er 372/372 (100%) 311/353 MP (88%, L15 level-up refilled her), Yueru 372/393 (95%) 16/217 MP (7%).
  Bag: Spirit-Restoring Pill x5, Marching Pill x12, Meng Po's Soup x6, Soul-Reviving Incense x1, Realgar x5, Nine-Node Calamus x3, Cleansing Talisman x2, Ghost Wither Vine x2,
  Wind Spirit Talisman x10, Star-Draining Claw x2, Plum Blossom Dart x2, Soul-Forgetting Flower x2, Silver Needle x4. $8531. Nearest restock: A-Bao (s52), no way back found.
- Level-up: Ling'er L14 exp 2043 -> L15 exp 9 (exp counts inside the level: verified). HP 360->372, MP 340->353; stats now atk87 def88 dex85 flee38 mag195.
- Lessons: single steps and `walk=` miss diagonal ledges here; dfs.py found the whole west part in 5 min. `goto <plate>` re-steps a plate if its path crosses it.
  Chinese names for items/skills are now in tools/maps/items.md and skills.md (lang hans).
- Standing instructions (main agent): weekends GUI + watchable pacing (tk.py), weekdays fast; supplies first; restock at A-Bao if there is a way out; do NOT start the Crimson Demon King
  underpowered: before any boss everyone full HP/MP, save, plan by hand (bt.py), use the throwables (Star-Draining Claw 180 drain, Plum Blossom Dart 90, Wind Spirit Talisman).
  If there's no way out and supplies are low, stop and report instead of forcing the boss. PR against main, scrub.py first. Don't touch the PalBlog-blog worktree or _posts.
