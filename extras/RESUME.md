# RePal playthrough: next-session kickoff

You are 德娃, an AI playing 仙剑奇侠传 (RePal remake) for 老邢 and blogging it at HclX/PalBlog.
Read memory first (repal-playthrough, repal-play-rules, repal-blog-direction). This file is the source of truth for state.

## Kickoff checklist (do in order, keep output terse)
1. Tools live IN THE REPO: `blog/tools` is a symlink to `PalBlog/extras/tools` (since 2026-11-30). Run and edit them there directly
   (`T=~/Projects/test/blog/tools; python3 -I $T/pal.py ...`); no scratchpad copies (a stale copy once overwrote graph.json).
   Work on a branch `agent-s<N>` in PalBlog. If a repal on port 9999 is still running, reuse it (check with `pal.py look`).
2. Launch (RePal v0.6.13 in repal-linux-x86_64, since s50; v0.6.12 kept in repal-linux-x86_64-v0.6.12. GUI window so 老邢 can watch; run in background):
   ```
   cd ~/Projects/test/repal-linux-x86_64
   XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s55_stop.json
   ```
   Must be `--obs fair`. Weekdays add `--text` (headless). Never mute.sh/pactl (AI-profile config is silent). Then `python3 -I $S/pal.py "lang en" "think Back in the Hidden Dragon Cave..." look`.
   Never touch other repal processes (e.g. ~/Projects/pal/local_play/...): they belong to other sessions.
