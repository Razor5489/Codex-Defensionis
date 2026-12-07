from pathlib import Path
import json,re
root=Path(__file__).resolve().parent
model=json.loads((root/'book-source.json').read_text())
html=(root/'index.html').read_text()
payload=json.dumps(model,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
pattern=r'(<script id="book-data" type="application/json">).*?(</script>)'
html,count=re.subn(pattern,lambda m:m[1]+payload+m[2],html,count=1,flags=re.S)
assert count==1
(root/'index.html').write_text(html)
print('Lettore aggiornato: '+str(len(model['pages']))+' pagine')
