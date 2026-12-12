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
   XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s56_stop.json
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

## Session 56 state (2026-12-12, Sat night, headless, fast, RePal v0.6.13) -- INTO THE CAPITAL; AUNTIE YUN = LADY LIU (Minister of Rites' wife); LIU JINYUAN SICK, MARRIED TO CAIYI (flowers everywhere)
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s121 Minister's Manor - Dining Hall (544,512)**, right after dinner. Not paused. **Party = Yueru (leader) + Li**.
  Saves: `agent_play_ch3_s56_stop.json` (here; copy in PalBlog/extras); s56e (s121 after dinner), s56d (s124 after meeting Caiyi), s56c (s118 after Lady Liu), s56b (s100 manor gate), s56a (s112 arrival). Replays ch3_s56a-d.repal (cumulative: d = whole session).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s56_stop.json`
- s56 route (已验证 by walking): s107 exit 2067 is reached from the NORTH ground: a step-1 TRYALL dfs (BOX 860,640,1140,860) from the cobble line (1104,776)->nw showed a walkable plain north of the parapet; from **(1024,800) `sw 1`** -> (1008,808) fires 2067 -> **s112 South Ferry Street & Stage** (arrive on the walkway paving). Whether that north plain is real map or off-map ground: 猜测 (cap2 shows textured dirt there; cap4 shows off-map brown rectangles further NE). If 老邢 wants a RePal issue: the s107 wall-top walkable line runs along the OUTER edge of the painted walkway, 2 cells SE of exit 2067, and nw is blocked from every wall-top cell.
  s112: exit 2165 by the arrival = in-scene hop to the terrace; NW exit 2162 (352,1344) -> s111 Ferry & Water Immortal Temple (guards: Minister's wife praying inside); boatman 2147 (1296,936) -> story -> boat -> s100 Main Street & Manor Gate -> gate 1885 (368,264) -> s114 Front Courtyard -> veranda door 2198 (1280,1056) `nw` -> s118 Main Hall (Lady Liu) -> s115 Inner Corridor (W exit 2210 (192,736)) -> s116 Back Cloister (exit 2224 (608,1424)) -> s108 Peony Garden (exit 2072 (816,1080)) -> s122 Parlor (stair foot 2278 (656,536): enter with `ne` from (624,552)) -> s123 Garden Corridor (exit 2280 (320,608)) -> s124 Jinyuan & Caiyi's Chamber.
- Story: Jinyuan fell ill after Suzhou; "Caiyi" (claims Suzhou parents, killed by bandits; sold herself as a maid a month ago, versed in medicine) cares for him and married him; she grows peonies everywhere and eats only vegetarian food; Jinyuan's attacks get worse ("Caiyi... Caiyi!"). Caiyi said come back TOMORROW. After dinner Yueru wants to show Li around the Capital.
- NEXT: 1) pharmacy/shops in the Capital (s100 Main Street exits 1886 (1008,568), 1896 (736,432); NPCs 1905/1906/1907 there; not yet visited). 2) Sleep somewhere / come back next day to Jinyuan's chamber (story). 3) Hand the Cloth Bundle #271 to a Chang'an merchant if one turns up; ask about the Sword Saint / Ling'er. s108 pouch 2110 (640,1568) in a flowerbed not reached; s116 sweeping girl 2226 not talked to.
- Supplies: Li L27 562/562 (100%) 397/397 MP (100%); Yueru L26 581/581 (100%) 326/326 MP (100%). Hemostatic Herb x1, Roast Pork x9, Meng Po Soup x5, Soul-Reviving Incense x2, Soul-Ransom Lantern x2, Spirit-Restoring Pill x3, Heavenly Jade Dew x1, Guanyin Talisman x1, Sleeve Dagger x2, Plum Blossom Dart x3, cures (Realgar x5, Nine-Node Calamus x3...). $65617 (30 spent on a candied skewer, s111 peddler; check the bag for it). Unused gear in the bag (Heartguard Mirror DEF+20, Warrior Cloak DEF+12, Chainmail): compare with what's equipped. Restock: none yet; Capital shops next.
- Tools/lessons s56: dfs.py fences exit cells, so its map shows exit 2067's cell and neighbours as "blocked": an exit inside a "blocked" pocket can still be entered from the nearest seen cell (try single steps into it from each side). Stairs as exits (2278) fire only when stepped onto along the stair direction (`ne` from the foot), not from the side.
- Standing instructions (main agent, s42-s56, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if after a solid try you're stuck with no leads left, stop early (NEED_LAOXING) and report the list of what you tried (with exact cells, walkable_dist readings and shots).
  Talk to people (walk NEXT to them first: `talk <id>` from afar auto-walks up to 7 steps); follow the story; record ALL story dialogue with ticks (tools/dlgrec.py, in the same call as `talk`). Use story items on people (`use <id> <target>`). Read item descriptions (items.md). Restock healing herbs at the first pharmacy (only 1 Hemostatic Herb left).
  At a 公堂-style Yes/No, "No" can loop forever. LOOK AT THE SCREEN first (HD shots), then single steps; dfs only 1-cell steps for gaps, TRYALL, BOX margins >=2, output to a file. No goto. Off-map ground (flat untextured brown) proves nothing; don't burn sessions scanning it.
  After entering a scene, move 2-3 cells off the arrival cell before goalwalk/dfs. seenwalk.py on dfs seen files is the safest way back to a far point.
  Weekdays/Friday night (or weekend when 老邢 hasn't said he's watching): headless + fast; when told he's watching: GUI (AI profile, silent by config) + watchable pacing. Never mute.sh/pactl. think captions + replay exports always.
  Shops: close menus with `ui back`; peddler Yes/No answer with `yes`/`no`. gh is 老邢's account: never comment on issues/PRs; bug findings go in the report.
  Before a suspected boss (Caiyi/flower spirit?): top up, SAVE (new name), fight by hand (bt.py) with real tactics; max 3 losses. One load at session start only (reusing a running game counts as it).
  No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Work only in PalBlog (branch agent-s<N> off origin/main; never other worktrees). Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.

## Session 55 state (2026-12-12, Sat after midnight, headless, fast, RePal v0.6.13) -- OUT OF THE CAVE; WILDERNESS INN AMBUSH (Gai Luojiao vs Elder Shi); SWORD SAINT DUGU TOOK LING'ER; CAPITAL SUBURBS
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s107 Capital Suburbs - Mountain Road (944,872)** on the city-wall walkway. Not paused. **Party = Yueru (leader) + Li**.
  Saves: `agent_play_ch3_s55_stop.json` (here; copy in PalBlog/extras); s55c (s107 entry), s55b (s110 right after the Elder Shi story fight), s55a (s104 next to exit 2003). Replays ch3_s55a-c.repal (v0.6.13, cumulative: c = whole session).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s56_stop.json`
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

