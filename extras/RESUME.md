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

## Session 115 state (2026-12-22, headless, hand-walked, RePal v0.6.16) -- monkey 3483 NOT reached; banana NOT used; no egg; stop (1040,1048) = west tip of the LOWER green branch (S114 stop was (1040,824): new area, 224 px further south)
- Game: save `agent_play_ch3_s115_stop.json` (s192 (1040,1048)). Li ALONE L37 807/875 HP, 592/645 MP. Replay ch3_s115_a.repal.gz. Log blog/s115_walk_log.txt. Shots blog/shots/s115_a..f.png (small), s115_stop.png (HD). Helpers /tmp/s115/{w.sh,mm.py,bfs.py} (bfs = path over the look minimap '.?' cells, FORBID="x,y;..." env).
- NEW HOP (已验证, hand): (1584,888) ne 7 -> (1696,832) se 2 -> (1728,848) se = HOP -> (1744,984) = the LOWER green block. Route from (1040,824): se2, ne2, ne2, ne(fight)..(1200,776) ne1 ne1 (1232,760) se3 se3 se3 (1376,832) se7 (gap jump) (1568,880) se1 (1584,888).
- Lower block (已验证): (1744,984) sw7 (1616,1048) / junction (1632,1040): nw 9 -> (1488,968) ne1 (1504,960) se = INSIDE a trunk (1520,968) se2 (1552,984) sw -> back on the lane (loop). (1488,968) sw 9 -> (1344,1040) dead end; (1360,1032) se3 (1408,1056) sw3 (1360,1080): mushrooms 3506 = Ginkgo Nut. Wide branch west to (1264,1096); trunk T (x~1160-1360) with the TRAP hole on its west face: the hole cell is (1200,1048) (shot s115_e: Li at (1184,1056) stands in the hole mouth). Reach (1184,1056) safely: (1120,1088) ne 3. (1184,1056) nw/se blocked; (1168,1064) nw blocked; (1232,1064)/(1248,1056) nw/ne blocked (no way into T from the east).
- Bird 3481 (已验证 by shots s115_d/e/f): stands at ~(1110,980) on a HIGHER branch that runs from trunk T's west face (root ~(1155,999), just above the trap hole) up-left; a second branch runs from the west trunk (the one at x~930-1045, holes at its foot ~(962,1141),(1020,1141)) at ~(1045,1020) ne up to the bird. Minimap: the bird cells (1120..1152,984..1008) connect only through T's interior '?' cells (1168..1216,1000..1056) and the trap hole. West tip (1040,1048)/(1024,1056)/(1056,1056): every direction probed, blocked. (1680,952) tip and (1552,904) tip: dead ends.
- Next (猜测): (1) the west trunk's foot holes (~(962,1141),(1020,1141)) and the south branches of the lower block ((1360..1424,1120..1160), (1168..1232,1128..1160)): walk them, a hole there may lead up inside the west trunk to the bird branch root (1045,1020); (2) trunk B lower hole (~(968,944)) is probably the same west trunk's upper part; (3) the se lane from junction (1632,1040) se 6 -> (1728,1104) unwalked.
- Supplies: Li 92% HP / 92% MP solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Immortal Peach 3, Banana 1, Ginkgo Nut 3. No restock.
- Standing instructions: as S114 (hand-walk single moves, `look` after each, log `from -> cmd -> to`, `wait 700` after hops, small shots (640x400) are cheap to Read, the `items` dump is NOT (8k: grep it), NO loads, `quit` then kill -TERM <pid> (pgrep -f 'repal --user-dir'), never -9, branch agent-s<N> off fresh origin/main, PR at end, wrap ~120k ctx, heal before triggers, Immortal Peach in fights, retry max 3, NEVER `ne` from (1184,1056) / never step on (1200,1048)). 老邢: Banana is for the seated monkey 3483 (~(736,656), branch SW from trunk A's lower hole (784,632) to the west trunk's upper part ~(440,790)) -- get ADJACENT and `use 291`. Bird 3481 carries Li when reached.

## Session 114 state (2026-12-22, headless, hand-walked, RePal v0.6.16) -- monkey 3483 still NOT reached; banana NOT used; no egg; stop (1040,824) green (1 step se of S113's (1024,816), same comp)
- Game: save `agent_play_ch3_s114_stop.json` (s192 (1040,824)). Li ALONE L37 800/875 HP, 585/638 MP. Replay ch3_s114_a.repal.gz. Log blog/s114_walk_log.txt. Shots blog/shots/s114_a.png (east face of trunk A at (832,816)), s114_b.png (trunk A from (832,544): top hole, lower hole bottom-left, west upper stub), s114_stop.png (HD).
- Short session (ctx ran out early: two map/shot reads cost a lot). Minimap helper /tmp/s114/mm.py prints the grid + lists '?'/'.' coords (rewrite if /tmp is gone: origin+16*charIndex, +8*row).
- Probed, nothing (已验证, one step + look each): every cell of the (848,808)..(960,752) branch nw and se; (832,816) se/nw. That branch is (848,808)..(960,752); its ne end cell (976,744) is the hop trigger -> (1040,824). Holes are TRIGGER cells (stepping in starts the hop), not standing cells.
- Minimap '?' (occluded) cells (猜测: hidden lanes inside trunks): trunk A (736,528),(736,560),(736,576),(752,600),(784,616) = a line from the west upper stub base down to the lower (monkey) hole; trunk B (992,720..752),(1024,768) between its two holes and (1024,656..704) ABOVE them (maybe a third, higher hole on trunk B). Not adjacent to any walkable cell in the minimap.
- Shot s114_b: a branch leaves trunk A's top going NE (minimap '#' outline (752,472)->(832,432)) = toward region A (do not go). Trunk A spans x~717-835.
- /tmp/s192map/graph.json "hops" (1072,952)->(736,528) and (848,728)->(576,560) are FALSE (regex picked other scenes' exits from notes.md); ignore.
- Next (猜测): (1) comp 10 (1568..1728,816..904, reached by (1440,848) se gap jump): walk (1584,888) sw 2 / ne 7 / se 4 -- may lead to the green lower comp (1024..1744,960..1160) and from its west end (1024,1056) toward bird 3481 (1104,984); NEVER ne from (1184,1056). (2) inside trunk (1312,560): walk every direction. (3) look for a way to trunk B's higher '?' cells (1024,656..704).
- Supplies: Li 91% HP / 92% MP solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Immortal Peach 3, Banana 1. No restock.
- Standing instructions: as S113 block (hand-walk single moves, `look` after each, log `from -> cmd -> to`, `wait 700` after hops, screenshots only at new spots (~7k ctx each), NO loads, `quit` then kill -TERM <pid> (pgrep -f 'repal --user-dir'), never -9, check a fresh replays/v0.6.16 file, branch agent-s<N> off fresh origin/main, PR at end, wrap ~120k ctx, heal before triggers, Immortal Peach in fights, retry max 3, NEVER `ne` from (1184,1056)). 老邢: Banana is for the seated monkey 3483 -- get ADJACENT on its branch and `use 291`. Bird 3481 carries Li when reached. Do not drop into W/A on purpose unless the minimap/screens show the monkey branch is reachable from there.

