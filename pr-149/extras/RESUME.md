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

## Session 126 state (2026-12-23, headless, RePal v0.6.16) -- FOUND SONG HEWEN (s190 far east), entered s181 Tree Demon Trail
- Game RUNNING: save `agent_play_ch3_s126_stop.json` (s181 Tree Demon Trail (1456,1832), just arrived via s190 exit 3371 (~(1700,700))). Saves _a (s190 start, healed), _b (s190 (1680,872) before Song), _c (after Song). Replays ch3_s126_a/b.repal.gz. Shots shots/s126_songhewen.png, s126_stop.png. Walk log s126_walk_log.txt. Party Li L39 + A-Nu L31.
- s190 route east (已验证): (352,624) ne9 ne9 ne6 ne3 -> (736,432) se9 -> (880,504) ne9 ne4 -> (1088,400) se18 -> (1328,520); then the corridor zigzags se/sw/se to (1680,872), ne -> Song Hewen 3373 (~(1840,790)). Exit 3371 nw14 of (1824,800) -> s181. seen_190.json (tools) = union of all sweeps.
- Song Hewen story (s190 t42073-42132): he only wanted to take A-Tao away; met the "Wood Taoist" outside the grove, who used him to get in for the Longevity Gourd. "Please be very careful of the golden bell in his hand! The Wood Taoist can cast powerful spells with it." -> boss ahead: try Cloud-Stealing Hand 377 for the bell, coop Mountain God, heal early.
- Chests: 3394 (east, ~(1328,600)) gave Spirit Gu. Still unopened: 3395 (928,832), 3397 (720,600: `talk 3397` walks you back west, unreachable from the north path), 3398 (1088,1056), 3393 (272,1144). Side loot only.
- Fights: all s190 groups now easy at full HP (Fox Spirit+Crimson Venom+Peony Spirit won at full HP; Black-Robe Cultist x1-2 easy). Heal after every fight: tools/heal.py = Li field `magic 299 <idx> 0` (500 HP/40 MP) or `magic 296 <idx> 0` (75 HP/6 MP) until full; party[] in the `look` JSON has hp/max_hp.
- Next: explore s181 (unknown, exit 3131 se18 probably back), find the Wood Taoist, heal + save new name before the boss, rescue the village elder.
- Supplies: Li 1024/1024 (100%), 731/770; A-Nu 527/527 (100%), 418/447. Guanyin 3, Royal Jelly 2, Mystic Gourd Pill 1, Salted Pork 1, Roast Pork 2, Soul-Ransom Lantern 2, Cleansing 1, Clear Mind 1, Heavenly Jade Dew 1, Puppet Bug 13, Spirit Gu 2. No restock (Li's field heals are the restock: MP is the limit).
- Standing instructions: unchanged (hand-walk, ONE load at session start only, others need 老邢's OK (NEED_LAOXING); end with `quit` then kill -TERM $(pgrep -x repal), never -9/pgrep -f; branch agent-s<N> off fresh origin/main + PR; wrap ~120k ctx; `next` never `continue` after victory; headless fast; check both HP after EVERY battle; verify position with look after each move batch, screenshot leads before acting; auto replay flushes on TERM: check mtimes; 老邢 2026-12-23: chain sessions until the game is beaten). Walkthrough hint: tree hole at upper right of village entrance -> mountain top, rope bridge -> Miao stronghold Dali.

## Session 125 state (2026-12-23, headless, RePal v0.6.16) -- s190 "Song Hewen's Home" is a BIG woods maze, not a dead end; pushed north to y384
- Game RUNNING: save `agent_play_ch3_s125_stop.json` (s190 (320,640), NW part of the woods), replay ch3_s125_a.repal.gz, shots/s125_stop.png. Walk/dialogue log s125_walk_log.txt. Party Li L39 + A-Nu L31.
- s175 villagers re-talked (lines unchanged, A-Tao now: "Young Master Song... he isn't a bad person at heart. He must have been forced into this."). Nothing new in s175.
- s190 (door 3048 at s175 (208,1576), arrive (928,1872)): S124 called it a dead end; WRONG. From the entry corridor (720,1768) the woods open in all 4 directions. dfs TRYALL (NOFIGHT loop /tmp/dl.sh style: dfs, then PAL_FIGHT=1 pal.py "wait 1" on battle) swept 772 cells x192..1376 y384..1800, done=False. Jumps: (256,1168)se->(336,1176), (256,656)se->(336,664), (832,1264)sw->(784,1304). NE branch: from (736,1008) `se 9` to (864,1072) opened the north part.
- Wandering enemies are on the map (floating skull = Black-Robe Cultist x1-3, gnarled stump = tree demons, blue flame = Pineapple Imp, wasp = bees); touching them starts a fight. Black-Robe Cultists = the "demon Taoists": story path.
- Chests opened: 3392, 3396 (Puppet Bug each). Unopened: 3395 (928,832), 3397 (720,600), 3398 (1088,1056), 3393 (272,1144). Stump 3383 near (300,630) = Fox Spirit+Crimson Venom+Peony Spirit: LOST twice (A-Nu entered with 76 HP), fled 3rd time. Heal BEFORE touching it.
- Next: heal up (Li 296 heals little; use items), RESUME dfs north/east from y384 (seen_190.json in tools), open chests, find Song Hewen's house / the demon Taoists.
- Supplies: Li 577/1010 HP, 739/760 MP; A-Nu 351/527, 426/447. Guanyin 3, Wound Salve 0, Royal Jelly 1, Mystic Gourd Pill 1, Salted Pork 1, Roast Pork 2, Soul-Ransom Lantern 2, Cleansing 1, Clear Mind 1, Puppet Bug 13. No restock.
- Standing instructions: unchanged (hand-walk, NO loads, end with `quit` then kill -TERM $(pgrep -x repal), never -9/pgrep -f; branch agent-s<N> off fresh origin/main + PR; wrap ~120k ctx; `next` never `continue` after victory; headless fast; main agent scouts mazes in isolated instance if >30 min; 老邢 2026-12-23: chain sessions until the game is beaten). Walkthrough hint: tree hole at upper right of village entrance -> mountain top, rope bridge -> Miao stronghold Dali.

## Session 124 state (2026-12-23, headless, RePal v0.6.16) -- left s189 via scouted route; in Taoyuan village s175, tree hole NOT found yet
- Game RUNNING: save `agent_play_ch3_s124_stop.json` (s175 (1536,1456), east band), replay ch3_s124_a.repal.gz, shots/s124_stop.png. Walk log s124_walk_log.txt. Party Li L39 + A-Nu L30.
- s189 route (blog/s189_route_to_exit.txt, 818 steps) followed with tools/routefollow.py (needs ABSOLUTE route path; auto-fights; arrived (1792,704), `ne 1` -> s180 west part (224,1280)). s180 west: dfs + goalwalk to (1008,600); tree event 3114 (912,488) -> s175 Taoyuan village (arrive 1408,1648); s175 exit 3047 (1472,1696) -> back to s180 (928,512). Chest 3130 s180 (704,832): Nuwa Stone. Realgar from fight.
- s175 (dfs done=True, 1293 cells x160..1648 y1016..1808, seen_175.json): villagers hostile ("Who are you? Don't come in!"); story: village elder dragged off by "demon Taoists", A-Tao (3063) "Please bring my father back! don't be hard on Young Master Song"; Woman A "are you two strong enough to beat that gang of demon Taoists?"; Song Hewen's home s190 (door 3048 near (160,1552), only exit back to (256,1600)); houses s191 (3042 (576,1472) <-> s191 (1376,1328); 3044 (1056,1536) <-> s191 (1472,496); both EMPTY, dead ends). Untried exits: 3043 (960,1200), 3045 (768,1040), 3046 (1344,1392) (probably more s191 houses). NO tree hole found by dfs TRYALL; goalwalk/dfs wander into door 3048 (avoid (160,1552) area). Next: look at the s175 east band (1500..1648,1300..1500) and north (y1016..1200) by hand with screenshots; try exits 3043/3045/3046; also s180 around 3114/3122 (996,610) NE; talk A-Tao again after others.
- Supplies: Li 892/991 HP, 746/746 MP; A-Nu 386/511, 427/432. Guanyin 4, Cleansing 1, Clear Mind 1, Soul-Reviving Incense 2. No restock.
- Tool notes: dfs moves in 2-step lattices (seen_N.json has mixed 1/2-step cells); /tmp/bfswalk.py style BFS over seen_N.json works for walking back to known cells (not saved to repo).
- Standing instructions: unchanged from S123 (hand-walk, NO loads, end with `quit` then kill -TERM $(pgrep -x repal), never -9/pgrep -f; branch agent-s<N> off fresh origin/main + PR; wrap ~120k ctx; `next` never `continue` after victory; headless fast; main agent scouts mazes in isolated instance if >30 min). Walkthrough hint: tree hole at upper right of Taoyuan village entrance -> mountain top, rope bridge -> Miao stronghold Dali; Qilin Cave guards -> A-Nu's mother (chief) -> A-Nu sent out of meeting, guard catches Black Miao soldier, A-Nu orders other guard away, enter Qilin Cave.

