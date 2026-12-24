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

## Session 138 state (2026-12-24, headless, RePal v0.6.17) -- NUWA STATUE -> EMPRESS WU SENDS LI 10 YEARS BACK; Nanzhao palace; quest: Sky Serpent Staff
- Game RUNNING headless: save `agent_play_ch3_s138_stop.json` (s228 "10 Years Ago - Palace Inner Hall" (1456,1048), right by Empress Wu's cell). Saves _a (s211 temple forecourt), _b (s227 arrival 10 yrs ago), _c (s229 forecourt), _d (s237 throne room). Replays ch3_s138_a/b.repal. Shots shots/s138_ten_years_ago.png, s138_cult_leader.png, s138_empress_wu.png, s138_f.png (Li in Black Miao uniform). Dialogue s138/dlg.txt.
- Li is ALONE (A-Nu stays in the present; her gear: Phoenix Cloak now). Li disguised as a Black Miao soldier.
- Story: s203 statue (walk to (1184,752)) -> s201 Empress Wu's spirit: "go back ten years and do what you must" -> s227 Nanzhao Palace Exterior (saved the old woman + baby princess = Ling'er, they flew off on a Phoenix) -> boat -> s235 Flooded Nanzhao Street -> exit 4382 (192,928) -> s229 Palace Forecourt (Cult Leader rally: execute Empress Wu) -> s236 Palace Square -> exit 4403 (960,1056) -> s237 Throne Room (guard lets "the king's messenger" in) -> corridor se, exit 4447 (1824,1456) -> s228 Inner Hall: Empress Wu in a cell (1408,1056).
- QUEST (已验证 by dialogue t1054508): get Empress Wu's [Sky Serpent Staff] from the UNDERGROUND PALACE beneath the royal palace. Elder Shi guards it: tell him "Qing'er sent you to pick a lotus flower". Leads: s236 exits 4399 (592,1624), 4400 (464,1224), 4402 (1696,1440), 4404 (1344,1248) untested; s228 exit 4268 (nw of the arrival); s229 exit 4274 (1280,1536) untested. Elder Shi was at the s229 forecourt rally (one-eyed white-haired man 4278).
- Dali (present) map facts: s206 east pocket is linked by the SOUTH BRIDGE exit 3671 (1568,1728) to s208 Residential Quarter, and the bridge area walks west along the south edge to the plaza. s208 exits 3759/3760/3763 -> s209 rooms (armory shop 3782, pawnbroker 3781).
- Tools: s138/w.py dir n ... (hand steps, prints new events and from->to), s138/rd.py (dialogue + scene/tick, reads greeting). bw.py often says "no path" (start cell not in seen): use goalwalk or `talk <id>` (it walks far, through 1-cell links dfs misses). sdfs.sh walks through exits it hasn't seen as events (it left s228 at once): step away from the arrival or use BOX.
- Supplies: Li L53 969/1001 HP, 960/964 MP (~97%). Soul-Ransom Lantern 1, Royal Jelly 7, Guanyin 3, Holy Spirit 1, Mystic Lingzhi 6, Dragon's Saliva 3, Heavenly Jade Dew 1, Mystic Gourd Pill 1, Immortal Peach 2, Mouseberry 14. Cash 21.5k. No shop known in the past; Li's own heals: Vital Restoration 299 (500 HP), Spirit Renewal 298. Fights so far easy (Burly Miao, Miao Spearman).
- Standing instructions (carry on): 老邢 "token大放送，不用省，不用问，也不用等": keep playing until the game is beaten, be exhaustive; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups; open EVERY chest; `search` sweeps in new towns (tools/srchall.py); heal after EVERY fight; before any boss full HP/MP + fresh save; verify position with look; socket scripts read the greeting line first; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; branch agent-s<N> off origin/main + PR; wrap ~200k ctx; report CHAPTER_END when an arc completes. After the past arc: return to Ling'er at the Holy Aunt's house s174 with the Flame Qilin Horn (Phoenix egg status unknown).

