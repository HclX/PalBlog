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

## Session 123 state (2026-12-23, headless, RePal v0.6.16) -- fog opened with Wind Spirit Pearl; now in s189 Hollow Tree Maze (1280,624), no exit found yet
- Game RUNNING: save `agent_play_ch3_s123_stop.json` (s189 (1280,624) NE tip, dead end), `_pre` (s189 before first fight). Replay ch3_s123_a.repal.gz, shots/s123_stop.png. Walk log s123_walk_log.txt. Party Li L38 + A-Nu L29.
- s178 `use 263` blows the fog away -> s180 Misty Trail; NE exit 3124 (1824,592) -> s189 Hollow Tree Maze (arrive 608,1920; its exit 3326 goes back). dfs TRYALL swept 422 cells x544..1600 y616..1136 (seen_189.json in blog/): NO exit. Dead ends: NE tip (1264,616), SW/NW ends. Untried: events 3343 stump (1056,928), 3349 mushroom (992,704), 3337 mushroom (1320,1068) (talk <id> walks to (1360,1048) then stops); east band tips near (1560..1600,880..900); lower rows y>1136. Hand-walk with screenshots; JUMPS exist ((1120,816)se->(1200,824)).
- Fights: dfs auto-fight lost to Rainbow Spider+Peony Spirit twice; use NOFIGHT=1 dfs loop + PAL_FIGHT=1 pal.py `wait 1` to fight, heal first (Li `magic 296 <target> 0`). Retry: next, yes.
- Supplies: Li 907/975 HP, 731/732 MP; A-Nu 459/495, 386/419. Guanyin 4, Cleansing 1, Clear Mind 1, Soul-Reviving Incense 2, Explosive Gu 1. No restock nearby.
- Standing instructions: unchanged from S122 (hand-walk, NO loads, end with `quit` then kill -TERM $(pgrep -x repal), never -9/pgrep -f; branch agent-s<N> off fresh origin/main + PR; wrap ~120k ctx; `next` never `continue` after victory; headless fast; main agent scouts mazes in isolated instance if >30 min). Walkthrough hint (main agent, 老邢 allowed once): peach forest tree hole at upper right of Taoyuan village entrance -> mountain top, rope bridge -> Miao stronghold Dali; Qilin Cave guards -> see A-Nu's mother (chief).

