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

## Session 128 state (2026-12-23, headless, RePal v0.6.16) -- Guide Bee found; Dali gate STILL closed; s180 is one big connected map
- Game RUNNING: save `agent_play_ch3_s128_stop.json` (s189 Hollow Tree Maze (1024,1808), SE dead-end pocket, chest opened). Saves _a (s186 Crossroads right after the Guide Bee), _b (s180 east arrival (1664,1696)), _c (s189 SW mouth (608,1920)). Replays ch3_s128_a/b.repal.gz. Shots shots/s128_guidebee.png, s128_dali_bridge.png, s128_stop.png. Log s128_walk_log.txt. Party A-Nu L32 + Li L41.
- 已验证 this session: (1) s182 is a closed field (dfs + by hand): only exit 3137 -> s180. (2) Reversed route blog/s189_route_reverse.txt (s189 (1776,696) -> (1280,624)) works with routefollow.py. (3) Chest 3364 in s189 west clearing (~(352,1424), reach via route cell (416,1392) then `sw 3`) = Guide Bee #151 ("return straight to the entrance of a maze"); USED it in s189 -> s186 Miao Forest Crossroads (1216,1120). (4) s186 3299 now goes straight to s180 east (1664,1696) (fog gone; s178 skipped). (5) s180 is ONE connected map (dfs 1631 cells x160..1840 y592..2032, tools/seen_180_s128.json): S127's "east not connected to west" was wrong. NE exit 3124 (1824,592) -> s189 SW mouth (608,1920); 3326 next to it goes back. (6) Dali gate s202: guards still say "The chief has ordered that no strangers may pass into the city." at x~1424 even after Peach Blossom; the 2 fallen soldiers are Black Miao ("The body of a Black Miao soldier"). (7) s186 3300 (224,1376) -> s187 Hollow Tree Passage Entrance (1504,976) (its 3316 returns); s187 has a "carved dragon stone wall door" 3318 (1360,952), not tried.
- s189 south part (tools/seen_189_south.json, x416..944 y1472..1936): `talk <stump>` path-walks THROUGH hidden hops (talk 3341 from the mouth landed at (656,1592); talk 3328 from (880,1832) landed at (896,1872) -> ne 8 -> chest 3363 = Ice Silkworm Gu). Plain walking onto stumps does nothing. dfs reports JUMPs (624,1672)se->(704,1680), (656,1544)sw->(608,1584).
- Leads (猜测): the walkthrough hint "tree hole -> up the branches -> rope bridge -> Miao stronghold" is still unsolved. Try: (a) s187 dragon stone door 3318; (b) every stump in s189 with `talk` from close by (3331 (912,1624), 3342 (424,1580), 3343/3344/3348/3350/3362/3347 in the middle), log where each lands; (c) the gate with A-Nu as visible leader (party order) or after another story beat; (d) s180 new SW area (x160..700 y1400..2030, chest 3127 empty, wasp 3119 (584,1676) not reached).
- Supplies: A-Nu 540/540 (100%), 450/456; Li 999/999 (100%), 758/804. Guanyin 3, Royal Jelly 2, Holy Spirit Talisman 1, Soul-Ransom Lantern 1, Heavenly Jade Dew 1, Mystic Lingzhi 1, Dragon's Saliva Herb 3, Spirit Gu 1, Mouseberry 6+, Cleansing 1, Clear Mind 1, Puppet Bug 13. New: Gu #148 x9, Ice Silkworm Gu (not researched). No restock (Li field heals via tools/heal.py).
- Standing instructions: unchanged (hand-walk, ONE load at session start only, others need 老邢's OK (NEED_LAOXING); end with `quit` then kill -TERM $(pgrep -x repal), never -9/pgrep -f (never pkill -f a pattern in your own command line); branch agent-s<N> off fresh origin/main + PR; wrap ~120k-200k ctx; `next` never `continue` after victory; headless fast; check both HP after EVERY battle; verify position with look, screenshot leads before acting; auto replay flushes on TERM: check mtimes; 老邢 2026-12-23: chain sessions until the game is beaten, don't stop to ask between sessions). Consider equipping Vajra Pearl #261 / Longevity Gourd #269 when coop pearls aren't needed. Li's Wine God 370 is the boss finisher, keep MP. Before any boss: full HP/MP + fresh save. goalwalk AVOID misses exits whose trigger is wider than 1 cell (walked into s192/s187/s202 by mistake): step away from exits first.

