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

## Session 148 state (2026-12-24, headless, RePal v0.6.18 + packs_v11) -- THE ALTAR FOUND (s272 Dali - Nuwa Altar (Siege)) but its story trigger has NOT fired yet
- Game RUNNING headless: save `agent_play_ch3_s148_stop.json` (s273 Fire Qilin Cave - Outer (Siege) (656,456), next to exit 4936 -> s266; party 赵灵儿 L36 + 李逍遥 L70 + 阿奴 L51, all full). Replays ch3_s148_a.repal (start), ch3_s148_b.repal. Shots shots/s148_altar.png, s148d.png (altar top). Helpers blog/s148/{tkf.sh (talk ids + fight + next), exloop.sh}.
- Kit (已验证 by `status`): 水灵珠 #265 is EQUIPPED on 李逍遥 (not in the bag). Bag has 风263/雷264/火266 灵珠, 圣灵珠 260. 土灵珠 267 on 阿奴.
- ALTAR (已验证): s265 temple exit 4842 @(1824,1136) -> s272 arrive (480,1488). Easiest: from the temple entrance (368,1352) `nav.py 1552 1144` walks straight there (24 hops; S147's "dead-end corridor" was wrong). Main agent's scout also found it. In s272: causeway `ne 4` x6 (stair jumps 4930-4935), then `ne 4` x5 -> altar top platform x976..1280 y960..1144 (raised centre square ~(1136,1048)). Back: exit 4922 @(400,1528).
- s272 swept (已验证): TRYALL step-1 dfs over ALL 185 platform cells + 554 lower cells (x416..1280 y960..1544): NO events except exits 4922/4930-4935, no cutscene, `search` at the centre = nothing. Ids 4923-4929 never appear (hidden actors/triggers?). s265 ids 4843/4844 still unseen.
- Talked again after the altar visit (已验证): chief 4855 still only "But... how can you possibly do that?"; hall NPCs 4856-4864 (Tang Yu 4859 "Miss A-Nu! Thank goodness you're safe!") one line each, nothing new.
- Other new places (已验证): plaza s260 exit 4715 @(1712,824) -> s273 Fire Qilin Cave Outer (Siege) -> 4936 @(608,432) -> s266 Fire Qilin Cave Depths (Siege) (arrive (1728,1296), exit back 4867 @(1776,1320)). s266 dfs step 2 "done" 978 cells x928..1824 y112..1296, no events, no fights; ids 4865/4866 unseen; normal-time Qilin sat at (1584,1448) (south of anything we reached: 1-cell lanes / edgeprobe not run). Plaza 4708 @(1648,1480) -> s268 small market pocket (exit 4886); 4711 @(1584,1192) -> s268 interior (608,864), empty (225 cells). Chief's chamber s271: 255 cells, empty. Plaza/hall soldiers: many "bearded soldier in blue" / some "girl in red headscarf" are enemies (Miao fights, easy).
- NEXT ideas: (1) ask the main agent's scout to BFS s272 from the stop save for any mode change (cutscene/dialog) and to locate 4923-4929 / 4843-4844; (2) edgeprobe s266 south (Qilin, ids 4865/4866) and talk to the Qilin; (3) gate s259 NPCs 4688/4689/4663/4664 and residential s269 NPCs not re-talked after the vision; (4) Holy Aunt s174 is unreachable during the siege (bridge sealed).
- Route stop -> temple: s273 nav 240 1624, `sw 3` -> plaza (1664,864); plaza: AVOID (512,912) forecourt exit when navving (it caught nav 3 times); from (448,1056) nav to the east works; forecourt exit is at the plaza's north-west (496,936)->`ne 2`. Forecourt nav 1376 704 -> temple.
- Supplies: 灵儿 734/734 HP 661/661 MP; 李逍遥 1003/1003, 965/999; 阿奴 820/820, 661/661. 蜂王蜜 21, 蟠果 2, 龙涎草 3, 观音符 3, 圣灵符 1. Cash 75k. Field heal: tools/heal.py. Dali shops closed (siege).
- Standing instructions (carry on): autochain night, 老邢: keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; stop only with kill -TERM $(pgrep -x repal); never pkill -f/pgrep -f; goto disabled; heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look; `save`/`replay-export` take a bare file name (absolute paths silently fail) and land in repal_profile/RePal/agent_out/; shell `sleep` > 110 s gets backgrounded.

## Session 147 state (2026-12-24, headless, RePal v0.6.18 + packs_v11) -- Nuwa temple cutscene done (Ling'er's mother's spirit); NEXT TRIGGER ("the altar") NOT FOUND
- Game RUNNING headless: save `agent_play_ch3_s147_stop.json` (s265 Dali - Nuwa Temple (Siege), hall stairs (1040,872); party 赵灵儿 L34 + 李逍遥 L69 + 阿奴 L50). Replay ch3_s147_a.repal. Helpers blog/s146/{to.sh,fl2.py,tk_all.sh (talk ids + next, prints STORY)}; blog/s147/ = dfs scratch.
- Story (已验证): route gate s259 -> plaza s260 (exit 4706 (512,912)) -> forecourt s263 (exit 4813 (1376,704)) -> temple s265 (arrive (288,1392); `ne 9` x6, nav 928 944, then `ne 4`,`ne 2`,`ne 3`,`se 2`,`ne 4` -> statue platform (1200,744)). Walking `se 2` there triggered s264 cutscene: 巫后 spirit to Ling'er: "carry on my last wish: dissolve the hatred between our two peoples with love"; Ling'er: "Let's go to the altar! I'll do as Mother did and cast the spell to pray to heaven for rain." After it White Miao Chief 4855 says new lines (Ling'er: "Leave everything to me. I will put an end to this war."). `search` on the platform = only "Statue of Empress Wu".
- The "altar" was NOT found. Checked (已验证, all dead ends/empty): temple s265 stair network (exits 4845-4854 are in-scene stair jumps; long ne corridor (1104..1552, 904..1144) is a dead-end ledge, dfs TRYALL closed); forecourt s263 NPCs; Chief's Hall s267 (outdoor path, fights, exit 4869 -> s271 chief chamber: empty, dfs not finished at 90 s); plaza exits 4707/4709/4714/4710 -> empty shop interiors s268; residential s269 exits 4895/4897 -> pawnshop interiors s270 (empty); s259 west end (160,480): bridge visible but sealed (exit 3594 gone in siege); exit 4660 -> normal s214 (known dead end). Not yet done: finish dfs of s271 (chamber), talk to plaza/gate/residential NPCs one by one (many are enemy sprites that fight), unseen siege scenes s261/s262/s266 (s266 ids 4865-4867 probably the altar; event ids 4842-4844 of s265 never seen: hidden trigger?).
- Ideas: s266 likely the altar scene, entrance unknown; try `search` in more places (hall cells, bridge), walk the s265 entrance bridge with `-f look` at every step to see ids 4842-4844, re-talk NPCs after each story step, Granny/Holy Aunt house s174, and the chamber s271 full sweep.
- Supplies: 灵儿 524/699 HP 639/639 MP; 李逍遥 906/1006, 997/1001; 阿奴 719/797, 653/653. Items unchanged (蜂王蜜 21, 蟠果 2, 龙涎草 3, ...). Cash 58k. Dali shops are closed (siege interiors empty).
- Standing instructions (carry on): autochain night, 老邢: keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11`; stop only with kill -TERM $(pgrep -x repal); never pkill -f/pgrep -f; goto disabled; heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look (reply shows the OLD position: look after each step); shell `sleep` > 110 s gets backgrounded.

