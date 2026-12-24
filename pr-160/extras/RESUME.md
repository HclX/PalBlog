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

## Session 136 state (2026-12-24, headless, RePal v0.6.17) -- DALI OPEN: gate scene, Black Miao spy, chief's council, A-Nu tricks the cave guard; inside the Fire Qilin Cave
- Game RUNNING: save `agent_play_ch3_s136_stop.json` (s212 Fire Qilin Cave - Outer Cavern (432,184), north part, after a dfs sweep). Saves _a (s206 plaza arrival), _b (after council), _c (after the trick scene), _d (s207 shop, after levelling), _e (s206 after the cave-guard trick), _f (s212 cave entrance (256,1600)). Replays ch3_s136_a/b/c.repal. Shots shots/s136_{dali_plaza,nuwa_statue,chief_hall,qilin_cave}.png. dfs log s136/dfs212.txt. Tools: s136/rd.py (dialogue with scene+tick, appends s136/dlg.txt), s136/gw.sh X Y SCENE [rounds] (goalwalk + fw + heal loop).
- 已验证 route: s202 (1344,512) `ne` x8 -> gate scene -> s206 Central Plaza (352,1744). Chief's Hall: s206 bridge exit 3672 (464,280) -> s205, stairs up from (848,1288). Fire Qilin Cave: s206 NE fenced gate, exit 3682 (1712,824) (guard 3683 gone after the trick) -> s212 (256,1600). Shop: s207 Gu shop, Shopkeeper 3719 (s207 (736,1664), door 3709 (784,1784) from plaza (992,1584)): Gu 100, Golden Silkworm King 9000 (+1 level!), Demon-Eating Bug 800, Jade Blood Silkworm 800, Royal Jelly 1200, Repel Incense 3000, Ten-Mile Incense 640, Soul-Ransom Lantern 1500, Venom Dragon Sand 1200. `buy <idx0> <qty>`. NOTE socket scripts must read the greeting line first (my first buys were shifted: bought 12 Demon-Eating Bugs + 5 Repel Incense by mistake).
- Levelled with 14 Golden Silkworm Kings: A-Nu L36->44, Li L43->49. A-Nu poison 559 cured (308 in the spy fight).
- s212 cave: enemies Root Fiend, Fire-Eating Toad, Horned Imp, Thunder Dragon, Fire Flood Dragon (all beaten by coop/fw), map monsters = slime clusters/bats (touch = fight). LOSS #1: dfs.py walked on without healing and lost to Fire Flood Dragon at 507/721 HP (the in-game prompt then put us back in explore). Use s136/gw.sh or heal after EVERY fight; don't run bare dfs here. dfs saw 871 cells x160..1840 y112..1536, exit-like event 3797 (608,432) and E marks around (560..640, 896..1056) and (1440..1520, 1072..1168) -- not yet entered. Next: find the way deeper (Qilin horn), then back to Ling'er at s174.
- Not done in Dali (side): cat Mimi family (s206 (960,1632)), hide-and-seek kids, second counter girl 3720 in s207 shop (unreachable behind counter), houses only partly checked, no `search` sweeps yet. s203 Nuwa statue (1184,736) not an event.
- Supplies: A-Nu L44 702/702, 577/578; Li L49 1016/1016, 841/896 (100%). Royal Jelly 7, Guanyin 3, Holy Spirit 1, Immortal Peach 2, Mystic Lingzhi 6, Dragon's Saliva Herb 3, Spirit-Restoring Pill 3, Heavenly Jade Dew 1, Mystic Gourd Pill 1, Nuwa Stone 2, Mouseberry 14, Trial Fruit 3, Demon-Eating Bug 12, Repel Incense 5. Cash ~78.5k. Restock: Dali s207 Gu shop.
- Standing instructions (carry on): 老邢 "token大放送，不用省，不用问，也不用等": keep playing until the game is beaten, be exhaustive; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups by the player; open EVERY closed chest; `search` blocked edges in new towns; check HP after every battle (fw.py coop); verify position with look; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; replay-export/save take bare names (land in agent_out); `cd tools; cp ../x` lands in PalBlog/extras (symlink!) -- use absolute blog/ paths; branch agent-s<N> off origin/main + PR; wrap ~200k ctx. Auto replays: repal_profile/RePal/replays/v0.6.17/.

