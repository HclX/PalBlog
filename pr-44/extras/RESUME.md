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
   ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s24c.json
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

## Session 30 state (2026-12-04/05, Fri night, nobody watching)
- Game RUNNING on 9999 (GUI, muted), explore, **s59 Blood Pool (1760,1792)**, on a small island in a red pool. Not paused.
  Saves: `agent_play_ch3_s30c.json` (Blood Pool, latest), s30b (2F (480,320) right before the coffin / Zombie King), s30a (2F door 1317). Replays ch3_s30a..c.repal.
- STORY (verified): 2F plate 1344 -> door 1317 open; west of it plate 1345 (256,384) -> door 1319 (336,392) open; `ne 9` from 1319 -> sunken pit, open coffin,
  "armored skeleton" object 1353 (~(560,240)). Walking up: "Whooo... dares... to wake... this... General...?" -> BOSS Zombie King (enemy 75), won by hand (bt.py) in ~16 rounds.
  Then a cutscene drops the party to "General's Tomb - Lower Passage" -> s59 Blood Pool: Ling'er: "the Blood Pool where the Crimson Demon King lives" (t~2226000). NEXT BOSS is likely the Crimson Demon King.
- How 1344 was reached: engine `goto 1344` from the 2F north band upper V-lane (752,376) walked straight onto it (s29's "not connected" came from another spot). Door 1325 / plate 1348, chests 1397/1407/1405 (1248,256 new) left behind.
- Zombie King (verified): hits ~135 to EVERY hero, sometimes twice per round; Li and Yueru each got KO'd once. What worked: Li 349 + Yueru 340 every round, Ling'er Five-Qi 300 whenever two are under ~60%,
  Royal Jelly on Ling'er when she ran dry, Meng Po's Soup to revive (50% HP). No level-up from it ($7110 -> $8363).
- Supplies: Li 187/346 (54%) 0/255 MP, Ling'er 267/360 (74%) 20/340 MP (6%), Yueru 327/393 (83%) 16/217 MP (7%). MP IS EMPTY. Bag: Spirit-Restoring Pill x5, Marching Pill x12,
  Hemostatic Herb x8, Meng Po's Soup x6, Soul-Reviving Incense x1, Nine-Node Calamus x3, Cleansing Talisman x2; battle throws unused so far: Wind Spirit Talisman x12 (all enemies),
  Star-Draining Claw x2 (drain 180), Plum Blossom Dart x2 (90). $8363. Restock = Herb Boy A-Bao (s52), but we're in the Blood Pool now; unknown if the way back is open.
  FIRST: find out whether the Blood Pool lets you leave (look for an exit); if yes, go restock (pills, ~$8k) before the Crimson Demon King. If not, drink pills, and plan the boss by hand.
- Blood Pool: "dark red interlocking" objects 1120-1125 float around the island (pads/stepping stones? ride.py). Shots s30_f.png (small), s30_bloodpool_hd.png.
- Levels (老邢's question, data): end of s30: Li L16 exp 2231, Ling'er L14 exp 2043, Yueru L16 exp 1375 (she was L15 exp 2322 earlier, so she DID level; exp looks like it counts inside
  the level, not total: guess). Keep logging level, exp before/after and stats on every level-up.
- Tools: pal.py field heals now use Li's Qi Heal 296 first while he has >=60 MP (saves Ling'er). mmpath `--go` does NOT stop on a scene change (it walked through 1291 into 1F and kept going).
  The scratchpad is shared between sessions: dfs.py seen_<scene>.json from older runs make it stop at once; run dfs in a fresh subfolder.
- Standing instructions (main agent): weekday nights nobody watches -> play fast; supplies first; restock at A-Bao if pills drop to ~4 or a boss is expected; frugal mode (PAL_FRUGAL=1);
  before a boss everyone full, save, plan by hand (bt.py). On every level-up record level, exp before/after, stat changes in notes.md. CHAPTER_END on a story beat. PR against main, scrub.py first.
