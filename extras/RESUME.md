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

## Session 140 state (2026-12-24, headless, RePal v0.6.17) -- s240 EAST ROOM 2 EXPLORED (empty); underground entrance still not found
- Game RUNNING headless: save `agent_play_ch3_s140_stop.json` (s236 Palace Square (640,1600), next to exit 4399 -> s229). Replay ch3_s140.repal. Shots shots/s140_east_room2_tablet.png, s140_east_room2_corner.png, s140_west_wing_stairs.png, s140_stairs_fade.png, s140_inner_hall_pit.png.
- s236 exit 4401 (1328,1704) (step se from (1312,1696)) -> s240 "Palace East Room 2" (十年前·王宫东厢二) arrive (288,864), back exit 4469 (256,848) -> s236 (1280,1680). s240 = a closed diamond RING corridor (592 cells, x208..1840 y592..1312) around a solid block, Miao-script tablets on the walls, NO events besides the exit (dfs done=True, srchall hits=0, `search` facing the tablet at (896,1120) ne: nothing). Dead end (已验证).
- s236 dfs extended to 1199 cells (south part to y1776); no new events besides 4401 (已验证).
- `look` events only cover the 320x200 camera viewport. Missing ids are NOT just out of view: 4275 (s229), 4451 (s237), 4270 (s228) never showed although every cell was walked (猜测: inactive until a flag). Ids 4283-4381 belong to no visited scene: 猜测 the underground = s230-s234.
- s238 West Wing stairs (已验证 again, after visiting s240): stepping from the landing (880,1528) se, or from (864,1536) se, fades (cutscene ~45 ticks, no text) and puts Li at (832,1520). (880,1528) itself is safe. The stairs visibly go DOWN below the floor (shot s140_west_wing_stairs.png): 猜测 this is the underground entrance and it needs a flag.
- Elder Shi 4278 (s229, (1344,752)) is boxed in by the s229 gate exit zone: from (1312,784) `talk 4278` walks ne into s236 (已验证). (1312,800) ne and (1312,784) se are walls. 猜测: he is the guard to give the password to, and his spot is a map bug; or a leftover.
- Chinese scene names: s228 王宫内殿, s229 南诏王宫前院, s236 王宫广场, s237 王宫正殿, s238 王宫西偏殿, s240 王宫东厢二. No scene named 外殿 found yet (s227 "Palace Exterior" unknown, no way back to it seen).
- s237 north centre (1120,1008..1024) is a wall pillar between two alcoves; the `map` shows unreachable floor (~) behind it (已验证 map + shot s237n).
- Talked this session (nothing new): s236 captives 4421-4434, executioners 4423/4437, soldier 4422. s235 villagers 4397/4398 seen (NPCs, not exits).
- Supplies: Li L53 969/1001 HP, 960/964 MP (~97%), no fights. Soul-Ransom Lantern 1, Royal Jelly 7, Guanyin 3, Holy Spirit 1, Mystic Lingzhi 6, Dragon's Saliva 3, Heavenly Jade Dew 1, Mystic Gourd Pill 1, Immortal Peach 2, Mouseberry 14. Cash 21.5k. No shop in the past.
- Tools: s140/fade.py cmd... (steps; takes small shots during a cutscene). seenwalk over seen_238 walks onto the stair trigger and loops: hand-step in s238. zsh does not split "$pt": wrap loops in bash -c.
- Standing instructions (carry on): 老邢 "token大放送，不用省，不用问，也不用等": keep playing until the game is beaten, be exhaustive; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups by the player (the main agent may pass approved hints: "回到王宫外殿，往北正中央到地下宫殿"; underground 下层入口 -> 下层通道 meet 石长老, answer "青儿让你来采莲花" -> 祭坛 -> 藏宝室/天蛇杖; bring it to Empress Wu in s228); open EVERY chest; `search` sweeps in new towns; heal after EVERY fight; Li alone: heal early, keep MP for Sword God 370 on bosses; before any boss full HP/MP + fresh save; verify position with look; socket scripts read the greeting line first; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; replay-export takes a RELATIVE file name; branch agent-s<N> off origin/main + PR; wrap ~200k ctx; report CHAPTER_END when the 10-years-ago arc completes. After the past arc: return to Ling'er at the Holy Aunt's house s174 with the Flame Qilin Horn.

