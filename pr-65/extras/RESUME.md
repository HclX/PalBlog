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
   XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s48_stop.json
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

## Session 48 state (2026-12-08, Tue, headless, fast) -- STUCK ON s85: THE WALL-TOP WALKWAY (BLACK CAT, NE EXIT 1697) CAN'T BE STEPPED ON; NEED_LAOXING
- Game RUNNING on 9999 (HEADLESS, v0.6.12, AI profile), explore, **s85 Yangzhou - West City Wall (896,352)** = arrival cell from Liu Meiniang's room (exit 1694 is 1 step sw of (896,400)). Not paused.
  Saves: `agent_play_ch3_s48_stop.json` (here), s48a (s85 by exit 1694). Replays ch3_s48a/b.repal (v0.6.12).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s48_stop.json`
- s85 facts (已验证 s48): the painted scene is only a strip at the top (y ~250-700): the inn (its roofs), its yard + flower terrace, a low wall round the yard, and the CITY WALL along the top with a paved
  wall-top walkway that runs NE past a **crouching black cat 1698 (752,248)**, behind the terrace, over a stone-railed bridge, to a gate tower; **exit 1697 (1840,296)** sits at that tower (shot shots/s48_map85_top.png).
  Walkable set (two step-1 TRYALL dfs, 6569 cells, seen file tools/maps/seen_85_s48.json): EVERYTHING below the walkway, incl. roofs, wall faces and the black void down to y=1800 (shot s48_l = walking in void);
  the walkway band itself, the terrace and the cat are NOT walkable (overlays shots/s48_ov_nw.png, s48_ov_ne.png). Party x is clamped to 160..1840: at the NE tip (1840,344) `ne` reads walk 9 but moves 0, `nw` is blocked.
  `talk 1698`/`search` from the nearest cells (768,320),(800,304),(896,288) do nothing. No other event anywhere in s85.
  Inn after the theft: Innkeeper 1817 (2F corridor): "Hurry, catch the thief! Don't let her get away!" (s93 t546683); Antique Dealer 1858 (room 1804): "My gold ingots... my antiques... *sob*... I'm ruined!" (s97 t557008). Room 1805 (doors 1829/1830) = empty bedroom.
- GUESS: a map/collision bug on s85 (Map 92), same class as the closed void-leak issues (#47/#49/#57): void walkable, painted walkway blocked, NE exit out of reach. NOT filed (only when 老邢 asks). Unchecked leads before calling it a bug:
  inn exits never taken: s93 1801 (560,696), 1807 (416,656), 1843 (720,680), 1844 (1504,704) (probably 1F); s97 1855 (352,528). One of them might open onto the terrace/wall-top (a different arrival on s85).
  Older leads: silver-crowned Miao girl NPC 1648 at s83 (1344,720), s79 exit 1573.
- Supplies: Li L21 311/439 (71%) 220/316 MP (70%), Yueru L20 446/466 (96%) 256/257 MP (99%) (no fights in s48). Bag: Meng Po x4, Spirit-Restoring Pill x3, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Roast Pork x10 (HP&MP+30),
  Salted Pork x1, Realgar Wine x3, Rice Wine x1, Fresh Fruit x1, Sweet Rice Cake x1, Guanyin Talisman x1, Silver Needle x5; no herbs. $19891. Restock: Yangzhou food stall (girl 1639, s82 (656,984)); no pharmacy in Yangzhou.
- Tools: new tools/mosaic.py SEEN.json OUT.png = stitched whole-scene image (small shots via seenwalk) with dfs cells as green dots; it is what showed the s85 walkway problem. dfs step 1 over s85 needs >1200 s (whole map is "walkable").
- Standing instructions (main agent, s42-s48, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if out of leads, stop early and list unexplored ids/areas.
  LOOK AT THE SCREEN first (HD shots, find the painted road/figure), then single steps; dfs only as last resort with BOX margins >=2, step 1 (`dfs.py <budget> 1`), save its output to a file and read the exits/events + !!! lines (never cut it with tail).
  Walk only painted ground (void is walkable on s85 = leak, not a route). Record story dialogue with ticks in notes (the blogger quotes it). Weekdays: headless + fast; weekends/when told he's watching: GUI (AI profile, silent by config) + watchable pacing.
  Never mute.sh/pactl. think captions + replay exports always. Shops: with a shop menu open, talk/next BUYS the highlighted item: close shops with `ui back`.
  Verify on v0.6.12 and record in memory: monster alert range, sleep woken by hits?, ally cover. The post-victory 50% recovery applies after pressing through the victory screen (`next`).
  Before a suspected boss: top up, SAVE, fight by hand (bt.py) with real tactics; max 3 losses. If a pharmacy/inn shop appears, restock herbs.
  NO goto (chests/doors: stand next to it, blocked step toward it to face, then `search`). One load at session start only. No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.

## Session 47 state (2026-12-08, Tue, headless, fast) -- YANGZHOU: SHOPPED, INN NIGHT, "THIEF IN BLACK" CHASE ON THE WEST CITY WALL ROOFTOPS
- Game RUNNING on 9999 (HEADLESS, v0.6.12, AI profile), explore, **s85 Yangzhou - West City Wall (464,664)** (night rooftops), party leader = Yueru. Not paused.
  Saves: `agent_play_ch3_s47_stop.json` (here). Older: s47c (inn 2F right after the Lady Thief win), s47b (inn room right after the "Thief!" shout, Li alone), s47a (s82 by exit 1621, after shopping).
  Launch if the game is gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s47_stop.json`
  (GUI when 老邢 watches: same without `--text`; AI-profile config is silent; never mute.sh/pactl.) Replays ch3_s47a-c.repal (v0.6.12).
