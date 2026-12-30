import sys
from playwright.sync_api import sync_playwright
cl=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080});pg.on('pageerror',lambda e:print('ERR',e))
    html=open('pag.html').read().replace('<script id=clase></script>',f'<script src="{cl}.js"></script>');open('_k.html','w').write(html)
    pg.goto('file:///home/claude/v0/_k.html');pg.evaluate("document.fonts.ready")
    r=pg.evaluate('auditAll(0.5)');print(len(r),'problemas');print('\n'.join(r))
    print(pg.evaluate('chk()'))
    b.close()
