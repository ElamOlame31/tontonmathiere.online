"""Découpe index.html (bundle) en source/ : shell.html, template.html, assets/, order.json."""
import re, json, base64, os, sys, gzip
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t = open(root + '/index.html', encoding='utf-8').read()
def span(n): return re.search(r'(<script type="__bundler/%s">\n?)(.*?)(\n?\s*</script>)' % n, t, re.S)
mm, tm = span('manifest'), span('template')
man = json.loads(mm.group(2)); tpl = json.loads(tm.group(2))
os.makedirs(root + '/source/assets', exist_ok=True)
order = []
for k, v in man.items():
    ext = v['mime'].split('/')[-1].split('+')[0]
    d = base64.b64decode(v['data'])
    if v.get('compressed'): d = gzip.decompress(d)
    open(f"{root}/source/assets/{k}.{ext}", 'wb').write(d); order.append([f"{k}.{ext}", bool(v.get('compressed'))])
json.dump(order, open(root + '/source/order.json', 'w'), indent=1)
open(root + '/source/template.html', 'w', encoding='utf-8').write(tpl)
shell = t[:tm.start(2)] + '__TEMPLATE__' + t[tm.end(2):]
m2 = re.search(r'(<script type="__bundler/manifest">\n?)(.*?)(\n?\s*</script>)', shell, re.S)
open(root + '/source/shell.html', 'w', encoding='utf-8').write(shell[:m2.start(2)] + '__MANIFEST__' + shell[m2.end(2):])
print('ok')
