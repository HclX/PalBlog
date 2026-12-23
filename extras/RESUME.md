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

## Session 112 state (2026-12-22, headless, hand-walked, RePal v0.6.16) -- trunk holes behind (1344,592) = a PASSAGE through the trunk to the west branch; 2 NEW leads seen but not reached (calm monkey 3483, 2nd giant bird 3481); no egg; stop (1376,832) green centre
- Game: save `agent_play_ch3_s112_stop.json` (s192 (1376,832), green centre, east mouth of a big trunk). Li ALONE L37 ~800/875 HP, 576/627 MP. Replay ch3_s112_a.repal.gz. Log blog/s112_walk_log.txt. Shots blog/shots/s112_a..l.png (small), s112_stop.png (HD).
- New hops (已验证, hand-walked): (1328,568) nw -> INSIDE the trunk (1312,560) (Li hidden), walk sw 10 -> out on the west branch (1248,592) .. (1136,648) .. sw end (1040,696) sw = HOP -> (944,568) (MID strip); reverse (944,568) ne2 -> (1056,688). MID strip: (944,568) sw4 -> tip (848,616) dead end (nw/se/sw blocked); (816,536)/(800,528) nw = HOP -> (848,808); (832,816) sw = HOP -> (832,544). (848,808) ne 8 -> (912,776).. ne = HOP -> (1040,824). Big trunk: (1056,848) ne .. (1200,776) ne -> inside (1216,768) ne1 (1232,760) se 9 -> out east (1376,832); that branch goes se 7 (not walked; map says known green).
- LEAD 1 (猜测, strongest): "seated small brown monkey" 3483 (visual_kind animal, NOT the purple Baboon kind) sits on a branch at (736,656), next to a LOWER hole (~(762,630)) of the trunk whose TOP hole is (816,536). Seen from tip (848,616) (shot s112_e); `talk 3483` = nothing (unreachable). Banana is surely for a monkey: reach that branch, then talk / use 291 next to it. Way in not found: maybe through the lower hole, or the branch stub left of that trunk (~(720,560), shot s112_f).
- LEAD 2 (猜测): a SECOND "flying dark-feathered giant bird" 3481 (same visual as the ride bird 3480) stands at (1104,984) on a lower branch. `talk 3481` from (1040,824) walked Li to stub tip (1136,888) and stopped (shot s112_i: bird just below). Trunk at (992,880) (dead end, all dirs blocked) has a LOWER hole ~(970,940) (shot s112_j): probably the way to the bird. Unwalked: branch se 7 from (1376,832).
- Purple monkey 3496 is back in the hole cell (1344,592); Banana `use 291` at (1248,592) = "No effect" again.
- Random fights everywhere (Phoenix/Spider/Birdman): Myriad Swords 346 x2 wins each, ~25 MP a cast, ~100-250 HP lost per fight. After victory send `ok` to leave battle_victory.
- Supplies: Li 91% HP / 92% MP solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Immortal Peach 3, Banana 1. No restock.
- Standing instructions: hand-walk single moves, `look` after each, log `from -> cmd -> to`, `wait 700` after hops, screenshot each new spot (small shots cost ~6-8k ctx per image read); check `visual_kind` with a look-events dump (talk every non-monster animal); no sweep scripts; NO loads without 老邢's OK; `quit` does not exit v0.6.16: quit then kill -TERM <pid> (pgrep -f 'repal --user-dir'), never -9; branch agent-s<N> off fresh origin/main, PR at end; wrap ~120k ctx; heal before trigger cells, Immortal Peach in forced fights, retry max 3; NEVER `ne` from (1184,1056); avoid hops into red/orange (map blog/shots/s192_canopy_map.png, graph /tmp/s192map/graph.json; map px = 20+(x-150)/2, 20+(y-230)/2). Region A touches the MID strip at (864,528)/(880,520): don't go north there.

