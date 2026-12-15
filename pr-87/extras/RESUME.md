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

## Session 67 state (2026-12-15, headless, fast, RePal v0.6.13) -- SCOPE (inn, Lady Liu, Capital NPCs) DONE, NOTHING MOVES; NEED_LAOXING
- Game RUNNING on 9999 (HEADLESS, AI profile), explore, **s100 smithy street (1360,856)**, not paused. Party = Yueru + Li, full HP/MP. $28973 (10 Wen to a beggar, no effect).
  Saves: `agent_play_ch3_s67_stop.json`. Replay ch3_s67.repal (whole session).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s67_stop.json`
- Checked (已验证 by walking/talking): s127 inn + s128 2F: no bed/lodging option (keeper 2300 only sells wine, waiter/attendant unchanged; 2F = gangsters in red, Young Girl 2317 "How scary... those people over there are all gangsters." t57913); no rest event. s108 garden: whole garden walked (east edge (1088,1168), parlor door 2072 at (816,1080), exits 2071/2072/2073 only): NO Lady Liu 2078 anywhere (only maids 2083/2084). s100: Doctor Zhao (1906) "Now my brother and I can't show our faces in the Capital anymore. We plan to leave for home tomorrow." (t59336), Doctor Zhang (1905) "...beyond what any physician can do... to save young master Liu, we may have to find another way." (t59373): not in older notes (猜测 new/changed). s114 courtyard has "unconscious girl in red" NPCs 2208/2209 + armored soldiers outside gate 2199 (s100 soldiers too). Courtesans/beggar unchanged.
- NOT swept: s129-s137 interiors, s127 drunkards/fortune-teller re-talk, s114 unconscious girls 2208/2209 talk, s100 NPCs along the lower street (goalwalk in s100 keeps drifting; BOX needs care). tools/npcsweep.py = talk to every NPC within 3 steps.
- Route s117->Capital (已验证): s117 (192,1856) sw2,se1,sw2,se1,sw2 -> s108 (1088,1072); goalwalk BOX=300,1120,1130,1900 AVOID 816,1080 to 672 1850; zigzag sw1/se1 x3 at (672,1840) -> s116; then see s65 route. s115 goalwalk to 1072 952 AVOID 128,704 lands in s118. s127 stairs: arrival (672,560), `se 1` ONLY once, then sw.
- Supplies: Li L27 574/574 407/407 (100%); Yueru L26 581/581 326/326 (100%). Items unchanged. $28973. Restock: apothecary s100 1915.
- Standing instructions (main agent, s42-s67, carry on): 老邢 delegated game decisions ("游戏你做主"). Main story first. Max 3 losses per fight; replay-export before every boss/story fight and before any load (headless writes NO auto replays). Open boss fights with Vajra + Celestial Battle Qi 311. Record story dialogue with ticks (dlgrec.py same call as talk). Shops: `ui back`. No goto travel (<=3 steps). Near exits single steps. AI profile; headless + fast unless told 老邢 is watching; never mute.sh/pactl. PalBlog branch agent-s<N>; scrub.py; PR; never touch _posts; never comment on GitHub. Mark claims 已验证/猜测.

## Session 66 state (2026-12-15, headless, fast, RePal v0.6.13) -- NOTHING MOVES AFTER THE SCENT; WEB s117 STILL CLOSED; NEED_LAOXING
- Game RUNNING on 9999 (HEADLESS, AI profile), explore, **s117 Spider Forest entrance (512,1696)** by the cobweb 2232, not paused. Party = Yueru + Li, full HP/MP. $28983.
  Saves: `agent_play_ch3_s66_stop.json` (here), s66a (s108 before the sweep). Replays ch3_s66a/b/ch3_s66.repal (ch3_s66 = whole session).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s66_stop.json`
