#!/usr/bin/env python3
"""Per-chapter token usage from a Claude Code session transcript (.jsonl).
Chapters are split at the first tool result that mentions each marker.
Usage: token_report.py <session.jsonl> [LABEL[=MARKER] ...]  -> Markdown table + CSV.
Extra args replace MARKERS: the first label starts at the top (its marker is ignored),
each later LABEL=MARKER starts at the first non-assistant line containing MARKER.
One label alone = the whole transcript as a single row."""
import json, sys
MARKERS = [  # (chapter label, marker text that starts it)
    ("准备：下载、安装、写客户端", None),
    ("第一回 余杭客栈", "新的故事"),
    ("第二回 婶婶倒了", "#4 盛渔村"),
    ("第三回 荷花池", "#15 仙灵岛·外滩渡口"),
    ("第四回 灵儿", "#18 仙灵岛·洞天水路"),
    ("第五回 忘了", "李大娘服下紫金丹"),
    ("第六回 苏州", "#22 苏州城外"),
    ("第七回 隐龙窟", "隐龙窟"),
    ("写博客、建站、改稿", "exit code 143"),
]
def text_of(content):
    if isinstance(content, str): return content
    out = []
    for c in content or []:
        if isinstance(c, dict):
            if c.get("type") == "text": out.append(c.get("text", ""))
            elif c.get("type") == "tool_result": out.append(text_of(c.get("content")))
    return "\n".join(out)

def main(path, markers=None):
    global MARKERS
    if markers:
        MARKERS = [(a.split("=", 1)[0], a.split("=", 1)[1] if "=" in a else None) for a in markers]
        MARKERS[0] = (MARKERS[0][0], None)
    seg = 0; seen = {}; rows = [dict(calls=0, inp=0, cw=0, cr=0, out=0, start=None, end=None) for _ in MARKERS]
    for line in open(path):
        try: d = json.loads(line)
        except ValueError: continue
        m = d.get("message") or {}
        if d.get("type") not in ("assistant", "api-request-blob") and seg + 1 < len(MARKERS):
            t = line  # tool results, user turns and task notifications
            while seg + 1 < len(MARKERS) and MARKERS[seg + 1][1] in t:
                seg += 1
        u = m.get("usage") if isinstance(m, dict) else None
        if not u: continue
        mid = m.get("id") or d.get("uuid")
        r = rows[seg]
        if mid in seen:  # streaming duplicates: keep the latest numbers only
            ps, pu = seen[mid]
            rows[ps]["inp"] -= pu[0]; rows[ps]["cw"] -= pu[1]; rows[ps]["cr"] -= pu[2]; rows[ps]["out"] -= pu[3]
        else:
            r["calls"] += 1
        vals = (u.get("input_tokens", 0), u.get("cache_creation_input_tokens", 0),
                u.get("cache_read_input_tokens", 0), u.get("output_tokens", 0))
        seen[mid] = (seg, vals)
        r["inp"] += vals[0]; r["cw"] += vals[1]; r["cr"] += vals[2]; r["out"] += vals[3]
        r["start"] = r["start"] or d.get("timestamp"); r["end"] = d.get("timestamp")
    print("| 阶段 | 调用次数 | 输出 | 缓存写入 | 缓存读取 | 未缓存输入 | 时间（UTC） |")
    print("| :--- | ---: | ---: | ---: | ---: | ---: | :--- |")
    tot = dict(calls=0, inp=0, cw=0, cr=0, out=0)
    for (label, _), r in zip(MARKERS, rows):
        for k in tot: tot[k] += r[k]
        span = f"{(r['start'] or '')[11:16]}–{(r['end'] or '')[11:16]}"
        print(f"| {label} | {r['calls']} | {r['out']:,} | {r['cw']:,} | {r['cr']:,} | {r['inp']:,} | {span} |")
    print(f"| **合计** | {tot['calls']} | {tot['out']:,} | {tot['cw']:,} | {tot['cr']:,} | {tot['inp']:,} | |")
    print("\nCSV")
    print("stage,calls,output,cache_write,cache_read,input")
    for (label, _), r in zip(MARKERS, rows):
        print(f"{label},{r['calls']},{r['out']},{r['cw']},{r['cr']},{r['inp']}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
