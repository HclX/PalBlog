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
   ./repal --listen 127.0.0.1:9999 --json --obs fair --save /home/xuan/Projects/test/blog/agent_play_ch3_s24c.json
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

## Session 25 state (2026-12-04, COMBAT DIAGNOSTIC, read this FIRST)
- Game RUNNING on 9999, explore, 2F arrival area (384,1136) (I wandered up the 1133 stairs while pacing for encounters). Not paused.
  Save `agent_play_ch3_s25b.json` (same spot): Li 333/333 MP3, Ling'er 237/345 MP23, Yueru 353/382 MP45, Soup x9. Replays ch3_s25a/b.repal.
- LEAD #1 (from 老邢's walkthrough lookup, verify): after the cure, talk to Herb Boy A-Bao (npc 898, s52 Doctor Han's Courtyard) AGAIN:
  he should open a medicine shop (Spirit-Restoring Pill 还神丹 for MP, maybe herbs). We never re-talked him. Tomb lower floors / Blood Pool chests also hold 还神丹.
- WHY FIGHTS HURT (measured): POISON. Zombie hits (even a defended 1-dmg hit) add poisons that persist after battle and tick EVERY battle round:
  551 = 7, 552 (Corpse) = 12, 553 = 20 per hero per round. We carried all three on everyone: 110 HP/round = 80% of fight-1 damage
  (3 Zombies, 7 rounds: 445 poison vs 113 from hits). No drain in the field. Ling'er Purify 306 (7 MP, battle only) cures one hero. The feed
  labels the ticks as an attack by the last enemy (log bug). Portraits turn green when poisoned (visible on screen; `party[].poisons` in JSON).
- WE HAVE BIG HEALS: Ling'er Five-Qi Harmony 300 (40 MP, all allies +300, field OK; in battle healed 708), Guanyin 297 (10 MP/150),
  Yueru Spirit Renewal 298 (18 MP/220, field OK), Li 298 too. "No healing in reach" was wrong: MP is the healing; MP items are the bottleneck.
- WE HAVE BIG DAMAGE: Ling'er Samadhi Fire 328 (16 MP) hit 2 zombies for 268 each; Thunder 316 (7 MP) 133. Her melee is ~38. Zombie HP ~350-380,
  Crouching Arhat ~400-500. Melee: Li ~90 (crits 180-280), Yueru ~70 (crit ~190). Yueru Sword-Qi Finger 337 = 7 MP all enemies (untested).
- Enemy hits are small: Zombie 17-31 (often "Block"), Arhat Wind Spell 26-51. Defend works (zombie 17 -> 1). Flee works only when all 3 choose flee,
  and the enemies get a full round first (single Arhat flee cost 50).
- pal.choose problems (NOT changed yet): never Purifies; Ling'er never casts attack spells (s24 rule); never uses 300; Yueru 337 only at MP>=180;
  post-fight field heal only uses Li 296 (Li has 3 MP) -> it never heals. Fix these before the next auto-run.
- Enemy statuses: battle JSON has `statuses`/`poisons` per enemy, but a Soul-Forgetting Flower (`item 127 2`) showed nothing in JSON/feed/screen and the
  zombie kept acting. The bag tags the flower "1 ally", so the throw may target allies: unverified.

## Session 24 state (2026-12-04, read this FIRST)
- Started from a load of s19c (White River clinic; sessions 20-23 discarded). Game RUNNING on 9999, explore, 1F tomb lane under the 1133 stairs (560,984). Not paused.
  Save `agent_play_ch3_s24c.json` (same spot): Li 169/333 MP3, Ling'er 199/345 MP117, Yueru 262/382 MP81, Meng Po's Soup x8, no herbs. Jade Buddha Pearl now on Ling'er.
  Other saves: s24a = s64 tomb grounds (416,1840) 231/326/268, Ling'er MP177; s24b = 2F (288,1120) just up from 1133. Replays ch3_s24a/b.repal.
- Walk-in worked: clinic -> s64 -> tomb -> 1133 pocket -> 2F with flee on every fight (mmpath/route.py + ROUTE_FIGHTER=flee.py). Cost ~550 HP + 120 Ling'er MP.
  Fights won: lone Cleaver Hag on s61 (cost ~400 HP! never fight her), Ghost Lantern (free), Ghost Lantern + 2 Zombies blocking the pocket cell (304,1000) (~240 HP).
- FLEE IS NOT FREE in the tomb: enemies hit before you escape. 2F Zombie Soldier x3 flee cost 290 HP; 1F Zombie x3 flee ~160. Encounters every ~10 steps on 2F north, almost all packs of 3.
- pal.choose changed: Ling'er never casts Flame Spell (MP = heals only); Yueru throws Coin Dart (344, 1 MP + 500 Wen) at tough packs when MP >= 40. Untested in battle yet.
- New facts: 2F exit 1294 (320,1104) -> 1F (448,944), the SAME 1133 pocket (no new area). Door-1313 alcove (528,1144) is a dead end (all 4 directions blocked).
  From (496,1160) the 2F view shows plate 1342 ne/se ~4-6 beyond a wall, zombie 1357 + flame 1356 in a corridor to the SW ("not connected"), chest 1396 se24.
  1F pocket walked: (288,864) sw 7 -> corner (176,920) dead end; (320,992) se 7 -> lane (432,1048) ne 8 -> (560,984) dead end (lane under the stairs, nw back to 1133).
- Open problem unchanged: no healing source in reach; MP only refills on level-ups (Ling'er L13 EXP 164, next maybe ~430). I stopped at ~45-60% HP / Ling'er 36% MP
  instead of pushing on. Decision needed: push into the 2F north with the 8 soups as buffer, or another plan.
- Target unchanged: 2F plate 1342 behind door 1313. Untested leads: 2F arrival (288,1120) ne 6 / nw 1, (384,1168) nw 7; unseen plates 1340/1341/1344-1348, doors 1309/1311/1317-1325, 1F exit 1137.

Older session states (1–18): blog/RESUME_archive.md. Read only when a lead there is needed.
