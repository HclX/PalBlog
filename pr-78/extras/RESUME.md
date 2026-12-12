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
   XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s59_stop.json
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

## Session 59 state (2026-12-12, Sat, headless, fast, RePal v0.6.13) -- DUEL #6 LOST; "NO" AT RETRY = TITLE SCREEN (NOT A SCRIPTED LOSS); RELOADED
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s114 Minister's Manor - Front Courtyard (1184,1040)** (same spot as s58 stop), not paused. Party = Yueru (leader) + Li, full HP/MP, bag unchanged.
  Saves: `agent_play_ch3_s59_stop.json` (= s58_stop state, after the approved load); s59a (same spot, before the duel). Replay ch3_s59a.repal (up to t1739456, before the cutscene); the duel itself was lost from the replay (title screen before export).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s59_stop.json`
- 老邢's experiment (approved 2026-12-12): lost duel #6, answered **No** at "Retry from just before this battle?" -> TITLE SCREEN (已验证). The Lin Tiannan duel must be WON; losing is game over. Then the one approved load of s58_stop.
- Duel #6 data (notes s59): shield + DEFEND = 12-72 dmg/turn (cheapest stall); defend w/o shield 144; no shield/no defend ~290; shield w/o defend 96-144. Fight does not end after "Final move" or ~9 defended turns.
- NEXT: **do NOT fight the duel again without 老邢's OK** (6 losses). Options for him: (a) prepare first (level Li, gear, MP items; Li solo so Yueru's gear could be moved to Li before the hall), (b) a long defend+shield stall with attacks only when shielded, (c) leave the manor door alone and explore elsewhere (Black Spider Forest, pharmacy, red-door house) -- but the story may be gated on the duel. DOOR TRAP still applies: never step toward door 2198 (1248,1040) unless ready.
- Supplies: same as s58 (Li L27 562/562 397/397; Yueru L26 581/581 326/326; Hemostatic Herb x1, Roast Pork x9, Meng Po Soup x5, Soul-Reviving Incense x2, Soul-Ransom Lantern x2, Spirit-Restoring Pill x3, Heavenly Jade Dew x1, Guanyin Talisman x1, Vajra Talisman x29, throwables, cures; $11483). Restock: none known (Maoshan Taoist s128 talismans only).
- Standing instructions: as in s58 below (all still apply). Plus: after a Retry step off the door before moving; save before story doors; dlgrec in the same call as talk; no goto travel; max 3 losses per fight; render replay frames when unsure.

## Session 58 state (2026-12-12, Sat, headless, fast, RePal v0.6.13) -- LIN TIANNAN IN THE CAPITAL: DUEL WITH LI (LOST 5x, STOPPED)
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s114 Minister's Manor - Front Courtyard (1184,1040)**, a few steps NW/SW of the main-hall door 2198 (1248,1040). Not paused. **Party = Yueru (leader) + Li**, full HP/MP, bag as before the duel (retry restored it).
  Saves: `agent_play_ch3_s58_stop.json` (here; copy in PalBlog/extras); s58a (s114 right after the 1st retry, ON the door cell area). Replays ch3_s58a/b.repal (b = whole session, cumulative).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s58_stop.json`
- Story (notes s58): on Main Street maid A-Ping calls us back to the manor (t1723917). Entering the main hall s118 (door 2198) plays the cutscene: **Lin Tiannan** is there; offers Yueru's hand if Li drops Ling'er; Li refuses; private talk (s117 Black Spider Forest - Entrance) -> **duel, Li SOLO vs Lin Tiannan (enemy 127), no flee**: "If you can beat me, I'll never meddle in your affairs again."
- DUEL: LOST 5 times (3 planned tries + 2 forced re-entries). Every try ran out of MP/heals after 35-55 rounds; he hits ~145/turn under a DEF buff, ~290 without. Tried melee+buffs, Heaven's Blade 348 x6 + Jade Dew, every throwable/poison/talisman, Sleeping Incense ("Attack ineffective"). Details in notes.md s58.
  **DOOR TRAP**: after a retry the party stands at (1232,1032)/(1248,1040) by door 2198; `se` from (1232,1032) or `nw` from the door cell re-enters the hall = the cutscene = the duel. Never step toward the door unless ready to fight.
