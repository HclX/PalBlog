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

## Session 29 state (2026-12-04, Fri night, nobody watching)
- Game RUNNING on 9999 (GUI, muted), explore, s60 tomb 1F (1712,472), NE chest room behind door 1146 (chest 1199 opened). Not paused.
  Saves: `agent_play_ch3_s29e.json` (same spot, latest), s29a (1F by stairs 1128), s29b (2F N band), s29c (2F east, by chest 1399). Replays ch3_s29a..d.repal.
- Supplies: Li 256/346 (74%) 177/255 MP, Ling'er 322/360 (89%) 96/340 MP (28%), Yueru 392/393 (100%) 210/217. Bag: Spirit-Restoring Pill x8, Marching Pill x11,
  Hemostatic Herb x8, Nine-Node Calamus x3, Ghost Wither Vine x2, Cleansing Talisman x2, Meng Po's Soup x7, Royal Jelly x1. $6880. PAL_FRUGAL=1 all session.
  Ling'er MP is the bottleneck (her heals). Restock: Herb Boy A-Bao (npc 898, s52): pills 200 / Marching 120. With 8 pills left, restock before any boss.
- SOLVED (verified by walking): every 1F<->2F stair pair is now known: 1F 1127..1137 <-> 2F 1288..1298 (same order). New this session:
  1F 1128 (lane `ne 9` from (1264,824)) <-> 2F 1289 (1376,896) NE stairs; 1F 1129 <-> 2F 1290 (east, north room zombies 1387-91); 1F 1130 <-> 2F 1291 (small dead-end pocket);
  1F 1131 <-> 2F 1292 (1200,408); 1F 1132 <-> 2F 1293 (432,824); 1F 1137 <-> 2F 1298 (via 1F door 1148, plate 1155 stepped).
  1F plates 1154/1155 stepped, doors 1146/1148 open (both just shortcuts). Chests opened: 1F 1198 (empty), 1199 (Iron-Soled Boots -> Yueru); 2F 1399 (pill), 1404 (Ghost Wither Vine), 1406 (herb).
- No story beat found yet. LEFT: 2F north doors 1317 (592,440), 1319 (336,392), 1325 (960,240), all closed. Their plates by the pairing rule: 1344 (752,424, seen,
  `goto` = not connected from the 2F north band), 1345 and 1348 (never seen). 2F chest 1397 (976,680) and 1407 also unreached. The story is probably behind these doors.
  Next: find which region reaches plate 1344 (try 2F around the 1293 landing / west band; and the east part of 2F 1291 pocket); look for 1345/1348.
- Tools: dfs.py (step 2, `ORDER=` env, optional `noexit TGT`) explored new areas well, handles fights; it writes seen_<scene>.json in the CWD (run it from the scratchpad).
  It sometimes walks into exits (that is how 1129 and 1130 were found). `goto <id>` walks the engine path even far out of view and stops at the first battle;
  then the target is "not visible" again. Note: from the 1F (1264,824) lane, goto works; 1F plate 1154 is reached by the long loop (512,416) `se 36` `ne 26` `se 2`.
- Standing instructions (main agent): nobody watching on weekdays -> play fast; supplies first (top up from the bag; if the bag can't bring everyone above ~60% with >=10 pills left,
  restock at A-Bao); frugal mode (PAL_FRUGAL=1) when far from restock; fight weak packs, flee danger packs; before a boss top up, plan by hand (bt.py), save.
  CHAPTER_END in the report at a story beat (boss, leaving the tomb). PR against main (main agent merges), scrub.py first.

