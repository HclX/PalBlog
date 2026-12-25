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

## Session 143 state (2026-12-24, headless, RePal v0.6.18 + packs_v11) -- OUT OF THE SEWER (Empress Wu sacrificed herself), phoenix -> 十里坡 10 years ago, handkerchief quest; now in 十年前·盛渔村
- Game RUNNING headless: save `agent_play_ch3_s143_stop.json` (s248 十年前·盛渔村 (1248,624), right outside the inn door 4581; party: 李逍遥 L67 ALONE). Saves _a (s232 after the sewer), _b/_c (s249 temple, handkerchief), _d (s250 arrival), _e (s248 arrival). Replays ch3_s143_a/b/c.repal. Shots shots/s143_s232.png (petrified snake + phoenix), s143_s247.png, s143_s249.png, s143_s248.png.
- Story (已验证): s231 exit cutscene: 巫后 stays behind to fight the snake ("日后∼如果你遇到我的女儿…"), leaves the party; s232 snake petrified; talk phoenix 4348 -> s247 十里坡山顶; s249 山神庙: boy 4592 (young Li, 猜测), little girl 4591 (young Ling'er, casts 火来), 老妇人 4589 (姥姥, sprained ankle) gives 凤纹手绢 #292 and asks: 「请你拿著这条手绢到港口边…」 (rest of the line not read; 猜测: the harbor of 盛渔村). Using #292 = 无任何效果. Light pillar 4593 in the temple: stepping on it / search = nothing (search hits the girl).
- Maps (已验证): s247 exit to s250 is a 1-cell trail at the EAST edge: (1488,920) se (1504,928) se. s250 exit to s248 is at the far SE corner (1824,1904) se (1840,1912). Both missed by dfs ("done"), found by tools/edgeprobe.py via tools/s143/eploop.sh. s250 has bees/trash fights every few steps (trivial at L67). s250 -> s247 exit 4595 (160,144) has a wide trigger: keep probes out with BOX=330,210,5000,5000.
- s248 十年前·盛渔村: washerwomen 4586/4587 (gossip about 小李子), inn exit 4581 (1264,600) -> s251 客栈: young 丁香兰 4622 「因为李家哥哥不见了」. dfs over s248 says done at 1110 cells x400..1728 y400..1400 (likely incomplete again). Harbor NOT found yet.
- NEXT: find the harbor (港口) in s248: run edgeprobe (tools/s143/eploop.sh with a fresh scratch dir holding seen_u.json = seen_248.json; pre-mark the inn door and the s250 exit (352,1184)-area cells as tested), look at the water edges by screenshot, talk to everyone; deliver 凤纹手绢. Then whatever brings Li back to the present (Ling'er at the Holy Aunt's house s174, Flame Qilin Horn). Report CHAPTER_END when the 10-years-ago arc completes.
- Tools new (PalBlog extras/tools/s143): reroute.py (route from scout BFS edges), go231.sh, seenwalk2.py SEEN.json X Y (walk over dfs seen cells, 1/2-unit strides, fights trash, scene guard; seen file must be the CURRENT scene's), eploop.sh DIR N (edgeprobe + fights; BOX env).
- Supplies: 李逍遥 1008/1008 HP, 1001/1010 MP. Items: 灵山仙芝 1, 龙涎草 3, 天仙玉露 1, 灵葫仙丹 1, 蜂王蜜 5, 蟠果 2, 傀儡虫 5, 驱魔香 4 (does NOT stop the on-map bees), 鼠儿果 14. Cash 34.6k. No shop seen in the past yet. Only Wu's 302 could revive and she is gone: Li alone, no revive.
- Standing instructions (carry on): 老邢 "token大放送，不用省，不用问，也不用等": keep playing until the game is beaten, be exhaustive, don't stop to ask; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups by the player (main agent may pass approved hints/scouted routes); open EVERY chest (cheap ones); heal after EVERY fight; before any boss full HP/MP + fresh save; verify position with look; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; save/replay-export take RELATIVE file names; branch agent-s<N> off origin/main + PR; wrap ~200k ctx; never `pal.py -f` in loops; 3-losses brake per fight; 酒神 370 needs wine (none). After the past arc: return to Ling'er at the Holy Aunt's house s174 with the Flame Qilin Horn.

## Session 142 state (2026-12-24, headless, RePal v0.6.18 + packs_v11) -- OUT OF s233, now in s231 十年前·地下水道深处 (deep sewer); exit not found yet, the snake chases everywhere
- Game RUNNING headless: save `agent_play_ch3_s142_stop.json` (s231 (624,712); party 巫后 L61 + 李逍遥 L67). Saves _b (s231 arrival, after the arrival fight), _c, _d. Replays ch3_s142_a/b/c.repal. Shots shots/s142_s231.png, s142_snake_chase.png.
- s233 -> s231 done (已验证): 1 snake fight at (1200,216), sw 6, then routefollow.py over blog/s233_route_to_exit.txt (1 more fight on the way), exit 4349 ne -> s231 (320,368). A snake fight starts on arrival (unavoidable).
- s231 (已验证): diagonal 2-wide ledge corridors over black water, many dead ends. Events: 4311 exit at nw of the start (320,368) (猜测: back to s233, not tried); 4312 = the snake (moves, follows the party, catches it every few steps; after a fight it sits next to you, walk away in LONG strides like `ne 9`, dfs backtracking walks into it); golden carps 4325-4346 decor. Chests taken: 4317 雪蛤蟆, 4318 金蚕王, 4320 银杏子, 4321 八仙石, 4323 傀儡虫, 4324 女娲石. NOT taken: 4319 (1568,1024) on a ledge not reached; 4322 (1024,640) ledge (reach via nw from (1136,744) area?).
- Explored (by hand + dfs): x176..1744, y152..1776. Not explored: EAST of x~1616 and the far SE. Untried branches: (1552,1336) ne 9; (1408,1408) ne 9; (1648,712) ne 2; (1744,760) ne 3; (1104,1400) ne 2; (848,1592) ne 2. Hand route to the south half: (1072,424) se 9 x4 -> (1648,712) se 6 -> (1744,760) sw 10 x2 -> (1424,920) sw 10 -> (1264,1000) ... (1264,1192) se 9 x2 -> (1552,1336).
- dfs.py is weak here: every snake catch + retry changes the position, so RESUME is refused and the stack is lost; `done=True` then only means "no unseen neighbour HERE". seen_231.json was reset mid-session (now ~240 cells only). Suggestion: main agent scouts s231 in an isolated copy (as for s233) and writes a route to the exit.
- Snake fights (each catch = separate fight, main agent ruling): ~25 fought this session, all eventually won; 3 encounters needed retries (max 3 attempts each). Losses came from Wu being one-shot (~800 dmg) with no revive left. Policy that wins: blog/tools/s142/snake.py (Li T0 True Qi Shield 310 on Wu, then Li Sword God 363; Wu Thunder God 320, self-heal 299 <75%, revive 302; Li 299 on Wu <70%). Helpers s142/st.sh "cmd"... (move + auto-fight + heal + look) and s142/explore.sh <scene> <box> <n> (dfs loop).
- KEY FACT (已验证): Li's 酒神 370 now fails with 「酒不足，无法召唤酒神」 = it needs wine in the bag; costs 1 MP but does nothing without wine. 女娲石 #113 is NOT a revive (Max DEF+3); RESUME s141 was wrong. 赎魂灯 #96 used up. Revives left: only Wu's 302. 傀儡虫 ok.
- Supplies: 巫后 981/981 HP 634/934 MP; 李逍遥 1003/1003 HP 695/1010 MP (MP refills a lot on level-ups; we gained ~12 levels from snake exp 3050/fight). Items: 灵山仙芝 ~4 (MP+260), 龙涎草 3, 天仙玉露 1, 灵葫仙丹 1, 蜂王蜜 ~5, 傀儡虫 ~15, 女娲石 3. No shop in the past. Cash 32.3k.
- Standing instructions (carry on): 老邢 "token大放送，不用省，不用问，也不用等": keep playing until the game is beaten, be exhaustive; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups by the player (main agent may pass approved hints/scouted routes); open EVERY chest (cheap ones); heal after EVERY fight; before any boss full HP/MP + fresh save; verify position with look; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; save/replay-export take RELATIVE file names (absolute = path_forbidden); branch agent-s<N> off origin/main + PR; wrap ~200k ctx; never `pal.py -f` in loops; the 3-losses brake applies per catch (each snake catch is a separate fight); report CHAPTER_END when the 10-years-ago arc completes. After the past arc: return to Ling'er at the Holy Aunt's house s174 with the Flame Qilin Horn.

