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
   ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s38d.json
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

## Session 39 state (2026-12-05, Sat, weekend pacing) -- OUT OF THE BLOOD POOL, INTO GUIYIN CAVE 1
- Game RUNNING on 9999 (GUI, muted), explore, **s70 Guiyin Mountain - Cave 1 (1296,888)** (new dungeon). Not paused.
  Saves: `agent_play_ch3_s39e.json` (here, latest), s39d (s55 by the Miao gate, after the gate fight), s39c (White River rice shop), s39b (clinic, after Han's lines), s39a (Blood Pool, before the pearl).
  Launch with `--save ~/Projects/test/blog/agent_play_ch3_s39e.json`. Replays ch3_s39a..d.repal. Shots shots/s39_*.png.
- DONE (已验证): `use 267` (Earth Spirit Pearl, field-usable) took us out of the Blood Pool to the s64 tomb gate (608,240). Walked s64 -> s63 -> s61 -> s54 -> s49 -> s52/s53.
  Healer Han (907, kneeling bound in the clinic (1248,656)): "Mengci's been kidnapped!" by a Moon Cult elder; Ling'er must come alone to Guiyin Mountain (s53 t~4307000).
  Miao gate s55 (exit 934): clansmen let only Ling'er pass, Li refuses -> fight Miao Spearman + Blademan (won; Li burned ~125 MP on Myriad Swords, wasteful). Exit 934 -> s70 Cave 1 (1632,720); its exit 1456 (1680,744) leads back out.
- NO SHOP (已验证): A-Bao (898) is gone from the courtyard (`talk 898` = nothing), the clinic ward and courtyard are empty, Squire Luo only grumbles, s51 townsfolk just thank us. No inn found.
  Bees (s54 wasps 929/930, also wasp 1457 in Cave 1) can drop **Royal Jelly** (131, HP&MP +150): got 1 from a Chrysalis/Honeybee pack. s54 has no random encounters (grind.py 170 s: 0 fights).
- Cave 1 so far: visible soldiers are fights. Miao Spearman+Blademan pair costs ~150 HP with plain attacks (Blademan dies first); Iron-Leg Arhat x2 are weak; honeybees trivial.
  Unexplored: most of Cave 1 (went W/NW to (688,728) and (896,496)). Exit search: the walker heads W/NW.
- Tools: mmpath.py `MM_AVOID="x,y;..."` (s64 tomb door triggers one cell off its event spot; `--go` ping-ponged through it). mmpath `explore` walked OUT through cave exit 1456 once: don't run explore right next to an exit.
  tools/goalwalk.py X Y SCENE (goal-directed single-step walker with backtracking) got through the s55 zigzag trail and Cave 1 where mmpath had no path.
- Supplies: Li L19 298/396 (75%) 112/282 MP (40%), Ling'er L17 290/398 (73%) **69/372 MP (19%)**, Yueru L18 315/426 (74%) **20/235 MP (9%)**.
  Bag: Spirit-Restoring Pill x2, Royal Jelly x1, Guanyin Talisman x1, Marching Pill x0, Meng Po's Soup x6, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Puppet Bug x2, Beehive x1 (thrown, all enemies),
  Earth/Wind Spirit Talismans 1/2, Cleansing Talisman x3, Realgar x5, Nine-Node Calamus x3, Star-Draining Claw x2, Plum Blossom Dart x2, Silver Needle x4. $16971.
  Restock: NONE known (White River shop gone). Field heals: Li 296 (6 MP, +75), Ling'er 297 (10 MP, +150). Earth Spirit Pearl (267) = emergency exit from dungeons (and back out = long walk).
- Next: explore Cave 1 frugally (attacks, no AoE on pairs), look for the Moon Cult elder / Mengci. A boss is likely (the elder): before it, Ling'er gets the 2 pills + Royal Jelly, SAVE, fight by hand.
  If supplies fall under ~40% HP with no drops, consider level-ups (refill) on the weak Arhat/bee fights.
- Standing instructions (main agent, s39): weekends GUI + watchable pacing (tk.py, think captions), weekdays headless + fast; mute GUI (mute.sh); NO goto for travel (only to enter a target <=3 steps away);
  single steps / route.py / mmpath --go / dfs.py TRYALL=1 BOX=... (read BOX CLIP warnings); supplies first, frugal far from restock; save before trying anything risky; before any suspected boss:
  top up, SAVE, fight by hand with real tactics, kill adds first; max 3 losses then stop and report. No walkthrough lookups. save/replay-export relative names. Follow the main story. PR against main; scrub.py first.

## Session 38 state (2026-12-05, Sat, weekend pacing) -- CRIMSON DEMON KING DEFEATED
- Game RUNNING on 9999 (GUI, muted), explore, **s59 Blood Pool (832,128)** right after the boss (NW sector, near vortex 1054 (752,104)). Not paused.
  Saves: `agent_play_ch3_s38d.json` (here, after the win, latest), s38c (beside skull 1053, before talking), s38b (boardwalk end, full HP), s38a. Launch with `--save ~/Projects/test/blog/agent_play_ch3_s38d.json`.
  Replays ch3_s38a/b/d.repal (boss fight + Earth Spirit Pearl lines at the end of s38d). Shots shots/s38_*.png.
- DONE (已验证): chest 1086 (Spirit-Restoring Pill); plate 1047 = bridge 1041-1045 (stood on it); plate 1052 (1344,144) raised 1048-1051 -> bridge to skull 1053 = 2 Puppet Bugs (no boss);
  chest 1087 (672,544) = Earth Spirit Talisman. The Crimson Demon King triggered on the NW lane (832,128); won first try. Got the **Earth Spirit Pearl** (267, "Escapes dungeons").
- Next: CHAPTER_END for the blog. Ling'er: "This pearl is our way out of the cavern." / "The villagers are waiting for our good news." -> try `use 267` (field) to leave the Blood Pool
  (or look for a newly opened exit near vortex 1054/puddle 1055 first: take a shot there). Then back to the village (the Blood Pool was entered for the villagers).
  Unseen ids left: 1042, 1046, 1049 (maybe nothing now).
- Tool: dfs.py now warns `!!! BOX CLIP` (open steps refused by the BOX) + a final WARNING list. It found the plate-ledge and plateau links on its first runs. READ those lines after every sweep.
- Supplies: Li L19 396/396 (100%) 282/282 MP (100%), Ling'er L17 239/398 (60%) **79/372 MP (21%)**, Yueru 359/426 (84%) **20/235 MP (9%)**.
  Bag: Spirit-Restoring Pill x2, Marching Pill x0, Guanyin Talisman x1, Meng Po's Soup x6, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Puppet Bug x2, Earth Spirit Talisman x1,
  Wind Spirit Talisman x2, Cleansing Talisman x3, Realgar x5, Nine-Node Calamus x3, Star-Draining Claw x2, Plum Blossom Dart x2, Silver Needle x4. Bone-Piercing Nail used. $16643.
  Restock: none in the Blood Pool; leave first (pearl), then the nearest town/village shop. Field heals: Li 298 (18 MP) / 299 (40 MP); don't fight more in s59 than needed.
- Standing instructions (main agent): weekends GUI + watchable pacing (tk.py, think captions), weekdays headless + fast; mute GUI (mute.sh); NO goto for travel (only to enter a target <=3 steps away);
  single steps / route.py / seenwalk.py / dfs.py TRYALL=1 BOX=... (read the BOX CLIP warnings); supplies first, frugal far from restock; before any boss: everyone full (pills, Five-Qi), SAVE, fight by hand
  with real tactics, kill adds first; max 3 losses then stop and report. No walkthrough lookups. save/replay-export relative names. PR against main; scrub.py first.

