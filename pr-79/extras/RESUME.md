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
   XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s59_stop.json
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

## Session 60 state (2026-12-12, Sat, headless, fast, RePal v0.6.13) -- LIN TIANNAN DUEL WON (try 9); CAIYI DRUGGED/ATTACKED JINYUAN
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s124 Minister's Manor - Liu Jinyuan & Caiyi's Chamber (800,608)**, right after the Caiyi/Jinyuan cutscene. Not paused. Party = Yueru (leader) + Li, full HP/MP.
  Saves: `agent_play_ch3_s60_stop.json` (here); s60c (s117 right after the duel win), s60b/s60a (s114 before). Replays ch3_s60a-g.repal (g = whole session).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s60_stop.json`
- Duel (notes s60, 已验证): s114 was a trap pocket (party on the hall roof; every step toward the yard re-entered the hall), so no grinding/shopping was possible before it. Won on try 9 with tools/duel.py policy v2: Vajra whenever protect is gone, **Celestial Battle Qi 311 every 7 turns (triples Li's attack: ~510/hit)**, plain attack, Vital Restoration only at HP<=155 (his protected max is 146). His HP ~9.7-10.2k; after turn 7 he only casts Dragon Slayer (97/145 protected, 291 not).
- Story: Tiannan gives Yueru to Li ("take good care of her"); Caiyi came out of Black Spider Forest; s117 NE cobweb 2232 blocks the woods ("A giant spider web blocks the entrance"); s117 SW exit 2228 -> s108 Peony Garden (the back gate). In s124 Jinyuan accused Caiyi (knockout drug, fake past, "where do you go every night?") and wanted to tell his parents; Caiyi: "Forgive me, husband... I have no choice but to do this." -> cutscene -> Yueru "How could this happen?!". Text mode doesn't show what she did: render t21927-22652 of ch3_s60g.repal.
- NEXT: 1) see what happened (render frames), talk to Jinyuan 2285 (bed, ne of us) and follow the story (Lady Liu? Caiyi to the woods?); the cobweb probably opens now or later. 2) Grind in Black Spider Forest once it opens (Li L27, Yueru L26). 3) Pharmacy still not found: the s100/s114 gate side is reachable again via s118? (unverified), check s112/s111 boatman and the red-door house.
- Supplies: Li L27 574/574 407/407 (100%); Yueru L26 581/581 326/326 (100%). Heavenly Jade Dew x0 (used in the duel), Spirit-Restoring Pill x3, Roast Pork x9, Hemostatic Herb x1, Guanyin Talisman x1, Meng Po Soup x5, Soul-Reviving Incense x2, Soul-Ransom Lantern x2, Vajra Talisman x23, throwables, cures. **$13983**. Restock: none known (Maoshan Taoist s128 talismans only).
- Standing instructions (main agent, s42-s60, carry on): 老邢 delegated game decisions ("游戏你做主": grind vs retry, retries, recovery loads are mine; report after). Main story first. Max 3 losses per fight per session; after a loss choose Retry (No = title screen); after a retry step off the door; replay-export before every boss/story fight and before any load/return to title (headless writes NO auto replays, RePal#78). Duel/boss analysis (老邢 OK'd remembering attempts): log per turn (duel.py feed log), sum our damage as an HP lower bound, write 3-5 lines of "why it failed / what changes" before each retry and check it after.
  Talk to people (walk NEXT to them first); record ALL story dialogue with ticks (dlgrec.py in the same call as talk; `wait 300` through `cutscene` mode). Use story items on people. Read item descriptions. Restock at the first pharmacy (buy plenty of HP/MP items). Shops: `ui back` to close; never dlgrec/next in a shop. Sell most Vajra Talismans if a pawnshop turns up (keep ~10).
  No goto travel; goalwalk walks into exits next to arrival cells: AVOID the exit and its neighbours, or step 2-3 cells off first. Stair exits fire only along the stair direction. Before a suspected boss: top up, SAVE (new name), fight by hand with real tactics. No walkthrough lookups. AI profile always; headless + fast unless told 老邢 is watching; never mute.sh/pactl. Work only in PalBlog (branch agent-s<N> off origin/main); wrap up with scrub.py; PR against main; never touch _posts; never comment on GitHub. Mark CHAPTER_END at a chapter-like break.

## Session 59 state (2026-12-12, Sat, headless, fast, RePal v0.6.13) -- DUEL #6 LOST; "NO" AT RETRY = TITLE SCREEN (NOT A SCRIPTED LOSS); RELOADED
- Game RUNNING on 9999 (HEADLESS, v0.6.13, AI profile), explore, **s114 Minister's Manor - Front Courtyard (1184,1040)** (same spot as s58 stop), not paused. Party = Yueru (leader) + Li, full HP/MP, bag unchanged.
  Saves: `agent_play_ch3_s59_stop.json` (= s58_stop state, after the approved load); s59a (same spot, before the duel). Replay ch3_s59a.repal (up to t1739456, before the cutscene); the duel itself was lost from the replay (title screen before export).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s59_stop.json`
- 老邢's experiment (approved 2026-12-12): lost duel #6, answered **No** at "Retry from just before this battle?" -> TITLE SCREEN (已验证). The Lin Tiannan duel must be WON; losing is game over. Then the one approved load of s58_stop.
- Duel #6 data (notes s59): shield + DEFEND = 12-72 dmg/turn (cheapest stall); defend w/o shield 144; no shield/no defend ~290; shield w/o defend 96-144. Fight does not end after "Final move" or ~9 defended turns.
- NEXT: **do NOT fight the duel again without 老邢's OK** (6 losses). Options for him: (a) prepare first (level Li, gear, MP items; Li solo so Yueru's gear could be moved to Li before the hall), (b) a long defend+shield stall with attacks only when shielded, (c) leave the manor door alone and explore elsewhere (Black Spider Forest, pharmacy, red-door house) -- but the story may be gated on the duel. DOOR TRAP still applies: never step toward door 2198 (1248,1040) unless ready.
- Supplies: same as s58 (Li L27 562/562 397/397; Yueru L26 581/581 326/326; Hemostatic Herb x1, Roast Pork x9, Meng Po Soup x5, Soul-Reviving Incense x2, Soul-Ransom Lantern x2, Spirit-Restoring Pill x3, Heavenly Jade Dew x1, Guanyin Talisman x1, Vajra Talisman x29, throwables, cures; $11483). Restock: none known (Maoshan Taoist s128 talismans only).
- Standing instructions: as in s58 below (all still apply). Plus: after a Retry step off the door before moving; save before story doors; dlgrec in the same call as talk; no goto travel; max 3 losses per fight; render replay frames when unsure.

