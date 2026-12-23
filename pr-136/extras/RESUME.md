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

## Session 113 state (2026-12-22, headless, hand-walked, RePal v0.6.16) -- monkey 3483 still NOT reached; banana NOT used next to it; no egg; stop (1024,816) = inside the top hole of trunk B (the (992,880) trunk), green
- Game: save `agent_play_ch3_s113_stop.json` (s192 (1024,816)). Li ALONE L37 795/875 HP, 582/634 MP. Replay ch3_s113_a.repal.gz. Log blog/s113_walk_log.txt. Shots blog/shots/s113_a..d.png (small), s113_stop.png (HD).
- NEW TOOL FACT (已验证): `pal.py -f look` JSON has `minimap` (origin = camera top-left, cell x = origin.x+16*charIndex, y = origin.y+8*row; legend '#' blocked, '.' walkable/reachable, '~' unreachable on foot, '?' occluded, 'E' event). /tmp/mm.py printed it per row (not saved; easy to rewrite). It shows branch OUTLINES ('#') even where you can't walk, e.g. the monkey branch.
- Monkey 3483 (736,656) (已验证 by minimap from tip (848,616)): its branch runs ne-sw: ne end (784,632) = '?' occluded = the LOWER hole on the SW face of trunk A (the trunk whose top hole is (800,528)); cells (768,640),(752,648),(720,664),(704,672),(688,680) '~', continuing sw out of camera (x<688). So the way in is either a hop that lands in that lower hole, or the branch's far SW end (unseen, x<680, y~690+). The area west of trunk A (x 550-750, y 550-860) is UNMAPPED on the canopy map; trunk A has 3 west branches (upper stub ~(700,565), monkey branch, lower stub ~(720,840), shots s113_b/s113_a).
- Hops re-verified (hand): (912,584) nw 7 -> (800,528) -> hop (784,520) -> (848,808); (848,808) sw1 (832,816) sw -> (832,544); (848,808) ne 8 -> (1040,824); (1040,824) nw1 (1024,816) nw -> hop (944,760) (NEW, same branch as (848,808)); (944,760) ne -> (1040,824). (1376,832) se 7 -> (1568,880) (a gap jump) se1 (1584,888) walk ne7/se4/sw2 unwalked; back (1568,880) nw2 -> (1440,848).
- Probed, nothing (已验证): tip (848,616)/(864,608)/(880,600) nw/se; (816,552),(816,536) sw; stub (1072..1136, 856..888) sw/ne/se; branch (1056,848)->(992,880) se/nw each cell; (1024,816)/(1040,824) sw/ne. Banana `use 291` at tip (dist 12) = "No effect" (not consumed).
- Trunk B (992,880) has a LOWER hole right below Li's spot (~(968,944), shot s113_d) next to bird 3481's branch (1104,984): same pattern as trunk A's monkey hole. Guess (猜测): lower holes are linked to each other or to the unmapped west area; find their entry.
- Next (猜测): (1) the far-left hole at (1344,592) and the inside of the (1312,560) trunk (walk every direction inside); (2) (1584,888) ne 7 / sw 2 unwalked; (3) look for any place where Li stands at x<760, y 600-800 to see the monkey branch's SW end.
- Supplies: Li 91% HP / 92% MP solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Immortal Peach 3, Banana 1. No restock.
- Standing instructions: as S112 block (hand-walk single moves, `look` after each, log `from -> cmd -> to`, `wait 700` after hops, screenshot only at new spots (~7k ctx each), NO loads without 老邢's OK, `quit` then kill -TERM <pid> (pgrep -f 'repal --user-dir'), never -9 (auto replay is flushed on TERM), branch agent-s<N> off fresh origin/main, PR at end, wrap ~120k ctx, heal before triggers, Immortal Peach in fights, retry max 3, NEVER `ne` from (1184,1056)). 老邢's hint: Banana is for the seated monkey 3483 -- get ADJACENT on its branch and `use 291`. Second lead: bird 3481 (carries Li when reached). Fights: `bt.py "magic 346" "wait 3000" ...` then `pal.py ok`.

