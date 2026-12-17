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

## Session 81 state (2026-12-16, headless, fast, RePal v0.6.13) -- 2nd LOAD USED; HALL TAIJI #2 IS THE TELEPORT INTO 1F (that is the normal way in); BACK IN s165 1F, NO WAY UP YET (NEED_LAOXING)
- Game RUNNING on 9999 (HEADLESS), s165 1F (1440,288) arrival cell. Save `agent_play_ch3_s81_a.json` (= s77_a state + walk; chests of 1F closed again). Replays ch3_s81_pre.repal (s165 before the load), ch3_s81.repal (239 ticks). Li L28 460/610 427/433, Yueru L27 594/623 339/342.
- Done (已验证, single steps + look): loaded s77_a (approved by 老邢, 2nd time). s146: standing on taiji #1 (west, ~(1184,576)) + `search` there and on its 4 neighbours: nothing. Safe route into the NE room: (1232,520) ne6 (1328,472), ne (1344,464) doorway, nw (1328,456), ne (1344,448), nw (1328,440), ne (1344,432), nw (1328,424), ne x4 (1392,392)...(1440,368), se x4 (1504,400), ne (1520,392) -- all s146. NEXT `ne` from (1520,392) (= (1536,384)) -> s165 1F (1440,288). Shot s81_t3.png shows taiji #2 in the NE room at that spot = event 2479 (1552,376). So taiji #2 IS the one-way entry into the tower (猜测: by design, the hall story is only the Hellwarden King dialog, already done). The S80 "exit near (1376,448)" was probably this same taiji (猜测).
- s165 seen_165.json is ONE connected component (no in-scene teleports found by dfs; 已验证 by component count).
- NEXT ideas (猜测): 1F needs a trigger we have not found: green barred doors, brown door near chest 2848 (~(1090,850)), the red blood pool by the arrival, the map monsters 2825/2840/2841 (fight them?), the 973 unseen cells behind thin walls. Ask 老邢 what he remembers of 1F.
- Supplies: Li 75%/99%, Yueru 95%/99%; S77-save items (Vajra x15, Holy Spirit x3, Guanyin x2, Roast Pork x7, Meng Po x3, Lantern x2, Incense x3). No shop.
- Standing instructions: goto DISABLED; NO loads without OK (both approved loads are used); NO dfs/goalwalk/nav in s146 (direction steps + look); dlgrec to file; relative save/replay names; BOSS RULE replay-export + save + NEED_LAOXING "boss ahead"; healing items <~5 stop; headless fast when nobody watches; wrap ~100k ctx; branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

## Session 80 state (2026-12-16, headless, fast, RePal v0.6.13) -- USED THE ONE LOAD, DFS WALKED BACK INTO THE ONE-WAY s165 EXIT; NEED 2nd LOAD (NEED_LAOXING)
- Game RUNNING on 9999 (HEADLESS), s165 1F (1376,288). Save `agent_play_ch3_s80_a.json`, replay ch3_s80.repal (15739 ticks), ch3_s79_end.repal. Li L28 460/610 427/433, Yueru L27 594/623 339/342 (the s77_a state; s78 items/levels were lost with the load: chests of s165 are closed again).
- Done (已验证): loaded `agent_play_ch3_s77_a.json` (approved). s146 `events` empty, king gone, `talk 2481` nothing. West/terrace part of the hall (x700..1330) = 77 cells, no events. East region: from seen cell (1328,424) `ne 3` -> (1376,400), `se 3` -> (1424,424) is a big open area of s146 with never-seen event 2479 @(1552,376) (a character? 猜测). The s165 exit sits near (1376,448) and fires from neighbour cells; dfs with BOX x0=1392 still stepped into it.
- NEXT: need a 2nd load of `agent_play_ch3_s77_a.json`. Then: from (1232,520) seenwalk/steps to (1328,424), `ne 3`, `se 3`, then walk EAST by single steps (se/ne, check `look -e` after each, stay away from x1344..1400,y420..480), reach event 2479, talk with dlgrec to file. Do NOT run dfs near the exit.
- Supplies: Li 75%/99%, Yueru 95%/99%; items as in the S77 save (Vajra x15, Holy Spirit x3, Guanyin x2, etc.).
- Standing instructions: as S79/S78 blocks (goto disabled, no loads without OK, dlgrec to file, relative names, replay-export + NEED_LAOXING before boss, healing<5 stop, headless fast, wrap ~120k, branch off FRESH origin/main, scrub, PR, 已验证/猜测).

