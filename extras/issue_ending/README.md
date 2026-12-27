# After 全劇終 and the staff credits, the game drops back to explore mode

v0.6.18 + packs-v11, headless `--text --json --obs fair --lang en`.

- `before_cult_leader.json`: scene 281 just before the fight (`talk 5054` starts it). `boss3.py` is the script that wins it (about 16 rounds; it talks to 127.0.0.1:9999).
- `after_credits.json`: saved in the explore mode that follows the credits.

Steps: load `before_cult_leader.json`, `talk 5054`, `next` through the dialog, win the fight, `ok` on the victory screen, then `next` through the dialog:

```
tick 3649 Li Xiaoyao: You've got nowhere left to run! Give yourself up!
tick 3652 Moon Cult Leader: Hmph... Do not dare humiliate me!
tick 3655 Li Xiaoyao: The old bastard actually took his own life...
tick 3658 A-Nu: Hooray! That creep can't scheme against anyone ever again!
tick 3661 Zhao Ling'er: Yes... At long last, peace has returned.
tick 3664 Li Xiaoyao: We really owe you one this time, A-Nu.
tick 3664 A-Nu: Heehee... Of course you do!
tick 3667 Li Xiaoyao: Huh...? What's going on?
tick 3667 Zhao Ling'er: Oh no! Run!
tick 3780 "..."  (screen: 全劇終)
tick 3960 mode=explore, scene 281 (1104,1368), screen still shows the staff credits card (程式 姚壯憲 / 企畫 謝崇輝)
```

After that the party can walk around the finale maps freely.
