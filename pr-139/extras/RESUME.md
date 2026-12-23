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

## Session 117 state (2026-12-22, headless, RePal v0.6.16) -- bird ride DONE, banana DONE (path past monkey 3483 opened, 已验证 walk ne 3), reached s185 Sacred Wood - Phoenix Nest; boss NOT fought yet
- Game: save `agent_play_ch3_s117_stop.json` (s185 Phoenix Nest (880,1336), one step nw of the arrival cell (896,1344); exit 3202 back to s192 is @se). Li ALONE L37 817/891 HP, 649/650 MP. Replays ch3_s117_{a,b,c}.repal.gz. Saves also _monkey (s192 (720,664)) and _nest. Log blog/s117_walk_log.txt. Shots blog/shots/s117_*.png (s117_h_nest.png = nest arrival, s117_stop.png).
- Route (已验证, walked): lower block (1040,1048) `talk 3481` -> bird ride -> (1104,312) (Birdman fight on landing) -> blog/s192_route_to_monkey.txt step by step -> (720,664) `use 291` (dialog "You want a banana too, huh?") -> ne,ne, ne HOP (704,560) -> nw 4 (640,528) -> nw1 (624,520) sw1 sw1 sw6 sw3 -> (448,608) sw HOP (432,616) sw4 (368,648) nw HOP (352,640) nw3 (304,616) sw1 (288,624) sw6 (192,672) ne1 nw1 ne1 (208,648) nw2 (160,624) nw HOP -> (208,456) ne9 (352,384) ne2 (400,360) ne HOP -> (320,288) nw5 (240,248) tip; se3 (288,272) sw6 (192,320) ne1 (208,312) ne1 (224,304) nw2 (192,288) nw2 -> exit 3479 -> s185 (896,1344). Dead ends: (592,504) tip, (240,600) tip, (160,432) hole = hop back down.
- Next: explore s185 toward the Golden-winged Phoenix (upper-left), heal to full + save (new name) + replay-export before the boss; fight with 346, Immortal Peach / Guanyin when low; in-game Retry OK (max 3 losses). Goal Wind Spirit Pearl; Phoenix Egg gets taken by A-Nu (walkthrough, from 老邢).
- Supplies: Li 92% HP / 100% MP solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Immortal Peach 3, Ginkgo Nut 3, Banana 0. No restock.
- Standing instructions: hand-walk single moves, `look` after each, log `from -> cmd -> to`, `wait 700` after hops; NO loads; walkthrough lookup was allowed by 老邢 for this stretch only; end with `quit` then kill -TERM (never -9); branch agent-s<N> off fresh origin/main, PR; wrap ~120k ctx; heal before triggers.

## Session 116 state (2026-12-22, headless, hand-walked, RePal v0.6.16) -- bird 3481 NOT reached; monkey 3483 NOT reached; banana NOT used; no egg; stop (1744,984) = hop-arrival cell of the lower green block (S115 stop was (1040,1048), same component)
- Game: save `agent_play_ch3_s116_stop.json` (s192 (1744,984)). Li ALONE L37 770/879 HP, 618/645 MP. Replay ch3_s116_a.repal.gz. Log blog/s116_walk_log.txt. Shots blog/shots/s116_a..f.png, s116_stop.png (HD). Helpers /tmp/s116/w.sh, /tmp/s115/{mm.py,bfs.py}.
- Walked, all dead ends (已验证, one step + look each, sw/se probed along the way):
  - (1040,1048) se1 sw1 se3 se1 sw3 -> (1056,1120): branch tip right beside the west trunk's RIGHT foot hole (hole ~2 cells west, ~(1022,1125), shot s116_b); nw/sw/se blocked.
  - (1104,1096) se5 se1 sw2 -> (1168,1160) tip; (1200,1144) se2 -> (1232,1160) tip. Hawk 3492 at ~(1220,1154) = fight (2 Violet Phoenix, won auto). Not a ride.
  - South branch (1296,1096) se.. -> (1440,1168) tip (sw blocked at every cell). Trunk S below it has a hole on its EAST face ~(1345,1180) (shots s116_d/e), no access seen.
  - (1408,1056) se 6 -> (1504,1104) tip touching the east trunk (shot s116_f), no hole.
  - Junction (1632,1040) se 6 -> (1728,1088) se = HOP -> (1744,984) (loop back to the lower block arrival). (1744,984) ne1 (1760,976) ne = HOP UP -> (1712,840); back: se1 (1728,848) se = hop down -> (1744,984).
- Seen (shots s116_b/c/d): a LOWER branch runs from the west trunk's foot (just under its two holes) SE to trunk S; trunk S's east hole has another branch under it going SE. That lower network + minimap '?' column inside the west trunk ((992,1152)->(960,1104)->(944,1048)) is probably the way up to the bird branch root (1045,1020), but no walkable link to it was found from the lower block (猜测).
- Next (猜测): (1) find the entry to that lower network (maybe from the east trunk ('?' (1552,1128..1176)) or from somewhere outside the lower block); (2) T-interior '?' cells (1216,1024..1056)/(1232,1032) from the east; (3) as a last resort ask the main agent about the trap hole (1200,1048) -- still FORBIDDEN.
- Supplies: Li 88% HP / 96% MP solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Immortal Peach 3, Banana 1, Ginkgo Nut 3. No restock.
- Standing instructions: same as S115 below (hand-walk single moves, `look` after each, log `from -> cmd -> to`, `wait 700` after hops, small shots, NO loads, `quit` then kill -TERM, never -9, branch agent-s<N> off fresh origin/main, PR, wrap ~120k ctx, heal before triggers, Immortal Peach in fights, retry max 3, NEVER `ne` from (1184,1056) / never step on (1200,1048); Banana -> seated monkey 3483 when ADJACENT (`use 291`); bird 3481 carries Li when reached; hawks are fights).

