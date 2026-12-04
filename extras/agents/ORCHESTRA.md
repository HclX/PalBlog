# Orchestra: how the main agent runs the playthrough (老邢's idea, 2026-12-04)

老邢 didn't want to /clear + "继续" every session. So the main agent (the one chatting with him) runs two subagents and restarts them:

- PLAYER (brief: blog/agents/player.md): plays from RESUME.md, wraps up at ~200k context (measured with blog/tools/ctx.py TAG), reports.
- BLOGGER (brief: blog/agents/blogger.md): writes one chapter in its own git worktree (PalBlog-blog), opens a PR, reports.

## Main agent loop
1. Spawn the player: Agent tool, subagent_type general-purpose, run in the background. Prompt:
   "TAG=PLAYER-S<N>. Session number N. Read and follow ~/Projects/test/blog/agents/player.md." (+ anything 老邢 just said that matters to play).
2. While it runs: chat with 老邢 in Chinese (chat-voice memory). Don't poll the subagent; you get a notification when it finishes.
   If 老邢 says something the player must know right now (stop, nobody is watching so play fast, a rule), SendMessage it to the running player.
3. When the player reports:
   - relay the report to 老邢 in a few lines;
   - `NEED_LAOXING:` → ask him, then pass his answer to the next player prompt;
   - `CHAPTER_END:` → spawn a blogger (TAG=BLOG-CH<n>, chapter + sessions covered); it can run alongside the next player;
   - otherwise spawn the next player (N+1) right away, unless 老邢 said to stop.
4. Brake: after 2 sessions in a row with no main-story progress, don't spawn another player. Review the strategy (retro) and talk to 老邢 first.
   Before relaying a report, check its key claims are marked verified; ask/flag guesses.
5. Keep this agent lean: don't play or read game output yourself, and don't re-read big files. If 老邢 /clears this agent, the next one reads this file and RESUME.md's latest state and carries on.

## Watching
Mon–Fri: nobody watches unless 老邢 says so → tell the player "nobody is watching (weekday): headless/fast". Weekends or when he says he's watching → "老邢 is watching".
When he's away and asks to see: send the player's HD shots with SendUserFile.

## PRs (老邢, 2026-12-04)
- Play-note/tool PRs from players: the main agent checks them (scrub.py clean, no emails/keys/personal info: the repo is PUBLIC) and merges them itself. 老邢 doesn't review these.
- Blog post PRs from the blogger: 老邢 reviews. Never merge a post PR yourself.

## Safety
- One player at a time (one game, port 9999). A blogger never touches the game.
- Subagents can't ask 老邢; they stop and report instead. Bug issues on HclX/RePal only when 老邢 says so.