## Session 135 state (2026-12-23, headless, RePal v0.6.16) -- srchall in s214/s179/s186/s176/s187: only items; s179 TREE CLIMB found (stele plateau); gate unchanged
- Game RUNNING: save `agent_play_ch3_s135_stop.json` (s202 Dali South Gate (320,592), near the s179 entrance). Saves _a (s179 (1696,912)), _b (s174 by Granny). Replays ch3_s135_a/b.repal.gz. Log blog/s135_walk_log.txt. Shots (small) s135/h3.png (tree branch), s135/h5.png (tree hole -> plateau), g2.png (gate). Tools in blog/s135/: bfswalk.py (BFS single steps over a seen file, no goto), ex.py (exit-ring cells for srchall), c.py, sh.sh, dfsloop.sh; fresh seen files s135/d{214,179,179b,186,176,187}/seen_*.json. tools/srchall.py fixed (adds current cell each round).
- 已验证 s179 tree climb (dfs had called the stele "unreachable across a chasm" since S1xx): from the ground at (912,1032)/(880,1016) `nw` = climb cutscene (press `next` until explore) -> branch (912,648); se x11 -> junction (1088,736) (sw branch = dead tip (992,784)); ne x10 -> (1248,656); `ne` hops through a trunk hole -> grass plateau (1328,728), 128 cells. Bush 3111 "Obtained Trial Fruit!" (t1089366); search at (1472,864) se "Picked Heartbreak Grass!" (bush 3112). Stele 3109 (1536,736): talk "interaction triggered nothing", search nothing. Way back: (1312,720) nw -> (1232,664), branch nw to (912,648), `nw` -> ground (928,1040).
- 已验证 srchall (search facing every blocked edge): s214 474 cells 0 hits; s179 ground 488 cells 0; s186 929 cells: 2x "[Picked an Immortal Peach]" ((1360,1128) se, (1392,1224) nw); s176 999 cells: Intoxicating Blossom (640,752) sw, Mouseberry x4 (around (1700,820)), "[Picked two Trial Fruits]" (1664,800) nw, "[Obtained nine Gu]" (1616,728) nw; s187 191 cells 0. s202 was done in S134. No story item anywhere.
- 已验证 gate s202 (t1022509-1022533): `use 147`/`use 157` = "cannot use" (battle throw items); `use 268` brews Gu; `use 150` Golden Silkworm King: A-Nu L35->36. Guards 3597/3604/3599/3598 unchanged after each. s214 soldiers 3877/3878/3881/3882 unchanged after `use 268`. s174 Granny/A-Nu same goodbye lines (t1340481). s187 door 3318 nothing. s202 body 3608 (256,624) unreachable (stops at (320,592)).
- !! A-Nu is POISONED: poisons=[559] (my mistake t1022531: used Heartbreak Grass #125 + Shadowless Venom #137 on her, then Nine-Yin Powder #136 = HP +303). Heartbreak "drains HP each turn until death" (in battle). First battle: A-Nu `magic 308` (Spirit Blood Cure) on herself (pal.choose does it unless coop fires first). Don't `use` 125/136/137 in the field.
- Story recap (notes S121/S126): A-Nu wants Li to get the Flame Qilin Horn, "But first, my mom has to agree" -> Dali (Miao chief). Water Spirit Pearl still missing ("I saw him put it in here just yesterday!" s184 chest 3166). Granny: "You still have unfinished business, so go see to it." Leads (猜测): the original's gate opens with A-Nu, so a flag is missing; maybe another climbable tree (like s179's) in s186/s176/s202/s184 that dfs never tried; s178 fog; s185/s192 (unreachable since the bird left).
- Supplies: A-Nu L36 593/593, 465/500 (poisoned); Li L43 1000/1000, 819/826. Guanyin 3, Holy Spirit 1, Royal Jelly 2, Immortal Peach 2, Mystic Lingzhi 6, Dragon's Saliva Herb 3, Spirit-Restoring Pill 3, Heavenly Jade Dew 1, Mystic Gourd Pill 1, Nuwa Stone 2, Mouseberry 14, Trial Fruit 3. Golden Silkworm King 2, Gu 21. Cash 209511. No shop nearby.
- Standing instructions (carry on): 老邢 2026-12-23 "狂欢模式 / token大放送，不用省，不用问，也不用等": chain sessions until the game is beaten, be exhaustive, don't stop early; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups by the player; open EVERY closed chest; check HP after every battle (fw.py coop); verify position with look; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; replay-export/save take bare file names (absolute paths are path_forbidden; files land in agent_out); branch agent-s<N> off origin/main + PR; wrap ~200k ctx. Hand-walk tree-hole maps with screenshots.

