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

## Session 133 state (2026-12-23, headless, RePal v0.6.16) -- s184 fully swept (4 more chests, Gu-Brewing Vessel), s188 swept, item tests at s214 soldiers: NOTHING unlocked Dali
- Game RUNNING: save `agent_play_ch3_s133_stop.json` (s202 Dali South Gate (1408,432), in front of the gate guards). Save _a (s214 arrival (736,176)). Replays ch3_s133_a/b.repal.gz (export is already gzip, copied as-is). Shots shots/s133_214_soldiers.png, s133_187_plate.png. Log blog/s133_walk_log.txt (every reply verbatim with tick). Tools/data in blog/s133/: seen_184.json (1017 cells, the WHOLE reachable s184 incl. the top part), seen_188.json (1028), ev_*.json, s133_cmd.py (send commands, log replies + dialog pages), dfsloop.sh (now takes the scene id as $3).
- 已验证 s184 (fresh dfs NOFIGHT + fw.py, done=True, x304..1680 y200..1896): 4 more never-opened chests: 3188 (1168,824) Spirit Gourd Elixir (= Mystic Gourd Pill #111), 3186 (992,192) Gu-Brewing Vessel #268 ("Brews Snake, Scorpion, Toad, Spider, and Centipede Eggs into potent Gu"), 3187 (1056,224) Repel Incense, 3190 (1296,1352) Guide Bee. Chest 3189 (1088,704) is NOT reachable: talk walks to (1088,864) right below it (wall between), probes ne/se/nw from the upper path and the right region found no way. s184 top-left exit 3165 (from (304,632) `sw`) -> s188 (1216,1136).
- 已验证 s188 Sacred Wood - Clearing: dfs 1028 cells done=True + viewport scan: only 2 events: exit 3321 (-> s184 (320,624)) and mushrooms 3325 ("Gathered Mystic Lingzhi!"). No chests (S120's "NE/SW chests" note was wrong), no other exit. Dead end.
- 已验证 s178 can't be entered: s186 3299 -> s180 (1664,1696); s180 3113 (se 4) -> back to s186 (1216,1120).
- 已验证 s214 (t882968-883093, at (1504,624)): `use 268` = "A Gu has been brewed..." (Spider Egg -1, Gu #148 +1), no reaction from anyone. Used with no effect (all plain `[use]`, no dialog): 87, 116, 120, 90, 88, 91, 130, 136 (HP +122), 127, 128, 126, 129, 140, 141, 159, 255, 84, 77; 152 Puppet Bug = item_refused. Soldiers 3877/3878 and scorpions 3881/3882: still "Please don't linger here and get in the way of our mission." (talk works from (1504,624); there is no other side to stand on). Golden Silkworm King #150 NOT used (main agent: don't eat it).
- 已验证 after s214: s202 gate 3597/3599/3604/3598/3601/3603 all "The chief has ordered that no strangers may pass into the city."; dead soldiers 3612/3606/3611/3607 "[The body of a Black Miao soldier]", 3608 (256,624) unreachable. s187 door 3318 / plate 3320 with Coiling Dragon Sword equipped: "interaction triggered nothing" (you stand on both). s174 Granny: A-Nu "Granny, A-Nu will come see you again another day!" / "Hoho, off you go!"; Ling'er "[Zhao Ling'er is still unconscious]"; 3024 "[Lin Yueru's cold body]". s176 banana tree 3086 + mushrooms: no_target (already picked).
- s202 4-direction probe of every seen cell (box 250..1330 x 420..850): only lattice-gap cells, nothing new (猜测: no hidden way). A fresh s202 dfs got stuck in the guards' dialog loop at the gate (267 cells): don't dfs near the gate.
- Leads (猜测, nothing left on the known map list): (1) A-Nu as the key: maybe use Golden Silkworm King or another Gu ON A-Nu (needs main agent/老邢 OK). (2) Chest 3189 in s184 may sit in a corridor reached by a tree-hole hop (hand-walk by screenshot around (1088,704) / the upper path (700..800, 400..700)). (3) s214 east green path continues NE beyond the soldiers in the screenshot: hand-walk it with screenshots, not dfs. (4) s185 nest / s192 north: unreachable since the bird left.
- Supplies: A-Nu L35 581/581, 486/487; Li L42 1011/1011, 798/817 (100%). Guanyin 3, Holy Spirit 1, Royal Jelly 2, Mystic Lingzhi 6, Mystic Gourd Pill 1, Dragon's Saliva Herb 3, Spirit-Restoring Pill 3, Heavenly Jade Dew 1, Soul-Ransom Lantern 1, Nuwa Stone 2; attack talismans Celestial 5, Wind 3, Thunder 2, Fire 2, Earth 2, Water 1. Cash 207478. No shop nearby (tools/heal.py field heals).
- Standing instructions (from the main agent, carry on): 老邢 2026-12-23 "狂欢模式": chain sessions until the game is beaten, tokens don't matter, be exhaustive, don't stop early; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups; open EVERY closed chest; dfs with NOFIGHT=1 + fw.py (blog/s133/dfsloop.sh ROUNDS "" SCENE); check HP after every battle; verify position with look; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM, never -9; replay-export output is already gzip; branch agent-s<N> off origin/main + PR; wrap ~200k ctx. s180/s189/s182 closed loop, s186, s179, s188, s184 swept: don't redo.

## Session 132 state (2026-12-23, headless, RePal v0.6.16) -- s184 TREASURE LEDGE: 7 unopened chests (Coiling Dragon Sword etc.); north s192 is unreachable (bird 3480 gone)
- Game RUNNING: save `agent_play_ch3_s132_stop.json` (s184 Hollow Tree Passage (832,1680), lower bridge area). Saves _a (s186 at the s192 exit (640,1152)), _b (s184 (992,1696)). Replays ch3_s132_a/b.repal.gz (export is already gzip: copy, don't gzip again). Shot shots/s132_chests.png. Log blog/s132_walk_log.txt. dfs data blog/s132/seen_184.json (695 cells), dfs_state_184.json, all192.json + s132/path.py (BFS over a seen file + hops).
- 已验证 s192 (lower): walked entrance trail -> trunk top (976,1144) -> (1312,1312) cutscene + Violet Phoenix x2 (replays every time) -> (1504,1264) ne HOP -> (1584,1144): the dark-feathered bird 3480 is GONE (no events, shot s132_d); that branch ne to (1664,1104) is a dead end, (1584,1160) sw hops back to (1472,1264). So north s192 (bird 3481, s185 nest) can NOT be reached any more from s186. Monkeys 3491 gone, 3488 = Baboon fight, hawk 3489 = Birdman fight. Way out to s186: (1280,1488) ne = hop into a trunk pocket (1360,1560); from (1376,1568) ne 8 = exit to s186 (640,1152).
- 已验证 s184 (via s186 3300 -> s187 -> 3317 -> s184 (288,1408), then blog/s132/s184_rev.txt with tools/routefollow.py to (752,1032)): the treasure ledge around the empty chest 3166 has 7 CLOSED chests nobody opened before: 3195 Coiling Dragon Sword #189 (ATK+134), 3196 Qiankun Mirror #258 (MAG+14 DEF+14), 3194 Golden Silkworm King #150 (+1 level when used; NOT used yet, kept as a Gu to try on the s214 soldiers), 3197 Violet Gold Crown #204 (DEF+18), 3198 Miao Saber #179, 3199/3200 10,000 Wen each. Li now wears #189 + #204 (ATK 584->598, MAG 497->484, DEF 229->244). Chests 3191/3192/3193 in the lower part = empty (opened in S120).
- 已验证: the ledge connects to the whole lower s184 (dfs 695 cells x160..1312 y992..1896, not finished: frontier toward x>1312 and up to exit 3165 (272,648) -> s188 not reached). Black-Robe Cultist x3 random fights: dfs's auto-fight LOST once (in-game retry used, 1 of 3); with fw.py (coop Mountain God x3) they die. Use NOFIGHT=1 with dfs (blog/s132/dfsloop.sh does dfs -> fw.py -> heal -> resume).
- NOT done: s184 east/top part to exit 3165 -> s188 (chests at NE (1776,1080)/SW (320,1712) were opened in S120? re-check each "closed wooden chest" there: S120's chests may be like these, never opened); s188, s178; s214 Gu/item tests (#150 Golden Silkworm King, #148, #142 Frost Silkworm Gu, Puppet Bugs, #127 Soul-Forgetting Flower, #129 Ghost Wither Vine, #128 Purple Poppy) on soldiers 3877/3878 + scorpions 3881/3882; s174 Granny / s176 after s214.
- LESSON: "closed wooden chest" hints are real loot even next to an empty one; talk to EVERY chest sprite (S121 opened only 3166 and missed 7).
- Supplies: A-Nu L34 566/566, 456/478; Li L42 1003/1003, 801/814 (100%). Guanyin 3, Holy Spirit 1, Mystic Lingzhi 5, Dragon's Saliva Herb 3, Spirit-Restoring Pill 3, Heavenly Jade Dew 1, Nuwa Stone 2; attack talismans: Celestial 5, Wind 3, Thunder 2, Fire 2, Water 1. Cash 198970. No shop nearby (tools/heal.py field heals).
- Standing instructions: unchanged (S131 block): ONE load at session start only, others need 老邢's OK (NEED_LAOXING); 老邢 2026-12-23 "狂欢模式": chain sessions until the game is beaten, tokens don't matter, be exhaustive, don't stop early; no walkthrough lookups; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM, never -9; branch agent-s<N> off origin/main + PR; wrap ~200k ctx; check HP after every battle; verify position with look; replays single gzip. s180/s189/s182 closed loop, s186, s179 already swept by the main agent: don't redo.

