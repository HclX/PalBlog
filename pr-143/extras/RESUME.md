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

## Session 118 state (2026-12-22, headless, hand-walked, RePal v0.6.16) -- s185 canopy climbed to the TOP rows (y 160-290), boss NOT found/fought yet
- Game: save `agent_play_ch3_s118_stop.json` (s185 Phoenix Nest (448,288), west tip of a high branch). Li ALONE L37 837/891 HP, 609/660 MP. Replay ch3_s118_a.repal.gz. Log blog/s118_walk_log.txt (every `from -> cmd -> to`). Shots blog/shots/s118_a..r.png, s118_stop.png (HD).
- Route (已验证, walked): arrival (896,1344) sw1 sw2 (848,1368) nw2 (816,1352) ne1 (832,1344) nw1 (816,1336) nw = HOP UP (832,1072) se3 (880,1096) sw1 (864,1104) nw1 (848,1096) ne4 (912,1064) se3 (944,1080) se = HOP (944,968) ne1 (960,960) sw6 (864,1008) ne1 (880,1000) nw1 (864,992) nw2 (832,976) ne1 (848,968) nw = HOP (704,992) nw1 (688,984) sw1 (672,992) nw10 -> (544,928) nw .. HOP (464,792) ne9 (608,720) ne .. HOP (832,544) ne8 (960,480) se1 (976,488) ne1 (992,480) ne7 (1104,424) nw2 (1072,408) sw1 (1056,416) nw7 (944,360) ne2 (976,344) ne1 (992,336) sw.. ; (960,352) sw9 (816,424) sw1 (800,432) nw1 (784,424) nw10 (624,344) ne1 (640,336) nw1 (624,328) nw = HOP UP (640,160) se3 (688,184) sw1 (672,192) nw1 (656,184) sw10 (496,264) sw3 -> (448,288) STOP.
- Dead ends / loops (已验证): (864,1328) tip; (896,1120) tip; (800,1120) tip; (496,760) tip; (1040,312)<->(1088,336) branch ne7 drops back down to (1136,440); (832,544) nw hole drops to (736,656); (640,160) nw drops back to (640,336); (736,224) tip.
- Untried leads: (448,288) se 3 (walk says 3); (944,360) se 9; (1104,424) se 3; the HD stop shot shows something at the far left edge of the view (maybe nest/structure) -> look there first. `walk={}` counts lie near hops: always try a real single step.
- Next: find the Golden-winged Phoenix (still upper-left?), heal to full + save NEW name + replay-export before the trigger, boss Li alone with 346 (Ten-Thousand Swords), Immortal Peach / Guanyin when low, Retry max 3 losses. Then Wind Spirit Pearl, A-Nu takes the Phoenix Egg; follow the story (Holy Aunt, Qilin horn Dali).
- Fights this session: ~6 trash (Violet Phoenix, Baboon, Birdman, Rainbow Spider), each 1-2x 346, ~25 MP each, Li never below 580 HP.
- Supplies: Li 94% HP / 92% MP solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Immortal Peach 3, Ginkgo Nut 3. No restock.
- Standing instructions: hand-walk single moves, `look` after each, log `from -> cmd -> to`; NO loads; walkthrough lookup allowed by 老邢 for this stretch only; end with `quit` then kill -TERM $(pgrep -x repal) (never -9, never pgrep -f); branch agent-s<N> off fresh origin/main, PR; wrap ~120k ctx; heal before triggers; after the boss record key lines with scene+tick, HD shots (boss, A-Nu).