- NEXT (needs a decision, see the report): options: (a) 老邢 says whether "No" at "Retry from just before this battle?" continues the story for this duel (s20: No = title screen in a normal fight; a load then needs his OK); (b) level Li up / get better gear first (Black Spider Forest = the woods behind the manor, the beggar's lead; s117 entrance has an NPC 2229 "bearded man in cream patterned robe"); (c) pharmacy still not found (MP pills would decide this fight). Unvisited: s100 red-door house SW, s112 shops, inn 2F Taoist sell? (shops are buy-only per SKILL.md; selling needs a pawnshop: s127 is named "Inn & Pawnshop" but no counter found).
- Supplies: Li L27 562/562 (100%) 397/397 MP (100%); Yueru L26 581/581 (100%) 326/326 MP (100%). Hemostatic Herb x1, Roast Pork x9, Meng Po Soup x5, Soul-Reviving Incense x2, Soul-Ransom Lantern x2, Spirit-Restoring Pill x3, Heavenly Jade Dew x1, Guanyin Talisman x1, Vajra Talisman x29 (DEF up 7 turns, no MP: the best duel buff), throwables (Sleeve Dagger x2, Plum Dart x3, Jade Blood Silkworm, Demon-Eating Bug, talismans x1 each), cures. **$11483**. Restock: none (Maoshan Taoist s128 talismans only). Field heals: 298 (18 MP = 220), 299 (40 MP = 500).
- Tools/lessons s58: a solo duel loop lives in the s58 scratchpad only (not committed): priorities Vajra-if-no-protect > heal<330 > Heaven's Blade > attack. In-battle barks are dialog mode with `battle` set: press `next`. The retry after a loss restarts from the last scene entry (here s114 before the cutscene), not the battle start.
- Standing instructions (main agent, s42-s58, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if after a solid try you're stuck with no leads left, stop early (NEED_LAOXING) and report the list of what you tried (with exact cells, walkable_dist readings and shots).
  Talk to people (walk NEXT to them first: `talk <id>` from afar auto-walks up to 7 steps); follow the story; record ALL story dialogue with ticks (tools/dlgrec.py, in the same call as `talk`). Use story items on people (`use <id> <target>`). Read item descriptions (items.md). Restock healing herbs at the first pharmacy.
  Money (s58 prompt): if a pawnshop / buy-back turns up, sell most of the 29 Vajra Talismans (keep ~8: they were the best duel buff). Use `ui back` to leave shop menus; dlgrec stops in shop mode. Try the gourd spell 384 on a weak monster when a chance comes (read skill text first). Night/inn s127 rest is still untested (the duel cutscene came first).
  Stair exits trigger only when stepped onto along the stair direction; dfs avoids exit cells, so cells around exits look blocked: check with `look` events and single steps.
  At a 公堂-style Yes/No, "No" can loop forever. LOOK AT THE SCREEN first (HD shots), then single steps; dfs only 1-cell steps for gaps, TRYALL, BOX margins >=2, output to a file. No goto. Off-map ground (flat untextured brown) proves nothing.
  After entering a scene, move 2-3 cells off the arrival cell before goalwalk/dfs (goalwalk walked into Yihong Pavilion twice in s58: AVOID its doorway near s100 (976..1000,1000..1016)). seenwalk.py on dfs seen files is the safest way back to a far point.
  Weekdays/Friday night (or weekend when 老邢 hasn't said he's watching): headless + fast; when told he's watching: GUI (AI profile, silent by config) + watchable pacing. Never mute.sh/pactl. think captions + replay exports always.
  Shops: close menus with `ui back`; never run dlgrec/next while a shop is open. gh is 老邢's account: never comment on issues/PRs; bug findings go in the report.
  Before a suspected boss: top up, SAVE (new name), fight by hand (bt.py) with real tactics; max 3 losses. One load at session start only (reusing a running game counts as it).
  No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Work only in PalBlog (branch agent-s<N> off origin/main; never other worktrees). Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.

