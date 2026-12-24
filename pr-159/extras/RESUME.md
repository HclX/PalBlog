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

## Session 135 state (2026-12-23, headless, RePal v0.6.16) -- srchall in s214/s179/s186/s176/s187: only items; s179 TREE CLIMB found (stele plateau); gate unchanged
- Game RUNNING: save `agent_play_ch3_s135_stop.json` (s202 Dali South Gate (320,592), near the s179 entrance). Saves _a (s179 (1696,912)), _b (s174 by Granny). Replays ch3_s135_a/b.repal.gz. Log blog/s135_walk_log.txt. Shots (small) s135/h3.png (tree branch), s135/h5.png (tree hole -> plateau), g2.png (gate). Tools in blog/s135/: bfswalk.py (BFS single steps over a seen file, no goto), ex.py (exit-ring cells for srchall), c.py, sh.sh, dfsloop.sh; fresh seen files s135/d{214,179,179b,186,176,187}/seen_*.json. tools/srchall.py fixed (adds current cell each round).
- 已验证 s179 tree climb (dfs had called the stele "unreachable across a chasm" since S1xx): from the ground at (912,1032)/(880,1016) `nw` = climb cutscene (press `next` until explore) -> branch (912,648); se x11 -> junction (1088,736) (sw branch = dead tip (992,784)); ne x10 -> (1248,656); `ne` hops through a trunk hole -> grass plateau (1328,728), 128 cells. Bush 3111 "Obtained Trial Fruit!" (t1089366); search at (1472,864) se "Picked Heartbreak Grass!" (bush 3112). Stele 3109 (1536,736): talk "interaction triggered nothing", search nothing. Way back: (1312,720) nw -> (1232,664), branch nw to (912,648), `nw` -> ground (928,1040).
- 已验证 srchall (search facing every blocked edge): s214 474 cells 0 hits; s179 ground 488 cells 0; s186 929 cells: 2x "[Picked an Immortal Peach]" ((1360,1128) se, (1392,1224) nw); s176 999 cells: Intoxicating Blossom (640,752) sw, Mouseberry x4 (around (1700,820)), "[Picked two Trial Fruits]" (1664,800) nw, "[Obtained nine Gu]" (1616,728) nw; s187 191 cells 0. s202 was done in S134. No story item anywhere.
- 已验证 gate s202 (t1022509-1022533): `use 147`/`use 157` = "cannot use" (battle throw items); `use 268` brews Gu; `use 150` Golden Silkworm King: A-Nu L35->36. Guards 3597/3604/3599/3598 unchanged after each. s214 soldiers 3877/3878/3881/3882 unchanged after `use 268`. s174 Granny/A-Nu same goodbye lines (t1340481). s187 door 3318 nothing. s202 body 3608 (256,624) unreachable (stops at (320,592)).
- !! A-Nu is POISONED: poisons=[559] (my mistake t1022531: used Heartbreak Grass #125 + Shadowless Venom #137 on her, then Nine-Yin Powder #136 = HP +303). Heartbreak "drains HP each turn until death" (in battle). First battle: A-Nu `magic 308` (Spirit Blood Cure) on herself (pal.choose does it unless coop fires first). Don't `use` 125/136/137 in the field.
- Story recap (notes S121/S126): A-Nu wants Li to get the Flame Qilin Horn, "But first, my mom has to agree" -> Dali (Miao chief). Water Spirit Pearl still missing ("I saw him put it in here just yesterday!" s184 chest 3166). Granny: "You still have unfinished business, so go see to it." Leads (猜测): the original's gate opens with A-Nu, so a flag is missing; maybe another climbable tree (like s179's) in s186/s176/s202/s184 that dfs never tried; s178 fog; s185/s192 (unreachable since the bird left).
- Supplies: A-Nu L36 593/593, 465/500 (poisoned); Li L43 1000/1000, 819/826. Guanyin 3, Holy Spirit 1, Royal Jelly 2, Immortal Peach 2, Mystic Lingzhi 6, Dragon's Saliva Herb 3, Spirit-Restoring Pill 3, Heavenly Jade Dew 1, Mystic Gourd Pill 1, Nuwa Stone 2, Mouseberry 14, Trial Fruit 3. Golden Silkworm King 2, Gu 21. Cash 209511. No shop nearby.
- Standing instructions (carry on): 老邢 2026-12-23 "狂欢模式 / token大放送，不用省，不用问，也不用等": chain sessions until the game is beaten, be exhaustive, don't stop early; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups by the player; open EVERY closed chest; check HP after every battle (fw.py coop); verify position with look; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; replay-export/save take bare file names (absolute paths are path_forbidden; files land in agent_out); branch agent-s<N> off origin/main + PR; wrap ~200k ctx. Hand-walk tree-hole maps with screenshots.

