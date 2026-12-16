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

## Session 73 state (2026-12-16, headless, fast, RePal v0.6.13) -- SPIDERS DONE, CAIYI STORY ENDED, NOW ON MOUNT SHU (Sword Sect Main Hall)
- Game RUNNING on 9999 (HEADLESS, AI profile), explore, **s159 Mount Shu - Sword Sect Main Hall (1040,1240)**, not paused. Party Li + Yueru, both L27 full (584/584 414/414, 608/608 340/340). $32456.
  Saves: `agent_play_ch3_s73_stop.json` (stop), s73_hall, s73_shu (s155 arrival), s73_lair (s138 entry), s73_a (s139 after Black Spider Fiend). Replays ch3_s73a (before fight 1), s73b (after it), s73c (before Six-Legged Spider), s73d (Mount Shu arrival), ch3_s73.repal (whole, 191075 ticks).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s73_stop.json`
- Done (已验证): Black Spider Fiend (enemy 99) won 1st try (Five Thunders ~62 each, melee+poison; dealt 2758 = its HP). s139 path nw -> s138 Spider Demon Lair; cutscene Poison Lady / Caiyi -> "Six-Legged Spider" (enemy 38, no flee), Raging Thunder ~155/310 per round, we were nearly dead at T40 when the Drunken Sword Immortal stepped in (scripted end?). Story: Caiyi gives her cultivation for Liu Jinyuan (flashbacks s141/s143), Immortal flies them to Mount Shu s155 -> s157 Front Hall Plaza -> s159 Main Hall (Sword Saint: "When did I ever save a young girl?"; offers Li discipleship, "take a few days").
- NEXT: blind. Explore Mount Shu (s157 plaza exits, s159 NPCs/candles 2771/2762, girl in green 2748 at s157), find where Ling'er is; Yueru waits outside the hall (story).
- Supplies: 100% HP/MP. Vajra x16, Meng Po x3 (used 2), Roast Pork ~7, Calamus x1, Ghost Wither Vine x2, Spirit-Restoring Pill x3, Heavenly Jade Dew x1, Guanyin x1, Lantern x2, Puppet Bug x6. Restock: unknown on Mount Shu (last: apothecary s100, far).
- Tools: NEW duo.py (2-hero boss driver: per-turn log maps/duo_<LOGTAG>.jsonl, heal/cure/revive/Vajra/311 policy; env HEAL_PCT, CAL, VINE, ATK_Y/ATK_L, RESET, TRY). dlgrec.py now waits through cutscenes. Save dlgrec output with `| tee` (long scenes lost lines to `tail`).
- Standing instructions: carry on the s71 list (no goto travel, dlgrec with talk, relative save names, replay-export before boss/load, max 3 losses + per-turn log + 3-5 line plan before a retry, open bosses with Vajra 63 + Li's 311, heal early, headless fast unless told 老邢 watches, wrap up at ~120k, PalBlog branch agent-s<N>, scrub, PR, never comment on GitHub, mark 已验证/猜测). Blind (no walkthroughs). Stop with NEED_LAOXING at a boss if supplies are low or after 3 losses.

## Session 72 state (2026-12-16, headless, fast, RePal v0.6.13) -- BLACK SPIDER FOREST: BOSS "Black Spider Fiend" BATTLE ALREADY OPEN (no flee), STOPPED, NEED_LAOXING
- Game RUNNING on 9999 (HEADLESS, AI profile) **in the battle** vs Black Spider Fiend (enemy 99, can_flee false, 1 enemy, hp hidden), s139 (640,816), ATB 4%, nothing chosen yet. Party Yueru L27 444/607 338/338, Li L27 444/583 403/410. $32456.
  Saves: (save IN battle is refused: only explore mode, verified) `agent_play_ch3_s72_b.json` (s139 chest area (1344,432), full HP-ish, before the spider zone), s72_a. Replays ch3_s72a.repal (before the story dialog), ch3_s72b.repal (in battle).
- Trigger (verified): dfs sweep sw/nw from (1200,700) walked to ~(608,800), event 2421 (nw 12-16) cutscene: "Yueru, look out!" / Black Spider: "Chk-chk! Trespassers die!" -> battle. HP was only 444/607 (many trash fights before it); retry restores the exact pre-battle state.
- Forest (verified): s139 is one long winding diagonal path from arrival (512,1792) NE to (1456,360). Trash: Small Spider, Rainbow Spider, Giant Flea, Sapling Fiend (flagged NEW ENEMY, ordinary pack). Chests (opened): 2439 Wasp Nest, 2438 empty, 2437 Soul-Binding Silk, 2441 Serenity Incense; NEW items: Beehive #115, Spider Egg #120 x9, Soul-Binding Silk #159, Intoxicating Blossom #126. Unexplored: south/west part below y~800 (spiders 2428-2430, bush 2436 at (1136,1224)), exit 2420 = back.
- NEXT: main agent runs the Black Spider Fiend fight on the default model (open Vajra 63 + Celestial Battle Qi 311; heal early). After it: continue chasing Caiyi.
- Supplies: HP 73% both (444/607, 444/583), MP full. Vajra ~20, Meng Po x5, Roast Pork x9, Spirit-Restoring Pill x3, Heavenly Jade Dew x1. Restock: apothecary s100 1915 (far).
- Standing instructions: carry on s71 list (no goto travel, dlgrec with talk, relative save names, replay-export before boss/load, 3 loss max, headless fast, wrap up at ~120k, PalBlog branch agent-s<N>, scrub, PR, never comment on GitHub, 已验证/猜测). Walkthrough exception is OVER: blind. BOSS RULE this run: cheaper model must stop at bosses (main agent plays them).

## Session 71 state (2026-12-16, headless, fast, RePal v0.6.13) -- OFF THE POND (via the missing railing flag), CAIYI STORY FIGHT DONE, ENTERED THE BLACK SPIDER FOREST; NOW BLIND
- Game RUNNING on 9999 (HEADLESS, AI profile), explore, **s139 Black Spider Forest (512,1792)** just inside from s117 exit 2227, not paused. Party = **Yueru + Li** (Yueru rejoined in the s108 garden). $31873.
  Saves: `agent_play_ch3_s71_forest.json` (stop); s71_afterfight (s108 after the fight), s71_garden (s108 arrival), s71_bridge (s116 bridge (1344,1824)). Replays ch3_s71a/b/c.repal, ch3_s71.repal (whole buffer, 120829 ticks).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s71_forest.json`
