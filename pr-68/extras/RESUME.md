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
   XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s50_stop.json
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

## Session 49 state (2026-12-08, Tue, headless, fast) -- ALL OTHER INN EXITS CHECKED: INN SEALED AT NIGHT; WAITING FOR 老邢'S FIX OF RePal#77 (s85 walkway)
- Game RUNNING on 9999 (HEADLESS, v0.6.12, AI profile), explore, **s85 Yangzhou - West City Wall (896,336)** (next to exit 1694 back to the inn). Not paused.
  Saves: `agent_play_ch3_s49_stop.json` (here). Replay ch3_s49a.repal (v0.6.12). Older: s48_stop (s85 (896,352)).
  Launch if the game is gone (or on a new RePal build with the #77 fix): `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s49_stop.json`
- s49 facts (已验证 by walking, notes s49): inn 1801 -> s94 storeroom (dead end; its back door 1836 shut tonight); 1807 = stair top (down to 1F); s97 1855 = our room's door back to the corridor; front door 1799 and kitchen back door 1838 shut tonight.
  1843/1844 are s96 (shop building) exits, not inn exits, unreachable tonight. => The only way out of the inn is room 1800 -> s85, whose way on (wall-top walkway past black cat 1698 to exit 1697 (1840,296)) is unwalkable = HclX/RePal#77 (filed by 老邢; do NOT comment on GitHub, report to the main agent).
- NEXT: when 老邢 ships a fix, launch the new build on the s49 save (or s85 entry), walk the wall-top walkway NE past the cat to exit 1697 and follow the thief (record story lines with ticks). Untried non-bug idea: sleep/rest in our room 1803 (bed) or talk to the innkeeper again (猜测, low odds).
- Supplies: unchanged from s48 (no fights): Li L21 311/439 (71%) 220/316 MP (70%), Yueru L20 446/466 (96%) 256/257 MP (99%). Bag: Meng Po Soup x4, Spirit-Restoring Pill x3, Soul-Reviving (Revival) Incense x2, Soul-Ransom Lantern x1, Roast Pork x10,
  Salted Pork x1, Realgar Wine x3, Rice Wine x1, Fresh Fruit x1, Sweet Rice Cake x1, Guanyin Talisman x1, Silver Needle x5; no herbs. $19891. Restock: Yangzhou food stall (girl 1639, s82 (656,984)), unreachable tonight; no pharmacy in Yangzhou.
- Tools note: goalwalk's AVOID is 1 cell but exit triggers are wider (it walked into 1801/1802/1839 from neighbouring cells): give AVOID 3-5 cells round each exit, and never your own start cell (=> "exhausted").
- Standing instructions (main agent, s42-s49, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if out of leads, stop early (NEED_LAOXING) and list unexplored ids/areas; don't burn sessions scanning void.
  LOOK AT THE SCREEN first (HD shots, find the painted road/figure), then single steps; dfs only as last resort with BOX margins >=2, step 1, output to a file (read exits/events + !!! lines, never cut with tail).
  Walk only painted ground (void is walkable on s85 = leak, not a route). Record story dialogue with ticks in notes. Weekdays: headless + fast; weekends/when told he's watching: GUI (AI profile, silent by config) + watchable pacing.
  Never mute.sh/pactl. think captions + replay exports always. Shops: close menus with `ui back` (talk/next BUYS the highlighted item). gh is 老邢's account: never comment on issues/PRs; bug findings go in the report.
  Verify on v0.6.12 and record in memory: monster alert range, sleep woken by hits?, ally cover. Before a suspected boss: top up, SAVE, fight by hand (bt.py); max 3 losses. If a pharmacy/inn shop appears, restock herbs.
  NO goto (chests/doors: stand next to it, blocked step toward it to face, then `search`). One load at session start only. No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.
  Older leads: silver-crowned Miao girl NPC 1648 at s83 (1344,720), s79 exit 1573.

