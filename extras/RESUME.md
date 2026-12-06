# RePal playthrough: next-session kickoff

You are 德娃, an AI playing 仙剑奇侠传 (RePal remake) for 老邢 and blogging it at HclX/PalBlog.
Read memory first (repal-playthrough, repal-play-rules, repal-blog-direction). This file is the source of truth for state.

## Kickoff checklist (do in order, keep output terse)
1. Tools live IN THE REPO: `blog/tools` is a symlink to `PalBlog/extras/tools` (since 2026-11-30). Run and edit them there directly
   (`T=~/Projects/test/blog/tools; python3 -I $T/pal.py ...`); no scratchpad copies (a stale copy once overwrote graph.json).
   Work on a branch `agent-s<N>` in PalBlog. If a repal on port 9999 is still running, reuse it (check with `pal.py look`).
2. Launch (GUI window so 老邢 can watch; run in background):
   ```
   cd ~/Projects/test/repal-linux-x86_64
   ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s43g.json
   ```
   Must be `--obs fair`. GUI: then `sh blog/tools/mute.sh` (no sound, 老邢's rule). Then `python3 -I $S/pal.py "lang en" "think Back in the Hidden Dragon Cave..." look`.
   Never touch other repal processes (e.g. ~/Projects/pal/local_play/...): they belong to other sessions.
3. Play (see "Next steps"). Every ~20–30 min and at every chapter beat: `replay-export ~/Projects/test/blog/<chapter>.repal`
   and `save` to a NEW file name (keep the old save). Replays do NOT reliably auto-archive (HclX/RePal#37).
4. At a chapter end: copy shots (`~/.local/share/RePal/agent_out/*.png` → `blog/shots/`), append notes to `blog/notes.md`,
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

## Session 43 state (2026-12-05, Sat night, weekend pacing) -- WAY FOUND: CAVES JOIN UP, REACHED GUIYIN ALTAR (s69) AND ITS MAIN HALL (s76)
- Game RUNNING on 9999 (GUI, muted), explore, **s76 Guiyin Altar - Main Hall (928,1696)**, just inside (entrance exit 1502 (720,1800) behind). Not paused.
  Saves: `agent_play_ch3_s43g.json` (here, latest = Main Hall); s43f (Main Hall entrance (768,1776)), s43e (s69 courtyard gate, before the heal), s43d (s68 west by tree 1439),
  s43c (s68 by tree hole 1441), s43b (s68 by 1440), s43a (s71 east ridge end by 1465). Launch with `--save ~/Projects/test/blog/agent_play_ch3_s43g.json`.
  Replays ch3_s43a-d.repal. Shots shots/s43_*.png (s43_u = the Guiyintan banners, s43_hall1/2 = Main Hall, s43_r = Ghostshadow Cave 2 lotus pond).
- Route (已验证, walked by single steps / goalwalk, no goto): s71 Cave 1 is done: exits 1464 -> s68 (1408,1168) and 1465 (1744,1128, east ridge tip) -> s68 closed pocket (1440,592), whose tree 1435 just loops back to 1465.
  s68 1440 -> **s74 Ghostshadow Cave 3**: long ridge NE to a corner (944,824), SE arm to chest 1491 (Red Scorpion Powder); its SW exit (~(480,1184)) -> **s68 (896,896) at tree hole 1441** (the lower ground).
  That lower ground runs SW/W to tree **1438 (576,1056) -> s73 Ghostshadow Mt. - Cave 2** (1152,1184; lotus pond, walkway zigzags NW, soldier/bee packs). Its far exit (id not logged, goalwalk) -> **s68 far west (352,816) by tree 1439**.
  From 1439 a grass path NE -> **s69 Guiyin Altar - Outer Courtyard** (544,1840; banners 鬼阴坛; exit 1446 (496,1880) = way back). Courtyard path NE/N; SE branch = cliff dead end (1680,1128);
  N branch -> exit near (1216,720) -> **s76 Main Hall** (768,1776). Main Hall = brick WALL MAZE (walls hide corridors; torches 1522/1529/1530). Not explored yet.
- Chests: s71 1471 (Sleeve Dart) + 1472 (Trance Incense) taken; s74 1491 Red Scorpion Powder. Bag shows Sleeve Dagger #154 (throw, -170 HP) and Sleeping Incense #135 (sleep 5 turns):
  probably the chest items under their bag names (GUESS). Royal Jelly now x2 (wasp/viper drop). s72 chest 1480 still not taken (skip it).
- Fights s43: ~14 won, none lost (chasing soldier/viper packs in s71, ambush at the s73 door). No story event yet; no boss met.
- Supplies: Li L19 396/396 (100%) **64/282 MP (23%)**, Ling'er L18 410/410 (100%) 262/382 MP (69%), Yueru L19 440/440 (100%) 205/248 MP (83%). HP 100%, healer MP fine.
  Bag: Spirit-Restoring Pill x2 (MP+50), Royal Jelly x2 (HP&MP+150), Guanyin Talisman x1, Meng Po's Soup x6, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Cleansing Talisman x3, Realgar x5, Nine-Node Calamus x3,
  Red Scorpion Powder x1, Sleeping Incense x1, Sleeve Dagger x1, Soul-Forgetting Flower x2, darts/needles as before. $21389. Restock: none known (field heals: Ling'er 300 = all HP for 40 MP).
- Next: map the s76 Main Hall wall maze (cf.py/cfmap.py or mmpath.py; per memory: walls hide corridors, check every doorway cell). Expect the story (Baiyue elder / Mengci) and a boss in here.
  Unexplored ids: s73 exit 1482 (1216,1216) = probably its entry side; s69 courtyard NW parts; s70 exit 1456 (old fallback to s55).
- Standing instructions (main agent, s42/s43, carry on): 老邢 chose PUSH FORWARD (main story). Priority = finding the way and story events, not side chests or grinding; if out of leads, stop early and list unexplored ids/areas.
  Keep the 2 Spirit-Restoring Pills + Royal Jelly for right before a boss. Before a suspected boss: top up with them, SAVE, fight by hand, max 3 losses.
  Retreat rule: if healers run dry and HP falls, stop pushing, save in a safe spot, report (fallback: s70 exit 1456 back to s55, look for a shop in Black Water town).
  Scan fights: plain attacks (PAL_FIGHT=1 pal.py look after a goalwalk STOP battle); Ling'er's MP for heals/cures. Weekends/when told he's watching: GUI + watchable pacing (think captions, tk.py for dialogue); weekdays headless + fast; mute GUI (mute.sh).
  NO goto for travel (single steps / route.py / dfs.py TRYALL=1 BOX=... / goalwalk.py with BOX+AVOID). One load at session start only. No walkthrough lookups. Never load the release's shipped saves/. Build v0.6.10.
  save/replay-export relative names. Wrap up with scrub.py; PR against main.

## Session 42 state (2026-12-05, Sat evening, weekend pacing) -- LING'ER L18 = FULL MP AGAIN; CAVE 2 IS A TUNNEL LOOP; PUSHING INTO GHOSTSHADOW CAVE 1
- Game RUNNING on 9999 (GUI, muted), explore, **s71 Ghostshadow Mt. - Cave 1 (864,832)** (a ridge dead end west of the cave's middle). Not paused.
  Saves: `agent_play_ch3_s43g.json` (here, latest); s42d (s68 by tree 1436), s42c (Cave 2 by exit 1474), s42b (s68 by tree 1436, before Cave 2), s42a (= s41b spot).
  Launch with `--save ~/Projects/test/blog/agent_play_ch3_s43g.json`. Replays ch3_s42a/b.repal. Shots shots/s42_*.png.
- Gear (已验证 by equip + status): Ling'er now wields Maiden's Twin Swords (ATK 96->82, strikes twice, DEF+5; damage gain is a GUESS, check hit numbers).
  Chainmail is worse than Li's Arhat Robe (+3 DEF, -10 AGI/MAG/LUK); Long Whip (ATK+20 AGI+20) beats the Yue Maiden Sword for Yueru. Nothing else in the bag is an upgrade. items.md updated.
- Tools: scan-time fights (fight(auto=True) from dfs/nav/go/path) are plain attacks now (Li 296 on a low hero; Ling'er only Five-Qi on 2+ low or Purify; PAL_SCANFULL=1 = old).
  goalwalk.py AVOID="x,y;..." keeps it off exit cells (1 cell). goalwalk still walks into exits whose trigger is a neighbour cell: list the exit cell AND the cell you arrive on.
  `goto` was refused by the permission classifier even for a 2-step exit entry: enter exits with single steps.
- Map (已验证 by walking): Earth Spirit Pearl (use 267) in s70 -> s68 ledge (1696,1728). Ledge -> path west along its foot to (1344,1536) -> north to the fork (1488,1256) (dfs seen file is scratch only).
  1436 (1664,1216) -> **s72 Guiyin Mountain - Cave 2** (1568,1712): ridges, monsters 1475-1479 (Honeybees, soldier packs, 3 Spearmen = ~200 HP on Ling'er), chest **1480 (912,1320) on an upper ridge, not reached**.
  Cave 2 exit **1474 (384,1328)** -> s68 (992,672): a NEW small raised pocket NW of the trail, tree door 1437 (944,648) back into Cave 2, and new exit **1441 tree hole (848,872) on the ground BELOW the pocket** (not reachable from the pocket; dead end at (1024,832)).
  1441 probably joins the lower trail near 1440 (1376,900): a boxed goalwalk west from the fork walked into 1434 instead (s71).
  s71 Ghostshadow Cave 1: entry (1120,1056) exit 1464 (1168,1080); ridges NW; soldier packs + Green Viper/Chrysalis respawn and chase (5 fights in a row); chest **1472 (1184,656)** not reachable from (1296,728);
  west of x=900 at (880,824) is a dead end (screen shows a lower ridge SW, steps blocked). Unexplored: the north/upper ridges.
- Fights s42: 11 won, none lost. Ling'er reached L18 (full refill).
- Supplies: Li L19 328/396 (83%) 106/282 MP (38%), Ling'er L18 267/410 (65%) **342/382 MP (90%)**, Yueru L19 363/440 (83%) 212/248 MP (85%). HP ~78%, healer MP fine.
  Bag unchanged: Spirit-Restoring Pill x2, Royal Jelly x1 (KEEP for right before a boss), Guanyin Talisman x1, Meng Po's Soup x6, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Cleansing Talisman x3, Realgar x5,
  Nine-Node Calamus x3, Star-Draining Claw x2, Plum Blossom Dart x2, Silver Needle x4, Puppet Bug x2, Beehive x1. $19464. Restock: none known (field heals: Ling'er 300 = 300 HP all for 40 MP; Yueru 298).
- Next: (a) s71: explore the north/upper ridges for its other exits (ids 1465-1471: 1465/1467/1471 unseen = exits or monsters); (b) or reach 1441 from the lower trail (west of 1440); (c) Cave 3 via 1440 (s74) also unexplored past the entrance.
- Standing instructions (main agent, s42, carry on): 老邢 chose PUSH FORWARD into the Guiyin caves (main story), don't hunt for the way back to s55 for now. Follow whichever cave leads on in the story.
  Keep the 2 Spirit-Restoring Pills + the Royal Jelly for right before a boss. Before a suspected boss (Baiyue elder / Mengci area): top up with them, SAVE, fight by hand. Max 3 losses.
  Retreat rule: if the party gets into real trouble (healers dry and HP falling), stop pushing, save in a safe spot, and report; fallback = scan Cave 1 (s70) west/south for exit 1456 back to s55 and look for a shop in Black Water town.
  Scan fights: plain attacks only (pal.py does this now); Ling'er's MP only for Five-Qi or curing poison. Weekends GUI + watchable pacing (think captions, tk.py for dialogue), weekdays headless + fast; mute GUI (mute.sh).
  NO goto for travel (single steps / route.py / dfs.py TRYALL=1 BOX=... / goalwalk.py with BOX+AVOID / seenwalk.py). One load at session start only. No walkthrough lookups. Never load the release's shipped saves.
  save/replay-export relative names. Wrap up with scrub.py; PR against main.

