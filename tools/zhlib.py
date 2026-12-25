"""讀 tools/zh.txt：#代號 後面每行是一題的整句翻譯；%代號 後面是題組每份文件的翻譯（:: 標題＋內容）"""
import pathlib
def load():
    s, d, cur = {}, {}, None
    for raw in (pathlib.Path(__file__).parent / 'zh.txt').read_text(encoding='utf-8').splitlines():
        if raw.startswith('#'): cur = s.setdefault(raw[1:].strip(), [])
        elif raw.startswith('%'): cur = d.setdefault(raw[1:].strip(), [])
        elif raw.startswith('::'): cur.append({'title': raw[2:].strip(), 'text': ''})
        elif cur and isinstance(cur[-1], dict): cur[-1]['text'] += raw + '\n'
        elif raw.strip(): cur.append(raw.strip())
    for x in d.values():
        for y in x: y['text'] = y['text'].strip()
    return s, d
