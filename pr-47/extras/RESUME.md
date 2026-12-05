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

## Session 34 state (2026-12-05, Sat morning, weekend pacing)
- Game RUNNING on 9999 (GUI, muted), explore, **s59 Blood Pool (1600,1344)** (east ridge, just S of red tile 1115). Not paused.
  Saves: `agent_play_ch3_s34d.json` (here, latest), s34c (after plate 1040), s34b (zombie ledge), s34a (SE, after the fair-play sweep). Replays ch3_s34a/b/c.repal. Shots shots/s34_*.png.
- FAIR-PLAY CHECK DONE (已验证): the plate-1019 strip IS reachable on foot. dfs.py with TRYALL=1 (only `dir 1` steps, no goto) started on the strip at (1280,1264) and walked
  out through the west region round to the SE (1504,1728). BFS over its cells puts the link at west region (752,1240) `se 7` -> (864,1296), `sw 1`, `se 1`, `sw 4` -> strip (800,1344)
  (202 steps, same as s33's goto) - that exact line not re-walked one by one (猜测 for the exact cells).
  Upper row / zombie ledge (已验证 by steps): the plate-1024 block does NOT step onto pillar 1015 (s33's `goto 1015` cut a height edge); the real way is the plate-1029 block:
  from (992,1152) `ne, se x7` -> ledge (1120,1200) (bridge cells read walk 0 but step fine). Today's `goto 1264 1288` ledge->strip was a probe (instant teleport-like walk, unfair; not used for progress).
- Plate 1040 (1552,1256): stepped by the dfs sweep (from the ledge, a path N then E above it). East row 1033/1035-1038 is now 5 tall pillars (shot s34_eastbridge_hd);
  1040 block <-> east ridge walks by steps (`se, sw x6` -> (1472,1328)). Rule "plate raises pillars a few ids below" held again (1040 -> 1037/1038).
- Chest 1085 (1488,1128, NE of the ledge): Soul-Ransom Lantern #96 (revive 30%).
- Dead ends / open leads: north tip (1232,984) over blood, red tile 1100 (1072,968) in the blood to its W. Plate 993 (1296,1736) sits W of the low stone row 986-991 (987 unseen) that starts at
  the SE block (1408,1712): flat stones don't carry (steps blocked); 993's block has a wooden ramp on its NW side, so it's reached from elsewhere (area x1100-1280 y1560-1700 never seen).
  Lone tall pillar 994 (1296,1544) S of plate 996 = start of a sunk row (ids 992/995/998 unseen) heading S toward 993's block (猜测). Red tiles 1114/1115/1120-1125 unchanged.
  Still not found: plate 1014 (would raise 1012 -> chest 1084), any exit, the Crimson Demon King. Unexplored: x>1650 at y1000-1650, the 993 block, south of pillar 994.
- Tools (s34): `steps.py dir...` (one look per step, stops on battles), `trail.py` (goto is instant, so it can't record a path: don't bother), dfs.py `TRYALL=1` (try every dir: stairs)
  and `BOX=x0,y0,x1,y1`, `ORDER=ne,se,nw,sw`. dfs seen files: scratchpad dfs34a (strip+SE), dfs34b, dfs34c (ledge + NE + 1040). Do not start a dfs without BOX: it runs off into old ground.
- Fights: White Impermanence x2 + Ghost Lantern die in one round to Ling'er Samadhi Fire `magic 328` + Yueru Sword-Qi Finger `magic 337` (no talismans needed).
  3x Bloodmaw Worm hit hard (Ling'er took ~200): open with 328 too. Conjoined Fiend (single): plain attacks.
- Supplies: Li 311/362 (86%) 128/266 MP (48%), Ling'er L16 263/382 (69%) 322/362 MP (89%, level-up refill), Yueru 333/409 (81%) 117/225 MP (52%).
  Bag: Spirit-Restoring Pill x5, Marching Pill x12, Meng Po's Soup x6, Soul-Ransom Lantern x1 (new), Soul-Reviving Incense x1, Cleansing Talisman x3, Realgar x5, Nine-Node Calamus x3,
  Wind Spirit Talisman x2, Bone-Piercing Nail x1 (boss), Star-Draining Claw x2, Plum Blossom Dart x2, Silver Needle x4. $10798. No restock reachable.
  Field heals: Li `magic 296 <t> 0` (6 MP ~+75), Yueru `magic 299 <t> 2` (40 MP +500).
- Standing instructions (main agent): weekends GUI + watchable pacing (tk.py), weekdays fast; legit movement only (single steps; engine `goto x y` / `goto <id>` can cross void or
  height edges; verify any goto-made route by steps and say so); a time-limited, BOXed DFS once per new area before calling a dead end; supplies first; pills on Li/Yueru only if needed;
  Bone-Piercing Nail (250 throw) saved for the Crimson Demon King. Before the boss: everyone full, save, plan by hand (bt.py); if he appears while we're weak, stop and report.
  CHAPTER_END if the Demon King falls or we leave the Blood Pool. PR against main, scrub.py first. Don't touch the PalBlog-blog worktree or _posts.

## Session 33 state (2026-12-05, Sat morning, weekend pacing)
- Game RUNNING on 9999 (GUI, muted), explore, **s59 Blood Pool (1120,1200)** = the "zombie ledge" at the EAST end of the upper west pillar row (first time here). Not paused.
  Saves: `agent_play_ch3_s33e.json` (here, latest), s33d (after plate 1032), s33c (on plate 1019), s33b (plate 1011), s33a (south plate 1008). Replays ch3_s33a/b.repal. Shots shots/s33_*.png.
- TOOL CHANGE: pal.py no longer auto-fights. Opt in with `PAL_FIGHT=1`; nav/dfs/go/path pass auto=True, grind sets PAL_FIGHT. Battles otherwise: bt.py / `PAL_FRUGAL=1 fw.py`, then `next` to close the victory screen.
- Plates pressed this session: 1008 (624,1896, far south), 1011 (848,1656), 1019 (1344,1280), 1032 (1040,1288). Effects (已验证 by shots before/after):
  1011 -> pillar 1009 rose (south row 1006/1009/1012 now 2 tall + 1 flat; 1012 still flat, row leads SE to chest 1084 (832,1840) on a block with red tiles 1116/1119).
  1019 -> both west rows full (1015/1016 raised; 1030 now drawn): crossed the lower row to plate 1032, and the upper row (via `goto 1015` + `se` steps) to this ledge.
  1032 -> no visible change checked yet (the east row 1037/1038 not re-checked: do it).
- Rule guess (猜测, fits 1011->1009, 1019->1015/1016, 1024->1020/1021): a plate raises the pillars a few ids BELOW it. Then plate 1040 raises 1037/1038 (east row, blocked), a plate 1014 (unseen) raises 1012.
  Sunk pillars are not listed at all (1030 appeared only after 1019): unseen ids may be sunk pillars.
- New areas: a long SOUTH strip (dfs33a: x272..688 y1528..1912) reached from the west region by a wooden ramp at (560,1480); plate 1008 + pillar row + red tiles 1117/1118 there; 1011's block connects to it at (768,1760).
  The 1019 strip (dfs33b: x768..1392 y1256..1448) runs SW from 1019. FAIR-PLAY CAVEAT: I got onto it with engine `goto 1019` from the east ridge (201 steps) and back with `goto 996`;
  my own steps/dfs did NOT find the link (dead end with all-0 walk at (768,1360), maybe stairs). Not re-walked by steps: open item.
- Next: explore this ledge east (flames 1064/1066/1067; zombie 1065 was here); re-check the east row 1037/1038 and red tile 1115 (after 1032); find plates 1014/1040; find the Crimson Demon King.
- Supplies: Li 362/362 (100%) 146/266 MP (55%), Ling'er 345/372 (93%) 107/353 MP (30%), Yueru 378/409 (92%) 185/225 MP (82%).
  Yueru L17 learned **Vital Restoration (299): 40 MP, +500 HP to one ally** (`magic 299 <target> 2`, field+battle, 已验证). Li Qi Heal: `magic 296 <target> 0` (6 MP, ~+75).
  Bag: Spirit-Restoring Pill x5 (MP+50), Marching Pill x12 (HP+100), Meng Po's Soup x6, Soul-Reviving Incense x1, Cleansing Talisman x3, Realgar x5, Nine-Node Calamus x3,
  Wind Spirit Talisman x2 (was 10: random packs of White Impermanence eat them), Bone-Piercing Nail x1 (250, for the boss), Star-Draining Claw x2, Plum Blossom Dart x2, Silver Needle x4. $10102. No restock reachable.
  Encounter rate is high here (a fight every ~10 steps); frugal fw wins them with little MP.
- Standing instructions (main agent): weekends GUI + watchable pacing (tk.py), weekdays fast; legit movement only (single steps; engine `goto x y` can cross void; verify any
  goto-made route by steps and say so); a time-limited DFS once per new area before calling a dead end; supplies first; use a couple of pills on Li/Yueru only if needed;
  Bone-Piercing Nail (250 throw) saved for the Crimson Demon King. Before the boss: everyone full, save, plan by hand (bt.py); if he appears while we're weak, stop and report.
  CHAPTER_END if the Demon King falls or we leave the Blood Pool. PR against main, scrub.py first. Don't touch the PalBlog-blog worktree or _posts.
