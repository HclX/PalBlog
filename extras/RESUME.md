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

## Session 109 state (2026-12-22, headless, hand-walked, RePal v0.6.16) -- the 3 untried spots all tried by hand: NO new hop, no way out; stop (1056,320) in pocket A top
- Game RUNNING on 9999 (HEADLESS), s192 (1056,320) = pocket A top comp (1040..1184,272..344), explore, Li ALONE L37 736/892 HP, 647/648 MP. Save `agent_play_ch3_s109_stop.json`, replay ch3_s109_a.repal.gz, step log `blog/s109_walk_log.txt`. S108 stopped at (832,960) in the west/lattice comp; S109 went back through (224,1232)sw -> A and (560,1224)ne -> A top to try spot 3.
- Spot 1 (704,1184) (已验证, hand + look each): it is a 4-way junction: ne lane 4 -> (752,1160) known hop; nw 10 lane; sw 3 lane -> tip (656,1208); se/e/s/w/n no-ops. Tip (656,1208) tried all dirs x3 + 12 ne/nw/se/sw zigzags: nothing. Zigzags at every lane cell (672,1200)..(736,1168), (720,1160) (ne 0 tip): nothing. Side cells (704,1168),(688,1176) are a 2-wide lane, no hop. Screenshots show a trunk hole next to (704,1184) (west side) and one at (752,1160) (the known hop); the west one has no walkable branch to it.
- Spot 2 (544,1072)/(560,1080) (已验证): trunk face, no hole in the shot; 12 zigzags + ne/nw walks: nothing. (528,1096) ne 2 stub -> (560,1080). (624,1112) ne tip against a trunk: zigzags nothing. (240,1208),(256,1216),(224,1216),(240,1224): zigzags + se probes along the whole ne 9 lane (240,1224)..(384,1152) nothing; screenshots show a hole at the bottom of the EAST trunk beside this lane (lower right of the shot) with no branch reaching it (猜测: a different height, unreachable or a decoration). New cell (224,1216) is the landing of (192,1312) nw.
- Spot 3 (已验证): A top reached via (368,1304) ne hop (Birdman x2 fight) -> (448,1264); se 2 (480,1280), nw..; (464,1272) ne 6 -> (560,1224) ne 1 hop -> (640,336) (Violet Phoenix x2 fight; refights only the first time). Monkey 3499 at (624,328) nw hole: talk = Baboon + Giant Ape fight, then Li is carried through the hole to (544,1232). Mushrooms 3508 `three brown mushrooms` ne16 of (640,336) is an event in the list (NOT yet talked: `talk 3508` was not tried after the Ape fight; the talk of 3499 hopped instead). Tip (816,376) (ne 4 from (768,400)): leaf tip against a trunk, 14 zigzags nothing; tip (944,360): shot plain, zigzags nothing; (1216,272) is the hop to (1136,440); top comp lane (1168,296) sw 6 -> (1072,344), nw 3 -> (1040,328)/(1056,320): zigzags nothing, shot shows only the known hole at the branch end to the ne (= (1184,288) hop).
- Egg: NO. No new hop found anywhere; the three spots were the last lattice stubs: the west/lattice comp + A are closed except via leaving s192 or hop (1184,1056) ne.
- Next (猜测): talk mushrooms 3508 (ne16 of (640,336)) and hawk 3497 (sw18 of (1088,432)) with `talk`; otherwise 老邢 decides on Earth Spirit Pearl equip / bug report.
- Supplies: Li 82% HP / 99% MP solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Immortal Peach 3, Banana 1, Trial Fruit 1. No restock.
- Standing instructions: as S108 block.

