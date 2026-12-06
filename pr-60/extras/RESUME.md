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
   ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s44_stop.json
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

## Session 44 state (2026-12-05, Sat night) -- STOPPED EARLY: 老邢 TOOK OVER THE GAME. MAIN HALL MAPPED: BOTH DOORS LEAD BACK TO THE COURTYARD
- 老邢 is playing the game himself now (he unmuted it: do NOT run mute.sh on his game, don't send commands to a game he is playing; ask the main agent first).
  Last agent save: `agent_play_ch3_s44_stop.json` (s69 Guiyin Altar - Outer Courtyard (1344,944), explore). Older: s44e (courtyard (1344,848)), s44d (hall SE by chest 1553), s44c, s44b (hall center), s44a.
  Launch with `--save ~/Projects/test/blog/agent_play_ch3_s44_stop.json` (GUI `--obs fair`) if the 9999 game is gone. Replays ch3_s44a-d.repal. Shots shots/s44_*.png, shots/levelup_Zhao_Lin_223324.png.
- s76 Main Hall (已验证 by dfs TRYALL sweeps + cf.py; ~1030 cells, x 208..1808, y 208..1800): no story event, no boss. Two exits, both to s69: 1502 (720,1800) <-> 1448 (1232,712), and a SE lane
  (from (1280,1424) se -> (1600,1584) -> sw/se -> (1152,1808) -> sw) whose exit ~(1072,1856) lands at s69 (1344,848) next to exit 1447. Soldier NPCs 1504-1513 RESPAWN and chase (~25 fights, all won).
  Unexplored hall parts: far north (torch 1519 (1296,168)), NE corner (chest 1559 (1760,624)), west end (chest 1554 (336,1128)). Unseen hall ids 1503 (likely an exit, GUESS), 1514/1515, 1528, 1532-1534, 1539, 1560.
- s69 courtyard: exits 1446 (496,1880), 1447 (1424,808), 1448 (1232,712). NW part still unmapped; unseen ids 1442-1445, 1449-1453. Next: (a) courtyard NW, (b) hall far north / NE / west for id 1503.
- Gear/levels (已验证 by status): Li L20 (learned #311 Celestial Battle Qi), Monk's Precept Blade (ATK 155->172) + Warrior Cloak (DEF 109->119). Ling'er L19, Yueru L20.
- graph.json now has the s43/s44 links (s74->s68, s73->s68, s68->s69, s69<->s76 both doors; positions approx, see each edge's note).
- Supplies: Li L20 365/410 (89%) 128/294 MP (44%), Ling'er L19 391/424 (92%) 231/393 MP (59%), Yueru L20 410/455 (90%) 243/257 MP (95%). (at the stop save)
  Bag: Spirit-Restoring Pill x3, Royal Jelly x2, Wound Salve x1, Guanyin Talisman x1, Meng Po's Soup x6, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Cleansing Talisman x3, Realgar x5, Nine-Node Calamus x3,
  Red Scorpion Powder x1 (Crimson Poison on all enemies), Sleeping Incense x1 (sleep 5 turns, 1 enemy), Sleeve Dagger x1 (-170 HP), Star-Draining Lock (new, unread), darts. $27591. Restock: none known; hall fights level the party up (refills).
- Lessons: scan-time auto-fights (dfs/goalwalk + PAL_FIGHT) spend Li's and Ling'er's MP on heals even with PAL_FRUGAL (Li 64->4, Ling'er 70->20). mmpath explore says "no frontier" in s76 after one corridor: use cf.py/dfs there.
- Standing instructions (main agent, s42-s44, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if out of leads, stop early and list unexplored ids/areas.
  Keep 2 Spirit-Restoring Pills + at least 1 Royal Jelly for the boss (Li may use one jelly only if needed for healing). Before a suspected boss: everyone full (pills, Five-Qi 300), SAVE, fight by hand (bt.py) with real tactics; max 3 losses.
  Read Sleeping Incense / Red Scorpion Powder descriptions before a boss (done: see Bag). Record story dialogue with ticks in notes. Map mazes with cf.py/mmpath/dfs TRYALL, BOX margins 2+ cells beyond the area, trust BOX CLIP warnings.
  Retreat rule: if healers run dry and HP falls, stop pushing, save safely, report (fallback: s70 exit 1456 back to s55, Black Water town).
  Weekends/when told he's watching: GUI + watchable pacing (think captions, tk.py); weekdays headless + fast; mute a GUI game we launch (mute.sh) but never re-mute a game 老邢 unmuted.
  NO goto for travel. One load at session start only. No walkthrough lookups. Never load the release's shipped saves/. Build v0.6.10. save/replay-export relative names. Wrap up with scrub.py; PR against main.

## Session 43 state (2026-12-05, Sat night, weekend pacing) -- WAY FOUND: CAVES JOIN UP, REACHED GUIYIN ALTAR (s69) AND ITS MAIN HALL (s76)
- Game RUNNING on 9999 (GUI, muted), explore, **s76 Guiyin Altar - Main Hall (928,1696)**, just inside (entrance exit 1502 (720,1800) behind). Not paused.
  Saves: `agent_play_ch3_s43g.json` (here, latest = Main Hall); s43f (Main Hall entrance (768,1776)), s43e (s69 courtyard gate, before the heal), s43d (s68 west by tree 1439),
  s43c (s68 by tree hole 1441), s43b (s68 by 1440), s43a (s71 east ridge end by 1465). Launch with `--save ~/Projects/test/blog/agent_play_ch3_s43g.json`.
  Replays ch3_s43a-d.repal. Shots shots/s43_*.png (s43_u = the Guiyintan banners, s43_hall1/2 = Main Hall, s43_r = Ghostshadow Cave 2 lotus pond).
- Route (已验证, walked by single steps / goalwalk, no goto): s71 Cave 1 is done: exits 1464 -> s68 (1408,1168) and 1465 (1744,1128, east ridge tip) -> s68 closed pocket (1440,592), whose tree 1435 just loops back to 1465.
  s68 1440 -> **s74 Ghostshadow Cave 3**: long ridge NE to a corner (944,824), SE arm to chest 1491 (Red Scorpion Powder); its SW exit (~(480,1184)) -> **s68 (896,896) at tree hole 1441** (the lower ground).
  That lower ground runs SW/W to tree **1438 (576,1056) -> s73 Ghostshadow Mt. - Cave 2** (1152,1184; lotus pond, walkway zigzags NW, soldier/bee packs). Its far exit (id not logged, goalwalk) -> **s68 far west (352,816) by tree 1439**.
  From 1439 a grass path NE -> **s69 Guiyin Altar - Outer Courtyard** (544,1840; banners 鬼阴坛; exit 1446 (496,1880) = way back). Courtyard path NE/N; SE branch = cliff dead end (1680,1128);
  N branch -> exit near (1216,720) -> **s76 Main Hall** (768,1776). Main Hall = brick WALL MAZE (walls hide corridors; torches 1522/1529/1530). Not explored yet.
- Chests: s71 1471 (Sleeve Dart) + 1472 (Trance Incense) taken; s74 1491 Red Scorpion Powder. Bag shows Sleeve Dagger #154 (throw, -170 HP) and Sleeping Incense #135 (sleep 5 turns):
  probably the chest items under their bag names (GUESS). Royal Jelly now x2 (wasp/viper drop). s72 chest 1480 still not taken (skip it).
- Fights s43: ~14 won, none lost (chasing soldier/viper packs in s71, ambush at the s73 door). No story event yet; no boss met.
- Supplies: Li L19 396/396 (100%) **64/282 MP (23%)**, Ling'er L18 410/410 (100%) 262/382 MP (69%), Yueru L19 440/440 (100%) 205/248 MP (83%). HP 100%, healer MP fine.
  Bag: Spirit-Restoring Pill x2 (MP+50), Royal Jelly x2 (HP&MP+150), Guanyin Talisman x1, Meng Po's Soup x6, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Cleansing Talisman x3, Realgar x5, Nine-Node Calamus x3,
  Red Scorpion Powder x1, Sleeping Incense x1, Sleeve Dagger x1, Soul-Forgetting Flower x2, darts/needles as before. $21389. Restock: none known (field heals: Ling'er 300 = all HP for 40 MP).
- Next: map the s76 Main Hall wall maze (cf.py/cfmap.py or mmpath.py; per memory: walls hide corridors, check every doorway cell). Expect the story (Baiyue elder / Mengci) and a boss in here.
  Unexplored ids: s73 exit 1482 (1216,1216) = probably its entry side; s69 courtyard NW parts; s70 exit 1456 (old fallback to s55).
- Standing instructions (main agent, s42/s43, carry on): 老邢 chose PUSH FORWARD (main story). Priority = finding the way and story events, not side chests or grinding; if out of leads, stop early and list unexplored ids/areas.
  Keep the 2 Spirit-Restoring Pills + Royal Jelly for right before a boss. Before a suspected boss: top up with them, SAVE, fight by hand, max 3 losses.
  Retreat rule: if healers run dry and HP falls, stop pushing, save in a safe spot, report (fallback: s70 exit 1456 back to s55, look for a shop in Black Water town).
  Scan fights: plain attacks (PAL_FIGHT=1 pal.py look after a goalwalk STOP battle); Ling'er's MP for heals/cures. Weekends/when told he's watching: GUI + watchable pacing (think captions, tk.py for dialogue); weekdays headless + fast; mute GUI (mute.sh).
  NO goto for travel (single steps / route.py / dfs.py TRYALL=1 BOX=... / goalwalk.py with BOX+AVOID). One load at session start only. No walkthrough lookups. Never load the release's shipped saves/. Build v0.6.10.
  save/replay-export relative names. Wrap up with scrub.py; PR against main.

