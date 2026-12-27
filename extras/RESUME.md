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

## Session 153 state (2026-12-26, headless, RePal v0.6.18 + packs_v11) -- s291/s292 still no route past exit 5252
- Game RUNNING headless (PID 21855). Save `agent_play_ch3_s153_stop.json` (s291 Undersea Passage 1 (880,632), party Ling'er L55 + Li L85 + A-Nu L66, healed; roaming monsters give fast levels). Replay ch3_s153_a.repal.gz. Helpers: s150/mw.py SCENE X Y (mm BFS, hand-walk 1 run at a time via wk.sh, marks 0-move edges blocked in /tmp/blocked_SC.json; use it, NOT nav.py: nav ping-pongs on bogus mm links + roaming fights), s153/ep.
- Done (verified): the 3 sprite-less s291 'npc' objects: 5248 (1248,768, talk from (1264,776)) = hidden chest, Phoenix Cloak; 5250 (320,352) = hidden chest, Venom Dragon Gall; 5247 (176,760) is a chest seen on screen on a separate lower-left ledge (mm comp of 21 cells (176..352,760..832)), 6 sw-steps SW of the dead-end tip (288,704) (192,752 is its nearest cell); sw/nw from the tip blocked, search nothing. NOT reached. 5241 @ (248,300) = plain monster (Plague God).
- s291 layout: main comp 1778 cells; same pattern as s292: parallel ledges 5-6 cells off the main band (comps (176,760) 21 cells, (528..672,1048..1120) 26 cells, (432..480,928..936) 7 cells) visible, unreachable. s291 SW tip (192,1680) = arrival from s235 (exit @864,1264 -> s291 (240,1672)); dead end, searched. edgeprobe2 BOX (200,620,520,900): no untested edges, no hops. Full-map edgeprobe2 hung inside a battle (killed by TERM).
- Not done: s292 east ledge recheck (nothing in s291 changed, so unchanged); search at tips of s291 ledges (432,520)/(304,328)/(1696,800)/(1248,384) (the only mm frontier cells besides (624,1352..1480), walked to a dead end).
- Ideas: ask whether RePal bug (parallel unreachable ledges in both s291 and s292 hold chest 5247 and exit 5252) -> file issue with the pathfinder diagnosis; or other quest/scene lead (Dali, Nanzhao street s235) the main agent knows.
- Supplies: all full (HP 100%, MP 90%+), Royal Jelly 21, cash 185k.
- Standing instructions: same as S150 block below (autochain night, one load only, never kill by name, never pgrep -f either, goto disabled, ugrep no lookahead).

## Session 152 state (2026-12-26, headless, RePal v0.6.18 + packs_v11) -- still stuck in s292; exit 5252 NOT reached
- Game RUNNING headless (PID 21855). Save `agent_play_ch3_s152_stop.json` (s292 (1744,1448) SE tip of the south zigzag band, party Ling'er L48 + Li L79 + A-Nu L60, healed). Replay ch3_s152_a.repal.gz. Helpers: s150/*.sh, s150/gaps.py SCENE X Y (component gaps from mm), s152/ep (edgeprobe2 scratch).
- Done (verified): hidden chests 5295 (search from (1696,352) facing ne = Moon-Witch Saber #188), 5300 Holy Spirit Talisman, 5303 Spirit Gourd Elixir. 5269 trigger (1536,560): stood on it, nothing. South band walked by hand to its tips: (672,1904) V tip, (1744,1448) east tip: both dead ends, search nothing; trigger 5285 (672,1888) walked over, nothing.
- Geometry (mm, verified by gaps.py): exit comp B (102 cells (1536..1808,568..968)) + comp 68 cells ((1472..1744,1016..1240)) form ONE chain running down the east side; its south tip is ~(1680,1240), unseen beyond. Nearest reachable cells: (1536,1248) (tip, ne/se blocked, search nothing) and (1392,1144). Bands are separated by 2-3 wall/void cells. edgeprobe2 BOX east (1440..1900,440..1300) found no hop (seed was partial, run killed before finishing).
- Ideas left: finish edgeprobe2 with ALL A cells seeded (s152/ep/seen_u.json) over the whole map incl. west/north; the chain's south tip (1680,1240) vs G ledges below (1664,1424); ask whether another scene (s291, Nanzhao palace) holds the trigger.
- Supplies: all ~full (HP 100%, MP ~90%), 蜂王蜜 21, cash 164k.
- Standing instructions: same as S150 block below (autochain night, one load only, never kill by name, goto disabled, ugrep no lookahead).

## Session 151 state (2026-12-26, headless, RePal v0.6.18 + packs_v11) -- still stuck in s292 Undersea Passage 2; exit 5252 NOT reached
- Game RUNNING headless (our PID from S151 launch; check `ps -o pid,args -p`). Save `agent_play_ch3_s151_stop2.json` (s292 (608,128) top-left, party Ling'er L45 + Li L76 + A-Nu L57, healed). Replays ch3_s151_a/b.repal. Helpers added in blog/s150/: ta.sh ID.. (talk + read lines + heal), de.sh X Y (nav + bump/search 4 dirs + shot).
- Done (verified): all hidden chests opened: 5299 Mystic Lingzhi, 5302 Vermilion Bird Garb, 5296 Spirit Gu, 5304 Jade Lotus Balm, 5297 Immortal Peach, 5298 Dragon Cloak; 5301 is empty. No key item. `talk <id>` only works for events currently in view (silent otherwise). Green ghosts (5253..5286) are plain roaming monsters (talk = fight). Pearls `use` at chest-ledge end: "No effect". Bump+search at ledge ends (1792,512), (864,1776), (1584,1000), (736,176), (736,1856), (1664,1472), (1312,400): nothing. dfs TRYALL BOX east (1400..1860,480..1100): 99 cells, no hop cells. Walk by walk: exit 5252 sits on a parallel lower band east of the chest ledge, separated by a 2-cell wall (map shows `# #` then band with `>`), the band's far ends are unseen. Full-map dfs TRYALL started but was interrupted by an Ox Demon-like battle loss (retried, ok).
- Ideas left: full-map dfs TRYALL JUMP logging with NOFIGHT=1 (only 164 of ~3000 cells covered); check south of y=1816 and the unlisted tips (1440,400); ask the main agent whether a different exit/quest (back in s291/Nanzhao palace) triggers a bridge.
- Supplies: Ling'er 760/907 HP before heal (healed after), MP ~830/840; Li full; A-Nu 729/744 MP. 蜂王蜜 ~21, cash 130k.
- Standing instructions: same as S150 block below (autochain night, one load only, never kill by name, relaunch with --packs-dir, goto disabled, ugrep no lookahead).

## Session 150 state (2026-12-25, headless, RePal v0.6.18 + packs_v11) -- ALTAR PUZZLE SOLVED (rain ritual, Ox Demon), now lost in Nanzhao Palace - Undersea Passage 2 (s292)
- Game NOT running (it was gone after an API-limit pause; relaunch from save `agent_play_ch3_s150_stop.json`, the one start-of-session load) (s292 Undersea Passage 2 (224,1808), next to the entrance exit 5251; party 赵灵儿 L42 + 李逍遥 L74 + 阿奴 L55). Replays ch3_s150_a/b/c.repal. Shots shots/s150_rain.png, s150_pedestals.png, s150_palace1.png, s150_exit_ledge.png. Helpers blog/s150/: nv.sh X Y [rounds] (nav + auto-fight + heal + MP top-up; Ox Demon -> boss.py), wk.sh "cmd".. (hand steps, look after each, fights), boss.py (hand plan: Ling'er War God 351 / Five-Qi 300, Li Sword God 363, A-Nu Blast Gu 374 / heals), mp.py (Royal Jelly when MP<40%), mmrun.py SCENE x0 y0 x1 y1 (mm BFS -> step runs), mmimg.py SCENE x y (component picture, /tmp/mm<scene>.png; s150/mm292.png).
- Altar (已验证): tablet 4924 inscription = west Wind, east Thunder, south Earth, north Fire, centre Water (flood) last; screen-up = north. `use 260` at the tablet, then pearls on 4925 W / 4927 E / 4928 S / 4926 N / 4929 centre, water last -> rain ritual + Ox Demon (easy) -> s291. All pearls came back to the bag afterwards; Water re-equipped on Li, Earth on A-Nu.
- s291 Undersea Passage 1: done (exit 5222 (1856,528) -> s292). s292: exits 5251 (176,1816, back) and 5252 (1840,552, forward, 猜测). 5252 sits on a LOWER ledge (yellow comp B, 102 cells (1536..1808, 568..968)) next to chest 5301 (1808,504, looks opened). The chest ledge (reach: (1136,840) `ne 9` x5 -> (1792,512)) is a dead end above it. Other unconnected lower ledges (mm, 猜测 they chain up the east edge to B): (976..1664, 1488..1816), (1472..1744, 1016..1136), (1504..1664,1344..1424), (752..816,1784..1816). The south edge y>1816 is unseen. Dead ends checked by hand: (1584,984), (1664,736), (864,1776), entrance (224,1808).
- NEXT ideas: hidden 'o' events (5283 @888,1764 near the (864,1776) dead end, 5299, 5300, 5288 @1536,1536, 5281 @1472,1408, 5275...) are invisible in `look -e`; try `search` facing each from every side (maybe stairs/switches). Walk every ledge END by hand with HD shots (see the tree-hole rule). Roaming monsters respawn a lot: nav ping-pongs; the Ox Demon (roams ~ (750,390) and (1490,230)) beat auto-fight once (retry used); boss.py beats it.
- Supplies: 灵儿 839/839 HP 764/783 MP; 李逍遥 1000/1000, 924/1000; 阿奴 876/876, 680/719. 蜂王蜜 ~21 (mp.py uses them), 蟠果 2, 龙涎草 3, 观音符 3, 圣灵符 1. Cash 109k. No shop nearby (Dali siege ended? unchecked). Field heal: tools/heal.py.
- Standing instructions (carry on): autochain night, 老邢: keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; NEVER `pgrep -x repal`/`kill $(pgrep -x repal)`: 老邢's own repal (~/Projects/pal/local_play/repal) also matches; launch in background, save `$!`, check `ps -p PID -o args` and stop ONLY that PID with kill -TERM; never pkill -f/pgrep -f; goto disabled; save/replay-export take bare file names; heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look; shell `sleep` > 110 s gets backgrounded; the Bash tool shell is zsh (put loops in bash scripts); `grep` here is ugrep (no `(?!` lookahead: that broke a dialog loop and skipped ~25 story lines in s150).

