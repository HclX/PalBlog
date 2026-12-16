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

## Session 69 state (2026-12-16, headless, fast, RePal v0.6.13) -- STORY MOVES (walkthrough step 老邢 allowed): IMMORTAL FOUND, RITUAL DONE, YUERU RAN OFF; FOLLOW HER TO THE GARDEN
- Game RUNNING on 9999 (HEADLESS, AI profile), explore, **s116 Back Cloister (1024,1360) STANDING ON THE POND WATER** (map bug: the pond is walkable), not paused. Party = **Li ALONE** (Yueru ran off to find the demon). Li L27 full. $31873.
  Saves: `agent_play_ch3_s69_stop.json`; s69b (s115 right after the ritual, before following Yueru). Replays ch3_s69a.repal (to the ritual), ch3_s69.repal (whole buffer, 115227 ticks).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s69_stop.json`
- Done (已验证): s100 canal man 1913 (320,448) below the wall SW of the manor gate -> pull out -> Drunken Sword Immortal (wants Candle, Talisman Paper, Sandalwood Incense, wine). Wine: s127 keeper 2300 (100 Wen). s119 (hall 2F): chest 2264 (944,616) = 3000 Wen; altar room chest 2262 (496,776), search from (512,784) = Sandalwood Incense + Candle. Talk DSI (now 1914 near the gate) -> ritual on the s115 bridge -> he falls asleep -> Yueru runs off.
- NEXT (walkthrough 老邢 allowed, ONE lookup, original-game steps; RePal may differ): follow Yueru to the back garden (s108 Peony Garden via s116 exit 2224 (608,1424)): Caiyi in butterfly form -> story fight (~6 rounds, she flees). **replay-export BEFORE that fight.** Then chase her from the back-yard clearing into the Black Spider Forest (web should not need clearing). After the forest entry: play BLIND again (no more walkthrough). Notes/blog must say this part came from the walkthrough 老邢 allowed.
- s116 route problem: from s115 arrival (1728,1776) goalwalk with BOX 600,1440,1850,1950 climbed the wall top (1456,1544); dfs TRYALL found the zigzag bridge (736,1536)/(800,1488) where exit 2224 shows at "nw22" but nw is blocked; dfs then walked onto the water. Try: from the bridge go ne/se along its legs and look at a shot at each bend; the s64 note says the zigzag reaches y>1800. Or (since the pond is walkable) single steps over the water toward (672,1456) (report it as a bug).
- Supplies: Li L27 574/574 407/407 (100%); Yueru L26 full when she left. Items unchanged (+Rice Wine used? check bag; Heavenly Jade Dew x1, Spirit-Restoring Pill x3, Roast Pork x9, Meng Po x5, Vajra x23). $31873. Restock: apothecary s100 1915.
- Standing instructions (main agent, s42-s69, carry on): 老邢 delegated game decisions ("游戏你做主"). Main story first. Max 3 losses per fight (boss-analysis rules); replay-export before every boss/story fight and before any load (headless writes NO auto replays). Open boss fights with Vajra + Celestial Battle Qi 311. Record story dialogue with ticks (dlgrec.py same call as talk). Shops: `ui back`. Yes/No = `yes`/`no`. `save`/`replay-export` need RELATIVE names over TCP (absolute = path_forbidden; files land in repal_profile/RePal/agent_out). No goto travel (<=3 steps). Near exits single steps. AI profile; headless + fast unless told 老邢 is watching; never mute.sh/pactl. PalBlog branch agent-s<N>; scrub.py; PR; never touch _posts; never comment on GitHub. Mark claims 已验证/猜测. Wrap up at ~120k context. If a walkthrough step can't be matched: stop, NEED_LAOXING.

## Session 68 state (2026-12-16, headless, fast, RePal v0.6.13) -- s114 SLEEPERS + GATE GUARDS CHECKED, NOTHING MOVES; NEED_LAOXING
- Game RUNNING on 9999 (HEADLESS, AI profile), explore, **s116 Back Cloister (1840,1656)** (east side, between exit 2225 and the bridge), not paused. Party = Yueru + Li, full HP/MP. $28973.
  Saves: `agent_play_ch3_s68_stop.json`. Replay ch3_s68.repal (whole game buffer, 80946 ticks).
  Launch if gone: `cd ~/Projects/test/repal-linux-x86_64 && XDG_DATA_HOME=~/Projects/test/repal_profile ./repal --text --listen 127.0.0.1:9999 --json --obs fair --save ~/Projects/test/blog/agent_play_ch3_s68_stop.json`
- Checked (已验证 by talking): s100 gate guards 1888 "That Maoshan Taoist who came in earlier just ran out in a panic." (t64434), 1887 "You can smell the peonies from the courtyard all the way out at the front gate... first time I've ever seen that." (t64451). s114 soldiers 2200-2203 stand OUTSIDE the walkable yard beyond exit 2199 (every approach/talk walks into the exit -> s100; from (1552,1288) `talk 2202` = nothing): scenery. s114 "unconscious girl in red-white dress" 2208 (1312,1040)/2209 (1232,1080) by the hall door 2198: "This person is fast asleep..."; search nothing. s118 front strip: new sleeper 2246 "unconscious girl in purple-white dress" (944,712), not talked.
- Leads not yet tried (猜测): (1) s122 exits **2276 (832,512) / 2277 (1392,552)** are UNEXPLORED in graph.json (s65 said "kitchen, empty" but never took them): Caiyi brews medicine, maybe she is in the kitchen now. (2) s111 Ferry & Water Immortal Temple (Lady Liu prayed there in s56; she vanished from s108). (3) web s117 may need night/a scripted beat we missed.
- Route note: s116 from 2210 arrival (1728,1776): `sw` x2 then goalwalk BOX=590,1400.. led onto the dark wall-top at (1696,1408) (shot s68_tmp). Manual `se`/`sw` steps got back down to (1840,1656). Use the s65 box (600,1440,1850,1950) and do not let y go below 1440.
- Supplies: Li L27 574/574 407/407 (100%); Yueru L26 581/581 326/326 (100%). Items unchanged. $28973. Restock: apothecary s100 1915.
- Standing instructions (main agent, s42-s68, carry on): 老邢 delegated game decisions ("游戏你做主"). Main story first. Max 3 losses per fight; replay-export before every boss/story fight and before any load (headless writes NO auto replays). Open boss fights with Vajra + Celestial Battle Qi 311. Record story dialogue with ticks (dlgrec.py same call as talk). Shops: `ui back`. No goto travel (<=3 steps). Near exits single steps. AI profile; headless + fast unless told 老邢 is watching; never mute.sh/pactl. PalBlog branch agent-s<N>; scrub.py; PR; never touch _posts; never comment on GitHub. Mark claims 已验证/猜测. Wrap up at ~100k context. Think about the story, don't re-sweep places S66/S67 covered.

