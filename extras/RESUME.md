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

## Session 158 state (2026-12-27, headless, RePal v0.6.18 + packs_v11) -- CULT LEADER BEATEN (3rd try); after "Oh no! Run!" the next trigger is not found yet
- Game RUNNING headless (PID 21855, ours: check `ps -o pid,args -p 21855` shows --user-dir repal_profile). Save `agent_play_ch3_s158_stop.json` (s277 West Wing (Finale) (784,1560); party Li L94 + Ling'er L64 + A-Nu L75). Saves _a/_b (s281 by throne south door), _c (s281 main door), _d (after Ling'er falls), _e (s284), _f_cultboss (s281 just before the Cult Leader fight), _g_cultwon (after the win), _h (s285). Replays ch3_s158_a/b/c.repal. Shots shots/s158_cult_won.png (HD), s158_secret1/gate/throne9.
- Story done (verified): s281 5051 (1696,1440) / 5052 (960,1056) -> s278 Throne Room (Finale). The way to King Wu is a 1-cell diagonal path (my flood found it): King Wu (fake) scene at (1408,1104) -> fight 2 King Wu's Guards -> Tree Demon (fake king, Li+A-Nu only) -> Ling'er "dies" -> s278 exit 4995 (1824,1456) -> s284 Inner Hall (Finale) (nothing there) -> back in s281 near (1120,1344) the Cult Leader scene + BOSS Moon Cult Leader (summons Azure Beastmen, Iron-Rod Demons, Birdmen; AoE ~500/hero/round, inflicts confusion). Lost twice, won the 3rd try (plan in notes / blog/s158/boss3.py). After: he kills himself, "Huh...? What's going on?" Ling'er "Oh no! Run!" ": ..." -> explore at the same spot, sprites 5054 (his body), 5057/5058 (girls) say nothing.
- Scene map (verified): s280 "Secret Room" = the palace forecourt (s281 5048 (592,1624)); stairs sw lead down to a grass terrace, which ends at a wall-top tip (1216,1536) (shots/s158_gate.png). The past s229 had exit 4274 at (1280,1536) there; here no event, steps se/sw are 0, search nothing. s282 East Room 1 (5049 (464,1224)): corridor, nothing. s283, s284, s277, s278: flood-walked after the boss (all cells), no new events. s278 also has exit 4994 (240,1480) (guess: the pair of 5052).
- NEXT (leads, 猜测): (1) missing event ids 5055/5056/5059/5063/5064 (sprite-less, probably the next trigger); (2) the forecourt tip (1216,1536) = the past exit 4274 to the flooded street; try every step/search there again and around the terrace edges; (3) the dungeon below (s285 via the s277 stairs, from (848,1544) `nw 1`) is where the water monster lived 10 years ago (past s233 waterway): sweep s285-s290 for new events (S158 only did a short s285 flood: nothing new, a Plague God fight). (4) Talk to the party sprites standing next to them from every side.
- Tools: blog/s158/flood.py = safe single-step DFS flood (stops on any dialog/battle, AVOID="x,y;..." fences hidden stairs; it can still leak through an exit on backtrack). boss3.py = the winning Cult Leader plan (names, not idx: hero order in battle is Li 0, Ling'er 1, A-Nu 2).
- Supplies: HP 100% all, MP Li 94% / Ling'er 91% / A-Nu 95%. Royal Jelly ~21, Heavenly Jade Dew 1, Snow Lotus Seed 2, Mystic Lingzhi 2, Mouseberry 8, Celestial Life Dew 2, Soul-Ransom Lantern 1, Soul-Reviving Incense 1, Immortal Peach 3, Holy Spirit Talisman 2. Cash 265k (All-or-Nothing Toss costs 5000 a throw). Ling'er now wears Sacred Spirit Pearl (MAG 745->897). Vajra Pearl (DEF+90) still in the bag. No shop.
- Standing instructions (carry on): autochain night, keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11` and `--user-dir ~/Projects/test/repal_profile/RePal`; 老邢 runs his own repal (~/Projects/pal/local_play): NEVER kill by name, stop ONLY PID 21855 with kill -TERM; goto disabled; save/replay-export take bare file names (shot needs .png); before any story trigger or boss: heal + fresh save; bosses via a hand plan, read every story line (tk.py), on a loss use the in-game retry (`next` then `yes`) and rethink; heal after EVERY fight; open EVERY chest; HD shots ~1.5k tokens (use `shot --small`); Bash shell is zsh. When stuck: sweep the whole map, talk to everyone, search every prop; compare with the past/present twin scene (stairs, doors work without events); report CHAPTER_END at a big cutscene / end of the Nanzhao arc.

## Session 157 state (2026-12-26, headless, RePal v0.6.18 + packs_v11) -- OUT OF THE DUNGEON: s285 west stairs -> s277 West Wing (Finale) -> s281 Final Battle -> s283 East Room 2 (Finale)
- Game RUNNING headless (PID 21855, ours: check `ps -o pid,args -p 21855` shows --user-dir repal_profile). Save `agent_play_ch3_s157_stop.json` (s283 Nanzhao Palace - East Room 2 (Finale) (1088,1328), south corner of the big room; party Ling'er L63 + Li L92 + A-Nu L73). Saves _b (s277 arrival), _c (s281 arrival). Replays ch3_s157_a/b/c.repal. Shots shots/s157_q (s285 stairs alcove), s157_westwing (HD, s277), s157_t (s281 corridor), s157_e (s290 west causeway).
- THE WAY ON (verified by walking): the dungeons are the SAME maps as the 10-years-ago palace dungeon (s230/s241-s246: s285=s230 地牢入口, s286=s241, s287=s242, s288=s243, s279 hub=s244, s289=s245, s290=s246). s230 had stairs up to the palace in its west alcove; s285 has them too, with NO exit event listed: from (336,696) `nw 1` -> (320,688) `nw 1` -> s277 West Wing (Finale) (848,1528). s277 exit 4991 (672,1680) (from (688,1672) `sw 1`) -> s281 Final Battle (1296,1272). s281: corridor running NW-SE with carved-tablet doors; 5053 (1344,1248) = back to s277; 5050 (1328,1704) (from (1280,1680) `se 3`) -> s283 (304,872). s283: a big room + a ring corridor around a solid block, walked the whole ring (ne along the north side to (1056,608), se to (1792,1040), sw to (1344,1264), into the room's south corner): no events except back exit 5061 (256,848).
- Also closed (verified): hub 5007 (752,632) <-> s290 5211 (560,888) (a west causeway into Dungeon 6, chests there already open). s286 5083 (1360,1752) -> s285 (672,608). s286 SE corridor wall: searched the last segment (1680,776)->(1472,880): nothing. s286 chests 5103/5104 = empty. Flames 5098/5100: nothing. Soldiers are fights (Miao Spearman + Whip Miao Maiden).
- NEXT: s281 has more doors (one on the SW side near the arrival (1296,1272), one NW of (1216,1712)); walk the whole s281 corridor both ways (nw 10 from arrival not yet walked) and take every door. Ids 5047-5064 = s280-s284 (s280, s282, s284 not seen yet). Scene name "Final Battle": before any story trigger, full HP/MP + fresh save. s240 (past East Room 2) exit 4469 (256,848) = s283's 5061.
- mw2.py leaks through exits (it hit s286->s285 at the SW end of the corridor and s279->s288). After a leak restore /tmp/blocked_<sc>.json from /tmp/blocked_<sc>.s157bak (279/286/288 backups made). ab.py writes /tmp/ev_<scene>.json (event positions) for the current scene.
- Supplies: HP 100% all, MP Ling'er 91% / Li 90% / A-Nu 95%. Royal Jelly ~21, Soul-Reviving Incense 1, Soul-Ransom Lantern 1, Celestial Life Dew 2, Immortal Peach 3, Mystic Gourd Pill 3. Cash 297k. No shop seen yet.
- Standing instructions (carry on): autochain night, keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11` and `--user-dir ~/Projects/test/repal_profile/RePal`; 老邢 runs his own repal (~/Projects/pal/local_play): NEVER kill by name (no pkill, pgrep -x/-f), stop ONLY PID 21855 with kill -TERM; goto disabled; save/replay-export take bare file names (shot needs .png); heal after EVERY fight; before any boss full HP/MP + fresh save; open EVERY chest; verify position with look; HD shots cost ~1.5k tokens each (use `shot --small`); shell `sleep` > 110 s gets backgrounded; Bash tool shell is zsh (use ${=var} to split); `grep` is ugrep. Don't `use` consumables at doors. When stuck: not a map bug -> stand at every band tip, bring every never-seen block on screen, talk to everyone, search every prop; ALSO compare with earlier scenes that share the map (past/present versions): a feature there (stairs, door) may work here without an event.

