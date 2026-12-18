"""Reconstruit index.html à partir de source/. Usage: python3 tools/pack.py"""
import json, base64, os, gzip
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = root + '/source/'
MIME = {'png': 'image/png', 'jpeg': 'image/jpeg', 'jpg': 'image/jpeg', 'javascript': 'text/javascript', 'woff': 'font/woff', 'woff2': 'font/woff2'}
man = {}
for f, comp in json.load(open(S + 'order.json')):
    k, ext = f.rsplit('.', 1)
    d = open(S + 'assets/' + f, 'rb').read()
    if comp: d = gzip.compress(d, mtime=0)
    man[k] = {"mime": MIME[ext], "compressed": comp, "data": base64.b64encode(d).decode()}
tpl = open(S + 'template.html', encoding='utf-8').read()
tj = json.dumps(tpl, ensure_ascii=False).replace('</', '<\\u002F')
mj = json.dumps(man, ensure_ascii=False, separators=(',', ':'))
out = open(S + 'shell.html', encoding='utf-8').read().replace('__TEMPLATE__', tj).replace('__MANIFEST__', mj)
open(root + '/index.html', 'w', encoding='utf-8').write(out)
print('index.html écrit', len(out), 'octets')