## Session 137 state (2026-12-24, headless, RePal v0.6.17) -- FLAME QILIN HORN OBTAINED (Qilin boss beaten 1st try); new gear; lost in Dali's east pocket on the way to the Nuwa Temple
- Game RUNNING: save `agent_play_ch3_s137_stop.json` (s208 Dali - Residential Quarter (1248,1056)). Saves _a (s200 Depths entry), _b (before Qilin), _c (after horn). Replays ch3_s137_a/b.repal. Shots shots/s137_qilin.png, s137_horn.png. Dialogue s136/dlg.txt (s200 t505425..t506477). Boss log s137/boss_log.txt.
- 已验证 route: s212 event 3797 (608,432, a dark hollow, `talk 3797`) -> s200 Depths (1728,1296); back = `talk 3542` (se of arrival). Qilin 3543 at s200 (1584,1448): reach it via the SOUTH lane (from the west region down (368,1096) `sw 10`, then east along y~1400..1500); `talk 3543` walks the last cells. s212 exit to Dali = 3798 (208,1640) -> s206 (1664,864).
- Qilin fight (s137/boss.py): A-Nu coop (Mountain God) x4 + Vital Restoration when <50%, Li Sword God 363 x2 + heal; won in 7 actions, lowest HP 231. Qilin hits ~260/hero/turn (Fire Dragon Palm). Loot: Fire Spirit Pearl #266 (Fire Res+50%, combo Purgatory Flame), Flame Qilin Horn #276.
- Elder Qilin (s200 t506468-477): "Before you leave Dali, be sure to visit the Nuwa Temple." -> s206 exit 3673 (512,912) -> s211 Forecourt -> s203 Temple Hall. NOT done yet. Phoenix Egg is NOT in the bag (猜测: the Holy Aunt has it / was found earlier; check at s174).
- Dali map (已验证 by dfs): east pocket of s206 (x1296..1840, y880..1616: farmyard, cave gate 3682) is closed except via houses: 3678 -> s207 house (dead end, WEAPON SHOP Innkeeper 3715 inside), 3675 -> s207 house (dead end, A-Bao). Some exit (unrecorded; goalwalk bypasses graph) from the pocket leads to s208 Residential Quarter (arrived (512,464), exits 3758-3763 untested). Next: test s208 exits one by one (record where each lands), find the west plaza / s211 Nuwa Temple.
- Bought at s207 weapon shop (Innkeeper 3715): Skull Staff (A-Nu, ATK70 MAG88 DEF11), Sky-Silk Armor (A-Nu DEF66), Sky-Silk Ribbon (A-Nu head DEF25 AGI8), Tigerskin Boots (Li, DEF21 AGI16; spare x1, A-Nu can't wear), Ghost-Fang Saber, 2 Leopard-Fang Bangle (unequipped). Old Jade Serpent Staff / Rattan Armor / Pearl Coronet / Gale Boots in bag.
- Levels: A-Nu L48, Li L53 (grinding in s200).
- Supplies: A-Nu 761/761, 613/630; Li 1001/1001, 948/964 (100%). Soul-Ransom Lantern 1 (revive), Royal Jelly 7, Guanyin 3, Holy Spirit 1, Mystic Lingzhi 6, Dragon's Saliva 3, Heavenly Jade Dew 1, Mystic Gourd Pill 1, Mouseberry 14, Repel Incense 4 (does NOT stop s200 fights). Cash 45.9k. Restock: Dali s207 Gu shop.
- Tools: s137/st.py dir n ... (hand steps, fight+heal), s137/bw.py X Y seen.json (BFS over walked cells), s137/sdfs.sh (dfs NOFIGHT+RESUME loop with fw+heal), s137/boss.py, goalwalk AVOID=.. AVR=3 (radius). dfs treats cells in an old seen_<scene>.json as walls: move it aside for a fresh map.
- Standing instructions (carry on): 老邢 "token大放送，不用省，不用问，也不用等": keep playing until the game is beaten, be exhaustive; ONE load at session start only, others need 老邢's OK (NEED_LAOXING); no walkthrough lookups; open EVERY chest; `search` blocked edges in new towns; heal after EVERY fight in caves (fw.py + heal.py); before any boss full HP/MP + fresh save; verify position with look; socket scripts read the greeting line first; never pgrep -f/pkill -f with a pattern in your own command line; stop only with quit + kill -TERM; branch agent-s<N> off origin/main + PR; wrap ~200k ctx. Goal after the temple: return to Ling'er at the Holy Aunt's house s174 (route s202 -> 3594 s179 -> 3107 s186 -> 3296 s176 -> 3071 s174; Dali exit to s202 via the gate scene, reverse unknown).