## Session 139 state (2026-12-24, headless, RePal v0.6.17) -- STILL LOOKING FOR THE UNDERGROUND PALACE (Sky Serpent Staff); every known exit tested
- Game RUNNING headless: save `agent_play_ch3_s139_stop.json` (s236 Palace Square (640,1600), next to exit 4399 -> s229). Save _a (s239). Replay ch3_s139_b.repal (whole session). Shots shots/s139_e.png (West Wing stairs), s139_cs.png (the fade). Dialogue s139/dlg.txt.
- Exits (已验证 by walking each): s236 4399 (592,1624) -> s229 (1280,784) gate; 4400 (464,1224) -> s239 "Palace East Room 1" (1152,1696) (back 4468); 4402 (1696,1440) -> s237 south door (704,1696) (back 4445); 4403 (960,1056) -> s237 (288,1456) (back 4446); 4404 (1344,1248) -> s238 "Palace West Wing" (704,1648) (back 4466). s229 4274 (1280,1536) -> s235 street (256,960). s228 4268 -> s237. The s229 gate exit zone is WIDE: any step ne of (1296,776) leaves.
- Explored by dfs (done=True): s228 (665 cells, only exit 4268, a water pool SE), s229 (1712 cells; a dead-end lane behind the palace to (1056,512)), s236, s237 (1625; the throne dais with King 4452 + hooded Cult Leader 4453 is walled off by soldiers), s238 (small room + stairs), s239 (676: corridor + a tablet room at (1536,1264)). `search` at the dead ends: nothing.
- ANOMALY (已验证, 3x): s238 West Wing stair landing: stepping onto (880,1528)/(896,1536) gives a fade (mode cutscene, ~125 ticks, no text) and puts Li back at (832,1520). A same-scene teleport loop. 猜测: the way down is here and needs a condition, or another approach cell. s139/st.py presses next through it.
- Elder Shi 4278 is listed at (1344,752) INSIDE the s229 gate exit zone, his sprite hidden by the gate pillar (HD crop: not visible). Unreachable: talk walks into the exit. 猜测: a leftover from the rally, not the guard.
- Missing event ids (猜测: hidden events that switch on later): s228 4270, s229 4275, s236 4401, s237 4451, s238 4467.
- Talked (nothing useful): s237 guards 4448/4449/4450, s229 soldiers, s236 captives + executioner, s235 villagers + soldiers 4383/4384, Empress Wu again ("Brave warrior... please be careful...").
- Untried ideas: talk to the s236 NPCs not reached (4421-4427, 4432-4434, 4437, 4415 body "could not reach"); s227 Palace Exterior (only 96 cells seen; reached by the soldiers' boat, the way back unknown); srchall.py walks out through exits at once (BACK FAILED): don't trust its "done".
- Supplies: Li L53 969/1001 HP, 960/964 MP (~97%), no fights this session. Soul-Ransom Lantern 1, Royal Jelly 7, Guanyin 3, Holy Spirit 1, Mystic Lingzhi 6, Dragon's Saliva 3, Heavenly Jade Dew 1, Mystic Gourd Pill 1, Immortal Peach 2, Mouseberry 14. Cash 21.5k. No shop in the past.
- Tools: s139/ta.py id... (talk + print lines; `talk` needs the NPC in the viewport), s139/st.py cmd... (steps, passes cutscenes), s139/grid.py (seen ascii), s138/w.py, goalwalk with AVOID="x,y;..." AVR=3 (it still wanders into exits otherwise).
- Standing instructions (carry on): 老邢 "token大放送，不用省，不用问，也不用等": keep playing until the game is beaten, be exhaustive; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups; open EVERY chest; `search` sweeps in new towns; heal after EVERY fight; Li alone: heal early, keep MP for Sword God 370 on bosses; before any boss full HP/MP + fresh save; verify position with look; socket scripts read the greeting line first; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; replay-export takes a RELATIVE file name (absolute paths are refused over TCP); branch agent-s<N> off origin/main + PR; wrap ~200k ctx; report CHAPTER_END when the 10-years-ago arc completes. After the past arc: return to Ling'er at the Holy Aunt's house s174 with the Flame Qilin Horn.

