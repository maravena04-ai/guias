import sys,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
cl=sys.argv[1];req=[tuple(map(float,a.split(':'))) for a in sys.argv[2:]]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080});pg.on('pageerror',lambda e:print('ERR',e))
    html=open('pag.html').read().replace('<script id=clase></script>',f'<script src="{cl}.js"></script>');open('_t.html','w').write(html)
    pg.goto('file:///home/claude/v0/_t.html');pg.evaluate("document.fonts.ready")
    I=pg.evaluate('info()');print(len(I),'escenas',[round(s['d'],1) for s in I]);print(pg.evaluate('chk()'))
    if not req: req=[(i,s['d']-1.2) for i,s in enumerate(I)]
    ims=[Image.open(io.BytesIO(base64.b64decode(pg.evaluate(f'shot({int(i)},{t})')))) for i,t in req]
    for k in range(0,len(ims),4):
        q=ims[k:k+4];sh=Image.new('RGB',(2*960,2*540))
        for j,m in enumerate(q): sh.paste(m.resize((960,540)),(j%2*960,j//2*540))
        sh.save(f'prev{k//4}.png')
    b.close()