## Session 79 state (2026-12-16, headless, fast) -- 1F ENTRY IS ONE-WAY; CANNOT REACH s146 WITHOUT A LOAD (NEED_LAOXING)
- Game RUNNING on 9999 (HEADLESS), s165 1F (1440,288) (arrival cell). Li L29 628/631, Yueru L28 636/640. Save `agent_play_ch3_s79_a.json` (same place). No replay this session (no story beat).
- Done (已验证): seenwalk back to arrival (1440,288), single steps nw/ne/sw/se around it, re-ran dfs TRYALL BOX 1280,200,1520,420 from there: no scene change, no exit back to s146. `use 267` (Earth Spirit Pearl, 'Escapes dungeons') -> "No effect." in the tower. So s146 is unreachable without a load.
- 老邢's hint (his memory): the Taiji Array hall (s146) has story; deal with some character there to move on. Not yet done.
- Load candidate: `agent_play_ch3_s77_a.json` (s146 right after the Hellwarden dialog) or `agent_play_ch3_s76_c.json` (s146 just before it). Ask 老邢 OK for ONE load.
- Supplies: Li 99%/100%, Yueru 99%/100%; items unchanged from S78.
- Standing instructions: as S78 block (goto disabled, no loads without OK, dlgrec to file, relative names, replay-export + NEED_LAOXING before boss, healing<5 stop, headless fast, wrap ~120k, branch off fresh origin/main, scrub, PR, 已验证/猜测).

## Session 78 state (2026-12-16, headless, fast, RePal v0.6.13) -- DEMON LOCK TOWER 1F: FULL SWEEP DONE, STILL NO STAIRS (NEED IDEAS)
- Game RUNNING on 9999 (HEADLESS, AI profile), explore, s165 1F (1520,712). Li L29 611/631 449/449, Yueru L28 616/639 355/355. Save `agent_play_ch3_s78_f1.json`, replay ch3_s78.repal.gz (402753 ticks). Launch if gone: S74 line with `--save .../agent_play_ch3_s78_f1.json`.
- Done (已验证): equipment compared: Heartguard Mirror/Warrior Cloak are WORSE than Bodhi Kasaya (Li) and Rainbow Feather Cloak (Yueru: mirror DEF+2 but AGI-18 LUK-18); Jade Buddha Pearl #274 cannot be equipped by Li or Yueru (probably Ling'er's). Ate 2 Sarira Relic (Li Max MP +6) and Trial Fruit (Max MAG +3, Li). New chests: 2856 Trial Fruit, 2855 Taoist Master Talisman (= Celestial Talisman #66, now x5). 2854 and 2855 report "An empty chest..." when searched again.
- dfs TRYALL finished: done=True, 2974 cells x160..1840 y208..1192, no scene change, NO exit event ever seen (events list only chests/monsters: 2825 2826 2840 2841 2848 2855 2856). Stitched minimap (mm_165.json) has 973 unseen '.' cells in big regions (central x336..1300 y590..1060, comps at (768,832), (768,992), (1184..1376,960..1056)) behind THIN walls (e.g. seen (752,824) se -> unseen (768,832)). The green grates are small barred windows in wall faces, not events.
- Tried: `search` facing every blocked direction at ~350 boundary cells near those regions (tools/probe_search.py, run from blog/tools/maps): no hit except "An empty chest". Pushing into walls/doors: blocked. nav.py to (1840,664) says stuck (it is in seen_165 but nav can't path there now).
- Ideas NOT tried: event ids 2812-2824/2827-2839 are unseen (exits?/monsters); `use` Earth Spirit Pearl #267 ("Escapes dungeons") is NOT a way up; maybe stairs need a story trigger (talk to monsters 2825/2840/2841 are fights); the s146 Taiji Array / Hellwarden side may hold another exit (猜测); ask 老邢 whether he knows the 1F layout. 猜测 only.
- Supplies (bag counted, 已验证): Li ~97%/100%, Yueru ~96%/100%. Guanyin x2, Holy Spirit x3, Vajra x15, Roast Pork x7, Rice Wine x3; revive Meng Po x2, Lantern x2, Incense x3; MP: Spirit-Restoring Pill x3, Jade Dew x1. No shop.
- Standing instructions (carry): goto DISABLED, NO loads without the main agent's OK, dlgrec to file, relative save/replay names, replay-export before every boss/story fight, BOSS RULE stop NEED_LAOXING "boss ahead", healing < ~5 stop, headless fast, wrap up ~120k ctx, branch agent-s<N> off FRESH origin/main (git fetch first), scrub, PR, never comment on GitHub, 已验证/猜测, run dfs in an empty dir or with RESUME, save each new floor (agent_play_ch3_s78_<floor>.json), short reusable per-floor notes.