## Session 111 state (2026-12-22, headless, hand-walked, RePal v0.6.16) -- approved LOAD of s102 save; back in GREEN canopy via a NEW route (giant bird ride); no egg yet; stop (1360,584) green
- Game: stopped at session end. NOTE (已验证): `quit` over the socket was acknowledged (cmd=quit, connection closed) but the process kept running and still answered `look`; stopped it with kill -TERM instead (no new auto replay appeared; ch3_s111_a was exported before). Relaunch headless with save `agent_play_ch3_s111_stop.json` (s192 (1360,584), green west/north canopy, Li ALONE L37 769/875 HP, 561/613 MP). Replays: ch3_s111_trappedA.repal.gz (S110 trapped segment, exported before the load), ch3_s111_a.repal.gz. Log `blog/s111_walk_log.txt`. Shots blog/shots/s111_1584.png (giant bird 3480), s111_1632_576.png, s111_f.png (empty monkey hollow), s111_g.png (2 trunk holes at (1344,592)), s111_stop.png (HD).
- LOAD (已验证): 老邢 approved one load of agent_play_ch3_s102_stop.json; done after exporting the trapped replay. Region A is now behind us; NEVER step `ne` from (1184,1056) (one-way into A).
- New route (已验证, hand-walked): trunk top (976,1144) ne1 -> se 11 -> (1168,1224) sw1 -> se ... (1248,1296) se -> trigger cutscene + Violet Phoenix x2 (Myriad Swords 346 x2 wins) -> (1360,1208) se8 -> (1488,1272) ne1 (1504,1264) ne = HOP -> (1584,1144). There a "flying dark-feathered giant bird" 3480 (visual_kind animal, NOT a fight) stands on the branch: `talk 3480` = cutscene, it CARRIES Li to (1632,576) (+ 1 Violet Phoenix fight). From (1632,576): nw3 -> (1584,552) dead twig; se to (1696,576) ne5 -> (1760,544) ne HOP -> (1744,696) sw4 (1680,728).. (1648,744) nw6 -> (1552,696) nw HOP -> (1472,544) (Baboon x2 fight while monkey 3496 is there) ; (1488,536) ne HOP -> (1568,704) (way back); (1472,544) sw7 -> (1360,600).
- Monkey 3496 + Banana (已验证): Banana `use 291` = "No effect" at (1552,696) and inside the Baboon fight; flee works but monkey 3496 re-engages at once (Li stands on it, @se0), so no window to use the banana outside battle. Third Baboon fight won -> monkey 3496 gone, hollow empty, nothing new. Banana still x1.
- Probed at stop area: (1360,600) nw1 -> (1344,592) (two trunk holes right behind, nw blocked); ne1 -> (1360,584) (random Phoenix fight). Not yet tried there: nw 2 from (1360,584), sw, the far-left hole.
- Next (猜测): keep hand-walking the green west/north canopy from (1360,584) (S103 dfs said "no events", but dfs missed hops before); look for a nest/egg sprite in shots; talk to every non-monster object. Earth Spirit Pearl says "Escapes dungeons" (escape-only, untested).
- Supplies: Li 88% HP / 92% MP solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Immortal Peach 3, Banana 1 (Trial Fruit gone with the load). No restock.
- Standing instructions: hand-walk single moves, `look` after each, log `from -> cmd -> to`, `wait 700` after hops, screenshot each new spot; check `visual_kind` (hawks/monkeys/birds that start fights = encounters, but bird 3480 is a ride); no sweep scripts; NO loads without 老邢's OK; stop the game only with `quit` (never kill -9); branch agent-s<N> off fresh origin/main, PR at end; wrap ~120k ctx; heal before trigger cells, Immortal Peach in forced fights, retry max 3; avoid (1184,1056) and any hop into red/orange (map blog/shots/s192_canopy_map.png, graph /tmp/s192map/graph.json).

## Session 110 state (2026-12-22, headless, hand-walked, RePal v0.6.16) -- hawk + mushroom leads tried: both dead ends; stop (976,488) in pocket A middle line (same region A as S109's (1056,320))
- Game RUNNING on 9999 (HEADLESS), s192 (976,488) = A middle line, explore, Li ALONE L37 866/892 HP, 578/651 MP. Save `agent_play_ch3_s110_stop.json`, replay ch3_s110_a.repal.gz, log `blog/s110_walk_log.txt`. Shots blog/shots/s110_hawk4.png (hawk at Li's feet), s110_864.png (tip (864,528) + left-trunk hole).
- Hawks (已验证): "flying brown hawk" objects are wandering ENCOUNTER sprites, not transports. 3497 (seen at (928,500) from (1088,432)) met Li at (1008,472) as a Birdman x2 fight and was gone after; 3498 at (936,384) from (944,360): `talk 3498` = Birdman x1 fight, Li ended 2 cells away (912,376), still A. 3500 + monkey 3499 came to Li at (688,376): Violet Phoenix x2, then Baboon+Giant Ape (flee works once, monkey re-engages); after the win Li was NOT carried, monkey 3499 gone from events.
- Mushrooms 3508 (已验证): kind Object-Decor at (672,224), off-screen above A's west end; `talk 3508` from (640,336) only walks Li to (624,328), nothing happens. Decor.
- Hand zigzags (已验证, nothing): tip (864,528) (all dirs) + (880,520)/(896,512) nw/se; (928,512),(944,504),(960,496),(976,488) se probes toward the trunk hole below that branch; top comp landing (1104,312) nw/se/sw/ne. `look` events showed nothing else in A.
- Next (猜测): no known lead left inside A/W. Options for 老邢: equip Earth Spirit Pearl; bug report to HclX/RePal (A+W sealed); or a load of an older save from the lower trail (needs his OK).
- Supplies: Li 97% HP / 89% MP solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Immortal Peach 3, Banana 1, Trial Fruit 1. No restock.
- Standing instructions: as S108 block (hand-walk single moves, look after each, log from -> cmd -> to, no sweep scripts, NO loads, stop the game only with `quit` (never kill -9), branch agent-s<N> off fresh origin/main, PR at end, wrap ~120k ctx, heal before fights, Immortal Peach in forced fights, retry max 3; don't use (1184,1056) ne if green is reached).

