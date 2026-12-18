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

## Session 89 state (2026-12-17, headless, fast, RePal v0.6.13) -- 6F: PONDERING GHOST FOUND, BOOK IMMORTAL NOT YET
- Game RUNNING on 9999 (HEADLESS), s154 6F (1344,1424), just SW of the 6F arrival. Save `agent_play_ch3_s89_stop.json`. Others: s89_start, s89_b/c (6F mid), s89_ghost (next to the ghost, before talking), s89_ghost2 (after talking). Replays ch3_s89_a/b.repal. Li L31 711/711 464/490, Yueru L31 677/730 391/392.
- Pondering Ghost (已验证): "Pensive Ghost" 2582 (translucent green ghost) at (1072,1080), right next to a floor taiji = exit 2578 (1152,1120). Walk there: from the corridor cell (1120,1184) `nw 3`, then `talk 2582`. Dialogue recorded in blog/dlg_s89_ghost.txt (s154 t446959-447019): he can't decide whether to step off with his LEFT or RIGHT foot first (500 years); Li promises to help. He is still standing there after the talk; the taiji 2578 was NOT stepped on yet.
- Book Immortal: not found. Unseen 6F event ids: 2580, 2581, 2585, 2586, 2588, 2594, 2603, 2608 (猜测: 2580/2581 = Book Immortal / ghost-related). Chests 2611 (704,576) and 2607 (944,824) seen; 2607's `talk` didn't reach it (other side of a wall), 2611 not confirmed opened.
- 6F map (已验证): a wall maze; the green doors in the walls are not decoration, nav's hops jumped the party across the map (e.g. (1168,1336)->(1648,1240)->(832,944)) = 猜测 door/floor teleports. Exit 2577 (1504,1408) back to 5F is only ~64 px from the arrival: nav walked into it 4 times. From 5F arrival `nw 2` returns to 6F, then `sw 6` gets clear. Unexplored: west (160,1088), north-west (176..1072, 568..648), east edge (1792,1248..1344).
- Tool changes (s89): nav.py now STOPS on battle (why=battle) instead of auto-fighting (NAV_FIGHT=1 = old). NAV_FENCE=<px> widens the exit fence (48 default). Scratch: /tmp/s89/loop.sh (frontier loop, fights with NOBUFF duo.py), /tmp/s89/nf.sh X Y (nav + fight).
- NEXT: find the Book Immortal ("on the RIGHT"; try the east edge and the green doors; screenshot each new area), ask him, answer the ghost (left/right foot), then step on taiji 2578 (save next to it first).
- Supplies: Li 100%/95%, Yueru 93%/100%. Vajra x0, Meng Po x0, Soul-Reviving Incense x2 (!! nav's auto-fight used 2 in s89), Soul-Ransom Lantern x2 (revive 30%), Guanyin x3, Holy Spirit x3, Royal Jelly x1, Mystic Gourd Pill, Immortal Peach, Wound Salve, Spirit-Restoring Pill x3, Dragon's Saliva Herb, Heavenly Jade Dew, Roast Pork x2. No shop. Li's Vital Restoration 299 (field: `magic 299 <target> 0`) refills HP.
- Losses s89: 1 (Sickle Weasel during nav auto-fight; Retry -> fought fine with duo.py). Map trash is easy with NOBUFF=1 duo.py (plain attacks).
- Standing instructions: goto DISABLED; NO loads without OK; whole-map interact rule; taiji = teleporter (step on centre), save next to each taiji/odd object and commit those saves to PalBlog extras; SAVE before touching any new odd object/character; normal fights NOBUFF=1 duo.py, no PAL_FIGHT auto-fight; boss/story fight: replay-export + save BEFORE, duo.py per-turn log, HP lower bound, 3-5 line plan per retry, max 3 losses; NEED_LAOXING before the Hellwarden King or any big boss (supplies are planned with 老邢), or after 3 losses; Pondering Ghost: ask the Book Immortal on the right; dlgrec to file; headless fast; wrap ~120k ctx (screenshots are expensive: use them sparingly); branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

## Session 88 state (2026-12-17, headless, fast, RePal v0.6.13) -- 4F MOSTLY, 5F JAR DEMON DONE, TAIJI DOOR -> 6F (s154)
- Game RUNNING on 9999 (HEADLESS), s154 Demon Lock Tower 6F (Pondering Ghost & Book Immortal) (336,760). Save `agent_play_ch3_s88_stop.json`. Others: s88_start (4F), s88_5f / s88_5f_b (5F), s88_jar (next to the jar, before talking), s88_jardone, s88_taijidoor (next to the red taiji door), s88_door_open, s88_6f (6F arrival). Replays ch3_s88_a..e.repal. Li L31 651/695 480/484, Yueru L31 677/719 392/392.
- Floor order differs from the original: 4F (s167) wall maze -> exit 2904 at (688,520) (NW corner, a plain exit, not a taiji) -> s148 "5F (Jar Demon)" (1280,288).
- 4F (s167, 已验证): chests 2949 Repel Incense (1584,968), 2951 Sleeve Dart (1040,888). NOT opened: chest 2954 at (320,624) (NW, near the 5F exit). Some 4F frontier left (east/south). Map monsters: blue blobs, bald stout man (=Earth Imps), headless (Xingtian), bats, blue flames.
- 5F (s148, 已验证): black sealed jar 2511 at (864,1440). talk -> "Let... me... out!" -> Yueru: let him out? Yes -> Heavenly Demon King boss (天鬼皇, Hellfire ~150/300 one target). Scripted end: at T78 (Li KO, Yueru 72 HP) the fight stops, Li talks him into a favour (s148 t413670-413709): "Head northwest and wait for me by a bronze door." Dealt 7573, took 12142 (log maps/duo_s88_jarboss.jsonl). The door = red taiji door 2506 at (368,600): talk -> the Demon King smashes it -> exit 2505 (320,576) -> s154 6F (1424,1368). 5F chests: 2539 Taoist Master Hat (1248,1312); 2538 (~1184,688) not confirmed opened.
- 6F (s154): just started. Red taiji door 2579 + exit 2577 near arrival (se). Chest 2610 (352,752) = Ten-Mile Incense. Pondering Ghost / Book Immortal not found yet.
- NEXT: explore 6F (frontier loop: /tmp/s88/loop.sh pattern = nav to nearest frontier.py cell, fight with `NOBUFF=1 duo.py`), find the Pondering Ghost (ask the Book Immortal on the right), then Ling'er.
- Supplies: Li 94%/99%, Yueru 94%/100%. Vajra x0 (!), Meng Po x0 (!), Guanyin x3, Holy Spirit x3, Royal Jelly x1, Mystic Gourd Pill, Immortal Peach, Spirit-Restoring Pill x3, Heavenly Jade Dew, Soul-Reviving Incense x4 (revive?), Lantern x2, Roast Pork x2. No shop. Every victory restores 50% of missing HP/MP; Li's Vital Restoration 299 (40 MP) heals in the field: `magic 299 <target> <caster>`, items in the field: `use <id> <slot>`.
- Lesson: PAL_FIGHT=1 (pal choose auto-fight) LOST a Fox Spirit+Xingtian fight on 5F (Retry used, won with duo.py). duo.py burned all 12 Vajra on map monsters: use `NOBUFF=1` for ordinary fights (added s88).
- Standing instructions: goto DISABLED; NO loads without OK; whole-map interact rule; don't trust seen/dfs "done" -- check mm frontier; taiji = teleporter (step on centre), save next to each taiji/odd object and commit those saves to PalBlog extras; SAVE before touching any new odd object/character (story fights start straight from talk); boss/story fight: replay-export + save BEFORE, duo.py per-turn log, HP lower bound, 3-5 line plan per retry, max 3 losses, Retry after loss, open Vajra(63)+Celestial Battle Qi 311 (no Vajra left now), heal first; Pondering Ghost: ask Book Immortal (on the right); NEED_LAOXING before Hellwarden King, if supplies low, or after 3 losses; dlgrec to file; headless fast; wrap ~120k ctx; branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