3. Play (see "Next steps"). Every ~20–30 min and at every chapter beat: `replay-export ~/Projects/test/blog/<chapter>.repal`
   and `save` to a NEW file name (keep the old save). Replays do NOT reliably auto-archive (HclX/RePal#37).
4. At a chapter end: copy shots (`~/Projects/test/repal_profile/RePal/agent_out/*.png` → `blog/shots/`), append notes to `blog/notes.md`,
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

## Session 55 state (2026-12-12, Sat after midnight, headless, fast, RePal v0.6.13) -- OUT OF THE CAVE; WILDERNESS INN AMBUSH (Gai Luojiao vs Elder Shi); SWORD SAINT DUGU TOOK LING'ER; CAPITAL SUBURBS
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s107 Capital Suburbs - Mountain Road (944,872)** on the city-wall walkway. Not paused. **Party = Yueru (leader) + Li**.
  Saves: `agent_play_ch3_s55_stop.json` (here; copy in PalBlog/extras); s55c (s107 entry), s55b (s110 right after the Elder Shi story fight), s55a (s104 next to exit 2003). Replays ch3_s55a-c.repal (v0.6.13, cumulative: c = whole session).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s55_stop.json`
- s55 route (已验证 by walking, notes s55): s104 exit **2003 (256,416)** (NW corner, from (304,392) sw x3) -> s106 Wilderness Inn - Exterior -> path zigzags SW -> inn door 2046 (864,1040) -> s110 (drugged, story) -> s109 post-battle exterior -> exit **2111 (320,1008)** W -> **s107 Capital Suburbs - Mountain Road** (entry 2066 (1792,1776)).
  Story: Gai Luojiao (White Miao, Dali) ambushed Elder Shi for the princess; Elder Shi's last move [Crimson Blood Venom Flame]; Sword Saint Dugu flew off with Ling'er; Yueru wants to visit her aunt in the Capital.
- NEXT (open problem): reach s107 exit **2067 (992,816)** (likely the way into the Capital). It sits two cells NW of the wall-top junction (1024,832); `nw` is blocked from (1008,840)/(1024,832)/(1040,824) and from the dirt plain north of the parapet ((944,792)/(960,784) `se` blocked). Ideas not tried: the stair top cell (832,912) then nw 2 and a ne line one row north of the walkway; the stair exits 2068 (768,960)/2069 (784,920) themselves (step ON them; earlier walks passed beside them); any gate under the wall (HD shots). goto 2067 was denied by the permission classifier (don't retry).
  CAUTION: s107 has walkable OFF-MAP ground (flat untextured brown, shot s55_cap11) and void: dfs/seenwalk "cells" there prove nothing; compare with HD shots. If no legit way to 2067 after a solid try, report it as a possible RePal bug candidate (NEED_LAOXING), with save s55_stop + shots s55_cap7/9/10/11.
  s104 chests still closed: 2032, 2034-2039 (low priority). Then: Capital, Yueru's aunt, find out where the Sword Saint took Ling'er; hand Cloth Bundle #271 (a Chang'an merchant's luggage) to someone in the Capital.
- Supplies: Li L27 562/562 (100%) 397/397 MP (100%); Yueru L26 581/581 (100%) 326/326 MP (100%). Bag as s54: Hemostatic Herb x1, Roast Pork x9, Meng Po Soup x5, Soul-Reviving Incense x2, Soul-Ransom Lantern x2, Spirit-Restoring Pill x3, Heavenly Jade Dew x1, Sleeve Dagger x2, Plum Blossom Dart x3, Gu items. $65647. Restock: none yet (the inn had no shop menu; Capital next). Field heal: Li Spirit Renewal 298 (18 MP = 220 HP).
- Tools/lessons s55: dfs.py now saves its stack (dfs_state_<scene>.json) and `RESUME=1` continues a timed-out sweep from where the party stands (that is how 2003 was found after s54's runs all timed out). Unseen event ids in a run (2003/2004) predicted the hidden exit again. In a story battle with guest characters the party is the guests (A-Nu/Gai Luojiao); bt.py works the same.
- Standing instructions (main agent, s42-s55, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if after a solid try you're stuck with no leads left, stop early (NEED_LAOXING) and report the list of what you tried.
  Talk to people (walk NEXT to them first: `talk <id>` from afar auto-walks up to 7 steps); follow the story; record ALL story dialogue with ticks (tools/dlgrec.py; run it right after `talk`, in the same call, so the first lines aren't lost). Use story items on people (`use <id> <target>`). Render replay frames to see where story things happen. Read item descriptions (items.md) and use what helps. Restock healing herbs at the first pharmacy/inn shop (only 1 Hemostatic Herb left).
  At a 公堂-style Yes/No, "No" can loop forever. LOOK AT THE SCREEN first (HD shots), then single steps; dfs only 1-cell steps, TRYALL, BOX margins >=2, output to a file (read exits/events + !!! lines). No goto (chests: seenwalk next to it, bump toward it, search). In shell wait loops anchor pgrep with ^python3.
  After entering a scene, move 2-3 cells off the arrival cell before goalwalk/dfs, and BOX out the entrance side; seenwalk.py on merged dfs seen files is the safest way back to a far point.
  Weekdays/Friday night (or weekend when 老邢 hasn't said he's watching): headless + fast; when told he's watching: GUI (AI profile, silent by config) + watchable pacing. Never mute.sh/pactl. think captions + replay exports always.
  Shops: close menus with `ui back`. gh is 老邢's account: never comment on issues/PRs; bug findings go in the report.
  Before a suspected boss: top up, SAVE (new name), fight by hand (bt.py) with real tactics; max 3 losses. One load at session start only (reusing a running game counts as it).
  No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Main checkout PalBlog only (never other worktrees PalBlog-blog*). Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.

## Session 54 state (2026-12-11/12, Fri night, headless, fast, RePal v0.6.13) -- TOAD VALLEY: DEAD ANTIQUE DEALER; CAVE WOMAN = TOAD DEMON MOTHER, BEATEN (1st try); INTO THE BACK CAVE PASSAGE
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s104 Toad Mountain - Back Cave Passage (912,1544)**. Not paused. **Party = Li + Yueru**.
  Saves: `agent_play_ch3_s54_stop.json` (here; copy in PalBlog/extras); s54d (s103 right after the boss), s54c (s101 before the cave), s54b (s101 before the corpse), s54a (start). Replays ch3_s54a-d.repal (v0.6.13, cumulative: d = whole session).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s54_stop.json`
- s54 route (已验证 by walking, notes s54): s101 entry 1918 (SE) -> canyon NW -> west lowland; corpse of the antique dealer at (928,1552) (Cloth Bundle #271 found on him); cave mouth **1919** (928,864) -> **s103 Toad Valley - Cave**; the young woman says she tore down the plank road NORTH of the valley; going out and back in starts the boss (Toad Demon Mother + Golden Toad), won by hand.
  Behind the dead toad in s103: tunnels **1982** (800,768) and **1981** (688,824), both -> **s104 Back Cave Passage** (two ledge systems; 1982 side = (1504,1696) area, 1981 side = (1344,1760), the big part). s104 has no exit found yet besides the two entries 2002/2001.
- NEXT: s104 way on is probably SOUTH-WEST: the last dfs (BOX y<=1640) hit `!!! BOX CLIP` at (272..368,1640) going se/sw (scorpions 2006/2008 there). Walk there (seenwalk.py over tools/maps/seen_104_s54.json) and sweep y>1640 with a box that keeps exits 2001 (1408,1792)/2002 (1552,1720) out. s104 chests not opened: 2032 (816,1640), 2034 (1328,680), 2035 (320,720), 2036 (592,568), 2038 (832,992), 2039 (880,792).
  Story leads: the woman (Toad Demon Mother's human form) vanished after the fight; the Cloth Bundle belongs to "a wealthy merchant from Chang'an" (the dealer) -> maybe hand it in later. Then on toward the Capital/Ling'er. s102 yellow-cap youth 1961 / archer 1962 / exits 1955/1956 still unvisited.
- Supplies: Li L26 485/544 (89%) 386/386 MP (100%); Yueru L25 478/562 (85%) 316/317 MP (100%). Bag: Hemostatic Herb x1, Roast Pork x9, Meng Po Soup x5, Soul-Reviving Incense x2, Soul-Ransom Lantern x2, Spirit-Restoring Pill x3, Heavenly Jade Dew x1, Puppet Bug x5, Illusion Gu, Stealth Gu x2, Sleeve Dagger x2, Plum Blossom Dart x3 (Star-Draining Claws and Frost Silkworm Gu used up), cures as before. $63249.
  Restock: none since Yangzhou; no pharmacy seen. Field heals are cheap (Li Spirit Renewal 298 18 MP = 220 HP). Trash in the cave = Fire Toads (easy, ~50-150 HP per fight).
- Tools/lessons s54: seen files per scene are in tools/maps/seen_{101,103,104}_s54.json (union of all dfs runs). `pgrep -f "dfs.py ..."` inside a bash wait loop matches the wait loop itself: wait on `pgrep -f "^python3 -I .../dfs.py"`. Search chests with a `seenwalk -> blocked step toward chest -> search` loop (no goto).
- Standing instructions (main agent, s42-s54, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if after a solid try you're stuck with no leads left, stop early (NEED_LAOXING) and report the list of what you tried.
  Talk to people (walk NEXT to them first: `talk <id>` from afar auto-walks up to 7 steps); follow the story; record ALL story dialogue with ticks (tools/dlgrec.py). Use story items on people (`use <id> <target>`). Render replay frames to see where story things happen. Read item descriptions (items.md) and use what helps. Restock healing herbs at the first pharmacy/inn shop (only 1 Hemostatic Herb left).
  At a 公堂-style Yes/No, "No" can loop forever. LOOK AT THE SCREEN first (HD shots), then single steps; dfs only 1-cell steps, TRYALL, BOX margins >=2, output to a file (read exits/events + !!! lines). No goto.
  After entering a scene, move 2-3 cells off the arrival cell before goalwalk/dfs, and BOX out the entrance side; seenwalk.py on merged dfs seen files is the safest way back to a far point.
  Weekdays/Friday night (or weekend when 老邢 hasn't said he's watching): headless + fast; when told he's watching: GUI (AI profile, silent by config) + watchable pacing. Never mute.sh/pactl. think captions + replay exports always.
  Shops: close menus with `ui back`. gh is 老邢's account: never comment on issues/PRs; bug findings go in the report.
  Before a suspected boss: top up, SAVE (new name), fight by hand (bt.py) with real tactics (AoE on groups, heal before 40%, thrown items); max 3 losses. One load at session start only (reusing a running game counts as it).
  No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Main checkout PalBlog only (never other worktrees PalBlog-blog*). Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.

