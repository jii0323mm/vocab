"""把 tools/grammar.txt 轉成 grammar.json（文法分頁的內容）
用法：python3 tools/build_grammar.py
格式：@分類  #代號 主題  - 重點  > 英文 | 中文  ? 題目 | 正解 | 錯 | 錯 | 錯 | 解析
翻譯在 tools/zh.txt。題目代號是「主題代號-第幾題」，使用者的進度靠它記錄：要加題就加在該主題最後面，不要插隊。"""
import json, pathlib, re
from zhlib import load
root = pathlib.Path(__file__).resolve().parent.parent
units, t, seen = [], None, set()
for n, line in enumerate((root / 'tools/grammar.txt').read_text(encoding='utf-8').splitlines(), 1):
    line = line.strip()
    if not line: continue
    k, body = line[0], line[1:].strip()
    parts = [x.strip() for x in body.split(' | ')]
    if k == '@': units.append({'title': re.sub(r'^\d+\s*', '', body), 'topics': []})
    elif k == '#':
        tid, title = body.split(' ', 1)
        assert re.fullmatch('[a-z]{2,8}', tid) and tid not in seen, (n, tid); seen.add(tid)
        t = {'id': tid, 'title': title, 'points': [], 'ex': [], 'qs': []}; units[-1]['topics'].append(t)
    elif k == '-': t['points'].append(body)
    elif k == '>':
        assert len(parts) == 2, (n, line); t['ex'].append(parts)
    elif k == '?':
        assert len(parts) == 6 and '___' in parts[0], (n, line)
        assert len(set(parts[1:5])) == 4, (n, 'dup option')
        t['qs'].append({'q': parts[0], 'o': parts[1:5], 'why': parts[5]})
    else: raise SystemExit(f'line {n}: {line}')
for u in units:
    for x in u['topics']: assert len(x['points']) >= 3 and len(x['ex']) >= 3 and len(x['qs']) >= 5, x['id']
zh, _ = load()
for u in units:
    for x in u['topics']:
        assert len(zh[x['id']]) == len(x['qs']), x['id']   # 每題都要有整句翻譯（tools/zh.txt）
        for q, z in zip(x['qs'], zh[x['id']]): q['zh'] = z
(root / 'grammar.json').write_text(json.dumps({'units': units}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print(len(units), '類', len(seen), '主題', sum(len(x['qs']) for u in units for x in u['topics']), '題')
