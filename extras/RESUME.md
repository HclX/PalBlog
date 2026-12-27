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

## Session 155 state (2026-12-26, headless, RePal v0.6.18 + packs_v11) -- s286 hole checked from 4 sides; way forward still not found
- Game RUNNING headless (PID 21855, ours: check `ps -o pid,args -p 21855` shows --user-dir repal_profile). Save `agent_play_ch3_s155_stop.json` (s290 Dungeon 6 (1648,648), east wall of the north room; party Ling'er L60 + Li L91 + A-Nu L72). Replays ch3_s155_a/b.repal.gz. Shots shots/s155_*.png (s155_hole_se/c/d = s286 SE corridor with barred windows, s155_g/h = hole from the west band, s155_l2/l3 = hole from the NE band, s155_j/m/n = s288 causeways, s155_top = s286 top room).
- s286 hole (verified by shots): it is a walled block in the middle of the north area. SE face = the corridor (1488,872)->(1104,1080) with barred windows; `nw` + `search` at all 27 corridor cells: nothing. From the NE band (1424,632)/(1520,680) its inside renders as BLACK void (no floor). From the west band (832,672)/(736,720) a floor strip shows SE of a double wall around (830..990, 710..800); no route to it found. Chest 5102, soldiers 5090/5091 and ghost 5089 sit inside. 猜测: parked/dormant events, or entered from somewhere not found yet. s285 exits 5069 AND 5070 both really lead to s286 (1168,1048) (verified 5069 by walking).
- Also verified: hub npc 5019 (1088,1744) has no sprite; standing on it, talk + search facing se/sw = nothing. s290 sprite-less objects 5216 (1472,528, above the room's top corner) and 5215 (1680,632, east wall): search facing them from (1488,568)/(1456,568)/(1632,640) + talk = nothing. s286 top-room corner (1152,400) search nw/ne = nothing. s288 chest 5168 = empty. Green ghosts are monsters (5018 = Beast Warrior fight). Blue flame 5075 not on screen at its spot (roams).
- OPEN: s288 chest 5169 (1152,464) is on a separate causeway block (seen in s155_n from (1264,584), water between); no route found. s288/s279 minimaps print WATER as '.', so mm BFS/comps are useless there: walk by the `walk={}` numbers and shots. Hub s279 never swept with shots (mm all '.'): the swirl emblem by the s293 arrival (1408,704) not searched; hub north (y<600) unknown. Next: sweep the hub by shots + search the swirl emblem (and `use` pearls facing it), then s288 causeways toward 5169, then s289 exit 5173 (912,1912) (never taken; 猜测 back to s287).
- Fights: wk.sh/boss.py hand-play still fine (King Wu's Guard won in 1 round with Blast Gu).
- Helpers: blog/s155/mm.py SCENE X0 Y0 X1 Y1 [x,y=c ...] (print mm region with x ruler and marks), comps.py SCENE (mm components + events). mw2.py needs `/tmp/blocked_<sc>.json` cleared when it says "no path" wrongly (old blocked edges cut real links; backups /tmp/blocked_*.bak*).
- Supplies: HP 100% all, MP Ling'er 82% / Li 83% / A-Nu 87%. Royal Jelly ~21, Soul-Reviving Incense 1+, Celestial Dew, 2 Life-Extending Dew. Cash 269k. No shop nearby.
- Standing instructions (carry on): autochain night, keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11` and `--user-dir ~/Projects/test/repal_profile/RePal`; 老邢 runs his own repal (~/Projects/pal/local_play): NEVER kill by name (no pkill, pgrep -x/-f), stop ONLY PID 21855 with kill -TERM; goto disabled; save/replay-export take bare file names; heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look; HD shots cost ~1.5k tokens each (use `shot --small` for scouting); shell `sleep` > 110 s gets backgrounded; Bash tool shell is zsh; `grep` is ugrep. When stuck: not a map bug -> stand at every band tip (map edges too), bring every never-seen block on screen, talk to everyone, search every prop (--obs fair hides sprite-less objects).

## Session 154 state (2026-12-26, headless, RePal v0.6.18 + packs_v11) -- EXIT 5252 REACHED; Nanzhao Palace dungeons 1-6 swept, way forward not found yet
- Game RUNNING headless (PID 21855, ours: check `ps -o pid,args -p 21855` shows --user-dir repal_profile). Save `agent_play_ch3_s154_stop.json` (s286 Dungeon 2 (1264,552), party Ling'er L59 + Li L90 + A-Nu L71, healed). Replays ch3_s154_a/b/c.repal.gz. Shots shots/s154_*.png (s154_found = the corner that joins the lower ledge, s154_ledge, s154_hub, s154_dungeon6, s154_d1).
- s292 SOLVED (verified by walking): the lower ledge B joins the main area at the far EAST edge: from (1744,1000) (tip of the band that runs up from (1504,1136) `ne 15`) walk `ne 3` -> (1792,976), then the ledge goes nw/ne up to (1808,584); exit 5252 (1840,552) -> s293 Undersea Passage 3 (240,1736). Cause of the 5-session block: those edge cells were never on screen (nobody stood within 160 px), so mm had a gap there.
- Route on: s293 exit @(304,280) -> s279 Undersea Hub (1408,704) (huge dark open floor + stone structure). Hub exits: 5006 (1760,1600) <-> s288 Dungeon 4; 5007 (752,632) / 5008 (992,752) <-> s290 Dungeon 6; 5009 (1472,656) <-> s293. s288 5126 <-> s287 Dungeon 3 (5107); s287 5106 <-> s285 Dungeon 1 (arrive on a lion platform 5065 (1040,712): stepping on it = lift back to s287), 5108 <-> s289 Dungeon 5 (dead end). s285 north doors: 5066/5067 <-> s286 south room (5082/5083), 5068 <-> s286 north area (5084), 5069 and 5070 both <-> s286 band near 5085.
- Opened (verified): s290 Taiji Sword (Li), Nether Serpent Staff (A-Nu), Azure Dragon Armor (Ling'er); hub Venom Dragon Gall, Nine-Yin Powder, Explosive Gu; s288 ten Gu/poison chests (Golden Silkworm Gu, Three-Corpse Gu, Peacock Gall, Crane-Crown Poison, Shadowless Poison, Blood Begonia, Heartbreak Grass, Jade-Blood Silkworm, Stealth Gu, 9 Gu Worms; 5172 empty); s287 2x Life-Extending Dew; s289 Soul-Redeeming Lamp, Soul-Reviving Incense, Snow Lotus Seed, Sky-Piercing Helm (Li), Dragon Saliva Herb, Celestial Dew; s286 Spirit Gourd Elixir, Royal Jelly, Puppet Bug. Re-geared from the bag: Ling'er Sky Serpent Staff + Sacred Spirit Cloak + Tigerskin Boots + Jade-Gold Hairpin; Li Dragon Cloak; A-Nu Vermilion Bird Garb + Phoenix Cloak + Pearl Coronet.
- OPEN: chest 5102 (1152,656) in s286 sits on a lone '.' cell inside a '~' (unreachable) zone next to a big never-seen hole (x 920..1350, y 664..830) in the middle of s286. Not reached, not seen on screen yet. Next: look at that hole from every side (stand in the s286 north area near (944,616), (1200,536), and in the band (1328,880)), shot each; then sweep for unseen spots in s285/s287 (the s287 arrival (816,1128)), and talk to the floating blue flames (5029/5030 hub, 5075 s285, 5149/5150 s288; roaming, 猜测 monsters) and the green ghost 5144 (s288).
- Fights: "bearded soldier" events = Dark Shaman + King Wu's Guard groups; pal.py auto-fight LOST one (retry used, then won by hand). s154/wk.sh now hand-plays EVERY battle with s150/boss.py, heals and tops MP up after.
- Helpers (blog/s154/): ab.py (absorb minimap into mm_<scene>.json, record events with visuals in /tmp/ev_SC.json, fence exits, never overwrite exits/walls), ex.py [rounds] (frontier explorer: hand-walk runs, marks blocked cells as walls /tmp/wall_SC.json and visited edge goals /tmp/bad_SC.json), mw2.py SCENE X Y [rounds] (mw.py + absorb; BFS refuses exit cells except near the target), ch.sh SCENE ID.. (walk next to event + talk), fr.py SCENE X Y (frontier count), pr.py (s292 region print). NOTE: /tmp files vanish on reboot.
- Supplies: HP 100% all, MP Ling'er 85% / Li 82% / A-Nu 91%. Royal Jelly 21, Soul-Reviving Incense 1+, Celestial Dew, 2 Life-Extending Dew. Cash 253k. No shop nearby.
- Standing instructions (carry on): autochain night, keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11` and `--user-dir ~/Projects/test/repal_profile/RePal`; 老邢 runs his own repal (~/Projects/pal/local_play): NEVER kill by name (no pkill, pgrep -x/-f), save `$!` at launch and stop ONLY that PID with kill -TERM; goto disabled; save/replay-export take bare file names; heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look; shell `sleep` > 110 s gets backgrounded; Bash tool shell is zsh (loops in bash scripts); `grep` is ugrep (no `(?!` lookahead). When stuck: not a map bug -> bring every never-seen block next to walkable ground onto the screen (stand within ~160 px x / 100 px y), talk to everyone, search every prop.

## Session 152 state (2026-12-26, headless, RePal v0.6.18 + packs_v11) -- still stuck in s292; exit 5252 NOT reached
- Game RUNNING headless (PID 21855). Save `agent_play_ch3_s152_stop.json` (s292 (1744,1448) SE tip of the south zigzag band, party Ling'er L48 + Li L79 + A-Nu L60, healed). Replay ch3_s152_a.repal.gz. Helpers: s150/*.sh, s150/gaps.py SCENE X Y (component gaps from mm), s152/ep (edgeprobe2 scratch).
- Done (verified): hidden chests 5295 (search from (1696,352) facing ne = Moon-Witch Saber #188), 5300 Holy Spirit Talisman, 5303 Spirit Gourd Elixir. 5269 trigger (1536,560): stood on it, nothing. South band walked by hand to its tips: (672,1904) V tip, (1744,1448) east tip: both dead ends, search nothing; trigger 5285 (672,1888) walked over, nothing.
- Geometry (mm, verified by gaps.py): exit comp B (102 cells (1536..1808,568..968)) + comp 68 cells ((1472..1744,1016..1240)) form ONE chain running down the east side; its south tip is ~(1680,1240), unseen beyond. Nearest reachable cells: (1536,1248) (tip, ne/se blocked, search nothing) and (1392,1144). Bands are separated by 2-3 wall/void cells. edgeprobe2 BOX east (1440..1900,440..1300) found no hop (seed was partial, run killed before finishing).
- Ideas left: finish edgeprobe2 with ALL A cells seeded (s152/ep/seen_u.json) over the whole map incl. west/north; the chain's south tip (1680,1240) vs G ledges below (1664,1424); ask whether another scene (s291, Nanzhao palace) holds the trigger.
- Supplies: all ~full (HP 100%, MP ~90%), 蜂王蜜 21, cash 164k.
- Standing instructions: same as S150 block below (autochain night, one load only, never kill by name, goto disabled, ugrep no lookahead).