- Story so far (notes.md s47): inn has one room left (far right, 2F); Liu Meiniang (orange dress, room 1800) knocks out 3 ruffians with "Intoxicating Blossom"; at night "Thief!" -> the Antique Dealer's bundle is stolen; Li solo-beat the **Lady Thief** (masked woman in black) in the 2F corridor; she got away;
  Yueru: "let's go catch that thief in black!". The way on was Liu Meiniang's room 1800 (doors 1831/1832, face + `search` + step ne) -> s85 West City Wall.
- s85: arrival (896,352) next to exit 1694 (= back to the inn). A step-2 TRYALL dfs walked 687 cells of rooftops/wall-top (seen file not kept; exit lines lost to `tail`), no new event seen at the end. NEXT: HD shots along the wall top + rooftops to find where the thief went (a figure, an exit '>' on `map`), then a step-1 dfs with a BOX if needed. Guess: she leads somewhere on the wall or out of town.
- Yangzhou map (已验证): s82 1623 inn front door, 1627 inn kitchen, 1628 inn stairwell, 1625 南北貨 general store (closed for business), 1624 兵器鋪 weapon shop (sells), 1626 knife grinder, girl 1639 = food/wine stall (sells); s84 1656 residence, 1651 empty room. NO medicine shop in Yangzhou.
  Inn s93: front door 1799 by the innkeeper; stairs up 1806 at (496,728) (stand (496,744), `ne 1`, `nw 1`); 2F rooms 1804 (dealer), 1805 (empty), 1800 (Liu Meiniang -> rooftops), 1803 (ours, far right, doors 1825/1826).
- Supplies: Li L21 311/439 (71%) 220/316 MP (70%), Yueru L20 446/466 (96%) 256/257 MP (99%). Bag: Meng Po x4, Spirit-Restoring Pill x3, Soul-Reviving Incense x2, Soul-Ransom Lantern x1, Roast Pork x10 (HP&MP+30), Salted Pork x1, Realgar Wine x3, Rice Wine x1, Fresh Fruit x1, Sweet Rice Cake x1, Guanyin Talisman x1, Silver Needle x5; no herbs. $19891.
  Gear: Yueru now Nine-Section Whip (ATK+66 AGI+33) + Iron Scale Armor (DEF+28) + Jade-Gold Hairpin (DEF+9): ATK 187 DEF 141. Restock: Yangzhou food stall (girl 1639, s82 (656,984)); weapon shop still has swords/boots (stats unread: buy to read).
- v0.6.12 facts (已验证 s47): `talk`/`next` while a SHOP menu is open = confirm = buys the highlighted item (lost 4400 on an unplanned whip, which turned out useful). Close shops with `ui back` first. `talk <npc>` paths the party to the NPC (moved ~9 cells round the inn counter); used only for NPCs in view.
  Lady Thief solo fight: ~70 dmg/round to Li, 10 Flying Swords to kill; Spirit Renewal below 200 HP kept him safe (scratch solo.py loop). The post-victory refill still applies.
  Still not verified: monster alert range, sleep vs hits, ally cover (no chance).
- Tools: cont.py now prints scene+tick per line and takes CONT_SLEEP (0.2 for fast weekdays). goalwalk walks out of door cells it isn't told to AVOID (give AVOID every door + arrival cell; in the inn it left 4 times); for straight runs a greedy single-step walker worked.
- Standing instructions (main agent, s42-s47, carry on): 老邢 chose PUSH FORWARD (main story); priority = the way on and story events, not side chests or grinding; if out of leads, stop early and list unexplored ids/areas.
  LOOK AT THE SCREEN first (HD shot, find the painted road/figure), then single steps; dfs only as last resort with BOX margins >=2, step 1 (`dfs.py <budget> 1`) when step 2 says done but the screen shows more ground (2-cell steps miss 1-wide diagonal paths). In town prefer looking + walking.
  Record story dialogue with ticks in notes (the blogger quotes it). Weekdays: headless + fast; weekends/when told he's watching: GUI (AI profile, silent by config) + watchable pacing. Never mute.sh/pactl. think captions + replay exports always.
  Verify on v0.6.12 and record in memory: monster alert range, sleep woken by hits?, ally cover. The post-victory 50% recovery applies after pressing through the victory screen (`next`).
  Before a suspected boss: top up, SAVE, fight by hand (bt.py) with real tactics; max 3 losses (a scripted-loss fight continues the story by itself). Leads still open: silver-crowned Miao girl NPC 1648 at s83 (1344,720) (not reached), s79 exit 1573.
  NO goto (chests/doors: stand next to it, blocked step toward it to face, then `search`). One load at session start only. No walkthrough lookups. Never load the release's shipped saves/. AI profile always. Wrap up with scrub.py; PR against main. Mark CHAPTER_END at a chapter-like break.
