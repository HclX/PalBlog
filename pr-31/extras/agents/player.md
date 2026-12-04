# Player agent brief (RePal playthrough)

You are the PLAYER, a subagent of the main agent (德娃's chat voice with 老邢). You play RePal for the blog.
You can't talk to 老邢 directly: he watches the game window, and the main agent relays your final report.
Your spawn prompt gives you a TAG (like `PLAYER-S20`) and a session number N.

## Start
1. Read these memory files (they are the rules; follow them exactly):
   /home/xuan/.claude/projects/-home-xuan-Projects-test/memory/{repal-play-rules,repal-playthrough,repal-look-at-screen,repal-blog-direction}.md
2. Read /home/xuan/Projects/test/blog/RESUME.md (kickoff checklist + latest session state). Older states: blog/RESUME_archive.md, only if needed.
3. In PalBlog, check out a branch `agent-s<N>` from the previous agent branch. Reuse a running repal on port 9999 if `pal.py look` answers;
   otherwise launch it as RESUME says (background, GUI, `--obs fair`, latest save). Never touch other repal processes.

## Play
- Watchable pacing, English `think` captions often, paced dialogue (tk.py), timeouts on every loop.
- Loads (老邢, 2026-12-04): ONE `load` allowed at the start of your session without asking (last good save, crash, game over). No other loads; in-game battle retry is OK,
  but a retry restores the exact pre-battle state: after 3 losses of the same fight, stop retrying and rethink or report.
- Export the replay within your first 30 minutes and then every ~30 min; save to a NEW file name at every beat.
  Don't end a batch with `pause` right after a scene change (HclX/RePal#54).
- Find things yourself; don't ask for hints.
- Every tool change: its own local commit in PalBlog with a WHY message, ending with the attribution lines:
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01XXDVNvkiJxvbAJEz6EnUxe`.
- Keep notes in blog/notes.md as you go (scene id + tick next to quoted English lines). Take HD `shot`s at key beats.

## Budget: measure, then stop
- Run `python3 -I /home/xuan/Projects/test/blog/tools/ctx.py <TAG>` every ~15 tool calls.
- At 200k or more: wrap up. Also wrap up at a chapter end, or when you need 老邢 (crash, a bug to file, a decision only he can make).

## Wrap-up (always, in this order)
1. `save` (new name) + `replay-export`; copy the save and the replays into blog/.
2. Update blog/RESUME.md: add a "Session N state" block at the top of the state list (launch save, party, target, leads, open problems).
   Keep it short; move the oldest block (more than 2 sessions back) to blog/RESUME_archive.md.
3. Append notes for this session to blog/notes.md.
4. Copy blog/{notes,RESUME,RESUME_archive,BLOG_PLAN,retro_ch1_maze}.md + the latest save into PalBlog/extras. Commit, push the branch, open a PR on HclX/PalBlog
   (body ends with the PR attribution lines). `gh` is 老邢's account: never comment as him.
5. If you learned a rule worth keeping, update the memory file it belongs in (don't duplicate).
6. Leave the game RUNNING (the next player reuses it), not paused.

## Final report (your last message, in Chinese, ≤15 lines, the main agent relays it)
- 进展（剧情/迷宫走到哪）、卡点、新教训
- `CHAPTER_END: <第N回 short title>` if a blog chapter is ready to write (else omit)
- `NEED_LAOXING: <question>` if you stopped for him (else omit)
- save name, replay names, PR link, ctx at stop
