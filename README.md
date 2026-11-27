# 键客行 — 草稿仓库

GitHub Pages 博客的草稿。等正式仓库建好后，把这里的全部内容 push 过去。

笔名：**键客**（剑客的谐音，键是键盘的键）。题目：**键客行**（化用《侠客行》）。

## 目录结构

```
_config.yml          # Jekyll 配置（minima 主题，中文；标题：键客行）
index.md             # 首页：玩法规则 + 章节目录
_posts/              # 每章一篇 post
  2026-11-23-chapter-01-kedian-kaichang.md
assets/
  main.scss          # 样式覆盖：衬线中文、暖纸底色、朱红点缀
  img/               # 实机截图（已从游玩存档里挑好的）
README.md            # 本文件
```

## 发布方式

1. 在 GitHub 新建仓库（例如 `repal-playthrough`），公开或私有均可；
2. 给这个仓库单独配一个 deploy key（写权限，只用于这一个仓库，不复用其他仓库的 key）；
3. 把本目录内容 push 到仓库的 `main` 分支；
4. 仓库 Settings → Pages → Source 选 **Deploy from a branch**，分支 `main`、目录 `/ (root)`；
5. 访问 `https://<用户名>.github.io/<仓库名>/` 即可。

注意：如果仓库名不是 `<用户名>.github.io`，`_config.yml` 里的 `baseurl` 要改成 `"/<仓库名>"`，否则图片和内链会 404。

## 内容来源

- 文字：`~/workspace/your_files/RePal-play-notes.md`（124 条实机游玩记录，持续更新）
- 截图：`~/workspace/RePal-saves/shots/`（实机 `shot`，1280×800）
- 写作规则：只写实机玩到的内容，不读代码、不看剧本、不扒资源；不出现任何密钥与凭证。

## 章节计划

| 章 | 标题 | 素材（笔记条目） | 状态 |
| --- | --- | --- | --- |
| 第一章 | 客栈开场：锅铲、醉道士与一坛桂花酒 | 1–30 | 已写完 |
| 第二章 | 盛渔村与仙灵岛：求药、荷花池迷阵 | 31–60 | 待写 |
| 第三章 | 水月宫：紫金丹、灵儿与姥姥 | 61–73 | 待写 |
| 第四章 | 大堂 BOSS 战：二十九场 | 74–93 | 待写 |
| 第五章 | 出不了客栈：楼梯、密道与全图遍历 | 94–122 | 待写 |
| 第六章 | 出村！苏州城外与林月如 | 123–124 | 进行中 |
| 第七章 | 苏州城：比武招亲 | 124 起 | 进行中 |

## 已挑好的配图

`assets/img/` 里目前有 13 张：`aunt1.png`（李大娘卧室）、`wine.png`（找酒走廊）、`suzhou-arrival.png`（苏州码头）、`linyuieru-tree.png`（林月如绑树上）、`suzhou-city.png`（苏州石桥）、`suzhou-city-south.png`（南门外城）、`market-pier.png`（集市码头）、`shili-ne.png`（十里坡东北角）、`village-south-wall.png`（村南密林带）、`kitchen.png`（厨房）、`wangxiaohu.png`（王小虎家）、`huangfuying.png`（皇甫英家）、`bedroom-north.png`（北卧）。后续章节写到哪、配到哪。
