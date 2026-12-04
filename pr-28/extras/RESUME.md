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
   ./repal --listen 127.0.0.1:9999 --json --obs fair --save /home/xuan/Projects/test/blog/agent_play_ch3_s19d.json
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
- Watchable: NO manual loads (in-game battle retry OK); `think` captions often, in English; dialogue via paced `next` (line by line; `continue` skips ALL lines).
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

## Session 19 state (2026-12-04, read this FIRST)
- Launch save: `blog/agent_play_ch3_s19d.json` = s64 Graveyard & Tomb Exterior (416,1840), just arrived from the graveyard path. Tomb door = exit 1251 (560,264).
  Li L15 156/333 HP, MP 3 (!); Ling'er L13 297/345, 61 MP; Yueru L15 188/382, 9 MP. $18.3k. Meng Po's Soup x29, no herbs. Spare gear now equipped.
- SUPPLY PROBLEM (decide first): no shop or inn within reach (Blackwater ghost town; White River: weapons + sell-only pawnshop; clinic empty). MP only comes back on level-ups
  (they refill HP/MP). Options: (a) go in anyway, fight with plain attacks, heal with Ling'er 297 (10 MP ≈ +150) and Li 296 (6 MP ≈ +75), flee from big packs (tools/flee.py);
  (b) look harder for a seller: unvisited White River houses (exits 804–809), Blackwater Abandoned Homes s62, Jade Buddha Temple; (c) grind a level on the graveyard first.
- Route back to the 1133 pocket, ALL 1F (reverse of this session's way out; walked forward, not yet backward): door arrival (1344,1520) → mzpath to (608,1040)
  → `nw 2` `sw 15` `nw 2` `ne 3` → (352,1104) → `nw 8` → (224,1040) → `ne 3` → (272,1016) → step to (304,1000) (the one cell whose ne side opens into the pocket) → pocket → 1133 (432,968).
  Check with `mmpath.py X Y` first (the stitched map now has these cells). Forward moves in notes.md session 19.
- TARGET unchanged: 2F plate 1342 (576,1152) behind door 1313 (1313 ↔ 1342); find another way into that room (see session 18 list of unwalked cells near 2F 1294 and 1F 1133).
- ENGINE: v0.6.9. NEW HANG (HclX/RePal#54): don't end a batch with `pause` right after an exit `goto`; export the replay within the first ~30 min of every session.
- pal.choose thresholds raised to keep MP for heals. New tool flee.py. Token rows for sessions 9–19 due at the chapter end (session 19 = c60b935a-bd3c-4084-8ab5-6565d9352c4e.jsonl).

## Session 18 state (2026-12-04, read this FIRST)
- Launch save: `blog/agent_play_ch3_s18i.json` = 1F NW corner (336,888), beside chest 1198 (looted) and exit 1133. Li L15 191/333 HP 39 MP, Ling'er 176 HP 8 MP, Yueru 164 HP 10 MP. $17.9k.
  NO healing items left except Meng Po's Soup x26 (revive 50%), Soul-Reviving Incense, a Royal Jelly used. Three wipes this session (two won/fled on retry).
- FIRST: restock. Walk out of the tomb (1F entrance stairs in the east; mzpath to the arrival side) to Blackwater Town: inn (full HP/MP), buy lots of Hemostatic Herbs / Wound Salve / MP items
  (Yueru and Ling'er live on MP). Consider equipping the unused gear in the bag (Arhat Robe, Pauldrons, Rattan Armor, Cloak). Then come back.
- Route back to the north part (all 1F): west corridor (512,1312) `nw 10` → (320,1216) → `ne 12` → (576,1088) → `se 8` → (704,1152) → `ne 4` → `nw 8` → (640,1056) → `nw 2` → exit 1133 (nw ~16). Re-walk that last stretch by hand once (engine `goto 1133` did it).
  1133 → 2F (288,1120) beside 2F 1294 (1133 ↔ 1294).
- TARGET on 2F north: plate 1342 (576,1152) is BEHIND door 1313 (alcove (528,1144), s18_ad). Rule: door 1299+2k ↔ plate 1335+k, so 1313 ↔ 1342. Find the other way into that room
  (it runs SE toward zombie 1392 (880,1288) and chest 1398 (960,1184)). Unwalked near 1294: (288,1120) ne 6 / nw 1, (384,1168) nw 7, (464,1128) se 3; on 1F around 1133: (336,888) se 9 / sw 7, (384,944) nw 8.
  Unseen: plates 1340, 1341, 1344–1348; doors 1309, 1311, 1317–1325; 1F doors 1146/1148, plates 1154/1155, exit 1137.
- DONE this session: door 1333 (opened by plate 1352 in s17) → coffin room + south lantern corridor (chest 1394 Wound Salve), a loop, no exits. Stair 1297 top = dead end. 1F west corridor nooks, 2F hidden-region side lanes: dead ends.
- Tools: pal.choose revives a fallen member with Meng Po's Soup (item 97 <idx>). Engine `goto x y` to a far point replies "reachable exits/stairs: #..." for your region: a cheap region test.
  The stitched 2F map has gaps (mmpath often says "no path"): fall back to route.py with the moves in notes.md. A flee loop lives in the scratchpad only (wait for `prompting`, send `flee`); add it to tools if needed.
- Token rows for sessions 9–18 due at the chapter end (session 18 = 5e12f1dd-1bb5-4b98-a770-e0cf88cdd300.jsonl).

Older session states (1–17): blog/RESUME_archive.md. Read only when a lead there is needed.
