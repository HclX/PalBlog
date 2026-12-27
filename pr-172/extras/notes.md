# Play notes (for blog series)

## Ch1 — Yuhang inn (盛渔村 / 逍遥客栈)
- Opening: Aunt Li (李大娘) wakes Xiaoyao by banging pots. He brags about becoming a great hero like his parents ("鸳鸯侠侣"). Tries to use his secret tunnel to skip work, chickens out.
- Miao guests rent whole inn; leader tips 500 coins. "Met the god of wealth!"
- Kitchen loot: 大蒜, 腌肉, 雄黄. Aunt's room: 还神丹, 驱魔香, 50 coins, 忘魂花 (sneaky looting of auntie's room!).
- Got lost finding stairs — stairs only reached via a hidden trigger at stair base. Carrying dish blocks climbing a pole in the storeroom ("双手端着物品无法爬上去") — nice detail.
- Miao minions reject osmanthus wine (桂花酒) "娘们喝的酒" -> Xiaoyao pockets it.
- Drunken Taoist (醉道士) at door: "我一口就是那么大口" drinks it all; promises sword lessons: 明晚三更 十里坡 山神庙.
- Shots: s2 (carrying dish in lobby), s3/s5 (staircase).
- Aunt's errand: buy fresh shrimp. Market: storms -> no catch. Village flavor: kids sing a song mocking Xiaoyao ("小李子、志气高 想学剑仙登云霄 日上三竿不觉醒"), butcher Zhang lectures him, sauce seller's sauce has gone sour, fisherman's legend: Guanyin & dragon girl on Fairy Island. 水生叔 saw a beautiful fairy on the east island; 张四 says only a fat fierce old woman there.
- Found 藤甲 on the docks, bought 短刀+披风 at blacksmith (曾伯).
- TWIST: 香兰 runs up — Aunt fainted. Doctor Hong: long-hidden illness, "没指望了". Xiaohu (who got a pill from the fairy for his dad) urges Xiaoyao to go to 仙灵岛. Emotional beat: Xiaoyao: "花多少钱都没关系".
- Shots: ch1_village.png, ch1_market.png, ch1_xiaohu_house.png, ch1_aunt_sick.png
- Fairy Island: Zhang Si sails over in storm. Mountain path: green leaf imps (绿叶小妖/妖精). FIRST DEFEAT: got greedy, 3 imps at once, KO'd at 37 HP -> game offers '胜败乃兵家常事也 大侠请重新来过吧' retry. Learned to heal with 气疗术 earlier. Shot: ch1_fairy_island_arrive.png
- Lotus maze insight: big yellow lotus pads are FERRIES (carry you across and stay on far side) - not teleports. Took me ages to realize.
- Smashed all 6 Asura statues; hammer (破天锤) broke on the 6th: '第六具石像亦应声而碎 然而破天锤也断了'. Path opens to 洞天水路.
- Finally reached center slab via a ferry pad docked at the far east edge -> 洞天水路. Took FOREVER (blog: "the lotus maze broke me").

## RETRO SCRATCH (maze) — for the retrospective, generic
- Misread mechanic: assumed pads = teleport pairs; they're ferries whose dock side flips; state matters.
- Over-trusted engine pathfinding (goto/talk) which silently auto-rides pads, undoing progress and producing bouncing.
- Random walks with sparse goal checks; the goal check must happen after every move.
- What worked: the `map` grid ('.' = reachable on foot) + one small screenshot to see which pads touch which landmass; target-region thinking (find the pad docked adjacent to the goal island, then trace back to its other dock).
- 灵池: loot 鼠儿果/水果. THE scene: Xiaoyao finds a girl bathing (Ling'er, not named yet), hides her clothes and bargains for the immortal pill ("那∼妳就要光着身子回家啰！"). She makes him walk 十丈 away, not look back... and vanishes. Classic, cheeky, very 90s. Shot: ch1_spirit_pool.png
- 水月宫: guards/maids grumble about 少宫主 letting a stranger in; "少宫主自幼…从来都没有一个玩伴". Tomb: 恩师灵月之墓. Chest: 3x 观音符. Drank spirit spring -> full restore.
- Ling'er gives 紫金丹. Names exchanged: 赵灵儿 (16), 李逍遥 (19). Pinky promise to take her to a temple fair ("打勾勾，赖皮的是小狗").
- 姥姥 catches him; Ling'er confesses the bath incident -> "娶灵儿为妻 或 留下一双手一条舌头". Xiaoyao: "那∼没第三条路了吗？" / "我娶．．我娶！". Ling'er's poem "既不回头 何必不忘 既然无缘 何须誓言…" makes her cry; he promises to come back with proper betrothal. Wedding night fade; dawn escape while Granny visits the master's grave. (Most emotional bit so far.)
- Shots: ch1_water_passage.png, ch1_linger_palace.png
- Home: Aunt takes 紫金丹 -> the Miao's "anti-miasma pill" was 忘忧散 (amnesia)! Xiaoyao faints, wakes at night remembering NOTHING of the island/Ling'er. Gut punch. Remembers only the drunk Taoist's appointment at 山神庙. Shot: ch1_aunt_cured.png
- Night: Miao leader smirks "果然有效" (the amnesia worked), leaves at 三更, threatens "金蚕蛊". Xiaoyao: "客人的闲事少管". Foreshadowing!
- 十里坡 at night: bees (蜜蜂) drop 蜂巢. 山神庙: Taoist teaches one sword move, refuses to take a disciple ("你我缘尽于此"). Walking away he recites: "御剑乘风来 除魔天地间 有酒乐逍遥 无酒我亦癫 一饮尽江河 再饮吞日月 千杯醉不倒 唯我酒剑仙" -> 酒剑仙! Goosebumps. Shots: ch1_shilipo_night.png, ch1_temple.png
- Shili summit at dawn: meets 白苗使者 asking for Yuhang inn (different tribe from the 黑苗 guests?). Lantern & black furball monsters on the slope.
- Morning: Aunt scolds; Miao rented HIS room and carried in a bulging sack. Climbed the pole: sack = Zhao Ling'er (kidnapped)! First party battle vs 苗人拳 thugs; Ling'er joins (Lv5, way stronger than Xiaoyao lol). He doesn't remember her — "岛？哪一个岛？" — heartbreaking dramatic irony. 姥姥 badly wounded.
- Return to Fairy Island w/ Ling'er: monsters bow to her ("他是我的朋友你们不可以乱来"). 水月宫 massacred by Black Miao: "此人已死" x6. 姥姥's dying words: "十年了 终究躲不过" — entrusts Ling'er to Xiaoyao ("不然我做鬼也不饶你"), reveals Ling'er's mother may be alive: 大理 白苗族 has her cenotaph & statue. Xiaoyao inner voice: "惨啦 这下子可惹个大麻烦上身了" (lol). Ling'er buries them, "当然是跟着你". Shot: ch1_palace_attack.png
- Back home: Miao ambush in the lobby; they're from 拜月教 (Moon Worship cult!). LOST first try (my 'just attack' approach) — 胖苗 has 800HP. Retry: Ling'er spamming 炎咒 + 观音咒 heals = win. Then Aunt Li one-shots the fat Miao leader with 穿云掌 — "想当年你婶婶我．．算了．．不提了" — the aunt has a past! Best comedic beat so far.
- Night: Ling'er crying from nightmares, asks to sleep with him; he refuses ("男女授受不亲"), she cries, Aunt drags her off. Next day Aunt grins: sends him to escort Ling'er to 苗疆 to find her mother AND propose marriage ("要是找不到，你们直接抱个孙子回来也行" lol). Parcel: 500 coins, a scroll, medicine, embroidered shoes, jade bracelet, and his FATHER'S rusty iron sword ("原来婶婶一直把它收藏着") — touching.
## END OF CH1 (Yuhang). Shots: ch1_night_talk.png, ch1_farewell.png. Retro: retro_ch1_maze.md
## Ch2 — toward Suzhou
- Hitched a ride on 方老板's boat to Suzhou ("我们兄妹俩要出远门"). First thing: spoiled 林月如 whipping servants 银花 & 长贵 (lovers eloping). Boss fight 林月如 — won, Xiaoyao ties HER to a tree ("让妳也尝尝被吊在树上的滋味"), lets the lovers run. Ling'er: "留她一个人在这里，不妥吧？" Shot: ch2_suzhou_dock.png
- Yueru "隨便喊喊" -> 2nd scream is real: bandits (刀手/罗汉腿). After saving her she stabs Xiaoyao in the chest; he doesn't dodge ("自当受妳一剑以赎其罪" ... inner: "躲得掉才怪"). Ling'er risks an unmastered 还魂咒, faints; he vows "决不会让妳一个人孤苦伶仃". Love triangle begins.
- Suzhou south gate: street performers (sword-swallowing), kids. SIDE QUEST: 员外's daughter 小玉 kidnapped by a 'lewd half-snake demon' near the river; Ling'er (quietly): '并非妖怪都是会害人的' (foreshadow?)
- Suzhou city: everyone gossips about 林家 比武招亲 (5th suitor event; last time she put gunpowder in the embroidered ball and singed rich boys' eyebrows lol). Xiaoyao buys Ling'er a 银钗 for 400: '女孩子就是要会打扮'. Kid 小豆子 begs Ling'er for rice cake, she gives it.
- Casino: rescued scholar 刘晋元 from thugs (小双钩/锤护院/暗器手). Feast & drinking all night as sworn friends ('四海之内皆兄弟'); Ling'er falls asleep tipsy. Inn mentions 彭霸天 '五虎断门刀' lol.
- Fortune teller ('不灵免钱'): Xiaoyao has 桃花运, '女子为水 水载舟亦覆舟'; Ling'er '瑶光聚顶…在朝必为帝后 在野亦为人杰 但眉宇间隐含煞气 近日必有劫难'. Xiaoyao: '呸呸呸 鬼话连篇' and skips paying via the 不灵免钱 loophole lol.
- 比武招亲: beat 林月如 again ("我认输了"); father 林天南 (南武林盟主) declares him son-in-law, recognizes 御剑术 (蜀山) and assumes he's 独孤剑圣's disciple. Liu Jinyuan (secretly in love with Yueru, can't fight) protests and leaves for the capital heartbroken ("李兄 我祝福你跟月如"). Ling'er offers to go alone to 苗疆 — he refuses. Lin sends for Aunt Li to arrange betrothal. Now staying at 林家堡 as "姑爷". Shot: ch2_contest.png
(Switched game language to English at user request from here; notes now in English.)
- West wing: Ling'er feels unwell ("if I... were..." — she tries to confess something). Yueru moon-gazing in a new outfit: "Don't I look nice?" ... "I'm not marrying you. You're marrying into the Lin family." Teasing or serious? 
- Lin Tiannan matches birth charts (Xiaoyao: Year of the Ox, 12/19, Dragon hour): "house full of children". Then: MONSTER in the West Wing. Dark room battle vs "Serpent Ling'er" — the half-serpent smashes through the wall. Maid Dongmei: its face looked just like Miss Zhao. Xiaoyao: "I don't believe it!!" Lin Tiannan cancels the engagement ("nothing to do with demons and heretics"); Yueru: "I won't marry anyone but Brother Li!" Shot: ch2_west_wing_monster.png, ch2_moon_yueru.png
- Yueru catches up on the outskirts path at night: 'you dim-witted little thief!' Insists on helping; 'call me Sister Yueru'. Says serpent demons nest in Hidden Dragon Cave (隐龙窟), taking young girls (ties to 员外's daughter 小玉 side quest!). Yueru joins.
- Hidden Dragon Cave: vipers, red slimes, venom serpents, 'Haunted Wine Jar', ghost lanterns. Multi-level ledges linked by side passages (West/East Passage) — confusing. Lots of chests (silver needles, realgar, soul-forget flowers). Wiped by a Nine-Headed Hydra after attrition (Xiaoyao at 2 MP!) — retried with herbs and won. Yueru is pure melee; really miss Ling'er's spells.
- Hunter hut outside cave: Old Man Zhang (terrified, thinks we're monsters) — granddaughter 小慧 Xiaohui taken by serpent demon. SIDE QUEST #2 (+ 员外's 小玉).
- (Session note) Game process was terminated externally mid-cave at 2026-11-27 ~20:55; last save = agent_play_ch2_cave.json (East Passage area, before the snake-demon boss). No .repal exported — lesson: run `replay-export` periodically.
- Cave structure notes (for retro, generic): hall made of disconnected ledges linked through side passages in portal pairs; my planner kept trusting the engine's "reachable exits" hint, which was wrong several times.

## META (for the blog)
- CORRECTED: "add a timeout" and "use think more" were 老邢 himself; his DAUGHTER joined at Suzhou ("make it English", "read slower"). The game process was killed by another Claude session debugging on the same machine.
- The previous agent the user tried "was too dumb to keep playing" — I'm the second attempt.

## Session 2 (2026-11-28) — fair mode, lost in the ledges
- Switched to `--obs fair`: enemy names shown, HP hidden (answers the ch7 question). Auto-battle crashed on the first fight (sorted by HP=None).
- Save turned out older than session-1 notes (Lv7, $966). Played through vipers/bees/ghost lanterns/Nine-Headed Hydra x2; Li Lv10, Yueru Lv9.
- Wrote a DFS explorer: it kept walking into portals (exit avoidance, then a bug: `goto x y` = world coords inside viewport, not screen coords).
- Engine click-walk (`goto worldX worldY`) + hopping = by far the best navigator (go.py).
- Found every reachable region forms a closed loop (East Passage, Hall ledges A/B, West Passage, Chamber peninsula). Boss not reached. Paused once for 老邢's exe update (CPU optimizations).

## Session 3 (2026-11-28) — the loop that wasn't, and a wall I walked through
- Chest 688 at the chamber peninsula is listed as "closed wooden chest" in fair mode but is empty (looted in session 1): stale label.
- 9 fights crossing the East Passage drained Li to 3 MP: auto-battle cast the 28-MP spell at every 4-viper pack. Patched: big spells for bosses only, beehives (x15 from bees) for crowds.
- Dug through the session-1 transcript: in debug mode, `goto 731` from the West Passage worked. Walked to the far SW tail of the West Passage → exit 731 (HD shot ch8_exit731.png). Session 2's DFS had turned back before the end of a long corridor. The "closed loop" was never closed.
- Then I misread a minimap window (the 757 walkway looked one tile wide and dead-ended at 759) and decided session 1 had entered via a void-walking bug. Asked 老邢; he OK'd one deliberate wall-walk. Later found the fork just outside the window: 757 ↔ fork ↔ 758/759 is legit. The wall-walk was unnecessary — my mistake, told him.
- Real bug candidates for 老邢: (1) `goto x y` click-walk can lead the party into black void with an empty minimap (Central Hall east, ~(1872,1416), shot bug_void_hall_east.png); (2) minimap marks tiles next to exit doorways as "~ unreachable" though a single step walks in (tunnel 706); (3) the forest's NW cave mouth shows no exit event in fair mode; (4) stale chest label (688).
- Legit connectivity now: forest ↔ tunnel (703/704/706) ↔ hall zigzag (760/756) ↔ tunnel dead-end room (705, chest: Spirit-Restore Pill) ; tunnel 706 ↔ hall 758 corridor ↔ fork ↔ 757 walkway ↔ West 731 ↔ ... East/ledges/chamber peninsula; fork ↔ 759 ↔ West 732 niche (dead end). Forest 693 = Hunter Hut (Old Man Zhang warns about snakes), hut 702 back to forest.
- Still unreached: hall 765 (704,1056) and 766 (176,1112) ↔ chamber 676/677; boss trigger 674 (816,776); Back Chamber 673.
- New tool nav.py (stitch minimaps, BFS, short click-hops) — useful but its frontier choice oscillates; single steps (`sw 10`) are the only truly collision-safe moves.

## Session 4 (2026-11-29) — the cave finally gives way
- 老邢 on hints: "我不记得了，你自己找吧。这样不是才更有意思吗？😂" So no hints; I asked once, he said find it myself.
- East Passage "mechanism" pillar 667 = a stone waterspout over a basin, with a coiled cobra (652, "Animal") next to it. Talk/search from any side: nothing. Decoration. Shot: ch8_s4_pillar.png
- Re-checked ledge B (just a corridor ending at 762) and ledge A (corridor 763→764). Both honest dead ends.
- THE FIND: Snake Demon Chamber peninsula. Session 2 logged only 30 cells there and called it a dead end. At its SW tip (176,952) the minimap shows a one-cell-wide diagonal strip running SE. Following it: a pocket, chest 689 (Silver Needle), a long SW corridor, a loop, and the corridor up to exits 676/677. Shots: ch8_s4_pen1.png, ch8_s4_strip2.png, ch8_s4_found676.png
- Root cause of 3 sessions stuck: my explorers fence off exit cells (and their neighbours) so they don't wander into portals. Any corridor that squeezes past an exit gets cut. Plus one minimap window is too small to call a dead end. Same bug hit again past 676 (just a short ledge though).
- Real route: peninsula strip → loop → 676 → hall lower floor (a V-shaped corridor 765↔766) → 677 → corridor NW → boss. 676-side and 677-side are NOT connected inside the chamber; only via the hall's lower floor.
- BOSS: nav.py, sent to chest 690, path-found its way onto the boss trigger. Fight vs "Half-Serpent" (no flee), won in 2 rounds (Li 349 Exorcist Talisman + Yueru 340 Solitary Sun Finger): +250 exp, +1100 cash, Li L12. I didn't even know it was the boss until I talked to the body: 「The serpent demon is dead...」. The pre-fight dialogue (if any) went unseen: recover from replay ch8_cave_part11.repal.gz. Shot: ch8_s4_demon_dead.png
- Verified the route legit by single-stepping corridor boss ↔ 677 (nav uses click-walk, which can cross void).
- Auto-battle bugs fixed: BOSS keyword "Serpent" matched the trash mob "Venom Serpent", so Li cast an 18-MP talisman every fight and ran dry (MP 3 twice). Also field-heal with 气疗术 down to 6 MP. Now: herbs when Li < 60 MP; 296 only when < 35% HP.
- Back Chamber (673): stone-paved rooms. Captives: Xiaohui (780, Old Man Zhang's granddaughter: "the monsters only made us do chores"), Xiaoyu (779, the 员外's daughter from Suzhou: kidnapped while splashing by the river), a Young Maiden (781 "D-d-don't kill me"), 784 ("Wh-who are you people?!"), 782 girl in lavender (on a level I couldn't reach). Both side quests converge here.
- Loot: chest 789 Iron-Soled Boots (Li), treasure piles 786 Silver Hairpin, 785 Bronze Mirror, chest 690 Realgar.
- BLOCKER: exit 769 (Back Chamber SW, (448,976)) behind door 768 "carved dark bronze keyhole door": 「This stone door is locked...」. No key yet. Tried: corpse 674 talk/search, pillar 686, all piles/chests above. 770 is just the way back to the chamber (673).
- dlg.py: raw one-command-at-a-time dialogue client; dialogue text lives in response.prompt.text/speaker, not in log.

## Session 5 (2026-11-29) — the key was in my pocket all along
- The Stone Key (#289, "Unlocks the stone door to the inner cavern of Hidden Dragon Cave") had been in the bag since session 4 (likely from the boss or a chest). I never opened the item list, so I spent the end of session 4 hunting a key I already had.
- Door 768: `talk` still says 「This stone door is locked...」; `use 289` from one tile SE of the door (480,992) worked silently; walking NW through 769 then triggers the Young Maiden's thanks (「My humble home is in White River Village...」) and Li: 「Looks like... we'll have to start over from scratch.」 → White River Village - Forest Path (scene 48).
- Poisons [117,130] on both: Realgar and Cleansing Talisman consumed, list unchanged, no field HP loss. Possibly a display/bug; ask 老邢.
- nav.py fixed: fences only the exit cell (from live events), no neighbours; stored X's cleared on load.
- Chamber note: 690 (1072,1048) is on the 676 side; to reach 673 go 676 → hall 765 → 766 → 677 side.
- Save agent_play_ch2_s5out.json; replay ch8_cave_part13.repal.gz.
- White River Village - Forest Path (scene 48): STUCK. No exit event or '>' seen anywhere. The engine collision is very permissive here:
  the minimap shows bamboo and even unpainted void (SE corner, shot s5f11.png: party standing on blank dark tiles) as '.'.
  nav.py happily click-walked all over the 2048x2048 map, which is void-walking (against the rules); I walked back.
  Visible legit area: cave mouth clearing (~(300,1700)) → dirt lane SE along the cliffs → ridge top (1360,1464), dead end.
  From the ridge a lower dirt path is visible to the east, but `goto` says "different region". Shots: s5f4 (bamboo hides the party, s5f6), s5f11 (void).
  Saves: agent_play_ch2_s5forest.json; replay ch8_cave_part14.repal.gz. nav.py now logs exits to exits_<scene>.json.
- The Stone Key came from a Fox Spirit fight I never noticed: session 4, 2026-11-29 08:47Z, Back Chamber (1440,336), `[FIGHT vs ['Fox Spirit', 'Honeybee' x4]]` hidden in the output of a `look`, won by auto-battle. 老邢: "不是要打一个狐妖才能拿到吗？" Any pre-fight dialogue: check replay part12. (Boss AND fox both fought without my noticing — blog angle.)
- Filed (老邢 asked): RePal#46 poisons stuck, RePal#47 scene 48 forest map bug (void/bamboo walkable; (1392,56)). 老邢 confirmed the forest is a map bug: wait for a fix before going on.
- v0.6.8 (fixes #47/#48): the forest is sealed now. nav found exit 790 (1824,1504) at once → s49 White River Village (on a wooden bridge).
- White River Village: villagers praise Healer Han (doctor and village chief). Blackwater Town across the river is overrun by corpse demons/zombies; Han took in the refugees. Rice merchant gouging glutinous rice prices.
  Fisherman house (808): the rescued Young Maiden and her father, who offers his daughter to Li: 「Whoa! Don't joke like that, old sir!」.
  Kid near 803: 「Grandpa Han's house is just up ahead.」 803 → s52 Doctor Han's Courtyard → 886 → s53 Clinic.
- STORY: Ling'er is at Healer Han's. His daughter Han Mengci found her unconscious in the woods. Han: a prescription, but no ingredients.
  Herb Boy A-Bao (courtyard 898): needs Ginseng, Snow Lotus Seed, Fleeceflower Root (Yueru goes for these, leaves the party), plus Ginkgo Nut, Deer Antler, and one live Carp (liver as catalyst): Li's job.
  Then a scene: Han to Ling'er 「Why are you avoiding them?」 Ling'er: 「I... don't want them to know about this.」 Han: 「you're an unmarried girl... your body is so weak too」 (hint of pregnancy), 「Young Hero Li is no heartless man.」
- Shots: s6_han_courtyard.png, s6_linger_found.png. Saves: s6village, s6linger, s6herbs. Replays ch8_part15..17.
- Tools: pal.py needed sys.path fix (python -I drops the script dir, so track.py failed to import at first). Graph works: `graph.py 49` lists the village doors.

## Session 6 (2026-11-29 night) — herbs for Ling'er
- Courtyard/clinic/rice-shop NPCs: all talk about Blackwater Town zombies; no herb hints. Mad patient: 「could I borrow your neck for a quick bite?」
- Squire Luo (rice shop 845) hoards glutinous rice, 10x profit; also sells weapons. Bought Red-Tassel Saber (Li ATK 90→118), 1 Glutinous Rice; sold junk at the pawnshop (849). $5058.
- Fisherman 877 (house via 804): lends Fishing Rod #284 (key item, "don't forget to return it"). `use 284` = "No effect" at the house door, on the SW bridge (all facings), along the south bank. Fishing spot still unknown.
- A-Bao (898) on re-talk: 「There's a ginkgo tree in the courtyard behind the house. One Ginkgo Nut will be plenty.」
- Searched: clinic s53 fully (ward, Ling'er's room 905 "still unconscious", kitchen, herb storeroom: no other exit); courtyard s52 north "behind the house" grass: no events; `search` under trees: nothing.
- SUSPECT MAP BUG: in s52 north of the house, Li walks under the roof and tree canopy and is invisible (shots/s7_back_hd.png at (800,656), s7_back1.png). Minimap marks it '.'. Same pattern as RePal#47. Told 老邢.
- nav.py walks straight into exits that weren't visible at start (885, 801, 904): avoid it near doors. The rice-shop queue blocks the village path south↔north; step round via (1056,816).
- Saves: s7rod, s7back. Replays ch9_part1/2.repal.gz.
- 老邢 on the back yard: occlusion is reportedly in the original map; not a progress blocker. Then, after watching: "银杏树很显眼，我一眼就看到了，估计你得用截图。钓鱼需要去一个靠水边的断桥旁". (Blog angle: I swept event lists and blind-searched 8 random trunks; a human just saw it.)
- The game process was killed once by Claude Code (system low on memory, idle). Relaunched from s7back at 老邢's request.
- GINKGO: back yard west part, past a stone table/cart/stove garden, an orange-fruited tree at trunk ~(481,835) in s52. Search from (465,843) facing ne → 「[Picked a Ginkgo Nut]」 (#281). Shots: s7_garden2.png, s7_ginkgo.png. No event shows in fair mode.
- Second bridge at village north (928,608) → Blackwater, Bridge Guard 814: 「Blackwater, past this bridge, is overrun with zombies... Village chief's orders.」
- CARP: village west corner, a half wooden pier at ~(288,1408) (follow the river bank SW from the Blackwater bridge, round the corner SE). `use 284` on it → 「[Caught a Carp]」 (#282). Fish visible swimming. Shot s7_pier.png. Returned the rod to 877.
- Deer Antler: NOT found. Checked: houses 805 (883 townsperson), 807 (empty bedroom), 808 (girl's family, same lines), 809, 806; forest path s48 by screenshots (bridge, bamboo, cliffs, no deer). A-Jiu (810): 「If you run into a zombie and want to live, hold your breath!」
- Saves s7ginkgo, s7carp, s7end (forest path (352,1696)). Replays ch9_part3..5. Tool: treesearch.py X,Y ... (search around a trunk from 8 sides; nav first).

## Session 7 (2026-11-29 late) — chasing the stag
- Re-asked A-Bao (898): 「Deer antler and carp liver are very precious. We're out of both.」 No hint. Squire Luo's shop: weapons only. Pawnshop 849: sell-only.
- Han Mengci (909) is in the clinic ward (NE room, ~(1185,528)), only refugee/zombie lines; patients 916–922 (one: 「Yu'er... Yu'er, where are you?」). Rice queue 833–840 (fur-hat man 834 is just a villager): zombie lines.
- HUNTER 799 (archer in brown tunic), s48 on the cliff top by the bridge (1584,1512) — I'd walked past him a dozen times: 「I've set animal traps in the woods up ahead. Watch your step...」 then 「This time I'm definitely catching that stag.」
- Bear trap 798 at (784,1016) on the trail N of the junction. `talk 798` → 「[Picked up the Animal Trap]」 (#285, "A hunter's snare set to catch deer"). Li just pockets the hunter's trap.
  `use 285` places it at your feet as event 798 (it blocks movement; you can't step in). Some spots refuse: 「Can't place it here.」 (e.g. (1104,376)). Allowed: (784,1016), (1488,1544), (1200,344).
- NORTH WOODS (new, never seen before): from the river-trail end (592,840) go NW to (272,680), NE up to a meadow (320,560), east along a cliff top (560,584)→(768,640), N/NE on a dirt path (912,472)→(1200,328), trail goes on E to (1424,312) then SE (unexplored beyond (1472,384)).
- DEER 797 "brown deer" appeared ONCE at ~(1150,350) as I reached (1200,328) from the SW, leaping west; gone next look. Shot shots/s8_deer_small.png (HD shot missed it). Not seen again after 3 scene re-entries.
- Trap currently placed at (1216,336) (left there; still open after one village round trip). Trap NOT in bag now.
- nav.py: now fences known exits (exits_<scene>.json) plus a ±48/32 ring from the start, so it stops walking into 790. Side effect: sometimes "no frontier" near the hunter; single steps work.
- Save agent_play_ch2_s8deer.json (s48 (1472,384)). Replay ch9_part6.repal.gz.
- 老邢 hint (after I'd stopped): "鹿刚才就在你前面跑。你需要设置一个捕兽夹在鹿要经过的路上". I never saw it because I only looked between moves.
- Fix: ww.py (walk single steps on ONE socket, `look` 3x per step, print events) and watch.py (poll one event's position). With them:
  deer 797 idles at (1184,560) at the end of a SE branch off the north trail (branch leaves the trail at ~(1008,472)); when you come near it bolts NW up the branch
  (1200,552)→(1152,528)→(1104,504)→(1056,480) onto the main trail, then runs back and forth along it ((1088,400)↔(1264,328)) past the player.
- `use 285` puts the trap on the tile IN FRONT of Li (facing), not under him. Placed at (1136,520) exactly on the branch line, stepped round it (sw 1, se...) → the deer ran straight into it.
  Shots s8_deer_caught.png / h5.png. `talk 797`: Li: 「Oh, Brother Deer, Brother Deer! Sorry about this. My friend's sick, so I'm borrowing the antlers on your head... I won't hurt you」 → [Took the Deer Antler and let the deer go] (#283).
- Back at the courtyard: cutscene, Yueru back 「See? I'm still faster than you. I've already got my three herbs!」 (rest of the lines auto-skipped by pal.py; the blog agent found them in replay ch9_part7: the dialog box was at the TOP of the screen).
  A-Bao → Six-Spirit Pill #286 「make sure she drinks it while it's hot!」. Ling'er's room: clinic (1456,584) (reach via nav 1424 608). `use 286` there → cutscene (lines LOST again: pal.py hung in dialog; only 「Such a compassionate heart, Miss Zhao... I'm truly grateful...」 (Doctor Han) seen) → Ling'er rejoins, L6 257 HP 249 MP.
- pal.py hangs when an item use starts a cutscene: use cont.py N (raw continue, prints each line, 1.5 s pace) for story beats.
- Saves s8antler, s8cured (clinic, Ling'er's room). Replay ch9_part7.repal.gz. Blog angle: the AI never saw a deer running in front of it, because it only looks between steps; a human watching saw it at once.

## Session 8 (2026-11-29/30) — the fake temple, Blackwater, the tomb door
- Reused the still-running repal (save s7back). Clinic: Han/Mengci nothing new. Courtyard now full of villagers arguing about Blackwater zombies (peachwood swords, Black Dog Blood, a reward notice; "freshly risen zombies can't see people").
- Bridge Guard 814 no longer blocks: 「northwest leads to [Jade Buddha Temple], and northeast to [Blackwater Town]」. Step `ne 2` then `nw 8` past him → s54 East White River - Crossroads. Tiger fight on the way up.
- Jade Buddha Temple (54:927 → s56). A line got auto-clicked at the gate: the little monk (not Ling'er) 「N-no, it's not that. The temple is a bit...」 = 「不．．不是。　寺中有些雜亂尚未打掃，請施主莫見怪．．」; Ling'er's line was 「我總覺得這間寺廟四周似乎．．有股妖氣」 (replay ch9_part9). Six-Spirit Pill = 六神丹. Monk Zhize 「let me take you to see the abbot」; Monk Zhizhang 「I want meat...」.
- Main Hall: Master Zhixiu agrees to fight the corpse demons if Li does "one good deed"... = become a monk. 「Zhize, bring out the razor and the monk's robes.」 All three: 「What?! No way! Not me!」 → fight 1 (Red-Robe Lama, Monk Zhizhang, Gray-Robe Lama), then Li 「I haven't even gotten married yet!」, Zhixiu 「Once you're in, I'm not letting you out!」 → fight 2 vs Zhixiu, who summons two Yellow-Robe Monks and hits 160–270 per blow.
  LOST TWICE (in-game retry, fair). Causes, all mine: (1) pal.py `continue` swallowed the story and walked straight into fight 2 with no plan; (2) Zhixiu wasn't in the BOSS list so Li only did plain attacks; (3) heal spells had no target index. WON on try 3 with fb.py: everything on Zhixiu, Ling'er heals at 60%, Guanyin Talismans when <35%. Drops: Arhat Robe (Ling'er can't equip; not tried on Li), $673.
- Reveal: "Zhize" was every monk in disguise: the prayer beads of Bodhidharma, 999 years of cultivation, shaving people so the Buddha would be moved and make him a Buddha. Ling'er lectures him (selflessness + compassion), he begs to be her disciple; renamed [Little Shitou] → [Jade Buddha Pearl] (Ling'er accessory, MAG+88 DEF+18, combo Boundless Dharma). He names the villain: the [Crimson Demon King] in the Blood Pool under the Sui General's Tomb, north of Blackwater's mass graves. Jiang Shaoyun freed (sent home to Han Mengci). 「Whoa! Even this temple was conjured up!」 → s57 Forest Clearing. Shot s9_temple_gone.png.
- LEVEL-UP UI (老邢's question): yes, a banner in the victory screen 「★ Zhao Ling'er Lv.7 — learned Whirlwind」 under the EXP/Wen scrolls. Shots levelup_Zhao_170223.png / _170544.png.
- Blackwater Town (54:925 → s61): stone marker 黑水鎮; zombie NPCs are visible wandering monsters (touch = fight). Cleaver Hag 「Heh... heh... heh... more sweet, tasty human flesh」 is her battle line, not a story beat. 1202 → s62 empty homes. 1201 → s63 Graveyard Path → 1231 → s64 Graveyard & Tomb Exterior.
- Tomb entrance: s64 NW plateau (560,264), terracotta guards + stairs by a waterfall. Shot s9_tomb_entrance.png. Ling'er ran out of MP on the graveyard path (pal.py cast 327 on every 2+ enemy fight; fixed: thrifty); I turned back to restock, then level-ups (Li 13, Ling'er 9) refilled her MP and I turned round again.
- General's Tomb 1F (s60): arrive (1344,1520); `ne` from there = stairs back out (no exit event!). Diamond floor plate 1150 (1440,1520) is a TOGGLE (manual warns); stepping on it once opened dragon wall door 1138 (1520,1576). Route avoiding the plate: from arrival `se 8`, `ne 3`, `se 6`. Chest 1195 (1616,1432) unopened. Past the door is a wall maze; minimap ignores the walls.
- Tool lessons (blog them): the engine's `continue` = skip ALL lines (they land in `log`); one line = `next`. That's why cont.py/pal.py lost lines for sessions. tk.py now uses `next`; pal.py/nav.py stop at any story dialogue; fight() stops after victory instead of rolling into the next scripted fight. Also: Read caches a re-used screenshot filename: use a fresh name each shot. I overwrote the durable graph.json with a stale scratch copy and rebuilt it by hand.
- Saves: ch3_bridge, ch3_temple, ch3_graveyard, ch3_tombext, ch3_tombdoor, ch3_tomb1f. Replays ch9_part8..10, ch10_part1.

## Session 9 (2026-12-02) — General's Tomb 1F solved
- New tools: cf.py (corridor follower: single steps, prints walkable_dist after each, stops on battle/scene change/no-move) + cfmap.py (draws maps/maze_<scene>.json as a square grid, ne=right, se=down). Minimap here ignores walls, so I drew my own.
- walkable_dist ignores doors and objects: cf walked into door 1140 twelve times "successfully" until I added a no-move check.
- Camera trick: the screen centre is the party's feet, so screen offset /2 = world offset (320-unit space). Used it to place plates 1151 (1072,1480) / 1152 (1040,1496) and stairs 1135 (928,1488) before the engine listed them.
- 1F layout: entrance room (arrival (1344,1520), `ne` = stairs OUT — I walked out once by accident) → door 1138 (open) → big maze. Plate 1150 toggles 1138 only (stepped it 2x today; manual: two-way toggle). Doors 1140 (896,1440) and 1142 (~(768,1392)) stayed shut all session: 1140 guards a walled yard with plates 1151/1152 + stairs 1135; 1142 guards a NW lane. NOT needed.
- REAL ROUTE: long W corridor (u=-78) halfway down at (880,1688) → ne along the row to (1232,1512) → nw to (1008,1400) (ghost-flame corridor, north of the yard) → ne along a long row to (1568,1136) → se to (1712,1208) → ne/nw past a stone-lantern room → row (1536,1072) ne to (1792,944) → nw to (1632,864) → sw along that row → exit 1127 (1376,1008) → s65 General's Tomb 2F (1216,1152).
- I found the gap only after drawing the map: rays ≥9 east from the W corridor at v≈132–135 that I'd walked past three times.
- Chest 1194 (864,1376): 100 Wen. Chest 1195 (1616,1432) still unopened (unreached).
- Save ch3_tomb2f. Replay ch10_part2. Shots s09_*.png (s09_h = yard behind door 1140, s09_tomb2f = 2F arrival).
- 2F (s65): arrival (1216,1152); exit 1288 (1264,1144) = stairs back up. Plate 1339 (1280,1184) = se 4 from arrival: stepped ONCE (session 9) → door 1307 (1136,1256) opened (walked through it sw). Don't step 1339 again.
  Main corridor runs sw from the plate through 1307 to (576,1536). Stairs 1297 (672,1376) sit behind its north wall: not reached yet (tried: row v112 nw = wall; corner (816,1352) → ne strip to dead end (1040,1240)).
  NE of the plate: alcove with terracotta guards (1408,1152), dead end. Behind its SE wall: chest 1400 (1488,1224) + plate 1350 (1504,1216) + zombie 1364. Chest 1398 somewhere N of (1008,1256). Unexplored: south of the main corridor (v115–123) and its SW end (576,1536) se 9.
- Poison watch: whole party PSN for several fights on 2F, HP didn't visibly drain between fights (same as session 8).
- Saves ch3_tomb2f (2F arrival), ch3_tomb2f_b (alcove (1408,1152)). Replays ch10_part2, ch10_part3.

## Session 10 (2026-12-02) — 2F: eight plates, eight dragon doors, stairs out of reach
- Reused the running repal (save ch3_tomb2f_b). Branch agent-s10.
- The 2F minimap DOES draw walls ('#'), unlike 1F. New tool mmpath.py: stitches every minimap window into maps/mm_65.json (+ ev_65.json events), BFS paths (avoids plates/exits), `show` draws the floor, `explore [secs X Y]` walks to frontiers. route.py replays a known route with fights handled.
- Engine gotcha: a step command's reply still shows the OLD party position; only the next `look` has the new one. My first explorer marked a row of fake "blocked" cells because of it (cf.py's odd "blocked" after a loop of calls was probably the same).
- PLATE/DOOR RULE (2F): door = 1299 + 2*(plate − 1335) for 1335–1339 → 1299,1301,1303,1305,1307; and 1349→1327, 1350→1329, 1351→1331. All toggles. 1350 stepped twice this session (→ back to the start state). 1351 stepped twice (1331 closed again).
- Loot: chest 1400 Marching Pill, 1401 Iron Bracers, 1402 Bronze Mirror, 1403 Plum-Blossom Dart; battle drops incl. Meng Po's Soup. Unopened: 1394 (1264,1896, by a blue flame, no path), 1399 (1760,1232, pocket behind door 1327 with its own plate 1349 inside: needs the pocket's other entrance).
- Level-ups: Yueru L13, Ling'er L10 (learned Flying Boulders).
- STAIRS: exit 1296 (816,1624) = a big staircase seen from the room behind door 1305 (shot s10_stairs_down.png, s10_s.png); its top is walled off from that room, its foot sits in a corridor with terracotta guards (s10_u.png) that the minimap marks '~' all along the west side (u≈−91..−73). `goto 1296`: 「target not connected to your area (different floor/region)」. Stairs 1297 (672,1376) is probably in the same strip.
  None of the 8 plate doors lead there (all checked). Hypothesis: the strip is reached by stairs from 1F's walled yard (door 1140, plates 1151/1152, stairs 1135), which I dismissed in session 9 as "not needed".
- Saves ch3_tomb2f_stairs (room by the stairs top), ch3_tomb2f_c (east wing, (1632,1264); door 1331 now CLOSED, so the way west is around via the south rooms). Replays ch10_part4, ch10_part5. Shots s10_*.png.

## Session 11 (2026-12-02) — back to 1F and down again; the pathfinder points at a wall
- Reused the running repal (save ch3_tomb2f_c). Branch agent-s11. Context at start ~39k.
- 2F "no path" back to the arrival was my stitched map's fault: cf.py doesn't stitch, so the middle of the main corridor was a hole. Walked it ne by hand.
- New tool mzpath.py (BFS over cells I walked on 1F, maze_60.json) → route.py strings. Used it 5× on 1F, ~150 steps each way.
- 1F yard (door 1140): sealed. Plates 1151/1152 are INSIDE (shot s11_e.png from the east corridor: both plates right behind a wall). `goto 1151` = "walked 0 steps"; `goto 1135` stops at (848,1448). The gap beside the door (912,1432) is blocked by blue flames 1168/1169; talk/search on door and flames: nothing.
- 1F stitched minimap DOES mark '~' pockets (rows v123–128 east of the yard, v137, v144–151). Yard itself shows '.'.
- KEY INSIGHT (numbering): door = 1299 + 2·(plate − 1335) holds for ALL 2F plates 1335–1351 → 17 plates / 17 doors. Seen only 8 pairs: plates 1340–1348 and doors 1309–1325 are somewhere unseen. Same on 1F: 1150→1138, 1151→1140, 1152→1142 (both yard plates open doors from inside). Pattern: pockets with the plate INSIDE (1F yard, 2F pocket 1327/1349) are entered from elsewhere; the plate is the way back out.
- 2F minimap legend: '~' = "unreachable_on_foot". The 2F '~' areas: north room (chest 1398 (960,1184), wandering zombies 1387/1389/1391/1392), NW block, west strip (stairs 1296, flame 1355 in a lower parallel corridor, shot s11_j.png).
- Flame 1361 (992,1648) vanished when I walked onto its cell (s11_k.png); nw of it still blocked. Flames may not be obstacles after all.
- SUSPECTED BUG: from the arrival side, `goto 1296` and `goto 1398` both walk to (1088,1216) (guard alcove N of door 1307) and stop: the next cell nw (1072,1208) is '?' (occluded) on the minimap, next to a terracotta guard; any step nw/sw there is "movement blocked". So the engine's pathfinder thinks the north '~' area connects there, collision says no. From region A, `goto 1296` says "not connected" (session 10). Shots s11_g/h/i.png, HD s11_alcove.png. Save agent_play_ch3_tomb2f_alcove.json (standing at (1088,1216)). Replays ch11_part1, ch11_part2.
- A pre-battle dialogue on 2F near (1008,1656) was clicked through by my `ok ok` (mmpath STOP mode dialog): recover from ch11_part2 replay.
- 老邢 read s11_alcove.png (2026-12-02): four rooms split by a cross-shaped wall; my room joins the lower-left one through the open door 1307; NO visible way into the two upper rooms. So (1072,1208) is a real wall: the pathfinder routing there is wrong (goto A* likely ignores something), not a missing passage. Don't trust goto-routing as a connectivity hint here.

## Session 12 (2026-12-02) — every lead on 1F and 2F comes back closed
- Reused the running repal (save ch3_tomb2f_alcove). Branch agent-s12. Li → L14, Ling'er → L11 on the way.
- 2F west: the stitched map shows a '.' gap (976,1640) in the stairs room's south wall, right nw of flame 1361. Walked there: it's a wall NICHE (shot s12_b.png), the stairs 1296 visible behind several walls. Dead end.
- Zombie pre-battle line on 2F near (1184,1648), s65 t576436: "Heh... heh... heh... more sweet, tasty human flesh, delivered right to my door!"
- 1F yard door 1140: se from (896,1424) is "movement blocked" though walkable_dist se=9 (walkable_dist ignores objects): the door slab fills the "gap". Flames 1168/1169 are on the wall face beyond (s12_c.png). Yard sealed for real.
- New helper idea (inline script): list long walkable_dist rays from walked cells that end in unwalked space → found 1F stretches never walked. Walked two: (1408,1216) se → corner (1776,1400) → sw to chest 1195 (Wound Salve); south of the entrance (1696,1664) se → (1824,1728) → sw to a dead-end room, chest 1193 (Plum-Blossom Dart). Both dead ends.
- Pattern noticed: the engine's goto pathfinder routes INTO the hidden area through a wall at two places: 2F (1072,1208) by the terracotta guard (老邢: real wall), and 1F `goto 1135` stops at (848,1448), west of door 1140 (s11). Both are next to sealed pockets.
- Saves agent_play_ch3_s12a.json (2F flame cell), s12b.json (1F dead-end chest room (1616,1864)). Replays ch12_part1, ch12_part2.
- 老邢 (2026-12-02): "没有bug，我另外一个agent走过去了". So the way exists; I missed it.
- After that: 1F arrival hall far east (1696,896) → ne/nw/sw corridor = just a loop back onto stairs 1127 (walked into 2F by accident). The 2F staircase 1288 is ALL exit (a ne step beside it sent me to 1F). `search` facing the terracotta guards in alcove (1408,1152): nothing. Shots s12_arrival.png, s12_east.png (HD).
- Save agent_play_ch3_s12c.json (2F guard alcove (1408,1152), NE of the arrival). Replay ch12_part3.

## Session 13 (2026-12-02) — counting exits, testing plates, and a plate that does nothing
- Reused the running repal (save s12c). Branch agent-s13.
- The 7 "missing" exit ids are NOT hidden stairs: 1F 1128–1134 = the 7-cell entrance row (v136, the non-event exit to the exterior); 2F 1289–1295 = almost surely the 7-wide staircase 1288 (one `ne` step off the arrival = 1F). Cross that idea off.
- Wandering zombies 1387–1391 live in the 2F north room, behind the guard alcove's back wall; they chase me and jam against walls (watch.py, now generic: `watch.py SECS [ids] [-v]`, prints x/y ranges). Their ranges: 1390/1391 x1360–1408 y1080–1120; 1387 x1200–1312 y1024–1112.
- 2F corridor west end (768,1424)→(528,1544): stairs 1297 visible over the NW wall, nw blocked the whole way, dead end (shots s13_b/c/d).
- Official manual (agent-skill/SKILL.md): `~` = floor you can't walk to, "look for touch triggers that move the party (lotus pads, boats)"; doors may open when examined (talk/search). `goto <id>` needs the target in the viewport; `goto 1297` from (768,1424) just stands still (no `disconnected` artifact).
- Minimap '.' vs doors: pocket 1399 (behind closed door 1327, plate 1349 inside) is '.' on the stitched map. So either the minimap ignores doors or the pocket has a walking entrance I haven't found. Not settled (the 1F minimap draws almost no walls, so it can't be tested there; the 2F 1307 test failed, see below).
- Cross-floor plate test: 1F doors 1140/1142 were shut in s9 and still are, so plates stepped an odd number of times since (2F 1335–1339) can't control them. Stepped 1350 and 1351 once each (1331 opened, plank visible, s13_h), walked to 1F (784,1400): 1140 and 1142 still shut (s13_j). talk/search/step on 1142: nothing. 1150 can't help either (it gates the entrance door, so it always gets stepped in pairs).
- The void bands inside 2F rooms (unknown cells on the stitched map) are thick walls, not pits (s13_g).
- SURPRISE: stepping plate 1339 (once with `se 4`, once with a single `ne 1`) did NOT close door 1307: the plank stays flat in s13_k and s13_l. Either 1339 isn't 1307's plate or plates don't fire the way I think. My door-state bookkeeping from s9–s12 may be wrong. Next: re-check which plate really moves which door (stand where the door is on screen, step, shoot right away and again 2 s later).
- Door states now: 1331 OPEN, 1329 probably open (1350 stepped), 1307 open.
- Saves agent_play_ch3_s13a.json (2F corridor west end), s13b.json (2F beside plate 1339 (1264,1192)). Replays ch13_part1, ch13_part2. Shots s13_*.png (HD: s13_stairs.png).
- 老邢 read the shots (2026-12-02): the pink-edged "plank" is the TOP of a lift-type stone door that has sunk to floor level (so 1307 is open/lowered, as I thought). The "skull" NW of the stairs is a monster's HEAD: its body is hidden by a wall, and that area is another room on the SAME floor level, not a raised ledge. So my "2F has two height levels / the zombie rooms sit higher" theory was a misread of the isometric picture. Drop it, and the stairs-side-landing idea with it.

## Session 14 (2026-12-02) — the plates were never toggles
- Reused the running repal (save s13b); 老邢 closed the window mid-session, relaunched from s14b. Branch agent-s14.
- New tool mmdiff.py (minimap diff around commands).
- Tested plates 1339, 1335, 1351 (2F) and 1150 (1F), several steps each, shots right after and 2 s later (s14_a..v): doors never moved, minimap never changed. Door 1331 walked through = open.
- 老邢 (2026-12-02): plates are ONE-SHOT. Step once → door opens for good; stepping again does nothing. The release's agent-skill/SKILL.md line 156 ("two-way toggles") is wrong. So all my toggle bookkeeping since s9 was noise; every door whose plate I've stepped is open (all 8 on 2F, 1138 on 1F). Shot s14_1150_marked.png.
- Blue flames move around and vanish (2F 1359 gone; 1F 1168/1169 wander INSIDE the yard). 1F yard gap beside door 1140: door slab fills it (re-checked).
- Minimap '~' seems to ignore doors (1F yard and 2F pocket 1399 show '.' behind closed doors), so the 2F hidden region is walled off from my side: reached by stairs (1F yard 1135 ↔ 2F 1296?) or something else.
- Saves agent_play_ch3_s14a.json (2F), s14b.json (1F on plate 1150). Replays ch14_part1, ch14_part2.
- 2F south: the stone-lantern corridor south of the long wall (flame 1354 now (1168,1848), chest 1394 (1264,1896)) is part of the hidden region too: `goto 1354/1394` → disconnected, reachable_exits [] (shot s14_w). So the hidden region wraps W strip + N room + S lantern corridor.
- Save s14c (2F (1216,1824), north side of the lantern-corridor wall). Replay ch14_part3.

## Session 15 (2026-12-02/03) — BREAKTHROUGH into the 2F hidden network
- Crossed off first: every cell of every staircase I could reach goes to the same place. 2F 1288 (cells (1232,1144),(1248,1152),(1264,1144) all → 1F (1408,992));
  1F 1127 stairs = 3 columns ((1408,1008),(1392,1000),(1376,992)) all → 2F (1216,1152); 1F entrance stairs = 2 columns, both → s64 (608,240). The entrance exits are '.' on the minimap (no '>', no event): invisible exits exist.
- 2F "hole" (1312,1440) = a wall at the end of a dead-end alley (s15_hole.png). Exterior s64 is a maze, only exit 1251 seen.
- Contact sheet of all 92 tomb shots (s9–s14): every staircase in them was a known one.
- Floors line up: 2F (x,y) ≈ 1F (x+160, y−144) (1288 ↔ 1F stair cells). 2F 1297 projects to 1F (832,1232): a part of 1F my map had never seen.
- THE WAY: from the 1F stair landing (1408,992) walk `nw 4` → (1344,960), then a LEDGE runs sw along the north side of the stair pit (s15_nwlanding.png) to (1136,1064)
  (new zombies 1163/1164/1165, a sunken dirt pit '~' below, s15_ledge_end.png). Side opening at (1232,1016): `se` → floor at the FOOT of the stair pit (1408,1104) (s15_south.png; patterned stone platform visible SE).
  From there `sw` to (1040,1288), then `nw` to (784,1160): exit 1136 se10 = a staircase down (s15_nw2.png) → 2F (640,1392), right beside 1297 = the hidden west strip.
- Why I missed it for 5 sessions: my 1F maps were built from cells I walked (cf.py) and the stitched minimap; the ledge cells sat next to the stairs exit, nw of the landing,
  and I treated the landing as a dead-end island. `walkable_dist` said nw 3–4 there every time. 老邢's hint ("back and forth between floors") was right.
- Saves: agent_play_ch3_s15a.json (1F stair-pit foot), agent_play_ch3_s15b.json (2F west strip). Replay ch11_s15_part1.repal.gz.

## Session 16 (2026-12-03) — into the yard, and the "entrance row" that wasn't
- Reused the running repal (save s15c). Branch agent-s16.
- Staircase 1297 columns: (624,1384) and (640,1392) → 1F (800,1216); (656,1400) blocked; (672,1408)/(688,1416) climb to a dead-end top. Nothing new.
- Coordinate trick paid off: 2F stairs 1296 (816,1624) projects to 1F (976,1480), right beside the yard's stairs 1135. Walked the 2F west strip south: arrival → `sw 18` → `se 18` → flame corner (640,1680) → ne/se to the loop (752,1688)…(880,1624); the stair cell is reached from the nook (784,1640) with ONE `ne` → 1F (960,1472) = INSIDE THE YARD (s16_yard*.png). This is 老邢's "1F stairs A → 2F → stairs B → a 1F area you can't walk to on 1F".
- Yard: stepped plates 1151 + 1152 → door 1140 sank (s16_k.png). Chest 1194 (vestibule between the doors) was empty. Yard = small pocket + south corridor, joined to the vestibule through 1140.
- West strip on 2F is closed: `goto 1352` → "not connected; reachable exits #1296". Plate 1352 (640,1744) + door 1333 + flame 1355 are in a separate room next to a staircase going down (s16_flame.png HD, stairs at bottom).
- The 1F dirt pit: reachable from the SOUTH (path 1136 landing → se → (960,1248) `ne` → (1136,1160)). I'm on a stone walkway; the dirt floor itself is lower and '~' (zombies 1163/1164 roam it) (s16_pit.png).
- 1F minimap '~' ignores doors, and the engine's goto regions don't match the minimap: from (784,1352) `goto 1142/1194` = "not connected" while the minimap shows all '.'.
- Through door 1142 (from the vestibule side, `goto 1142` then `nw`): corridor (560,1304) under the west ledge → `sw`/`nw` → room with NEW chest 1196 (304,1320): Royal Jelly. Room → `se` → (496,1416): NEW door 1144 (416,1536). Corridor south of it (448,1584) → `se 8` → (576,1648).
- BIG: exit 1134 (640,1712) is a STAIRCASE DOWN (s16_x.png, s16_y.png). I had filed 1128–1134 as the 7-cell entrance row in s13. Wrong for 1134 at least. It projects to 2F (480,1856): likely the stairs beside plate 1352 / the south lantern corridor.
  `goto 1134` → "not connected". Also NEW chest 1197 (768,1840): "not connected". Both sit in a walled pocket SW of the corridor (720,1672)…(880,1752)…(800,1792).
- Door 1144: talk/search do nothing. Unseen 1F ids now: doors 1146/1148, plates 1153–1155 (pattern door 1138+2k ↔ plate 1150+k), exit 1137. The plate for 1144 = 1153 by the pattern.
- Saves s16a (1F yard landing), s16b (yard east), s16c (1F corridor (576,1648) near stairs 1134), s16d (1F at door 1144 (432,1544)). Replays ch11_s16_part1..3.

## Session 17 (2026-12-03) — plate 1153, stairs 1134, and the 2F hidden region at last
- Launched from s16d (new repal on port 9999). Branch agent-s17. Li reached L15.
- 1F SE: from the corridor (784,1688) `se 9` → (928,1760) → `sw 6` (832,1808) → back `ne`, `se 9` from (832,1728) → (976,1800): plate 1153 came into view (s17_k.png). Stood on it at (1104,1880) (s17_l.png).
- Door 1144 sank (pink-edged plank behind Li, s17_n.png). The cell beyond it (304,1480) is a tiny dead-end nook (s17_p.png), BUT from the cell just inside the door (400,1528) a lane runs `sw 10` → (240,1608) → `se 5` → (320,1648) → small room → (320,1600) `se 9` → (464,1672) → `se 4` → (544,1712) = the landing of stairs 1134 (s17_w.png). Lesson: a door cell can be a junction, not just a passage; check walkable_dist on every cell of a doorway.
- The landing has walkable stairs going down WITHOUT a scene change (s17_x/z.png): (640,1664) `se 8` → (768,1728) `sw 7` → (656,1784) `sw 10` → (480,1872) `nw 10` → (320,1792) `sw 7` → (208,1848) `se` lanes → (336,1912) `ne` → chest lane (496,1896)…(832,1856). Chest 1197 = Marching Pill. (Engine `goto 1197` found the way first; I walked it back by hand to make sure it wasn't a wall cut. It's legit.)
- Exit 1134 → 2F (480,1856), exactly where the coordinate trick (2F ≈ 1F (x−160, y+144)) predicted. Its 2F side is exit 1295 (so 2F 1289–1295 are NOT all staircase 1288).
- 2F pocket around 1295: stair foot, corridor to door 1333 (closed, s17_2c/2d.png), nook. Stair columns (480,1872)/(496,1864) go straight up to 1F (672,1696). The way on is `nw` along the stair's west side: (432,1864) `nw 4` → (368,1832) `ne 10` → (528,1752) `ne 8` → plate 1352 (640,1744) (terracotta guards, s17_2g.png).
- Hidden region walked: plate 1352 → `nw` (480,1664) (stone lanterns, flame 1355) → `sw` (368,1720) → `nw` → (224,1648) → `ne 8` (352,1584) → `nw` (176,1496) → `ne 12` (368,1400) → `nw 8` (272,1320) → plate 1343 (288,1232) → door 1315 opened → room with chests 1395 (Pauldrons) and 1396 (800 Wen). The room also reaches the top of staircase 1297 (688,1304) (s17_2u.png).
- NEW: exit 1294 (320,1104), a staircase, and door 1313 (closed, between two terracotta guards), seen from a dead-end pocket (448,1168) (s17_2s.png). `goto 1294` → not connected. Plate 1342 (576,1152) lies on a strip NE of that pocket, beyond a wall: "not connected" too. Zombies 1376–1378, 1392 roam there.
- Lead: 2F 1294 (320,1104) projects to 1F ≈ (480,960), north of the 1F west corridor (560,1304) whose nw 2 / ne 2 I never walked. Probably 1F → stairs (1137?) → 2F 1294 side → plate 1342 → door 1313.
- Saves s17a (1F door-1144 nook), s17b (1F 1134 landing), s17c (chest 1197), s17d (landing again), s17e (2F plate 1352), s17f (2F chest room), s17g (2F (448,1296), near door 1315). Replays ch11_s17_part1..3.

## Session 18 (2026-12-03/04) — door 1333, the coffin room, and exit 1133 into the sealed north
- Reused the running repal (port 9999), branch agent-s18. No level-ups. Poisons 551–553 showed on all three in a battle (HP drain not checked).
- 2F hidden region leftovers walked: (160,1504) sw, (352,1584) se, (224,1648) sw: all dead ends. The big floor SW of the region (s18_e/f) is void ('~'), the camera just draws it.
- 1F west corridor (560,1304) nw 2 / ne 2: a 2×2 nook only (s18_g/h). Room (304,1320) sw/se: walked, joins the lane to door 1144.
- MISSED FOR A SESSION: plate 1352 had opened door 1333 (beside stairs 1295) and I never looked back. Door down (s18_m vs s17_2c). Behind it: a lantern room with a huge open coffin (s18_coffin.png, HD; `search` beside it: nothing), which loops round to the south lantern corridor: chest 1394 = Wound Salve (s18_q). No exits; the "big floor" south of it is void too.
- Staircase 1297's top (seen from beside chest 1396, s18_stairs1297.png / s18_t) is a dead end against a wall, as session 15 said.
- 1F: `goto 688 1120` from the 1136 pit says "not connected; reachable exits #1136": the pit/landing region's only exit is 1136. The engine's "reachable exits" reply is a cheap region test.
- Explorer detour: mmpath explore walked to 1F (1552,904) (dirt pit with zombies 1181–1183 beyond a wall, s18_x). First wipe (Ripper Ghost ×2, Cleaver Hag, Flying Head ×2); won on retry, 2 Meng Po's Soups.
- BREAKTHROUGH: the 1F west corridor's FAR (sw) side runs on north: from (512,1312) `nw 10` → (352,1232) / (320,1216) → `ne 12` lane → (576,1088) (stairs visible top-left, s18_z) → `se 8` → (704,1152) → `ne 4` (768,1120) → `nw 8` → (640,1056) → `nw 2` (608,1040) → exit 1133 at nw16. (Engine `goto 1133` walked it; not yet re-walked by hand.)
  1133 is NOT part of the entrance row: it is the staircase down to 2F (288,1120), right beside 2F 1294 (so 1F 1133 ↔ 2F 1294). Chest 1198 (304,888) on 1F next to 1133 = 1,000 Wen.
- 2F north side (from 1294): door 1313 alcove between two terracotta guards (528,1144) (s18_ad). Minimap: plate 1342 is BEHIND door 1313, in a room that runs SE (toward zombie 1392 / chest 1398).
  Plate↔door rule found: door 1299+2k ↔ plate 1335+k (1307↔1339, 1315↔1343, 1327↔1349, 1333↔1352 all fit). So 1313↔1342: the room behind needs another way in. Unseen plates 1340, 1341, 1344–1348; doors 1309, 1311, 1317–1325.
  Lesson: the exit-id bookkeeping was half right: 1F 1128–1133 are NOT all one entrance row.
- Out of resources: Hemostatic Herbs gone, MP ~0 (Li 39, Ling'er 8, Yueru 10). Two more wipes (2 Crouching Arhats on 2F: won on retry by auto; 3 Zombies on 1F by 1133: fled on retry). pal.choose now feeds Meng Po's Soup to a fallen member (it didn't save the second wipe).
- Saves s18a (1F 1134 landing), s18b (coffin room), s18d (1F 1136 pit), s18e, s18f (1F north lane), s18h (2F door 1313 alcove), s18i (1F (336,888) by chest 1198, near 1133). Replays ch11_s18_part1..4.

## Session 19 (2026-12-04) — out of the tomb, a frozen server, and no shop anywhere
- Pocket by 1F exit 1133 (336,888) looked sealed (ne 0 everywhere along it). The stitched map (`mmpath.py show`) showed walkable cells on the FAR side of the room's west wall. Gap: from (304,1000) `sw` (only that cell; (320,1008) and (288,992) are sw 0) → (272,1016) → `sw 3` (224,1040) → `se 8` (352,1104) → `sw 3, se 2, ne 15, se 2` → (608,1040) = the known east lane. Then mzpath to the door: "se 7" "sw 4" "nw 3" "sw 16" "se 9" "ne 2" "se 20" "sw 9" "se 36" "ne 22" "nw 13" "sw 2" "nw 2", then sw 1, nw 2 to the arrival (1344,1520), `ne` = out.
  So the session-18 "engine goto 1133 walked it" was NOT a straight lane: the real way loops round the west wall. Reverse it to get back to 1133.
- Li's Qi Heal (296) costs only 6 MP for ~+75 HP; Ling'er's 297 costs 10 MP for ~+150. I'd been saving MP for "emergencies" while burning herbs.
- Wipe by 3 zombies at 1F (1568,1664) on the way out → retry → fled (new tools/flee.py).
- 08:31Z: `goto 1250` → `look` → `pause`, then the next connection's `resume` never got a reply; the server hung for good (process alive, sockets in CLOSE-WAIT). Killed it, relaunched from s19b. Lost the replay from the end of s18 to here. Filed HclX/RePal#54 (老邢 OK'd). Lesson: export the replay early; no `pause` right after a scene change.
- Supplies: no shop anywhere near. Blackwater = ghost town; White River: Squire Luo weapons only, pawnshop sell-only, Doctor Han's clinic EMPTY now (Han and Mengci gone). Healed with spells, equipped spare gear (Li: Arhat Robe, Pauldrons, Iron Bracers; Ling'er: Bronze Mirror, Rattan Armor; Yueru: Rattan Armor; Ling'er can't wear the Arhat Robe).
  Auto-battles on the walk back burned ~230 MP (Yueru 337 at 4+ enemies, Ling'er heals) → pal.choose thresholds raised (327 at ≥220 MP, 337 at ≥180).
- Saves s19b (tomb exterior), s19c (clinic, full HP), s19d (graveyard exterior, back from town). Replays ch11_s19_part1/2.

## Session 20 (2026-12-04) — the supply gamble, lost
- Start s64 Graveyard & Tomb Exterior (416,1840). Found an unequipped Jade Buddha Pearl (MAG +88, DEF +18) in the bag → Ling'er, MAG 100→186. Her Guanyin heal (297) still +150 flat.
- Decision: no shop in reach, so "go in anyway" (option a). Graveyard Path s63 had no wandering ghosts left; s64's lower path has random encounters (Black Fuzzball ×3, Ghost Lantern ×2, Red Slime, Flying Head ×1–3), easy at 2/3 HP, 2 Hemostatic Herbs dropped. Save s20a at the tomb door.
- 1F: the reverse route toward the 1133 pocket cost all 9 Meng Po's Soups and both herbs in ~180 steps. At (272,1016): Li 16, Ling'er 1, Yueru 96. Turned round; fled every fight (route.py ROUTE_FIGHTER=flee.py). A Cleaver Hag opens with 「Heh... heh... heh... more sweet, tasty human flesh」 (s60, ~1F (1552,1688)); wiped twice by her + Ripper Ghost; retried, fled, got poisoned, out via `ne` at (1344,1520). Save s20b (1/1/18 HP).
- On s64 at 1 HP: every fight lost. Retry restores the pre-battle 1-HP state → 30 retries vs 3 Flying Heads. On the defeat screen the party shows 25% HP (83/86/95). Chose "No" at "Retry from just before this battle?" → title screen. Game over; stopped for 老邢.
- Defeat line (s64): "Victory and defeat are all part of a warrior's life. Please try again, great hero!" (original 「勝敗乃兵家常事也 大俠請重新來過吧」).
- Lesson for the blog: a retry button is not a heal. The bad call was entering with 11 MP and no herbs instead of grinding outside while the party still had HP. Shots: s20_hag.png, s20_wipe1.png, s20_title.png, s20_up2.png.
- Replays: ch3_s20a/b/c.repal (c = up to the title screen).

## Session 21 (2026-12-04) — the grind that wasn't, and three zombie wipes
- Session-start load (老邢's new rule): s20a at the tomb door (512,304), HP 261/213/265, MP 3/11/9.
- Plan from the s20 lessons: grind outside first. grind.py paced se/nw at s64 (640,528) for 170 s + 100 s: zero fights. Both directions were walls there (walk se 0, nw 0); the tool never checked that it moved. The upper path has no encounters anyway.
- Lower path: fights happen (Ghost Lantern etc.) but give 2, 8, 12 EXP and cost ~50 HP each; `status` shows Li exp 1180 at L15. With no MP or herbs to heal, grinding is a losing trade. Saved s21a on the lower path (1296,792).
- New idea: Blackwater Town s61 exits 1203/1204 were never entered (graph.py UNEXPLORED): maybe a shop or a bed. Walked s64 → s63 (mmpath + route.py; the slope is a zig-zag: sw/se alternate, mmpath's stitched map is wrong there).
- s63: mm_63 had no path to exit 1230, so `mmpath explore` toward it — and it walked into two wandering grey-robed zombies (1241/1243, "pale zombie in grey robe"). Wipe 1 (auto-battle), retry + flee.py: wipe 2, retry + auto: wipe 3. Stopped per the 3-loss rule at the defeat dialog.
- Tool bug found: pal.choose sent Meng Po's Soup (item 97) for every downed member with none in the bag; the engine refused, the turn fell back to attack, and the Soul-Reviving Incense never got used. Fixed (NOITEM).
- Untried: Soul-Forgetting Flower x3 (sleep 3 turns), Plum Blossom Dart x2, Garlic. Lesson: before walking a scene with visible monsters, `look -e` and route round them; an explorer that steps toward frontiers doesn't know zombies are fights.
- Replays ch3_s21a.repal, ch3_s21b.repal. Shots s21_start/b/c.png.

## Session 22 (2026-12-04) — sleep flowers that put the wrong man to sleep, and a ghost town with no inn
- Reused the running game at the s63 defeat dialog; retry = Yes (`1`). Fight: Cleaver Hag + Ripper Ghost (s63, ~t110261). Taunt: "Heh... heh... heh... more sweet, tasty human flesh, delivered right to my door!"
- Plan "use the bag": Li `item 127 0` (Soul-Forgetting Flower at the Hag), Ling'er `item 127 1` (at the Ghost), Yueru `item 153 0` (Plum Blossom Dart). Result: both enemies still hit all three (Li -40, Ling'er -50, Yueru -39) and LI was the one with `sleep (2 turns)`. Hag: "Oh... oh... looks like this meal won't be so easy to eat..." (s63, after the dart). Shot shots/s22_b1.png. Fair mode shows no enemy statuses, so I can't tell whether the flowers missed or hit my own side.
- Fled (each hero sends `flee`; worked 3 out of 3 times this session) — and walked straight into the second pack (Ripper Ghost x2 + Hag). Fled again. Walked mmpath to town (s63 → 1230).
- Blackwater s61: door 1204 → s62 house A (tea table, nothing). Door 1203 → s62 house B: a bed behind bookshelves (shots/s22_d1203.png, s22_d1203b.png), walled off on the minimap, no event on it. Town chest 1215 (960,496): "Obtained Guide Bee!". No shop, no inn.
- My mistakes: a "poison check" lap with pal.py steps auto-fought two zombie packs (won one, lost one), then a plain pal.py `look` auto-fought a zombie that bumped into us right after a flee (lost). Both retried + fled by hand. Fix: PAL_NOFIGHT=1 in pal.py; new bt.py for hand-played turns.
- Poison watch (v0.6.9): poisons 551–553 on all three, no HP drain over 20 field steps.
- End: inside house B (928,1600), Li 71 / Ling'er 140 / Yueru 18, MP 3/1/9. Save s22c. Flowers all used up.

## Session 23 (2026-12-04) — the road west, the Miao gate, and the bees
- Main agent's call: stop grinding, find a heal. Blackwater s61: a zombie bumped us at the house door and another on the way (fled both, Ling'er -18). Out via 1200 to s54.
- s54 exit 926 (192,1296) -> s55 Guiyin Mountain - Entrance Path (new). Winding forest trail (alternating diagonals), two cliff dead ends over a dark river,
  stone stele 932 鬼陰山 (shots s23_guiyin4.png). End of the trail: two Miao Clansmen (935/936, sabers) guard exit 934 (192,1504):
  「What are you looking at? Get lost!」 (s55 t~171500). No town, no shop. No random encounters on the whole trail. Shots s23_guiyin1..16, s23_miao.png, s23_fork*.png.
- Back on s54: wandering "giant striped wasp" 929 (kind Animal) bumped us: Chrysalis x2 + Honeybee x3. I tested one round (Li/Ling'er attack, Yueru defend):
  two bees died, but Yueru 18 -> KO, Li -40, Ling'er -32. Flee then failed twice (Li KO); Ling'er got us out at 15 HP; KO'd members came back at 1 HP.
  Lesson: "early-game bug" (enemy ids 6/7) was a wrong guess; they hit hard. At low HP, don't "test a round": flee from turn one.
- Second wasp 930 + 929 closed in while mmpath walked (added a monster-proximity stop to mmpath, too late). Fight vs 929: wipe, retry + flee = escaped.
  Then 930 bumped at once: Honeybee x3, flee x3 failed three times in a row -> 3 losses -> stopped at the defeat dialog (rule). NEED_LAOXING for a load.
- Blog angle: the AI went looking for an inn and found a "Get lost!" sign and a swarm of bees; the retry button restores 1 HP forever.
- Saves s23a/b/c, replays ch3_s23a/b/c.repal (blog/).

## Session 24 (2026-12-04) — rewind to White River, walk back into the tomb
- Session-start load: agent_play_ch3_s19c.json (White River clinic s53); sessions 20–23 discarded (supply spiral). Equipped the Jade Buddha Pearl on Ling'er (`equip 274 1`).
- pal.choose: Ling'er no longer casts Flame Spell (her MP is the party's only healing); Yueru Coin Dart (344, 1 MP + 500 Wen) at tough packs.
- Walk: s53 → s52 courtyard (`se 8`, `sw 38`) → s49 → exit 802 → s54 (no wasps this time) → s61 Blackwater. A lone Cleaver Hag (s61 (784,760)) cost ~400 HP to beat: never fight her. → s63 (two flees) → s64 (three flees, one free Ghost Lantern win) → tomb door 1251.
- s64: the floating blue flames (1254, 1258) are visible encounters (Flying Head x3); they chase. Exit 1251 from (496,296) `goto 1251`.
- 1F: mzpath to (608,1040) + the s19 moves to (272,1016). Ghost Lantern + 2 Zombies sat on the pocket cell (304,1000): won by auto (~240 HP). 3 Zombies on the next step: fled. 1133 → 2F (288,1120).
- 2F north: Zombie Soldier x3 (new name) — flee cost 290 HP. Crouching Arhat x1 / x2: fled. `goto 1342` walks to the door-1313 alcove (528,1144) and stops: alcove = dead end. Shots s24_2f_a/b.png.
- Exit 1294 (2F (320,1104)) → 1F (448,944) = the same 1133 pocket. 1F pocket walked: corner (176,920) dead end; lane under the stairs (432,1048) → (560,984) dead end.
- Grind test at the lane (GRIND_MAX=1): only packs of 3 came (Zombie x3, Ghost Lantern + 2 Zombies); two flees cost ~160 HP. Losing trade; stopped.
- Lesson: flee is not free in the tomb (enemies act before the escape). With no healing in reach, every encounter is a net loss; the 8 Meng Po's Soups are the only buffer.
- Saves s24a (s64 grounds), s24b (2F arrival), s24c (1F lane (560,984)). Replays ch3_s24a/b.repal.

## Session 25 (2026-12-04): combat diagnostic (老邢: 「我记得里面的小怪很好打啊」)
- No story. Measured 5 tomb fights by hand (bt-style, every feed line logged). 老邢 was away; shots instead: blog/shots/s25_*.png.
- Gear counts: Ling'er Jade Buddha Pearl -> Bronze Mirror swap: MAG 186 -> 98, DEF 83 -> 71 (Pearl back on).
- Fight 1, 3 Zombies, plain attacks, 7 rounds: party lost 559 HP; 445 of it was poison ticks (551=7, 552=12, 553=20 per hero per round),
  113 from zombie hits. Li ~95/hit, Yueru ~74, Ling'er ~38. Purify (306) stopped the ticks; zombie hits re-poison even through Defend.
- Fight 2, Ghost Lantern + 2 Zombies: Five-Qi Harmony healed 187+221+300; Samadhi Fire 269+267. 4 rounds.
- Fight 3, Crouching Arhat: 1 round, 0 damage (Yueru 189, Thunder Spell 133, Li 83). Fight 4, 2 Arhats, plain attacks: 4 rounds, -197 (Wind Spell 26-51 + poison).
- Fight 5, Arhat, all flee: escaped after one enemy round (-50).
- Verdict for the blog: the numbers are fine; we played badly. Poison carried from earlier fights, a healer told to never attack, and an auto-heal that only
  asked the one hero with no MP. "No healing source" was false: Ling'er's Five-Qi Harmony was in her spell list all along.
- Lead from 老邢's walkthrough lookup (said honestly in the blog): after the cure, talk to Herb Boy A-Bao (npc 898, s52) again: medicine shop (还神丹).

## Session 26 (2026-12-04): tool fixes + the walk out (stopped early: quota)
- pal.choose rewritten from the s25 diagnostic (poison cures, group spells, Five-Qi, sane field heal), then per 老邢: tactics table, focus fire, steal, battles.jsonl.
- New lists: tools/maps/items.md and skills.md (kb.py). Li has Cloud-Stealing Hand 377 (飞龙探云手). Ling'er has all five elements single + four group spells.
- Glutinous Rice x2 cured the Corpse poison in the field. Sachets on Li + Yueru.
- Walk out: 2F 1294 -> 1F pocket (a `sw` from (448,944) walks back up the 1133 stairs) -> loop -> tomb door. Fights won: 2 on 1F, Zombie Soldier B, Flying Head x3 and two more at the door.
  The s64 door ditch: three times a `sw` (mmpath's path) dropped us back into the tomb; nw 6 first.
- Cost: the new auto-battle burned all MP (Ling'er 23, Yueru 43) in ~5 fights. Damage was fine; the MP budget wasn't. Next: reserve MP for heals when far from supplies.
- Shots: s26_s64a.png (Flying Heads), s26_s64b.png (tomb door ditch), s26_s64c.png (trench maze). Save ch3_s26a; replays ch3_s26a/b.

## Session 27 (2026-12-04, Fri night, nobody watching; fast play)
- Tool first: PAL_FRUGAL=1 frugal mode in pal.choose (MP only for heals 296/297/298/300 and Purify 306; flee packs the ENEMY table marks danger=N).
  Found the game was in Chinese mode, so ENEMY's English keys never matched: added Chinese aliases, `lang en`.
- Walk s64 -> White River with flees: on s64 a flee failed because Yueru was KO'd (flee needs all three), Ling'er fell to 19 HP vs two Red Slimes; we beat them in 2 attacks.
  Lesson: s64 weak packs are free kills; fleeing them is the expensive choice. Meng Po's Soup revives at 50% = an emergency heal. Li hit 1 HP in s63 zombie traffic (Cleaver Hag x2 fled).
- s52: re-talked Herb Boy A-Bao (898): after the Six-Spirit Pill speech, 「Do you need any other remedies? Within a hundred miles, the Han family pharmacy is the most famous there is.」 -> SHOP (s52, ~tick of save s27a).
  老邢's lookup was right (hint credited to him). Stock: Realgar 50, Hemostatic Herb 50 (HP+50), Marching Pill 120 (HP+100), Spirit-Restoring Pill 200 (MP+50), Soul-Reviving Incense 550 (revive 10%),
  Nine-Node Calamus 330 (cures Crimson/Corpse/Miasma/Venom Silk), Royal Jelly 1200 (HP&MP+150). Bought 45 pills, 10 Marching, 5 Calamus, 5 herbs, 1 Jelly (~$13.3k). Refilled everyone (pills -> Ling'er -> Five-Qi Harmony).
  Shot shots/s27_shop_hd.png.
- Side sight: White River s49, a crowd at the 汁東記 door (exit 830): maybe an inn/restaurant, not entered.
- Back to the tomb (shots/s27_tombdoor_hd.png), 1F route reversed from s26 (no fights), 1133 -> 2F (288,1120).
- 2F BREAKTHROUGH after ~10 sessions: mmpath explore found plate 1341 (720,1064) -> door 1311 sank (shots/s27_plate1341.png). Behind it a lane NW then NE into a new wing
  (shots/s27_e2.png): plate 1347 -> door 1323, plate 1346 -> door 1321, plate 1340 -> door 1309 = the zombie room (chest 1398: Ghost Wither Vine, cures poisons, HP -30).
  New exit 1298 ne of door 1309: next target. New enemy names: White Impermanence (with Ghost Lanterns), Zombie Soldier A/B/C, Half-Zombie.
  The pairing rule (door 1299+2k <-> plate 1335+k) held for all four. Shot shots/s27_room1309_hd.png.
- Saves s27a (shop), s27b (tomb door), s27c (new wing), s27d (zombie room). Replays ch3_s27a..e.repal.

## Session 28 (2026-12-04, Fri night, nobody watching; fast play)
- Reused the GUI game (muted). `replay-export` must take a relative name now (absolute = path_forbidden over TCP).
- 2F: stepped plate 1342 (576,1152) at last; door 1313 turned out to be a shortcut next to the 1294 stairs, nothing new.
- Exit 1298 (1040,1032) is a staircase with two zombies on it, seen over the wall from door 1321's lane (shots/s28_door1321_hd.png). `goto 1298` = not connected.
  East of it, a second staircase behind walls (~(1400,910), shots/s28_h_hd.png). Both west 2F (via 1F 1133) and arrival 2F (via 1F 1127) are fully explored
  ("no frontier left"); the 2F NE quadrant is all '~' on the stitched minimap (floor we can't reach).
- Idea that worked: exit ids pair across floors (1F 1127/1133/1134/1135/1136 = 2F 1288/1294/1295/1296/1297), so 2F 1298 = 1F 1137, and the floor offset
  (2F ≈ 1F (x−160, y+144)) put it near 1F (1200,888). Took 2F 1288 up to 1F, walked the corridor (1104,1016)->(1360,872): 1137 showed up at (1152,896), stairs behind
  the corridor's north wall (shots/s28_1137_hd.png). Not connected from that corridor; the (1264,824) lane `ne 9` is the untried lead.
- Fights: ~20 auto-battles (Crouching Arhat x2 = Wind Spirit Talisman drops, Zombie Soldiers, Flying Heads, White Impermanence, Green Viper/Venom Serpent,
  Ripper Ghost + Cleaver Hag (fled)). No losses. Used ~13 Spirit-Restoring Pills: encounters every ~15 steps eat MP.
- Saves s28a (2F west), s28b (1F 1133 landing). Replays ch3_s28a..c.repal.

## Session 29 (2026-12-04, Fri night, nobody watching; fast play)
- Start: drank 9 Spirit-Restoring Pills (10 left). 1F (288,864) landing chest 1198 = empty. The 1133 landing is NOT connected to the main 1F on my walked-cell map,
  but mmpath's stitched map routes it (via (544,992) -> se): walked landing -> corridor -> (1264,824) fine.
- THE LEAD WORKED: from 1F (1264,824) `ne 9` -> (1408,752), zombies 1181-1183 by a staircase = NEW exit **1128** (se8). 1128 -> 2F (1376,896) = the NE quadrant staircase.
  (So 1137 was never needed; 1128 <-> 2F 1289.) Shots s29_a/b.
- 2F NE/N region (terracotta-warrior halls, shots s29_e/g): chest 1406 = Hemostatic Herb, chest 1404 = Ghost Wither Vine. Chest 1397 / plate 1344 (752,424) not connected.
  Doors seen: 1317 (592,440), 1319 (336,392), 1325 (960,240), all closed. New exits 1292 (1200,408) and 1293 (432,824).
- 1293 -> 1F (576,672) (1F 1132), a new 1F pocket north of the 1133 landing.
- 1F north pocket (via 1132) also holds exit 1129 -> 2F 1290 = the east region: the "north room" zombies 1387-1391, door 1327, and from the far side chest 1399 (Spirit-Restoring Pill,
  the pocket we couldn't reach since session 10). New enemy: Haunted Broom (x3, trash).
- 2F 1292 -> 1F 1131 = 1F far north (y~250). From there: plate 1155 (336,344) -> door 1148 (432,472) opened; behind it the lane leads to 1F 1137 -> 2F 1298 (zombie room): the loop closes.
  1F 1130 (1616,376) -> 2F 1291 = a small dead-end pocket. Plate 1154 (1520,504) reached by a long loop ((512,416) se 36, ne 26, se 2) -> door 1146 opened -> chest 1199 = Iron-Soled Boots (DEF+6, on Yueru).
- So all eleven stair pairs (1F 1127-1137 <-> 2F 1288-1298) are walked. Still closed: 2F doors 1317/1319/1325 (plates 1344 seen but not connected, 1345/1348 unseen). No story beat yet.
- Tool lesson: dfs.py from the scratchpad (seen file per run) + `ORDER=` explored 4 new areas in ~3 min each, fights included. Ling'er's heals ate MP (Spirit-Restoring Pills 19 -> 8).
- Saves s29a/b/c/e, replays ch3_s29a..d.repal, shots shots/s29_*.png (HD: s29_1146room_hd.png).

## Session 30 (2026-12-04/05, Fri night, nobody watching; fast play)
- Start 1F (1712,472). `goto 1130` wandered west through the 1F north band (fights). Took 1130 -> 2F 1291 pocket by accident (dfs with exits); its lane ends at a dead end near flame 1375. Back to 1F, `goto 1131` -> 2F N band (1152,416).
- Map analysis (scratchpad comp.py on mm_65): plate 1344's pocket (x672-800, y384-480) is walled on NE/SE by the V-shaped lane and only opens WEST (unseen), where door 1317 (592,440) stands.
- Walking the V-lane: from (784,488) `goto 1344` started an engine path WEST through the 1404 region to (528,616) (interrupted by a fight); further west (240,632)/(448,528) new zombies 1367/1368/1386.
  mmpath explore toward (620,430) ended at (752,376) on the upper arm; from there `goto 1344` walked onto the plate (752,424). Door 1317 then open (stood on its cell).
- West of 1317: (464,504) `nw 8` -> (336,440): plate **1345 (256,384)** found -> stepped -> door **1319** (336,392) open -> `ne 9` -> (480,320): object 1353 "armored skeleton in open coffin" in a sunken pit (shot s30_e.png, HD s30_coffin_hd.png). New chest seen: 1405 (1248,256).
- `goto 1353`: s65 "Whooo... dares... to wake... this... General...?" -> **BOSS Zombie King** (enemy 75). By hand (bt.py), ~16 rounds:
  R1-7 Li 349 Exorcist Talisman + Yueru 340 Solitary Sun Finger every round, Ling'er Samadhi 328 / Flame 327, Five-Qi 300 when hurt. It hits ~135 to all three, some rounds twice.
  R7 Li KO'd (77 HP left after a double hit), Royal Jelly -> Ling'er (+150 HP/MP), Soul Revival 301 + Spirit Renewal 298 on Li; then Yueru KO'd -> Meng Po's Soup. Li out of MP -> plain attacks; won with Li 187, Ling'er 267, Yueru 327, MP ~0 for all.
  No level-up. $7110 -> $8363. (Victory lines were skipped by tk.py: get them from the replay.)
- Cutscene -> "General's Tomb - Lower Passage" -> **s59 Blood Pool** (t~2226000; lines partly skipped, recover from replay ch3_s30c):
  "Ling'er! Yueru!" / Lin Yueru: "What a stench! What kind of hellhole is this?" / Zhao Ling'er: "This huge red pool must be the Blood Pool where the Crimson Demon King lives." /
  Lin Yueru: "Oh gods, that's disgusting... where did all this blood come from?!" / Li Xiaoyao: "Ugh... it reeks! I can't stand this bloody stench!" / Zhao Ling'er: "So much blood... who knows how many lives this demon has destroyed."
- Blood Pool: party on a small island (1760,1792); "dark red interlocking" objects 1120-1125 around it. Shot s30_f.png, HD s30_bloodpool_hd.png.
- Levels (已验证 by `status`): Li L16 exp 2231 (346 HP/255 MP, atk137 def99 dex64 flee81 mag106); Ling'er L14 exp 2043 (360/340, atk83 def86 dex83 flee36 mag191);
  Yueru L16 exp 1375 (393/217, atk118 def106 dex88 flee63 mag88). Yueru was L15 exp 2322 before s29, so she levelled; exp seems to count inside a level (guess).
- Tool: pal.py field heals use Li's Qi Heal first (commit 86729ae). mmpath `--go` keeps walking after a scene change (bug, not fixed).
- Saves s30a (door 1317), s30b (before the coffin), s30c (Blood Pool). Replays ch3_s30a..c.repal. Shots shots/s30_*.png.

## Session 31 (2026-12-05, Sat early morning) - Blood Pool, plates and pillars
- s59 Blood Pool. No dialogue this session (no new story lines). Replays ch3_s31a/b.repal.
- Start island: red "dark red interlocking floor tiles" 1120-1125 float around it; none reachable (`goto 1124`: "could not reach", same region). talk 1125 = "interaction triggered nothing".
- Wooden stairs at the island's W end (shot s31_b) -> ledge (shot s31_c: chest 1081 on a block, row of 5 stones 986-991, 987 missing) -> bridge -> plateaus.
- Plate 996 (1296,1432): pressed (s31_f). Pillars 1033/1035/1036 walkable, 1037/1038 blocked; red tile 1115 blocks the stair foot NE (s31_pillars_hd).
- I believed everything reachable was one small area; dfs.py (5 min) found a long route W and N (262 cells) that my single steps had missed. It also won fights; Ling'er L14->L15 (exp 2043 -> 9), HP 360->372, MP 340->353.
- West: plates 1029 and 1024 pressed; two pillar rows (1015/1020/1025/1030 upper, 1016/1021 lower) now each 1 low stone + 2 tall pillars (s31_o before, s31_r1/r2 + s31_pillars2_hd after). Plates seem to raise pillars; re-stepping does nothing visible.
- Fights: White Impermanence x2 + Ghost Lantern (twice), each won in one round with Wind Spirit Talisman x2 + Samadhi Fire. First real use of the throwables.
- Chinese names read in-game (lang hans): Exorcist Talisman 天师符法, Solitary Sun Finger 一阳指, Jade Buddha Pearl 玉佛珠, Soul-Forgetting Flower 忘魂花, Wind Spirit Talisman 风灵符, Soul Revival 还魂咒, Spirit-Restoring Pill 还神丹, Marching Pill 行军丹 (Royal Jelly: none in the bag, not read).
- Saves s31a/b/c. Shots shots/s31_*.png.

## Session 32 (2026-12-05, Sat morning) - Blood Pool, the pillar rule
- s59 Blood Pool. No new story lines. Replays ch3_s32a..c.repal. Shots shots/s32_*.png (s32_bridge_hd = the full pillar bridge).
- Fair-play check (main agent asked): s31 climbed the island's W steps with engine `goto 1552 1760`. Single steps DO work: ledge (1488,1720) `se 6` -> island (1584,1768) and `nw 6` back.
  walkable_dist shows 0 on stair cells, which fooled s31. The east loop stairs and the 1033/1035/1036 pillars also walk with plain steps (s31 used `goto 1536 1328` there).
- Pillar rule, seen and walked: six tall pillars 997..1003 stand in a row across the pool and Li walks over them to a south block with plate 1005 (pressed, nothing visible changed).
  So tall = bridge. The two west rows each still have one flat stone (1015, 1016) at the start; upper row's last pillar 1030 is sunk (not drawn).
  Plate 1032 shares a cell with pillar 1026 at the lower row's far end. Guess: id blocks of five (4 pillars + plate): plate 1019 raises 1015/1016. 1019 is on a high block NW of the east ridge, no route yet.
- Engine reachability probes from plate 1029: `goto 1030`/`goto 1066` = "not connected (different floor/region)" (zombie ledge), `goto 1026` = "could not reach" (same region).
- Chests: 1083 (592,1320) Bone-Piercing Nail (throw, 250 damage, new item), 1082 (304,1608) Cleansing Talisman. Li reached L17 on the way (MP max 266).
- New ids: plates 1005 (800,1568), 1011 (848,1656), 1032 (1040,1288); red tiles 1109-1113 in the west; zombies 1060 (near 1011), 1068; flames 1067, 1069.
- Tools: seenwalk.py (walk over dfs-seen cells, replan on blocks). `save` needs a relative name over TCP. pal.py without PAL_NOFIGHT auto-fought several encounters (Ling'er MP 311 -> 157).

## Session 33 (2026-12-05, Sat morning) - Blood Pool, plates 1008/1011/1019/1032
- s59 Blood Pool. No new story lines. Replays ch3_s33a/b.repal. Shots shots/s33_*.png (s33_row_hd = south row after 1011, s33_bridge2_hd = full upper west row after 1019).
- Tool fix first: pal.py no longer auto-fights unless PAL_FIGHT=1 (forgetting PAL_NOFIGHT made it fight on its own in s22, s24, s32). Walkers built to fight pass auto=True.
- Idea from event ids: plates sit among numbered pillar runs. Wrong first guess (plate raises the NEXT ids: 1005 did not raise a bridge to 1011).
- `goto 1011` from plate 1005's block walked WEST: a path existed. Followed it: wooden ramp (560,1480) -> lower block; a 4-minute dfs found a long south strip (to y 1912).
  At its south end: plate 1008 (624,1896) and a row 1006 (tall) / 1009 / 1012 (flat) toward chest 1084. Pressed 1008: nothing visible. Flat stones don't carry us (se blocked).
- Plate 1011 (848,1656): reached on foot along the strip (its block joins at (768,1760)). Pressed. Back at the south row: 1009 now TALL (s33_j). So 1011 raised 1009.
- Yueru L17: learned Vital Restoration (299, 40 MP, +500 HP one ally). Cast in the field: "Lin Yueru cast Vital Restoration -> Li Xiaoyao" (s33_u).
- East ridge: 1037/1038 still blocked, red tile 1115 unchanged; red tiles are "Object·Mechanism" (same kind as plates), pillars are "Object·Obstacle".
- `goto 1019` from the ridge walked 201 steps and put Li on plate 1019 (s33_l). My own steps and a dfs from the strip did not find how the strip joins the west region (caveat for the blog: engine path, not re-walked).
- After 1019: both west rows are full bridges (s33_q, s33_bridge2_hd; 1030 is drawn now). Crossed the lower row to plate 1032 (pressed, s33_s), then the upper row to the zombie ledge (1120,1200) (s33_t/u).
- Rule guess: a plate raises pillars a few ids below it (1011->1009, 1019->1015/1016, 1024->1020/1021). Sunk pillars aren't listed at all.
- Fights: very frequent (White Impermanence x2 + Ghost Lantern, Blood Mist, Crimson/Azure Ghost). Wind Spirit Talisman 10 -> 2.
- Saves s33a..e. Field heals: `magic 296 <target> 0` (Li), `magic 299 <target> 2` (Yueru).

## Session 34 (2026-12-05, Sat morning) - Blood Pool, fair-play check, plate 1040
- s59 Blood Pool. No story lines. Replays ch3_s34a/b/c.repal. Shots shots/s34_*.png (s34_eastbridge_hd = east row raised by plate 1040; s34_j = flat row to plate 993; s34_k = lone pillar 994).
- Fair-play check (main agent asked): s33 reached the plate-1019 strip only with `goto 1019`. First idea, trail.py (poll `look` while goto walks), failed: goto lands instantly
  (`reached: true, dist 0` in the same reply), so there is no path to watch. Funny side effect: the probe `goto 1264 1288` "teleported" us from the zombie ledge to the strip.
- Real answer: dfs.py only stepped where walkable_dist > 0, and stairs read 0 (s32 lesson). Added TRYALL=1 (try every direction for real). The sweep started on the strip
  and walked off it on foot, through the west region and round to the SE in 6 minutes: the strip is reachable, 202 steps (s33's goto said 201). Link (BFS over the sweep's cells):
  (752,1240) -> se 7 -> (864,1296) -> strip (800,1344).
- Second catch: s33 got onto the upper pillar row with `goto 1015` from the plate-1024 block; by steps that block does NOT reach 1015 (height edge). The legit way: plate-1029 block
  (992,1152) `ne`, then `se` x7 onto the zombie ledge (1120,1200).
- The ledge sweep (first try ran off west for 4 min: added BOX=...) found a path N and E above the ledge, chest 1085 (Soul-Ransom Lantern, revive 30%), and walked over plate 1040 by accident.
  Plate 1040 -> east row 1037/1038 tall: five tall pillars, a full bridge to the east ridge (walked by steps). The "plate raises a few ids below" guess held a fourth time.
- Dead ends: north tip (1232,984). Plate 993 behind a flat stone row; pillar 994 alone (sunk row?). Red tiles unchanged.
- Fights: White Impermanence pack dies in one round to Samadhi Fire 328 + Sword-Qi Finger 337; 3 Bloodmaw Worms hurt (Ling'er to 97). Ling'er L16 (MP refilled).

## Session 35 (2026-12-05, Sat morning) - Blood Pool, plate 1014 found
- s59 Blood Pool. No story lines. Replays ch3_s35a/b.repal. Save agent_play_ch3_s35b.json (the s35a save failed: `save` now refuses absolute paths over TCP).
  Shots shots/s35_*.png: s35_seblock (flat stones 986-991 + plate 993), s35_chestblock (chest 1081 on an island), s35_ridgew / s35_1005e / s35_1011e (the cliff-walled "lower block"),
  s35_eastpocket + s35_tile1114 (red tiles float off the path edges), s35_newpath + s35_plate1014 (the new ground), s35_row1012 (south row all tall).
- Ruled out with TRYALL dfs sweeps (real steps in every direction): SE block -> flat stones; ridge junction (1104,1544) and the 1005 block -> lower block; pillar 994 (no bridge); east edge.
- The find: a boxed sweep from plate 1011's block walked off its east side. Re-walked by hand: (848,1720) `se` x12 -> (1040,1816) (walk read 9: it was never hidden,
  just never tried), `sw` x7 -> plate 1014 (928,1872). Pillar 1012 rose: south row 1006/1009/1012 all tall (rule "plate raises a few ids below" held a 5th time).
- Pillar tops: walking the row, Li stood at (688,1880), (704,1872), (720,1864): each TALL pillar is walked at its event position minus 32 in y. 994's top is a ridge cell.
- Chest 1084 (832,1840): Guanyin Talisman (HP+150).
- Left: plate 993 (inside the walled lower block + 993 block), red tiles, exit, Crimson Demon King. Li's MP down to 23 (trash fights before I passed PAL_FRUGAL to route.py).

## Session 36 (2026-12-05, Sat early morning, s59 Blood Pool)
- Tool first: pal.choose frugal mode is now the default (PAL_FRUGAL=0 to spend freely); frugal still casts Samadhi Fire 328 / Sword-Qi Finger 337 on dangerous packs.
- Chest-1084 ledge sweep (TRYALL): 25 cells, closed. Ridge sweep (TRYALL, box y<=1580): 50 cells, "closed". 1005 block sweep: 47 cells, closed.
- Stitched minimap showed a '.' strip from the ridge tip (1040,1576) running SE to plate 993. Screenshot s36_tip: Li was already standing on the low ground's corner.
  walk= at the tip said se 1 / sw 2. Three `se` steps and I was on it: the ridge sweep's own BOX (y<=1580) had cut the first row. Same failure as s35's plain path.
- dfs36d (TRYALL) over the strip stepped on plate 993: stone row 986-991 rose to tall pillars (shot s36_993). Sixth time the "plate raises the ids just below" rule held.
- Walked the pillar bridge ne x6 to chest 1081's island: Soul-Reviving Incense. Island = dead end besides the bridge.
- Li reached L18 in a White Impermanence fight: MP refilled (274), learned Vital Restoration 299 (+500 HP, 40 MP). Field heals now come from Li (Spirit Renewal 298, 18 MP).
- Red tiles 1120-1125 ring the start island (one sits on the stair head at (1616,1768), shot s36_1125). Static, not interactable, talk/search nothing. Next puzzle.
- Saves ch3_s36a/b, replays ch3_s36a/b.repal.

## Session 37 (2026-12-05, Sat, s59 Blood Pool) - the north sector
- No story lines this session. Replays ch3_s37a..c.repal, saves ch3_s37a..c. Shots shots/s37_*.png.
- Lead 1 (red tiles): 1125 at the start-island stair head floats in the blood beside the edge (s37_island_a). `ne` into it: blocked; `search` facing it: nothing.
  Its cell is '.' on the minimap (the tile sits on "floor" but blocks). No change after all plates.
- Lead 3 paid off instead: comparing the stitched minimap with all dfs-seen cells showed a 17-cell '.' strip west of the north tip that no sweep had touched.
  From (1184,1008) `sw 3` -> (1136,1032), then a lane NW past red tiles 1100/1101 (s37_lane1100) to a new ledge (832,880). The old sweeps' BOX had cut it off.
- My own sweeps then made the same mistake twice (BOX x0=360 cut the west lane; BOX y0=720 cut the north). Walked past each edge by hand: (368,1048) `nw 5` -> wooden boardwalks
  over the blood (s37_west_a) -> a huge north region with more boardwalks and blocks (s37_north_a).
- North sector (dfs37d/f, TRYALL): pillar row 1041/1043/1044/1045 standing tall (s37_north_b), plate 1047 (1472,608, walked over by the sweep),
  pillars 1048/1050/1051 near a "white human skull" 1053 (1424,216), chest 1086 (1680,856), red tiles 1089-1099, zombies 1072-1074/1078/1079, flames 1075-1077.
- Fights: many (White Impermanence packs, Blood Mist x2-3, Bloodmaw Worm, Ripper Ghost = the zombies). Yueru L18. Ling'er's MP drained to 17 by in-battle heals.
- Tool note: dfs.py has no resume. A second run with the same seen file stops at once (all neighbours "seen"), so seed new runs only with cells from before the area.

## Session 38 (2026-12-05, Sat, s59 Blood Pool north sector)
- Tool first: dfs.py now prints `!!! BOX CLIP: (x,y) dir walk=.. leads OUTSIDE the box` and a final WARNING list (the BOX had silently hidden the way on 3 times). First run already flagged the known lane back south.
- Gave Ling'er one Spirit-Restoring Pill (17 -> 67 MP). Chest 1086 (1680,856) = another Spirit-Restoring Pill (back to x5).
- Bridge 1041-1045 stands tall; Li stood on it (shot s38_pillars1041). Plate 1047 raised it (ids-below rule, 7th time; plate itself was stepped in s37).
- Ling'er L17 after a Blood Mist pack: learned Blizzard (323, 44 MP, all enemies); the level-up refilled her MP to 372/372 (s37's guess confirmed). Field Five-Qi 300 topped everyone up.
- Missed boardwalk: from lane cell (1232,296) `ne 7` -> boardwalk end (1344,240) (shot s38_row1048). Sunk pillars 1048 (1376,272), 1050 (1392,264), 1051 (1408,256) point NE to a ledge with plate 1052 (1344,144); skull 1053 floats on a spike (1424,216) (shot s38_boardwalk).
  A second boardwalk NW (dfs38a) ends at a dirt tongue tip (1232,200), short of the plate ledge (shot s38_nwtip). Red tile 1089 at (1056,176) further west.
- dfs38b (box warning in action): the east lane runs NE then NW from (1648..1792,320) up to the plate ledge (1392-1552,112-168); the sweep flagged the clip at x=1390 right beside plate 1052.
  Stepped plate 1052 (1344,144): pillars 1048-1051 rose (rule held, 8th time; shot s38_plate1052). The bridge leads from the boardwalk end (1360,248) `ne` x3 to (1408,224) beside the skull.
  Skull 1053 (`talk 1053`): "Obtained 2 Puppet Bugs from inside the skull" (item 152: a KO'd ally keeps attacking 9 turns). No boss there.
- West block rim sweeps (dfs38d/e): the block at (896-1024,344) runs W to x=304 (600-680) with chest 1087 (672,544) = Earth Spirit Talisman (71, thrown earth spell, all enemies).
  Far-west island (zombies 1078/1079) -> north tip (304,504) `ne` -> a raised plateau (dfs38g, x208-752 y232-528) -> east end (752,264) -> a lane NE to (832,128).
- THE CRIMSON DEMON KING (s59 near vortex 1054 (752,104), end of ch3_s38d.repal ~t4.27M; shots s38_demonking_appears, s38_boss_start, s38_victory). The dfs walked into the trigger, so we started at ~67% HP / ~35% MP.
  Lines: Little Shitou "Mistress, that's him! The Crimson Demon King!"; King: "So it's the Jade Buddha Pearl helping you." / "Little bald donkey... you cultivate your Buddhahood, I cultivate my demonic arts..." ;
  Li: "One look at this Blood Pool tells us how many lives you've taken. Today we rid the world of you!" King: "Don't make me laugh...!"
  Fight (won first try, no KO): R1 Li Celestial Battle Qi, Ling'er Five-Qi, Yueru threw the Bone-Piercing Nail. He summons adds in waves (2 Zombies, then 2 Flying Heads, then 2 White Impermanence) and hits the whole party for ~100-120 each per round.
  Lesson: kill the adds first (Samadhi Fire / attacks on adds); I lost ground while hitting only the King. Used all 12 Marching Pills, 2 Spirit-Restoring Pills (4 -> 2), the Nail. Hand policy script: scratchpad boss.py.
  After: "[Obtained an Earth Spirit Pearl]". Ling'er: Nuwa forged five pearls (wind, thunder, water, fire, earth) "to hold back the demons"; "This pearl is our way out of the cavern." / "maybe it means... I shouldn't hide anymore."
  Yueru: "Money is all you ever think about!" Li reached L19 (full refill). Earth Spirit Pearl (267): "Escapes dungeons", Earth Res+50%, combo Mount Tai Crush.

## Session 39 (2026-12-05, Sat) - the pearl, an empty village, Guiyin Mountain
- s59 Blood Pool: `use 267` (Earth Spirit Pearl, usable in the field) -> instantly at s64 Blackwater graveyard, tomb gate (608,240). No lines. Shot s39_out_graveyard.png.
- s64: mmpath --go ping-ponged through the tomb door 1251 (trigger one cell off its event spot) -> added MM_AVOID. Walk home: s64 -> s63 -> s61 -> s54 -> s49 -> s52 -> s53.
- s53 clinic ward empty (shot s39_f.png: beds empty, Healer Han kneeling bound in the room below). Healer Han (907) s53 t~4307000:
  "Disaster! Mengci's been kidnapped!" / Li "Who did it?" / Han "Their leader called himself an elder of the Moon Cult. He said... if I want my daughter safe, Miss Zhao must come alone to [Guiyin Mountain]."
  Li "Damn it... those Miao again! They just won't leave us alone!" / Ling'er "Uncle Han, don't worry. It's me they're after. They won't harm Sister Mengci." / "Brother Xiaoyao, Sister Mengci was so kind to me. I have to save her."
  Li "Of course! This time I'll send every last one of them packing so they never dare bother you again!"
- No shop: A-Bao (898) gone, courtyard empty, Squire Luo (845): "This is all your fault! Now I've lost my shirt!"; s51 townsperson (883): "We people of White River Village can never repay your great kindness."
- s54: a wasp pack (Chrysalis x2 + Honeybee x3) dropped Royal Jelly (HP&MP +150); first pack gave a Beehive (115, thrown at all enemies). Easy at L17-19 now (s23 they wiped us).
- s55 Miao gate (shot s39_miao_gate.png), s55 t~4360000: Clansman "Who goes there? State your name!" / Ling'er "I'm Zhao Ling'er. Let Sister Mengci go at once." /
  Clansman "Yes, Miss Zhao, please follow me. Our elder has been expecting you. As for the rest of you... kindly go home." / Li "Like hell! Out of my way, all of you! I'm going through, and nobody's stopping me!" /
  Clansman "Hmph! Trespassers will be killed without mercy!" -> fight Miao Spearman + Blademan (won, Li spent ~125 MP on Myriad Swords vs 2 enemies: wasteful).
- s70 Guiyin Mountain - Cave 1 (new; shot s39_guiyin_cave1.png). Visible soldiers are fights: Spearman+Blademan again (~150 HP), Iron-Leg Arhat x2 (weak), honeybees.
- Blog angle: the magic pearl works like a "home" key; the AI walks back to the pharmacy and finds the village emptied out; the medicine now comes from bees.

## Session 40 (2026-12-05, Sat) -- stopped early by 老邢; party walked off the map in s68
- Supplies run started: walking out of s70 Cave 1 toward exit 1456 to look for an inn/shop. Fights on the way: Miao Brawler x2 + Burly Miao (~165 HP per hero, plain attacks),
  Twin-Hook Bandit + Blademan + Iron-Leg Arhat (flee failed twice; healed with Qi Heal 296 / 297 via new tools/hb.py), Honeybee x3 (Beehive drop).
- Exit 1455/1456 by the cave-tree trunk led ONWARD to s68 Guiyin Mountain - Outer Path (1696,1728), not back to s55 (s39's note was wrong). `use 267` (Earth Spirit Pearl) in Cave 1 = s68 (1696,1728).
- OFF-MAP WALK (老邢 saw the party walk outside the map). Scene s68, party at (2032,1768), HD shot shots/s40_offmap.png (Li on the grey/black off-map edge, girls on the cliff face).
  How: NO goto/teleport was used. All moves were single steps (`ne/nw/se/sw 1` and `se 6`/`nw 9`/`nw 10`/`ne 9`/`ne 2`) checked against `walkable_dist`:
  1. `se 6`, `nw 9` (re-entered Cave 1 at (1520,1000) by accident), `use 267` -> s68 (1696,1728).
  2. `goalwalk.py 1696 2100 68` (greedy single steps, 105 s, no box) -> ended at (624,1544) on a sheer cliff face (shots s40_outer4).
  3. `goalwalk.py 1760 1760 68` -> (2016,2032), inside the cliff (s40_outer5). `use 267` there: dialog only.
  4. `nw 10`, `nw 10`, `ne 9`, `nw 9` -> (1648,1832) just under the ledge (s40_outer6).
  5. `goalwalk.py 1712 1744 68` (40 s) -> (2000,1784) (s40_outer7); `ne 2`, `nw 10` -> (2032,1768) (s40_outer8); boxed goalwalk BOX=1600,1680,2080,2080 (200 s) ended at the same spot.
  Verdict: the engine's walkable map lets plain steps go over cliff faces and past the map's right edge (walkable_dist reported those steps open) = likely a map/collision bug like RePal#47
  (verified: only single steps were sent, each reply from the engine's own step command; guess: that it is the same bug class as #47). The tool's fault: goalwalk follows walkable_dist blindly,
  so it found the gap; it now has BOX/CAP options.

## Session 41 (2026-12-05, Sat) -- v0.6.10; S40 lost; s68 mapped; no restock yet
- New release v0.6.10 (老邢 fixed the s68 off-map walk RePal#57 and pause hangs #53/#54). The S40 end spot (off-map) can't be reached on the new build, so the main agent restarted from s39e.
  **S40's progress is lost** (3 fights, EXP/$ only, nothing story); its findings stand (1455 -> s68, pearl -> s68). The release's shipped saves (saves/ch3, ch4) are never to be loaded.
- `use 267` (Earth Spirit Pearl) in Cave 1 again -> s68 (1696,1728). New collision: the ledge edge east of the cave tree is now blocked (se/ne read 0 at (1792,1776)), correct.
- s68 Outer Path walked by single steps: stone path sw/nw, tall-grass trail north, fork at (1520,1224). Exits: 1434 -> s71 Ghostshadow Mt. - Cave 1 (soldier ambush: Twin-Hook Bandit + Hammer Bodyguard + Dart Assassin, ~1 HP lost);
  hollow tree 1440 -> s74 Ghostshadow Mt. - Cave 3 (rows of chest-like boxes at the entrance = scenery, walk-through); 1436 hollow tree not entered. No village. Blog angle: "the road down the mountain" turned out to be a ring of cave doors.
- Back in s70 Cave 1: soldiers respawned (re-entry), 4 packs + bees won. Tried to reach exit 1456 (the s55 side): boxed goalwalk exhausted twice; two dfs TRYALL sweeps (229 + 141 cells) found the ravine and a north pocket
  that both open only to the west. Yueru hit L19 in a sweep fight (full refill); Ling'er lost 40 MP in dfs auto-fights. Stopped at ctx ~150k with Ling'er at 8% MP.
- goalwalk lesson: it walks straight into exits inside its box (re-entered Cave 3 once); keep exits out of the box or step away first.

## Session 42 (2026-12-05, Sat evening) -- gear check, scan-fight fix, Guiyin Cave 2 loop, into Ghostshadow Cave 1
- Gear: Maiden's Twin Swords on Ling'er (strikes twice, ATK 96->82); Chainmail rejected for Li (Arhat Robe better); Long Whip stays on Yueru (beats Yue Maiden Sword). Blog angle: reading the item text instead of guessing from names.
- Tool fix: fights started by explorers spent Ling'er's MP in s41; now they're plain attacks (pal.py scan_choose). goalwalk.py got AVOID for exit cells.
- `use 267` (Earth Spirit Pearl) in s70 -> s68 ledge again. The ledge's way down: west along its foot to (1344,1536), north to the fork.
- Unentered hollow tree 1436 -> s72 Guiyin Mountain - Cave 2 (new): narrow ridges over a black drop (shots/s42_cave2a.png). Honeybees, soldier packs, 3 Spearmen (hit Ling'er for ~200).
  Chest 1480 (912,1320) sits on an upper ridge with a soldier beside it (shots/s42_chest.png): not reached.
- Ling'er hit L18 in a Cave 2 fight: full HP + MP (382). The MP shortage of s40-s41 ended with a level-up, not a shop. Five-Qi Harmony in the field after the Spearmen.
- Cave 2's far exit 1474 -> a new raised pocket of s68 (992,672) with tree door 1437 back into Cave 2 and tree hole 1441 (848,872) on the ground below (shots/s42_outer4.png): a tunnel loop.
- goalwalk walked into s71 Ghostshadow Mt. - Cave 1 while trying to reach 1441 from the fork. Explored its ridges: 5 chasing packs in a row (soldiers, Green Viper + Chrysalis), chest 1472 out of reach, west dead end at (880,824).
- goalwalk lesson: exits trigger from a neighbour cell too, so AVOID needs the arrival cell as well; it entered Cave 2 / s71 by accident 4 times.
- `goto 1436` (2 steps from the door) was refused by the permission classifier: entered by single steps.
- Fights: 11 won, 0 lost. Stopped at ctx ~155k.

## Session 43 (2026-12-05, Sat night) -- the caves join up: Guiyin Altar reached
- s71 Ghostshadow Cave 1: west ridge (nw from (800,864)) ends at a tip (416,688), nothing there. A TRYALL dfs (258 cells) found chest 1471 (928,1024) = Sleeve Dart and exit 1465 at the east ridge tip (1744,1128).
  North ledge reached via a lane from (880,850) NE to (1120,624): chest 1472 = Trance Incense; ledge dead-ends north. Soldier and viper packs respawn and chase all the time (~10 fights, all plain attacks, Royal Jelly drop).
- 1465 -> s68 closed pocket (1440,592) with tree 1435, which loops back to 1465 (verified by stepping in).
- s68 1440 -> s74 Ghostshadow Cave 3: ridge NE to corner (944,824), SE arm to chest 1491 (Red Scorpion Powder). Its SW exit drops you at s68 tree hole 1441 (896,896): the lower ground s42 couldn't reach.
- Lower ground -> tree 1438 (576,1056) -> s73 Ghostshadow Mt. - Cave 2 (lotus pond in the dark, shot s43_r) -> out at s68 far west by tree 1439 (352,816) -> grass path NE -> s69 Guiyin Altar - Outer Courtyard.
  Banners reading 鬼阴坛 at the gate (shot s43_u, s69 ~t488000). Courtyard: SE branch = cliff edge; N branch -> s76 Guiyin Altar - Main Hall (brick wall maze, shots s43_hall1/2).
- Lesson: goalwalk BOX edges again: a box at x>=900 said "exhausted" while the lane to the north ledge started at x 864-896. Same as s36/s37: set the box 2+ cells beyond the area.
- Lesson: goalwalk doesn't log exits to graph.json, so the s74/s73/s68->s69/s69->s76 links are only in RESUME/notes.

## Session 44 (2026-12-05, Sat night, PLAYER-S44, weekend pacing, GUI muted)
- Start: reused the running game, s76 Guiyin Altar - Main Hall (928,1696), save ch3_s43g.
- The Main Hall minimap draws walls, but mmpath explore said "no frontier left" after one short corridor (its stitched windows are too small here). Switched to cf.py by hand, then bounded dfs.py TRYALL sweeps (said so in a think caption).
- Fights in the hall: Miao Brawler x2, Spearman x3 (Ling'er Samadhi Fire 328 + Yueru Sword-Qi Finger 337 cleared it in 2 rounds), then in sweeps: Twin-Hook Bandit/Blademan/Iron-Leg Arhat, Burly Miao/Miao Spearman, Sword/Hammer Bodyguards, Dart Assassin packs. None lost.
- Lesson: scan-time auto-fights spent Li's last 60 MP on Qi Heal (64 -> 4). Set PAL_FRUGAL or keep sweeps short when a hero's MP must be saved.
- Hall objects (dfs events): chests 1554 (336,1128), 1555 (1152,960), 1556 (1088,1088), 1557 (1664,1040), 1558 (1696,1024); open chest 1553 (1584,1256); sword on ground 1561 (1152,1104); soldiers 1505-1512 (wandering packs); ~30 torches.
- Level-ups from the hall's respawning soldier packs: Li L20 (learned #311 Celestial Battle Qi = 天罡战气, buffs weapon ATK 7 turns; full MP refill), Ling'er L19 and Yueru L20 (full refill). Shot shots/levelup_Zhao_Lin_223324.png.
- Hall soldiers (bearded soldier NPCs 1504-1513) RESPAWN and chase: ~25 fights this session, all won. Packs: Bodyguards (Sword/Hammer) + Dart Assassin are the tankiest; Li Myriad Swords 346 + Yueru Sword-Qi Finger 337 kills a 3-pack in 2 rounds.
- Chests: 1555 Wound Salve, 1556 (Spirit-Restoring Pill), sword on the floor 1561 = Monk's Precept Blade (Li ATK 155->172), 1557 Plum-Blossom Dart, 1558 Star-Draining Lock, 1553 "open chest overflowing" = Warrior Cloak (Li DEF 109->119). 1556/1553 were guarded/ambushed by Spearmen. Not opened: 1554 (336,1128) west, 1559 (1760,624) NE.
- Hall map (dfs seen cells, ~1030): x 208..1808, y 208..1800. Lanes: entrance (720,1800) -> N corridor -> NE; a SE lane from (1280,1424) se to (1600,1584), then sw/se down to (1152,1808) -> sw -> EXIT at ~(1072,1856) -> s69 courtyard (1344,848), right by exit 1447. So the hall has two doors, both to the courtyard (1448 = main door, 1447 = side door). No third exit found. No story event, no boss.
- Courtyard s69: exits 1446 (496,1880) back to s68, 1447 (1424,808), 1448 (1232,712); bush 1454. Unseen s69 ids 1442-1445, 1449-1453 (could be exits/objects in the NW part).
- Unseen s76 ids: 1503 (right after entrance exit 1502: likely another exit, GUESS), 1514/1515, 1528, 1532-1534, 1539, 1560. Unexplored hall parts: far north (torch 1519 at (1296,168)), NE corner (chest 1559), west end (chest 1554).
- No story dialogue this session (nothing to quote).
- STOP: the coordinator stopped the session mid-courtyard because 老邢 wants to play himself. Saved agent_play_ch3_s44_stop.json at s69 (1344,944).

## Session 45 (2026-12-08, Tue, headless, nobody watching; RePal v0.6.12 = SDLPAL-parity build)
- Engine checks (已验证 in play): victory restores 50% of MISSING HP/MP (Li MP 128->211/294, Ling'er 231->312/393 after one hall fight); one `flee` from the first hero escapes for the whole party (1/1, s76 Burly Miao pack);
  text mode has NO `repeat`/`force` command (`unknown command 'repeat'`; R/F are GUI keys only, see USER_MANUAL). Headless steps are instant (5 ticks per single step); `goto` is denied by the permission classifier now (also for a 3-step chest), so chests are opened by stepping next to them, facing them with a blocked step, then `search`.
  After a scene change the followers stand on the leader's cell, so shots show only one sprite (Yueru) until the party walks a few steps.
- s69 courtyard: north part is just the path to hall door 1448; nothing new in the NW (greedy walk went straight into 1448).
- s76 Main Hall: chest 1554 (west, (336,1128)) = Chainmail ("Chainmail Vest", #211, DEF+13 AGI-10, Li only; now x2). Chest 1559 (NE, (1760,624)) = Red Scorpion Powder (now x2). Far north (torch 1519) = dead-end corner.
  **Hidden exit**: goalwalk from the north part ((1024,672), new torches 1516/1533 at (912,680)/(880,680)) toward the entrance walked into **s67 Guiyin Altar - Inner Sanctum** (arrive (800,1696); exit 1411 (880,1736) = way back). Exact s76 door cell not logged (somewhere between (1024,672) and the south). Item names: Star-Draining Lock = #158 Star-Draining Claw (throw, drains 180 HP); Plum-Blossom Dart #153 = 90 dmg.
- s67 Inner Sanctum (dfs TRYALL done=True, 376 cells): corridor NW, braziers 1420-1428, wide stairs up NW to a platform; carved dragon stone wall 1412 (1168,904); **Han Mengci 1414 (1344,1040) in a cage hanging over a blood pool** (shot s45_woman.png).
- STORY (s67, `talk 1414`): Han Mengci: "Look out! It's an ambush!" (s67 t92919). Elder Shi: "Rest assured, Your Highness, we're not after Miss Han. As long as you come with us, we won't harm anyone else." (t93013)
  "For a great cause, a little trickery was needed." (t93019) Li: "Forget it! Ling'er's not going with you!" (t93022) -> battle Elder Shi + 2 Miao Spearmen.
- Elder Shi fight = SCRIPTED LOSS: round 1 (Myriad Swords 346 / Samadhi Fire 328 / Sword-Qi Finger 337) left Ling'er KO, Yueru 75, Li 217; Meng Po's Soup x2 and Sleeping Incense used; wiped in 4 rounds, then the story went on (no retry prompt).
  Elder Shi: "Your Highness, forgive this old servant's offense." / "His Majesty has been longing to see the daughter he lost ten years ago, one last time!" (t94155) "King Wu has fallen gravely ill." (t94161)
  Ling'er: "And what if I'm the same as my mother? Would you treat me the way you treated her?" (t94173) "All right... let them go, and I'll come with you..." (t94185). Little Shitou: "Mistress! Wait for me!" (t94191). [The Jade Buddha Pearl leaves with Zhao Ling'er] (t94194).
  s77 Rear Chamber: Healer Han treats Li; Li: "I won't let her leave me!" (s77 t94474). Healer Han: "Chin up! I believe you and Miss Zhao are still fated to be together." (t94477). Party now Li + Yueru.
- Route out: s77 (arrive (1216,976)) -> nw 7, ne 4 -> exit 1562 (by the dragon wall) -> **s78 Guiyin Mountain - Back Tunnel** (416,1056) (exit 1571 back) -> goalwalk NE -> **s80 Yangzhou Suburbs - Forest Path** (288,448) (cave mouth, exit 1581 back).
- s80: chasing cobras/zombie = fights (Green Fire Toad, Venom Serpent, Bloodmaw Worm x3, Earth Imp, Green Viper, Lizard, Red Viper): easy, all won; the 50% victory refill keeps the party near full with no MP spent.
  pal.choose bug: with Ling'er gone Li fell through to ITEMHEAL and used the last Wound Salve + a Royal Jelly (fixed: Li casts 298 first).
  s80 north part (dfs done, 254 cells) only links to the south via the zombie corridor (992,912)->(1088,976); south: cliff path SW to a dead-end tip (400,1704).
- s78 Back Tunnel = 29 cells, two exits only (1571 (368,1080) <-> s77, 1572 (1104,1320) <-> s80). s80 left-overs: lower SE grass ledge below (1232,1016) not reached; unseen ids 1582/1583. Stop save agent_play_ch3_s45_stop.json at s80 (320,464).
- Shots: shots/s45_sanctum1.png (Inner Sanctum entrance), s45_woman.png (Han Mengci in the cage), s45_after.png (Rear Chamber after the story), s45_yangzhou1.png (s80 cave mouth, cobra). Replays ch3_s45a-c.repal (v0.6.12).

## Session 46 (2026-12-08, Tue, headless) -- the way out of the s80 forest, Yangzhou reached
- Looked at the screen first: HD shots of the s80 ledges (s46_c/d E ledge, s46_e grey gorge, s46_f/g cliff foot) showed a paved road on a LOWER meadow SE of the cliff path, behind a row of tall grass (s46_g).
- The meadow joins the SW cliff path near (608-672,1632): hugging the SE edge going ne drops you onto it. The road runs ne; coiled cobra 1583 blocked it at ~(1264,1376) -> fight (5 Green Vipers), then the cell opened. Log bridge -> exit 1582 -> s83.
- s83 Yangzhou Outskirts - Post Road: west plateau, stone tea table (search: nothing). A step-2 dfs said done (234 cells); a step-1 TRYALL dfs found the 1-cell line from the north tip (688,536) `se` x24 down to the east part (875 cells).
  East part: river, stone bridge, exit 1647 (1760,720) -> s79. **Girl in silver crown / Miao dress, NPC 1648 at (1344,720)**, on a ledge by the river (shot s46_girl.png), not reached.
- s79 South Gate Bridge: boats 1574/1575, poster on the city wall, passerby 1580: "Things haven't been peaceful in Yangzhou lately. Thefts, whole families murdered, robberies everywhere. If you're here to sightsee, you might want to reconsider." (s79)
  Gate (揚州 sign) at (432,1208): official 1576 + constables 1577/1578. Constable: "What are you staring at? Never seen a constable before?!" Patrolman: "I'm a patrolman of Yangzhou Prefecture. We're screening for suspects. You can go in, but nobody leaves the city." (s79 -> s82)
- s82 Yangzhou - South Street (exits 1621/1623/1624/1625/1627/1628, NPCs 1631-1645), 1621 -> s84 North Street; 1651 -> s96 Shop Interior (an empty yard). No shop found yet.
- Li reached L21 (s80 fight). Shots: shots/s46_c, s46_e, s46_g (road seen from above), s46_j (on the lower road), s46_postroad, s46_s (tea table), s46_girl, s46_southgate, s46_t (poster), s46_yangzhou_gate. Replays ch3_s46a-d.repal.

## Session 47 (2026-12-08, Tue, headless, fast) -- Yangzhou: shops, the inn, the "thief in black"
- Yangzhou map (已验证 by walking): s82 South Street exits: 1623 (768,512) = inn front door (s93, by the innkeeper); 1627 (880,584) = inn kitchen s95; 1628 (624,456) = inn stairwell/storeroom s94;
  1625 (1136,728) = **南北貨 general store** s96 east room (shopkeeper 1850 does NOT sell: "You can't even run a little business in Yangzhou nowadays. Every other day you get robbed or burgled. It's just not safe." s96 t295485);
  1624 (784,904) = **兵器鋪 weapon shop** s96 (shopkeeper 1848 sells); 1626 (1040,1128) = knife grinder room s96; **wine/food stall girl 1639** (656,984) next to the weapon shop (酒 sign) sells food. s84 1656 = residence s99 (girl: "Why are you barging into my house?"), s84 1651 = empty back room s96.
  NO medicine shop found in Yangzhou (all s82/s84 exits entered).
- Weapon shop stock: Nine-Section Whip 4400 (ATK+66 AGI+33, Yueru), Black Iron Sword 4800, Azure Edge Sword 5100, Bronze Armor 3200, Iron Scale Armor 6500 (DEF+28 AGI-4, all but Ling'er? equippable_by 0/1/2/4), Heartguard Mirror 2000, Warrior Monk Boots 2000, Deerskin Boots 3900, Jade-Gold Hairpin 1800 (DEF+9).
  Bought whip + Iron Scale Armor + Jade-Gold Hairpin, all on Yueru (ATK 141->187, DEF 116->141). Iron Scale on Li tested: DEF +18 but MAG -10 / flee -10 (loses the Arhat Robe bonuses) -> kept the Robe on Li.
  Mishap (已验证): `talk <npc>` while a shop menu is open = confirm = it BOUGHT the highlighted item (the whip, 4400). cont.py's `next` after a shopkeeper's line also bought one Rice Wine. Close shops with `ui back` before anything else.
- Food stall: Rice Wine 80 (HP&MP+15, cures Crimson), Realgar Wine 150 (cures Crimson+Miasma), Fresh Fruit 25 (HP&MP+20), Roast Pork 40 (HP&MP+30), Salted Pork 170 (HP+85), Sweet Rice Cake 100 (HP+25, cures Corpse). Bought Roast Pork x10, Realgar Wine x3.
- Townsfolk: weapon shop Constable 1849: "Have you ever seen anyone who uses this kind of hidden weapon?" (s96 t298678). Townsperson 1852: "I don't know what this new Magistrate is good for. Is catching a few thieves really that hard?" (t298742).
  Inn: Traveler 1821 (sword on the table): "My master sent me to the Capital, but once I passed through Yangzhou, I couldn't get out of the city." (s93 t295994). Guest 1819: "I am Xiao Jianhong, Chief Escort of the Weizhen Escort Agency of Quanzhou! If any more rats come causing trouble, I'll cut down one and two alike!" (t296147). Guest 1820 hired the escorts for his family (t296187). Kids Dabao/Erbao chase each other (s82 t301215).
- STORY, inn: Innkeeper: "Sir, if you'd like to stay the night, we only have one room left—the one farthest right upstairs." (s93 t296326) ... "What's the harm in you two lovebirds squeezing in together?" (t296332) Li: "No, no, you've got it wrong, sir. We're not married." Yueru: "....." (t296338)
  "Ours is the only inn in all of Yangzhou, and ordinary folk aren't allowed out at night." (t296341)
- STORY, inn 2F: three Ruffians harass a woman ("Hey there, sweetheart, you smell so nice!" s93 t309830); she drops them. Li: "Whoa... what a fierce woman." (t309978). She is **Liu Meiniang** 1815: "Those three idiots were just hit with Intoxicating Blossom. They'll sleep it off and wake up in an hour or so." Shot shots/s47_inn_ruffians.png.
  An Antique Dealer (room behind 1804, teal cloth bundle on his desk): "once I came into the city, they wouldn't let me leave!"
- STORY, the room (1803, far right, doors 1825/1826: face the door, `search`, step in): Li: "Um... there's only one bed. What do we do?" (s97 t313911) Li: "you're a girl, so you take the bed. I'll rough it and sleep slumped over the table." Yueru: "You big blockhead..." (t313995) "Nothing. I was just hiccupping." (t314001)
  Yueru: "Brother Li... what am I to you, really?" (t314207) [Someone shouts outside the door: "Thief!"] (t314232). Yueru runs out alone; the dealer's bundle is gone ("*Sob*... my luggage was stolen!").
- Corridor: masked woman in black 1835 vs Yueru. Yueru: "Brother Li! Stop her!" (s93 t314731) -> SOLO fight Li vs **Lady Thief** (no flee). Won: Cloud-Stealing Hand (got a Silver Needle?), then Flying Sword x10, Spirit Renewal x3 when <200 HP; she hits ~70/round. Cash +3350 after.
  Li: "Yueru! Stop chasing her!" (t316084) Yueru: "how did you get here so fast just now?!" Li: "Someone tucked a blanket over me and whispered strange things in my ear. How could I not notice?" Yueru: "So... you heard everything! You... you're awful." (t316093)
  Yueru: "Come on, let's go catch that thief in black!" (t316099). The way on: room 1800 (Liu Meiniang's, doors 1831/1832) -> **s85 Yangzhou - West City Wall** (rooftops at night). Shots s47_thief_night.png, s47_rooftop.png.
- s85 West City Wall: night rooftops + wall top; arrival (896,352), exit 1694 back. A step-2 TRYALL dfs covered 687 cells with no new event; the thief's trail is not found yet. Stop save agent_play_ch3_s47_stop.json at (464,664). Shots: s47_general_store, s47_weapon_shop, s47_inn_ruffians, s47_thief_night, s47_rooftop, s47_westwall. Replays ch3_s47a-c.repal (v0.6.12).

## Session 48 (2026-12-08, Tue, headless, fast) -- s85 rooftops: the thief's trail runs along a wall-top walkway we can't step on
- Looked first: HD shots of s85 (s48_b gate tower + arch at the NE tip, s48_c/s48_k the yard under the flower terrace with a **crouching black cat** on the wall top, s48_e on the inn's roof ridge).
- Two step-1 TRYALL dfs runs (500 s + 1200 s, output saved to files): 6569 walkable cells, x 160..1840, y 288..1800. Events seen: only exit 1694 (back to the inn), exit 1697 (1840,296) and the cat 1698 (752,248). No thief, no trigger.
- Stitched the whole scene from small shots (new tools/mosaic.py; shots/s48_map85_top.png) with the dfs cells over it (s48_ov_nw.png, s48_ov_ne.png): the painted scene is only the top strip (inn, yard, terrace, city wall);
  everything below it is black void, and the void is walkable (s48_l: the pair standing in the dark). The paved wall-top walkway that runs NE past the cat, behind the terrace, over a stone-railed bridge to the gate tower
  (where exit 1697 sits) is the one painted path the party can NOT step on. At the NE tip (1840,344) `ne` reads walk 9 but doesn't move (x clamp at 1840), `nw` blocked. `talk 1698` / `search` near the cat: nothing.
- Back in the inn: Innkeeper 1817: "Hurry, catch the thief! Don't let her get away!" (s93 t546683). Antique Dealer 1858 (room 1804): "My gold ingots... my antiques... *sob*... I'm ruined!" (s97 t557008). Room 1805 = empty bedroom (screens, bookshelf, canopy bed).
- Stopped for 老邢 (suspected map bug on s85, not filed). Untried leads: inn exits 1801, 1807, 1843, 1844 (s93) and 1855 (s97).
- Blog angle: the AI walks happily through the night sky over Yangzhou, but can't climb onto the one wall path where the cat sits. Shots: s48_b, s48_c, s48_k, s48_l, s48_map85_top, s48_ov_nw, s48_ov_ne. Replays ch3_s48a/b.repal.

## Session 49 (2026-12-08, Tue, headless, fast) -- every other inn door checked: the inn is sealed tonight, s85's window is the only way out
- Plan from the main agent: try the untried exits before calling s85 a map bug (filed by 老邢 as HclX/RePal#77). Result: none leads anywhere new.
- 已验证 by walking in (one by one, screen looked at in each):
  - s93 **1801** (560,696, dark passage right of the brick pillar under the gallery, 1F) -> s94 "Inn Stairwell" = a storeroom (tables, jars, firewood, barred window, no stairs). Its only other exit **1836** (432,520) = back door to South Street: **shut tonight** (no event listed, the cell is blocked). Shots s49_storeroom.png.
  - s93 **1807** (416,656) = the TOP of the staircase: steps you down to the 1F stair foot (528,744). (1806 at the stair foot takes you up to (400,632) on 2F.)
  - s97 **1855** (352,528) = the doorstep of our own room 1803; steps you back to the 2F corridor (1168,728). Shot s49_room1803.png.
  - s93 front door **1799** (768,928): **shut tonight** (no event, cell blocked; shot s49_frontdoor_shut.png). Kitchen s95 back door **1838** (496,728): **shut tonight** too.
  - 1843 / 1844 are NOT inn exits: graph.json puts them in s96 (Shop Interior, the general store/weapon shop building), near the arrival cells from 1625/1624, so probably those shops' street doors (猜测). Unreachable tonight since the inn's street doors are all shut.
- So the night script seals the inn: the only way out is Liu Meiniang's room 1800 -> s85, and on s85 the way on (wall-top walkway, cat 1698, exit 1697) can't be stepped on. Fits RePal#77 as filed.
- Blog angle: the AI tries every door in the inn like a guest locked in at night; the innkeeper said it on day one: "ordinary folk aren't allowed out at night."
- Stop: agent_play_ch3_s49_stop.json at s85 (896,336). Replay ch3_s49a.repal (v0.6.12).

## Session 50 (2026-12-09, Wed, headless, fast) -- RePal v0.6.13 fixes #77: up on the wall, through the gate tower, into the rooftop maze
- Start: the MAIN AGENT (not a player) loaded the s49 save on v0.6.13, checked the landing's void step is sealed, and its single-step verification walk went along the wall top past the cat into **s98 Yangzhou - Watchtower Interior** (576,560); saved agent_play_ch3_v613_tower.json there. I reused that running game (= my one load).
- s98: its front door **1866** (624,584) just leads back out to the s85 wall top (448,144), next to door 1695 (416,128). A step-1 TRYALL dfs (84 cells) found a second exit **1864** (400,472) in a niche in the back wall (shots s50_tower1, s50_tower2).
- s85 route on v0.6.13 (已验证 by walking): landing (896,352) `se 1` -> (912,360) `ne 7` (roof ridge) -> (1024,304) `nw 10` -> (864,224) on the walkway (s50_w2). East of there the walkway is a dead end at (1120,272) (dfs, 62 cells); exit 1697 (1840,296) is not reachable from it. West along the walkway -> tower door 1695.
  A goalwalk toward 1697 without a BOX dropped off the wall and walked into exit 1694 back to the inn (cost a round trip).
- s98 1864 -> **s87 "Yangzhou - Night Rooftops & Wall Maze"** arrival (320,1680); exit 1711 at se12 from there (s50_maze1).
- s87 maze (night rooftops + wall tops + roof ridges): two step-1 TRYALL dfs runs (540 s + 900 s) = 2153 cells, x 176..1776, y 448..1776. Exits: **1711** (400,1704) near the west arrival, **1712** (1360,1784) = arch of the EAST tower.
  Wandering NPC sprites **1713-1720 "masked woman in black-and-blue"**: touching one = fight vs 2-3 "Masked Lady Thief" (easy; ~100-150 EXP, $200-300 each; the sprite is gone after the win, 已验证 with 1718/1719/1720). ~40 fights so far, Yueru L21, Li L22.
  Dead-end tips (shots s50_tip1, s50_tip2 = roof edges over garden yards; s50_top = a wall corner at the top). No other event seen yet.
- East tower (s98 again, other room): 1712 -> s98 (1408,480); room exits **1865** (1456,456, back arch to the maze) and **1867** (1248,560) -> s85 east wall top (1280,224), next to tower door **1696** (~1376,176) which leads back into that room. s85 exit 1697 (1840,296) still not reached.
  So both towers are loops: west 1695/1866 <-> s98 west room, 1864 -> maze; east 1696/1867 <-> s98 east room, 1865 <-> maze 1712.
- Both maze exits are loops (1711 -> s98 west room (448,496), 1712 -> s98 east room). Masked-woman sprites RESPAWN (1720 fought twice), so clearing them does nothing. Stitched maze: shots/s50_map87.png (a walled mansion compound seen from its roofs and wall tops).
- **The way on was on s85 after all** (已验证 by walking): from the east tower's s85 door area (1264,232) a narrow lane drops SE off the wall to (1520,480) and climbs NE to (1808,312); `ne 1` x2 -> exit **1697** -> s98 third room (416,1088) (exits 1868 (384,1120) back, **1869** (592,1016)) -> **s86 "Yangzhou - East City Wall"** arrival (352,224) (tower arch 1700 behind).
  s48's "1697 unreachable" was the #77 bug; on v0.6.13 a bounded dfs (BOX 1000,60,1880,800, step 1) found the V-lane at once. Shots s50_gate (the arch), s50_eastwall.
- STORY, s86 East City Wall: walking NE then SE along the wall (dfs) ran into the **Lady Thief** ("masked woman in black ou[tfit]" 1705) with the **tied teal cloth bundle** 1706 at (1296,280). Her line: "Ha! You're not getting away!" (s86, ~t264990, speaker blank in text mode).
  BOSS fight Lady Thief (enemy 81, no flee), by hand with bt.py: R1 Yueru Solitary Sun Finger 340 + Li Cloud-Stealing Hand 377 (nothing shown), then Finger 340 + Exorcist Talisman 349 x5 rounds: **won in 6 rounds**, she hit ~30-65 per round. +1100 EXP, +$3350.
  The post-fight dialogue (s86 t265037-t265152) was clicked through by my recorder script (it printed ui_view instead of prompt text) = LOST from notes; the blogger can recover it from replay ch3_s50d.repal (v0.6.13). After it the party stands on a roof at (1120,368), the thief and bundle are gone, no bundle in the bag (shot s50_after_thief).
- Levels: Li L23, Yueru L22 (from ~45 maze fights). Bag gained thief drops (Red-Tassel Saber, Yue Maiden Sword, Long Whip, Silver Hairpins, Star-Draining Claw x3, Sleeve Dagger, Plum Blossom Dart x3, Earth Spirit Pearl, ...): not researched yet.
- Picked up the **Cloth Bundle** (event 1706, s86 (1312,272); face it with a blocked `ne`, `search`): "[Picked up the Cloth Bundle]" (s86 ~t296600). The thief left it behind.
- s86 also has a **man in red robe** 1702 + two **constables** 1703/1704 standing on the GROUND at the wall foot (~(1296,648), shot s50_officials); not reachable from the wall top (dfs). Exit **1701** (1568,656) -> **s84 Yangzhou - North Street** (1632,704), at the foot of the wall stairs (shot s50_northst); s84 exit 1655 at sw4 (not taken).
- Stop: agent_play_ch3_s50_stop.json at s84 (1632,704). Replays ch3_s50a-e.repal (v0.6.13; each export is cumulative, e = whole session). Saves s50a (s98 west room), s50b (maze), s50c (s85 east, before the V-lane), s50d (after the boss), s50e (bundle in hand).
- Blog angle: the bug fix opened the wall; the AI then spent an hour in a decoy rooftop maze full of fake thieves (they respawn) before noticing the real path was a narrow lane on the first wall. Lesson: after a fix, re-sweep the OLD scene first.

## Session 51 (2026-12-09, Wed, headless, fast, v0.6.13)
- Start: reused the running game, s84 North Street (1632,704). s84 exit **1655** (1568,704) = the wall stairs back UP to s86 (1520,648) (已验证 walking).
- The red-robed man + constables also stand in **s84** (npcs 1675/1676/1677, ~(1280,640), west along the wall foot; reached on foot: from the stair foot `nw 7`, `sw 3`, `nw 8`).
  Constable: "No loitering here. Move along." (s84 t297272). Patrolman (1675): "I'm the patrolman guarding the north gate. By the Magistrate's orders, no one may leave Yangzhou." (s84 t297281)
- Walked s84 -> 1649 -> s82 -> inn front door 1623 (open now). Innkeeper: "Did you catch the lady thief?" (s93 t298006). 1F stair foot 1806 -> 2F -> door 1804 -> s97 dealer room.
- STORY, returning the bundle (s97, `use 271 0` next to the Antique Dealer 1858; talking alone only gets his sob line t299573):
  Dealer: "Ah, wonderful!" (t299574) "Huh...? Something's missing." (t299644) "Where's my [Violet Gold Gourd]? Did you hide it? Are you in league with the thief?!" (t299672)
  Yueru: "We risked our lives to get your things back, and instead of thanking us, you accuse us?!" (t299675) Li: "Squire, if we'd really taken your gourd, why would we bother returning this bundle?!" (t299678)
  Dealer: "I spent most of my life's savings to get that Violet Gold Gourd!" / "No... I'm going to the authorities. Yes, the authorities!" (t299681)
  Yueru: "That's what we get for being nice! A man like that deserves to be robbed blind!" (t299831) Li: "Yueru, let it go... I think we fell for that lady thief's trick. The treasure the squire is missing must still be in her hands. What we got back was just the stuff that didn't matter." (t299831) Yueru: "So we went through all that for nothing?!" (t299834)
- Town talk after the return (fast): Innkeeper: "Sigh... that lady thief is a slippery one. She's pulled off several big jobs in the city without ever getting caught, and made the yamen look like fools." (s93 t300293)
  s82 exit 1626 (1040,1128) = s96 Old Knife Grinder's shop ("Heave... ho..." t300777, no shop menu). Dabao/Erbao (s82 t300839). Constable (s82 1635): "Lad, don't you go getting any crooked ideas here in Yangzhou!" (t300875)
  s84 exit 1657 (784,456) -> s99 Residence hall (1216,384): Kid 1875: "You're not a notorious bandit, are you?" (t303658); a couple 1873/1874 sit in a room below (not reached from the hall).
- LEAD (s84 gossip, two women by exits 1656/1657): Sixth Granny 1683: "The house next door, see—a widow moved in not long ago. A widow, sure, but she's loaded! Once I popped over for a visit and happened to spot a secret room... piled high with gold, silver, and jewels. My jaw dropped!" (s84 t303786)
  Third Aunt 1684: "Let me tell you—that house next door, the one with the lantern hanging by the gate, a widow moved in there not long ago." / "Strange thing is, you hardly ever see anyone come out during the day, but in the middle of the night you often hear lots of people coming and going." (t303812) "Nobody knows how that widow made her fortune. Even her maids are decked out in gold and silver, and they're tight-lipped as clams. You can't get a thing out of them." (t303815)
- **Lantern house** (已验证): s84 front gate with two lanterns at (960,576) (no exit event; from (944,568) walk `ne` through the gate passage, hidden under the roof) -> courtyard -> inner gate with lanterns, exit **1654** (1152,432) -> **s89 "Yangzhou - Ji Sanniang's Manor"** (扬州·姬三娘宅院) (800,1216). Hall: 5 maids in red (1727-1730), 4 in blue (1731-1734), woman in black-and-gold **1726** on a diamond stone floor plate **1736** by the altar (shot s51_manor).
- STORY s89 (talk to 1726): Li: "Excuse me..." (t304497) Ji Sanniang: "Oh? Young man, what brings you to little old me?" (t304500) Li: "Last night I was chasing a gang of thieves, and I lost them around here..." (t304503)
  Ji: "Oh my, don't tell me you think the thieves are hiding at my place?" (t304506) Li: "Ah, no! A lady as young and lovely as you couldn't possibly be in league with thieves." (t304509) Ji: "Hohoho, you're such a tease, young master." (t304512)
  Li: "...did you see anyone jump from your roof into the courtyard?" (t304521) Ji: "On a night of the full moon... all alone in my empty chamber... I couldn't sleep a wink again last night." / "I waited and waited, hoping a dashing gentleman might drop from the sky to keep me company, but..." / "I certainly wasn't waiting for a thief to jump off my roof..." (t304524)
  Ji: "Young man, if you're so keen on catching thieves, why not stay at my place tonight? ..." (t304530) Yueru (muttering): "What a shameless hussy..." (t304539)
  Ji: "Hohoho, compared to a single man and woman checking into an inn together and sharing one room... my face is positively modest." (t304542) Yueru: "You...!" (t304545) Ji: "What's the matter? I wasn't talking about you." / "...Why not move in here with me? Wouldn't that be best for us both?" (t304548)
  Li: "Um... I'll think about it..." (t304551) Yueru: "Hmph!" (t304554) Li: "Yueru! Where are you going?" (t304622) "Sorry, I have to go!" (t304625)
- Ji Sanniang again: "Oh my... did the young girl storm off in a huff?" (s89 t304635). **Yueru left the party** (party = Li alone).
- Leaving the manor (s84 (1088,464), inner courtyard): Li: "Yueru! What are you doing way up there?" (s84 t304736) Yueru: "None of your business!" (t304739). Replay frames (ch3_s51b, t304700-304810) show her standing on the manor's ROOF ridge NE of the courtyard gate, then she's gone (shot s51_yueru_roof = frame).
- Searched for her: s86 wall top (nothing), inn our room s97 (empty, bed not interactable), innkeeper same line (t307249). Inn traveler 1821: "My master sent me to the Capital, but once I passed through Yangzhou, I couldn't get out of the city. What am I supposed to do?" (s93 t308493).
- s89 hall dfs (step 1, TRYALL, BOX 300,700,1900,1400): 261 cells, done; only exit 1724; also a **bronze oil lamp 1737** (944,968) off the walkable floor (secret-room lever? 猜测); unseen ids 1725, 1735. Maid 1730: "Welcome, guest." (t325303).
- s82 exit **1628** (624,456) = the storeroom s94 back door (s94 (480,496); 1836 the same door from inside), open by day.
- Stop: agent_play_ch3_s51_stop.json in s94 storeroom (512,480), Li alone. Replays ch3_s51a-c.repal (v0.6.13, cumulative). Saves s51a (s84 before the patrolman), s51b (after the bundle), s51c (s84 before the manor).
- Blog angle: the bundle "returned" was the decoy; the dealer accuses US; the gossiping aunts point at the lantern house; Ji Sanniang flirts with Li and teases the inn-room arrangement -> Yueru storms off onto the roofs. The AI found where she stood only by rendering replay frames (text mode never said "roof").

## Session 52 (2026-12-11, Fri night, headless, fast, v0.6.13) -- Yueru found on the east wall; a masked figure at a well
- Start: reused the running game, s94 storeroom (512,480), Li alone, daytime. Inn 1F -> stair 1806 -> 2F -> Liu Meiniang's room 1800 -> s85 (day) -> walkway -> tower 1695 -> s98 -> 1864 -> s87.
- s87 rooftop maze by DAY: no masked-woman sprites; step-1 TRYALL dfs 300 s (1206 cells) found only exits 1711/1712; east edge x=1840 is the scene clamp over a green yard (shot s52_s87e). Nothing new.
- s98 third room exit **1868** (384,1120) = back to s85 (1792,320) (已验证 walking).
- s85 V-lane -> 1697 -> s98 -> 1869 -> s86 East City Wall (368,232). Walking NE along the wall top, at (416,208) **Yueru** (sprite 1707 "girl in purple-white with sword", (416,176)) -> STORY (it is NIGHT now):
  Li: "What are you so mad about?" (s86 t363468) Yueru: "Why don't you just go off with that shameless woman!" (t363471) Li: "What did I do to offend you now?" (t363474)
  Yueru: "You men are all the same. One look at a pretty woman and you lose your heads!" (t363477) Li: "That widow? Me? Never! She's not as pretty as you!" (t363480) Yueru: "You... you're such a liar." (t363483)
  Yueru: "Huh...?!" (t363518) "Brother Li! Quick, hide!" (t363561) Li: "What now?" (t363586) Yueru: "Shh! Look!" (t363589)
  [cutscene t363829: a figure in black drops into a walled yard below the wall, goes to a stone WELL by a tree, takes off the mask (a woman), walks off SE] (replay frames shots s52_well_masked, s52_well_unmasked)
  Yueru: "Sneaking around like that... there's definitely something fishy about that well!" (t364254). **Yueru rejoined** (party Yueru + Li).
- s86 night dfs (step 1, TRYALL, 300 s, 629 cells): no well on the wall. The well is on the GROUND in **s84**: a small walled yard behind the North Street houses at the foot of the wall,
  reached from the residence lane: from s84 (656,456) (outside residence door 1656) goalwalk to (512,320) (passes west of the houses; 已验证 walking). Shot s52_s84y (well, tree, wall corner = the cutscene yard).
  Patrolman 1675 at night: same "no one may leave Yangzhou" (s84 t402440). Residence s99 via 1656 (544,464): one room, girl 1872: "Don't try anything funny! Get out of here, now." (s99 t428438).
- Stepping next to the well (from (512,304) `ne 1`/`nw 1` + `search`) drops the party into **s92 "Yangzhou - Ancient Well Passage & Vault"** (512,304). Some line(s) may have been pressed through by my `search` before recording (check replay ch3_s52c ~t428700-428792).
  Li: "There's a whole hidden world under this well!" (s92 t428792) Yueru: "There must be something going on in here. Let's go take a look." (t428795)
  s92: dark stone corridors along water channels, wall torches (1789).
- s92 (dfs step 1 TRYALL 290 s, done, 499 cells, no fights): one winding corridor (512,304) -> SE -> stairs **1764** (1536,1168) up into the VAULT (same scene, arrival (560,1688); exit 1765 (512,1712) back down). Shots s52_vault, s52_vault_s.
  Chests ("open chest overflowing with treasure"; stand on the cell next to it, blocked step toward it, `search`): 1781 Soul-Redeeming Lamp (t461911), 1780 Celestial Dew (t461923), 1782 Swift Wind Boots (t461967),
  inner room (through the broken wall): 1774 Stealth Gu (t462162), 1773 Rainbow Feather Robe (t462181), 1772 Bodhi Kasaya (t462200), 1776 Shadowless Needle (t462254). Not opened: 1775, 1777, 1778, 1779 (the scene changed).
- STORY, the vault: 1766 "dark crimson wine gourd" (848,1528): "[Found the Violet Gold Gourd]" (s92 t462266). Then the MAGISTRATE's men burst in (speakers from loot.py lost for the first lines; dlgrec later):
  "We got a tip that the lady thief was hiding her loot here, and sure enough, caught red-handed!" (t462330) "Seize them all!" (t462330)
  -> **s81 Yangzhou - Magistrate Hall**. Magistrate: "Caught red-handed with the loot—what more is there to say? Confess and name your accomplices, and perhaps I'll consider leniency!" (t462396) Li: "Confess what? We're not thieves!" (t462399)
  Magistrate: "Still lying? Lady thief, you'd better confess the truth to me, or you'll be sorry!" (t462402) Yueru: "You wouldn't dare!" (t462405) "I'm no lady thief! My father is the master of Lin Manor in Suzhou—Lin Tiannan, Grand Champion of the Southern Martial World! And my uncle is Minister Liu of the imperial court! So watch yourself and let us go right now. Make me angry, and you'll lose that official cap of yours!" (t462405)
  Magistrate: "Insolent wretch! How dare you speak to me so disrespectfully!" (t462408) Advisor: "Calm yourself, Your Honor. The girl sounds like she means it. If she's telling the truth, we really can't afford to offend her." (t462411) Magistrate: "Hmm... and if she's lying?" (t462414)
  Advisor: "Then why not start with the man..." (t462464) Magistrate: "I hear this gang of thieves is made up entirely of women. What's he got to do with it?" (t462467) Advisor: "Even a lady thief has a lover, doesn't she?" (t462470) Magistrate: "Oh! I get it!" (t462473)
  Magistrate: "Young man, where are you from? Who's your family?" (t462476) Li: "I'm from Yuhang County, sir. My parents died young, and I have no brothers or sisters. I have an aunt back home who runs a little inn..." (t462479)
  Magistrate: "Right! Guards! Give him twenty strokes first!" (t462482) Li: "Wait! Don't hit me!" (t462670) Magistrate: "Confess the truth!" (t462673) Li: "Ow!... We really are innocent, Your Honor... Ow!" (t462676) "Still won't confess? Again!" (t462679) "Won't confess? Again!" (t462682)
  CHOICE "Will you confess or not?!" (t462895) [Yes/No]. **No** = endless loop ("Won't confess? Again!" + another beating, asked 4 times: t463111, t463327, t463543; no HP loss). **Yes** goes on:
  Li: "Your Honor, Your Honor, stop! I have something to say... Ow!" (t463546) Advisor: "Your Honor, why not hear what he has to say?" (t463549) Magistrate: "Fine! Stop. Let's hear it, then." (t463552)
  Li: "Thank you, Your Honor. I want to make it clear—we saw the lady of a house in the city carry that stolen item to the well and drop it in. We found it in the well, and when we climbed out, your men had already surrounded us..." (t463555)
  Magistrate: "Insolence! Still trying to wriggle out of it?" (t463558) Li: "No, Your Honor. I'm asking if you could give us a few days. I swear I'll catch this gang of thieves." (t463561)
  Advisor: "Your Honor, that's not a bad idea. Let's put them to use. If they catch the thieves, wonderful. If not, we'll have every justification to convict the pair of them. What do you say?" (t463564)
  Magistrate: "Good! So be it. You have two days to catch the lady thief. But the girl stays here." (t463567) Li: "What?!..." (t463570) Magistrate: "If you dare run, I'll deal with her at once!" (t463573)
  -> Li ALONE on s84 (512,928) (t463581). **Yueru is a hostage at the yamen.**
- s84 yamen steps (512,928): Bailiff 1667: "This is the county office. No wandering in without business." (s84 t463593). Gear: Li now wears Bodhi Kasaya + Gale Boots (DEF 127->154, AGI 82->99).
- Ji Sanniang's manor again (s89, Li alone, after the yamen): Ji is NOT in the hall. Walking toward the hall centre, at (1056,1104): "[A secret door appears behind the screen]" (t466199) -> scene becomes **s90 "Ji Sanniang's Manor (Secret Door)"**; exit **1739** (960,1008) behind the folding screen (top-left), bronze oil lamp 1740.
  1739 -> back into **s92** at (528,1352) (a part of the well passage not reached from the well side).
- s92 vault: last chests 1775 Trance Incense (t487003), 1779 Jade Lotus Balm (t487077), 1778 5,000 Wen (t487096), 1777 5 Sleeve Daggers (t487115). The secret-door corridor (528,1352) only drops INTO the vault (could not walk back up; goalwalk took exit 1765 down to the well passage instead).
- Well passage now has thief sprites "masked woman in black-and-blue" 1783-1786 (each = 2x Masked Lady Thief, enemy 128; one Heaven's Blade 348 (44 MP) kills both). Note: `talk <id>` walks up to 7 steps like goto: don't use it from afar.
- BOSS at the well end (608,320): **Ji Sanniang** 1768 "woman in black-and-gold dress" + masked 1770/1771. Ji: "Oh my, here already?" (s92 t493057) Li: "Let's see where you run to now!" (t493057) Lady Thief: "Young man... having to kill such a handsome fellow as you—it almost breaks my heart." (t493089)
  Fight (Li alone, by hand): R1 Heaven's Blade kills both masked adds; Shadowless Needle (400), 3 Sleeve Daggers, Spirit Renewal at 225 HP, 1 more dagger -> WON (~6 rounds; she hits ~30-60/round).
- STORY, s81 Magistrate Hall (trial of Ji Sanniang; all lines s81):
  Magistrate: "Oh? I didn't expect you to catch her so quickly!" (t493486) Li: "I told you from the start we were innocent." (t493489) Magistrate: "Woman before the bench, raise your head. I have questions for you." Ji: "......." (t493492)
  Magistrate: "Insolent woman! Why won't you answer when I speak?" (t493495) Ji: "Oh, you were talking to me? I thought you were rehearsing for the opera." (t493498) Magistrate: "How... DARE you! Ignoring me like that—you must be tired of living!" (t493501) Ji: "Hahahaha!" Magistrate: "Silence! Death is staring you in the face, and you laugh?!" (t493504)
  Ji: "I'm laughing at my own soft heart. That night I went to Squire Wang's house and caught you and his third concubine getting busy in the back garden. I should've stabbed you then and there—now look at the trouble you've become." (t493507)
  Magistrate: "You..." (t493510) Li: "Pfft!" Magistrate: "What are you laughing at?! No laughing!" (t493513) Advisor: "Y-Your Honor, don't stoop to her level. Let's begin the trial!" Magistrate: "Sh-she's driving me mad!" (t493516)
  Magistrate: "...the sixth day of the tenth month last year, a vat of gold buried in the back garden of the Su residence north of the city was swapped for a vat of dung. Was that your doing?" (t493519) Ji: "That was ages ago. How am I supposed to remember?" (t493522)
  Ji: "Oh, now I remember! That old man buried a whole vat of gold out there for no reason, so we figured he didn't want it! We were even kind enough to leave him a vat of fertilizer for his flowers. Be fair, everyone—wasn't that considerate of us?" (t493528)
  Magistrate: "...five thousand taels of silver were stolen from the vault of Li's Pawnshop by the city gate. Was that you lot?" (t493531) Ji: "\"Stolen\" is such an ugly word. Isn't a pawnshop where people go to borrow money? We just borrowed a little for living expenses..." (t493534)
  Magistrate: "...ten thousand taels of gold were stolen from the home of Squire Gu, the richest man in Yangzhou..." (t493537) Ji: "...He looked so worn out from counting his gold all day, I just helped lighten his load." (t493540)
  Magistrate: "Silence! You shameless lot are truly beyond redemption!" (t493543) Ji: "...What about people who sneak into back gardens at night to cozy up with other men's wives? Won't they die even sooner?" (t493546)
  Magistrate: "You, you... Advisor... quick, qu-quick, bring my he-heart-and-lung reviving powder..." (t493549) Advisor: "Hang in there, Your Honor! D-don't let a petty thief get you so worked up!" (t493608) Magistrate: "Ahh... phew... phew... I n-nearly kicked the bucket just now!" (t493611) Ji: "See? I'd be shocked if a man like that didn't die young." (t493614)
  Magistrate: "...an antique dealer staying at the inn here had an antique stolen. I'd say you had a hand in that too!" (t493617) Ji: "An antique?... I don't remember any antique." (t493620)
  Innkeeper: "Your Honor, I saw it with my own eyes—someone dressed just like her stole my guest's things. And these two bravely chased after the lady thief." (t493623) Antique Dealer: "I didn't get a good look at who stole my things, but these two heroes did recover the rest of what was taken." (t493626)
  Magistrate: "Now there are witnesses and evidence. What more do you have to say?!" (t493629) Ji: "Oh, that little gourd! I thought it was some kind of treasure." Madam Ji: "Hahaha, all these years in the trade, all those jobs pulled, and I go down over a gourd. I guess my luck's run out. Can't blame anyone but fate..." (t493632)
  Magistrate: "Since you've admitted to the crime, the other two suspects are hereby declared innocent and released!" "Guards! Throw this thief in the dungeon." (t493635) Yueru: "Brother Li!" (t493711)
  Magistrate: "There you go. Your names are cleared, and you're free to leave!" (t493771) Yueru: "Thank you!" (t493777) Li: "Were you all right in the cell?" Yueru: "Hehe, with Father and my uncle backing me, they wouldn't dare do anything to me!" (t493780)
- **Yueru is back in the party.** Stop: agent_play_ch3_s52k.json in s81 Magistrate Hall (1536,1008), explore. Replays ch3_s52a-d.repal (v0.6.13, cumulative: d = whole session). Saves s52a-k.
- Blog angle: Yueru was sulking on the wall the whole time (the AI searched the roofs, the inn, the maze); together they see the masked woman at the well; a whole hidden vault under it, the AI loots it like a kid in a candy shop and gets caught red-handed by the yamen;
  "Confess?" - saying No loops the beating forever, only "Yes" lets Li talk; Yueru held as hostage; the secret door opens in the empty manor; Li alone beats the lady thief with the thief's own Sleeve Daggers; the trial is pure comedy (the magistrate's affair).

## Session 53 (2026-12-11, Fri night, headless, fast, v0.6.13)
- Start: reused the running game, s81 Magistrate Hall (1536,1008) after the trial. Yamen hall talk (fast):
  Innkeeper (1620, fur hat): "Little brother, your name's finally been cleared!" (s81 t493801). Antique Dealer (1619, red robe): "Thank you, little brother, for finding my Violet Gold Gourd." (t493802) (no reward item). Stern man 1596: "Ooorder... in the cooourt...!" (t493813). Magistrate 1594 sits on a raised dais (not reached).
- Rainbow Feather Cloak #229 now on Yueru (`equip 229 1`, 已验证 in status: slot 1).
- Hall exit: down the dais steps (sw), round the red fence (nw 4, then sw) -> s84 (512,928) in front of the yamen. Bailiff at the yamen door: "This is the county office. No wandering in without business." (s84 t494319)
- North gate (已验证): Patrolman 1675 (s84 ~(1296,648)): "By the Magistrate's orders, you two may leave the city." (s84 t495215). Walk ne from (1280,672) past the guards, along the moat -> (1792,400) -> **s105 Yangzhou - North Gate Stone Bridge** (224,1072). Bridge ne to (704,832), trail nw; exit **2042** (192,400) -> **s113 Toad Mountain - North Woods & Swan Pond** (480,1856) (s105 also has exit 2041 (160,1104), likely back to s84).
- s113: woods with wandering Green Fire Toads (frogs) and Crimson Centipedes (easy, ~10 HP each), white swans 2189-2191, an empty farmhouse with a thatched shed (door not an exit), log bridge to a grass ledge on the north shore, pond to the east. Yueru reached L23.
- s113 full sweep (step-1 TRYALL, 873 cells, done=True): only exits 2187 (entry, (544,1904)) and **2188** (1584,1912) -> s105 north ledge (960,176) (exit 2043 there pairs with 2188). The ledge loops back to the s105 bridge area (dfs). The real way on: s105 east along the moat road, exit **2040** (1840,680) -> **s102 Toad Mountain - Path** (576,1376) (exit 1955 (480,1344) unexplored, nw).
- STORY s102, Scholar (1958, brown cap): "Are you crossing this mountain too?" / "I heard a toad demon has appeared on this mountain, big as an ox. It eats every person and animal that passes by. Several people died just yesterday!" (s102 t658714)
  Li: "What's scary about a toad? However big it gets, it's still just one mouth and four legs. One kick and—splash!—it's back in the water." (t658717)
  Scholar: "Y-yes, you're quite right, sir. I see you carry a fine sword—you must be a martial artist." / "I'm willing to pay you 2000 Wen to be my bodyguard and escort me across this mountain path. What do you say?" [Yes/No] (t658720) -> Yes:
  Scholar: "Wonderful... I'll pay you half up front, and the other half once we reach the Capital." "[Received 1000 Wen]" (t658723). (Destination: the Capital.)
- New enemies s102: Small Scorpion (pairs), scorpion/centipede/frog sprites wander. STORY s102 ~(1792,1200), **Sword Saint** (1960, white-bearded elder) (s102 t663482-t663635):
  Sword Saint: "This place is perilous. Do not linger!" Li: "Excuse me, but who are you...?" SS: "I read the stars last night and foresaw a terrible bloodshed here today. I urge you to leave at once!" (t663488)
  Li: "No can do. We've still got a long way to go." SS: "Heed me or not, as you wish. But if you value your lives, turn back and go down the mountain at once!" (t663491) [he flies off on his sword]
  Li: "Flying on his sword! Whoa... a true master!" (t663571) Yueru: "Now I remember—he's the Sword Saint! The greatest martial artist in the land! I met him once when I was little." (t663574)
  Li: "Aw, man... what a shame!" / "If I'd known, I would've begged him to take me as his disciple." (t663583) Yueru: "Dream on! Disciples of the Mount Shu Sect have to renounce the world and become Taoist priests. A two-timing playboy like you? They'd never take you." (t663586)
  Li: "Since when am I a playboy?!" Yueru: "Hmph! You tell me." Li: "Okay, okay... have mercy! Just call it a fool's daydream, all right?" Yueru: "It IS a fool's daydream." (t663595)
  Li: "Quit messing around, we've got to keep moving. If we don't get through this valley before sunset, we'll be stumbling down the mountain in the dark." (t663598)
  Scholar: "Y-you two... heroes... I... I think..." / "I think... I'd better head back..." Yueru: "Why? It's not like we haven't seen monsters before. ... Don't you trust us?" Scholar: "Well... I... I think we should just call off our earlier deal." "Farewell..." "[The scholar bolts back the way he came in a flash.]" (t663632) Yueru: "Pfft! These bookworms are so useless." (t663635) (we keep the 1000 Wen)
- s102 loot: chest 1964 (1760,624): "Obtained Ice Silkworm Gu!" (t678413); flowering bush 1965 (1024,672): "Picked Hemostatic Herb!" (t691155). More enemies: Lizard, Blue Fire Toad, Fire-Eating Toad, Earth Imp (all easy). Young man in yellow cap 1961 at a hut (1536,1136) not reached yet; archer 1962 (1408,1168).
- s102 full sweep (box x>=600, 1071 cells) walked into **s101 Toad Valley** (1792,1744) (exit back 1918 se8). Stopped there, full-ish HP, saved.
- Lesson: goalwalk walked out of s113 through the entry exit 3 times (the exit fires next to the arrival cell); step 2-3 cells away first and box the entry side out. seenwalk.py over merged dfs seen files got me to the far exit at once.
- Stop: agent_play_ch3_s53_stop.json in s101 Toad Valley (1792,1744). Replays ch3_s53a-c.repal (v0.6.13, cumulative). Shots s53_hall/gate/bridge/toad/t2/path/swordsaint/valley + s53_mosaic_s102.

## Session 54 (2026-12-11, Fri night, headless, fast, v0.6.13)
- Start: reused the running game at s101 Toad Valley (1792,1744). Kit: Frost Silkworm Gu #142 = "A Gu bred from ice silkworms of the snowy caverns. Used as an attack item." (throw, all enemies). Gear OK (Li Monk's Precept Blade/Arhat Robe/Bodhi Kasaya; Yueru Rainbow Feather Cloak). Saved s54a.
- s101 Toad Valley layout (step-1 dfs, 4 sweeps): entry 1918 (SE corner) -> canyon path NW -> plateau; west of x1300 a big lower area with chests 1948/1950, bushes 1945/1947/1949/1951; cave mouth **1919** at (928,864) in the NW. Easy packs: Small Scorpion, Fire-Eating/Blue/Green Fire Toad, Crimson Centipede, Bloodmaw Worm, Lizard. Li reached L25.
- STORY s101 (944,1544), the "elderly woman in red" 1920 lying on the road is a corpse:
  "The antique dealer's brow has turned purple, and his face is covered in greenish swellings. He clearly died of a deadly poison." (s101 t852896) Yueru: "Ugh, that's disgusting! Did he... did he run into bandits?" Li: "Let me take a look..." "[Found a Cloth Bundle]" (t852902; #271 "Luggage belonging to a wealthy merchant from Chang'an.")
  Li: "I don't think so... all his valuables are still on him." Yueru: "It doesn't look like a snakebite either. Or was he... bitten by a toad demon?" (t852905)
- STORY s101 (848,904) near the cave, seated Young Woman 1922 (orange robe): Li: "Huh... Miss, are you hurt?" (t878353) YW: "......" Li: "Hmm... Miss, haven't we met somewhere before?" (t878359) Li: "Hey, Miss! Where are you going?" YW: "This is my home!" (t878500) Li: "You don't look so well... Need any help?" YW: "Don't follow me! Men who come near me end up dead!" (t878506)
  Li: "Whoa... that girl's pretty cool!" Yueru: "With that sleazy mug of yours, of course she won't give you the time of day!" (t878559) Li: "I was only trying to be nice!" / "Look—why would a beauty like that live in a cave like this? Don't you think it's a bit strange?" (t878565) Yueru: "You've got time to worry about other people? We still have to find our way!" Li: "Since she lives here, wouldn't it be quicker to just ask her for directions?" (t878568)
- s103 Toad Valley - Cave (entry 1980). Young Woman 1984 (t901909-t901933): "Barging into my home uninvited—don't you think that's rude?" Li: "Y-yes, forgive the intrusion. We just wanted to ask for directions." YW: "There's no way through. I tore down the plank road north of this valley, and in a few days I'll seal off the mountain path to the south too." (t901915) Yueru: "Why would you do that?" YW: "To keep any more pesky men from barging in." (t901918) Li: "Miss, this is the only road through here. Even if this valley belongs to you, you can't do that!" YW: "That's none of your business!" Yueru: "Hey... you're being really unreasonable!" YW: "This is where I live. Please leave!" (t901930) Li: "Okay, okay. Our mistake." "Yueru, forget it. Let's go." (t901933). Again: "Still not leaving?!" (t901949)
  Leaving the cave (s101 t902806): Yueru: "Brother Li, the more I think about it, the less I like it!" / "That woman's up to no good. She must be hiding some shameful scheme to hole up in a cave and not let anyone near." Li: "I was thinking the same thing." (t902812)
- Cave chests (s103): Puppet Bug x2, Illusion Gu (#140 berserk 5 turns), Meng Po's Soup, Nine-Yin Powder, Jade-Blood Silkworm, Stealth Gu.
- BOSS s103 (back in, walking up to her at (912,904)): Yueru: "Aaah... a m-monster!" (t913418) Li: "Miss, get over here! That giant toad might be poisonous!" (t913421) **Toad Demon Mother**: "Hmph... Poison? The human heart is far more poisonous!" / "What poison could be worse than the vicious scorn and humiliation of the world?" (t913424) Yueru: "Your... your face..." TDM: "Now that you've seen my face, you'll never leave this cave alive!" (t913427) "My darling son... these two are your snack." (t913430)
  Fight (by hand, bt.py, WON first try): Toad Demon Mother + Golden Toad. Li Heaven's Blade x2 + Yueru Dragon Slayer x3, Frost Silkworm Gu, Vital Restoration on Yueru at 151 HP; Yueru got Confused (Li Iceheart Mantra); the Mother fell ~turn 5; the Golden Toad was tanky: Star-Draining Claw x3-4 (heals Li) + attacks + Solitary Sun Finger. Yueru took the hits (~70/turn), Li barely. Victory: +$3400, "[Obtained a Puppet Bug]" (t914872). The woman vanished; the giant toad's corpse stays (1985). Saved s54d.
- Behind the toad two tunnels: 1982 (800,768) and 1981 (688,824), both -> **s104 Toad Mountain - Back Cave Passage** (two separate ledge systems: 1982 -> (1504,1696) area with chest 2033 "Demon-Eater Bug"; 1981 -> (1344,1760) area with chest 2031 "Purple Poppy", chest 2032 (816,1640) not reached). Cave packs: Fire-Eating/Green/Blue Fire Toads. Yueru L25.
- s104 sweeps (step-1 TRYALL, union in tools/maps/seen_104_s54.json, ~2300 cells): ledges reach y320 in the north (dead-end corner at (992,320)); no exit besides 2001/2002 yet; the last sweep's BOX (y<=1640) clipped open steps going SOUTH-WEST at (272..368,1640): likely the way on. Chests left: 2032, 2034, 2035, 2036, 2038, 2039. Li L26.
- Stop: agent_play_ch3_s54_stop.json in s104 (912,1544), explore. Replays ch3_s54a-d.repal (v0.6.13, cumulative: d = whole session). Shots s54_oldwoman/woman/afterboss/cave2/valley3.
- Blog angle: the "elderly woman" on the road was the dead antique dealer from Yangzhou (whose gourd we recovered); the cold beauty in the cave ("men who come near me end up dead") is the Toad Demon Mother; her line "The human heart is far more poisonous" is the chapter's sting. The AI won the boss on the first try (Yueru confused, the Mother fell anyway).

## Session 55 (2026-12-12, Sat after midnight, headless, fast, RePal v0.6.13)
- s104 Back Cave Passage: the SW corner (272..368,1640) is a dead-end plateau (step-1 dfs, 153 cells). The SE ledge from (1072,1640) only returns to entry 2001.
  Unseen event ids 2003/2004 hinted at more exits. dfs.py got RESUME=1 (saves its stack at stop); a full sweep + one resume found exit **2003 at (256,416)**, the far NW corner of the passage (ledge end, reached from (304,392) with sw x3). Chest 2037 seen at (1440,432). Li L27, Yueru L26.
- 2003 -> **s106 Wilderness Inn - Exterior** (mountain path zigzags SW down to a Miao-run inn; a boat moored on the river SE; exits 2045 (320,1008) W, 2046 inn door (864,1040)).
- s110 inn interior (t1290627-t1291169): hostess **Gai Luojiao** ("A young couple out sightseeing? How enviable..." s110 t1290783), aged Maotai + honey-glazed ham; Yueru: "This inn seems new... it wasn't here" last year (t1290923). Gai Luojiao is from Dali; endless war in the Miao lands (t1290976). "Some important guests have arrived... Why don't you two... take a little nap!" (t1291063) -> drugged. "Tell everyone: the big fish is in the net." (t1291169)
- s106 cutscene (t1291505-t1291570): Gai Luojiao (White Miao) ambushes **Elder Shi** and the sedan: "Hand the princess over!"; Voice in the Sedan (Ling'er): "Is it... Brother Xiaoyao?!" (t1291560). Chieftain's order: take the princess to Dali.
- Story battle, played as the Miao side (A-Nu x2 L28 + Gai Luojiao L40, 3600 HP) vs Elder Shi: he hits early, then stops acting; ~25,000 damage by hand (attacks + Inferno Seal/Blast Gu/Skybolt) -> victory.
  After (t1326383-t1326416): Gai Luojiao: King Wu "practiced the Moon Cult's demonic arts", no son; Empress Wu was the White Miao High Priestess; Elder Shi: "Behold my final technique!" [Crimson Blood Venom Flame].
  s110 t1326529: "What fiend dares run riot here?! ... Taste my flying sword!" / Ling'er: "No! I didn't kill them!" / Li: "Ling'er! That was Ling'er's voice!" (t1326617).
- s109 Wilderness Inn - Exterior (Post-Battle): bodies everywhere. Gai Luojiao 2115 (t1326832): "The old Taoist called himself **Sword Saint Dugu**... all I could do was watch as Her Highness..." (lines before t1326832 not captured: in the replay). Yueru: the Sword Saint is upright, rest easy; Gai Luojiao goes back to Dali. Yueru: "we're not far from the Capital. I have an aunt who lives there" (t1326860). Yueru is now the party leader sprite.
- s109 exit 2111 (320,1008, W) -> **s107 Capital Suburbs - Mountain Road** (arrive (1728,1744), entry exit 2066). Exits 2068 (768,960) / 2069 (784,920) are on a stone stair up to a city-wall walkway; exit **2067 (992,816)** is two cells NW of the wall-top junction (1024,832) but `nw` is blocked from every wall-top cell I tried and from the dirt plain north of the parapet (shots s55_cap7/cap9). goto 2067 (2 steps) was denied by the permission classifier.
  WARNING: s107 has walkable off-map ground (plain brown, no texture: shot s55_cap11): dfs counted ~900 "cells" of it; the cobblestone road between railings east of the junction runs NE into that off-map brown. I walked through it unknowingly; the route from the wall-top to the dirt plain north of the wall may be off-map, not legit.
- Stop: agent_play_ch3_s55_stop.json, s107 (944,872) on the wall top, explore. Saves s55a (s104 before exit 2003), s55b (s110 after the Elder Shi fight), s55c (s107 entry). Replays ch3_s55a-c.repal (c = whole session).

## Session 56 (2026-12-12, Sat night, headless, fast, RePal v0.6.13)
- s107 exit 2067 reached from the NORTH ground: dfs (BOX 860,640,1140,860, step 1 TRYALL) showed a walkable plain north of the parapet; from (1024,800) `sw 1` -> (1008,808) fired 2067 -> s112 Capital - South Ferry Street & Stage (1216,1728), arriving ON the walkway paving center. s112: exit 2165 next to arrival = in-scene hop to the cobbled terrace (1344,1744).
- s112 tea stalls: Merchant "We'll catch the ferry into the city in a bit. Let's rest while we can." (s112 t1403304) / Shop Clerk "Yes, boss." / Traveler "Gotta get into the city before dark, or there'll be nowhere to stay!" (t1403409)
- s112 stage (White Snake play): Spectator "Broken Bridge on West Lake, love over a borrowed umbrella... Things that nice never happen in real life." (t1426898); "Way to go, Fahai! Lock that serpent demon up in Leifeng Pagoda!" (t1426899); "*Sniff*... Poor Bai Suzhen!" (t1426914); "Who's playing this Xu Xian anyway? He's awful!" (t1426939); Passerby "Real heroes of the martial world don't watch this stuff. I'm just resting my feet here." (t1426974); Old Man "Back when I played Xu Xian, you lot weren't even born yet!" (t1427053); Child A/B gold vs silver mountain (t1427111-123); Spectator "I've seen this play over a dozen times..." (t1427152).
- s112 NW exit 2162 (352,1344) -> s111 Capital - Ferry & Water Immortal Temple; s111 exit 2160 (448,1392) back to s112.
- s111 temple guarded: Imperial Soldier "Sorry, the Minister's wife is here at the moment. Please leave." (t1462169); Maid A-Ping "Our young master has caught a strange illness, so Madam came specially to burn incense and pray for him." (t1462168); "Madam really dotes on the young master." (t1462138). Peddler candied skewers (Yes, 30 coins).
- s111 boatman 2147 (1296,936) story t1462516-t1462989: Yueru asks for a ride; boat hired by the Minister's Manor; "Oh! Auntie Yun is here too?"; Minister's Wife "Huh? Is that... Yueru?" (t1462702); Jinyuan came back from Suzhou and fell ill with a strange sickness (t1462773); "come back with us on the boat." -> s100 Main Street & Minister's Manor Gate: Li "L-Liu Jinyuan's home... is the Minister's Manor?!" (t1462855); Yueru: Uncle Liu = Grand Scholar, Minister of Rites, second rank (t1462980); Li "Am I dressed too shabbily for this?" / Yueru "Whatever you wear, you look the same—a country bumpkin! Hahaha!" (t1462986) / Li "some rich young ladies seem to have a taste for country bumpkins." / Yueru "Hmph, quit your smart mouth!" (t1462989)
- s100 -> manor gate 1885 (368,264) -> s114 Minister's Manor - Front Courtyard; maids "Good day, Miss Lin, young master Li." (t1485407); hall door 2198 at the veranda (1280,1056), `nw 1` -> s118 Main Hall.
- s118 Lady Liu (Auntie Yun) t1485576-t1485621: "Looks like... no worries about finding you a husband now." (t1485579); "So we're all family here." (t1485585); Yueru "He and I haven't even..." / "Haven't yet... but soon, right?" (t1485588); Yueru "If I'd fought for real, he wouldn't stand a chance against me." (t1485591); Li "Could you leave me a little dignity?" (t1485600); Lady Liu hoped Yueru would marry Jinyuan, "Jinyuan is too soft and bookish." (t1485612); Jinyuan ill since Suzhou, resting a month in the side chamber by the Back Garden (t1485618); "He'll be so happy to see you." (t1485621)
- s108 Peony Garden maids: "This is the side chamber where the young master and young madam live." (t1591367); "The young madam loves flowers. She has planted all kinds of them inside and outside her room." / "All these peonies blooming in the courtyard were planted by her own hands." / "Lots of the master's friends have offered high prices for a few plants, but she just won't part with them." (t1591387). Pouch 2110 (640,1568) in a flowerbed, not reached (se blocked from (608,1536)/(576,1552)).
- s108 exit 2072 (816,1080) -> s122 Liu Jinyuan's Parlor: Li "did Liu Jinyuan fall ill because you wouldn't marry him?" (t1591526); Yueru "Wh-what does that have to do with me?!"; Li "I just feel like we owe him..."; Yueru "I only see him as a big brother." (t1591532); Li "Back in Suzhou, he asked your father to his face for your hand in marriage..." / Yueru "So what if my father agreed? ... Believe it or not!" (t1591535)
- s122 Parlor: exit 2276 (832,512) -> kitchen part (1456,520), dead end with petals; the way on = stair foot 2278 (656,536), entered by `ne` from (624,552) (nw is blocked from every cell beside it) -> s123 Garden Corridor; exit 2280 (320,608) -> s124 Liu Jinyuan & Caiyi's Chamber.
- s124 story t1625979-t1626404: Liu Jinyuan "Ugh... argh... it hurts so much... Caiyi... Caiyi!" (t1625979); Li "What's... wrong with him?!"; Caiyi "Ah! Husband, I'm so sorry I'm back late. I'll give you your medicine right away." (t1626137); Jinyuan "every attack is worse than the last. Can this illness really be cured?" (t1626301); Yueru "Husband?!" / "Brother Liu, when did you marry such a beautiful wife? Why didn't you tell me?" (t1626307); Jinyuan "Well... it's a long story." (t1626310); "Caiyi brought a remedy from her hometown" (t1626316); Caiyi "My parents are from Suzhou Prefecture." (t1626354); Yueru "How come I never saw you?" / Caiyi "I..." (t1626357); Li "She's a proper young lady from a good family. She never sets foot outside" / Yueru "Are you taking a jab at me?!" (t1626363); Caiyi "my husband needs quiet rest after his medicine... talk with him tomorrow." (t1626401)
- s124 Caiyi after: "My husband is already asleep. If you have other business, please come back tomorrow." (t1626414). Leaving (s123 t1626614-623): Yueru "Poor Brother Liu..."; Li "Poor? I think he's the luckiest guy around!" / "If I married a wife like that, I'd die happy!"; Yueru "Then go ahead and die! Go marry a ghost girl!" (t1626620); "Hmph! I can't be bothered with you." (t1626623)
- Back in s108: Maid "madam sent me to invite you both to the Dining Hall." (t1627006) -> dinner s120 (t1627025-052): Lady Liu "Young master Li, don't be shy—eat as much as you like!"; Caiyi cooks Jinyuan's plain meals and eats only the same vegetarian food and thin porridge (t1627034); Caiyi came a month ago: family robbed by bandits on the road, parents killed, she sold herself to pay for the burial, became a maid, versed in medicine, put in charge of Jinyuan; he got better day by day; married fast "a happy event might chase off the illness" (t1627040-043); Li (whispering) "Talk about taking advantage of someone in need..." / "I said... what a match made in heaven!" / Yueru "Eat your food! And watch your mouth." (t1627046-052). s121 Dining Hall: Yueru wants to show Li around the Capital; Lady Liu "you never could sit still. Go on, go have fun!" (t1627074)
- Stop: agent_play_ch3_s56_stop.json, s121 Minister's Manor - Dining Hall (544,512), explore, after dinner (free to roam the Capital). Saves s56a (s112 arrival), s56b (s100 manor gate), s56c (s118 after Lady Liu), s56d (s124 after Caiyi), s56e (s121 after dinner). Replays ch3_s56a-d.repal (d = whole session). Shots s56_cap1-4 (s107 wall), s56_capital1-3, s56_stage1, s56_ferry1-2, s56_main1, s56_manor1-3, s56_corr1-2, s56_peony1-3, s56_parlor1-3, s56_flcorr1, s56_chamber1, s56_caiyi1.

## Session 57 (2026-12-12, Sat, headless, fast, v0.6.13) -- CAPITAL ERRANDS: MADAM SONG + VIOLET GOLD GOURD; INN 2F GANGS; MAOSHAN TALISMAN SHOP; BEGGAR'S "BUTTERFLY SPIRIT" RUMOUR
- s121 Dining Hall: Lady Liu "Some parts of the city are pretty rough. Don't go wandering wherever you please!" (t1627100); kitchen maid "*Sob*... so many bowls to wash..." (t1627230). Exit 2271 (592,696) (from (576,672) `se`) -> s118 Main Hall back corridor; hall front exit 2238 (1152,672): from (1136,648) `se` x2 -> s114 Front Courtyard; courtyard gate 2199 (1648,1256) `se` -> s100.
- s100 exit 1896 (736,432): enter from (704,448) `ne` -> **s137 Capital - Homes & Shops** (exit 2407 (560,600)). Madam Song 2408: husband, an antique dealer, went to Yangzhou last month (t1645527). `use 271 0` next to her: "Th-this... this is the Travel Pack my husband took when he left..." (t1645901); Li: "We found your husband's body as we passed through the valley." (t1645904); the Violet Gold Gourd, bought from a tomb robber, "a divine relic from ancient times", demons haunted the house, someone in Yangzhou offered a fortune (t1645932); [Obtained Violet Gold Gourd] (t1645941), [Learned Spirit Gourd Spell] (t1645944). Scholar 2409: "Ten years at the desk with no one to notice..." (t1645729). Shot s57_shops1.
- s100 doctors Zhang 1905 / Zhao 1906: "maybe it isn't an illness at all... poisoned by some strange sorcery" (t1646335); "seven days trying every method" (t1646365). Kneeling beggar 1900: gave a coin (10 Wen).
- s100 exit 1886 (1008,568) (`ne` from (992,592)) -> **s127 Capital - Inn & Pawnshop**: guests on Jinyuan's illness, "he wishes he were dead" (t1646462); Tavern Keeper 2300 wine 100 Wen (declined); Fortune Teller 2304 from Suzhou: "you said romance was in my stars" / "the young girl would meet a great ordeal" (t1646983-6992); Drunkards 2305/2306: Caiyi = runaway Princess Ningguo? / top courtesan of Luoyang's Yingchun Pavilion? (t1674926-947). Stairs 2298 (720,552): `ne` from (688,568) -> **s128 Inn 2F**; coming down lands (672,560) next to a drunk: step `se` at once or you bounce back up.
- s128: Flying Eagle Gang vs Giant Whale Gang (Zhao Dahai of Lake Tai) relatives-at-court bragging contest (t1673767-791); waitress "those people over there are all gangsters." (t1657354); Drinker 2318 "Drink today while there's wine today!" (t1674214); **Maoshan Taoist 2321 = talisman shop** (t1674270): Vajra 1300, Cleansing 120, Clear Mind 120, Celestial 500, Wind 1000, Thunder 1200, Water 1400, Fire 1600, Earth 1800.
  MISTAKE: dlgrec.py kept pressing `next` inside the shop (= confirm) and bought 28 extra Vajra Talismans (36400 Wen). Fixed in dlgrec (stops on shop mode).
- s100 south lane -> **s130 Yihong Pavilion** (Yueru: "It's not proper for a girl to go in and out of a place like this. I'll wait for you outside." t1722261); courtesan "no place for a broke kid like you" (t1722456); young man "To die beneath the peony is to be a ghost in bliss." (t1722491).
- s100 seated beggar 1901 (592,808): asked for half our money for a secret; I sent `no`, yet Yueru paid ($22967 -> $11483; lines t1722726-738 lost, check the replay). Secret: Caiyi gives off an intoxicating floral scent; Jinyuan weaker since the wedding; people say she's "a butterfly spirit from the mountains" sucking men's life essence; he saw her sneak out of the woods by the Liu garden's back gate with armfuls of strange flowers and herbs, "I even saw her eating flowers" (t1722738-750).
- Not found: pharmacy / weapon shop (s100 has only s137, s127, s130 and boats 1876-1878 (talk does nothing)). Red door house SW of s100 (girl 1916 inside) not reachable from the lanes I tried ((512..672, 944..1024) sw = wall).
- Stop: agent_play_ch3_s57_stop.json, s100 (624,1000). Saves s57a (s137 after the gourd). Replays ch3_s57a/b.repal (b = whole session). Shots s57_dining1-2, hall1-4, street1-5, shops1, inn1-2, inn2f, yihong1.

## Session 58 (2026-12-12 Sat, headless, fast, v0.6.13)
- s100 t1723917 Maid A-Ping stops us on Main Street: "Miss Lin, Young Master Li! Madam has urgent business and asks that you both return to the manor at once." Yueru: "Oh? What is it?" A-Ping: "It's... it's... Madam said you'll know when you get back." (t1723917-926)
- s118 t1725431-1725579 MAIN HALL: Lin Tiannan has come to the Capital. Yueru: "Father?! Wh-what are you doing here?" / "I'm not going back!" Tiannan knew she'd hide at Auntie Yun's ("whenever you did something wrong and feared a scolding, you'd run off and hide at Auntie Yun's"). Offer (t1725480): the tournament can still count "on one condition... Promise you'll never go looking for that Zhao Serpent Demon girl again". Li (t1725483): "..........Forgive me, sir, but I can't do that! By both heart and reason, I can't abandon Ling'er." Tiannan: "Then what do you take my daughter for?! ...Your sidekick?!" (t1725486). Private talk.
- s117 t1725676-1725695: Li: "a true man must have both love and loyalty in this world... If I abandoned her just to climb the social ladder, wouldn't that make me heartless, disloyal, and unfilial?!" (t1725685). Tiannan: "Draw your sword! Let's see whether you're truly a man, or just a scoundrel with a glib tongue." (t1725691) "...you'll withstand the Lin family's Seven-Sword Qi! If you can beat me, I'll never meddle in your affairs again." (t1725694) -> BATTLE Li vs Lin Tiannan.
- DUEL vs Lin Tiannan (enemy 127, s117 "Black Spider Forest - Entrance", Li SOLO, no flee): LOST 5 times (all retried in-game; retry = back to s114 at the hall door, before the cutscene, bag restored each time).
  His barks: "Good! Second strike!" (t1725835), "Here it comes!" (t1725957), "Final move—watch closely!" (t1726113); same each run. Sleeping Incense: "Attack ineffective." (t1729380).
  He hits ~145/turn with a DEF buff (True Qi Shield 310 or Vajra Talisman 63), ~290 without; later turns sometimes 250-310 even with it. Vital Restoration (299, 500 HP, 40 MP) only keeps pace.
  Tried: (1) buffs + melee + heals, MP ran out ~35 rounds; (2) Vajra + bravery + Sleeping Incense + melee; (3) Vajra + Heaven's Blade 348 x6 + Jade Dew + pills + pork; (4) all throwables (Jade Blood Silkworm, Demon-Eating Bug, Pit Viper Venom, Red Scorpion Powder, 2 Sleeve Daggers, Thunder/Fire talismans) before heals; (5) same as 3, ~55 rounds, ran out of pork. Never saw him falter (fair mode hides HP).
  Fights 4 and 5 were forced: after a retry the party stands on/next to door 2198 (s114 (1248,1040)); "se" from (1232,1032) and "nw" from the door cell both re-entered the hall cutscene. Safe: from (1232,1032) go `nw 1` then `sw 2`.
- Inn s127 = "Capital - Inn & Pawnshop", but no pawnshop counter found inside (waiter 2299 "private seats are upstairs", tavern keeper 2300 sells wine 100 Wen (said No), attendant 2301 complains about pay).

## Session 59 (2026-12-12 Sat, headless, fast, v0.6.13) -- DUEL #6 + THE "NO" EXPERIMENT (老邢 approved)
- Cutscene replayed in full (dlgrec): s118 t1739515-1739663, s117 t1739760-1739779. New lines vs s58: Tiannan "I came to find my daughter. Is that wrong?" (t1739518); Yueru "One minute Father's scheming every way he can to force me to marry, and the next he wants to drive Brother Xiaoyao away." (t1739527); Lady Liu "Brother Lin, Yueru isn't a child anymore. She has her own mind." (t1739542); Tiannan "How could I let my own daughter roam about with a man, carrying on out there?!" (t1739614); s117 Tiannan "do you resent me for breaking off the engagement on my own back then?" (t1739760); Li "I wouldn't dare, sir. You're Yueru's father..." (t1739763); "But if you turn out to be a cowardly rat, I'll cut you down on the spot before you ruin my daughter's life!" (t1739778); "Show me your true skill! Otherwise... don't blame me if you die on my blade!" (t1739779).
- Duel try 6 (Li solo): True Qi Shield, then DEFEND x8 to test "won't give half a step / withstand the Seven-Sword Qi" (maybe a survive-it fight). Damage per turn (HP readings): shield + defend 12/31/20/58/39, then 72/72/72 after "Final move—watch closely!" (t1740071); defend without shield 144; no shield, no defend ~290 (right after Vital Restoration); shield, no defend 96-144. The fight did NOT end after the final move or after ~9 defended turns. Then Vital Restoration / shield / Celestial Battle Qi / Heaven's Blade: Li fell at t1740492. (猜测: defend + shield is the cheapest way to stall him; it didn't end the fight within ~12 turns.)
- Retry prompt (t1740492): "Victory and defeat are all part of a warrior's life. Please try again, great hero!" / "Retry from just before this battle?" -> answered **No** (老邢's experiment) -> **TITLE SCREEN** (New Story / Continue / Options). 已验证: the duel is not a scripted loss; losing = game over. Shots s59_retry_prompt.png, s59_title.png.
- Loaded agent_play_ch3_s58_stop.json (approved for this). Game in s114 (1184,1040), full HP/MP. The duel ticks (t1739779-1740492) were not exported before the title screen: lost (no auto replay, HclX/RePal#37); ch3_s59a.repal ends at t1739456 (before the cutscene).

## Session 60 (2026-12-12 Sat, headless, fast, v0.6.13) -- LIN TIANNAN DUEL LOG
- s114 is a trap pocket (已验证 s60): the party stands on the hall ROOF (shot s60_door.png); `se` from (1184,1024) and `se` from the retry spot (1216,1040) both entered s118 -> cutscene -> duel. No way to the gate, shops or the back gate before the duel: grinding/shopping is impossible, the duel must be won as we are.
- Battle `look` has `battle.feed` with every action + damage value: tools/duel.py logs it per turn to tools/maps/duel_s60.jsonl.
- Try 7 (s60 #1, measuring, LOST at turn 8: my fixed action list skipped heals). Vajra T1, then attack x2, Flying Sword x2, Exorcist x2, Celestial Battle Qi.
  Our damage: attack 160/175, Flying Sword 345 (10 MP) 144/146, Exorcist Talisman 349 (18 MP) 210/204. Dealt 1039 total.
  His fixed opening (protect on): T1 ? -12, T2 Sword-Qi Finger -19 ("Good! Second strike!"), T3 Crescent Slash -53, T4 Sword-Qi Slash -40 ("Here it comes!"), T5 Army Sweeper -145, T6 Annihilation Strike -98, T7 Dragon Slayer -96 ("Final move—watch closely!"), T8 killed me from 99 HP (protect had just run out).
- Plan for try 8: never let HP drop below 330 (heal 299 first), Vajra whenever protect <=1 turn left (free), else plain attack (free, ~165) to save MP for heals; Jade Dew at MP<60. Expect ~100/turn under protect, so one 40-MP heal per ~4 turns -> ~37 heals from the MP pool (397 + Dew 700 + pills 150 + pork 270) = ~150 turns. Watch for his damage rising after the Final move.
- Try 8 (s60 #2, LOST at turn 55; full log maps/duel_s60.jsonl). Dealt **5338** (his HP lower bound), took 7034. His pattern (protect on): T1 -12, T2 Sword-Qi Finger 19, T3 Crescent Slash 53, T4 Sword-Qi Slash 27, T5 Army Sweeper 97, T6 Annihilation Strike 65, T7 "Final move" -> **Dragon Slayer EVERY turn after that**, 96/97 or 144/146 under protect (random), 289/291 without. No buffs, no defends, no other moves in 48 turns.
  Our plain attack: 160-177, crits 344-534 and one 990 (16 attacks = 5338, avg ~330!). Why it failed: the heal rule (299 at HP<330) healed every other turn from ~320 to the 562 cap, so each 40-MP heal gave only ~240 HP; only 16 of 55 turns were attacks. MP ran out at T44, and at T52 protect lapsed (heal took priority over Vajra) -> three 290 hits -> dead.
- Plan for try 9: the order is my action THEN his hit, and his max protected hit is 146. So: attack while HP > 155; heal 299 only at HP <= 155 (gains ~410-500 instead of ~240); Vajra exactly when protect is gone (it protects that same turn); if protect is gone and HP <= 300, heal first (an unprotected 291 can't kill after a heal). MP items (pill/Dew) only at MP < 40 and HP > 155. Celestial Battle Qi 311 (13 MP) every 7 turns to test the attack boost. Budget ~900 MP = ~22 heals -> ~40+ attacks -> ~10k damage expected.
- Try 9 (s60 #3) **WON at turn 43** (t18533). 19 attacks dealt **10223** (so his HP is 9707-10223), he dealt 5255 in 42 hits. Actions: attack x19, Vital Restoration 299 x11, Celestial Battle Qi 311 x6, Vajra x6, Jade Dew x1; pills/pork untouched.
  Plan check: the heal rule worked (heals at HP 30-176 gave +417..+500 each; closest call HP 30 at T38, never died). The surprise: **Celestial Battle Qi ("bravery") roughly TRIPLES the plain attack: 477-533 per hit (one crit 1028) vs 160-177 without**. That, not the heal timing alone, is what won it. s58's "bravery + melee" try ran out of MP because it healed at ~330.
  Lesson for later bosses: open with Vajra + Celestial Battle Qi 311 and keep both up; Li's plain attack under 311 beats every spell he has (Exorcist 207, Heaven's Blade).
- Victory (s117 t18562-18773): Tiannan "Sigh...! I truly have grown old." / "So be it... so be it... a daughter, once grown, belongs to someone else in the end." (t18720) / "Yueru was pampered from childhood and has never known hardship. I hope you'll take good care of her." (t18773). Li's max HP 562->574, MP 397->407 after the duel (still L27).
- Yueru (t18886-18927): "I'm grown up now. I should stand on my own." / "This way I can be with you." (t18915); Li: "I'm just a good-for-nothing drifter. Aren't you afraid we'll both end up begging for food?"; Yueru: "If that happens, I'll just chalk it up to my own bad luck!" (t18921); Li: "I'll take you traveling all over—we'll taste every delicacy under heaven and see every beautiful sight in the world." (t18924); Yueru: "Hehe... eat till we're old! Play till we're old!" (t18927)
- Caiyi pops out of the woods (t19055-19140): "Ah...!!"; picking flowers; "these woods... are full of poisonous spiders, and some of the plants are poisonous too." (t19134); "my husband is waiting for me to brew his medicine." Yueru (t19680): "she often goes into the woods to gather rare flowers and herbs."; Li: "No wonder she always has that intoxicating floral scent." (t19683)
- s117 cobweb 2232 (NE, before exit 2227 ne of (496,1688)): "A giant spider web blocks the entrance to the woods." (t19718). s117 SW exit 2228 (160,1920) (zigzag sw/se from (160,1856)) -> s108 Peony Garden (1104,1080): the manor's back gate.
- s124 chamber (entering triggers it, t21757-22652): Caiyi "please drink this medicine"; Jinyuan: "The medicine you give me every day isn't meant to cure me at all—it's a knockout drug, isn't it?!" (t21872); "Every night while I'm out cold, where do you go?" (t21885); "Since our wedding, you've never once shared my bed." (t21891); her Suzhou story "made it all up!" (t21897); Caiyi: "Just three more days... finish these last three days of medicine, and you'll be completely cured." (t21900); Jinyuan "I'm going to tell my parents!" (t21909); "Wh-what are you going to do?!" (t21927); Caiyi: "Forgive me, husband... I have no choice but to do this." (t22024); cutscene; Yueru "......" / "How could this happen?!" (t22652). What Caiyi did is not visible in text mode: render t21927-22652 to see.
- Stop: agent_play_ch3_s60_stop.json, s124 (800,608), explore; Jinyuan 2285 ("man lying under teal quilt") on the bed ne14. Saves s60a (s114 roof, before), s60b (s114 retry spot), s60c (s117 after the win). Replays ch3_s60a-g.repal (g = whole session; f ends at the victory screen). Shots s60_yard1, s60_door (roof pocket), s60_victory, s60_forest1, s60_chamber.

## Session 61 (2026-12-12 Sat, headless, fast, v0.6.13)
- What Caiyi did in s124 (已验证: frames rendered from ch3_s60g.repal t21900-22700, stride 30; shots s61_caiyi_mist*.png, s61_caiyi_leaves.png, s61_party_emerges.png):
  her last line (zh-Hant frame) 「相公……請您相信妾身妾身做的任何事，都是為了您」; then a **purple puff/mist shoots from her hand into Jinyuan's face** (~t21960), he falls back limp on the pillow,
  she bends over him and tucks him in under the teal quilt (~t22020-22080), stands a moment, then **walks out of the room alone** across the carpet to the SW (~t22170-22260). Scene pans to the folding screen by the wall where Li + Yueru were hiding (a head peeks over the screen); Yueru 「……」 x4, then they step out (~t22560) -> "How could this happen?!" (t22652).
  So: she knocked him out with some magic (or the drug as a mist), not killed him; she sneaks out at night, probably to Black Spider Forest.
- Render tip: `--replay-export-video` does NOT download packs; scenes whose pack isn't cached render WITHOUT sprites (empty room). Fixed by fetching the 13 missing packs listed in assets_cache/packs/pack-manifest.json (packs-v9, sha-verified) into the AI profile's cache.
- s124->s125 (talk to Jinyuan 2285, t22707-23020): Jinyuan "It was all fake! I'm with her day and night. The way she acts—there's nothing normal about it!" / Yueru "Brother Liu, calm down..." / Jinyuan "Right, I'll go talk it over with my parents!" (t22740) / Li "Wait! Brother Liu..." / "Yueru, let's follow him!" (t23020).
- Route out: s125 exit 2289 (848,728) `se` -> s123; s122 lower floor: s123 arrival (576,560) -> reversed s56 path -> (896,608), sw 10, ne 4 to (800,656), `se` x2 -> exit 2275 -> s108 (864,1104).
- s108 garden story (walking toward 2073, at (672,1456), t27022-27753): Lady Liu "Jinyuan, how can you come out in this wind? Where's Caiyi?"; Jinyuan "Mother, you have to save me! Caiyi... she wants to kill me!" (t27031); "Caiyi... she... she's a demon! She uses dark magic. She wants me dead!" (t27037); Lady Liu thinks he's muddled, offers lotus seed and bird's nest soup; Jinyuan "I won't take that medicine—I'll die!"; Maid A-Xiang: "We could ask a [Taoist priest] to perform a ritual to calm the young master's fright." (t27058); Lady Liu "Take the young master to my room first." (t27114); after: "with the master away, I really don't know what to do." / "Yueru, young master Li... you two have seen much of the world. Could you help me decide what to do about this?" (t27750); Yueru "We'll definitely help you." (t27753).
- s117 cobweb 2232 still blocks (t29492). s117 has NO exit to s114 now (the s60 "@336,1784" was the scripted cutscene move). Route to the Capital: s108 2073 (672,1888) `se` -> s116 (704,1472); zigzag bridge sw/se -> 2225 -> s115 (256,768); corridor se to (560,904), nw/ne through the moon gate, then goalwalk -> 2211 (1072,952) `se` -> s118 (736,528); 2238 -> s114; 2199 -> s100.
- s128 Maoshan Taoist 2321 (t32493-32508): "Looking for me to perform a ritual? Then you've come to the right man!"; "No demon, monster, ghost, or evil spirit can hide from me!"; master "Taiyi Immortal" vs "the Ghost Hag of Mount Yin"; Yueru asks him to calm the Minister's son's fright; Taoist "Oh... the Minister's son, is it? Then the price will be a bit higher..." / "for poor folks... fifty percent off—it's charity" / "Fifteen thousand—and not a coin less!" (t32508). We had 13983: Yes -> "Come back once you've scraped together the money!" (t34011), no money taken.
- Money hunt (need 1017 more): s127 "Inn & Pawnshop" has NO pawnshop counter (tavern keeper 2300 wine 100 Wen, waiter 2301 "the pay's a pittance", waiter 2299 "private seats are upstairs"); the engine's `help sell` says sell works only at a Pawnshop (ui_view pawnshop). s137 Homes & Shops = Madam Song's house only (+ Scholar 2409 "Ten years at the desk with no one to notice..." t37447). s118 Main Hall: the area near 2236 (608,544) is a library (maid 2240 "Good day, Miss Lin, young master Li."); exit 2237 (1024,384) still unvisited (goalwalk kept leaving via the front door).
- Tool lessons s61: goalwalk.py's 1-cell AVOID doesn't stop it walking through exits (stairs/doors fire on wider zones); use single steps near exits. A multi-step `se 4` right after arriving on the inn stairs went back UP; single steps worked. Images cost ~3-4k context each: this session hit 160k mainly on shots/frame grids.
- Stop: agent_play_ch3_s61_stop.json, s114 Front Courtyard (1328,1080), explore. Saves s61a (s108 after the Lady Liu scene), s61b (s127 inn before the Taoist "Yes"). Replays ch3_s61a/b.repal (b = whole session). Shots s61_caiyi_mist(.png/_crop), s61_caiyi_leaves, s61_party_emerges, s61_inn.

## Session 62 (2026-12-12 Sat, headless, fast, v0.6.13) -- MONEY HUNT: TALISMAN PAPER, A HIDDEN-WEAPON SHOP, STILL 1017 SHORT
- s118 Main Hall has two strips: the FRONT strip (front door side, chairs + painting wall; dead-ends sw at (864,512) and ne at (1120,384)) and the BACK strip behind the painting wall (reached from the s115 side, arrival (704,512); also connected to the front via goalwalk). Exit 2237 = staircase UP behind the wall: along the back strip ne, from (896,432) ne to (976,392), next `ne` fired it -> **s119 Minister's Manor - West Wing Storehouse** (704,512). Stairs back down 2249 (672,528): from (704,512) `sw`.
- s119: chest 2263 (560,552) -> **[Obtained Talisman Paper]** (#82 key item, "A sheet of yellowed, blank talisman paper.") + Heavenly Jade Dew. Jinyuan asleep in bed 2250 (no talk). Maid A-Ping: "Madam's orders... no one is to disturb the young master." (s119 t43320); Maid A-Xiang: "I don't know what happened, but the young master suddenly fell into a deep sleep again." (s119 t43345).
- s118 exit 2236 (672,496) -> s115 (1024,928) (twin of 2211).
- s100 -> **s136 Capital - Residence** (family; Woman "Dear, come eat! The food's getting cold." t49243; Child "Yay! Dinner time at last!" t49244). s136 door 2403 -> s100 (1312,1216) = exit 1898 (1264,1192) on the lower street.
- s100 lower street (below the SW wall, a closed diamond x272..896, y960..1272 plus the lane to s136 and a walkway to the south canal): **seated girl 1916 (352,1008) = hidden-weapon shop** (Silver Needle 500, Bone-Piercing Nail 1100, Sleeve Dagger 600, Thunderfire Orb 1500, Venom Dragon Sand 1200, Star-Draining Claw 1500, Shadowless Needle 2000, ...). Not a pawnshop: `help sell` = pawnshop only. Rowboat 1880 (1616,1560) seen, not reached. Shot s62_s100d.png (shop list).
- s108 Jinyuan's parlor door 2072 now refuses entry (steps nw blocked at (832..848,1112..1120)). Lady Liu not in the south garden.
- s128 Taoist again (t123361): "Fifteen thousand—and not a coin less!" Yes/No; `use 82` (Talisman Paper) -> "cannot use item #82"; answered `no` -> nothing, $13983 kept. Inn 2F: sword on the ground 2319 = nothing on search; man 2320 no talk.
- Tool lessons s62: `choose 1` does not answer a Yes/No prompt: send `yes`/`no`. goalwalk said "exhausted" at once on the s100 lower street and twice led onto wall tops/ledges (s116 cloister wall top, (608,1152) pond rim): for long walks a scripted greedy walk with a seen-set and a y/x fence worked better. A 4x goalwalk loop overran the 120 s Bash timeout (keep loops under it).
- Stop: agent_play_ch3_s62_stop.json, s128 Inn 2F (944,1432) by the Taoist. Saves s62a (s108), s62b (s128 before the talk). Replays ch3_s62a/b/c.repal (c = whole session). Shots s62_s119 (storehouse), s62_s100d (weapon shop), s62_hall3 (hall stair wall).

## Session 63 (2026-12-12 Sat, headless, fast, v0.6.13) -- CAPITAL SWEEP: BLACKSMITH, APOTHECARY, BATHHOUSE, YIHONG ROOMS; STILL NO PAWNSHOP, STILL 1017 SHORT
- s100 exit **1897 (1440,816)** on the east street -> **s135 Capital - Blacksmith** (exit 2398 (352,496)). Shopkeeper 2399: "Welcome! We've got the finest blacksmiths in the Capital..." (s135 t125740). Buy-only: Golden Boy Sword 12000, Jade Maiden Sword 12000, Longquan Sword 9000, Golden Serpent Whip 10100, Refined Iron Armor 9900, Gold-Thread Jade Suit 12000. Customers: "all name and no substance" (t125770), "something else expensive!" (t125825). Shot s63_smith.
- s100 east street runs se from the smithy to a dead end at (1760,1024), then sw along the canal to (1424,1192); from there `se` leads down to the canal bank: **seated man 1915 (~1600,1376) under a gourd sign = apothecary (buy-only)**: Nine-Node Calamus 330, Repel Incense 3000, Nine-Yin Powder 1100, Celestial Life Dew 5000, Soul-Ransom Lantern 1500, Jade Lotus Balm 1700, Wound Salve 280. Shot s63_s100g. Scholar 1908 / Beauty 1909: tea invitation (t126308-317). Rowboats 1879/1880: talk/search = nothing.
- s100 exit **1894 (~1248,1424)** -> **s129 Capital - Bathhouse** (exit 2322 -> s100 (1184,1440), a small walled plaza; the canal walkway connects to it). Guest B: "It's all the young Madam Liu's fault!" / her husband delivered two ginseng roots to the Liu residence, met the young madam, came home muttering "So fragrant... so fragrant..." (s129 t127746-752); Owner: flower-essence baths, "you'll have men swooning just like the young Lady Liu does!" (t127811). Caiyi's scent again.
- s130 Yihong exit 2337 (736,1008) (Li alone) -> **s131 Yihong Pavilion Hall** (816,920): Madam 2368 "Would you like a girl? Only 2,000 Wen a visit..." (s131 t167319), `no` -> "Then what are you here for... a stroll down the street?!" (t167322). Rooms: 2361 -> s132 Room 1 ("Hey! You can't just barge in here!" t167470), 2362 -> s132 other end (Patron "You'll get a sty in your eye." t167852; Courtesan "Hello there, young master." t167862). No money, no story.
- s121 Dining Hall: empty (no Lady Liu). s127 guests 2302/2303 = the old "wishes he were dead" pair (t164646). Tavern Keeper 2300 = wine only. Manor-gate boats 1876/1877: empty, talk/search nothing. => No pawnshop and no boatman anywhere in the Capital (s100, s127-s137 all seen).
- Not done: s108 north/east (Lady Liu): got lost on the s116 cloister (zz/goalwalk walked onto the pond rim / wall line at (608,1152) and (704..784,1424..1464)); gave up for budget.
- Routes: inn 1F stairs: arrival (672,560); `se`/`ne` both go back UP. Use goalwalk 736 672 127 with AVOID="688,552;704,552;720,552;704,544" to get off them. s100: from the inn door, `BOX=450,560,1120,1100` goalwalk 944 1010 reaches the Yihong front; then se x3, ne x3 enters s130. Lower street (1168,1272) -> goalwalk 1380 860 reached the smithy street directly.
- Tool lessons s63: replay-export/save take RELATIVE names over TCP (absolute = path_forbidden). goalwalk without BOX walks into any door on the way (smithy, bathhouse x3, manor). Context: ~150k, mostly walking calls.
- Stop: agent_play_ch3_s63_stop.json, s100 manor-gate boat landing (352,416). Save s63a (s132 Yihong room). Replays ch3_s63a/b.repal (b = whole session).

## s64 (2026-12-13)
- Walked s100 -> manor gate 1885 -> s114 -> hall door 2198 -> s118 -> s115 (via goalwalk to 2236) -> s116 -> s108 (no goto except the 1-step gate). s108 has NO Lady Liu; new exit 2071 (1168,1048) = back gate to s117 (arrive (240,1864)). s117 cobweb 2232: `use 82` "cannot use item #82"; search: "A giant spider web blocks the entrance to the woods." (s117, ticks ~118k). Saves s64a/s64_stop, replay ch3_s64.repal.
- Lesson: s116 zigzag goes south past y=1800; box dfs (TRYALL, step 1, 100 s, BOX 100+ px beyond) chained with seenwalk found it in 5 hops. goalwalk with python -I misbehaves; "exhausted" = box explored.

## s65 (2026-12-15)
- Cobweb s117 2232: fire talisman #70 / other items "cannot use item" in the field; search = "A giant spider web blocks the entrance to the woods."
- Lady Liu is the girl in pink-red dress 2078 in s108 (talk gave 30000 Wen, tick ~3268, line swallowed). Taoist 15000 "Deal!" (s128 t9643). s119/s126 t9662-10617: diagnosis "witch-poison, Gu + curse ... only the caster can lift it"; unknown second poison holds it; demon energy; spells fail; Taoist flees "Find yourself someone better!"; Yueru: "We paid a fortune in silver to hire THIS idiot?!" Li: "a truly powerful demon ... hiding right here in the Minister's Manor." (s126 t10614-10617)
- s108 t11788-12012: Yueru "Did something just fly past?!"; strong peony scent; "Mm... why... I feel so drowsy"; Li "Hold your breath for now. We need to get out of here, fast!"

## s66 (2026-12-15)
- s119 after the scent: Yueru "Auntie Yun... Auntie Yun!" (s119 t22643); maids/Jinyuan/Auntie Yun all unconscious ("This person is fast asleep..."). s124 chamber empty, s121 empty, web s117 still shut (search: "A giant spider web blocks the entrance to the woods."). No story event fired.

- s67 (2026-12-15): inn s127/s128 has no lodging/rest (keeper 2300 wine only); s108 garden fully walked, no Lady Liu 2078 (she gave 30000 once in s65); s100 Doctor Zhao 1906 (t59336) "Now my brother and I can't show our faces in the Capital anymore. We plan to leave for home tomorrow." Doctor Zhang 1905 (t59373) "All I can say is, it's beyond what any physician can do... we may have to find another way." Beggar 1900 yes = -10 Wen, nothing. s128 Young Girl 2317 "How scary... those people over there are all gangsters." (t57913). Web s117 still shut. Stop: agent_play_ch3_s67_stop.json, replay ch3_s67.repal. Tool: tools/npcsweep.py.

## s68 (2026-12-16)
- s100 gate guard 1888: "That Maoshan Taoist who came in earlier just ran out in a panic." (s100 t64434); guard 1887: "Which way is the wind blowing today? You can smell the peonies from the courtyard all the way out at the front gate." / "I've worked here a long time, and this is the first time I've ever seen that." (s100 t64451).
- s114 soldiers 2200-2203 are beyond exit 2199 (unreachable scenery). s114 sleepers 2208/2209 "unconscious girl in red-white dress" by hall door 2198: "This person is fast asleep...". s118 front: sleeper 2246 (purple-white). Nothing moved. Untried: s122 exits 2276/2277 (graph UNEXPLORED), s111 temple.
- Stop: agent_play_ch3_s68_stop.json, s116 (1840,1656). Replay ch3_s68.repal.

## Session 69 (2026-12-16, headless, fast)
- NOTE FOR THE BLOG: after 4 stuck sessions (s65-s68) 老邢 allowed ONE walkthrough lookup (done by the main agent, original-game steps: Drunken Sword Immortal in the canal west of the manor; candles/talisman/incense/wine; ritual; garden; Caiyi fight; Black Spider Forest). This session follows those steps up to the forest entry; blind again after that.
- s100: from the manor gate walk sw along the wall to (272,376): a man "collapsed on ground" 1913 (320,448) lies IN THE CANAL below the wall (shot s69_s100b). `talk 1913` -> "Someone is floating in the canal. Pull him out?" Yes (t85937).
- Drunken Sword Immortal (s100 t86009-86271): "Yaaawn... What a nice, long nap!" / Young Boy "Aaah! The dead man talks!" (t86012) / Li "M-Master!!!" (t86152) / DSI "Cut the mushy stuff! Who's your master? I only taught you one sword move to pay you back for a jug of wine. I, the Drunken Sword Immortal, never take disciples!" (t86186) / Li "A teacher for a day is a father for life." (t86189) / DSI: the tavern owner tossed him in the river; "I drank up all the tavern's aged homebrewed Shaoxing and had no money to pay them, so I'd say we're even." (t86204) / Yueru "you learned your swordplay from... this weird old man?!" (t86207) / DSI "what a strange floral scent... Ugh! What a heavy demonic aura!" (t86253) / "I could tell with my belly button that this mansion is under a spell!" (t86259) / "I'll set up an altar and perform a ritual to break the demon's illusion and force it to show its true form." / "Go fetch me a few things: [Candle], [Talisman Paper], [Sandalwood Incense]... and while you're at it, bring me a jug of fine [Wine]." (t86271)
- s127 Tavern Keeper 2300: "Care for some wine, young master? A hundred Wen a jug..." Yes -> "Thank you for your custom!" (t86743-86749): Rice Wine #86 (now x2). DSI re-talk: "Candle, Talisman Paper, Sandalwood Incense, and a jug of wine." (s100 t87337)
- s119 (hall 2F, stairs 2237): the bedroom SE part: chest 2264 (944,616) -> [Obtained 3000 Wen] (search only works adjacent, from (928,624)). Altar room (red carpet, altar with candles, reached from the room's south part, NOT from the partition's west side): chest 2262 (496,776), search from (512,784) -> [Obtained Sandalwood Incense and a Candle] (t90228). Save s69a.
- Back to DSI 1914 (s100) with all four: "Excellent! Got everything. Now let me show you kids my long-sealed secret technique—the Drunken Immortal's Demon-Sealing Art!" (t91348) -> s115 Inner Corridor bridge: altar table with food/candles (shot s69_s115). Talk 2221: DSI "Ahh... this wine's got a kick..." (t91633) / "I'm starting the spell! Until I'm done, the two of you must not go more than seven paces from me." / "Whatever happens, do not act rashly." (t91788) / "Hah!" -> long cutscene -> Li "M-Master?!" (t92871) / "Zzz... Zzz..." / Yueru "He's... asleep?!" / "What a joke! Just another charlatan playing at magic!" (t92944) / Li "No, Master really is very powerful." / Yueru "Maybe he drank too much, right?" (t92950) / Li "Yueru! Wait, where are you going?" / Yueru "To find the demon, of course! Or should we keep wasting time here?" (t93010). Party = Li alone.
- Following Yueru: s115 west exit 2210 -> s116 (1728,1776). goalwalk (BOX 600,1440,1850,1950) again went onto the wall top (1456,1544) (shot s69_s116). dfs (TRYALL, step 1) reached the zigzag bridge (736,1536) with exit 2224 "nw22", but nw is blocked on that bridge leg (800,1488); a second dfs (BOX 560,1380,1000,1700) walked OFF the bridge ONTO THE POND WATER (896,1424) (shot s69_s116c: Li standing among lily pads): s116 pond is walkable (map bug, 猜测 a collision bug worth a RePal issue). Stopped at (1024,1360) on the water for budget (ctx 127k). Saves s69b (s115 after the ritual, before following Yueru), s69_stop. Replays ch3_s69a (to the ritual), ch3_s69 (whole buffer).

## Session 70 (2026-12-16, headless) -- s116 pond detour failed
- Started on the s116 pond water (1024,1360). Manual single steps only. The water + railing-side cells + east corridor roof are one walkable layer; no step from it reaches the zigzag bridge deck or the ground (railings block sw/nw everywhere tried; east strip (1728..1840) is the corridor roof, sw 0). Shots s70_tmp1-4. s69's "bridge" cells (736,1536)/(800,1488) were water cells beside the railing. Map bug is HclX/RePal#97 (老邢 knows). Stopped for 老邢: collision fix or load s69b. Save agent_play_ch3_s70_stop.json, replay ch3_s70.repal.

## Session 71 (2026-12-16, headless, fast)
- Pond layer exit (RePal#97, cell found by 老邢 in map_107.bin): from (1824,1760) goalwalk to (1344,1792), then sw (1328,1800), sw (1312,1808), se (1328,1816) [walk ne0 sw0 se2], **se 1 -> (1344,1824) = bridge deck** (shot s71_bridge: Li between the railings). Saved s71_bridge. So the trap is two-way through that one cell: nw from (1344,1824) drops onto the pond, se from (1328,1816) climbs back.
- s116 bridge route (single steps, every step looked): (1344,1824) sw x5 -> (1264,1864); nw x24 -> (640,1552) (passes (1024,1744), (816,1640), (720,1592)); ne x7 -> (752,1496); nw x7 -> (640,1440); nw -> exit 2224 -> s108 (608,1856).
- s108: `talk 2088` (blue butterfly in the bed) auto-walked Li a few cells and did nothing. Path nw along the bed to (448,1776), ne 7 through a gap; then goalwalk toward the back gate (it first walked out via 2073 into s116 (672,1456): walked back nw x3). Near (688,1480) the scene fires (events: 2085 girl with giant butterfly wings, 2086 Jinyuan face-down, 2087 Yueru with sword):
  Caiyi "Young Master Li... you..." (s108 t118297) / Yueru "Brother Li, perfect timing! She dragged Liu Jinyuan off to hide in the flowers, but I found her! Let's take this witch down together!" (t118300) / Caiyi "No... My husband didn't take his medicine today, and his condition worsened. I had to bring him here to draw out the poison with the essence of a hundred flowers." (t118303) / Li "Sister-in-law... is a butterfly spirit!" (t118306) / Caiyi "You... you can see my true form?!" (t118309) / Yueru "Bare-skinned, with a huge pair of wings sticking out of your back—who couldn't see it?" (t118312) / Caiyi "You too... Could it be... my illusion has been broken!" (t118392) / Yueru "Let Brother Liu go right now! Or don't blame me for getting rough!" (t118395) / Caiyi "No... I can't! If I stop now, all my efforts will be wasted!" (t118398) / Yueru "You still think you can fool us with lines like that? Do we look like three-year-olds?" (t118398) / Caiyi "Please... believe me! Young Master Liu... Young Master Liu is dying!" (t118399) / Yueru "It's obviously you, demon, trying to kill him! And now you want to play the good guy?" (t118399)
- STORY FIGHT Butterfly Caiyi (enemy 71, can_flee false). Replay exported just before (ch3_s71b, t117871). R1 Yueru Vajra (item 63) on self, Li Celestial Battle Qi 311 (Li's spell; Yueru "has not learned #311"). Mid-fight lines: Caiyi "You've got it wrong! My husband was struck by Soul-Binding Silk. I'm doing this to save him!" (t118433) / Yueru "If you want to hurt anyone, you'll have to get through me first!" (t118433) / Caiyi "Forgive me... since none of you will believe me, I have no choice but to fight." (t118560). R2-R3 Yueru Solitary Sun Finger 340 + Li attack; she hit ~60 Yueru / ~120 Li per round. R4 Vajra on Li + Li Qi Heal: the fight ended (story), back to explore at t119323 with both at full HP, Caiyi and Jinyuan gone, Yueru back in the party. The closing lines (t~118600-119323) were NOT captured (bt.py/dlgrec missed them): get them from replay ch3_s71c.
- s108 exit 2071 -> s117 (256,1872); web is now event 2235 "large cobweb" (528,1688) (old 2232 gone); ne steps from (480,1712) walked through -> exit 2227 -> **s139 Black Spider Forest (512,1792)** (new scene; exit 2420 sw14). Saved s71_forest. Walkthrough part ends here: blind from now.
- Stop: agent_play_ch3_s71_forest.json. Replays ch3_s71a/b/c, ch3_s71 (whole). Shots s71_bridge, s71_forest.

## s72 (2026-12-16)
- s139 Black Spider Forest: long diagonal path; trash = Small Spider, Rainbow Spider, Giant Flea, Sapling Fiend. Chests: Wasp Nest, Soul-Binding Silk, Serenity Incense (one empty). Boss cutscene s139 t182038-182084: "Yueru, look out!" / Black Spider: "Chk-chk! Trespassers die!" -> Black Spider Fiend (enemy 99, no flee). Stopped at battle start (ch3_s72b.repal).

## Session 73 (2026-12-16, headless, fast) -- two spiders, Caiyi's sacrifice, Mount Shu
- FIGHT Black Spider Fiend (enemy 99, s139, no flee): WON 1st try, 14 rounds. Open Vajra (Yueru) + Celestial Battle Qi 311 (Li). His pattern: Five Thunders on both (~62 Yueru / ~41-62 Li under Vajra) most rounds, sometimes a 2-hit melee with poison (Yueru poisoned once, Calamus). Our dmg: Yueru melee 79 (crit 237), Li under 311 255-269 (crit 501-521). Total dealt 2758 = his HP (exact, he died on it). Log: tools/maps/duo_s73.jsonl.
- s139 after fight: walk nw/ne -> exit -> s138 "Black Spider Forest - Spider Demon Lair" (1536,1424). nw path -> cutscene (t183554):
  Poison Lady: "Did you really think your Hundred-Flower Immortal Brew could undo the Soul-Binding Silk I put in this man?!" (s138 t183620)
  Caiyi: "I... I'm willing... to trade my life... for his." (s138 t183629) / Spider Demon: "This time you came willingly, so I'll eat you first." (t183680) / Both in Unison: "Stop!!" (t183720) / Yueru: "Don't you dare touch a hair on my sister-in-law's head!" (t183773)
- FIGHT Six-Legged Spider (enemy 38, no flee): Raging Thunder every round, ~155 each, sometimes 310 on Li (2 hits). Li fell twice (Meng Po x2), Li's MP ran 362 -> 2; Yueru wasted turns attacking (duo.py bug, fixed). At T40 both under 60 HP, then "Booming Voice Above: Vile beast! Harm no one!" (t185632): the Drunken Sword Immortal ends it (猜测: scripted, at HP threshold or turn count). Dealt 6964. Log: maps/duo_s73_six.jsonl.
- GAP: lines t185632-186040 (the Immortal kills the spider) were not captured (tail cut). Read them from ch3_s73.repal.
- s140 (t186059-189137): Caiyi gives her thousand-year cultivation for Jinyuan; Immortal: "Even if you throw away a thousand years of cultivation like this, it will only buy him ten more years of life." (s140 t186341); Caiyi: "Please... never let my husband know about this." (t186394). Flashback s141: Jinyuan saves a butterfly from a web ("Don't be afraid! I'll save you." t187387). s143: wedding/medicine scene.
  Immortal (t189035): "The world has heartless people, yet a demon holds such deep love." Yueru (t189063): "Brother Li... if someday the same thing happened to me, would you... would you sacrifice yourself to save me?" Li: "Tsk! Don't say such unlucky things!" ... Li: "And what part of you is like a girl?" Yueru: "You! You ungrateful jerk!" (t189081)
  Immortal: "Back to Mount Shu for secluded training." / "He's my eldest senior brother!" (Sword Saint Dugu, t189128) -> "Close your eyes. I'm casting the spell!" (t189137)
- s155 Mount Shu - Mountain Gate & Snow Peak (t189201): "that's our sect's Immortal Flight" (t189339). Yueru: "If you become a Taoist, I'll shave your head bald first!" (t189487). Immortal: "don't call me Master in front of my senior brother" (t189637). Shot s73_mount_shu.png (蜀山 stele).
- s157 Front Hall Plaza (arrive (576,1664), exit 2746 back sw) -> (dfs, single steps) s159 Sword Sect Main Hall. Sword Saint offers discipleship; Li: "I'm a worldly man, and my heart isn't free of mortal desires." (s159 t191025); Immortal: "you've still got a pile of sweethearts to sort out, right?" (t191043). Talk to Sword Saint: "When did I ever save a young girl?" (t191059) -- so who took Ling'er? (lines before t190841 not captured; replay).

## Session 74 (headless, fast)
- s160 t194753-194799: Li finds Jade Buddha Pearl with Blue-Robe Disciple (string 2782); Little Shitou: "I heard the old man say he was going to lock my mistress in the Demon Lock Tower." "Anyone locked in the Demon Lock Tower never comes out alive!"
- s159 t223764-224044: Li argues with Sword Saint ("Evil demons belong in the Demon Lock Tower."); Li: "I didn't come here for a lecture! Let Ling'er out right now!!" Sword Saint: "no one who entered that tower has ever come back alive."
- s158 t224378-224384: Drunken Sword Immortal teaches Wine God Incantation (nine uses in a lifetime), Drunken Moonstep, Cloud-Step; gives Thunder Spirit Pearl, talismans, 2 Rice Wine. Yueru t224514: "Your business is my business."
- s161 Chain Bridge 1: dead-end ledge at (1120,528) (shot s74_bridge.png). New enemies: Drunken Arhat, General Ha, Thunder Imp, Greataxe Warrior, Gold-Hammer Warrior.
- Slip: used `goto 2760` once (6 steps) in s159 for the alchemy exit; exit-adjacent walk-in cells (e.g. plaza (1152,1344)) also trigger scene changes.

## Session 75 (s161 Chain Bridge 1)
- S74 stop ledge (1120,528) was only reachable by goto teleport; reloaded s74_tower and swept with TRYALL dfs. Chains A/B from the east platform edge end at cliff base (1472,896) and a 14-cell ring platform (~(1552,888)); both searched, nothing. Warrior 2802 (1632,784) on a NE plateau not connected. Bird 2796 never visible. Unfinished: see RESUME Session 75 block.

## Session 76 (2026-12-17, headless)
- s161 solved: upper chain on the platform's east side (1232,984)->(1248,976)->ne 16->(1504,848) NE platform -> ne 7 -> se 9 -> exit 2792 -> s162 Chain Bridge 2 (s161 t~0) -> exit 2804 -> s163 -> exit 2811 -> s146 Entry Hall Taiji Array.
- s146 (1232,520): "Hellwarden King: Who are you, and why have you come?" (replay ch3_s76b.repal, segment end). Stopped before the fight.

## Session 77 (2026-12-16, headless, fast)
- s146 t128316-128346 Hellwarden King dialog, no fight (full text: blog/dlg_s77a.txt). "I am one of the gods of heaven, sent down at the request of the human realm to help guard it..." / Li: "A friend of mine is trapped in the tower. It's because she'll only find death here that I have to save her." / "Only Mount Shu disciples are forbidden to enter... You may pass..."
- s165 Demon Lock Tower 1F: walled maze, green barred doors everywhere, monsters walk as map sprites (Chubby Fiend, Fox Spirit, Boar-Head Fiend NEW). 7 chests: 2x Sarira Relic (Max MP +3), Guanyin, Thunder, Fire Spirit Talisman, Soul-Reviving Incense. No stairs found after two full dfs sweeps (~20 min). Shots: shots/s77_hall.png (Taiji hall), shots/s77_door.png (brown door by chest 2848).
- Fail of the day: `talk` silently did nothing 3x (target hidden behind walls), and a stale seen_165.json made dfs say "done" in 0 s twice.

## Session 78 (s165 Demon Lock Tower 1F)
- Equipment: mirror/cloak no upgrade; Pearl #274 unequippable by Li/Yueru. Sarira x2, Trial Fruit used. Chests 2855 (Taoist Master Talisman), 2856 (Trial Fruit). Full dfs TRYALL done, no stairs; search-probe at ~350 wall cells found nothing (tick 402753 at stop).

## Session 79 (PLAYER-S79)
- 老邢's hint: the Taiji Array hall (s146) has story, deal with a character there. Entry to s165 1F from s146 is one-way: dfs TRYALL at the arrival finds no exit; Earth Spirit Pearl #267 in the tower says "No effect.". Need a load of s77_a/s76_c to revisit s146.

## Session 80 (PLAYER-S80)
- Used the approved load (老邢 OK): replay ch3_s79_end.repal exported, then loaded agent_play_ch3_s77_a.json (s146 after the Hellwarden dialog). `events` in s146 is EMPTY (the king 2481 is gone), `talk 2481` does nothing.
- dfs TRYALL BOX x700..1330 (step 2): only 77 cells; the west/terrace part of the hall is small and has no events. From (1328,424) `ne 3` -> (1376,400), `se 3` -> (1424,424): a big EAST region of s146 opens (walk ne9/se8/sw10 there), where dfs printed never-seen event 2479 @(1552,376) (maybe a character). The s165 exit fires near (1376,448); a dfs with BOX x0=1392 still walked into it (exits fire from neighbour cells, and no exit shows in s146 events). Back in s165 (1376,288), no way back without a load.
- LESSON: in s146 keep dfs BOX away from x 1344..1400, y 420..480; walk east manually from (1376,400) with `se`/`ne` single steps.
- S81 s146: taiji #1 (west) search + neighbours: nothing. Single-step route to the NE room (doorway (1344,464), zigzag nw/ne to (1328,424), ne4, se4) reached (1520,392); next ne onto taiji #2 (event 2479 ~(1552,376)) -> s165 1F (1440,288). Taiji #2 is the entry teleport into the tower (one-way). Saved agent_play_ch3_s81_a.json. Shots s81_t1 (taiji #1), s81_t3 (doorway, taiji #2 top right), s81_f1a (1F arrival, red pool).

## Session 82 (2026-12-17, headless, fast) -- Demon Lock Tower 1F
- NOTE FOR THE BLOG: walkthrough text 老邢 pasted, 2026-12-17 (he pasted it, the agent did not look it up). Tower part: (1) a demon locked in a jar (壶) on 1F: free it, beat it, then it opens the Bagua (八卦) gate to the NORTH; (2) next floor: a Pondering Ghost (沉思鬼) asks a question before the teleport point, ask the Book Immortal (书中仙) on the right for the answer; (3) top: find Ling'er, defeat the Hellwarden King (镇狱明王).
- s165 t38075-47237: opened 9 chests (Soul-Reviving Incense, Wind Spirit, Thunder, Guanyin, Sarira Relic, Fire Spirit, Earth Spirit, Taoist Master Talisman, Trial Fruit). Map monsters: talked Chubby Fiend 2823 (fight, respawns) and blue blob 2826 = 2x Conjoined Fiend (fight). 42-point sweep of all reachable 1F: only chests + wandering monsters, NO jar, no Bagua gate seen. Chest 2848 is inside a fully walled room (S77 got in only with goto pathing, 猜测). Shots: shots/s82_land.png (blood pool by arrival), s82_2848.png (walled chest room + brown door), s82_blob.png.
- Blog angle: even with the walkthrough in hand, the jar is nowhere on the floor we can walk; "the book says jar, the floor says no jar".

## Session 83 (2026-12-17, headless, fast) -- taiji hunt on 1F
- 老邢's key: taiji floor symbols are teleporters (not in events). Stitched a 1:1 mosaic of all reachable s165 1F (tools/mosaic.py, seen_165, 42 shots; shots/s83_mosaic165.png): no taiji anywhere on reachable floor (已验证 by eye on 4 full-res crops). The only unshot ground is behind walls (chest 2848 room, SE corner).
- s165 brown wooden door (~(448,248), corridor north of (432,328)): nw blocked from 3 cells; `search` there -> Boar-Head Fiend map monster caught us (won, 65 EXP). Door stays shut (shots/s83_d1b.png).
- Blood pool: walked the railing (1440,288)->(1104,312) with nw + search at every cell: nothing; ends at an open-chest nook (shots/s83_pool.png, s83_pool2.png).
- Teleporter network: s146 taiji #2 (2479) -> s165 (1440,288) one-way; s146 taiji #1: nothing; s165 1F: none reachable.

## Session 84 (2026-12-17, headless) -- the missing south of 1F
- 老邢 saw the 1F mosaic was incomplete. Cause: dfs step 2 + walkable hints skipped 1-cell links. mm_165 BFS frontier (cells with unmapped neighbours) at (288..416,1264) led into a new south area y1192..1952 (704 cells, chests 2851/2852, 5 more map monsters). Also walked into chest 2848's room from (752,824) se: Sarira Relic.
- Party sprite is hidden behind tall walls in many corridors (shots show no party): normal occlusion, not a bug.
- Shots: shots/s84_south_corridor.png, shots/s84_mosaic165_south.png.

## Session 85 (2026-12-17, headless, fast, v0.6.13) -- 1F SE HALL: TAIJI TELEPORTER -> TOWER 2F (s166)
- Chests: 2851 (1120,1856) Ginkgo Nut (blocked nw step + `search`); 2852 (752,1816) Wound Salve: its room is NOT reachable from the corridor NE of it (sw blocked along the whole wall), nav.py 720 1840 found the way in from the SW; 2849 (1664,1872) Vajra Talisman.
- Map monsters = fights: 2831 blue blob (Giant Hand + Haunted Brooms), 2829 (2x Weird Old Fiend), 2836 blob (Piggyback Fiend). No dialogue.
- Key: tools/mm_165.json stopped at y1264 (S84 never stitched the south), so mmp.py had no path. nav.py stitches as it walks; a frontier BFS on mm_165 then showed the east edge (1344,1792..1920) -> SE hall x1350..1700 y1500..1900.
- TAIJI: yin-yang floor disc in the SE hall, exit 2815 (1392,1528); step on it -> s166 Demon Lock Tower 2F (1024,720), railed platform in a blood pool (shots s85_d.png, s85_taiji_hd.png, s85_e.png).
- 2F first look: W (592,696), E (1392,696), SE (1536,912); objects 2880 (1224,652), flame 2886; new enemy Iron-Fork Oxhead (won).

## Session 86 (2026-12-17, headless, fast) -- Demon Lock Tower 2F swept, taiji -> 3F, Jiang Qing
- 2F objects 2880 / 2886 (blue flame) were map monsters: talk = fight, then the event is gone (已验证).
- nav.py fixes: blocked edges remembered (mm showed '.' across a wall: nav retried the same ne step until "stuck"; then a ping-pong between (592,1144)/(608,1136) for 150 s). Frontier loop (/tmp/s86/loop.sh: nav to nearest true-frontier cell, repeat) swept 2F to "no frontier".
- Chests 2F: Nuwa Stone, Dragon Saliva Herb, Immortal Peach, Soul-Reviving Incense, Guanyin Talisman, Jade Lotus Balm, Ginkgo Nut.
- Taiji #2: exit 2857 (976,1720) 2F far south -> s147 "Demon Lock Tower - 3F (Jiang Qing's Remains)" (1504,1152). shots/s86_taiji2f_hd.png, s86_3f_jiangqing_hd.png.
- Story (s147, talk 2483 seated skeleton, `talk` auto-skipped the first lines; text from pal.py output): [Obtained a Seven-Star Sword] / A corpse lets out a wail. / Li Xiaoyao: Wh-who's there?! / Ohh... Senior brother, I've failed you... / Restless Spirit: What! The living? How can the living come in here?! / Restless Spirit: You dare defy your sect's ban? I'll punish you in your master's place! (t~291696) -> fight.
- Old Swordsman (剑老头, can't flee): moves Demon-Bane Sword (73/108 both), Exorcist Talisman (95 one), Sword-Qi Finger (~32 both). Won first try: duo.py, Vital Restoration, Vajra x2, Celestial Battle Qi; dealt 3076 (HP lower bound), took 907. Li -> L30.
- After (s147): Jiang Wan'er: What do you think? (t292640) / Li: Your father... ah, I'm so sorry for offending his spirit... / Wan'er: For eighteen years, even after death, Father's soul couldn't free itself from guilt. I... should be thanking you... (t292646) / Yueru: You've... lived here for eighteen years? / Wan'er: My mother gave birth to me here... (t292652) / Wan'er: I'm half demon by blood... the other demons leave me alone. (t292658) / Wan'er: They all believe that devouring ninety-nine humans, or a thousand demons, will give them the power to escape this place... (t292658) / Li: Come with us... We came to save a friend. (t292667) / Wan'er: Escape? That's impossible. If anyone could get out, they'd have done it long ago. (t292670) / Wan'er: Farewell... (t292673)
- Lesson: talking to a story object can start a boss fight at once (no save-before possible after): save before talking to anything odd on a new floor.

## Session 87 (2026-12-17, headless, fast) -- 3F swept, taiji 3 -> 4F
- Equipped Jiang Qing's Seven-Star Sword #186 + Heavenly Master Robe #216 on Li (Li-only sword; robe Li/Ling'er). ATK 294->359, MAG 238->296, DEF 170->195.
- 3F (s147) is a wall maze around a blood pool with railed walkways. `talk 2503` kept stopping on the wrong side of a railing; nav.py to the chest's west neighbour (1488,856) worked.
- Loot: Ten-Mile Incense (2503), Mystic Gourd Pill "Spirit Gourd Elixir" in the pickup line (2504), Royal Jelly x3 (2501, 2502, 2499).
- Wandering skulls, green-faced flame ghosts, blue blobs = ordinary fights (Violet Beastman, Iron-Fork Oxhead, Giant Hand, Haunted Broom, Boar-Head Fiend, Chubby Fiend).
- Taiji 3: exit 2482 (1104,376) on the north landing; `ne` from (1072,392) -> s167 Demon Lock Tower 4F (832,704). No jar / Bagua gate / ghost+Book Immortal on 3F.
- New tool tools/frontier.py (the s84-s86 "/tmp frontier BFS", now kept).

## Session 88 (2026-12-17, headless, fast) -- 4F, Jar Demon (5F), taiji door -> 6F
- 4F (s167) is a wall maze with doors; chests 2949 Repel Incense, 2951 Sleeve Dart. The frontier loop walked into exit 2904 (688,520) -> s148 "5F (Jar Demon)". Chest 2954 (320,624) on 4F left unopened.
- 5F: auto-fight (PAL_FIGHT=1) lost Fox Spirit + Xingtian; "Victory and defeat are all part of a warrior's life. Please try again, great hero!" -> Retry -> won with duo.py.
- Jar 2511 (864,1440): "Jar Demon: Let... me... out!" (s148 t410070), "Lin Yueru: Brother Li, should we let him out?" Yes.
- "Heavenly Demon King: Are you the ones who let me out? Hmm... I ought to repay you." (t410092) "...And my repayment is to eat you, so you become part of me!" (t410098) "Lin Yueru: You rotten demon, repaying kindness with treachery!" (t410099)
- Fight: Heavenly Demon King, Hellfire 150/300 single target every turn. Li KO at the end, no Meng Po. Scripted stop at T78; dealt 7573 (HP lower bound), took 12142.
- "Li Xiaoyao: Wait, hear me out first!" (t413670) ... "By human rules, we don't have to fight to the death. All the one who was saved has to do is one honorable favor for the one who saved him." (t413697) "Li Xiaoyao (thinking): Ha! Perfect. Demons really are simple-minded." (t413703) "Heavenly Demon King: Easy. Head northwest and wait for me by a bronze door." (t413709)
- Red taiji door 2506 (368,600): "Heavenly Demon King: Let me handle this!" (t416167) "[Hyaaah... Haaah!]" "Until we meet again!" (t416527). Door opens; exit 2505 -> s154 6F (Pondering Ghost & Book Immortal).
- 6F: chest 2610 Ten-Mile Incense. duo.py got NOBUFF=1 (it had spent all 12 Vajra on map monsters).

## Session 89 (2026-12-17, headless) -- 6F, the Pondering Ghost
- 6F (s154) is a wall maze with green doors; nav hops jumped across the map (猜测: the doors teleport). Exit 2577 back to 5F sits ~64 px from the arrival spot and swallowed nav 4 times.
- nav.py's built-in auto-fight used 2 Soul-Reviving Incense on map trash and lost one fight to a Sickle Weasel (Retry, then duo.py won easily). nav now stops on battles.
- Pensive Ghost 2582 at (1072,1080), next to floor taiji 2578. Full dialogue: blog/dlg_s89_ghost.txt (s154 t446959-447019). Key lines:
  - s154 t446974 Pensive Ghost: "should I step off with my left foot first... or my right?"
  - s154 t446986 Pensive Ghost: "I've been pondering this for five hundred years and still can't work it out!"
  - s154 t446998 Pensive Ghost: "Why must two feet be divided into left and right, first and second? Why?"
  - s154 t447006 Pensive Ghost: "Cut me down? I haven't cut you down, so why would you cut me down?"
  - s154 t447019 Li: "A dumb question like this can't stump us. Besides, we promised to help him first."
- Shots: shots/s89_ghost_hd.png (ghost + taiji), shots/s89_e.png.

## Session 90 (2026-12-17, headless) -- 6F sweep, no Book Immortal yet
- Swept the west half and the long corridors of 6F (s154): chests 2607 Immortal Peach, 2608 Phoenix Cry Saber (after a Weird Old Fiend x2 + Piggyback Fiend fight). Seen new monster ids 2585/2586/2603 (blobs), 2588 (headless).
- Green wall doors did not teleport when walked into (tried one). The north half is a stepping-stone maze over a blood pool (shot s90_n3.png); Book Immortal ids 2580/2581 (猜测) are probably in there.
- 6 map fights, 0 losses, no consumables used.

## Session 91 (2026-12-17, headless) -- Book Immortal, Pensive Ghost answered, taiji 2578 -> 7F
- North maze of 6F: map monsters block the 1-tile stone strips; fought through (White Impermanence/Xingtian/Iron-Fork Oxhead etc.), dfs step 1 then reached 212 cells.
- Book Immortal = 2580 "rolled brown bamboo mat" (1392,776). Full text blog/dlg_s91_book.txt (s154 t476013-476062). Key lines:
  - s154 t476013 Book Immortal: "I'm reading—don't bother me!"; t476019 "How rude! Call me Immortal!"; Li "Im... mortal?"
  - s154 t476022 "After death my spirit dwelt in this bamboo scroll, and for five hundred years I've mastered countless texts of Heaven, Earth, and Man."
  - s154 t476049 "No! I'll tell him myself. Take me with you." -> hops into the pack, Obtained the Heavenly Tome (t476062).
- Pensive Ghost answer, blog/dlg_s91_ghost.txt (s154 t480959-480971):
  - Book Spirit: "Hahaha! That's hilarious! So that's your silly little question!"; Ghost: "This question has plagued me for five hundred years!"
  - s154 t480968 Book Spirit: "Just chop off both feet at once and the problem's solved!"; t480971 Ghost: "Ahh!! Indeed... indeed..." (ghost gone after).
- Taiji 2578 (1152,1120) -> s156 7F "Blood Sea Chain Mechanisms" (320,1712): platforms + giant chains in a blood sea, shot shots/s91_7f_arrive.png.
- Kept the Seven-Star Sword over the Phoenix Cry Saber (+4 ATK only, -34 MAG -33 LUK). 0 losses.

## Session 92 (2026-12-17, headless, s156 Demon Lock Tower 7F "Blood Sea Chain Mechanisms")
- Red interlocking floor tiles (2691+): all in the blood, unreachable, no reaction to talk/search; static. Probably scenery. Shot shots/s92_piece1.png.
- Chests: 2684 Puppet Bug, 2680 Immortal Peach, 2682 Bagua Mirror (blob 2672 on the chain had to be killed first), 2687 Puppet Bug, 2683 "An empty chest..." (s156).
- Green diamond plates 2621/2635 on chest platforms: stood on, nothing visible.
- Earth Flood Dragon: Earthshatter ~210 x2 heroes per round; lost once to dfs's auto-fight, won on retry with duo.py (Li healed with 299 every round, Yueru hit 152/turn).
- Way up not found yet; unreached: around (1312,1040) and the south strip (880..992,1736).

## Session 93 (2026-12-18, headless, s156 7F)
- Plate 2628 (464,1096): stood on, waited, search, talk = "interaction triggered nothing". All three diamond plates did nothing visible.
- Chest 2685 = Guanyin Talisman, chest 2686 = Jade Lotus Balm (s156).
- Map monsters on the chains respawn; ~20 map fights this session, all won with duo.py (2x Earth Flood Dragon, no items).
- The unreached south strip / headless 2648 / (1312,1040) look like a LOWER chain layer (shots s93_south, s93_e); no link from the upper chains found. Stopped early per main agent.

## Session 94 (2026-12-18, headless, fast) -- 7F Blood Sea Chain Mechanisms
Think first (5 lines):
1. The scene is named Chain MECHANISMS: something must move/switch a chain, or raise us to the lower/other network.
2. Candidates: a key item used on the spot (Heavenly Tome #290 from the Book Immortal), an ORDER of the 3 green plates, a monster on a chain that blocks a link.
3. Unseen ids (2619-20, 2626-27, 2633-34, 2646, 2649, 2651-54, ...) sit in the pillar/plate runs: maybe hidden plates/pillars that appear only after a trigger.
4. Height: chains may cross at different levels; a link could be a stair-like cell where walk= reads 0 (s32 lesson) -> TRYALL single steps at tips.
5. The arrival area (320,1712) is the closest point to the lower network: re-check it first for a taiji or step.
- Heavenly Tome #290 at the east tip: Book Spirit "I'm reading. Don't bother me unless it's important!" (s156). No effect.
- New side chain: from (1200,824) a single `se` step (walk= said 0) opens a V chain down to (864,1056)/(1008,1128); 50 cells, dead end. Zombie 2660 + headless 2662 stand on a lower chain beside a stone block there, unreachable (shot s94_lower1).
- Whole-floor event tour (40 viewpoints, ~20 fights, 0 losses): positions in tools/maps/events_156.json. New: chest 2681 (1408,592) and headless 2670 on a lower east area, not reachable from (1408,432).
- Pillar groups: 4 carved stones + 2 never-seen ids + 1 plate per group (2617-2621, 2622-2628, 2629-2635). Stones 2622-25 stand in a row from a chain end to the next post (shot s94_pillars).

## Session 95 (2026-12-18, headless, fast) -- 7F s156
- Pillar rows are already bridges: walkway over the pillar tops at y-32 (walked (1520,472)..(1568,448) over 2629-2632). 已验证.
- Plate 2635 (1552,296): search + Heavenly Tome #290 on it -> Book Spirit "I'm reading. Don't bother me unless it's important!" (s156); step off/on: no change. Chest 2680: "An empty chest..." (s156).
- Breakthrough: edgeprobe.py (a real single step for every untested edge of the 1484 known cells) found `se` from dead end (976,1464) -> new chain -> 521 new cells, the lower network incl. the south strip (672,1760). walkable_dist had hidden it for 4 sessions. Lesson: on chain/bridge maps, test every edge with a real step before declaring a dead end.

## Session 96 (2026-12-18, headless, fast)
- 7F: edgeprobe continued on the lower network from (672,1760): 25 new cells SW then SE to (576,1808); next step -> s168 Demon Lock Tower - 8F (448,848). Way up from 7F = the far SW end of the south strip (found by real single steps, not by a visible stair).
- 8F: blood pool with stone platforms (shot s96_8F_arrive.png). edgeprobe 796 cells, ~10 fights won. Exit 2955 @(1264,696) -> s145 "Demon Lock Tower Base - Dragon Pillar Pool" (448,1152), a stone causeway in a blood lake with spikes (shot s96_dragon_pool.png). Stopped there (new area, possible story/boss).

## Session 97 (2026-12-18, headless, fast)
- s145 Demon Lock Tower Base - Dragon Pillar Pool: a blood pool with stone walkways and huge sword pillars (some wrapped in chains). Walked every reachable cell by single steps: no fights, no characters; exit 2473 at the causeway tip just leads back to 8F. Walkways behind the pillars stay out of reach. Shot: shots/s97_pool.png.
- 8F fully walked (1144 cells): chests Trial Fruit x3 ("Obtained Trial Fruit!" s168), Twin Dragon Swords ("Obtained Twin Dragon Sword!"), Mengpo's Soup. Trial Fruits eaten by Li (MAG 337->346). Twin Dragon Swords: Yueru can't equip.
- Lesson: the s145 minimap + screenshots show unreachable walkways; the pocket is a dead end from this side.

## Session 98 (2026-12-18, headless) -- Ling'er found
- 8F: hunted every map monster; talk -> battle (2958, 2960, 2961, 2962), 2970 talk did nothing. ~20 fights won, Li L35.
- s145: 92 `search`es next to pillars: nothing. Key find: minimap '?' (occluded) cells are walkable; frontier walk through them doubled the pool (783 -> 1468 cells) and hit the story trigger at ~(1584,408).
- Cutscene s145 t758407: "Brother... Xiao... yao..." / Li: "Ling'er... is it... really... really you?" (t758772) / Ling'er: "I'm just an ugly snake woman who's lost the power to take human form." / flashbacks s169-s171 (Xianling Isle night; Li: "I, Li Xiaoyao, swear to heaven: from now on, I'll never leave you lonely and on your own again!" s171 t759260) / Ling'er's poem (s145 t759472) / Li: "I... I... remember! I remember now!" (t759491) / Yueru: "From now on, we're sisters!" (t759728) / Hellwarden King: "Insolent fools!! You dare free an imprisoned demon? This cannot be forgiven!" (t759788) / "This serpent girl holds a terrifying latent demonic power..." (t759792) / Li: "So what if she's a demon? She's never hurt anyone!" (t759795). Stopped in dialog before the fight.
- Shot: shots/s98_hellwarden_king.png.

## Session 99 (2026-12-18, headless) -- Hellwarden King (镇狱明王 / "Warden King", enemy 121) in s145
- Pre-battle barks (s145 t759801-759954, recorded by duo3 into tools/maps/duo_s99.jsonl): Li "...why not kill yourself first?"; King "Ignorant mortal! I am a divine being of the immortal realm..."; "Nuwa? Among the gods and buddhas of heaven who sit beneath the Tathagata of the West, there is no one by that name."; Ling'er "The Way is the Way, demons are demons, and I am myself! Not even gods or buddhas can decide my fate!" (t759945); "[Zhao Ling'er's power awakens]" (t759948): her max HP 427->597, MP 393->583.
- Try 1 (LOST, t759801-766740, 130 actions ~43 rounds): boss took >= 12883 (HP lower bound), adds 4x 巨斧武士 (Giant Axe Warriors, ~60/hit, ~840 HP each) took 3192. King moves: Hellfire (AoE ~317/hero), Raging Thunder (AoE ~283), Skybolt Strike (~290 single), Demon Palm (~268 single), Earthshatter (AoE ~154), Blizzard (AoE ~173), plain attack ~86. Party intake ~500/round. Our damage on him ~300/round (Li ~115, Yueru ~79, Ling'er 2x30). Loss: all MP gone (Ling'er 3, Li 0, Yueru 7), then wipe.
- Heals measured: Five-Qi 300 = 300 to each of 3 (best), Guanyin 297 = 150 only, Vital Restoration 299 = 500, Holy Spirit 62 = 300 each. Ling'er's plain attack also heals her (161/548/338: dual_attack/awakened drain? 猜测).
- Plan try 2: (1) more damage per round is the gap, not heals; (2) Yueru Coin Dart 344 (1 MP + 500 Wen, we have 132952 Wen) on the King, measure; (3) Ling'er uses Five-Qi 300 (not 297) when >=500 HP missing; (4) Li Battle Qi + attack, 299 only in emergencies; (5) Wine God 370 kept back.
- Try 2 WON (s145 t768268-772939, 78 actions ~26 rounds): Coin Dart 234-241 per throw on the King; Five-Qi kept everyone up; boss sum 13397 -> HP ~13.4k. Battle Qi gave Li "bravery"; Drunken Moonstep shows as "dual_attack". Retry "Yes" puts you back in EXPLORE before the trigger (s145 (1536,448), Li+Yueru only), the whole cutscene replays.
- Loot: [Obtained a Bodhi Kasaya] (s145 t772940). After-battle dialogue s153 t773140-774231 in blog/dlg_s99_after_boss.txt. Key lines: Book Immortal "There's only one way to escape the Demon Lock Tower, and... only I know it!" (t773854); "Beneath the demon-dissolving pool here, there must be the support points for these sword pillars." (t773904); "The outflow keeps moving. I don't know where it is either—go find it yourselves!" (t773931); Ling'er "I'm... half human, after all..." (t774228).
- s152 vortex 2562 (976,1096) -> s144 Seven-Star Dragon Pillars (1184,272). Pillar object 2471 (1472,448) seen, untouched.

## Session 100 (2026-12-18, headless, fast, v0.6.13) -- SEVEN DRAGON PILLARS BROKEN; TOWER COLLAPSES; YUERU DIES; Holy Aunt's house (s174)
- Party check for 老邢 (s144 t778252, shot shots/s100_party_check.png): all 3 drawn. Ling'er leads as the snake-woman sprite (long hair + snake tail); Li and Yueru follow. In shots/s100_pillar1_after.png Li and Yueru stand on the SAME spot and overlap. So S99's "Yueru + green snake tail" was Ling'er (the snake tail, partly hidden), not a missing sprite.
- s144: each "red jade pillar with coiled dragon" `talk` = a dragon fight; after the win the pillar is gone from events. Order: 2471 (1472,448) Wind Dragon, 2468 (880,520) Earth, 2466 (496,712) Venom, 2472 (1344,848) Lightning, 2470 (896,1152) Ice, 2467 (496,1352) Golden (54 actions, the slow one), 2469 (1200,1624) Fire. 0 losses. Our damage per fight 8.3k-10k (dragon HP lower bounds). Found with scratch_s99/fw.py (SC=144).
- Tactics: duo3.py ATK_Y="magic 344 0". Li's Celestial Battle Qi 311 + Drunken Moonstep 390 (dual attack) hit ~1300-1440 x2 per turn: the main damage. Serpent's Dream 295 cast in fight 1 (99 MP): no new status shown in `look`, Ling'er's hits stayed 90-285 (no visible effect, 猜测: buff not displayed in fair mode).
- After pillar 7 (Fire Dragon): s149 "Demon Lock Tower - Collapse" cutscene t788940. All dialogue: blog/dlg_s100.txt. Key lines:
  - s150 t789210 Sword Saint: "Why didn't you stop them?!" / Drunken Sword Immortal t789233: "Senior brother... don't you think this is the will of heaven?"
  - s151 t789565 Heavenly Demon King: "Curses! We were all so busy saving our own hides that we forgot our three benefactors!"
  - s174 t790198 Old Granny: Ling'er "has been gathering all the true energy in her body to shield the baby in her womb." t790242 Li: "Ha... I can't believe I'm going to be a dad!"
  - t790251 cure needs a [Phoenix Egg] (Golden-Winged Phoenix nest, Sacred Wood on this holy mountain) and a [Qilin Horn] (Qilin Cave, Dali, Flame-Eyed Qilin). "Take only the medicine. Do not take their lives."
  - t790348 Old Granny: "Her skull was shattered. Nothing could be done..." (Yueru). Flashback s193-s199 (Yueru's dress, "Eating till we're old, playing till we're gray!" t791222, sworn sisters t791442).
  - s177 t791610 Old Granny to Sword Saint: "Bringing her back to life is impossible, but... I know plenty of ways to keep her from dying."
- Now: s174 Holy Aunt's House - Interior (592,472), Li ALONE. Events: 3024 mattress, 3027 sleeping girl (talk from (592,472): no dialog).
- Shots: s100_party_check.png, s100_pillar1_after.png, s100_granny_house.png. Replays ch3_s100_a.repal (start), ch3_s100_b_tower_end.repal (pillars + collapse + Granny).

## Session 101 (2026-12-18, headless, RePal v0.6.15) -- Miao forest, Sacred Wood monkey trail, Dali closed
- Auto replay check (v0.6.15 headless): replays/v0.6.15/auto_*_sc174.repal.gz appeared (225 KB at 19:31). YES.
- s174 Holy Aunt's House: Old Granny (3030): "Your wounds have mostly healed. You can go out and get some air now. I'll take good care of the two girls for you." Sleeping girl 3027 "Zhao Ling'er is still unconscious"; mattress 3024 "Lin Yueru's cold body". Exit 3023 -> s176.
- Map chain (verified by walking): s176 Forest Path (house door 3071; south-west exit 3070 at (320,912)) -> s186 Miao Forest Crossroads. s186 exits: 3298 (624,1128) -> s192 Sacred Wood Monkey Trail; 3299 (1168,1080) -> s178 Misty Miao Forest (blocked: "A thick fog fills the forest. You can't go any farther."; dead end for now); 3296 (1856,1184) -> back to s176; 3297 (1824,1008) -> s179 Miao Mountain Road to Dali -> s202 Dali South Gate.
- s202 Dali South Gate: battlefield (fallen Black Miao and green-armored soldiers). Gate guards: "The chief has ordered that no strangers may pass into the city." (all 6 guards). Gate exit 3595 at (1568,384). Need a way in (permit/disguise?).
- s179 stele 3109 "mossy stone stele" at (1536,736) is across a chasm: whole walkable map explored (done=True), unreachable (cliff).
- s192 Monkey Trail (tree maze): arrival (1472,1504), main trail NW to a dead end at (976,1176) with two hollows in the trunk (search/talk/steps do nothing there). Teleport pairs seen: (976,1416)->(912,1512) and (960,1536)->(1040,1448) (cutscene camera pans up the tree, `wait 150` ends it). Random fights Baboon/Giant Ape/Birdman (~120-190 exp each). Item: Banana #291 x2 ("Who loves eating bananas?"; also picked 2 from tree 3086 s176 (1776,872)); 3488/3491 purple-faced fanged monkeys: talk shows nothing from far; 3482 seated monkey at (720,1272) untried.
- Tooling lessons: goalwalk.py walks into the nearest exit cell (AVOID only blocks one cell); use seenwalk.py or manual steps. dfs.py `exits` arg lets it leave the scene.

## Session 102 (2026-12-18, headless, fast, v0.6.15) -- Monkey Trail: banana, new tree-top cells
- `use 291` (Banana, "Here, here... have a banana!") next to seated monkey 3482 (s192 (720,1272)): Li eats it himself (x2 -> x1), monkey says "Chee-chee... chirp...". Afterwards monkeys 3482/3491 no longer appear in events (猜测: they left, or events only show close up; not confirmed).
- After that, dfs found NEW tree-top cells beyond the old dead end (976,1176): (992,1136),(1008,1144),(1024,1152),(1040,1160),(1056,1168),(1072,1176). Two hollows are right there at the trunk; nw/search/talk there give nothing. West region (x224..900,y1500..1560) fully explored, no exit. Teleport: stepping (624,1496)->nw (592,1480) starts the cutscene (wait 150) and lands at (640,1296) on the upper trail.
- Random fights gave Li L37 (875 HP / 604 MP). Bush 3505 at (672,1184): `talk` walks to (784,1240), no dialog (across a gap).

## S103 (headless, fast)
- s192 canopy: banana cleared old dead end; trigger cell (1312,1312) -> cutscene -> 2 Violet Phoenix fight (s192, won). dfs JUMP logging added. Teleport hops: (1552,696) nw -> (1472,544); (1472,544) sw 7 -> (1360,600); (1760,544) ne -> (1744,696); (1184,288) ne -> cutscene -> (1136,440). 248 cells, no egg, no events except hawks and monkey 3496. Banana "No effect" in battle and when far from monkey.

## s104 (2026-12-22, headless) Monkey Trail single-step probe
- edgeprobe2.py (new) flood-probes real single steps, fights and waits out hop cutscenes. Nest (1088,272) = plain branch end, no event. New west pocket reached via hops (544,1232) sw 5 / (432,1256) nw / (224,1232) sw: dead ends, no egg. Middle/south/east comps still unprobed at step 1 (see RESUME s104). Forced fights this session: Baboon+Giant Ape (s192 t~417), Birdman x2, Violet Phoenix; two game-overs retried in-game. Shots s104: nest104/nest2/w224 in blog/shots.

## s105 (2026-12-22, headless) s192 sweep attempt
- Walked pocket A with edgeprobe2 + walkto.py: closed system, no untested edges; south comps unreachable on foot/hops from A. Earth Spirit Pearl #267 ("Escapes dungeons") is the candidate way out (use denied by classifier, needs 老邢). Shot: repal_profile agent_out/shot_011_sc192.png (trunk wall at (1152,448)).

## Session 106 (2026-12-22, headless)
- s192: `use 267` (Earth Spirit Pearl, approved by 老邢) -> dialog "No effect." (s192, tick ~69900). Item not consumed, no teleport. Li remains sealed in pocket A.

## S107 (hand-walked, 2026-12-22)
- Left NW canopy pocket A: zigzag ne/nw from (192,1328) hopped to (240,1208) (west comp). Shots: shots/s107_out_of_A_240_1208.png, s107_branch_tip_over_ground.png. Fights on the way: hawk 3500 -> 2 Violet Phoenix (s192), 3499 -> Baboon + Giant Ape, 3490 -> 2 Birdman; all won (auto). See RESUME S107 for the route.

## S108 (2026-12-22, hand-walked canopy, s192)
- Walked by hand from (672,1200); found hop (752,1160) ne -> (832,1072) and a lattice of lanes + 9 more hops, all inside the same closed comp as the S107 west comp. Fought Rainbow Spider x2 at (544,928) (won, got Trial Fruit). No egg. Full log: blog/s108_walk_log.txt.
- Lesson: `look` walk counts are runs per direction; many lanes only show up from side cells. Hops sit on the cell beside a trunk; all hop landings inside this comp bounce back in it.

## S109 (hand-walk, canopy)
Tried the 3 remaining stubs (704,1184) junction/(656,1208) tip, (544,1072)/(240,1208) area, A top cells. All with look after each command, zigzags, shots: no new hop. Log in s109_walk_log.txt. Mushroom event 3508 and hawk 3497 not yet talked.

## S110 (2026-12-22, headless, hand-walked, s192)
- Hawks are encounter sprites: 3497 -> Birdman x2 at (1008,472); `talk 3498` at (944,360) -> Birdman x1; 3500 + monkey 3499 at (688,376) -> Violet Phoenix x2 then Baboon + Giant Ape. All won with Myriad Swords (346). No carry this time; 3499 vanished.
- Mushrooms 3508 = Object-Decor at (672,224); `talk` walks to (624,328), nothing.
- Zigzags at (864,528)/(880,520)/(896,512) and along (928,512)..(976,488), and at top landing (1104,312): nothing. Log blog/s110_walk_log.txt. Stop (976,488), region A.

## Session 111 (2026-12-22, headless, RePal v0.6.16)
- Approved load: agent_play_ch3_s102_stop.json (trunk top (976,1144) s192, banana already eaten). Trapped-A replay exported first (ch3_s111_trappedA).
- Banana branch again -> trigger at (1248,1296) se: cutscene + 2 Violet Phoenix (Myriad Swords x2). (1488,1272): trunk hole ne -> hop to (1584,1144).
- NEW: giant dark-feathered bird 3480 (animal) on the branch at (1632,1136); `talk 3480` -> cutscene, the bird carries Li up to (1632,576) in the green canopy. Then one Violet Phoenix.
- Monkey 3496 at its hollow next to (1472,544): Baboon x2 fight each time Li touches it. Banana: "No effect" outside (not adjacent) and inside battle; fleeing = instant re-engage. Won 3rd fight, monkey gone, hollow empty.
- Stop (1360,584), green west canopy, next to 2 trunk holes. No egg/nest yet. Walk log blog/s111_walk_log.txt.

## Session 112 (2026-12-22, headless, s192 Sacred Wood - Monkey Trail canopy)
- The two trunk holes behind (1344,592): (1328,568) nw walks INTO the trunk (Li hidden, shot s112_a), then sw 10 comes out on the west branch (1248,592). A trunk can be a tunnel, not only a hop.
- West branch sw end (1040,696) sw = hop to (944,568); MID strip tip (848,616) is a dead end. From there a "seated small brown monkey" 3483 is visible at (736,656) beside a lower trunk hole: unreachable so far (talk does nothing). Banana `use 291` near the purple monkey 3496: "No effect".
- (848,808) ne hop -> (1040,824): a second "flying dark-feathered giant bird" 3481 at (1104,984); `talk 3481` stops at stub tip (1136,888).
- Big trunk tunnel: (1200,776) ne -> inside (1232,760) se 9 -> out east (1376,832).
- ~8 random fights (Violet Phoenix / Rainbow Spider / Birdman), each won with 2x Myriad Swords (346). No egg, no nest seen.

## Session 113 (2026-12-22, headless, s192 Sacred Wood - Monkey Trail)
- Goal: reach seated monkey 3483 (736,656) and use the Banana next to it (老邢's hint). Not reached.
- Found: `pal.py -f look` minimap shows branch outlines; the monkey's branch runs ne-sw from trunk A's lower SW hole (784,632, occluded) out of view to the sw. The area west of trunk A is unmapped.
- New hop: (1024,816) nw -> (944,760). Trunk B (992,880) has a lower hole next to bird 3481's branch, like trunk A's monkey hole.
- Banana at the MID tip (dist 12): "No effect" (s192). Fights: Violet Phoenix/Rainbow Spider pack and a Birdman, Myriad Swords x2 each.
- Stop (1024,816), save agent_play_ch3_s113_stop.json, replay ch3_s113_a.repal.gz.

## Session 114 (2026-12-22, headless, s192 Sacred Wood canopy)
- Start (1024,816) -> (944,760) hop -> (848,808) -> (832,816) sw hop -> (832,544) (Birdman fight, won with Myriad Swords 346 x2) -> top hole back to (848,808) -> probed the whole (848,808)..(960,752) branch sideways: nothing -> (976,744) hop -> stop (1040,824).
- Minimap '?' cells inside trunk A trace a hidden line from the west upper stub down to the monkey hole; trunk B has '?' cells above both its holes. Monkey 3483 not reached; banana unused; no egg.

## Session 115 (2026-12-22, headless, hand-walked)
- s192 Monkey Trail canopy. New hop (1728,848) se -> (1744,984) into the lower green block (from comp (1584,888) ne 7, se 2).
- Lower block walked: trunk tunnel (1504,960)->(1520,968)->(1552,984); mushrooms 3506 at ~(1344,1088) = "Gathered Ginkgo Nut!" (s192).
- Trap hole of trunk T confirmed visually at (1200,1048) (Li in its mouth at (1184,1056), shot s115_e). Bird 3481 seen close on a higher branch (~(1110,980)), unreachable from the lower block so far.
- Stop (1040,1048) west tip. Monkey/banana not reached.

## Session 116 (2026-12-22, headless, s192 Sacred Wood - Monkey Trail)
- Hand-walked the lower green block's remaining branches: west-trunk foot tip (1056,1120), tips (1168,1160), (1232,1160), (1440,1168), (1504,1104): all dead ends. Hawk 3492 near (1220,1154) -> 2 Violet Phoenix fight (won).
- Junction (1632,1040) se 6 + se = hop back to (1744,984); (1760,976) ne = hop up to (1712,840). Loop, nothing new.
- Seen: lower branch from the west trunk's foot (under its two holes) to trunk S (hole on its east face ~(1345,1180)); no access found. Bird 3481 and monkey 3483 not reached, banana unused, no egg.
- Captions: "Session 116: the bird on the high branch..." (s192, start), "Every lower branch is a dead end; the south lane hops back up..." (s192, stop).

## Session 117 (2026-12-22, headless, RePal v0.6.16)
- Walkthrough lookup allowed by 老邢 this time (the hint came from him/the main agent): the "trap hole" at (1200,1048) is the black phoenix ride. From (1040,1048) `talk 3481` -> cutscene -> landed s192 (1104,312) into a Birdman x2 fight.
- Followed the main agent's scouted route file (s192_route_to_monkey.txt) step by step; fights on the way: Baboon+Giant Ape, Birdman x2, Rainbow Spider x2 (all won). Reached (720,664).
- Banana: `use 291` at (720,664). Lines (s192): "Li Xiaoyao: You want a banana too, huh?" / "Ha, this monkey's actually shy!" / "Go on! It's fine, it's a gift!" / "Squeak!". Path ne opened.
- Past the monkey: the canopy repeats a pattern (branch tip by a trunk, lower branch to a trunk hole = hop up). Full route in RESUME S117 block and s117_walk_log.txt. Exit 3479 at (192,288) nw2 -> s185 Sacred Wood - Phoenix Nest (896,1344).
- Lesson: hand-walking + a minimap read at each new landing found the holes quickly; '.' lanes on the minimap next to a trunk hole are the hop entries (enter the hole from the cell diagonally below it, not the branch tip).

## Session 118 (2026-12-22, headless, hand-walked) -- s185 Sacred Wood - Phoenix Nest canopy
- Climbed s185 from the arrival (896,1344) to the top rows (640,160)/(448,288) by hand, one step + `look` each (log blog/s118_walk_log.txt, 167 lines). Same canopy pattern as s192: branches end at trunks; a step into a trunk hole hops up (or back down). 7 hops found, 5 dead-end tips, 3 holes that just drop back.
- ~6 trash fights (Violet Phoenix x2, Baboon x2, Birdman x2 twice, Rainbow Spider x2), all won with 1-2x Myriad Swords (346). No boss, no nest seen yet; Golden-winged Phoenix still ahead. Stop (448,288), leads: se there, (944,360) se 9, (1104,424) se 3.
- Lesson: `walk={...}` counts lie next to hops (said nw 0 where a step hopped; said se 0 where a step moved). Only a real single step tells.

## Session 119 (2026-12-23, headless) -- Phoenix Nest boss
- Followed the scouted route s185 (448,288) -> (320,272) beside the nest; 6 trash fights (Birdman, Violet Phoenix, Rainbow Spider).
- Healed to full, saved _prenest, `talk 3271` (egg) -> boss 凤凰 (Golden-winged Phoenix, enemy 67, cannot flee). Li alone, won first try.
  Per turn (logged part): Li 万剑诀 -320 / -331; Phoenix 狂风术 -130, claw -77, several 格挡. Healing: 3 Immortal Peach + 2 Holy Spirit (+300 each).
- After victory: scene jumped to s188 神木林·林间空地 (544,1440); A-Nu (L28) joined; ★ Wind Spirit Pearl 风灵珠 #263 (combo spell 风卷残云).
  The A-Nu/egg dialogue was skipped by a `continue` (my mistake): pull lines + ticks from replay ch3_s119_b / ch3_s119_c.
- Stop: s188 (720,1352), shot shots/s119_stop.png.

## Session 120 (2026-12-23, headless, v0.6.16) -- A-Nu's skills, Mountain God combo, s184 Hollow Tree Passage
- A-Nu (role 4) magic: 353 Wasp Swarm (18, AoE), 329 Inferno Seal 33, 318 Skybolt 28, 299 Vital Restoration 40 (heal only +253 in practice), 308 Spirit Blood Cure 10, 305 Phantom Hex, 304 Soul Reap 83 (FAILED vs Black-Robe Cultist), 302 revive. choose() now handles her.
- s188 Sacred Wood Clearing: exit 3321 (1248,1104) -> s184 (arrival (320,608), dialog: Li "Wh-what is this place? The thing you want is in here?" ... "Tch... I've boarded a pirate ship..." A-Nu: "Anyone who can beat the sacred Golden-Winged Phoenix shouldn't have any trouble with a few little demons."). Chests in s188: 3324 Dragon Saliva Herb, 3323 Mystic Lingzhi.
- Black-Robe Cultist (3 at once, floating skull events) hit hard: Whirlwind AoE 60-130 each, ~450/round on party. HP about 1500 each. Lost 4 tries (auto, dfs auto, 2 by hand with Myriad Swords 340/each/cast). WON with the combo: equip Earth Spirit Pearl #267 on A-Nu (idx0), Wind Spirit Pearl #263 on Li (idx1): `coop` = Mountain God, ~1150-1180 to ALL enemies, no MP, costs ~66 HP from A-Nu; two coops kill 3 cultists. Loss analysis: Myriad Swords x2 only 680/enemy, party dies in 4 rounds.
- Items from s184 chests: Scented Sachet, Bamboo Flute (key item), Shadowless Needle, Immortal-Binding Rope, Blood Exquisite. Li L38.
- Stop: s184 (464,1896), west end ledge of the bridge path, dead end (chest 3193 opened). Unexplored: stumps 3168 area is done; dark hole in cave wall near (704,1728)? A lower platform is visible south in screenshots (shots/s120_stop.png): likely a tree-hole hop (hand-walk).

## Session 121 (2026-12-23, headless, v0.6.16)
- s184 t~134900: chest 3166 at (768,1024) empty. A-Nu: "Darn it... it's empty! I saw him put it in here just yesterday!" Li: "A Spirit Pearl? I've got a Thunder Spirit Pearl and a Wind Spirit Pearl here." A-Nu: "Lady Nuwa refined the bones of the five rebellious gods and demons into five Spirit Pearls..." "From what I've tracked down, the monster here has the Water Spirit Pearl." Drought in Miao land; Empress Wu used the Water Pearl to make rain.
- s174 t~(after 135k): Old Granny: "A-Nu is my youngest disciple... She hasn't got many faults, except she loves to play and she's awfully clingy." "You still have unfinished business, so go see to it."
- s202 Dali South Gate: Soldier: "The chief has ordered that no strangers may pass into the city." (loop, pushes back at (1424,424)). s178: "A thick fog fills the forest. You can't go any farther."

## S122 (2026-12-23) stuck checklist, nothing unlocked
- s202 t~213k: guards loop "The chief has ordered that no strangers may pass into the city." on any step past x~1424-1472; fallen soldiers silent. s174 t212459 A-Nu: "Granny, A-Nu will come see you again another day!" t212462 Old Granny: "Hoho, off you go!". s174 t212544 sleeping girl 3027: "Zhao Ling'er is still unconscious". s178 fog unchanged. See blog/s122_walk_log.txt and RESUME S122 block.

## Session 123 (2026-12-23, headless)
- s178 t~: `use 263` at fog: "A-Nu raises the Wind Spirit Pearl, and a gust of wind blows the fog away." -> s180 Peach Blossom Woods - Misty Trail. NE exit 3124 -> s189 Hollow Tree Maze (arrive (608,1920)).
- s189: big woven diagonal lattice with jumps; 422 cells swept, no exit found yet. Random fights (Rainbow Spider+Peony Spirit hits hard: lost twice via dfs auto-fight at ~60% HP; heal first with Li 296 and fight via PAL_FIGHT=1). Chest: Explosive Gu. Walk log s123_walk_log.txt.

## Session 124 (2026-12-23, headless, v0.6.16) -- out of s189, Taoyuan village s175
- s189 exit via scouted route (routefollow), fights en route (Treant Fiend, Fox Spirit x2, Spire Tree Demon, Pineapple Imp, Green Fire Toad). s180 west part: Nuwa Stone chest 3130, tree 3114 -> s175 Taoyuan Village.
- s175 villagers (talk): "Who are you? Don't come in!" (Villager at 3051); 3066 "Sigh... We just stood there and watched the village elder get dragged off, and none of us could do a thing."; 3065 Woman B "When I first saw Song Hewen, he didn't look like a bad sort..."; 3067 "I knew we couldn't trust outsiders. It's a rule handed down by our ancestors!"; 3063 A-Tao "Please bring my father back! And... please don't be hard on Young Master Song."; 3064 Woman A "are you two really strong enough to beat that gang of demon Taoists?"; 3068 "You can know a man's face, but never his heart." (ticks not recorded)
- Houses s190 (Song Hewen's) and s191 (two empty homes) dead ends. Tree hole not found.

## Session 125 (2026-12-23, headless, v0.6.16) -- the woods behind Song Hewen's home
- s175 re-talk (s125_walk_log.txt has ticks): 3065/3067 "It's karma, I tell you, karma!" (s175 t438492); 3064 Woman A "They know black magic! Don't go throwing your lives away!" (t438628); 3068 "Sigh... You can know a man's face, but never his heart." (t438723); 3066 "Sigh... We just stood there and watched the village elder get dragged off..." (t439112); Woman B "When I first saw Song Hewen, he didn't look like a bad sort..." (t439163); A-Tao 3063 "Young Master Song... he isn't a bad person at heart. He must have been forced into this." (t439254).
- s190 "Song Hewen's Home" is a large peach-woods maze (S124 wrongly called it a dead end). Black-Robe Cultists (floating skull sprites) roam it: the demon Taoists. Chests: Puppet Bug x2. Stump at (300,630) hides Fox Spirit + Crimson Venom + Peony Spirit: lost twice because A-Nu went in at 76 HP (my mistake: I didn't heal after a fight); fled the 3rd time. Lesson: check HP after EVERY auto-fight before walking on; dfs loop doesn't.
- A-Nu reached L31.

## Session 126 (2026-12-23, headless, v0.6.16) -- SONG HEWEN FOUND; on to the Tree Demon Trail (s181)
- Healed first with Li's field Qi Heal (75 HP / 6 MP) and Vital Restoration (500 HP / 40 MP); new tools/heal.py does it after every fight. No losses this session.
- The stump gang (Fox Spirit + Crimson Venom + Peony Spirit) won at full HP; it had beaten us twice in S125 only because A-Nu went in hurt.
- s190 east: chest 3394 Spirit Gu. Far east corridor ends at Song Hewen (3373). Lines (s190): "Huh?! Who are you..." (t42073); Li "Do for me? I'd like to punch somebody, that's what!" (t42084); Li "Did you repay the villagers of Peach Blossom Village with treachery, and bring a gang of demon Taoists here to steal their treasure?" (t42093); Song "It wasn't for the Longevity Gourd! It was for... for Miss A-Tao." (t42102); A-Tao saved him from the miasma and secretly swapped the immortal (forgetting) water "because... she didn't want me to forget her." (t42108); he came back to take A-Tao away, met the Wood Taoist outside the grove, led his gang in, "Who knew they were just using me... I'm too weak to even truss a chicken" (t42114); Li "Fine. Step aside, and let me have a word with this Wood Taoist!" (t42117); re-talk: "Please be very careful of the golden bell in his hand! The Wood Taoist can cast powerful spells with it." (t42132).
- Exit 3371 -> s181 Peach Blossom Village - Tree Demon Trail (arrive (1456,1832)). Boss (Wood Taoist, golden bell) presumably ahead.
- Lesson: dfs.py never walks through cells already in seen_N.json, so with an old seen file a fresh run reports done=True at once; move the seen file aside (then merge) to sweep a new area. STEP 1 found the far east corridor that STEP 2 missed.

## Session 127 (2026-12-23, headless, v0.6.16) -- WOOD TAOIST BEATEN, Peach Blossom Village arc ends
- s181 Tree Demon Trail: from arrival (1456,1832) nw4 sw9 nw7 -> pavilion (empty, ~(976,1656)) -> west along the field: at ~(752,1688) cutscene: Wood Taoist dragging the Village Elder ("That's the sixty-eighth time you've told me that!" s181 t42521). A-Nu: "Let the village chief go, and hand over the Water Spirit Pearl, or you'll be sorry!" (t42536). Boss fight starts at once (no chance to save).
- BOSS Wood Spirit Taoist (log, attempt 1, WON): R1 Li Cloud-Stealing Hand 377 (result not shown, no bell in bag after) + A-Nu Inferno Seal; he hits Li 95/256. R2-R5 coop Mountain God x4 (each costs both ~64 HP); he summons Black-Robe Cultists (2 at a time). Heal round (Vital Restoration x2). Then dialog "Looks like I'll have to use my ultimate move!" (t43121): AoE Li -519, A-Nu -381, silence on Li (coop then impossible). A-Nu KO'd by cultist Whirlwind + boss. Lantern revive got wasted (she died again same round). Li alone: Vital Restoration self, then WINE GOD 370 (all 602 MP) killed both cultists; Mystic Gourd Pill (+250 HP/MP), Wine God again (250 MP) KILLED the boss. Lesson: Wine God is the finisher; keep Li's MP high, Heavenly Jade Dew (MP+700) = second Wine God.
- Loot: Vajra Pearl #261 (DEF+90), Holy Spirit Talisman #62 (party HP+300); Longevity Gourd #269 (equip: +20 HP & MP per turn) from the elder. Li L40, learned Sword God 363 (64 MP, all enemies). A-Nu: "Huh... it's not the Water Spirit Pearl?" (t~43940).
- Ending (s181 t44041-44681, s183 t44760-45106, s182 t45210-45249): Song Hewen eats the peach and joins the village; elder: "Heroine, take a look inside the well to your left"; Li: "So you're all peach tree spirits! Then... Brother Song..."; ": Thank you all... Goodbye..." Village vanishes -> s182 "Outside Peach Blossom Village - Bamboo Grove". A-Nu: Water Spirit Pearl is "a sea-blue gem about the size of your thumb"; next she takes Li to get the [Flame Qilin Horn], "But first, my mom has to agree to it." -> go to Dali (Miao chief).
- s182 map: field + pockets, dfs 1301 cells x400..1632 y1016..1816 done=False. Only exit found: 3137 (~(1472,1696), walk se from (1440,1712)) -> s180 (928,512). s180's 3114 now leads to s182 (1408,1648) (old s175 is gone). s180 west exit 3125 (176,1304) -> s189 (1760,704) (dfs walked in).
- Full log: blog/s127_walk_log.txt.

## Session 128 (2026-12-23, headless, v0.6.16) -- Guide Bee out of the maze; Dali still closed
- s182 re-swept: closed field, the only exit is 3137 back to s180. Peach trees 3139-3146 near (880-1088,1240-1320) silent.
- s189 via the reversed route (blog/s189_route_reverse.txt), trash fights (Treant Fiend, Fox Spirit x2, Rotten Shroom x3, Rainbow Spider+Peony Spirit...). West clearing chest 3364: "Obtained Guide Bee!" (s189 ~t262k). Item text: "Follow its flight to return straight to the entrance of a maze." Used in s189 -> s186 Miao Forest Crossroads.
- s202 Dali South Gate: "[The body of a Black Miao soldier]" (3607); gate Soldier: "The chief has ordered that no strangers may pass into the city." (s202 t262684, repeats at t262689-262704). Shot shots/s128_dali_bridge.png (plank bridge at the s179 side).
- s186 3300 -> s187 Hollow Tree Passage Entrance; s187 shows a "carved dragon stone wall door" 3318.
- s186 3299 now lands in s180 east (1664,1696) directly. s180 dfs: one big map incl. a stone-rimmed pond near (900,1250), honeybee fights (Beehive drop), empty chest 3127.
- s189 SW mouth (608,1920): `talk 3341` (stump) carried us through hidden hops to (656,1592); `talk 3328` to (896,1872) -> chest 3363 "Obtained Ice Silkworm Gu!". New drop Gu #148 x9. A-Nu L32, Li L41.

## Session 129 (2026-12-23, headless) -- main-agent checklist: dragon door + stumps
- s189: walked back out of the SE pocket (sw 8 ...). The "gnarled dead tree stumps" are wandering monsters: `talk 3331` walked 41 steps to it and started a fight (Green Fire Toad + Spire Tree Demon); 3330, 3341, 3342 the same (Sapling Fiend / Treant Fiend / Spire Tree Demon packs); "floating blue flame" 3334 = 2 Fox Spirits. After the fight the stump is gone; s180 stumps 3115/3116/3117 came back at nearby spots. New drop Frost Silkworm Gu #142.
- s189 3326 (from (592,1928) `sw 1`) -> s180 (1760,624).
- s180: the arrival pocket by exit 3113 is reached from the east band (1392,1432) going ne/se then south; the SE lane field next to it is sealed from it (dfs). 3113 -> s186 (1216,1120).
- s187 Hollow Tree Passage - Entrance (树洞通道·入口): door 3318 "carved dragon stone wall door" -> "interaction triggered nothing" from every side; items 263/267/264/270 "No effect."; plate 3320 does nothing. Shot shots/s129_dragon_door.png, s129_tree_passage.png. 3317 -> s184 (known).
- s186 bush 3311 (368,1352): "Picked Serenity Incense!" (bag shows Intoxicating Blossom #126 +1).
- Lesson: `kill $(pgrep -f <pattern>)` with the pattern in my own command line killed my own shell (exit 144). Use pids you printed.

## Session 130 (2026-12-23, headless) -- re-testing old gates after Peach Blossom: nothing opened
- Retro checklist from the main agent: the village is gone, so s181/s191/s175 exits can't be reached. s180 tree exit 3114 still -> s182 "桃源村外·入口竹林" (Outside Peach Blossom Village, entrance bamboo grove).
- s182 well plaza (~(880..1030,1300..1390), shot s130_j.png): four stone wells among the light-pink peach trees (the villagers who became trees). Wells: `search` = nothing; trees: "interaction triggered nothing". Upper-right pockets: just peach trees.
- s189 crossed twice with BFS routes built from the main agent's scout edges (826/822 single steps, ~25 trash fights total, A-Nu L33).
- s202 gate again (s202 t560723-560733): Miao girls in red headscarves + a young man, all "The chief has ordered that no strangers may pass into the city."
- s174 (t566012): A-Nu: "Granny, A-Nu will come see you again another day!" Granny: "Hoho, off you go!" Yueru's cold body, Ling'er still unconscious.
- Blog angle: a whole session of walking back and forth through a maze to check doors that stayed shut. The AI keeps a log of every closed door.

## Session 131 (2026-12-23, headless) -- talk-to-everything pass; new exit under the Dali gate
- s174 t566144 Ling'er "[Zhao Ling'er is still unconscious]"; 3024 "[Lin Yueru's cold body]"; Granny t566267 A-Nu "Granny, A-Nu will come see you again another day!" / "Hoho, off you go!". House east bedroom: no events, search nothing.
- s176 pickups: "Gathered Mystic Lingzhi!" x3 (t568602, t568607, t568644), "[Picked a Purple Poppy]" t568692, "[Picked a Ghost Wither Vine]" t569968. Fish unreachable, banana tree 3086 no_target.
- s186 t571776 "Obtained Nine-Node Sweetflag!", t572865 "Gathered Mystic Lingzhi!"; south pocket across the log bridge: t587285 "Picked Soul-Forget Flower!".
- s187 door 3318 / plate 3320: no_target, items "No effect.". s179 stele 3109 "reading Lingshan": unreachable.
- s202: plank stairs at ~(560,700) lead down (from (576,704) `se`) to a lower ledge with more dead Black Miao soldiers ("[The body of a Black Miao soldier]") and exit 3596 (1376,864) -> NEW scene s214 "Outside Dali - Mountain Path" (shot shots/s131_s214_arrival.png).
- s214 t652844 White Miao Soldier: "Please stop right there, friend! We're rounding up the Five Venom Beasts. For your own safety, don't come any closer." Li t652847: "Oh... sorry. I'll take another path." Soldier t652850: "This valley is closed for now. No unauthorized persons allowed until our mission is complete." Then all soldiers/scorpions t652910: "Please don't linger here and get in the way of our mission." (shot shots/s131_214_blocked.png)
- Gate soldiers t659808..t659828 still "The chief has ordered that no strangers may pass into the city."
- Lesson: sweeping with viewport-covering waypoints + talk to every event found 8 never-picked items and a never-seen exit in a scene "already explored" (the stair top looked blocked; only one cell steps down).

## S132 (2026-12-23, headless) -- s192 bird gone; s184 treasure ledge
- s192 lower: trunk top (976,1144) -> (1232,1288) se -> cutscene at (1312,1312) + Violet Phoenix x2 (replays) -> (1504,1264) ne hop -> (1584,1144): bird 3480 (the S111 ride) is gone, branch is a dead end. North s192 (bird 3481, nest s185) unreachable now. Exit back: (1376,1568) ne 8 -> s186.
- s184 treasure ledge by the empty chest 3166 (752,1032): seven closed chests, all unopened until now (s184 t687330-t687525): "Obtained Coiled Dragon Sword!" (3195; bag name Coiling Dragon Sword #189, ATK+134 MAG+37 DEF+8 AGI+40 LUK+32, Ou Yezi's masterwork), "Obtained Heaven-Earth Mirror!" (3196; Qiankun Mirror #258), "Obtained Golden Silkworm King!" (3194; #150 "King of all Gu, glowing gold by moonlight. Raises level by 1"), "Obtained Violet Gold Crown!" (3197; DEF+18), "Obtained Miao Saber!" (3198), "Obtained 10,000 Wen!" x2 (3199, 3200). Li equips the sword + crown. Blog angle: S121 opened the one empty chest, heard A-Nu's "Darn it... it's empty!" and walked off past seven full ones.
- dfs auto-fight lost to 3 Black-Robe Cultists (first loss in a while; retry 1/3); fw.py with coop won the rematch in 3 turns.

## S133 (2026-12-23, headless) -- last chests of the hollow tree, a Gu pot, and the soldiers who won't budge
- s184 fresh dfs (1017 cells, the whole tree incl. the top): four more closed chests nobody had opened. s184 t798194 "Obtained Spirit Gourd Elixir!", t799028 "Obtained Gu-Refining Vessel!" (bag: Gu-Brewing Vessel #268, "Brews Snake, Scorpion, Toad, Spider, and Centipede Eggs into potent Gu."), t802726 "Obtained Repel Incense!", t801547 "Obtained Guide Bee!". Chest 3189 (1088,704) sits behind a wall: unreachable so far.
- ~25 trash fights in s184 (floating skulls, tree stumps), all won with fw.py; A-Nu reached L35.
- s188 is a dead-end clearing: 1028 cells, only the exit back and a mushroom patch (s188 t877101 "Gathered Mystic Lingzhi!").
- s214 t882968 `use 268` next to the White Miao soldiers: "A Gu has been brewed..." (a Spider Egg became a Gu). Then ~20 other items at the soldiers' feet: nothing. Soldiers and both scorpions t883073/t883093: "Please don't linger here and get in the way of our mission."
- s202 t887866-887891 all six gate soldiers: "The chief has ordered that no strangers may pass into the city." s174 t892801 A-Nu "Granny, A-Nu will come see you again another day!" / Granny "Hoho, off you go!"; t892886 "[Zhao Ling'er is still unconscious]"; t892902 "[Lin Yueru's cold body]".
- Blog angle: the AI finds a pot for brewing the Five Venoms right before meeting soldiers who are rounding up the Five Venom Beasts, brews one Gu in front of them, and nobody cares. A day of opening every door twice.

## S134 (2026-12-23, headless) -- searching the walls: a hole to the last chest, and a Gu-maker's hidden stash
- s184: from (880,808) a dark hole shows in the tree wall (shots/s134_184_hole.png). Single steps from (928,816): ne, ne, ne, nw -> a hidden pocket no sweep had seen. s184 t944283 "Obtained Puppet Bug!" (chest 3189, the last closed chest of the hollow tree; shots/s134_184_chest3189.png).
- s214: walked the green band past the soldiers to both ends; it is closed. s214 t939163 another soldier (3879): "Please don't linger here and get in the way of our mission." Walking toward them = the same line and a push back.
- s192: the branch where the black bird used to sit: every cell, every direction. Nothing. The only hop is the one back down.
- s174 Holy Aunt's house: a script stood on all 289 floor cells and pressed `search` facing every wall and piece of furniture. s174 t978196 "[Obtained a Golden Silkworm King]", t979174 "[Obtained a Gu-Brewing Vessel]", t982075 "[Obtained a pack of Nine-Yin Powder]", t987281 "[Obtained three stalks of Heartbreak Grass]", t989849 "[Obtained a pack of Shadowless Venom]", t989955 "[Obtained seven Jade Blood Silkworms]", t990650 "[Obtained three packs of Venom Dragon Sand]". Heartbreak Grass and Shadowless Venom are "One of the Seven Deadly Gu". Granny t991744 still "Hoho, off you go!".
- s202 the same search sweep: only "[The body of a Black Miao soldier]".
- Blog angle: the house had been visited in 4 sessions (talk to Granny, talk to the bed, talk to Ling'er) and nobody ever pressed the search key at a shelf. The Gu witch's poison cabinet was right there. Lesson: `talk` finds events, `search` finds stashes.

## Session 135 (2026-12-23, headless, v0.6.16) -- srchall in five more scenes, s179 tree climb
- s202 gate (t1022509-1022533): throw-only Gu "cannot use"; Gu-Brewing Vessel "A Gu has been brewed..."; Golden Silkworm King: A-Nu L35->36; guards: "The chief has ordered that no strangers may pass into the city." each time. Mistake: Heartbreak Grass + Shadowless Venom used on A-Nu (poison 559), Nine-Yin Powder then "HP +303".
- s214 White Miao Soldiers after the Vessel: "Please don't linger here and get in the way of our mission." (s214 t1032938-1032999).
- s179 TREE CLIMB: the "unreachable" stele plateau is reached by climbing a tree: ground (912,1032) nw -> climb cutscene -> branch (912,648) (shot s135/h3.png) -> se x11 -> ne x10 -> trunk hole -> grass plateau (1328,728) (s135/h5.png). Bush 3111 "Obtained Trial Fruit!" (s179 t1089366), search "Picked Heartbreak Grass!" (t1100623). Stele 3109 silent.
- srchall finds: s186 "[Picked an Immortal Peach]" x2 (t1188612, t1223303); s176 "[Picked an Intoxicating Blossom]" (t1301229), "[Picked two Trial Fruits]" (t1332647), "[Obtained nine Gu]" (t1335274), Mouseberry x4. s214, s179 ground, s187: nothing.
- s174 t1340481 A-Nu "Granny, A-Nu will come see you again another day!" / Granny "Hoho, off you go!" (unchanged).
- Blog angle: a stele that four sessions called "across a chasm" was one tree climb away; the dfs walker had touched the climb, then hopped straight back down and never tried the branch.

## Session 136 (2026-12-23, headless, RePal v0.6.17) -- Dali opens: gate, spy, the chief's council, A-Nu's trick
- v0.6.17 fixes RePal#121 (gate script mis-identified A-Nu). s202 walk to the stone bridge: from (1344,512) `ne` x8 -> (1472,448) fires the gate scene. NOTE: the tick counter restarted at the load (t814 etc. are this session's replay ticks).
- s202 t814 Soldier: "Young mistress, you're back!" / t817 A-Nu: "Has everything been all right while I was away?" / t820 Soldier: "Same as always—those Black Miao come to pick a fight every few days. The night before last they even tried a sneak attack, but we drove them off!" / t823 A-Nu: "Has Mama been looking for me?" Soldier: "You slipped out without a word. The chief seems pretty upset this time." / t826 A-Nu: "Oh, it'll be fine! Whenever she sees me, she can't stay mad!"
- Dali map: s206 Central Plaza (gate arrival (352,1744)); s207 Market & Weapons house (door 3677 at the plaza SW, small room, two NPCs, no shop seen); s211 Nuwa Temple Forecourt (exit 3673 plaza NE (512,912)); s203 Nuwa Temple Hall (statue on the top platform ~(1184,736), not an event); s205 White Miao Chief's Hall (bridge exit 3672 (464,280) at the plaza N, guarded).
- s211 t67499 Guard: "Young mistress, bringing an outsider into the temple is against clan law." A-Nu: "I'm the chief's daughter. What I say goes!" s211 t67537 guard: "This temple houses the holy spirit of the Goddess Nuwa, and it's also the only water source left in the city." s203 t67865 guard: the statue "was washed down from upstream by a flood ten years ago... the very year Empress Wu passed away".
- s206 t69200-69224 SPY: passerby 3698 (448,944) doesn't greet A-Nu; she unmasks him: "You're a spy sent by the Black Miao, aren't you?!" / "Bah! You found me out, brat! Now I can't let you live!" -> fight Nunchaku Miao (A-Nu cast 308 on herself: poison 559 GONE, 已验证 party poisons=[]).
- s205 t71085 Guard stops Li: "The chief and the elders are in a meeting. Outsiders may not enter." A-Nu goes up alone. t71201-71279 council: White Miao Chief, Tang Yu (Han, "Brother Tang"), Gai Luojiao (Five Venom Beasts trainer). Key lines: t71246 A-Nu "I want to go into the Qilin Cave." / Chief "Absolutely not!"; t71255 "while I'm away, you're acting chief"; t71261 "Ever since the Water Spirit Pearl was stolen twelve years ago... Unless Empress Wu returned from the dead, it would all be in vain."; t71273 "Since King Wu has sent men to attack us, I'll fight him to the bitter end..."; t71279 "choose a brave, kind man for your husband". Shot shots/s136_chief_hall.png.
- s205 t71740-71825 Fire Qilin Cave guard brings a captured skulker; A-Nu: "Hehe... I've got it! Quick, follow me!" s206 t71933 Li: "Did your mother give us permission to take the Fire Qilin's horn?" A-Nu: "More or less. Just follow me."
- s206 t94114-94288 cave guard 3683 (1568,1024): "This is the sacred ground of the Fire Qilin Cave. No one may enter without the chief's permission." A-Nu: "I just came from Mama's, and that guard left before me. So how come I didn't see her anywhere on my way here?" ... "Nonsense! She must be slacking off somewhere. Go find her and bring her back!" / "I'll stand guard here for you. Now go!" / t94288 "Hehe... let's go!"
- s207 Gu shop (Shopkeeper 3719): Golden Silkworm King 9000 = +1 level. Bought 12 (+2 owned): A-Nu L36->44, Li L43->49. Buy mistakes from not reading the socket greeting line: 12 Demon-Eating Bugs, 5 Repel Incense.
- Side NPCs: s206 Xiaoyu "*Sniff*... I don't want Mimi to die..." / mother "There's no food left at home, so this kitten... we have to..." (t89891-89906, black cat 3700); hide-and-seek kids 3687/3688; s207 "let Daddy help you put your pants on" (t93220); kid 3699 "The chief called my daddy away... some kind of important meeting." (t69871).
- s212 Fire Qilin Cave - Outer Cavern: lava/sand cave; enemies Root Fiend, Fire-Eating Toad, Horned Imp, Thunder Dragon, Fire Flood Dragon. LOSS: dfs.py fought on without healing, lost to Fire Flood Dragon (A-Nu 175, Li 254 at the end; t~147428 "Victory and defeat are all part of a warrior's life. Please try again, great hero!"). Boss/duel note: it's a random encounter; the 3 earlier Fire Flood Dragon fights were wins from ~full HP. Fix: heal after every fight (s136/gw.sh).

## Session 137 (2026-12-24, headless) -- Fire Qilin Cave Depths, the Qilin, the horn
- s212 dark hollow 3797 drops into s200 "Fire Qilin Cave - Depths". Huge lava-brick maze; sand is NOT walkable here, only the dark brick lanes. Random fights almost every few steps (Fire Flood Dragon, bats, slimes) -- healed after every fight, no losses. Levels A-Nu 44->48, Li 49->53.
- Qilin 3543 sleeps on a lava floor in the SE (1584,1448), reached from the south lane.
- s200 t505425 Li Xiaoyao: "So this is the Fire Qilin? It doesn't look all that scary..." / t505428 A-Nu: "Hehe... I'm gonna pluck one of its whiskers." / t505431 Qilin: "ROAR! What a racket!"
- Boss: won first try (A-Nu Mountain God coop x4, Li Sword God x2, heals). Qilin ~260 dmg/hero/turn.
- s200 t506254 [Obtained Fire Spirit Pearl]. t506313 Elder Qilin: "No wonder my throat's been bothering me these past ten years—I had some strange pearl stuck in there."
- t506331 Elder Qilin: "You want my horn for a pregnancy remedy?! ... she might end up laying an egg instead of having a baby!"  t506334 Li: "An egg...? Um..."
- t506352 Li: "Her name is Zhao Ling'er. She's sixteen." t506355 Elder Qilin: "Ling? Mm... no doubt about it, then!" t506408 [Obtained Flame Qilin Horn]
- t506414 Elder Qilin: "It'll grow back in a few years... The last time was thirty-seven years ago, when your wife's grandmother gave birth to your mother-in-law."
- t506423 A-Nu: "Then... how do people have babies, anyway?" t506426 Elder Qilin: "Well... go home and ask your mother!"
- t506471 Elder Qilin: "Before you leave Dali, be sure to visit the Nuwa Temple." (next goal)
- Dali: bought new gear at the s207 weapon shop (Innkeeper 3715 in the house behind the farmyard). s208 flavor: A-Man and the Han Youth swear by a river that "already dried up" (s208 t606999) -- the drought again.
- Lesson: in Dali the east plaza pocket is closed; goalwalk walked into the same house doors 4x (added AVR radius). dfs counts old seen cells as walls -- a "done" after reuse means nothing.

## Session 138 (2026-12-24, headless) -- out of the east quarter, the Nuwa statue, sent back ten years
- Dali map 已验证: s206 east pocket -> SOUTH BRIDGE exit 3671 (1568,1728) <-> s208 Residential Quarter (512,464)/exit 3758 (496,456). The bridge region (1504,1696) connects WEST along the south to the plaza (dfs walked it to (336,1768)). s137's "pocket closed" was only the farmyard part.
- s208 exits: 3759 (1184,768) -> s209 Pawnshop & Armory armory room (shopkeeper 3782: Sky-Piercing Helm 19800, Spiked Bronze Armor 14800, Lotus Boots 6000, Dragonscale Boots 10000, Phoenix Cloak 15000, Qiankun Mirror 4900, Thunderfire Orb 1500, Immortal-Binding Rope 900); 3760 (928,544) -> s209 pawnbroker room (3781, sells only); 3763 (928,784) -> s209 couple's room (3785/3786). Bought Phoenix Cloak (A-Nu, DEF+52) + Dragonscale Boots (Li). A-Nu can wear NO boots.
- s209 t710221 Wife: "It was you who wanted to move somewhere remote and live a quiet life away from it all. Look at us now! The drought's so bad this place isn't fit for people." / t710224 Husband: "Who was it that said 'marry a rooster, follow the rooster'?"
- s208 t693065 Han Resident: "Ugh! Now even the only well has dried up." / t693120 Han Maiden: "Thanks to the White Miao's generosity, we Han and Miao get along just fine. But the Black Miao are different."
- s206 near the south gate: A-Nu stops you leaving: "Wait! Grandpa Qilin wanted us to go to the temple first. It must be something important."
- s203 statue (walk to (1184,752)) fires the cutscene: t727634 A-Nu prays; t727716 "What? Are you like those other foreign heathens who'd rather die than bow to our gods?" / t727725 Li: "When in Rome, do as the Romans do..." / t728021 Li: "I, the humble commoner Li Xiaoyao, have come at Elder Qilin's direction to pay my respects, Goddess..." / t728076 Li: "This statue's face looks just like Ling'er!" / t728086 "She... she seems... to be calling me..."
- s201 t728320 Li: "Y-you... are you... human... or... a ghost?!" / t728323 Empress Wu: "Li Xiaoyao... answer me. Do you truly love Ling'er?" / t728332 "Even though... she isn't human?" / t728335 Li: "My Ling'er is a fairy in the mortal world." / t728344 Empress Wu: "I want you to go back ten years and do what you must..."
- s227 t728454 "10 Years Ago - Nanzhao Palace Exterior": Li alone. Shot shots/s138_ten_years_ago.png. Save agent_play_ch3_s138_b.json.
- s227 t729807 Black Miao Soldier: "By order of the Cult Leader, all of the Queen's followers are to be killed!" / t729810 Woman: "have you forgotten King Wu altogether?! You won't even spare the little princess!" / t729816 "Your rotten Cult Leader is the real monster! You don't believe Empress Wu, yet you swallow that old fiend's lies!" / t729825 "Oh! A Han who slipped through the net?" -> fight 2 Burly Miao (Li solo, easy).
- t730592 Woman: "This is Nanzhao, capital of the Black Miao." / t730598 "I must take the princess away... Young man, take care of yourself." / t730621 "Du'er... fly!" (a bird carries them off) / t730839 "This Han dog must be her accomplice! Take him to the Cult Leader!" -> fight 3 Miao Spearman.
- t731378 Li: "Every time I cut down a bunch of these grunts, another bunch shows up. This can't go on... Hmm... I've got it..." / t731461 "Heh... not a bad look on me." (Li in a Black Miao uniform; shot shots/s138_f.png from agent_out)
- s227 t731904 Li (disguised): "I... I'm new. I got separated from my squad." / t731913 Soldier: "The Cult Leader has urgent business and wants all brothers to report to the palace. Ride back with us on our boat."
- s235 boat: t731976 "looks like the flood's risen even higher. At this rate, even the palace might go under." / t731982 "I hear this disaster is all Empress Wu's doing." / t731988 "who'd have thought Empress Wu, so loved by our people, was really a snake witch?" / t731991 "Legend says disaster always follows wherever a snake woman appears." / t731994 "the king and that witch have been married for years. Can he really bring himself to execute her?" / t732003 "go report to the palace yourself."
- s235 Flooded Nanzhao Street: rooftop walkways. East part (x1136..1808) looks closed to dfs; the way west is a 1-cell link near (1056,1392) (`talk 4396` walked through it). Exit 4382 (192,928) -> s229 Palace Forecourt (1216,1504).
- s235 t766339 Villager: "This is divine punishment!... I heard the Queen is the one to blame—it's her sorcery!" / t766354 Maiden: "back when the Queen was a White Miao priestess, she could call wind and summon rain." / t784915 Maiden: "Our people all follow the Moon Cult, but the Han say their gods are greater" / t850491 Kid: "The grown-ups all say Empress Wu is a wicked witch, but... she's always been so nice to us!" / t850536 Maiden: "I heard the king ordered all the Han in the land arrested."
- s229 Palace Forecourt rally (walk north to ~(1024,944)): t876899 Elder Shi: "What are you all gathering here for? This is the royal palace. Do you mean to rebel?" / t877276 Moon Cult Leader: "Our city walls are drowned beneath the flood... And who is to blame for all this?!" Soldiers: "The snake witch!!" / t877364 "Today, the king must order Empress Wu executed before all, and everyone who sides with her must be wiped out!" / t877380 "Kill! Kill! Kill!" / t877430 Elder Shi: "Cult Leader! This is treason!" / t877433 "To save the nation, one must use extraordinary means." / t877439 "Elder Shi, this is no concern of yours. I'll bear all the consequences!"
- s229 -> s236 "10 Years Ago - Palace Square" (dfs walked in; entry exit not recorded, 猜测 s229 4273 (1328,744)): severed heads and fallen bodies on the square, bound kneeling women (4430/4431). s236 exits 4399 (592,1624), 4400 (464,1224), 4402 (1696,1440), 4403 (960,1056) -> s237 Throne Room (288,1456), 4404 (1344,1248).
- s237 Throne Room: t1012115 Li to a guard: "I... I'm here on the king's orders to deliver a message to Empress Wu." / Guard: "Oh... go on in!" (guard 4450 ~(1568,1280)). Corridor se -> exit 4447 (1824,1456) -> s228 "10 Years Ago - Palace Inner Hall" (544,816), stone-wall corridors.
- s228 Inner Hall cell (4269 at (1408,1056), Empress Wu kneeling 4271): t1054217 Li: "Your Majesty, there's a huge crowd outside trying to force the king to execute you!" / t1054220 Empress Wu: "If I flee, won't that prove I'm the witch who's ruining the nation, just as they say? If my life can buy peace for this country, then... my death will be worth it." / t1054226 "All I want is for my daughter to be safe." / t1054493 Li: "If I hadn't held off the soldiers so they could escape on a Phoenix, they'd have been killed." / t1054496 Empress Wu: "Young man... who exactly are you...?" / t1054499 Li: "Never mind who I am. Just trust that I'm here to help you."
- t1054508 Empress Wu: "the king confiscated my staff and locked it in the underground palace beneath the royal palace. Please retrieve my [Sky Serpent Staff] for me first." / t1054514 "Elder Shi guards the underground palace. If you meet him, just tell him Qing'er sent you to pick a lotus flower." (QUEST: Sky Serpent Staff, underground palace)
- Blog angle: Li came to pray for his wife and walked into her mother's last days -- and he's the stranger who saved the baby princess (Ling'er) that the old woman flew off with.

## Session 139 (2026-12-24, headless) -- hunting the underground palace
- Mapped every exit of the 10-years-ago palace: s236 Palace Square links s229 forecourt (4399), s239 "Palace East Room 1" (4400; a long stone corridor with Miao-script tablets, dead-end tablet room), s237 throne room (4403 main door, 4402 south door), s238 "Palace West Wing" (4404; small room, stairs, two tablets). Nothing found by dfs or `search`.
- s238 West Wing: stepping onto the stair landing (880,1528)/(896,1536) fades the screen (cutscene, no text) and puts Li back at (832,1520). Shot shots/s139_cs.png (mid-fade), s139_e.png (the room).
- Lines: s237 t1242165 Palace Guard: "I'm a Moon Cult follower too, but the Queen has always been good to the palace servants. I don't think she's wicked, so I'm not taking any side." / t1242185 Guard: "So what if she isn't human? Everyone has seen what kind of person she is!" / t1242380 Guard: "They say the Queen is a demoness, half human and half snake. Who knows if it's true? It could be a charge the Moon Cult made up."
- s236 t1239509 Executioner: "Chopping heads is my specialty. I can lop off a hundred and twenty in a day without my arm even getting tired." / t1322234 Soldier: "Revolution demands blood! Of course, it's the Han who'll do the bleeding, and us who'll do the living." / t1075916 Han Captive: "*Sob*... I don't want to die..."
- s229 t1240228 Soldier: "This palace was built by the late king. It's fifty years old." / t1305975 "The rain finally stopped today."
- s235 t1329610 Miao Maiden: "Thank goodness the Cult Leader's powers are so great. He warned everyone to take shelter in advance, so nobody drowned." / t1330091 Kid: "The grown-ups all say Empress Wu is a wicked witch, but... she's always been so nice to us!" / t1330025 Miao Villager: the Han merchants cut the sacred forests -> the mountain god sends landslides and floods.
- s228 t1310499 Empress Wu (again): "Brave warrior... please be careful..." (no new hint).
- Stop: agent_play_ch3_s139_stop.json (s236 (640,1600)). Replay ch3_s139_b.repal.

## Session 140 (2026-12-24, headless) -- East Room 2, still no way down
- s236 Palace Square, SE corner: exit 4401 (1328,1704) -> NEW s240 "10 Years Ago - Palace East Room 2" (十年前·王宫东厢二). A closed ring corridor around a solid block, carved Miao-script tablets on every wall, nothing to pick up, `search` at a tablet: nothing. Shots shots/s140_east_room2_tablet.png, s140_east_room2_corner.png.
- Chinese names checked with `lang hans`: s228 王宫内殿, s229 南诏王宫前院, s236 王宫广场, s237 王宫正殿, s238 王宫西偏殿.
- s238 West Wing stairs go down below the floor (shots/s140_west_wing_stairs.png); stepping onto them still fades and returns Li to the landing (shots/s140_stairs_fade.png). No text.
- s236 t1516071 Han Captive: "*Sob*... I don't want to die..." / t1516252 Executioner: "So many to kill in one day... even my hands are starting to shake." / t1516441 Soldier: "Revolution demands blood!..."
- s228 Inner Hall: the SE is a sunken stone pit with water below the walkway (shots/s140_inner_hall_pit.png), not walkable.
- Blog angle: Li walks every corridor of a palace that is busy executing people, reading walls he can't read, looking for a door that won't let him in.

## Session 141 (2026-12-24, headless, v0.6.18) -- underground palace, Sky Serpent Staff, escape with Empress Wu
- s243 地牢三 t139295-139385: Elder Shi (石长老, 独眼红背心白发老者 4484) in the dungeon: 李「您是石长老吗？」石「正是老夫，你找我什么事？」李「是青儿找我来摘一朵莲花的」石「哦．．．．你进来这里可有被人看见？」李「我这一路都很小心 应该是没有被别人发现」石「娘娘的蛇杖就放在此地下宫殿的尽头。你小心点∼千万别被教主的手下发现」 (password given automatically, no choice)
- s246 王宫地牢(天蛇杖) (door 4503 in s244 at (752,632), approached from (736,672) ne/nw): 取得天蛇杖 from 青蛇缠绕的木杖 4564 @1504,640, no guardian fight.
- s228 t563879 李「娘娘∼我拿到天蛇杖了」 (talk to the cell gate 4269) -> s234 十年前·王宫内殿(逃亡): t563942 李「娘娘．．有件事 我不知道该不该问」巫后「你有什么要求就说吧」李「不∼我并不想要求报酬 而是想问您．．您还爱巫王吗？」巫后「．．．．．．」李「您不便回答那就算了」巫后「我仍然像当初一样爱著他．．不管他今天对我们母子做了什么，毕竟∼他给了我这八年来幸福快乐的日子．．」李「我想你丈夫不至于那么绝情才是。那什么教主的不是好东西，我猜都是他在搞鬼」「找机会我一定想办法揭穿他的阴谋，还您的清白。让妳们一家人团聚」巫后「唉．．你的好意我心领 我自己不敢抱这种希望了」 (t563963)
- s234 t564159 escape blocked: 巫王「他们都说∼妳不是人、而是妖 妳说，我该不该相信妳呢？」巫后「臣妾．．臣妾对大王的忠心天地可表，神人共鉴 臣妾绝无害大王之心啊！」拜月教主「大王！不必听她狡辩 事实证明一切」「属下就让她在您面前现出原形，让她伏首认罪！」巫王「．．．．」「你动手吧！」(t564270) 巫后「大王．．！！」教主「妖女！现出原形吧！」李「哇呀∼！！」「你们想动她，先过我这一关！」教主「小子，你算哪根葱？」巫后「你敌不过他们的，快跟我走！」(t564481) -> s233 十年前·地下水道(水魔兽). 巫后 L48 810/790 joined the party.
- s233 t567525 教主「哈哈哈∼想水遁？你们就等著变成我的水魔兽的饵食吧！」巫后「你．．！你竟然真的在培养邪魔兽？你可知道这会召来多么严重的灾祸吗！？」教主「只不过引来小小的洪水罢了…全族的人都相信妳就是那兴风作浪的妖孽 为了平息天神的愤怒 妳只有一死！」巫后「果然∼这一切都是你算计好的！？」教主「呵呵∼这就要怪妳不是人类 没有人会相信一只蛇妖的话」 -> BOSS 八头蛇 (Eight-headed Snake): T0 Wu 梦蛇295 + Li 酒神370 (uses ALL MP), then Wu 雷神320 x2 + attack: won in 4 turns, exp 3050. After: 李「这丑家伙还在动！？」巫后「水魔兽遇水则生 只在水中牠就是不死之身 不管把牠砍成几截也没用」李「哇．．那只有逃啦！」(t567814)
- Lessons: the dungeon's dark areas are LOWER floors (walkable), brown are raised; the way down is a lift plate (step off and on). dfs RESUME after a fight drags you back along its old stack. The sewer boss respawns and chases; four losses all came from fights where we started hurt.

## Session 142 (2026-12-24, headless) -- s233 -> s231 deep sewer, the snake chase
- s233: snake fight at (1200,216) (won), sw 6, routefollow over the main agent's scouted route; one more catch at (880,1464), first try lost (fw.py: Wu spent turns on 308 cures, Li KO), retry won with a hand policy. Exit 4349 -> s231 十年前·地下水道深处 (320,368); the snake follows into s231 and a fight starts on arrival.
- Discovery: Li's Wine God 370 shows 「酒不足，无法召唤酒神」 (s231) = needs wine; in S141 it worked (wine then). 女娲石 is Max DEF+3, not a revive.
- Boss analysis (snake, every catch): it hits Wu for ~800 in one blow; losses all = Wu dead + no revive item. Fix that won every later fight: Li T0 True Qi Shield 310 on Wu, Wu self-heal at 75%, Li heals Wu at 70%, Li Sword God 363 + Wu Thunder God 320 for damage. Each win = 3050 exp: Wu L49->L61, Li L54->L67.
- s231 layout: diagonal 2-wide ledges over black water, many dead ends; chests 雪蛤蟆 4317, 金蚕王 4318, 银杏子 4320, 八仙石 4321, 傀儡虫 4323, 女娲石 4324. East part (x>1616) and far SE unexplored; exit not found. dfs loses its stack at every snake retry (RESUME refused).

## Session 143 (2026-12-24, headless, v0.6.18 + packs_v11)
- s231: followed the main agent's scouted route (98 steps, blog/s231_route_to_exit.txt) via tools/s143/go231.sh: NO snake catch on the way. At the exit cell (352,1408) cutscene: 李逍遥「可恶∼无路可逃了！」, 巫后「你退开∼我来对付牠！」「年轻人∼虽然我还不知道你…」「日后∼如果你遇到我的女儿…」「去吧！」; 巫后「妖孽！你我原本都不该存在这…」 李逍遥「娘娘．．．？！」 -> Wu leaves the party (sacrifice); s232 王宫外(水患后): the snake is turned to stone in the water; golden phoenix 4348. Shot shots/s143_s232.png.
- Talk phoenix 4348 -> flies Li to s247 十年前·十里坡山顶 (960,736). A boy (小孩) 「哗！你是仙人吗？」「仙人，请你帮帮忙」.
- s249 十里坡山神庙: boy 4592 「她们就在里面，不过你要小心」「那小妹妹好凶喔」. Inside: little girl 4591 (young Ling'er) + 老妇人 4589. 小女孩「不要过来∼我打你喔！」『火来！』「你们欺侮阿娘、害姥姥受伤」; 老妇人「没什么∼只是脚踝扭伤了」「请你拿著这条手绢到港口边…」 -> 凤纹手绢 #292 (信物). Light pillar 4593 in the temple (sw of the women; teleport? not tried).
- s247 trap (已验证): dfs (2-unit strides) called s247 "done" twice with only the temple exit; the dead ends at (304,872), (800,1808), (272,1256), (1472,1232), (1120,272) are real grass walls. The way out is a 1-cell trail on the EAST edge: (1488,920) se -> (1504,928) se -> s250 十年前·十里坡山道 (208,184). Found by tools/edgeprobe.py (TRYALL single steps over the seen set) after ~350 probes. Lesson: when dfs says done and no exit, run edgeprobe before anything else.
- s250 十年前·十里坡山道: big hill road (5300+ cells x192..1840 y128..1912), yellow-black giant bees (振翅飞行的黄黑巨蜂) on the map + random fights every few steps (Li L67 one-shots them). dfs again ended in dead ends; edgeprobe (tools/s143/eploop.sh, BOX=330,210,... to keep away from the s247 exit 4595 at (160,144), which the probe walked into twice) found the exit at the far SE corner: (1824,1904) se -> (1840,1912) -> s248 十年前·盛渔村 (352,1184). Shot shots/s143_s248.png.
- s248 十年前·盛渔村 (Li's home village, 10 years ago): washerwomen 旺财嫂 4586 / 来福婶 4587 gossip about the Li family and their rascal boy 小李子 (「那小鬼活像是个小流氓似的」「其实那孩子本性并不坏」「唉．．其实小李子也蛮可怜的」). Exit 4581 (1264,600) -> s251 十年前·盛渔村客栈: little girl 4622 = young 丁香兰: 「客人∼对不起，老板娘有事…」「不是，因为李家哥哥不见了」; 李逍遥「原来香兰姐小时候就这么乖巧」. So the boy at the mountain temple (4592) is young Li Xiaoyao himself (猜测, strongly hinted), and the inn is waiting for him.

## Session 144 (2026-12-24, headless) -- the harbour, 灵月宫主, young Li's marbles
- Temple s249 revisited: the boy 4592 「那小妹妹好凶喔」, the girl 4591 「你要是害姥姥，我就打你！」, 姥姥 4589 「拜托你了．．．」 (repeats only). Light pillar 4593: nothing.
- s248 exits: 4583 (960,1136) / 4584 (1520,1368) / (1264,968) all go into s253 王小虎家: 来福伯 4634 「哦∼李公子，你回来啦？」「啊．．对不起，我认错人了」; 老王 4632 「哈哈！我老王祖上有德，让我终于生个胖儿子啦」 (s253 t1912902); 王婶 4633 「这孩子哭的时候嘴张大大的，活像头猛虎似的，咱们就给他取个小名叫小虎子好了」 (t1912915). The village edges are fences/forest; the harbour is reached by a hidden 1-cell path at the EAST edge (1632,1136) ne -> exit 4579 -> s254 十年前·盛渔村码头 (edgeprobe found it, after ~1000 probes).
- s254: 船商 4640 「公子∼我的船运行缺人手，您愿意来我这工作吗？」. `use 292` next to him (s254 t1992506): 「你怎么会有这条手绢？」 李逍遥「是一位苗族打扮的老妇人交给我的，她说：她带小青的女儿来找灵月宫主」 灵月宫主「贫道正是灵月，请问公子公主在什么地方？」 -> temple scene s249 t1992576-641: she heals 姥姥; 小女孩「阿姨，是不是我学会这法术坏人就不敢欺侮我阿娘了」 灵月「水月宫的法术是用来救人，而非与人争斗的，妳可要记住这句话」; 姥姥「殿下，以后这位阿姨就当妳的师父好不好？」 -> dock s254 t1993046-079: 李逍遥「您相信时光倒流吗？」 灵月「相信．．有一种法术叫回魂仙梦，可以使人在梦中看到过去」 李逍遥「如果这是场梦，那么∼该如何结束这场梦呢？」 灵月「如果这是场梦，当做梦的人在梦中满足他心底的愿望时，自然而然就会回到现实中了」; 小女孩「姥姥∼阿娘呢？」 灵月「…灵儿在仙灵岛等她…」 赵灵儿「喔．．．．」. Then 李大娘 (t1993379): 「请问你有没有看到我家的小李子啊？」「这孩子不知又死到哪去了」. Shot s144_aunt.png.
- s257 木匠铺 (door 4636, NW part of s254): 木匠 4650 「最近生意越来越差，都被对面打铁的给抢走了」, shop: 木剑 50, 籐甲 400, 木鞋 80, 草鞋 30, 皮帽 390, 发饰 60.
- s247 (back hill): 秀兰 4577 「大哥哥∼你有没有看到李家哥哥呀？」「大娘叫我来找李家哥哥，他再不回家，会被打屁股喔」 (t1996175). Chest 4576 at about (1152,1632): 「箱中有若干童玩」 李逍遥「啊∼这颗珠子不就是．．」 小孩 4578 「喂！不许动我的东西」「那是我爹给我的！」 … 「我不要钱，你把你的宝剑给我，我就把这颗珠子送给你」「我要练成绝世武功，出去找我爹娘！」 李逍遥「那．．这样吧，我给你一把木剑」「可以∼只要是剑就行了」 (s247 t2003735-4034). 老邢's hint was right: young Li is on the back hill by the temple.
- Lesson: again the exit was a 1-cell map-edge path that dfs, the scout BFS and screenshots all missed; edgeprobe found it. Run edgeprobe early on every "closed" map.

## Session 145 (2026-12-24, headless) -- the wooden sword, back to the present
- s257 木匠铺: 木匠 4650 「公子∼你要买东西吗？我这家店的价格最公道了」; bought 木剑 (50 文). Door into s257 from s254: (416,1344) ne.
- s247: young Li 4578 「木剑呢？不是说好要给我一把木剑吗？」 李逍遥「瞧∼这不是拿来了？」 小孩「好∼交换！」 -> 得到水灵珠 (女娲降伏雪妖后，禁制雪妖于内的宝珠; 合体法术 风雪冰天). So the dreamer's wish: the marble his father gave him (猜测: tied to Li's lost parents).
- Cutscene -> s203 大理城·女娲神殿大堂 (present): 阿奴「娘娘啊．．阿奴诚心向您乞求」 李逍遥「咦∼我回来了吗？」 阿奴「啊∼　逍遥哥哥！」「呜．．．太好了．．」 李逍遥「乖∼别哭了」 阿奴「你到底跑到哪去」 李逍遥「这就说来话长了」 阿奴「对了∼你看！」「小凤凰孵出来了」 -> 得到金凤凰蛋壳 李逍遥「这么快？」 阿奴「哪有∼你一失踪就是一个月」 李逍遥「我这一去竟然这么久？」 (all around replay tick ~2043000; ch3_s145_a.repal). Shot s145_back.png. 阿奴 L48 rejoins.
- CHAPTER_END: the 10-years-ago arc (Wu's sewer sacrifice, the handkerchief, 灵月宫主, the marble).

## Session 146 (2026-12-24) player notes
- s203 -> Dali -> s174 (t~2.30M): Granny 「两种圣药都拿到了吗？」; 阿奴「水灵珠！？逍遥哥，你是从哪里找到的？」; 李逍遥心里想「总不能告诉她们是当年我爹娘偷走的吧」. 数月后: baby girl 李忆如 (灵儿: 「这个孩子，等于是月如姐姐牺牲性命换来的」). Granny's errand: 36 傀儡虫 from 试炼窟 (「如果不小心被困在洞窟中，记得用土灵珠脱身」).
- Boss-ish fight at s215 (1168,360): 盖罗娇 + 五毒巨蝎 (咒蛇 ~200, 瘴气 poison). Won solo with heal 299 / 御剑术 345 alternation (Li alone then; 阿奴 joined after: 「盖姐！妳这是做什么？」). Lesson: `next` during a battle ATTACKS; use bt.py/boss.py.
- Cave facts (已验证): s218 pit plateau reached by exit 3920 from s217 has no exit; 土灵珠 `use 267` (equipped on 阿奴) teleports to cave start s215 (832,736). Monsters do not respawn within a visit cycle; frogs/toads/spiders/snakes drop 傀儡虫.
- After delivery: 灵儿 rejoins; Dali s202 became 战后南门 s259 with a Black Miao attack aftermath.

## Session 147 (2026-12-24) -- Nuwa temple (siege): Ling'er's mother's spirit; the altar is still missing
- s259 gate -> s260 plaza -> s263 forecourt -> s265 temple. Soldiers: 「Hold the temple to the last man!」 (s263); Gai Luojiao 4835 (s263): "Young Mistress! Hurry inside the temple for shelter". Tang Yu 4859 (s265): "Miss A-Nu! Thank goodness you're safe!".
- s264 Queen's Spirit cutscene (trigger: `se 2` from (1200,744) in s265): Empress Wu: "Ling'er... my child. You've been through so much." / "...carry on my last wish: to dissolve the hatred between our two peoples with love." / Zhao Ling'er: "Mother...!" / "Let's go to the altar! I'll do as Mother did and cast the spell to pray to heaven for rain. Once the drought ends, no one will have to fight over water anymore!"
- After: White Miao Chief 4855: "You are the very image of Empress Wu reborn!" Ling'er: "Leave everything to me. I will put an end to this war."
- Dead ends checked: see RESUME s147. Lesson: exit events can be in-scene stair jumps (positions jump 48+ px per step); `search` works on the statue.

## Session 148 (2026-12-24, headless) -- the Nuwa Altar found, silent so far
- s265 temple exit 4842 @(1824,1136) at the far east end -> s272 "Dali - Nuwa Altar (Siege)" (arrive (480,1488)). nav.py from the temple entrance walks there in one go. A long causeway with vine pillars, stair jumps 4930-4935, terraces, and a square stone altar top with a raised centre (shots s148_altar.png, s148d.png).
- Swept every altar cell (TRYALL step-1 dfs), searched the centre: no event, no cutscene yet. Chief 4855 after: "But... how can you possibly do that?"; Tang Yu 4859: "Miss A-Nu! Thank goodness you're safe!"
- Side finds: plaza exit 4715 (1712,824) -> s273 Fire Qilin Cave Outer (Siege) -> s266 Fire Qilin Cave Depths (Siege) (S147's unknown s266 was the cave, not the altar). Plaza fights: Miao Brawler / Miao Spearman / Burly Miao / Whip Miao Maiden / Miao Maiden, all easy; Li L70, Ling'er L36, A-Nu L51.
- Lesson: S147's "dead-end corridor, dfs closed" in s265 was wrong: the altar exit sat at the corridor's far end. Exit triggers are wider than the event cell (dfs at (1744,1176) dropped straight into s272).

## Session 149 (2026-12-25, headless) -- Dali siege: sweeping for the altar trigger
- s266 Fire Qilin Cave Depths (Siege): edgeprobe mapped 5353 cells (S148 saw 978); the Qilin's old floor (1584,1448) is empty, no events, no fights. The exit 4867 trigger zone is several tiles wide.
- s259 gate t~2348xx: White Miao Soldier 4696: "The Black Miao unleashed demonic beasts in their assault! General Gai escorted the Chieftain and the civilians as they fell back into the temple." 4688: "The Black Miao troops appeared out of nowhere! All of Dali is in complete chaos, inside and out—our units have lost all contact with one another!" Dead soldiers: "The body of a fallen soldier."
- s263 forecourt: 20 soldiers "Hold the temple to the last man!"; Gai Luojiao 4835 "Young Mistress! Hurry inside the temple for shelter—the Black Miao have breached the city! ... Not a single enemy will set foot inside!"
- s265 temple guard 4858 (girl in red headscarf, foot of the stairs (912,1240)): "This is the entrance to the altar, the sacred ground where generations of our high priestesses prayed to heaven for blessings." then "But... this altar has been abandoned for a long time."
- s265 hall: 4856/4857 "We stand or fall with the temple!"; 4860 "It's bad enough you Miao are slaughtering each other—why won't they spare us Han folk either?!"; 4861 "The moment the Black Miao breached the city, they cut down everyone in sight like reapers from hell. I barely escaped with my life, but my husband..."; 4862 "Waaah... The Black Miao soldiers killed my mom and dad!"; 4864 "Sob... I'm so scared... I don't want to die!"; chief 4855 unchanged.
- Plaza exit 4713 -> an empty s268 room (table, benches). Altar platform: search at every blocked edge, nothing. Ling'er L37, Li L71, A-Nu L52 from plaza fights.

## Session 150 (2026-12-25, headless, v0.6.18) -- THE ALTAR PUZZLE SOLVED: rain ritual, Ox Demon, into the Nanzhao Palace undersea passage
- s272 tablet 4924 at (896,1136): stand (912,1144) face nw, `search`: "There's a small round hole in the center of the stone tablet, and words are carved on its face..." then
  Stone Inscription: "Maiden of the serpent mark, body of the holy spirit: in the west she slew the Wind Fiend, in the Eastern Sea she slew the Thunder God, in the southern hills she bound the Earth Demon, in the northern wastes she subdued the Fire Fiend. At last she quelled the great flood, and the earth was reborn." (s272)
- `use 260` (Sacred Spirit Pearl) facing the tablet: pearl consumed, five hexagonal pedestals 4925-4929 appear ("At the top of the stone pillar is a hemispherical hollow.").
- Solution (screen up = north): west 4925 (1008,1048) Wind 263 (stand 1024,1056 face nw); east 4927 (1264,1048) Thunder 264 (stand 1248,1056 face ne); south 4928 (1136,1112) Earth 267 (stand 1152,1104 face sw); north 4926 (1136,984) Fire 266 (stand 1152,992 face nw); centre 4929 (1136,1048) Water 265 last (stand 1152,1040 face sw). Unequipped Water (Li) / Earth (A-Nu) first by equipping another accessory (Vajra Pearl 261 on Li, Longevity Gourd 269 on A-Nu).
- On the water pearl: s258 "Nuwa Altar (Rain Ritual)": "Ling'er recites the rain-calling incantation." Ling'er: "O gods of heaven and earth, in the name of Nuwa's holy spirit, I beseech you: grant new life to this land!" -> rain cutscene s261 South Gate (Rain), s274 plaza, s275 streets, s276 temple (Miracle Rain): Soldier "Whoa! Run for it! Goddess Nuwa has appeared!", Moon Cult Leader "No retreat! Not one of you leaves!", Ling'er "Thank goodness...". MISSED: ~25 lines after that were skipped by a broken grep loop (my bug); they are in replay ch3_s150_b (between the rain and the Ox Demon fight, s276 -> s258 -> s262).
- Boss Ox Demon (s262 Nuwa Altar (After Rain)): 2 rounds of Ling'er War God 351 + Li Sword God 363 + A-Nu Blast Gu 374. Easy.
- After: A-Nu "Someone must be controlling that beast from behind the scenes. Let's go find whoever's pulling the strings!" Ling'er "......" Li "Ling'er... is something wrong?" Ling'er "It's nothing..." "What I have to face... I'll have to face sooner or later." "Let's go." -> s291 Nanzhao Palace - Undersea Passage 1.
- All 6 pearls came back to the bag after the ritual (260, 263-267); re-equipped Water on Li, Earth on A-Nu.
- s291 -> exit 5222 (1856,528) -> s292 Undersea Passage 2 (arrive 208,1800). Chest 5249 in s291: Ghost Head Staff. 'o' events (5240,5243-5248...) give nothing on talk.
- s292: big cave, many fights (Ox Demon, Flood Dragon, Xingtian, Beast Warrior, Snake Charmer...). Exit 5252 at (1840,552) next to chest 5301 (1808,504) on a ledge that the mm BFS says is reached by the long `ne 42` ledge from (1136,840).
- s292 lost once to a roaming Ox Demon under pal.py auto-fight (MP drained to 9/27, HP ~200 each); in-game retry, then boss.py (War God + Sword God + Blast Gu) won in 3 rounds. Lesson: auto choose() is not enough for Ox Demons; nv.sh now routes them to boss.py and tops MP up with Royal Jelly.
- s292 maze (not solved): the forward exit 5252 (1840,552) is on a lower ledge; all reachable ledge ends checked by hand are dead ends (1584,984), (1664,736), (864,1776), chest ledge (1792,512). Map picture blog/s150/mm292.png (green = reachable, yellow = seen but unreachable). Levels gained: Ling'er 37->42, Li 71->74, A-Nu 52->55.

## S153 (2026-12-26)
- s291 three sprite-less npc objects: 5248 (1248,768) hidden chest = Phoenix Cloak (STORY "Obtained Phoenix Cloak!"), 5250 (320,352) = Venom Dragon Gall; 5247 (176,760) chest on an unreachable parallel ledge (6 sw-steps past the dead-end tip (288,704)). Same geometry as s292's exit 5252 ledge. edgeprobe2 in the west box: no hops. Roaming monsters leveled the party to L55/L85/L66.
- Tooling lesson: nav.py/edgeprobe2 are unreliable here (bogus mm links; probe hung in a battle). s150/mw.py (BFS + blocked-edge learning) works.

## Session 154 (2026-12-26, headless, v0.6.18) -- the missing corner: exit 5252 reached, into the Nanzhao Palace dungeons
- s292: the "unseen blocks" list from mm_292 mostly meant the map's black void border (the minimap prints void as blank, ab/nav skip blanks). The real gap was 3 cells at the far east edge, (1760,976)/(1776,984)/(1760,992), between the band tip (1744,1000) and ledge B's south tip (1744,968). Nobody had ever stood near (1744,1000), so they never showed up. Standing there, the minimap showed the band turning north-east; `ne 3` -> (1792,976) and up the ledge to (1808,584); `ne 2` + `ne 1` -> 5252 -> s293 Undersea Passage 3 (240,1736). Think caption: "The far east edge of this ledge was never on screen..." (shot s154_found.png, s154_ledge.png).
- Lesson: "not connected" from mm BFS only covers cells someone has seen on screen. Before calling ledges unreachable, stand at EVERY band tip, edge tips too, and re-absorb the minimap.
- s293 -> exit (304,280) -> s279 Nanzhao Palace - Undersea Hub: dark open floor, stone causeways, torches, a big swirl emblem on the wall by the arrival. Exits to s288 Dungeon 4, s290 Dungeon 6 (x2), s293.
- s290 Dungeon 6 chests: Azure Dragon Armor (DEF+90), Taiji Sword ("Personal sword of Taoist Patriarch Zhang Ling", ATK+158 MAG+90), Nether Serpent Staff. Torches are 'blazing fire flame' objects (not chests).
- s288 Dungeon 4: a poison/Gu storeroom, 10 chests (Golden Silkworm Gu, Three-Corpse Gu, Peacock Gall, Crane-Crown Poison, Shadowless Poison, Blood Begonia, Heartbreak Grass, Jade-Blood Silkworm, Stealth Gu, 9 Gu Worms) + one empty ("An empty chest..."). Bag text: Seven Deadly Gu chain: Crane's Crown <-> Blood Begonia cure, Peacock Gall cure Golden Silkworm Gu, etc.
- Fights: roaming Ox Demon (boss.py won after auto-fight drained MP); "bearded soldier" groups = Dark Shaman + King Wu's Guard: auto-fight LOST once ("Victory and defeat are all part of a warrior's life. Please try again, great hero!" -> retry), boss.py (War God 351 / Sword God 363 / Blast Gu 374) won in 2 rounds. Loss log: auto choose() spammed coop + attack, used 2 items, HP 249 each at the end; enemy HP unknown. Fix: every fight through boss.py.
- s287 Dungeon 3 (2x Life-Extending Dew), s289 Dungeon 5 (Soul-Redeeming Lamp, Soul-Reviving Incense, Snow Lotus Seed, Sky-Piercing Helm, Dragon Saliva Herb, Celestial Dew; scorpion/bat 'objects' wander), s285 Dungeon 1 (lion platform lift 5065, 5 doors north to s286), s286 Dungeon 2 (Spirit Gourd Elixir, Royal Jelly, Puppet Bug; chest 5102 unreachable on a lone cell next to a never-seen central hole).
- Stop: s286 (1264,552). No story scene yet in the palace; way forward unknown.

## Session 155 (2026-12-26, headless, v0.6.18) -- around the walled hole in Dungeon 2
- s286: the "hole" in the middle of the north area is a walled block. Its SE face is the long corridor down to exit 5085, a stone wall with small barred windows (shots s155_hole_se, s155_c, s155_d). Searching facing the wall at every corridor cell: nothing. From the NE band the inside renders as pure black (s155_l2/l3); from the west band a floor strip shows past a double wall (s155_g/h). Chest 5102 + two soldiers + a ghost are placed inside. No way in found.
- s285: exits 5069 and 5070 both drop you at the same s286 corridor cell (1168,1048) (walked both).
- s279 hub: sprite-less npc 5019 (1088,1744) does nothing (stood on it, talked, searched). Green ghosts are monsters (Beast Warrior). s290: the two sprite-less objects on the north room's walls (5215, 5216) answer nothing to talk/search.
- s288: chest 5168 is the empty one ("An empty chest..."). Chest 5169 sits on a causeway block cut off by water (s155_n). s288 and the hub are causeways over dark water and the minimap prints water as walkable, so the mm tools lie there.
- Levels: Ling'er 60, Li 91, A-Nu 72 (roaming fights). Stop: s290 (1648,648).
- Lesson: HD shots are expensive in tokens; scout with `shot --small`, keep HD for blog beats.
- s279 hub: the "swirl" by the s293 passage is a huge carved serpent circle on a wall right above the opening (shots s155_swirl, s155_swirl2). Facing it from (1456,632): search nothing; all 6 pearls "No effect." Looks like a sealed gate.

## Session 156 (2026-12-26 night, headless)
- s289 exit 5173 (912,1912) (verified by walking): goes straight back to s287 Dungeon 3 (1136,952), next to 5108. Lead closed.
- Hub (1392,600) north of the serpent wall: the floor ends at a dark void edge (shot s156_hub1). Hub exit 5009 (1472,656) is the pit under the serpent wall -> s293 (mw2 walked into it by mistake; fenced in /tmp/blocked_279.json).
- mw2.py does not check the scene: when a walk leaks through an exit, it writes the new scene's blocked edges into the OLD scene's file. Clean /tmp/blocked_<sc>.json after any leak.
- s288 chest 5169 REACHED (verified): route from the causeway tip (1104,616) [mw2 path via (912,712) ne 12] -> `nw 10` -> (944,536) -> `nw 3` -> (896,512): here `ne 9` opens (never seen before) -> (1040,440) -> `ne 2` -> (1072,424) -> `se 4` -> (1136,456) facing the chest: Demon-Eating Bug (x14 now). The chest stands on the pillar west of the (1264,584) causeway. Viewport is 320x200 world px (small shot = 2x): earlier "chest in the water" reading was a scale error.
- Serpent wall (hub (1456,632) facing ne), more items tried (verified "No effect." / refused): Violet Gold Gourd 270, Gu-Brewing Vessel 268 (just brews a Gu), Jade Blood Silkworm, Demon-Eating Bug, Explosive Gu, Puppet Bug; Vajra Pearl 261 / Jade Buddha Pearl 274 "cannot use". Mistake: `use 145` Spirit Gu, `use 150` Golden Silkworm King (Ling'er L61->62) and `use 141` Stealth Gu were consumed (they're self-use items, no door effect).
- s285 exit 5070 (verified by walking now): -> s286 (1168,1048), same as 5069. s285 blue flame 5075: not in view at (1504,912), next to its spot (look events empty).
- s286 jail block (the "hole"): the SE corridor wall has barred windows (shot s156_h1) = it looks like a prison building. West face (from (736,720), shot s156_w1): two stacked pillar blocks; a floor strip runs SE behind them ((786,765)->(900,810)), our floor ends in void below; s/e/n/w/se/sw steps at (736,720) all 0. Walked the west band (736,720)->(1280,448) by single steps: se stays 0 until (1168,504). NE face: walked (1264,552)->(1600,720) one cell at a time, `sw` (blocked) + `search` at every cell: nothing.
- Event-id gaps (猜测 leads): s286 is missing ids 5088 and 5101 (never listed: sprite-less or inside the jail). Ids 5047-5064 belong to scenes s280-s284, which no known exit reaches (all hub/dungeon exits are accounted for: hub 5006-5009 only). So the way on is probably into the jail (5089-5091 guards + chest 5102 inside) or a story trigger that opens s280-s284.

## Session 157 (2026-12-26, headless, v0.6.18) -- the old stairs: out of the dungeon into the finale palace
- Hub exit 5007 (752,632) (in a wall recess NW of the s290 door; from (800,688) `nw 3`, then ne/nw zigzag) -> s290 (624,856), a west causeway + brazier room + corridor into the known Dungeon 6 (chests 5219/5220 already open). s290 5211 (560,888) -> hub (720,648). Dead end for the story.
- s286 5083 (1360,1752) -> s285 (672,608) (back door). s286 chests 5103 (east tip) and 5104 (top room) = "An empty chest...". Flames 5098/5100: talk/search nothing. SE corridor wall last segment searched: nothing. Soldier touch = fight (Miao Spearman x2 + Whip Miao Maiden), boss.py won.
- KEY (verified): the present dungeons reuse the 10-years-ago maps (s285 = s230 地牢入口 with the same lion lift at (1040,712); hub s279 = s244 地牢四: same door spots (752,632)/(992,752); s290 = s246 staff room: chest 5219 at the staff's spot (1504,640)). In the past, s230's west alcove had stairs up to the West Wing. s285's alcove has them too (shot s157_q): (336,696) `nw 1` `nw 1` -> s277 "Nanzhao Palace - West Wing (Finale)" (848,1528). No exit event is listed for it, so no tool and no event list ever pointed there: 4 sessions (S154-S157) searched the dungeon instead.
- s277 (room with carved tablets, stairs down in the NE) exit 4991 (672,1680) -> s281 "Nanzhao Palace - Final Battle" (1296,1272): a carved-tablet corridor with several doors. 5050 (1328,1704) -> s283 "East Room 2 (Finale)" (304,872): a room + a ring corridor around a solid block (like the past s240), walked all of it: no events.
- Lesson: when a scene has a past/present twin, check what the twin had (stairs, doors) and walk to those spots even without an event.

## Session 158 (2026-12-27, headless) -- throne room, Ling'er falls, the Moon Cult Leader beaten
- Mirror held: s281 doors = past s236 doors. 5051 (1696,1440) south door and 5052 (960,1056) main door -> s278 Throne Room (Finale); 5048 (592,1624) -> s280 "Secret Room" (= palace forecourt); 5049 (464,1224) -> s282 East Room 1 (Finale). s278 4995 (1824,1456) -> s284 Inner Hall (Finale) (528,808); s284 5062 back.
- s278: walled corridors; the hall with King Wu is reached by a 1-cell diagonal path (found by a single-step flood, not by eye). Scene at (1408,1104):
  Ling'er "Father..." / King Wu "Qing... Qing'er... Have you come back... to claim my life?!" / "My daughter... I was weak and useless. I drove your mother to her death... and in the end, retribution caught up with me too..." / "All I wish... before I die... is for your forgiveness..." / Ling'er "No matter what you did in the past, you are still my father..." / King Wu "From now on, you must take my throne and save this kingdom for me." / Moon Cult Leader "Your Majesty, I object! How can we let a demon girl become our ruler?!" / A-Nu "You scheming old rat!..." / Ling'er "I have no desire for the throne, nor for revenge... swear you will never unleash that demon beast again, and I will spare your life." / Leader "Palace guards! Seize them!"
- Fight 1: 2 King Wu's Guards (3 rounds, War God + Sword God + Blast Gu). Then Leader "Hmph... Insolent little brats!" / Li "Old monster—you're next!" / ": Aaaah!!" / A-Nu "Sis Ling'er!!" / Leader "I killed the real King Wu long ago! Have fun playing with my fake!" -> Fight 2: Tree Demon (Li + A-Nu only), won in 11 rounds with heals.
- After: Li "Ling'er! Hang in there!" / A-Nu "I already cast the Soul-Redemption Spell, but... Sis Ling'er's heart still isn't beating!" / Li "Damn you!! I'll avenge Ling'er!" (Li alone; A-Nu stays, sprite 5005 "A-Nu casts a spell to try to save Zhao Ling'er.")
- s281 (1120,1344) Cult Leader scene: "Ten years! I bided my time for ten long years!" / A-Nu: the flood ten years ago and the drought = Black Miao breaking Nuwa's seal and summoning an ancient demon beast, blamed on Empress Wu / Leader "Now all I need is the fresh blood of a man and a woman... and my beloved Water Demon Beast will rise once more!" / Ling'er "Brother Xiaoyao, A-Nu... please, you have to help me stop him!" / Leader "You...?! You're not dead?!" / Ling'er "Until I crush your mad ambitions, I will not join my parents in the underworld!"
- BOSS Moon Cult Leader (party back to 3). Loss 1 (blog/s158/boss_cult1.log): Li Sword God / Ling'er War God / A-Nu Blast Gu + heals; his AoE ~500 per hero per round, he summons 2 Azure Beastmen at round ~6 (then ~700/hero), "Failed. No effect." dialog pops mid-battle; Ling'er ran out of MP, both KO at round 9. Loss 2: added Serpent's Dream 295 + A-Nu All-or-Nothing Toss 394 (5000 Wen a throw) and fewer heals: Ling'er got confused, A-Nu KO at round 5.
  Why/what changed for try 3: we were out-damaged, not out-lasted -> Li casts True Qi Shield 310 (DEF, 9 turns) on all three first and renews it every 8 of his turns, cures confusion with Iceheart 307, Ling'er Five-Qi 300 when 2 are below 55%, A-Nu Vital Restoration on anyone below 40%, Ling'er drinks Heavenly Jade Dew below 130 MP. WON in ~16 rounds (he also summoned Iron-Rod Demons and Birdmen). Enemy HP unknown (fair obs; log has no damage numbers). Plan = blog/s158/boss3.py.
- After: Li "You've got nowhere left to run! Give yourself up!" / Leader "Hmph... Do not dare humiliate me!" / Li "The old bastard actually took his own life..." / A-Nu "Hooray!..." / Ling'er "Yes... At long last, peace has returned." / Li "We really owe you one this time, A-Nu." / Li "Huh...? What's going on?" / Ling'er "Oh no! Run!" / ": ..." -> explore. Levels Li 94, Ling'er 64, A-Nu 75.
- Then swept (flood, every cell): s281, s278, s283, s284, s277, s282, s280: nothing new. s280 forecourt: stairs sw down to a grass terrace ending at a wall-top tip (1216,1536); the past s229 had exit 4274 at (1280,1536) right there, no event now. Missing ids 5055/5056/5059/5063/5064.
- Tool lesson: a single-step flood that STOPS on any dialog (blog/s158/flood.py) is safe for story maps and found the King Wu path my hand walks missed; dfs.py auto-clicks dialog and fights, so not for story maps.
- Stop: agent_play_ch3_s158_stop.json, s277 (784,1560).

## Session 159 (2026-12-27, headless) -- after "Oh no! Run!": sweeps, the credits card, the dead lift
- Credits card check: S158's HD shot shots/s158_cult_won.png (taken in explore mode at s281 right after the win, play_log 07:39:37Z, after save + replay-export) shows the staff card 程式 姚壯憲 / 企畫 謝崇輝. Not reproduced: a fresh save + replay-export + HD shot now shows the normal map. Replay renders (--replay-export-video of ch3_s158_b/c and the auto replay) seem to desync (they show dungeon walking where the log says s281); no gold credit frame found in ticks 780000-951611. 猜测: the post-win script drew a picture (the engine showed the credits picture), then left us in explore mode; the game is NOT over (explore, full control).
- s280 forecourt tip (1216,1536): stood there again (shots s159_tip.png): a raised wall-top dead end over the ground, trees below; se/sw blocked, search nothing.
- s281 (1120,1344): leftover sprites 5057 (A-Nu look-alike), 5058 (Ling'er look-alike), 5054 (the Cult Leader's body): talk = nothing.
- s285 Dungeon 1: the lion platform lift 5065 (1040,712) does NOT ride any more (S157 rode it with a `se 1` step -> cutscene -> s287). Stepped onto it from all 4 sides + talk + search: nothing. 猜测: the dungeons are closed after the boss. Many respawning soldier fights (Miao Spearman / Whip Miao Maiden / Burly Miao), all won with s158/boss.py.
- s284 Inner Hall (jail): flood 380 cells + srchall (search at every blocked edge, 372 cells): 0 hits.
- srchall (search at every blocked edge) 0 hits: s281 1438 cells, s282 663 (5060 = its exit, 5059 hidden), s277 107, s280 1996 (flood 2004 cells, no new event). s278/s283 not srchall'd yet.
- Stop: agent_play_ch3_s159_stop.json, s280 (1056,1216). Replays ch3_s159_a/b/c.repal.
- Tools: blog/s159/flood.py (S158 flood + exact-cell AVOID, BOX fence, merges WALKED cells into /tmp/s159/seen_<sc>.json), walk.py (BFS over walked cells, direction steps only), sweep.sh (flood + auto-fight + victory clicks).