## Session 121 state (2026-12-23, headless, RePal v0.6.16) -- left s184 tree maze (route followed), walked to Dali South Gate (refuses strangers) and Misty Miao Forest (fog wall); STUCK on how to get into Dali
- Game: save `agent_play_ch3_s121_stop.json` (s178 迷雾苗疆森林 (1616,1672), fog wall at nw). Saves _a (s187 arrival), _b (s186), _c (Holy Aunt house), _d (s178 arrival). Replay ch3_s121_a.repal.gz. Shot shots/s121_stop.png, s121_m.png. Walk log s121_walk_log.txt.
- Done: s184 route to exit (179 steps, 3 trash fights, A-Nu L29) ok; chest at (752,1032) is EMPTY: A-Nu "Darn it... it's empty!" then Nuwa legend (five Spirit Pearls, Water Pearl is what A-Nu hunts for the drought; monster with it is "here" per her tracking, but not in this cave) (s184 t~134900). s187 route: from (384,1248) ne along passage (dfs) to (1424,920) then se 9 -> exit to s186 Crossroads (224,1408 arrival, hop-gapped pond: walk east bank (976,1432) se). s186 -> exit 3296 (reach via (1792,1072) sw5 ...) -> s176 -> s174: Granny talk = A-Nu is her youngest disciple; "You still have unfinished business, go see to it." Nothing else new there.
- Dali: s179 exit 3108 -> s202 South Gate; hand-walk/dfs TRYALL to (1408,432); at (1424,424) the soldiers loop "The chief has ordered that no strangers may pass into the city." and push the party back (every NPC says the same; fallen soldiers can't be talked to). Only way on in s202 is the gate bridge (3595 at (1568,384)).
- s178 Misty Miao Forest: only entrance cells (1600..1696,1664..1712); `nw` gives "A thick fog fills the forest. You can't go any farther." Untried: other directions at the fog edge, items (Wind talisman/pearl effect?), a different NPC trigger first.
- Open ideas: something unlocks Dali gate (A-Nu speaking? an item/flag from Holy Aunt?); main agent please scout s202 gate + s178 fog in an isolated copy. Also unexplored: s186 exit 3298 -> s192 Monkey Trail (known), s185 exit 3202.
- Supplies: Li 780/948 (82%), 715/716; A-Nu 429/495 (87%), 419/419. Guanyin 4, Holy Spirit ~1, Cleansing 1, Clear Mind 1, Meng Po's Soup 1, Soul-Reviving Incense 2. No restock nearby (Dali blocked).
- Standing instructions: unchanged from S120 (hand-walk, NO loads, end with `quit` then kill -TERM $(pgrep -x repal), never -9/pgrep -f; branch agent-s<N> off fresh origin/main + PR; wrap ~120k ctx; `next` never `continue` after victory; headless fast; main agent scouts mazes in isolated instance if >30 min). Party order now Li first.

## Session 120 state (2026-12-23, headless, RePal v0.6.16) -- s184 Hollow Tree Passage (from s188 exit 3321), stopped at west ledge (464,1896)
- Game: save `agent_play_ch3_s120_stop.json` (s184 (464,1896)); also _a (blog/agent_play_ch3_s120_a.json, before the cultist fights). Party A-Nu L28 + Li L38. Replay ch3_s120_a.repal.gz. Walk log s120_walk_log.txt. Shots shots/s120_stop.png, s120_d.png.
- s188 exits: 3321 (1248,1104) -> s184; the NE (1776,1080) and SW (320,1712) are dead ends (chests only). s184: 3165 (272,648) returns to s188. Path: bridge diagonal NE->SW, ends at west ledge (464,1896), dead end; explored by dfs (cells x464..1792 y1104..1896). The way on is NOT found: a lower platform is visible south of the ledge (tree-hole hop? hand-walk, `look` after each step, aim at holes) and a dark hole in the wall near (704,1728).
- KEY TACTIC: equip Earth Spirit Pearl #267 on A-Nu (idx0), Wind Spirit Pearl #263 on Li (idx1): `coop` = Mountain God ~1150 to ALL enemies, no MP, ~66 HP from A-Nu. Black-Robe Cultist x3 (Whirlwind AoE, ~1500 HP each, 3 tries lost with Myriad Swords/auto) die to 2 coops. pal.choose() now uses coop automatically for A-Nu on tough fights (PAL_COOP=0 disables). After a loss the retry dialog: `next` then `yes`.
- A-Nu skills in notes.md. Commands in battle resolve with ATB delay: after `magic`, `wait 3` a few times (tools /tmp-style act helper idea: print battle feed).
- Supplies: A-Nu 389/480, 404/410; Li 904/948, 715/716. Holy Spirit 0, Guanyin 4, Gold Sore/Elixirs as before. No restock nearby.
- Standing instructions: unchanged from S119 (hand-walk single moves in tree-hole maps, NO loads, end with `quit` then kill -TERM $(pgrep -x repal), never -9/pgrep -f; branch agent-s<N> off fresh origin/main + PR; wrap ~120k ctx; `next` never `continue` after a victory; headless fast; main agent scouts mazes in an isolated instance if stuck >30 min).

## Session 119 state (2026-12-23, headless, RePal v0.6.16) -- PHOENIX BEATEN (1st try), Wind Spirit Pearl got, A-Nu joined; now in s188 Sacred Wood - Forest Clearing
- Game: save `agent_play_ch3_s119_stop.json` (s188 神木林·林间空地 (720,1352)). Party: A-Nu L28 480/480 HP 410/410 MP + Li L37 903/903, 680/680. Saves also _prenest (s185 (320,272), before talk 3271) and _anu (s188 arrival (544,1440)). Replays ch3_s119_{a,b,c}.repal.gz. Walk log blog/s119_walk_log.txt. Shots blog/shots/s119_a_nest, s119_b_boss, s119_c_anu, s119_stop (HD), s119_d_small (A-Nu visible).
- Route: main agent's blog/s185_route_to_nest.txt followed by tmp_s119/follow.py (PAL_FIGHT=1 for trash): 已验证, arrived (320,272), 6 trash fights on the way.
- Boss 凤凰 (enemy 67, no flee), Li alone, WON first try: Li 万剑诀 346 hits 320-331/cast (~25 MP); Phoenix 狂风术 -130, physical -77, some 格挡 (blocked). ~10 casts total (MP 642->367) => Phoenix HP ~3000-3300 (猜测 from casts). Used all 3 Immortal Peach + 2 Holy Spirit (my loop healed at <45-50% HP).
- Lost: the post-boss dialogue (A-Nu arrives, egg) was skipped by a `continue` on the victory screen -> read it from replay ch3_s119_b/c. Lesson: after battle_victory use `next`/dlgrec, never `continue`.
- s188: arrival (544,1440); walked ne to (720,1352) (ne blocked). No events in view. Exits unknown: explore (sw 10 long run, se). Next: get out of Sacred Wood (s185 exit 3202 / s192 -> s186 Crossroads) toward Holy Aunt's house (s176 via s186 exit 3296), then Dali (Qilin horn).
- Supplies: Li 100%/100%, A-Nu 100%/100%. Guanyin 4, Holy Spirit 1, Cleansing 1, Clear Mind 1, Immortal Peach 0, Gold Sore 1, Ling-Hu Elixir 1, Royal Jelly 1, Restore-Spirit 3, Heavenly Dew 1. No restock (nearest: Dali / Miao villages).
- Standing instructions: hand-walk single moves, `look` after each, log `from -> cmd -> to`; NO loads; end with `quit` then kill -TERM $(pgrep -x repal) (never -9, never pgrep -f); branch agent-s<N> off fresh origin/main, PR; wrap ~120k ctx; heal + save NEW name before triggers; record key lines with scene+tick, HD shots at beats.

