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

## Session 150 state (2026-12-25, headless, RePal v0.6.18 + packs_v11) -- ALTAR PUZZLE SOLVED (rain ritual, Ox Demon), now lost in Nanzhao Palace - Undersea Passage 2 (s292)
- Game NOT running (it was gone after an API-limit pause; relaunch from save `agent_play_ch3_s150_stop.json`, the one start-of-session load) (s292 Undersea Passage 2 (224,1808), next to the entrance exit 5251; party 赵灵儿 L42 + 李逍遥 L74 + 阿奴 L55). Replays ch3_s150_a/b/c.repal. Shots shots/s150_rain.png, s150_pedestals.png, s150_palace1.png, s150_exit_ledge.png. Helpers blog/s150/: nv.sh X Y [rounds] (nav + auto-fight + heal + MP top-up; Ox Demon -> boss.py), wk.sh "cmd".. (hand steps, look after each, fights), boss.py (hand plan: Ling'er War God 351 / Five-Qi 300, Li Sword God 363, A-Nu Blast Gu 374 / heals), mp.py (Royal Jelly when MP<40%), mmrun.py SCENE x0 y0 x1 y1 (mm BFS -> step runs), mmimg.py SCENE x y (component picture, /tmp/mm<scene>.png; s150/mm292.png).
- Altar (已验证): tablet 4924 inscription = west Wind, east Thunder, south Earth, north Fire, centre Water (flood) last; screen-up = north. `use 260` at the tablet, then pearls on 4925 W / 4927 E / 4928 S / 4926 N / 4929 centre, water last -> rain ritual + Ox Demon (easy) -> s291. All pearls came back to the bag afterwards; Water re-equipped on Li, Earth on A-Nu.
- s291 Undersea Passage 1: done (exit 5222 (1856,528) -> s292). s292: exits 5251 (176,1816, back) and 5252 (1840,552, forward, 猜测). 5252 sits on a LOWER ledge (yellow comp B, 102 cells (1536..1808, 568..968)) next to chest 5301 (1808,504, looks opened). The chest ledge (reach: (1136,840) `ne 9` x5 -> (1792,512)) is a dead end above it. Other unconnected lower ledges (mm, 猜测 they chain up the east edge to B): (976..1664, 1488..1816), (1472..1744, 1016..1136), (1504..1664,1344..1424), (752..816,1784..1816). The south edge y>1816 is unseen. Dead ends checked by hand: (1584,984), (1664,736), (864,1776), entrance (224,1808).
- NEXT ideas: hidden 'o' events (5283 @888,1764 near the (864,1776) dead end, 5299, 5300, 5288 @1536,1536, 5281 @1472,1408, 5275...) are invisible in `look -e`; try `search` facing each from every side (maybe stairs/switches). Walk every ledge END by hand with HD shots (see the tree-hole rule). Roaming monsters respawn a lot: nav ping-pongs; the Ox Demon (roams ~ (750,390) and (1490,230)) beat auto-fight once (retry used); boss.py beats it.
- Supplies: 灵儿 839/839 HP 764/783 MP; 李逍遥 1000/1000, 924/1000; 阿奴 876/876, 680/719. 蜂王蜜 ~21 (mp.py uses them), 蟠果 2, 龙涎草 3, 观音符 3, 圣灵符 1. Cash 109k. No shop nearby (Dali siege ended? unchecked). Field heal: tools/heal.py.
- Standing instructions (carry on): autochain night, 老邢: keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; NEVER `pgrep -x repal`/`kill $(pgrep -x repal)`: 老邢's own repal (~/Projects/pal/local_play/repal) also matches; launch in background, save `$!`, check `ps -p PID -o args` and stop ONLY that PID with kill -TERM; never pkill -f/pgrep -f; goto disabled; save/replay-export take bare file names; heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look; shell `sleep` > 110 s gets backgrounded; the Bash tool shell is zsh (put loops in bash scripts); `grep` here is ugrep (no `(?!` lookahead: that broke a dialog loop and skipped ~25 story lines in s150).

## Session 149 state (2026-12-25, headless, RePal v0.6.18 + packs_v11) -- siege sweep: Qilin cave fully mapped, NPCs re-talked, altar still inert
- Game RUNNING headless: save `agent_play_ch3_s149_stop.json` (s272 Nuwa Altar (Siege) top platform (1168,1048); party 赵灵儿 L37 + 李逍遥 L71 + 阿奴 L52, all full). Replays ch3_s149_a/b.repal. Shots shots/s149_altar_top.png, s149_altar_guard.png. Helpers blog/s149/: sweep.py (tour waypoints, talk every visible non-exit event once, fights; `sweep.py mm` = waypoints from mm_<scene>.json walked by nav), drive.sh (sweep, continue in whatever scene it lands; SKIP="ids"), q.py (raw cmd -> err/mode/prompt), ep*/ = edgeprobe scratch.
- s266 Qilin cave (已验证): edgeprobe DONE, 5353 cells (x160..1840 y112..1856, far bigger than S148's 978), incl. the old Qilin spot (1584,1448): no events except exit 4867 (its trigger zone is wide: up to ~5 tiles around (1776,1320)), no fights. Ids 4865/4866 never appeared. Dead end.
- Re-talk sweep (已验证, all one-liners, nothing new): gate s259 (24 ids; 4696 "General Gai escorted the Chieftain and the civilians as they fell back into the temple", 4688 "Black Miao troops appeared out of nowhere"), forecourt s263 (22 ids, Gai 4835), temple hall s265 (chief 4855 still "But... how can you possibly do that?", 4856/4857/4859-4862/4864; 4863 NOT visible anywhere), chief's hall s267 (7 ids, enemies), chamber s271 (empty). NEW line: temple guard 4858 (912,1240, foot of the stairs) 1st talk "This is the entrance to the altar, the sacred ground where generations of our high priestesses prayed to heaven for blessings."; later talks "But... this altar has been abandoned for a long time." Re-walking the altar after that: no trigger.
- Plaza exit 4713 (528,1400) (never taken before) -> s268 room (arrive 1408,512; exit 4891): 246 cells, edgeprobe DONE, srchall 0 hits, no NPCs.
- Altar top platform s272: srchall (search at every blocked edge of all 194 platform cells) = 0 hits (已验证). Party leader on screen is Ling'er.
- NOT done yet: plaza s260 re-talk only partly (sweep_wp_260.json: ~61 waypoints left; mm waypoints near exits catch nav), residential s269 + pawnshop s270 not re-swept, s268 market rooms other than 4713's, find NPC 4863. Ideas: the trigger may need an item `use` at the altar (圣灵珠/灵珠 on the centre? 猜测) or a talk with the party (Ling'er) at the top; ask the main agent's scout to try `use <item>` at the altar centre.
- Route: temple entrance (288,1392) `ne 9` x4 -> hall NPCs visible at (928,992); nav.py 1824 1136 from the hall walks into the altar (4842). Altar: `ne 4` x11 up the causeway; if stuck at (1008,1176) do `nw 1` then `ne 4`. Back: `sw 4` x11 -> exit 4922 -> s265 (1744,1176).
- Supplies: 灵儿 753/753 HP 674/674 MP; 李逍遥 999/999, 990/999; 阿奴 835/835, 669/669. 蜂王蜜 21, 蟠果 2, 龙涎草 3, 观音符 3, 圣灵符 1. Cash 79k. Field heal: tools/heal.py. Dali shops closed (siege).
- Standing instructions (carry on): autochain night, 老邢: keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; stop only with kill -TERM $(pgrep -x repal); never pkill -f/pgrep -f; goto disabled; save/replay-export take bare file names; heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look; shell `sleep` > 110 s gets backgrounded; the Bash tool shell is zsh (unquoted $VAR does not word-split: put loops in bash scripts).

