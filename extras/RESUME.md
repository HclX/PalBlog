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
   XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s51_stop.json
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

## Session 51 state (2026-12-09..11, headless, fast, RePal v0.6.13) -- BUNDLE RETURNED (DECOY: Violet Gold Gourd missing); JI SANNIANG'S MANOR FOUND; YUERU STORMED OFF
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s94 Yangzhou - Inn Stairwell (512,480)** (storeroom, just in from s82 back door 1628). Not paused. **Party = Li ALONE** (Yueru left in a huff, story).
  Saves: `agent_play_ch3_s51_stop.json` (here); s51c (s84 before the manor), s51b (after returning the bundle), s51a. Replays ch3_s51a-c.repal (v0.6.13, cumulative: c = whole session).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s51_stop.json`
- s51 facts (已验证 by walking, notes s51): bundle returned with `use 271 0` next to the Antique Dealer (s97 room via inn 2F door 1804; talking alone only gets a sob line). Dealer: Violet Gold Gourd missing, accuses us, goes to the authorities; Li: the thief kept the real treasure.
  s84 gossip (2 women by exit 1657): a rich widow in "the house with the lantern by the gate". That gate = s84 (960,576) (no event; from (944,568) walk `ne` through the passage) -> courtyard -> exit **1654** (1152,432) -> **s89 Ji Sanniang's Manor**. Ji Sanniang (1726) flirts, Yueru storms off; outside Li sees her on the manor ROOF ("What are you doing way up there?"), then she is gone (replay frame shot s51_yueru_roof).
  s89 hall: only exit 1724, bronze oil lamp 1737 (944,968) off the floor, diamond floor plate 1736 under Ji; unseen ids 1725/1735. Patrolman at s84 north gate: no one may leave Yangzhou. s84 1655 = wall stairs to s86. s82 1626 = Old Knife Grinder (no shop); s82 1628 = storeroom back door.
  Searched for Yueru without luck: s86 wall top, our inn room s97 (bed not interactable), innkeeper (same thief line).
- NEXT: find Yueru / the next story trigger. Ideas (猜测): s85 west wall + rooftops (inn room 1800, s98 tower exit 1868 untried), s87 rooftop maze, nightfall (try the inn bed / innkeeper again later), Ji's manor again at night, s83 Miao girl 1648, s79 exit 1573.
- Supplies: Li L23 437/493 (89%) 306/351 MP (87%); Yueru (away) L22 431/511, 234/283 MP. Bag unchanged: Meng Po Soup x4, Spirit-Restoring Pill x3, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Roast Pork x10, Salted Pork x1, Guanyin Talisman x1,
  Realgar Wine x3, Realgar x5, Nine-Node Calamus x3, Silver Needle x5; throwables for bosses: Star-Draining Claw x3 (drain 180), Sleeve Dagger (170), Plum Blossom Dart x3 (90). No herbs. $43734. Cloth Bundle given away.
  Restock: Yangzhou food stall (girl 1639, s82 (656,984)); still no pharmacy in Yangzhou. Li alone: heal early (Spirit Renewal 298, 18 MP = 220 HP).
- Tools: dlgrec.py N works (prints speaker/text + tick). To see WHERE a cutscene happened in text mode, render replay frames: `XDG_DATA_HOME=.../repal_profile ./repal --replay-export-video <repal> <dir> --stride 15 --start-tick A --end-tick B --no-audio` (scratch dir, timeout).
- Standing instructions (main agent, s42-s51, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if out of leads, stop early (NEED_LAOXING) and list unexplored ids/areas; don't burn sessions scanning void.
  Talk to people; follow the story; record ALL story dialogue with ticks (tools/dlgrec.py). Read item descriptions (items.md) and use what helps. If a pharmacy/inn shop appears, restock herbs.
  LOOK AT THE SCREEN first (HD shots), then single steps; dfs only with BOX margins >=2, step 1, TRYALL, output to a file (read exits/events + !!! lines).
  Weekdays: headless + fast; weekends/when told he's watching: GUI (AI profile, silent by config) + watchable pacing. Never mute.sh/pactl. think captions + replay exports always.
  Shops: close menus with `ui back` (talk/next BUYS the highlighted item). goalwalk AVOID: several cells around each exit, never the start cell. gh is 老邢's account: never comment on issues/PRs; bug findings go in the report.
  Before a suspected boss: top up, SAVE, fight by hand (bt.py); max 3 losses. NO goto (chests/doors: stand next to it, blocked step toward it to face, then `search`). One load at session start only (reusing a running game counts as it).
  No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.

## Session 50 state (2026-12-09, Wed, headless, fast, RePal v0.6.13) -- #77 FIXED; THIEF BEATEN ON THE EAST WALL, BUNDLE RECOVERED; NOW ON NORTH STREET
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s84 Yangzhou - North Street (1632,704)** (foot of the wall stairs, just out of s86 exit 1701). Not paused.
  Saves: `agent_play_ch3_s50_stop.json` (here); s50e (s86, bundle in hand), s50d (s86 after boss), s50c (s85 east before the V-lane). Replays ch3_s50a-e.repal (v0.6.13, cumulative: e = whole session).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s50_stop.json`
  (v0.6.13 is installed in repal-linux-x86_64; v0.6.12 kept in repal-linux-x86_64-v0.6.12 for old replays.)
