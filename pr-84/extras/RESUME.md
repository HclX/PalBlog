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
   XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s61_stop.json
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

## Session 64 state (2026-12-13, headless, fast, RePal v0.6.13) -- LADY LIU NOT IN s108; COBWEB s117 CANNOT BE USED-ON WITH #82; STILL 1017 WEN SHORT
- Game RUNNING on 9999 (HEADLESS, AI profile), explore, **s117 Spider Forest entrance (512,1696)** facing the cobweb 2232 (528,1688), not paused. Party = Yueru + Li, full HP/MP.
  Saves: `agent_play_ch3_s64_stop.json` (here); s64a (s108 arrival (560,1832)). Replay ch3_s64.repal (whole session).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s64_stop.json`
- Found (已验证 by walking): s108 fully swept NE/E/S with dfs TRYALL: only events = maids 2074/2075/2078, butterflies, exit 2072 (parlor, shut), 2073 (-> s116), **2071 (1168,1048) = back-gate exit to s117 (twin of 2228)**. NO Lady Liu anywhere in s108. s118/s119/s121 also empty of her (s62/s63). `use 82` on cobweb 2232: "cannot use item"; `search` on it: "A giant spider web blocks the entrance to the woods."
- s116 true route (已验证, s108->Capital reverse works): s115 (240,744) `nw` -> s116 (1728,1776). Lower walkway: nw x4, sw along lane to (1424,1592)... then south branch: the zigzag goes SOUTH of y=1800 (dfs found (1232,1800)->(1024,1744)->(816,1640)); from (816,1640) `nw` x6 -> (720,1592), nw x5 -> (640,1552), ne x7 -> (752,1496), nw x ~12 -> s108. Roof/wall top (y<=1600 near x 1500-1600) is a trap. tools: use `python3 tools/goalwalk.py` WITHOUT -I (with -I it exited at once); "exhausted" = box fully explored.
- NEXT: story/money still blocked. Ideas (猜测): burn the web with a fire item in a fight? (Fire Talisman #70 is throw-only); wait for the story to move by re-entering s122 (parlor) / talking to Caiyi's maids; Taoist 15000 is 1017 short. Needs 老邢 decision or a new lead.
- Supplies: Li L27 574/574 407/407 (100%); Yueru L26 581/581 326/326 (100%). Items unchanged (Heavenly Jade Dew x1, Spirit-Restoring Pill x3, Roast Pork x9, Vajra x23). **$13983**. Restock: apothecary s100 1915 (pricey).
- Standing instructions (main agent, s42-s64, carry on): 老邢 delegated game decisions ("游戏你做主"). Main story first. Max 3 losses per fight; after a loss choose Retry; replay-export before every boss/story fight and before any load (headless writes NO auto replays). Open boss fights with Vajra + Celestial Battle Qi 311. Record story dialogue with ticks (dlgrec.py same call as talk). Shops: `ui back` to close. No goto travel (only <=3 steps into an exit/NPC). AI profile; headless + fast unless told 老邢 is watching; never mute.sh/pactl. Work in PalBlog branch agent-s<N>; scrub.py; PR; never touch _posts; never comment on GitHub.

## Session 63 state (2026-12-12, Sat, headless, fast, RePal v0.6.13) -- CAPITAL FULLY SWEPT: NO PAWNSHOP, NO WAY OUT, STILL 1017 WEN SHORT
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s100 manor-gate boat landing (352,416)**, not paused. Party = Yueru (leader) + Li, full HP/MP, bag unchanged.
  Saves: `agent_play_ch3_s63_stop.json` (here); s63a (s132 Yihong room). Replays ch3_s63a/b.repal (b = whole session).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s63_stop.json`
