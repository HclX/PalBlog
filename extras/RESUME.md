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
   XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s57_stop.json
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

## Session 57 state (2026-12-12, Sat, headless, fast, RePal v0.6.13) -- CAPITAL ERRANDS: VIOLET GOLD GOURD (Madam Song); MAOSHAN TALISMAN SHOP (inn 2F); BEGGAR: CAIYI A "BUTTERFLY SPIRIT" WHO EATS FLOWERS
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s100 Capital - Main Street (624,1000)** (south lane). Not paused. **Party = Yueru (leader) + Li**. Still the evening after dinner (no sleep yet).
  Saves: `agent_play_ch3_s57_stop.json` (here; copy in PalBlog/extras); s57a (s137 after the gourd). Replays ch3_s57a/b.repal (b = whole session, cumulative).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s57_stop.json`
- Capital map (已验证 by walking, notes s57): s100 Main Street = north part (manor gate 1885, gate soldiers; NE end = map edge) + a long diagonal south lane to Yihong Pavilion. Doors: **1896 (736,432)** enter `ne` from (704,448) -> s137 Homes (Madam Song, scholar); **1886 (1008,568)** `ne` from (992,592) -> s127 Inn (tavern keeper, fortune teller, drunks; stairs 2298 (720,552) `ne` from (688,568) -> s128 Inn 2F: gangs + **Maoshan Taoist 2321 talisman shop**; coming down, step `se` at once from (672,560) or you bounce back up); south lane end -> s130 Yihong Pavilion (Li alone). Manor: s114 gate 2199 (1648,1256); s118 hall front exit 2238 (1152,672) from (1136,648) `se`; s121 dining hall exit 2271 (592,696) from (576,672) `se`.
  NO pharmacy / weapon shop found yet. Rowboats 1876-1878 (talk = nothing). A red-door house SW of s100 (girl 1916 at (352,1008) inside) not reached: the south lane's sw side is wall at (512..672,944..1024). s112 South Ferry Street (via boatman on s111?) not re-checked for shops.
- Story: Madam Song's husband = the dead Chang'an antique dealer; Cloth Bundle given -> **Violet Gold Gourd #270** + Li learned **Spirit Gourd Spell 384** (24 MP, capture a demon <25% HP for alchemy). Rumours: doctors say Jinyuan's illness is sorcery; drunks say Caiyi is a runaway princess / Luoyang courtesan; the s100 seated beggar (paid half our money): Caiyi smells of flowers, slipped out of the woods by the Liu garden's BACK GATE with armfuls of strange flowers/herbs and EATS FLOWERS; "a butterfly spirit". Caiyi said come back TOMORROW.
- NEXT: 1) find a way to end the day (bed in the manor? talk to Lady Liu / maids; or just go back to Jinyuan's chamber s124 (route in the s56 block)). 2) Watch the garden's back gate at night (beggar's lead). 3) Restock herbs if any shop turns up (s112? the red-door house?). Caiyi is likely a flower spirit, so a boss fight may come: top up, save, Fire Spirit Talisman/Vajra Talismans ready, consider capturing with the gourd (only below 25% HP).
- Supplies: Li L27 562/562 (100%) 397/397 MP (100%); Yueru L26 581/581 (100%) 326/326 MP (100%). Hemostatic Herb x1, Roast Pork x9, Meng Po Soup x5, Soul-Reviving Incense x2, Soul-Ransom Lantern x2, Spirit-Restoring Pill x3, Heavenly Jade Dew x1, Guanyin Talisman x1, Candied Skewer x1, **Vajra Talisman x29** (DEF up 7 turns), Cleansing/Clear Mind/Celestial/Thunder/Water/Fire/Earth Talisman x1 each, Wind x2, Sleeve Dagger x2, Plum Blossom Dart x3, cures (Realgar x5, Nine-Node Calamus x3...). **$11483** (s57 lost 36400 to an accidental talisman buy + 11484 to the beggar). Restock: Maoshan Taoist (s128) for talismans only; no herb shop found. Field heals: Yueru/Li 298 Spirit Renewal (18 MP = 220 HP), 299 Vital Restoration (40 MP = 500 HP).
- Tools/lessons s57: dlgrec.py now STOPS on shop mode (in s57 it pressed `next` = confirm inside the Taoist's shop and bought 28 talismans). After any `buy`, check cash right away. A Yes/No answered `no` still cost half our money at the s100 beggar (lines t1722726-738 not captured; check the replay before trusting `no`).
- Standing instructions (main agent, s42-s57, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if after a solid try you're stuck with no leads left, stop early (NEED_LAOXING) and report the list of what you tried (with exact cells, walkable_dist readings and shots).
  Talk to people (walk NEXT to them first: `talk <id>` from afar auto-walks up to 7 steps); follow the story; record ALL story dialogue with ticks (tools/dlgrec.py, in the same call as `talk`). Use story items on people (`use <id> <target>`). Read item descriptions (items.md). Restock healing herbs at the first pharmacy (only 1 Hemostatic Herb left).
  Stair exits trigger only when stepped onto along the stair direction; dfs avoids exit cells, so cells around exits look blocked: check with `look` events and single steps.
  At a 公堂-style Yes/No, "No" can loop forever. LOOK AT THE SCREEN first (HD shots), then single steps; dfs only 1-cell steps for gaps, TRYALL, BOX margins >=2, output to a file. No goto. Off-map ground (flat untextured brown) proves nothing.
  After entering a scene, move 2-3 cells off the arrival cell before goalwalk/dfs. seenwalk.py on dfs seen files is the safest way back to a far point.
  Weekdays/Friday night (or weekend when 老邢 hasn't said he's watching): headless + fast; when told he's watching: GUI (AI profile, silent by config) + watchable pacing. Never mute.sh/pactl. think captions + replay exports always.
  Shops: close menus with `ui back`; never run dlgrec/next while a shop is open. gh is 老邢's account: never comment on issues/PRs; bug findings go in the report.
  Before a suspected boss (Caiyi/flower spirit?): top up, SAVE (new name), fight by hand (bt.py) with real tactics; max 3 losses. One load at session start only (reusing a running game counts as it).
  No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Work only in PalBlog (branch agent-s<N> off origin/main; never other worktrees). Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.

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

