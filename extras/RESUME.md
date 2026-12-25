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

## Session 141 state (2026-12-24, headless, RePal v0.6.18 + packs_v11) -- STAFF DELIVERED, Empress Wu joined; ESCAPING the sewer s233 (Eight-headed Snake keeps chasing)
- Game RUNNING headless: save `agent_play_ch3_s141_stop.json` (s233 十年前·地下水道(水魔兽) (1200,216), boss 4350 right next to us nw; party 巫后 L48 + 李逍遥 L54). Saves _a (s230 dungeon entrance), _d (s246 staff room), _f (s234 after delivering), _g (s233 arrival), _h/_i/_j (s233). Replays ch3_s141_a.repal, ch3_s141_b.repal (whole session). Shots shots/s141_dungeon_entrance.png, s141_staff_room.png, s141_staff.png, s141_empress_staff.png, s141_sewer.png.
- Route (已验证): s238 stairs (848,1544) ne -> s230 地牢入口 (336,696) (stepping nw/back at (336,680) returns to s238). s230 exits 4300/4301/4302/4303/4304 all go to s241 地牢一 (rooms + a corridor, nothing). Way on: the brown LIFT PLATE 4299 on the railed statue platform in s230 (1040,712): step off and back on -> cutscene -> s242 地牢二 (496,1464) (lift back = exit 4477 (464,1480)). dfs from the s230 ledges also falls into s242. s242 4478 (864,928) -> s243 地牢三 (Elder Shi 4484 talks by himself, password automatic; chests 700/2000/1000/5000/900 cash). s243 4483 (304,376) -> s244 地牢四. s244 door 4503 (752,632), entered from (736,672) ne/nw -> s246 地牢(天蛇杖): 取得天蛇杖 at 4564 (1504,640), no guardian. s246 4563 <-> s244 4504. s242 4479 (1184,928) -> s245 地牢五 = caged monsters (decor, gate 4543 does nothing), no chests found. s244 chests 4518/4519 = "一个空箱子"; 4520/4521 (256,1024)/(320,992) on a raised floor, not reached.
- Delivered: s228 talk to the cell gate 4269 -> s234 (escape) -> King + Cult Leader scene -> s233 sewer. BOSS 八头蛇 (Eight-headed Snake, 3050 exp): won 7 times (T0 Wu 梦蛇295 + Li 酒神370, then Wu 雷神320 / attacks), lost 4 times (its 地裂天崩 AoE; with in-game retry). It is immortal in water and RESPAWNS and chases: every time we walk near it, another fight.
- s233 layout (已验证): start room west (208-464, 312-448); corridor se then ne to the top corner (1232,168), then se to a DEAD END (1616,328) with chest 4353 (八仙石, taken). Branch at (608,512): sw 10 -> (448,592), then sw 2 + se to a ledge (592,696) (ne 2 open, abyss beside it) -> NOT explored yet. Unvisited: 深青色发亮人形剪影 4351 (512,464), golden carps 4358-4362 (decor?), chest 4354 (736,576) (from (608,512) se blocked).
- NEXT: heal to full, walk by hand (NOT dfs RESUME: its stack drags you back to the NE corridor into the boss) s233: from (1200,216) sw 10 / route back to (608,512) -> sw 10 -> sw 2 -> se 9 -> (592,696), explore ne/south. Check silhouette 4351. If the boss catches you: bt.py "magic 295" "magic 370 0" then fw.py. Revive with 女娲石 #113 (2 left) / 赎魂灯 #96 / Wu's 302.
- Supplies: 巫后 810/810 HP 589/790 MP; 李逍遥 1003/1003 HP 1000/1000 MP. 女娲石 2, 赎魂灯 1, 蜂王蜜 7, 观音符 3, 圣灵符 1, 灵山仙芝 6, 龙涎草 3, 天仙玉露 1, 灵葫仙丹 1, 蟠果 2, 鼠儿果 14, 傀儡虫 15. Wu's 299 heals 500 for 40 MP. Cash 31.1k. No shop in the past.
- Tools: dfs.py AVOID="x,y;..." (new); pal.choose role 3 = Empress Wu (299 heal / 308 cure / 320 Thunder God AoE). /tmp scripts are gone next session: a dialogue reader is easy (look -> print prompt -> next until explore).
- Standing instructions (carry on): 老邢 "token大放送，不用省，不用问，也不用等": keep playing until the game is beaten, be exhaustive; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups by the player (main agent may pass approved hints); open EVERY chest; heal after EVERY fight; before any boss full HP/MP + fresh save; verify position with look; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; replay-export takes a RELATIVE file name; branch agent-s<N> off origin/main + PR; wrap ~200k ctx; never use `pal.py -f` in loops (dumps full JSON: cost this session ~25k ctx); report CHAPTER_END when the 10-years-ago arc completes. After the past arc: return to Ling'er at the Holy Aunt's house s174 with the Flame Qilin Horn.

