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

## Session 100 state (2026-12-18, headless, fast, RePal v0.6.13) -- 7 DRAGON PILLARS BROKEN; TOWER COLLAPSED (CHAPTER END); YUERU DIED; Li alone at the Holy Aunt's house (s174)
- Game RUNNING on 9999 (HEADLESS), s174 "Holy Aunt's House - Interior" (592,472), explore, party = Li ALONE (L36 810/846 HP 507/585 MP). Save `agent_play_ch3_s100_stop.json`. Others: s100_a (s144 start), s100_b/c/d (s144 between pillars). Replays ch3_s100_a.repal, ch3_s100_b_tower_end.repal.
- s144 (已验证): 7 "red jade pillar with coiled dragon" objects; `talk` = one dragon fight each (Wind/Earth/Venom/Lightning/Ice/Golden/Fire), pillar gone after the win. 0 losses with duo3.py ATK_Y="magic 344 0" (Li Battle Qi + Drunken Moonstep = ~1400 x2 per turn). After the 7th: collapse cutscene s149 -> s150/151 -> s174.
- Story (已验证, blog/dlg_s100.txt): Ling'er alive and pregnant; Old Granny (Holy Aunt, ex-Saintess) needs a [Phoenix Egg] (Golden-Winged Phoenix nest, Sacred Wood "on this holy mountain") + [Qilin Horn] (Qilin Cave, Dali, White Miao). Do NOT kill either beast. Yueru dead ("skull was shattered"); Granny to Sword Saint: "I know plenty of ways to keep her from dying" (猜测: Yueru comes back later).
- Yueru's/Ling'er's gear (已验证 via bag ★ NEW ITEM): Nine-Section Whip, Maiden's Twin Swords, Jade-Gold Hairpin, Iron Scale Armor, Rainbow Feather Cloak, Bodhi Kasaya, Iron-Soled Boots, Scented Sachet, Meng Po's Soup returned to the bag. Re-equip Li from them (Bodhi Kasaya?).
- NEXT: talk to everyone in s174 (3027 sleeping girl gave no dialog from (592,472); walk next to her), leave the house, find the Holy Aunt / village, Sacred Wood (Phoenix Egg) first. New area: run look -e at each spot; shops likely in the Miao village.
- Supplies: Li 96% HP, 87% MP, solo. Guanyin 4, Holy Spirit 3, Cleansing 1, Clear Mind 1, Celestial Talisman 5 (throw), Meng Po 1. Wen 99162 (Coin Dart spent ~26k). Restock: unknown, likely the Miao village outside.
- Standing instructions: goto DISABLED; NO loads without OK; whole-map interact rule; taiji = teleporter; dlgrec for dialogue (raw sockets read the GREETING line first); boss/story fight: replay-export + save BEFORE, per-turn log, HP bound, 3-5 line plan per retry, max 3 losses, retry = in-game Yes (may return before the trigger: walk back); Wine God 370 only if desperate; replay-export by hand (headless, relative names); find it yourselves; headless fast on weekdays; few screenshots; wrap ~120k ctx; branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

## Session 99 state (2026-12-18, headless, fast, RePal v0.6.13) -- HELLWARDEN KING BEATEN (try 2); BOOK IMMORTAL'S PLAN; DOVE INTO THE POOL (s144)
- Game RUNNING on 9999 (HEADLESS), s144 "Demon Lock Tower - Seven-Star Dragon Pillars" (1296,328), explore. Save `agent_play_ch3_s99_stop.json`. Others: s99_preboss (s145 just before the trigger), s99_postboss (s152 platform), s99_vortex (s152 by the vortex). Replays ch3_s99_a..f.repal (b = loss 1, d = win).
- Boss (已验证): Warden King (enemy 121) + Greataxe Warriors. Try 1 lost (MP ran dry, he took >=12883). Try 2 WON in ~26 rounds: tools/duo3.py with ATK_Y="magic 344 0" (Yueru Coin Dart ~240/hit, 1 MP + 500 Wen) + Ling'er Five-Qi 300 (300 to all, 40 MP). Boss HP ~13.4k (sum dealt in the winning try 13397). Loot Bodhi Kasaya, 5107 exp, Yueru L35. Wine God NOT used. Losses: 1.
- Story (已验证, dlg_s99_after_boss.txt): s153 Heavenly Demon King + Ghost Emperor ask for a way out; Book Immortal: the 11 sword pillars hold the tower up; dive into the demon-dissolving pool at the OUTFLOW (thinner grease), break the support points under it; demons gather on the platform. Ling'er can bear the water and comes along.
- s152 Demon Pool (Post-Battle): exit 2560 (512,1184) = way back; object 2562 "swirling dark crimson vortex" (976,1096) off the SE end of the walkway from (944,1032): `talk 2562` -> s144.
- s144: just arrived; frontier walk (tools/scratch_s99/fw.py, SC=144) found object 2471 "red jade pillar with coiled dragon" (1472,448). NOT touched. 猜测: 7 such pillars = the support points (Coiled Dragon/Seven-Star layout); a fight may guard them.
- Ling'er re-geared (已验证 via kb.py): Twin Dragon Swords #181, Jade Buddha Pearl #274 (MAG 283->371), Heartguard Mirror #228. NEW skill: Serpent's Dream 295 (99 MP, Nuwa transformation, all stats up), unused yet.
- NEXT: save, then talk/search pillar 2471; walk s144 with fw.py (SC=144, stops at each new event); break all support points; back to the platform.
- Supplies: Ling'er L30 559/605 303/593, Li L35 714/822 402/564, Yueru L35 832/832 448/448. Used in the win (approx, see duo_s99.jsonl try 2): some Holy Spirit/Peach/revives. Wen 125662 (Coin Dart fuel). No shop. Party heal: Five-Qi 300.
- Standing instructions: goto DISABLED; NO loads without OK; whole-map interact rule; taiji = teleporter; dlgrec for dialogue (raw sockets must read the GREETING line first, like dlgrec/kb.py: duo.py/duo3.py don't, so every reply is one behind; works because each reply carries full state); boss/story fight: replay-export + save BEFORE, per-turn log, HP bound, 3-5 line plan per retry, max 3 losses, retry = in-game Yes (it returns to EXPLORE just before the trigger, not into the dialog); Wine God 370 only if desperate; replay-export by hand (headless, relative names); find it yourselves; headless fast on weekdays; few screenshots; wrap ~120k ctx; branch agent-s<N> off FRESH origin/main; scrub; PR; never comment on GitHub; 已验证/猜测.

