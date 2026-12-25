"""把 tools/toeic.txt 轉成 toeic.json（多益題型的題庫，全部自編）
用法：python3 tools/build_toeic.py
%five 難度                 之後每行一題（代號依難度自動編：fva／fvb／fvc-第幾題）
%six|one|multi 難度 代號    之後 :: 文件類型 | 標題，接文件內容，再接題目
? 分類 | 題目 | 正解 | 錯 | 錯 | 錯 | 解析      分類可以是文法主題代號，或中文分類
段落填空的「題目」寫空格編號。進度靠代號記錄，加題請加在最後面，不要插隊。"""
import json, pathlib, re
from zhlib import load
root = pathlib.Path(__file__).resolve().parent.parent
gram = {t['id']: t['title'] for u in json.loads((root / 'grammar.json').read_text(encoding='utf-8'))['units'] for t in u['topics']}
TAGS = {'單字', '詞性判斷', '句子插入', '上下文', '主旨', '細節', '推論', '同義字', '交叉比對'}
five, sets, codes, cur, lv = [], [], set(gram), None, 0
n5 = {1: 0, 2: 0, 3: 0}
def question(line, n):
    p = [x.strip() for x in line[1:].split(' | ')]
    assert len(p) == 7, (n, len(p), line)
    assert p[0] in gram or p[0] in TAGS, (n, p[0])
    assert len(set(p[2:6])) == 4, (n, 'dup')
    return {'tag': p[0], 'q': p[1], 'o': p[2:6], 'why': p[6]}
for n, raw in enumerate((root / 'tools/toeic.txt').read_text(encoding='utf-8').splitlines(), 1):
    if raw.startswith('%'):
        a = raw[1:].split(); lv = int(a[1])
        if a[0] == 'five': cur = None
        else:
            assert re.fullmatch('[a-z]{2,8}', a[2]) and a[2] not in codes, a; codes.add(a[2])
            cur = {'id': a[2], 'part': a[0], 'lv': lv, 'docs': [], 'qs': []}; sets.append(cur)
    elif raw.startswith('::'):
        k, t = raw[2:].split(' | '); cur['docs'].append({'kind': k.strip(), 'title': t.strip(), 'text': ''})
    elif raw.startswith('? '):
        q = question(raw, n)
        if cur is None:
            assert '___' in q['q'], n
            n5[lv] += 1; five.append({'id': 'fv' + 'abc'[lv - 1] + '-' + str(n5[lv]), 'lv': lv, **q})
        else: cur['qs'].append(q)
    elif cur is not None and not cur['qs']: cur['docs'][-1]['text'] += raw + '\n'
    else: assert not raw.strip(), (n, raw)
for s in sets:
    for d in s['docs']: d['text'] = d['text'].strip()
    if s['part'] == 'six':
        assert [q['q'] for q in s['qs']] == [str(i + 1) for i in range(len(s['qs']))]
        assert all(s['docs'][0]['text'].count('[' + q['q'] + ']') == 1 for q in s['qs']), s['id']
        assert any(q['tag'] == '句子插入' for q in s['qs'])
    if s['part'] == 'multi': assert len(s['docs']) >= 2 and len(s['qs']) == 5
zh, zd = load()
for i, c in enumerate('abc'):
    mine = [q for q in five if q['lv'] == i + 1]
    assert len(zh['fv' + c]) == len(mine), c
    for q, z in zip(mine, zh['fv' + c]): q['zh'] = z
for s in sets:
    assert len(zd[s['id']]) == len(s['docs']), s['id']
    for d, z in zip(s['docs'], zd[s['id']]):
        rows = lambda t: [l.count('|') for l in t.splitlines() if l.startswith('|')]
        assert rows(d['text']) == rows(z['text']) and d['text'].count('\n\n') == z['text'].count('\n\n'), (s['id'], d['title'])
        d['zh'] = z
(root / 'toeic.json').write_text(json.dumps({'five': five, 'sets': sets}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('句子填空', len(five), {p: (sum(s['part'] == p for s in sets), sum(len(s['qs']) for s in sets if s['part'] == p)) for p in ('six', 'one', 'multi')})
