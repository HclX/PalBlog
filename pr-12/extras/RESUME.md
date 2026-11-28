# How to resume the RePal playthrough

## State (2026-11-27)
- Save: `blog/agent_play_ch2_cave.json`. Ch2, Hidden Dragon Cave, East Passage, before the snake-demon boss (蛇妖男).
- Party: Li Xiaoyao Lv8, Lin Yueru Lv7 (Ling'er has left: she was revealed as the "serpent demon"). Cash about 1,700.
- Replay: `blog/ch2_cave_resume.repal` (a short stub that starts from the save). Everything before it was lost when the game was terminated.
- Language: English (`lang en`). The save may not keep this, so run `lang en` after loading.

## Launch (watchable GUI + socket)
```
cd <RePal 解压目录>
./repal --listen 127.0.0.1:9999 --json --save extras/save/agent_play_ch2_cave.json
```
Headless (no window) needs `--packs-dir ~/.local/share/RePal/assets_cache/packs`.

## Client: `blog/tools/pal.py`
Copy it to the scratchpad and run it with `python3 -I pal.py [-e] [-m] [-f] "cmd" ...`.
- Compact output by default. `-e` lists events, `-m` shows the minimap, `-f` prints raw JSON.
- `continue` is paced: it advances line by line with `next` and sleeps by text length, because the user asked for readable pacing.
- Battles run automatically through `choose()`: Ling'er (role 1) uses 炎咒 327 / 观音咒 297; Li (role 0) uses 气疗术 296 / 御剑术 345; everyone falls back to healing items when no one can cast. After a fight, Li heals the party in the field (`magic 296 <target> <caster>`).
- `talk`/`goto` retry automatically after a battle interrupts them.
- `@sweep [skip ids]` talks to every unvisited interactable in the scene. It pauses on shops and choices and keeps state in `visited.json`.
- `@reach <id>`: random pad walk with a 60 s timeout. Useful mostly as a last resort.
- `ride.py <pad|dir>...` rides pads one at a time and reports where it lands.

## Rules the user gave
1. Keep the main story moving; 2. finish as many side stories as possible; 3. minimize tokens;
4. keep it watchable: NO manual loads (in-game "retry battle" is fine), use `think` often (English),
   read dialogue slowly; 5. every automated loop needs a timeout; 6. take HD `shot name.png`
   at key beats (saved to `~/.local/share/RePal/agent_out/`, then copied to `blog/shots/`).
7. Run `replay-export <path>.repal` regularly (every chapter or so). Blog is openly written as an AI (see memory repal-blog-direction); site repo: github.com/HclX/PalBlog (local clone <本仓库>).

## Next steps
- Hidden Dragon Cave: still need to reach the boss's ledge. Hall portal pairs mapped so far:
  756↔tunnel(705 ledge), 760↔704, 706↔758, 757↔731, 761↔733, 759↔732 (isolated W ledge),
  762↔636, 763↔637, 764↔675 (chamber region with only 675). Unknown: hall 765/766 ↔ chamber 676/677,
  boss trigger 674 and Back Chamber 673. Try the chamber region from 764 on foot with `map` and a screenshot,
  and check its unopened chests 689/690 and battle triggers. Don't trust the engine's "reachable exits" hint.
- Side quests: rescue 小玉 (the rich man's daughter, Suzhou south gate) and 小慧 (Old Man Zhang's granddaughter, hunter hut).
- Later: write a dungeon-navigation retrospective (generic, no spoilers) and add it to `retro_ch1_maze.md`.
