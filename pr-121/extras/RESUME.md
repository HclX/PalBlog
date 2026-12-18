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

## Session 98 state (2026-12-18, headless, fast, RePal v0.6.13) -- s145: LING'ER FOUND + REUNION CUTSCENE; HELLWARDEN KING (镇狱明王) CONFRONTATION, STOPPED IN DIALOG BEFORE THE FIGHT
- Game RUNNING on 9999 (HEADLESS), s145 Dragon Pillar Pool, mode DIALOG (Hellwarden King vs Li, tick ~759801). Saving is refused in dialog mode, so the newest save is BEFORE the trigger: `agent_play_ch3_s98_145b.json` (s145 (960,480), explore). Others: s98_a (8F start), s98_pre145 (8F by exit 2955). Replays ch3_s98_a/b + ch3_s98_c_preboss.repal (exported IN the dialog, tick 759798).
- PARTY NOW Li + Zhao Ling'er (427 HP / 313 MP at the cutscene) + Yueru. duo.py is a 2-hero driver: check it handles 3 heroes (Ling'er heals 297/300) before the boss.
- How s145 opened (已验证): s97's walks treated minimap '?' (occluded) cells as walls. They are walkable: /tmp/s98/fw2.py (frontier walk with '?' = walkable) took s145 from 783 to 1468 reachable cells and hit a story trigger at ~(1584,408) (NE part of the pool). LESSON: '?' on the minimap = occluded by sprites (pillars), NOT blocked. Walk them.
- Cutscene lines (s145/s169-171 t758407-759800): Ling'er as snake woman, Li remembers Xianling Isle, Yueru "From now on, we're sisters!", then Hellwarden King: "Insolent fools!! You dare free an imprisoned demon?" (t759788). Fight expected right after the dialog (猜测).
- 8F monsters (已验证): talk 2958/2960/2961/2962 -> battle; 2970 -> nothing; none talked. ~20 fights won, 0 losses. Pillar `search` x92 in s145: nothing. Heavenly Tome #290 NOT used (the trigger came first).
- NEXT: NEED_LAOXING decision on the boss (supplies plan). Do not use pal.py while in dialog (it advanced one line by itself); use raw socket `look`/`next`.
- Supplies: Li L35 809/809 HP 547/549 MP, Yueru L34 815/815 425/425, Ling'er 427/? HP 313 MP (cutscene). Meng Po 1, Vajra 0, Incense 2, Lantern 2, Peach 3, Guanyin 4, Holy Spirit 3. No shop.
- Standing instructions: goto DISABLED; NO loads without OK; whole-map interact rule; taiji = teleporter; CAREFUL in s145; dlgrec for dialogue; normal fights NOBUFF=1 duo.py; boss/story fight: replay-export + save BEFORE, then STOP with NEED_LAOXING, also after 3 losses; replay-export by hand (headless); find it yourselves, no hints; headless fast on weekdays; few screenshots; wrap ~120k ctx; branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

## Session 97 state (2026-12-18, headless, fast, RePal v0.6.13) -- s145 POOL WALKED: CLOSED POCKET; 8F FULLY WALKED
- Game RUNNING on 9999 (HEADLESS), s168 8F (1216,480) by zombie 2972. Save `agent_play_ch3_s97_stop.json`. Others: s97_a (s145 start), s97_pre2473 (s145 by exit 2473), s97_8f_chest, s97_8f_zombie. Replays ch3_s97_a/b/c.repal.
- s145 Dragon Pillar Pool (已验证, single steps + stitched minimap tools/maps/mm_145_s97.json): ~740 reachable cells, NO fights, NO events except exit 2473 @(512,1184) = SE tip of the arrival causeway -> back to 8F (1280,704) (stepped on it). Big sword pillars (some chained) stand on the platforms; you can squeeze past some with single nw/ne steps. UNREACHED: walkways running NE behind the pillars at ~(1040,552) and ~(1248,656)/(1264,664) (seen on screen, every ne/e/n step blocked) and a higher platform N of (1104,584). 猜测: they belong to another entry into s145 or need a story trigger.
- 8F (已验证): frontier walk (tools/scratch_s97/fl.py: nearest-frontier BFS on the stitched minimap, single steps, exits fenced) -> 1144 cells, frontier empty. Only exit seen: 2955 (-> s145). Chests: 2978 Trial Fruit x3 (used on Li: MAG 337->346), 2976 Twin Dragon Swords #181 (ATK+62 DEF+9 AGI+9, double strike; Yueru CANNOT equip, Li keeps Seven-Star Sword; 猜测 Ling'er's), 2977 Meng Po Soup. Event ids never seen: 2950-54, 2975, 3004+. Wandering monsters on the map: pale zombies (npc) 2959/62/68/72, headless 2956/63/65/69/71, flames, bats, blobs. `talk 2972` from the next cell: nothing happened. No down-stairs event seen on 8F (arrival (448,848)).
- NEXT ideas: talk to every zombie/headless/flame on 8F (save first; may fight); `search` next to the s145 chained pillars and on the s145 platforms; walk the s145 pillar squeezes with single e/n/w/s steps; re-check 7F for other ways up (unseen 7F ids 2688-90).
- Supplies: Li L34 769/795 HP 539/540 MP, Yueru L34 794/813 425/425. Meng Po 1 (new), Vajra 0, Incense 2, Lantern 2, Peach 3, Guanyin 4, Holy Spirit 3 (items not used by me; duo.py heals with magic). No shop.
- Losses s97: 0 (~10 fights on 8F, duo.py NOBUFF).
- Standing instructions: goto DISABLED; NO loads without OK; whole-map interact rule; taiji = teleporter (step on centre); CAREFUL in s145 (no edgeprobe/dfs/nav auto-walk there; manual steps, look after each; save + replay-export before any exit/talk/odd object); record dialogue with dlgrec; normal fights NOBUFF=1 duo.py; boss/story fight: replay-export + save BEFORE, then STOP with NEED_LAOXING (main agent plans supplies with 老邢), also after 3 losses; headless writes no auto replays: replay-export by hand at every milestone; find it yourselves, no hints; headless fast on weekdays; few screenshots; wrap ~120k ctx; branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