- Checked (已验证 by walking/talking): s119 storehouse: Jinyuan in bed, Auntie Yun 2261 ("Auntie Yun... Auntie Yun!" s119 t22643), maids 2259/2260 all unconscious (talk = "fast asleep"); chest already opened. s121 dining hall empty. s124 Jinyuan+Caiyi chamber (exit 2280 from s123 (320,608)): EMPTY, no Caiyi, no Jinyuan, no trigger. s122/s123 empty. s108 maids 2083/2084 asleep, no Lady Liu in view. s117 web 2232: search "A giant spider web blocks the entrance", goto 2227 (exit behind it) does not move.
- Everyone in the manor is asleep after the scent; no event fires. Unchecked: s108 north/east for Lady Liu 2078 (not seen near the south), Capital s100/s127-s137 NPCs (changed dialogue?), Taoist s128 (fled).
- Routes: goto exits only; s122: from arrival (608,544): se3, sw4, nw3, sw2, se10, se1, ne9 -> goto 2275 -> s108. goalwalk walks into adjacent exits: use manual steps near exits.
- Supplies: Li L27 574/574 407/407 (100%); Yueru L26 581/581 326/326 (100%). Items unchanged. $28983. Restock: apothecary s100 1915.
- Standing instructions (main agent, s42-s66, carry on): 老邢 delegated game decisions ("游戏你做主"). Main story first. Max 3 losses per fight; replay-export before every boss/story fight and before any load (headless writes NO auto replays). Open boss fights with Vajra + Celestial Battle Qi 311. Record story dialogue with ticks (dlgrec.py same call as talk; no talk+next loops in pal.py). Shops: `ui back`. No goto travel. AI profile; headless + fast unless told 老邢 is watching; never mute.sh/pactl. PalBlog branch agent-s<N>; scrub.py; PR; never touch _posts; never comment on GitHub.

## Session 65 state (2026-12-15, headless, fast, RePal v0.6.13) -- MONEY SOLVED (Lady Liu 2078 = 30000 Wen), TAOIST PAID 15000, STORY MOVED; COBWEB s117 STILL CLOSED
- Game RUNNING on 9999 (HEADLESS, AI profile), explore, **s108 Peony Garden (736,1296)** beside two unconscious maids 2083/2084 (talk gives nothing), not paused. Party = Yueru + Li, full HP/MP. **$28983**.
  Saves: `agent_play_ch3_s65_stop.json` (here); s65b (s128 before Taoist), s65d (s108 after the scent cutscene). Replay ch3_s65.repal (whole session).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s65_stop.json`
- What happened (已验证): web 2232: use 70/66/115/77/267/270 and search = "cannot use"/"blocks the entrance" (no fire option in field). Walking to s108 maids: **2078 "girl in pink-red dress" is Lady Liu**: talking gave +30000 Wen (one-time; line was swallowed, replay t~3268 / first talk). s122 (Jinyuan's parlor) door 2072 is OPEN now: s122 = parlor hall + kitchen (2276/2277, empty) + s123 garden corridor (dead end); nothing there. Route s108->Taoist: 2073 -> s116 (goalwalk BOX=600,1440,1850,1950 AVOID 608,1424 to 1800,1792) -> 2225 -> s115 -> 2211 -> s118 (goalwalk to 1144,664 AVOID 672,496;800,432;1024,384) -> 2238 -> s114 -> 2199 -> s100 -> 1886 -> s127 -> 2298 -> s128. Taoist 2321: yes = -15000, "Deal!", cutscene s119/s126 (replay t9640-10617): he finds witch-poison (Gu + curse) on Jinyuan, heavy demonic energy, his spells fail, he flees ("Find yourself someone better!"). Talisman Paper #82 still blank/unusable, no new item. After leaving s126 (exit -> s123 -> 2279 -> s122 -> 2275 -> s108) a cutscene at s108 (896,1120) t11688: something flies past, strong peony scent, Yueru drowsy, Li "hold your breath, get out"; then maids lie unconscious (2083/2084). Web still shut afterwards.
- NEXT (猜测): story continues in the manor after the scent (Caiyi/Lady Liu/Jinyuan?): check Jinyuan's room s119 (maids asleep?), s126, dining hall s121, Lady Liu 2078 (moved? gone?), parlor; maybe the web opens only after another beat. If nothing: NEED_LAOXING.
- Supplies: Li L27 574/574 407/407 (100%); Yueru L26 581/581 326/326 (100%). Items unchanged (Heavenly Jade Dew x1, Spirit-Restoring Pill x3, Roast Pork x9, Vajra x23). **$28983**. Restock: apothecary s100 1915 (affordable now).
- Standing instructions (main agent, s42-s65, carry on): 老邢 delegated game decisions ("游戏你做主"). Main story first. Max 3 losses per fight; after a loss choose Retry; replay-export before every boss/story fight and before any load (headless writes NO auto replays). Open boss fights with Vajra + Celestial Battle Qi 311. Record story dialogue with ticks (dlgrec.py same call as talk; do NOT loop talk+next in pal.py, it swallows lines). Shops: `ui back`. No goto travel (only <=3 steps into an exit/NPC). AI profile; headless + fast unless told 老邢 is watching; never mute.sh/pactl. Work in PalBlog branch agent-s<N>; scrub.py; PR; never touch _posts; never comment on GitHub.

