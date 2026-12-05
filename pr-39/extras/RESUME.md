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

## Session 27 state (2026-12-04, Fri night, nobody watching)
- Game RUNNING on 9999 (GUI, muted), explore, s65 tomb 2F (928,1184) in the zombie room behind door 1309 (chest 1398 opened). Not paused.
  Save `agent_play_ch3_s27d.json` (same spot). Earlier saves s27a (A-Bao shop), s27b (tomb door), s27c (new 2F wing). Replays ch3_s27a..e.repal.
- Supplies: Li 301/333 HP (90%) 58/243 MP, Ling'er 240/345 (70%) 144/327 MP, Yueru 309/382 (81%) 85/207 MP. Bag: Spirit-Restoring Pill x32 (MP+50),
  Marching Pill x10 (HP+100), Hemostatic Herb x6, Nine-Node Calamus x3, Ghost Wither Vine x1 (poison cures), Royal Jelly x1, Meng Po's Soup ~8, Incense x1. $5515.
  Nearest restock: Herb Boy A-Bao (npc 898, s52 Doctor Han's Courtyard): VERIFIED medicine shop (talk -> shop): Realgar 50, Hemostatic 50, Marching 120,
  Spirit-Restoring 200, Incense 550, Calamus 330, Royal Jelly 1200. Field use: `use <id> <hero idx>`; field heal `magic 300 <tgt> <caster>`.
- 2F BREAKTHROUGH: plates are reached through a chain: 1341 (720,1064) -> door 1311 (768,1056); from (832,1024) nw lane to (672,944), ne lane to (944,808);
  `goto 1347` (plate, (800,736)) -> door 1323 (928,784); `goto 1346` (1040,792) -> door 1321 (1088,928); `goto 1340` (960,960) -> door 1309 (896,1120) = zombie room.
  All stepped (one-shot). Pairing rule holds: door 1299+2k <-> plate 1335+k. Chests 1397 (976,680), 1404, 1407 seen, not opened.
- NEXT: exit 1298 (ne20 from door 1309) = new exit, never taken. Plate 1342 / door 1313 not reached yet (maybe no longer needed). Open chests 1397/1404/1407 on the way.
- Tools (s27): PAL_FRUGAL=1 frugal mode in pal.choose (heals/cures only; flee packs ENEMY marks danger=N: Zombie x3, Flying Head x2, Cleaver Hag). ENEMY has Chinese
  aliases (the game had been in Chinese mode: run `lang en` at start). mmpath --go replans in-run, --brave skips the monster-near stop; explore remembers blocks.
  `goto <id>` (engine pathing) answers "unreachable" honestly and was the fastest way to reach visible plates; mmpath's stitched 2F map is unreliable (wrong '.').
- Lessons: on s64 weak packs (Red Slime, Ghost Lantern, Black Fuzzball) are free kills, but flee there failed with a KO'd member and cost a near-wipe: fight weak packs, flee danger packs.
  Meng Po's Soup on a KO'd hero = 50% HP: it is also our emergency heal.
- Standing instructions (main agent): frugal mode (PAL_FRUGAL=1) whenever far from restock and supplies < ~40%; restock at A-Bao. PR against main, main agent merges; scrub.py before committing.

## Session 26 state (2026-12-04, short: quota stop)
- MAIN AGENT (retro 2026-12-04): FIRST add a frugal mode to pal.choose (far from restock: MP only for heals/cures; s26's new AI burned all MP on 5 trash fights). Then White River: re-talk A-Bao (898, s52) for a medicine shop (老邢's lookup; verify). Supplies now: Li 55% HP / 3 MP, Ling'er 71% / 2 MP, Yueru 25% (poisoned) / 2 MP, Meng Po's Soup ~8, no herbs.
- Game RUNNING on 9999, explore, s64 Graveyard & Tomb Exterior (368,248), on the trench maze just outside the tomb door. Not paused.
  Save `agent_play_ch3_s26a.json` (same spot): Li 183/333 MP3, Ling'er 244/345 MP2, Yueru 96/382 MP2 (poisoned again). Soup x10. Replays ch3_s26a/b.repal.
- NO MP left: the new choose() spent everything in 4 exit fights. Flee (ROUTE_FIGHTER=flee.py) on the walk to White River.
- Target: walk s64 -> 1250 (352,1872) -> s63 -> 1230 -> s61 -> 1200 -> s54 -> 924 -> s49 -> 803 -> s52, re-talk Herb Boy A-Bao (npc 898): medicine shop? (lead from 老邢's lookup).
  mmpath's stitched mm_64 is wrong at (368,248): `sw` blocked (marked). Walk by shot: s64 is a trench maze of raised tile paths with terracotta soldiers.
  The s64 arrival (608,240) sits in a ditch: any `sw` from it re-enters the tomb; go nw 6 to (512,192) first.
- Tools (s26): pal.choose rewritten (Purify 306, Five-Qi 300, Samadhi 328 / Thunder 316, Yueru 337 at 3+ enemies, Li cure items, field heal via Ling'er/Yueru,
  ENEMY tactics table (focus/avoid -> flee), Li steal 377, battles.jsonl action log). kb.py regenerates maps/items.md + maps/skills.md (rerun after loot/level-ups).
  Raw socket scripts: the server sends a greeting line first (read it, or replies are off by one).
- Sachets (poison res +20%) now on Li and Yueru (Iron Bracers / Jade Bangle back in the bag).
- Exit route that worked: 2F `goto 1294` -> 1F (448,944); route.py "se 7" "sw 7" "nw 7" "sw 3" "sw 3" "se 8" "sw 3" "se 2" "ne 15" "se 2" -> (608,1040);
  then "se 7" "sw 4" "nw 3" "sw 16" "se 9" "ne 2" "se 20" "sw 9" "se 36" "ne 22" "nw 13" "sw 2" "nw 3" -> (1344,1520), `ne` out.

Older session states (1–18): blog/RESUME_archive.md. Read only when a lead there is needed.
