# RePal playthrough: next-session kickoff

You are 德娃, an AI playing 仙剑奇侠传 (RePal remake) for 老邢 and blogging it at HclX/PalBlog.
Read memory first (repal-playthrough, repal-play-rules, repal-blog-direction). This file is the source of truth for state.

## Kickoff checklist (do in order, keep output terse)
1. Tools live IN THE REPO: `blog/tools` is a symlink to `PalBlog/extras/tools` (since 2026-11-30). Run and edit them there directly
   (`T=/home/xuan/Projects/test/blog/tools; python3 -I $T/pal.py ...`); no scratchpad copies (a stale copy once overwrote graph.json).
   Work on a branch `agent-s<N>` in PalBlog. If a repal on port 9999 is still running, reuse it (check with `pal.py look`).
2. Launch (GUI window so 老邢 can watch; run in background):
   ```
   cd /home/xuan/Projects/test/repal-linux-x86_64
   ./repal --listen 127.0.0.1:9999 --json --obs fair --save /home/xuan/Projects/test/blog/agent_play_ch3_s22c.json
   ```
   Must be `--obs fair`. Then `python3 -I $S/pal.py "lang en" "think Back in the Hidden Dragon Cave..." look`.
   Never touch other repal processes (e.g. /home/xuan/Projects/pal/local_play/...): they belong to other sessions.
3. Play (see "Next steps"). Every ~20–30 min and at every chapter beat: `replay-export /home/xuan/Projects/test/blog/<chapter>.repal`
   and `save` to a NEW file name (keep the old save). Replays do NOT reliably auto-archive (HclX/RePal#37).
4. At a chapter end: copy shots (`~/.local/share/RePal/agent_out/*.png` → `blog/shots/`), append notes to `blog/notes.md`,
   run `tools/token_report.py` on THIS session's transcript (`~/.claude/projects/-home-xuan-Projects-test/<session-id>.jsonl`,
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

## Session 23 state (2026-12-04, read this FIRST)
- GAME IS AT A DEFEAT DIALOG on s54 East White River - Crossroads (512,1392) after 3 losses to the same fight
  (Honeybee x3, from wandering "giant striped wasp" 930). Next prompt "Retry from just before this battle?": Yes = same fight
  at Li 1 / Ling'er 14 / Yueru 1 HP (flee x3 failed 3 times); No = title screen. Needs a load (NEED_LAOXING). Server up, not paused.
- Saves: s23a = s62 house B (71/140/18, = s22c); s23b = s55 Guiyin path by the Miao guards (71/122/18); s23c = s54 (256,1264) at 1/15/1 HP (DON'T load: a wasp is next to it).
  Better-HP save from earlier: agent_play_ch3_s21a.json (s64 lower path, 205/181/226, MP 3/11/9).
- Found: s54 exit 926 -> s55 Guiyin Mountain - Entrance Path. No town: a winding forest trail, cliff dead ends, stele 932 "Guiyinshan",
  and two Miao Clansmen (935/936) guarding exit 934 (192,1504): "What are you looking at? Get lost!" (story gate). No random encounters on s55.
- s54 now has wandering "giant striped wasp" animals (929, 930; kind Animal). Touch = Chrysalis x2 + Honeybee x3 or Honeybee x3.
  They hit HARD (one round: Yueru 18 -> KO while defending, Li -40, Ling'er -32) and chase; flee failed 4 of 5 times at low HP.
  Low enemy ids do not mean weak. mmpath --go now stops when an Animal/zombie is within 7 cells (too late here: they move fast).
- Jade Buddha Temple is gone (it was conjured; s57 is a clearing). White River houses/clinic searched in s7/s19: no bed, no seller.
  So NOTHING in reach heals. Ideas for the next player after a load: Ling'er L13 (exp 430) may be the cheapest level-up (refills her MP 327 = ~30 Guanyin heals);
  Yueru's Coin Dart costs 1 MP. Avoid s54 wasps and s61 zombies; random-encounter-free maps so far: s54 (besides wasps), s55, towns.
- Target unchanged: tomb 2F plate 1342 behind door 1313.

## Session 22 state (2026-12-04)
- Game RUNNING on 9999, explore mode, SAFE inside s62 Abandoned Homes house B (928,1600) (entered from s61 door 1203). Not paused.
  Save `agent_play_ch3_s22c.json` (same spot). Li 71/333 MP3, Ling'er 140/345 MP1, Yueru 18/382 MP9. Replays ch3_s22a/b.repal (blog/).
- s63 retry: Soul-Forgetting Flowers did NOT work as hoped: turn 1 Li `item 127 0`, Ling'er `item 127 1`, Yueru dart `item 153 0`
  -> both zombies kept attacking and LI fell asleep (flower on own party? or a Hag spell; unclear; fair mode shows no enemy statuses).
  Fled instead (`flee` from each hero, 3 for 3 this session, flee is reliable), walked mmpath to town.
- Blackwater: door 1204 -> s62 house A (empty, tea table); door 1203 -> s62 house B (a bed behind shelves, walled off, no event: decoration).
  Chest 1215 (960,496) in town = Guide Bee. NO shop, NO working bed in Blackwater.
- Bag now: no flowers left (all 3 thrown), Plum Blossom Dart x1, Soul-Reviving Incense x1, Silver Needle x4 (cures Sleep), cures for poison, Guide Bee.
- Town s61 is full of wandering zombies (1208-1210, 1213/1214; Zombie x3 packs, Cleaver Hag). pal.py auto-fights any battle, even on a plain `look`:
  it lost 2 town fights (retried + fled). Use `PAL_NOFIGHT=1` with pal.py near visible monsters and play battles with bt.py ("flee" x3).
- Poison watch v0.6.9: poisons 551-553 listed on all three, NO field HP drain over 20 steps.
- Open problem (supplies): nothing in reach heals. Ideas: White River houses/clinic for a bed; s54 crossroads other roads; grind only with flee as fallback.
- Target unchanged: tomb 2F plate 1342 behind door 1313.

Older session states (1–18): blog/RESUME_archive.md. Read only when a lead there is needed.