## Session 127 state (2026-12-23, headless, RePal v0.6.16) -- WOOD TAOIST BEATEN (1st try), Peach Blossom arc DONE; now find the way to Dali (A-Nu's mother)
- Game RUNNING: save `agent_play_ch3_s127_stop.json` (s182 Outside Peach Blossom Village - Bamboo Grove (1456,1288), a dead-end pocket NE of the field). Saves _a (right after the ending, s182 arrival (1024,1280)), _b (s182 by exit 3137). Replays ch3_s127_a/b.repal.gz. Shots shots/s127_wood_taoist_win.png, s127_after_peach.png, s127_stop.png. Log s127_walk_log.txt. Party now A-Nu idx0 L31 + Li idx1 L40 (order flipped: `magic 299 0 1` = Li heals A-Nu; tools/heal.py fixed in S127 to find Li by role_id).
- Boss (已验证): coop Mountain God x4 + heals, then his "ultimate move" (Li -519, A-Nu -381, Li silenced) and cultist summons KO'd A-Nu; Li finished with Wine God 370 twice (602 MP, then 250 MP after Mystic Gourd Pill). Wine God = the boss finisher. New: Vajra Pearl #261 (DEF+90, not equipped: accessory slot holds the coop pearls), Longevity Gourd #269 (+20 HP/MP per turn, not equipped), Holy Spirit Talisman #62, Li Sword God 363.
- Story next: A-Nu takes Li to her mom (Miao chief, Dali) for the Flame Qilin Horn; Water Spirit Pearl still missing. Dali route known: s178 -> s186 Crossroads -> s179 -> s202 Dali South Gate (guards refused strangers before; with A-Nu's story flag they may pass).
- Map facts (已验证): the village is gone; s180 exit 3114 (912,488) now -> s182 (1408,1648). s182 exit 3137 (~(1472,1696); from (1440,1712) `se 2`) -> s180 (928,512). s180 west exit 3125 (176,1304) -> s189 (1760,704); s189 (1792,704) `ne 1` -> s180 (224,1280). s180 EAST part (s178 fog arrival (1632,1664), exit 3113 (1728,1728) probably -> s178) is NOT connected to the west part on foot (dfs 578 cells x208..1264, seen_180.json): the only known link is s180 (1824,592) <-> s189 (608,1920), i.e. through the s189 maze (blog/s189_route_to_exit.txt goes (1280,624)->(1792,704); reverse it, then the part (608,1920)->(1280,624) is not written down).
- Leads: (1) s182 dfs done=False (1301 cells, seen_182.json): finish the sweep, look for a tree hole ("tree hole at upper right of village entrance -> mountain top, rope bridge -> Dali" hint); (2) s189 exit 3326 (560,1944) unexplored; (3) reverse s189 route to reach s180 east -> s178 -> Dali.
- Supplies: A-Nu 527/527 (100%), 446/447; Li 1003/1003 (100%), 735/788. Guanyin 3, Royal Jelly 2, Holy Spirit Talisman 1, Soul-Ransom Lantern 1, Heavenly Jade Dew 1, Mystic Lingzhi 1, Dragon's Saliva Herb 3, Spirit Gu 1, Cleansing 1, Clear Mind 1, Puppet Bug 13. Mystic Gourd Pill used. No restock (field heals).
- Standing instructions: unchanged (hand-walk, ONE load at session start only, others need 老邢's OK (NEED_LAOXING); end with `quit` then kill -TERM $(pgrep -x repal), never -9/pgrep -f (and never pkill -f a pattern that is in your own bash command line); branch agent-s<N> off fresh origin/main + PR; wrap ~120k ctx; `next` never `continue` after victory; headless fast; check both HP after EVERY battle; verify position with look after each move batch, screenshot leads before acting; auto replay flushes on TERM: check mtimes; 老邢 2026-12-23: chain sessions until the game is beaten, don't stop to ask between sessions). Before any boss: full HP/MP + fresh save.

