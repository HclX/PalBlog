# --obs fair hides the s272 altar stele (event 4923)

Save: `s272_stele.json` (scene 272 大理城·女娲祭坛(围城), party at (912,1144), next to the carved stele drawn at (896,1136)).

Commands over the socket after `--save s272_stele.json`:

```
look
nw 1
search
```

- With `--obs fair`: `look` lists only 4932/4933/4934 (stairs). The stele is not listed.
- Without `--obs fair`: `look` also lists `4923 npc (896,1136) state 1`.
- `search` facing nw works in both modes: "石碑中央有一处圆形小孔…" then the inscription.