- Done (已验证): pond layer -> (1328,1816) [the cell 老邢 found, RePal#97] -> `se 1` -> bridge (1344,1824) (shot s71_bridge: deck between railings). Then single steps: sw x5 -> (1264,1864), nw x24 -> (640,1552), ne x7 -> (752,1496), nw x8 -> exit 2224 -> s108 (608,1856). s108: path nw to (448,1776), ne 7 gap in the bed; walking toward the back gate (around (688,1480)) triggers Caiyi + Yueru + Jinyuan scene -> story fight "Butterfly Caiyi" (enemy 71, no flee), ended after 4 rounds (she leaves, HP refilled). s108 exit 2071 -> s117 (256,1872); web 2235 now passable: ne from (480,1712) -> exit 2227 -> s139.
- NEXT: BLIND from here (walkthrough exception over). Explore s139 Black Spider Forest (exit 2420 sw14 of arrival = probably back). Chase Caiyi.
- Supplies: Yueru L26 581/581 326/326, Li L27 574/574 407/407 (100%). Vajra x20, Meng Po x5, Roast Pork x9, Spirit-Restoring Pill x3, Heavenly Jade Dew x1, Guanyin Talisman x1, Soul-Ransom Lantern x2, Realgar x5, Nine-Node Calamus x3. No pure HP herbs to speak of: Li Qi Heal 296 is the heal. Restock: apothecary s100 1915 (back through s117 -> s108 -> s116 bridge -> s115 -> s118 -> s114 -> s100).
- Standing instructions (main agent, s42-s71, carry on): 老邢 delegated game decisions ("游戏你做主"). Main story first. Max 3 losses per fight (boss-analysis rules); replay-export before every boss/story fight and before any load (headless writes NO auto replays). Open boss fights with Vajra (item 63) + Celestial Battle Qi 311 (LI's spell, not Yueru's). Record story dialogue with ticks (dlgrec.py same call as talk). Shops: `ui back`. Yes/No = `yes`/`no`. `save`/`replay-export` need RELATIVE names. No goto travel (<=3 steps). s116: never step nw at the bridge cell (1344,1824) (drops into the pond layer, RePal#97); no goalwalk/dfs in s116; goalwalk in s108 walked back out via 2073 once (use AVOID). AI profile; headless + fast unless told 老邢 is watching; never mute.sh/pactl. PalBlog branch agent-s<N>; scrub.py; PR; never touch _posts; never comment on GitHub. Mark claims 已验证/猜测. Wrap up at ~120k context.