## Session 134 state (2026-12-23, headless, RePal v0.6.16) -- `search` facing every blocked edge: 9 HIDDEN ITEM finds in the Holy Aunt's house; chest 3189 opened via a wall hole; s214/s192 closed
- Game RUNNING: save `agent_play_ch3_s134_stop.json` (s202 Dali South Gate (1232,776)). Saves _a (s184 at chest 3189 (1072,712)), _b (s174 after the search sweep). Replays ch3_s134_a/b.repal.gz. Shots shots/s134_184_hole.png, s134_184_chest3189.png (HD), s134_214_band.png, s134_192_branch.png (small). Log blog/s134_walk_log.txt. Tools in blog/s134/: c.py (cmd+log), probe4.py (try 4 dirs, step back), srchall.py (DFS tour, `search` at every blocked edge), run.sh (cmd + clear cutscene/fight), sh.sh (small shot), seen184_all.json, seen192_all.json, d174/seen_174.json (289 cells), seen202_f.json.
- 已验证 s184 chest 3189 (1088,704): the dark hole in the wall seen from (880,808) (shot s134_184_hole.png). From (928,816) `ne` -> (944,808), `ne` (960,800), `ne` (976,792), `nw` (960,784) = a hidden diamond pocket (67 cells x928..1136 y712..808, dfs done) that was in no seen file. s184 t944283 `talk 3189`: "Obtained Puppet Bug!". Only chests 3188/3189 in the pocket.
- 已验证 s214: the green band past the soldiers is 3-4 cells wide, fully walked (dfs step 1 TRYALL, x1488..1776 y472..648), closed on the east/SE side; its NE end (1776,536) joins the known path. Stepping sw toward the soldiers = "Please don't linger here and get in the way of our mission." + pushback. Soldier 3879 (1472,768) same line (s214 t939163). No way to their east side.
- 已验证 s192: from the s186 arrival (1472,1504): se, sw x8 -> (1360,1560), nw (1344,1552), `nw` HOP -> (1264,1496). Other hops: (1024,1440) nw -> (912,1512); (624,1496) nw -> (640,1296); (624,1304) sw -> (640,1504). Branch (1584,1144)..(1680,1112): every cell probed in 4 dirs (probe4.py): no new hop; (1568,1152) sw -> (1472,1256) only. Dead end.
- 已验证 s174 srchall (`search` facing every blocked edge of all 289 cells), s174 t978196-990650: "[Obtained a Golden Silkworm King]" at (640,576) nw and (624,584) nw, "[Obtained a Gu-Brewing Vessel]" (784,536) ne and (512,496) nw, "[Obtained a pack of Nine-Yin Powder]" (832,528) nw, "[Obtained three stalks of Heartbreak Grass]" (832,448) ne, "[Obtained a pack of Shadowless Venom]" (544,464) ne, "[Obtained seven Jade Blood Silkworms]" (512,480) sw, "[Obtained three packs of Venom Dragon Sand]" (688,408) nw. Bag after: Golden Silkworm King #150 x2, Gu-Brewing Vessel #268 x2, Heartbreak Grass #125 x3, Nine-Yin Powder #136 x1, Shadowless Venom #137 x1, Jade Blood Silkworm #147 x8, Venom Dragon Sand #157 x3, Puppet Bug #152 x1 (猜测: the two "Golden Silkworm King"/"Vessel" lines may be one stash each seen from two cells, bag only +1 each). Granny afterwards unchanged (t991744).
- 已验证 s202 srchall (601 cells, gate/exit cells removed): only "[The body of a Black Miao soldier]".
- Leads (猜测): run tools/srchall.py (LOG=... python3 -I tools/srchall.py SEEN.json EXITCELLS...) in every other scene (s176, s179, s186, s187 door room, s180, s182 wells, s214, s184, s188, s192): `search` items were invisible to talk/dfs for many sessions. Not yet tested: the new items at the s202 gate / s214 soldiers.
- Supplies: A-Nu L35 581/581, 465/487; Li L43 1000/1000, 819/826 (100%). Healing items as S133 (Guanyin 3, Holy Spirit 1, Royal Jelly 2, Mystic Lingzhi 6, Dragon's Saliva Herb 3, Spirit-Restoring Pill 3, Heavenly Jade Dew 1, Nuwa Stone 2). Cash 209511. No shop nearby (tools/heal.py field heals).
- Standing instructions (carry on): 老邢 2026-12-23 "狂欢模式": chain sessions until the game is beaten, tokens don't matter, be exhaustive; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups; open EVERY closed chest; check HP after every battle (fw.py coop); verify position with look; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; replay-export output is already gzip; branch agent-s<N> off origin/main + PR; wrap ~200k ctx. Main agent tested in a copy: `use 150` then the gate guard = no change (don't eat it in the live game). Hand-walk tree-hole maps with screenshots.

