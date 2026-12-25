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

## Session 147 state (2026-12-24, headless, RePal v0.6.18 + packs_v11) -- Nuwa temple cutscene done (Ling'er's mother's spirit); NEXT TRIGGER ("the altar") NOT FOUND
- Game RUNNING headless: save `agent_play_ch3_s147_stop.json` (s265 Dali - Nuwa Temple (Siege), hall stairs (1040,872); party 赵灵儿 L34 + 李逍遥 L69 + 阿奴 L50). Replay ch3_s147_a.repal. Helpers blog/s146/{to.sh,fl2.py,tk_all.sh (talk ids + next, prints STORY)}; blog/s147/ = dfs scratch.
- Story (已验证): route gate s259 -> plaza s260 (exit 4706 (512,912)) -> forecourt s263 (exit 4813 (1376,704)) -> temple s265 (arrive (288,1392); `ne 9` x6, nav 928 944, then `ne 4`,`ne 2`,`ne 3`,`se 2`,`ne 4` -> statue platform (1200,744)). Walking `se 2` there triggered s264 cutscene: 巫后 spirit to Ling'er: "carry on my last wish: dissolve the hatred between our two peoples with love"; Ling'er: "Let's go to the altar! I'll do as Mother did and cast the spell to pray to heaven for rain." After it White Miao Chief 4855 says new lines (Ling'er: "Leave everything to me. I will put an end to this war."). `search` on the platform = only "Statue of Empress Wu".
- The "altar" was NOT found. Checked (已验证, all dead ends/empty): temple s265 stair network (exits 4845-4854 are in-scene stair jumps; long ne corridor (1104..1552, 904..1144) is a dead-end ledge, dfs TRYALL closed); forecourt s263 NPCs; Chief's Hall s267 (outdoor path, fights, exit 4869 -> s271 chief chamber: empty, dfs not finished at 90 s); plaza exits 4707/4709/4714/4710 -> empty shop interiors s268; residential s269 exits 4895/4897 -> pawnshop interiors s270 (empty); s259 west end (160,480): bridge visible but sealed (exit 3594 gone in siege); exit 4660 -> normal s214 (known dead end). Not yet done: finish dfs of s271 (chamber), talk to plaza/gate/residential NPCs one by one (many are enemy sprites that fight), unseen siege scenes s261/s262/s266 (s266 ids 4865-4867 probably the altar; event ids 4842-4844 of s265 never seen: hidden trigger?).
- Ideas: s266 likely the altar scene, entrance unknown; try `search` in more places (hall cells, bridge), walk the s265 entrance bridge with `-f look` at every step to see ids 4842-4844, re-talk NPCs after each story step, Granny/Holy Aunt house s174, and the chamber s271 full sweep.
- Supplies: 灵儿 524/699 HP 639/639 MP; 李逍遥 906/1006, 997/1001; 阿奴 719/797, 653/653. Items unchanged (蜂王蜜 21, 蟠果 2, 龙涎草 3, ...). Cash 58k. Dali shops are closed (siege interiors empty).
- Standing instructions (carry on): autochain night, 老邢: keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; stop only with kill -TERM $(pgrep -x repal); never pkill -f/pgrep -f; goto disabled; heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look (reply shows the OLD position: look after each step); shell `sleep` > 110 s gets backgrounded.

## Session 146 state (2026-12-24, headless, RePal v0.6.18 + packs_v11) -- Ling'er's baby born, 36 puppet bugs delivered, Ling'er rejoined; Dali is under Black Miao attack
- Game RUNNING headless: save `agent_play_ch3_s146_stop.json` (s259 大理城·战后南门 (448,576); party 赵灵儿 L32 + 李逍遥 L68 + 阿奴 L49, all full). Saves _a.._e, replays ch3_s146_a/b.repal. Helper scripts blog/s146/ (fl2.py = pal.fight on current battle, to.sh X Y = nav+fight, cycle.sh).
- Story (已验证): s174 Granny asked for both medicines -> 阿奴 got the horn+shell, Li gave the 水灵珠 (got 风灵珠 #263 back as reward; 水灵珠 is still equipped on Li). 数月后: 女儿 李忆如 born. Granny's errand: 36 傀儡虫 from 试炼窟 (s214 3875 -> s215 -> s216 -> s217 -> s218 pits). Done (monsters drop them; 阿奴's 土灵珠 #267 `use` = teleport to cave start s215 (832,736), reusable; s215/s216/s217 now cleared). Granny: 「干的不错」; 灵儿 (L32) rejoins: 「我想去祭拜我娘亲」「走吧，我们到神殿去」. Then walking to Dali: s202 is now 大理城·战后南门 (s259): Black Miao soldiers attacked (battle with 苗枪卒/长鞭苗女 won), 白苗士兵 4688 「黑苗兵不知从哪突然冒出来的 大理城内外到处一片混乱」.
- NEXT: go to the Nuwa temple (s206 plaza -> s211 forecourt -> s203 hall; route from the gate: plaza exit (1472,448)/(352,1744) in s202/s206 coordinates, forecourt exit 3673 (512,912) in s206). Talk to everyone on the way (4689 dying soldier at the gate, 4663/4664 fainted soldiers).
- Route notes (已验证): s179 arrival (1744,1032): NEVER walk se along the bridge (exit 3108 bounces to s202); go `nw 10` then nav to (1696,1424) = s186. s202 -> s214 via 3596 (1376,864); s214 exit 3875 (352,880) = cave. nav.py does it all.
- Supplies: 灵儿 647/647 HP 598/618 MP; 李逍遥 1013/1013, 926/1000; 阿奴 777/777, 642/642. 蜂王蜜 21, 蟠果 2, 龙涎草 3, 灵山仙芝 1, 天仙玉露 1, 灵葫仙丹 1, 圣灵符 1, 观音符 3, 傀儡虫 0 (auto-fight consumed it). Cash 46k. Dali shops (s207/s209) nearby. No 引路蜂 left.
- Standing instructions (carry on): autochain night, 老邢: keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; stop only with kill -TERM $(pgrep -x repal); never pkill -f/pgrep -f; goto disabled; heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look; shell `sleep` > 110 s gets backgrounded: poll in short sleeps.

## Session 145 state (2026-12-24, headless, RePal v0.6.18 + packs_v11) -- 10-YEARS-AGO ARC DONE: wooden sword -> 水灵珠, Li wakes in the Nüwa temple in Dali (a month later)
- Game RUNNING headless: save `agent_play_ch3_s145_stop.json` (= _b; s203 大理城·女娲神殿大堂 (1168,760); party 李逍遥 L67 + 阿奴 L48). Save _a (s257 after buying the 木剑). Replay ch3_s145_a.repal. Shot shots/s145_back.png.
- Story (已验证): bought 木剑 #166 (50 文) from 木匠 4650 in s257; in s247 `talk 4578` -> boy 「木剑呢？」 李逍遥「瞧∼这不是拿来了？」 小孩「好∼交换！」 -> 得到水灵珠 #265 (equip/use, 合体法术 风雪冰天, 避水率+50%). Cutscene -> present: s203 女娲神殿大堂, 阿奴 praying 「娘娘啊．．阿奴诚心向您乞求」; 李逍遥「咦∼我回来了吗？」; 阿奴「小凤凰孵出来了」 -> 得到金凤凰蛋壳 #275 (药材); 「你一失踪就是一个月」. 阿奴 rejoins the party. 巫后 is gone (stayed in the past).
- NEXT: bring the medicines (火眼麒麟角 #276 + 金凤凰蛋壳 #275) to Ling'er at the Holy Aunt's house s174 (Dali); talk to everyone in Dali on the way. Re-check party equipment (阿奴 L48 back after a month; 水灵珠 can be equipped).
- Map notes (已验证): s254 dock -> carpenter: from the arrival (288,1632) alternate `ne 1`/`nw 1` up the x=288..304 column to (304,1416), then `ne 1` x8 -> (416,1344) enters s257 (672,880); in s257 `ne 6` then `talk 4650`, `buy 0 1`. Back: `sw 8` x3 -> s254 (272,1400); se1/sw1 alternation down to (304,1608), `sw 9` -> s248. Shops: `buy <idx> <qty>` while the shop menu is open (pal.py -m shows idx).
- Supplies: 李逍遥 1008/1008 HP, 998/1010 MP; 阿奴 761/761 HP, 613/630 MP. Items: 蜂王蜜 21, 蟠果 2, 龙涎草 3, 灵山仙芝 1, 天仙玉露 1, 灵葫仙丹 1, 圣灵符 1, 观音符 3, 傀儡虫 5, 止血草 12, 鼠儿果 14. Cash 34.5k. Dali shops are nearby (present day). Revive: 阿奴's skills (check status).
- Standing instructions (carry on): 老邢 "token大放送，不用省，不用问，也不用等": keep playing until the game is beaten, don't stop to ask; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups by the player (main agent may pass approved hints/scouted routes); open EVERY chest; heal after EVERY fight; before any boss full HP/MP + fresh save; verify position with look; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; save/replay-export take RELATIVE names; hidden 1-cell edge paths: use edgeprobe when a map looks closed.

