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

## Session 156 state (2026-12-26, headless, RePal v0.6.18 + packs_v11) -- s288 chest 5169 reached; s289 5173 = back door; jail in s286 still sealed
- Game RUNNING headless (PID 21855, ours: check `ps -o pid,args -p 21855` shows --user-dir repal_profile). Save `agent_play_ch3_s156_stop.json` (s286 Dungeon 2 (1600,720), east end of the corridor along the jail's NE face; party Ling'er L62 + Li L91 + A-Nu L73). Replays ch3_s156_a/b.repal.gz. Shots shots/s156_c6 (chest pillar), s156_c11, s156_w1 (jail west pillars + floor strip), s156_h1 (barred corridor), s156_hub1 (hub north = void).
- Closed this session (verified by walking): s289 exit 5173 -> s287 (1136,952) (back door). s288 chest 5169 = Demon-Eating Bug; route: causeway tip (1104,616) `nw 10` `nw 3` -> (896,512) `ne 9` `ne 2` -> (1072,424) `se 4` (that NE turn was never on screen before). Hub north of the serpent wall: floor ends in void at (1392,600). s285 5070 -> s286 (1168,1048). Serpent wall: every remaining usable key item = "No effect." (list in notes). Jail NE face: `sw`+`search` at all 22 cells (1264,552)->(1600,720): nothing.
- Viewport is 320x200 WORLD px (small shot 640x400 = 2x scale, HD 4x): screen->world = party + (sx-320)/2, (sy-200)/2 for small shots. S155's "chest in the water" was this scale error.
- OPEN leads (猜测): (1) s286 jail: floor strip SE of the west pillars ((786,765)->(900,810)) seen, not reached; find its other end (blank mm region x 900-1250, y 760-1100 west of the barred corridor). Missing s286 ids 5088/5101 (sprite-less?). (2) Scenes s280-s284 (event ids 5047-5064) are not reached by any known exit. (3) Blue flames 5029/5030 (hub), 5149/5150 (s288): not seen at their spots, never talked to. (4) s291 chest 5247 on a parallel ledge west of tip (288,704): try the band-tip rule there (s288/s292 both had unseen turns at the tip).
- mw2.py LEAKS through exits (hub 5009 pit -> s293, hub 5006 -> s288) and then writes the new scene's blocked edges into the old scene's /tmp/blocked_<sc>.json. Keep /tmp/blocked_279.json at its first 254 entries (incl. the 5009 fence); clean after any leak. In the hub, walk to the serpent wall by hand: from arrival (1408,704) `nw 3` `ne 6`.
- Supplies: HP 100% all, MP Ling'er 84% / Li 77% / A-Nu 92%. Royal Jelly ~21, Soul-Reviving Incense 1, Soul-Ransom Lantern 1, Celestial Life Dew 2, Immortal Peach 3, Mystic Gourd Pill 3. Cash 283k. No shop nearby.
- Standing instructions (carry on): autochain night, keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11` and `--user-dir ~/Projects/test/repal_profile/RePal`; 老邢 runs his own repal (~/Projects/pal/local_play): NEVER kill by name (no pkill, pgrep -x/-f), stop ONLY PID 21855 with kill -TERM; goto disabled; save/replay-export take bare file names (shot needs .png); heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look; HD shots cost ~1.5k tokens each (use `shot --small`); shell `sleep` > 110 s gets backgrounded; Bash tool shell is zsh (use ${=var} to split); `grep` is ugrep. Don't `use` consumables at doors (they get eaten). When stuck: not a map bug -> stand at every band tip (map edges too), bring every never-seen block on screen, talk to everyone, search every prop (--obs fair hides sprite-less objects).

## Session 155 state (2026-12-26, headless, RePal v0.6.18 + packs_v11) -- s286 hole checked from 4 sides; way forward still not found
- Game RUNNING headless (PID 21855, ours: check `ps -o pid,args -p 21855` shows --user-dir repal_profile). Save `agent_play_ch3_s155_stop2.json` (s279 hub (1456,632), facing the serpent emblem wall; party Ling'er L60 + Li L91 + A-Nu L72). Replays ch3_s155_a/b/c.repal.gz. Shots s155_swirl/s155_swirl2 (small) = the emblem. Shots shots/s155_*.png (s155_hole_se/c/d = s286 SE corridor with barred windows, s155_g/h = hole from the west band, s155_l2/l3 = hole from the NE band, s155_j/m/n = s288 causeways, s155_top = s286 top room).
- s286 hole (verified by shots): it is a walled block in the middle of the north area. SE face = the corridor (1488,872)->(1104,1080) with barred windows; `nw` + `search` at all 27 corridor cells: nothing. From the NE band (1424,632)/(1520,680) its inside renders as BLACK void (no floor). From the west band (832,672)/(736,720) a floor strip shows SE of a double wall around (830..990, 710..800); no route to it found. Chest 5102, soldiers 5090/5091 and ghost 5089 sit inside. 猜测: parked/dormant events, or entered from somewhere not found yet. s285 exits 5069 AND 5070 both really lead to s286 (1168,1048) (verified 5069 by walking).
- Also verified: hub npc 5019 (1088,1744) has no sprite; standing on it, talk + search facing se/sw = nothing. s290 sprite-less objects 5216 (1472,528, above the room's top corner) and 5215 (1680,632, east wall): search facing them from (1488,568)/(1456,568)/(1632,640) + talk = nothing. s286 top-room corner (1152,400) search nw/ne = nothing. s288 chest 5168 = empty. Green ghosts are monsters (5018 = Beast Warrior fight). Blue flame 5075 not on screen at its spot (roams).
- OPEN: s288 chest 5169 (1152,464) is on a separate causeway block (seen in s155_n from (1264,584), water between); no route found. s288/s279 minimaps print WATER as '.', so mm BFS/comps are useless there: walk by the `walk={}` numbers and shots. Hub emblem (verified): the 'swirl' by the s293 passage is a big carved SERPENT circle on a wall NE of the s293 opening; stand at (1456,632) facing ne (blocked): search = nothing, `use` of all 6 pearls (260, 263-267) = "No effect." 猜测 a sealed gate opened by a story event or another key item (try every key item in the bag next). Hub never swept with shots (mm all '.'); hub north (y<600) unknown. Next: try remaining key items at the emblem, sweep the hub by small shots, then s288 causeways toward 5169, then s289 exit 5173 (912,1912) (never taken; 猜测 back to s287).
- Fights: wk.sh/boss.py hand-play still fine (King Wu's Guard won in 1 round with Blast Gu).
- Helpers: blog/s155/mm.py SCENE X0 Y0 X1 Y1 [x,y=c ...] (print mm region with x ruler and marks), comps.py SCENE (mm components + events). mw2.py needs `/tmp/blocked_<sc>.json` cleared when it says "no path" wrongly (old blocked edges cut real links; backups /tmp/blocked_*.bak*).
- Supplies: HP 100% all, MP Ling'er 82% / Li 83% / A-Nu 87%. Royal Jelly ~21, Soul-Reviving Incense 1+, Celestial Dew, 2 Life-Extending Dew. Cash 269k. No shop nearby.
- Standing instructions (carry on): autochain night, keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11` and `--user-dir ~/Projects/test/repal_profile/RePal`; 老邢 runs his own repal (~/Projects/pal/local_play): NEVER kill by name (no pkill, pgrep -x/-f), stop ONLY PID 21855 with kill -TERM; goto disabled; save/replay-export take bare file names; heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look; HD shots cost ~1.5k tokens each (use `shot --small` for scouting); shell `sleep` > 110 s gets backgrounded; Bash tool shell is zsh; `grep` is ugrep. When stuck: not a map bug -> stand at every band tip (map edges too), bring every never-seen block on screen, talk to everyone, search every prop (--obs fair hides sprite-less objects).

