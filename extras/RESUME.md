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

## Session 159 state (2026-12-27, headless, RePal v0.6.18 + packs_v11) -- post-"Run!" trigger still not found; palace rooms wall-searched, dungeon lift dead
- Game RUNNING headless (PID 21855, ours: check `ps -o pid,args -p 21855` shows --user-dir repal_profile). Save `agent_play_ch3_s159_stop.json` (s280 forecourt (1056,1216); party Li L94 + Ling'er L64 + A-Nu L75); _a = s280 tip. Replays ch3_s159_a/b/c.repal.
- Credits card (main agent's question): shots/s158_cult_won.png was taken in EXPLORE mode right after the S158 win (play_log 07:39:37Z, after save + replay-export). Not reproduced by save + replay-export + HD shot now (normal map). Replay video renders desync, no credit frame found. The game is NOT over: explore mode, full control (已验证 by look/walking). 猜测: the post-win script drew a picture that the engine showed as the credits card.
- Done this session (已验证): s280 tip (1216,1536) = raised wall-top dead end, se/sw blocked; s281 sprites 5054 (Leader's body) / 5057 / 5058 talk = nothing; s285 lift 5065 (1040,712) NO LONGER RIDES (S157 rode it with `se 1` -> cutscene -> s287; now every side + talk + search = nothing), so the dungeons beyond s285/s286 are cut off; srchall (search at every blocked edge) with 0 hits in s284 (372 cells), s281 (1438), s282 (663), s277 (107), s280 (1996; flood 2004 cells, no new events). Hidden id 5059 belongs to s282 (5060 is its exit), 5063/5064 probably s284, 5055/5056 s281.
- NEXT (猜测): (1) srchall the rest: s278 (1775), s283 (s280 gate fence for floods: BOX="1240,600,1500,800"); (2) `use` story/odd items facing the s281 pit, the throne, the jail cells; (3) s278 exit 4994 (240,1480) never taken; (4) if all fail, this is likely an engine/script BUG after the post-win picture: report NEED_LAOXING with the s158_g_cultwon save (taken right after the win) and this evidence.
- Tools: blog/s159/flood.py (exact-cell AVOID, BOX fence, merges walked cells into /tmp/s159/seen_<sc>.json), walk.py X,Y (BFS over walked cells, direction steps), sweep.sh SECS N (flood + boss.py fights + victory clicks). srchall needs exit cells as args: fence ±80x48 around every exit (see notes) or it leaks.
- Supplies: HP ~100% all, MP Li 90% / Ling'er 87% / A-Nu 93%. Royal Jelly ~21, Heavenly Jade Dew 1, Snow Lotus Seed 2, Mystic Lingzhi 2, Celestial Life Dew 2, Soul-Ransom Lantern 1, Soul-Reviving Incense 1, Immortal Peach 3, Holy Spirit Talisman 2. Cash 268k. Sacred Spirit Pearl is equipped on Ling'er (bag shows it gone). No shop.
- Standing instructions (carry on): autochain night, keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11` and `--user-dir ~/Projects/test/repal_profile/RePal`; 老邢 runs his own repal (~/Projects/pal/local_play): NEVER kill by name, stop ONLY PID 21855 with kill -TERM; goto disabled; save/replay-export take bare file names (shot needs .png); before any story trigger or boss: heal + fresh save; bosses via a hand plan, read every story line; heal after EVERY fight; open EVERY chest; use `shot --small`; zsh shell. When stuck: sweep the whole map, talk to everyone, search every prop, compare with the past twin scene; report CHAPTER_END at a big cutscene / end of the Nanzhao arc; GAME_END with shots if a title screen / The End appears.

## Session 158 state (2026-12-27, headless, RePal v0.6.18 + packs_v11) -- CULT LEADER BEATEN (3rd try); after "Oh no! Run!" the next trigger is not found yet
- Game RUNNING headless (PID 21855, ours: check `ps -o pid,args -p 21855` shows --user-dir repal_profile). Save `agent_play_ch3_s158_stop.json` (s277 West Wing (Finale) (784,1560); party Li L94 + Ling'er L64 + A-Nu L75). Saves _a/_b (s281 by throne south door), _c (s281 main door), _d (after Ling'er falls), _e (s284), _f_cultboss (s281 just before the Cult Leader fight), _g_cultwon (after the win), _h (s285). Replays ch3_s158_a/b/c.repal. Shots shots/s158_cult_won.png (HD), s158_secret1/gate/throne9.
- Story done (verified): s281 5051 (1696,1440) / 5052 (960,1056) -> s278 Throne Room (Finale). The way to King Wu is a 1-cell diagonal path (my flood found it): King Wu (fake) scene at (1408,1104) -> fight 2 King Wu's Guards -> Tree Demon (fake king, Li+A-Nu only) -> Ling'er "dies" -> s278 exit 4995 (1824,1456) -> s284 Inner Hall (Finale) (nothing there) -> back in s281 near (1120,1344) the Cult Leader scene + BOSS Moon Cult Leader (summons Azure Beastmen, Iron-Rod Demons, Birdmen; AoE ~500/hero/round, inflicts confusion). Lost twice, won the 3rd try (plan in notes / blog/s158/boss3.py). After: he kills himself, "Huh...? What's going on?" Ling'er "Oh no! Run!" ": ..." -> explore at the same spot, sprites 5054 (his body), 5057/5058 (girls) say nothing.
- Scene map (verified): s280 "Secret Room" = the palace forecourt (s281 5048 (592,1624)); stairs sw lead down to a grass terrace, which ends at a wall-top tip (1216,1536) (shots/s158_gate.png). The past s229 had exit 4274 at (1280,1536) there; here no event, steps se/sw are 0, search nothing. s282 East Room 1 (5049 (464,1224)): corridor, nothing. s283, s284, s277, s278: flood-walked after the boss (all cells), no new events. s278 also has exit 4994 (240,1480) (guess: the pair of 5052).
- NEXT (leads, 猜测): (1) missing event ids 5055/5056/5059/5063/5064 (sprite-less, probably the next trigger); (2) the forecourt tip (1216,1536) = the past exit 4274 to the flooded street; try every step/search there again and around the terrace edges; (3) the dungeon below (s285 via the s277 stairs, from (848,1544) `nw 1`) is where the water monster lived 10 years ago (past s233 waterway): sweep s285-s290 for new events (S158 only did a short s285 flood: nothing new, a Plague God fight). (4) Talk to the party sprites standing next to them from every side.
- Tools: blog/s158/flood.py = safe single-step DFS flood (stops on any dialog/battle, AVOID="x,y;..." fences hidden stairs; it can still leak through an exit on backtrack). boss3.py = the winning Cult Leader plan (names, not idx: hero order in battle is Li 0, Ling'er 1, A-Nu 2).
- Supplies: HP 100% all, MP Li 94% / Ling'er 91% / A-Nu 95%. Royal Jelly ~21, Heavenly Jade Dew 1, Snow Lotus Seed 2, Mystic Lingzhi 2, Mouseberry 8, Celestial Life Dew 2, Soul-Ransom Lantern 1, Soul-Reviving Incense 1, Immortal Peach 3, Holy Spirit Talisman 2. Cash 265k (All-or-Nothing Toss costs 5000 a throw). Ling'er now wears Sacred Spirit Pearl (MAG 745->897). Vajra Pearl (DEF+90) still in the bag. No shop.
- Standing instructions (carry on): autochain night, keep going, don't stop to ask, nobody watching = play fast; ONE load at session start only; relaunch MUST add `--packs-dir ~/Projects/test/packs_v11` and `--user-dir ~/Projects/test/repal_profile/RePal`; 老邢 runs his own repal (~/Projects/pal/local_play): NEVER kill by name, stop ONLY PID 21855 with kill -TERM; goto disabled; save/replay-export take bare file names (shot needs .png); before any story trigger or boss: heal + fresh save; bosses via a hand plan, read every story line (tk.py), on a loss use the in-game retry (`next` then `yes`) and rethink; heal after EVERY fight; open EVERY chest; HD shots ~1.5k tokens (use `shot --small`); Bash shell is zsh. When stuck: sweep the whole map, talk to everyone, search every prop; compare with the past/present twin scene (stairs, doors work without events); report CHAPTER_END at a big cutscene / end of the Nanzhao arc.

