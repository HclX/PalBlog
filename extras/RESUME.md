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

## Session 112 state (2026-12-22, headless, hand-walked, RePal v0.6.16) -- trunk holes behind (1344,592) = a PASSAGE through the trunk to the west branch; 2 NEW leads seen but not reached (calm monkey 3483, 2nd giant bird 3481); no egg; stop (1376,832) green centre
- Game: save `agent_play_ch3_s112_stop.json` (s192 (1376,832), green centre, east mouth of a big trunk). Li ALONE L37 ~800/875 HP, 576/627 MP. Replay ch3_s112_a.repal.gz. Log blog/s112_walk_log.txt. Shots blog/shots/s112_a..l.png (small), s112_stop.png (HD).
- New hops (已验证, hand-walked): (1328,568) nw -> INSIDE the trunk (1312,560) (Li hidden), walk sw 10 -> out on the west branch (1248,592) .. (1136,648) .. sw end (1040,696) sw = HOP -> (944,568) (MID strip); reverse (944,568) ne2 -> (1056,688). MID strip: (944,568) sw4 -> tip (848,616) dead end (nw/se/sw blocked); (816,536)/(800,528) nw = HOP -> (848,808); (832,816) sw = HOP -> (832,544). (848,808) ne 8 -> (912,776).. ne = HOP -> (1040,824). Big trunk: (1056,848) ne .. (1200,776) ne -> inside (1216,768) ne1 (1232,760) se 9 -> out east (1376,832); that branch goes se 7 (not walked; map says known green).
- LEAD 1 (猜测, strongest): "seated small brown monkey" 3483 (visual_kind animal, NOT the purple Baboon kind) sits on a branch at (736,656), next to a LOWER hole (~(762,630)) of the trunk whose TOP hole is (816,536). Seen from tip (848,616) (shot s112_e); `talk 3483` = nothing (unreachable). Banana is surely for a monkey: reach that branch, then talk / use 291 next to it. Way in not found: maybe through the lower hole, or the branch stub left of that trunk (~(720,560), shot s112_f).
- LEAD 2 (猜测): a SECOND "flying dark-feathered giant bird" 3481 (same visual as the ride bird 3480) stands at (1104,984) on a lower branch. `talk 3481` from (1040,824) walked Li to stub tip (1136,888) and stopped (shot s112_i: bird just below). Trunk at (992,880) (dead end, all dirs blocked) has a LOWER hole ~(970,940) (shot s112_j): probably the way to the bird. Unwalked: branch se 7 from (1376,832).
- Purple monkey 3496 is back in the hole cell (1344,592); Banana `use 291` at (1248,592) = "No effect" again.
- Random fights everywhere (Phoenix/Spider/Birdman): Myriad Swords 346 x2 wins each, ~25 MP a cast, ~100-250 HP lost per fight. After victory send `ok` to leave battle_victory.
- Supplies: Li 91% HP / 92% MP solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Immortal Peach 3, Banana 1. No restock.
- Standing instructions: hand-walk single moves, `look` after each, log `from -> cmd -> to`, `wait 700` after hops, screenshot each new spot (small shots cost ~6-8k ctx per image read); check `visual_kind` with a look-events dump (talk every non-monster animal); no sweep scripts; NO loads without 老邢's OK; `quit` does not exit v0.6.16: quit then kill -TERM <pid> (pgrep -f 'repal --user-dir'), never -9; branch agent-s<N> off fresh origin/main, PR at end; wrap ~120k ctx; heal before trigger cells, Immortal Peach in forced fights, retry max 3; NEVER `ne` from (1184,1056); avoid hops into red/orange (map blog/shots/s192_canopy_map.png, graph /tmp/s192map/graph.json; map px = 20+(x-150)/2, 20+(y-230)/2). Region A touches the MID strip at (864,528)/(880,520): don't go north there.

