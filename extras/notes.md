---
layout: page
title: 游玩笔记原稿
---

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
- The live spectator who asked "add a timeout", "make it English", "read slower", "use think more" was the user's DAUGHTER watching the game window. Great angle: an AI playing while a kid watches and backseat-drives.
- The previous agent the user tried "was too dumb to keep playing" — I'm the second attempt.
