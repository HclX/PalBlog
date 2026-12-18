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

## Session 92 state (2026-12-17, headless, fast, RePal v0.6.13) -- 7F (s156) CHAINS: 3 CHESTS OPENED, WAY UP NOT FOUND YET
- Game RUNNING on 9999 (HEADLESS), s156 7F (624,1512), SW chest platform (chest 2687). Save `agent_play_ch3_s92_stop.json`. Others: s92_a (start), s92_diamond (by plate 2621), s92_plate2635. Replays ch3_s92_a/b.repal.
- Red "interlocking floor tiles" (2691-2745, ~45 of them, 已验证): all sit IN the blood sea, unreachable (`talk` = "could not reach"), `search`/`interact` = nothing, static over 120 ticks. 猜测: scenery/decals, not switches (not a render glitch: shot blog/shots/s92_piece1.png shows clean sprites).
- "Diamond stone floor platform" 2621 (688,680) and 2635 (1552,296) are green square plates on chest platforms; standing on both did nothing visible (已验证 look/events); 2628 (464,1096) not stood on. "Carved stone pillars with blood stains" 2617/2618/2622-2625 are in the blood, no reaction (已验证).
- Chests: 2683 (992,704) empty; 2684 Puppet Bug; 2680 (1584,312) Immortal Peach; 2682 (816,472) Bagua Mirror (MAG+8 DEF+8, not equipped) -- reached only after killing blob 2672 on its chain (S91 lesson again, 已验证); 2687 (640,1504) Puppet Bug. Not opened: 2685 (816,872), 2686 (448,1072).
- Reachable set (dfs step 1, /tmp/s92 scratch, 已验证): ~1050 cells x240..1776 y128..1744; NO exit/taiji seen. Not reached: area near headless 2655 (1312,1040), south strip with flame 2650 (992,1728)/puddle 2647 (880,1736), headless 2648 (512,1744). 猜测: a map monster sits on the chain leading there (bump it), or plate 2628 changes a chain. Unseen event ids: 2619-20, 2626-27, 2629-34, 2646, 2649, 2651-54, 2667, 2670, 2679, 2681, 2688-90, 2729-40.
- Earth Flood Dragon (enemy 134): Earthshatter ~210 to EACH hero per round, ~1600+ HP. dfs's auto pal.fight LOST to it once (loss 1, retried, then won with duo.py NOBUFF). Don't let dfs auto-fight long; duo.py HEAL_PCT 0.45 handled every other fight cheaply.
- NEXT: walk to the reachable tip nearest (1312,1040) and to the south strip; bump monsters on chains; step on plate 2628 (save first); open 2685/2686; then look for the way up / Ling'er.
- Supplies: Li L32 ~81% HP / ~99% MP, Yueru L32 ~92%/100%. Vajra 0, Meng Po 0, Soul-Reviving Incense 2, Soul-Ransom Lantern 2, Immortal Peach 3, Guanyin 3, Holy Spirit 3, Royal Jelly 1, Mystic Gourd Pill 1, Wound Salve 1, Spirit-Restoring Pill 3, Heavenly Jade Dew 1, Puppet Bug 11. No shop. Li's Vital Restoration 299 heals in the field.
- Losses s92: 1 (Earth Flood Dragon, via dfs auto-fight).
- Standing instructions: goto DISABLED; NO loads without OK; whole-map interact rule; taiji = teleporter (step on centre), save next to each taiji/odd object and commit those saves to PalBlog extras; SAVE before touching any new odd object/character; normal fights NOBUFF=1 duo.py, no PAL_FIGHT, NAV_FIGHT unset, NAV_FENCE>=64; boss/story fight: replay-export + save BEFORE, duo.py per-turn log, HP lower bound, 3-5 line plan per retry, max 3 losses; NEED_LAOXING before the Hellwarden King (镇狱明王) or any big boss, or after 3 losses; dlgrec to file; headless fast; few screenshots; wrap ~120k ctx; branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

## Session 91 state (2026-12-17, headless, fast, RePal v0.6.13) -- 6F DONE (BOOK IMMORTAL + GHOST), TAIJI 2578 -> 7F (s156) ARRIVED
- Game RUNNING on 9999 (HEADLESS), s156 "Demon Lock Tower - 7F (Blood Sea Chain Mechanisms)" (320,1712), arrival platform. Save `agent_play_ch3_s91_stop.json` (= s91_7f). Others: s91_book (before the Book Immortal), s91_ghost, s91_taiji (next to 2578; also in PalBlog extras). Replays ch3_s91_a/b.repal.
- 7F (已验证 1 HD shot blog/shots/s91_7f_arrive.png): stone platforms in a blood sea joined by huge chains; three "dark red interlocking" floating pieces 2691 (ne10), 2692 (nw10), 2693 (se12) around the arrival platform = 猜测 the chain mechanisms (switches). Not touched yet: SAVE before each.
- 6F solved (已验证): Book Immortal = 2580 "rolled brown bamboo mat" (1392,776) in the NE corner of the north maze; he hops into the pack = key item Heavenly Tome #290 ("usable, all allies": effect unknown, NOT used). Pensive Ghost answer: "chop off both feet at once" (blog/dlg_s91_book.txt, dlg_s91_ghost.txt); ghost vanished; 2578 taiji then took us to 7F.
- Maze lesson (已验证): the north maze looked closed to dfs only because map monsters (blobs/headless) sit on the 1-tile strips. Walk INTO them (fight), then dfs.py with step 1 (`dfs.py 300 1`, ST=2 skips narrow strips). /tmp/s91/walk.py X Y = BFS over dfs seen cells + direction steps (scratch). The ghost (1072,1080) is reached from the WEST along the top ((928,1008) -> se), not from corridor (1120,1184); `talk 2582` routes there itself.
- Phoenix Cry Saber NOT equipped (已验证 stats): Seven-Star ATK120 MAG50 AGI32 LUK33 DEF7 vs Phoenix ATK124 DEF9 AGI32 MAG16: only +4 ATK, loses 34 MAG/33 LUK.
- NEXT: explore 7F; save, then examine the interlocking pieces one by one (`talk`/`search`), note what the chains do; watch for the Hellwarden King.
- Supplies: Li L32 ~94%/99%, Yueru L31 ~93%/100%. Vajra 0, Meng Po 0, Soul-Reviving Incense 2, Soul-Ransom Lantern 2, Immortal Peach 2, Guanyin 3, Holy Spirit 3, Royal Jelly 1, Mystic Gourd Pill 1, Wound Salve 1, Spirit-Restoring Pill 3, Heavenly Jade Dew 1. No shop. Li's Vital Restoration 299 heals in the field.
- Losses s91: 0 (~13 map fights, duo.py NOBUFF; dfs auto-fought 1-2 with pal.fight frugal; no consumables used 已验证 by bag counts).
- Standing instructions: goto DISABLED; NO loads without OK; whole-map interact rule; taiji = teleporter (step on centre), save next to each taiji/odd object and commit those saves to PalBlog extras; SAVE before touching any new odd object/character; normal fights NOBUFF=1 duo.py, no PAL_FIGHT, NAV_FIGHT unset, NAV_FENCE>=64; boss/story fight: replay-export + save BEFORE, duo.py per-turn log, HP lower bound, 3-5 line plan per retry, max 3 losses; NEED_LAOXING before the Hellwarden King (镇狱明王) or any big boss, or after 3 losses; dlgrec to file; headless fast; few screenshots; wrap ~120k ctx; branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

