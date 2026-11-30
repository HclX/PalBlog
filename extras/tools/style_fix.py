"""Blog style fixer: prose -> Simplified, game quotes stay Traditional,
straight double quotes in prose -> “ ”. Usage: fix.py file... (in place)"""
import re, sys
T2S = dict(zip("來係個兇兒嘍囉幾張戰會業殺沒當繼蘭裡豬趙這遙醜錢關靈頭領饒麗妳",
               "来系个凶儿喽啰几张战会业杀没当继兰里猪赵这遥丑钱关灵头领饶丽你"))
PROTECT = re.compile(r'(\{\{.*?\}\}|\{%.*?%\}|<[^>\n]+>|`[^`\n]*`|「[^」]*」|『[^』]*』|\]\([^)\n]*\))')

def fix_line(line, report, fname, ln):
    stripped = line.lstrip()
    # blockquote game prompt without brackets (contains Traditional chars): leave as quote
    if stripped.startswith('>') and '「' not in line and '『' not in line and any(c in T2S for c in line if c != '妳'):
        return line
    parts = PROTECT.split(line)
    # convert prose parts (even indexes) to Simplified
    for i in range(0, len(parts), 2):
        parts[i] = ''.join(T2S.get(c, c) for c in parts[i])
    # quotes: count straight " in prose parts only
    n = sum(p.count('"') for p in parts[0::2])
    if n:
        if n % 2:
            report.append(f"{fname}:{ln}: odd number of quotes, left as is")
        else:
            k = 0
            for i in range(0, len(parts), 2):
                out = []
                for c in parts[i]:
                    if c == '"':
                        out.append('“' if k % 2 == 0 else '”'); k += 1
                    else:
                        out.append(c)
                parts[i] = ''.join(out)
    return ''.join(parts)

def fix_file(fname, report):
    text = open(fname).read()
    lines = text.split('\n')
    out = []; in_fm = False; in_code = False; in_pre = False
    for ln, line in enumerate(lines, 1):
        if ln == 1 and line == '---': in_fm = True; out.append(line); continue
        if in_fm:
            out.append(line)
            if line == '---': in_fm = False
            continue
        if line.lstrip().startswith('```'): in_code = not in_code; out.append(line); continue
        if '<pre>' in line: in_pre = True
        if in_code or in_pre:
            out.append(line)
            if '</pre>' in line: in_pre = False
            continue
        out.append(fix_line(line, report, fname, ln))
    new = '\n'.join(out)
    if new != text: open(fname, 'w').write(new)
    return new != text

if __name__ == '__main__':
    report = []
    for f in sys.argv[1:]:
        print(('changed ' if fix_file(f, report) else 'same    ') + f)
    print('\n'.join(report))
