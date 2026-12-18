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

## Session 90 state (2026-12-17, headless, fast, RePal v0.6.13) -- 6F: WEST/SOUTH/CORRIDORS SWEPT, BOOK IMMORTAL NOT YET; NORTH STEPPING-STONE MAZE IS NEXT
- Game RUNNING on 9999 (HEADLESS), s154 6F (784,568), north-west, on the edge of the stepping-stone maze. Save `agent_play_ch3_s90_stop.json` (also s90_start). Replays ch3_s90_a/b.repal.
- 6F layout (已验证, walked + 3 shots): long NW-SE corridors between carved walls; the green doors in the walls did NOT teleport when walked into (s90 tried `nw` into one at (784,904): blocked; s89's "jumps" were 猜测 long nav click-walks). The whole NORTH half (x~800..1500, y~450..800) is a stepping-stone maze: raised tile strips over a blood pool (shot blog/shots/s90_n3.png), wandering blobs/headless monsters. It is the only large area not walked; unseen ids left: 2580, 2581, 2594 (猜测 2580/2581 = Book Immortal(s), likely in that maze). 2585/2586/2603 = blobs, 2588 = headless monster, 2608 = chest (all 已验证 seen).
- Long corridor (960,832) chest corner -> se -> dead end (1760,1232), no openings on its NE side (已验证 se 1 probes). South-west edge corridor (240,1192)->(1040,1592) empty. 
- Chests: 2607 Immortal Peach (960,832, opened), 2608 Phoenix Cry Saber (336,1144, opened; ATK+124 DEF+9 AGI+32 MAG+16: EQUIP it on Li, not done yet), 2611 (704,576) gave nothing (already opened 猜测).
- nav.py says "no frontier" for most east/north targets on this map (its mm grid has gaps); scratch /tmp/s90/sweep.sh X,Y ... (nav + NOBUFF fights + stops on unseen ids) worked for the west half. For the maze use single steps / dfs.py TRYALL=1 BOX=700,440,1520,820 (fresh scratch dir).
- Exit 2577 swallowed nav once more (F=24 fence); keep NAV_FENCE>=64. From 5F arrival `nw 2` then `sw 6` = back to 6F arrival.
- NEXT: equip Phoenix Cry Saber; sweep the stepping-stone maze for 2580/2581/2594 (the Book Immortal); ask him (the one on the RIGHT); then ghost 2582 (corridor (1120,1184), `nw 3`, `talk 2582`), dlgrec to file; save next to taiji 2578 (1152,1120), commit that save, step on it.
- Supplies: Li ~95%/98%, Yueru ~90%/100% (after s90 fights). Vajra 0, Meng Po 0, Soul-Reviving Incense 2, Soul-Ransom Lantern 2, Immortal Peach 2, Guanyin 3, Holy Spirit 3, Royal Jelly 1, Mystic Gourd Pill 1, Wound Salve 1, Spirit-Restoring Pill 3, Heavenly Jade Dew 1. No shop. Li's Vital Restoration 299 heals in the field.
- Losses s90: 0 (6 map fights, all NOBUFF duo.py).
- Standing instructions: goto DISABLED; NO loads without OK; whole-map interact rule; taiji = teleporter (step on centre), save next to each taiji/odd object and commit those saves to PalBlog extras; SAVE before touching any new odd object/character; normal fights NOBUFF=1 duo.py, no PAL_FIGHT auto-fight, NAV_FIGHT unset; stay away from exit 2577; boss/story fight: replay-export + save BEFORE, duo.py per-turn log, HP lower bound, 3-5 line plan per retry, max 3 losses; NEED_LAOXING before the Hellwarden King or any big boss, or after 3 losses; Pondering Ghost: ask the Book Immortal on the right; dlgrec to file; headless fast; few screenshots; wrap ~120k ctx; branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