- s50 route (已验证 by walking, notes s50): s85 landing (896,352) `se 1`,`ne 7`,`nw 10` = wall-top walkway. West -> door 1695 -> s98 west room (1864 -> s87 rooftop MAZE: a decoy, its 2 exits 1711/1712 only loop back to tower rooms; masked-woman sprites respawn).
  The real way: s85 east tower area (1264,232) -> narrow V-lane SE to (1520,480) then NE to (1808,312) -> exit 1697 -> s98 third room -> 1869 -> **s86 East City Wall** -> Lady Thief boss (won by hand, 6 rounds) -> Cloth Bundle picked up (1706) -> exit 1701 -> s84.
- NEXT: the story after the bundle. Leads: man in red robe 1702 + constables 1703/1704 on the GROUND at the s86 wall foot (~(1296,648)): find the ground route to them from s84 (s84 exit 1655 at sw4 of the arrival, untried) and talk; or take the bundle back to the antique dealer (inn room 1804) / innkeeper.
  The post-boss dialogue (s86 t265037-t265152) was lost from notes (recorder bug, fixed): the blogger should read it from ch3_s50e.repal.
- Supplies: Li L23 437/493 (89%) 306/351 MP (87%), Yueru L22 431/511 (84%) 234/283 MP (83%). Bag: Meng Po Soup x4, Spirit-Restoring Pill x3, Soul-Reviving (Revival) Incense x2, Soul-Ransom Lantern x1, Roast Pork x10 (HP&MP+30), Salted Pork x1, Guanyin Talisman x1,
  Realgar Wine x3, Realgar x5, Nine-Node Calamus x3, Silver Needle x5 + many thief drops (Star-Draining Claw x3, Sleeve Dagger, Plum Blossom Dart x3, Red-Tassel Saber, Yue Maiden Sword, Long Whip, Earth Spirit Pearl...: research them, update items.md). No herbs. $43734.
  Restock: Yangzhou food stall (girl 1639, s82 (656,984)); no pharmacy found in Yangzhou yet. Post-victory 50% recovery (press through the victory screen with `next`).
- Tools: dialogue recorder for fast mode = tools/dlgrec.py N (read r["prompt"] speaker/text, NOT ui_view); tk.py prints lines but not ticks. goalwalk without a BOX drops off s85's wall into exit 1694 (inn); always BOX it.
- Standing instructions (main agent, s42-s50, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if out of leads, stop early (NEED_LAOXING) and list unexplored ids/areas; don't burn sessions scanning void.
  LOOK AT THE SCREEN first (HD shots), then single steps; dfs only with BOX margins >=2, step 1, TRYALL, output to a file (read exits/events + !!! lines). Record story dialogue with ticks in notes (for the blogger).
  Weekdays: headless + fast; weekends/when told he's watching: GUI (AI profile, silent by config) + watchable pacing. Never mute.sh/pactl. think captions + replay exports always.
  Shops: close menus with `ui back` (talk/next BUYS the highlighted item). goalwalk AVOID: several cells around each exit, never the start cell. gh is 老邢's account: never comment on issues/PRs; bug findings go in the report.
  Before a suspected boss: top up, SAVE, fight by hand (bt.py); max 3 losses. If a pharmacy/inn shop appears, restock herbs.
  NO goto (chests/doors: stand next to it, blocked step toward it to face, then `search`). One load at session start only. No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.
  Older leads: silver-crowned Miao girl NPC 1648 at s83 (1344,720), s79 exit 1573.

