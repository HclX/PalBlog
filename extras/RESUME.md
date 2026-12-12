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
   XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s53_stop.json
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

## Session 53 state (2026-12-11, Fri night, headless, fast, RePal v0.6.13) -- LEFT YANGZHOU BY THE NORTH GATE; TOAD MOUNTAIN; SWORD SAINT'S WARNING; AT THE MOUTH OF TOAD VALLEY
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s101 Toad Valley (1792,1744)** (just in from s102; exit 1918 back is se8). Not paused. **Party = Li + Yueru**.
  Saves: `agent_play_ch3_s53_stop.json` (here; copy in PalBlog/extras); s53f (s102 after the Sword Saint), s53e (s102 after hiring on with the scholar), s53d (s102 entry), s53c (s113 woods), s53b (s113 entry), s53a (s84 at the north gate). Replays ch3_s53a-c.repal (v0.6.13, cumulative: c = whole session).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s53_stop.json`
- s53 route (已验证 by walking, notes s53): s81 hall -> s84; Patrolman 1675 now lets us out; walk ne past the guards along the moat -> s105 North Gate Stone Bridge. s105 west end exit 2042 -> s113 Toad Mountain North Woods (a side loop: its other exit 2188 only returns to s105's north ledge). The real way: s105 EAST along the moat road, exit **2040** (1840,680) -> **s102 Toad Mountain - Path** -> (winding bamboo trail, step-1 dfs) -> **s101 Toad Valley**.
  s102 story: Scholar 1958 hired us (1000 Wen paid, 1000 more "once we reach the Capital"); a toad demon "big as an ox" eats travellers; the **Sword Saint** warned of "terrible bloodshed here today", flew off; the scholar fled. Young man 1961 (hut (1536,1136)) and archer 1962 (1408,1168) not talked to (not reached). s102 exits 1955 (480,1344, entry side) and 1956 (496,1016) unexplored.
- NEXT: Toad Valley = likely the toad-demon BOSS. Before walking deep: top up, SAVE (new name), fight by hand (bt.py). Throwables: Frost Silkworm Gu #142 (AoE, new), Star-Draining Claw x3, Sleeve Dagger x2. Then on toward the Capital (the scholar's destination).
- Supplies: Li L24 474/510 (93%) 362/362 MP (100%); Yueru L24 508/542 (94%) 305/305 MP (100%). Bag: Meng Po Soup x4, Soul-Reviving Incense x2, Spirit-Restoring Pill x3, Heavenly Jade Dew x1, Roast Pork x9, Hemostatic Herb x1, Realgar Wine x3 (+Realgar, Calamus, Silver Needle cures), Frost Silkworm Gu x1, Stealth Gu x1, Sleeve Dagger x2, Star-Draining Claw x3, Plum Blossom Dart x3. $57642.
  Restock: none since Yangzhou (food stall girl 1639, s82); no pharmacy seen. Trash fights on Toad Mountain are easy and v0.6.12 victories refill 50% of missing HP/MP. Rainbow Feather Cloak is ON Yueru (已验证 status).
- Tools/lessons s53: goalwalk/dfs walk out through exits next to the arrival cell (3x on s113): after entering a scene, step 2-3 cells away from the arrival cell, then use a BOX that excludes the entry side. seenwalk.py over the union of dfs seen files is the reliable way back to a spot. mosaic.py on the seen cells showed s102's trail layout.
- Standing instructions (main agent, s42-s53, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if after a solid try you're stuck with no leads left, stop early (NEED_LAOXING) and report the list of what you tried.
  Talk to people (walk NEXT to them first: `talk <id>` from afar auto-walks up to 7 steps); follow the story; record ALL story dialogue with ticks (tools/dlgrec.py). Use story items on people (`use <id> <target>`). Render replay frames to see where story things happen. Read item descriptions (items.md) and use what helps. Restock healing herbs at the first pharmacy/inn shop.
  At a 公堂-style Yes/No, "No" can loop forever. LOOK AT THE SCREEN first (HD shots), then single steps; dfs only 1-cell steps, TRYALL, BOX margins >=2, output to a file (read exits/events + !!! lines). No goto.
  Weekdays/Friday night (or weekend when 老邢 hasn't said he's watching): headless + fast; when told he's watching: GUI (AI profile, silent by config) + watchable pacing. Never mute.sh/pactl. think captions + replay exports always.
  Shops: close menus with `ui back`. gh is 老邢's account: never comment on issues/PRs; bug findings go in the report.
  Before a suspected boss: top up, SAVE, fight by hand (bt.py); max 3 losses. One load at session start only (reusing a running game counts as it).
  No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.

## Session 52 state (2026-12-11, Fri night, headless, fast, RePal v0.6.13) -- YUERU FOUND ON THE EAST WALL; WELL -> VAULT; ARRESTED; LADY THIEF = JI SANNIANG BEATEN; TRIAL; YUERU FREED
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s81 Yangzhou - Magistrate Hall (1536,1008)** right after the trial. Not paused. **Party = Li + Yueru** (she is back).
  Saves: `agent_play_ch3_s52k.json` = `agent_play_ch3_s52_stop.json` (here, after the trial; the _stop copy is in PalBlog/extras); s52j (before the Ji Sanniang boss), s52f (s84 after the arrest), s52d (vault before the gourd), s52a-c. Replays ch3_s52a-d.repal (v0.6.13, cumulative: d = whole session).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s52k.json`
