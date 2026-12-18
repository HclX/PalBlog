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

## Session 83 state (2026-12-17, headless, fast, RePal v0.6.13) -- TAIJI HUNT ON 1F: NO TAIJI ON ANY REACHABLE 1F FLOOR (NEED_LAOXING)
- Game RUNNING on 9999 (HEADLESS), s165 1F (1120,304) (nook by the blood pool, chest 2843). Save `agent_play_ch3_s83_end.json` (s83_a = start). Replays ch3_s83_a/end.repal. Li L29 637/647 441/441, Yueru L28 605/653 351/351.
- 老邢's key (s83 prompt): taiji (yin-yang) floor symbols are TELEPORTERS, not listed in events; step onto the CENTRE, `look`, else `search` + step off/on.
- Done (已验证): tools/mosaic.py over all of seen_165 (42 small shots, 1:1 world image blog/shots/s83_mosaic165.png): NO taiji symbol on any reachable 1F floor (taiji in s146 is ~90 world px wide, would be obvious). Unshot holes are only where no seen cell is near: around chest 2848's walled room (x960..1280,y855..895), and SE x1280..1700,y890..1150 (no reachable cells). Brown wooden door at (~448,248): nw blocked from 3 cells, `search` started a Boar-Head Fiend fight (won), door does not open. Blood pool railing: steps nw + `search` along all of it (1440,288)->(1104,312): nothing (pool not walkable).
- Teleporter network so far: s146 taiji #2 (event 2479 ~(1552,376)) -> s165 1F (1440,288), one-way. s146 taiji #1 (west ~(1184,576)): nothing (S81). 1F: none found.
- NEXT ideas (猜测): the taiji may be inside the walled rooms (chest 2848 room has a Fox Spirit flame inside, so monsters reach it; its brown door ~(974,882)); talk to every remaining map monster (2816-2828/2840/2841, only 2823/2826 talked); ask 老邢 where on 1F his taiji is (screenshot area / which room).
- Supplies: Li 98%/100%, Yueru 93%/100%. Guanyin x2, Holy Spirit x3, Vajra x15, Roast Pork x7, Meng Po x3, Lantern x2, Incense x4. No shop.
- Standing instructions: goto DISABLED; NO loads without OK; whole-map interact rule; taiji = teleporter (step on centre, look, search, step off/on; record from/to scene+coords); jar demon fight: replay-export + save before, duo.py per-turn log, HP lower bound, 3-5 line plan per retry, max 3 losses, Retry after loss, open Vajra(63)+Celestial Battle Qi 311, heal first; Pondering Ghost: ask Book Immortal; NEED_LAOXING before Hellwarden King, if supplies low, or after 3 losses; save every new place (agent_play_ch3_s<N>_*.json relative); dlgrec to file; headless fast; wrap ~120k ctx; branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

## Session 82 state (2026-12-17, headless, fast, RePal v0.6.13) -- 1F WHOLE-MAP SWEEP: NO JAR, NO BAGUA GATE FOUND (NEED_LAOXING)
- Game RUNNING on 9999 (HEADLESS), s165 1F (736,912). Save `agent_play_ch3_s82_end.json` (also s82_a = start area, s82_b before the blob fight). Replays ch3_s82_a/b/end.repal. Li L28 583/626 432/433, Yueru L28 614/650 351/351.
- 老邢's pasted walkthrough (notes "walkthrough text 老邢 pasted, 2026-12-17"): jar (壶) demon -> beat it -> it opens the Bagua gate in the NORTH; next floor Pondering Ghost (沉思鬼) + Book Immortal (书中仙) on the right; top: Ling'er + Hellwarden King (镇狱明王).
- Done (已验证, raw `look` events at 42 tour points over all of seen_165 + screenshots): every event on 1F = 10 chests (2843-2848, 2853-2856; 9 opened this session: Incense, Wind/Thunder/Guanyin/Fire/Earth Spirit Talismans, Sarira Relic, Taoist Master Talisman, Trial Fruit) + wandering map monsters 2816-2828/2840/2841: "bald stout man holding round shield" (NPC kind) = Chubby Fiend (talked 2823: plain fight, respawns), "floating blue flame" = Fox Spirit, "dark blue rounded blob" (Animal kind) = 2x Conjoined Fiend (talked 2826: plain fight). NO jar/pot sprite or event anywhere, no Bagua gate in the north part (shots of the north corridor and blood pool: walls, green barred windows, plain grey/brown doors only).
- Chest 2848 (1184,864) sits in a walled diamond room (brown door on its NW wall); minimap shows walls all round, no seen cell borders its floor, `talk 2848` does not walk there. S77 stood inside it only via the old goto pathing (猜测: goto put the party in an unreachable room, like S74's ledge). The other unseen '.' diamonds (x336..560 y590..830 etc.) are likewise walled rooms (猜测: rooms behind the closed grey/brown doors).
- NEXT ideas (猜测): the jar may not be on 1F of this map: maybe in the s146 Taiji hall (unreachable now: 1F entry is one-way) or the doors open from a trigger we lack. Ask 老邢 whether the jar is in the hall before the tower, and how the walkthrough reaches 1F.
- Supplies: Li 93%/100%, Yueru 94%/100%. Guanyin x2(+1 from chest? bag shows x2), Holy Spirit x3, Vajra x15, Roast Pork x7, Meng Po x3, Lantern x2, Incense x4, Celestial Talisman more. No shop.
- Standing instructions: goto DISABLED; NO loads without OK; whole-map interact rule (talk to every character/event incl. jars and map monsters; nothing happens by waiting); jar demon fight: replay-export + save before, duo.py per-turn log, HP lower bound, 3-5 line plan per retry, max 3 losses, Retry after loss, open Vajra(63)+Celestial Battle Qi 311, heal Li first, Wine God only if desperate; Pondering Ghost: ask Book Immortal; NEED_LAOXING before Hellwarden King if supplies low; dlgrec to file; save every new floor (agent_play_ch3_s<N>_*.json relative); headless fast; wrap ~120k ctx; branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

