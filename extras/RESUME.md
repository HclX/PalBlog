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

## Session 145 state (2026-12-24, headless, RePal v0.6.18 + packs_v11) -- 10-YEARS-AGO ARC DONE: wooden sword -> 水灵珠, Li wakes in the Nüwa temple in Dali (a month later)
- Game RUNNING headless: save `agent_play_ch3_s145_stop.json` (= _b; s203 大理城·女娲神殿大堂 (1168,760); party 李逍遥 L67 + 阿奴 L48). Save _a (s257 after buying the 木剑). Replay ch3_s145_a.repal. Shot shots/s145_back.png.
- Story (已验证): bought 木剑 #166 (50 文) from 木匠 4650 in s257; in s247 `talk 4578` -> boy 「木剑呢？」 李逍遥「瞧∼这不是拿来了？」 小孩「好∼交换！」 -> 得到水灵珠 #265 (equip/use, 合体法术 风雪冰天, 避水率+50%). Cutscene -> present: s203 女娲神殿大堂, 阿奴 praying 「娘娘啊．．阿奴诚心向您乞求」; 李逍遥「咦∼我回来了吗？」; 阿奴「小凤凰孵出来了」 -> 得到金凤凰蛋壳 #275 (药材); 「你一失踪就是一个月」. 阿奴 rejoins the party. 巫后 is gone (stayed in the past).
- NEXT: bring the medicines (火眼麒麟角 #276 + 金凤凰蛋壳 #275) to Ling'er at the Holy Aunt's house s174 (Dali); talk to everyone in Dali on the way. Re-check party equipment (阿奴 L48 back after a month; 水灵珠 can be equipped).
- Map notes (已验证): s254 dock -> carpenter: from the arrival (288,1632) alternate `ne 1`/`nw 1` up the x=288..304 column to (304,1416), then `ne 1` x8 -> (416,1344) enters s257 (672,880); in s257 `ne 6` then `talk 4650`, `buy 0 1`. Back: `sw 8` x3 -> s254 (272,1400); se1/sw1 alternation down to (304,1608), `sw 9` -> s248. Shops: `buy <idx> <qty>` while the shop menu is open (pal.py -m shows idx).
- Supplies: 李逍遥 1008/1008 HP, 998/1010 MP; 阿奴 761/761 HP, 613/630 MP. Items: 蜂王蜜 21, 蟠果 2, 龙涎草 3, 灵山仙芝 1, 天仙玉露 1, 灵葫仙丹 1, 圣灵符 1, 观音符 3, 傀儡虫 5, 止血草 12, 鼠儿果 14. Cash 34.5k. Dali shops are nearby (present day). Revive: 阿奴's skills (check status).
- Standing instructions (carry on): 老邢 "token大放送，不用省，不用问，也不用等": keep playing until the game is beaten, don't stop to ask; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups by the player (main agent may pass approved hints/scouted routes); open EVERY chest; heal after EVERY fight; before any boss full HP/MP + fresh save; verify position with look; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; save/replay-export take RELATIVE names; hidden 1-cell edge paths: use edgeprobe when a map looks closed.

## Session 144 state (2026-12-24, headless, RePal v0.6.18 + packs_v11) -- handkerchief delivered (灵月宫主 takes Ling'er to 仙灵岛); now: trade young Li a 木剑 for his marble
- Game RUNNING headless: save `agent_play_ch3_s144_stop.json` (s247 十年前·十里坡山顶 (1120,1648), next to young Li 4578 and his toy chest 4576; Li L67 ALONE). Saves _a (s248), _b (s254 dock arrival), _c (after the handkerchief scene), _d (s247 after the chest talk). Replays ch3_s144_a/b.repal. Shots shots/s144_s254.png, s144_aunt.png, s144_253d.png.
- Story (已验证, dlgrec): s254 十年前·盛渔村码头: `use 292` next to 船商 4640 -> he is 灵月宫主 (水月宫); Li leads her to the temple; she heals 姥姥, takes young 灵儿 as her pupil (「水月宫的法术是用来救人，而非与人争斗的」), leaves by boat to 仙灵岛. Li asks about time travel: 「有一种法术叫回魂仙梦，可以使人在梦中看到过去」「当做梦的人在梦中满足他心底的愿望时，自然而然就会回到现实中了」. Then 李大娘 4645 appears at the dock: 「请问你有没有看到我家的小李子啊？」 (talking to her again gives nothing). The temple is now empty. s247: girl 秀兰 4577 「大娘叫我来找李家哥哥」. Chest 4576 at about (1152,1632) in s247: 「箱中有若干童玩」 -> boy 4578 (young Li) 「那是我爹给我的！」 He will swap his marble (珠子) for a sword: 李逍遥「我给你一把木剑」 小孩「可以∼只要是剑就行了」.
- NEXT: buy 木剑 (50 文) from the 木匠 4650 in s257 十年前·盛渔村木匠铺 (door 4636 in the NW part of s254, about (272,1416) ne), go back to the boy 4578 in s247, give/use the 木剑 (try talk, then `use <id>` next to him). Then follow the story (probably take him home to 李大娘 at the dock, or the dream ends).
- Maps (已验证): s248 -> s254 dock: a hidden 1-cell path at the EAST edge, (1632,1136) ne -> (1648,1128) -> exit 4579 (1712,1128) -> s254 (240,1640); found by edgeprobe (/tmp/ep248). s254 -> s248: exit 4635 (192,1680), wide trigger (sw from (352,1632)). In s254 walk the dock path with `ne 8` x5 from (240,1640) to (880,1320), then se to the merchant. s248 (1264,968) ne -> s253 王小虎家 (688,1640): 老王 4632 + 王婶 4633 with baby 小虎 (flavour). 4583/4584 also go into s253 (来福伯 only). s251/s252 inn rooms are all empty. s248 has an old farmer 4585 at (1344,1168) (main agent's scout; not talked to yet). Route s248 -> s250: `s144/uwalk.py /tmp/u248/seen_248.json 320 1184` then nw1 nw2 nw2. s250: `s143/seenwalk2.py seen_250.json 208 184` then nw 2 -> s247; s247 -> s250: `seenwalk2.py /tmp/ep247/seen_247.json 1488 920` (copy kept in tools/s143/seen_247.json) then se1 se2; s250 -> s248: `seenwalk2.py /tmp/ep250/seen_250.json 1824 1904` then se 2.
- Tools new (PalBlog extras/tools/s144): uwalk.py SEEN X Y [secs] (Dijkstra on the 1-step grid, unseen cells cost 4, re-plans every step; works where seenwalk2 jams), sweep.py SEEN [secs] (visit a waypoint per 256x160 block, print new events; drop cells next to exits first or it walks out).
- Supplies: 李逍遥 1008/1008 HP, 1001/1010 MP (no fights this session). Items unchanged: 灵山仙芝 1, 龙涎草 3, 天仙玉露 1, 灵葫仙丹 1, 蜂王蜜 5, 蟠果 2, 傀儡虫 5, 驱魔香 4, 鼠儿果 14. Cash 34.6k. Shop: 木匠 s257 (木剑/籐甲/木鞋/草鞋/皮帽/发饰, low level). No revive.
- Standing instructions (carry on): 老邢 "token大放送，不用省，不用问，也不用等": keep playing until the game is beaten, don't stop to ask; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups by the player (main agent may pass approved hints/scouted routes); open EVERY chest; heal after EVERY fight; before any boss full HP/MP + fresh save; verify position with look; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; report CHAPTER_END when the 10-years-ago arc completes. 老邢's hint (used): 小李子 is on the back hill near the temple (yes: s247 by the chest).