- s52 facts (已验证 by walking, notes s52): Yueru sulked on the **s86 east wall** (near tower exit 1700, (416,176)); talking to her -> both see a masked woman drop a thing into a WELL. The well = s84 yard behind the North Street houses (from outside residence door 1656 (656,456) walk to (512,320)); step next to it + `search` -> **s92 well passage** -> stairs 1764 -> VAULT (all 11 chests looted, Violet Gold Gourd 1766) -> yamen arrest -> s81 trial: answer **Yes** to "Will you confess?" (No loops forever) -> 2 days to catch the thief, Yueru hostage.
  Ji's manor s89 (Ji absent) -> "[A secret door appears behind the screen]" (scene s90, exit 1739) -> vault. Thieves (masked sprites 1783-1786) in the well passage; boss **Ji Sanniang** at the well end (s92 (544,304)); won by hand (Heaven's Blade on the adds, Shadowless Needle, Sleeve Daggers). Trial: Ji confesses, Yueru freed.
- NEXT: talk to people in the s81 hall (magistrate 1594?, advisor, innkeeper, antique dealer; maybe a reward or the gourd), then the town again: the north gate (patrolman said nobody may leave Yangzhou: should open now), inn, s83 Miao girl 1648, s79 exit 1573. Find where the story goes after Yangzhou.
- Supplies: Li L23 428/493 (87%) 299/354 MP (84%); Yueru L22 431/511 (84%) 234/283 MP (83%). Bag: Meng Po Soup x4, Spirit-Restoring Pill x3, Heavenly Jade Dew x1 (MP +700), Soul-Ransom Lantern x2, Soul-Reviving Incense x2, Roast Pork x9, Salted Pork x1, Guanyin Talisman x1, Jade Lotus Balm x1, Trance Incense x1 (both unresearched),
  cures: Realgar Wine x3, Realgar x5, Nine-Node Calamus x3, Silver Needle x5; boss throwables: Sleeve Dagger x2, Star-Draining Claw x3, Plum Blossom Dart x3, Stealth Gu x1. $53074. Rainbow Feather Cloak (try `equip 229 1` on Yueru).
  Restock: Yangzhou food stall (girl 1639, s82 (656,984)); no pharmacy in Yangzhou. Li solo AoE: Heaven's Blade 348 (44 MP) kills a 2x Masked Lady Thief pack in one cast.
- Tools: dlgrec.py N (speaker/text + tick). Replay frames: `XDG_DATA_HOME=.../repal_profile ./repal --replay-export-video <repal> <scratch dir> --stride 30 --start-tick A --end-tick B --no-audio` showed the well cutscene. `talk <id>` from afar walks up to 7 steps (goto-like): walk next to the NPC first.
- Standing instructions (main agent, s42-s52, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if after a solid try you're stuck with no leads left, stop early (NEED_LAOXING) and report the list of what you tried.
  Talk to people; follow the story; record ALL story dialogue with ticks (tools/dlgrec.py). Use story items on people (`use <id> <target>`) when talking doesn't work. Look at where things happen by rendering replay frames. Read item descriptions (items.md) and use what helps. If a pharmacy/inn shop appears, restock herbs.
  LOOK AT THE SCREEN first (HD shots), then single steps; dfs only 1-cell steps, TRYALL, BOX margins >=2, output to a file (read exits/events + !!! lines).
  Weekdays/Friday night: headless + fast; weekends/when told he's watching: GUI (AI profile, silent by config) + watchable pacing. Never mute.sh/pactl. think captions + replay exports always.
  Shops: close menus with `ui back` (talk/next BUYS the highlighted item). goalwalk AVOID: several cells around each exit, never the start cell. gh is 老邢's account: never comment on issues/PRs; bug findings go in the report.
  Before a suspected boss: top up (Meng Po Soup, Spirit-Restoring Pills, roast meat), SAVE, fight by hand (bt.py); max 3 losses; keep throwables (Star-Draining Claw, Sleeve Dagger) for bosses. NO goto (chests/doors: stand next to it, blocked step toward it to face, then `search`). One load at session start only (reusing a running game counts as it).
  No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.