- Found s63 (已验证 by walking/talking): s135 Blacksmith (s100 1897, east street; buy-only, 9000-12000 gear); apothecary = seated man 1915 by the canal under a gourd sign (buy-only: Celestial Life Dew 5000, Jade Lotus Balm 1700, Soul-Ransom Lantern 1500, Wound Salve 280, Nine-Node Calamus 330...); s129 Bathhouse (s100 1894; gossip: Caiyi's scent); s131/s132 Yihong Hall + rooms (Madam 2000 Wen a girl; nothing else). s121 dining hall empty. Manor-gate boats 1876/1877 and canal boats 1879/1880: nothing. No pawnshop anywhere (engine: `sell` only at a ui_view pawnshop).
- NEXT (money, 1017+ Wen): the only unchecked leads: (1) Lady Liu in s108 north/east (s62/s63 never reached it; the s116 cloister bridge is a trap for goalwalk: use the s62 route list and single steps), she may pay or the story may move. (2) a way out of the Capital to monsters (no boatman found; maybe the story opens one). (3) Talisman Paper #82 (key item) unused. If all fail: report to the main agent (maybe a 老邢 decision).
- Routes s63: inn 1F stairs: after arriving (672,560) `se`/`ne` go back UP; use `AVOID="688,552;704,552;720,552;704,544" goalwalk 736 672 127`. Inn door -> Yihong front: `BOX=450,560,1120,1100 goalwalk 944 1010 100`, then se x3, ne x3. Always give goalwalk a BOX in s100 (it walks into any door on its way). save/replay-export need relative file names.
- Supplies: Li L27 574/574 407/407 (100%); Yueru L26 581/581 326/326 (100%). Heavenly Jade Dew x1, Spirit-Restoring Pill x3, Roast Pork x9, Hemostatic Herb x1, Guanyin Talisman x1, Meng Po Soup x5, Soul-Reviving Incense x2, Soul-Ransom Lantern x2, Vajra Talisman x23, throwables, cures. **$13983**. Restock: apothecary 1915 (s100 canal bank, pricey), Taoist s128 = talismans.
- Standing instructions (main agent, s42-s63, carry on): 老邢 delegated game decisions ("游戏你做主"). Main story first. Max 3 losses per fight; after a loss choose Retry (No = title screen); after a retry step off the door; replay-export before every boss/story fight and before any load/return to title (headless writes NO auto replays, RePal#78). Boss analysis: per-turn log (tools/duel.py), HP lower bound, 3-5 line plan before each retry. Open boss fights with Vajra + Celestial Battle Qi 311.
  Talk to people (walk next to them); record ALL story dialogue with ticks (dlgrec.py in the same call as talk). Shops: `ui back` to close; never dlgrec/next in a shop. Choices: answer with `yes`/`no` (not `choose`). Sell most Vajra Talismans at a pawnshop (keep ~10). Restock HP/MP at the first pharmacy.
  The AI profile's assets_cache is a symlink into 老邢's data dir: do NOT download or write anything into it; if a render lacks assets, note it and move on.
  No goto travel (only <=3 steps into an exit/NPC). Near exits/stairs walk one step at a time (goalwalk AVOID only avoids 1 cell). No walkthrough lookups. AI profile; headless + fast unless told 老邢 is watching; never mute.sh/pactl. Save often (agent_play_ch3_s64_*.json). Keep images small (context). Work only in PalBlog (branch agent-s<N> off origin/main); wrap up with scrub.py; PR against main; never touch _posts; never comment on GitHub.

## Session 62 state (2026-12-12, Sat, headless, fast, RePal v0.6.13) -- STILL 1017 WEN SHORT; TALISMAN PAPER FOUND; HIDDEN-WEAPON SHOP FOUND; NO PAWNSHOP
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s128 Inn 2F (944,1432)** next to the Maoshan Taoist 2321 (880,1480), not paused. Party = Yueru (leader) + Li, full HP/MP.
  Saves: `agent_play_ch3_s62_stop.json` (here); s62b (s128 before talking to the Taoist), s62a (s108 garden). Replays ch3_s62a/b/c.repal (c = whole session, 2 segs).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s62_stop.json`
- Found (已验证 by walking): s118 exit 2237 = stair UP from the BACK strip of the hall (the strip behind the painting wall, reached from 2211/2236 side; ne along it, fires from (976,392) `ne`) -> **s119 West Wing Storehouse** (2F): chest 2263 = **Talisman Paper #82 (key item)** + Heavenly Jade Dew; Jinyuan asleep in bed 2250, maids A-Ping "Madam's orders... no one is to disturb the young master." (t43320), A-Xiang "the young master suddenly fell into a deep sleep again." (t43345). Lady Liu NOT there. s118 2236 = s115 corridor (2211's twin). s118 is fully mapped now.
  s100: **hidden-weapon shop = seated girl 1916 (352,1008)** on the lower street below the SW wall (reach it via s136: walk out of s136 door 1898 (1264,1192) and west). Sells Silver Needle 500, Bone-Piercing Nail 1100, Sleeve Dagger 600, Thunderfire Orb 1500, Venom Dragon Sand 1200, Star-Draining Claw 1500, Shadowless Needle 2000 (+more). NOT a pawnshop (`sell` only works at a Pawnshop). **s136 Capital - Residence** (family at dinner, nothing). Rowboat 1880 (1616,1560) seen from a walkway; not reached.
  Taoist: `use 82` on him -> "cannot use item"; talk again -> same "Fifteen thousand" Yes/No; `no` -> nothing happens, no money taken. Jinyuan's parlor door s108 2072 is now shut (steps nw refuse).
- NEXT: still need 1017+ Wen. Leads left: (1) Lady Liu: not in s108 south garden, s119, s118; try s108 north/east parts, s121 dining hall, s122 (if it reopens); she may pay. (2) s130 Yihong Pavilion exit 2337 (Li alone inside). (3) the rowboat 1880 / boats 1876-1878 (a way back to s112 South Ferry Street, which has 3 unexplored exits and maybe shops/pawnshop; monsters for money beyond s107). (4) Talisman Paper #82 is a key item: maybe the Taoist or the story uses it later.
- Routes s62: s108 2073 `se` -> s116 (704,1472); se x3 to (752,1496), sw x7, se x5 -> (720,1592), then east zigzag (prefer se/ne, stay y>=1490) -> (1664,1744), se to (1760,1792), ne x2, se -> 2225 -> s115 (256,768). Reverse: from (1680,1752) prefer sw/nw/se/ne to (720,1592), nw x5 to (640,1552), ne x7, nw x6 -> 2224. Inn stairs: reach (688,568) via (672,576) `ne`, then `ne` = up.
- Supplies: Li L27 574/574 407/407 (100%); Yueru L26 581/581 326/326 (100%). Heavenly Jade Dew x1, Spirit-Restoring Pill x3, Roast Pork x9, Hemostatic Herb x1, Guanyin Talisman x1, Meng Po Soup x5, Soul-Reviving Incense x2, Soul-Ransom Lantern x2, Vajra Talisman x23, throwables, cures. **$13983**. Restock: none (hidden-weapon shop s100 1916 = throwables only; Taoist s128 = talismans).
- Standing instructions (main agent, s42-s62, carry on): 老邢 delegated game decisions ("游戏你做主"). Main story first. Max 3 losses per fight; after a loss choose Retry (No = title screen); after a retry step off the door; replay-export before every boss/story fight and before any load/return to title (headless writes NO auto replays, RePal#78). Boss analysis: per-turn log (tools/duel.py), HP lower bound, 3-5 line plan before each retry. Open boss fights with Vajra + Celestial Battle Qi 311.
  Talk to people (walk next to them); record ALL story dialogue with ticks (dlgrec.py in the same call as talk). Shops: `ui back` to close; never dlgrec/next in a shop. Choices: answer with `yes`/`no` (not `choose`). Sell most Vajra Talismans at a pawnshop (keep ~10). Restock HP/MP at the first pharmacy.
  The AI profile's assets_cache is a symlink into 老邢's data dir: do NOT download or write anything into it; if a render lacks assets, note it and move on.
  No goto travel (only <=3 steps into an exit/NPC). Near exits/stairs walk one step at a time (goalwalk AVOID only avoids 1 cell). No walkthrough lookups. AI profile; headless + fast unless told 老邢 is watching; never mute.sh/pactl. Save often (agent_play_ch3_s63_*.json). Keep images small (context). Work only in PalBlog (branch agent-s<N> off origin/main); wrap up with scrub.py; PR against main; never touch _posts; never comment on GitHub.

