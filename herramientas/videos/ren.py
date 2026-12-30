# Renderiza una clase: python3 ren.py c1 salida.mp4 [semilla_musica]
import sys,base64,subprocess,json,os
from playwright.sync_api import sync_playwright
cl,outp=sys.argv[1],sys.argv[2];FPS=30
html=open('pag.html').read().replace('<script id=clase></script>',f'<script src="{cl}.js"></script>');open(f'_{cl}.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080});pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto(f'file:///home/claude/v0/_{cl}.html');pg.evaluate("document.fonts.ready")
    I=pg.evaluate('info()');json.dump(I,open(f'_{cl}.json','w'))
    tmp=outp+'.tmp.mp4'
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
    for i,s in enumerate(I):
        n=round(s['d']*FPS)
        for k in range(n):
            ff.stdin.write(base64.b64decode(pg.evaluate(f'shot({i},{k/FPS})')))
    ff.stdin.close();ff.wait();b.close()
    if ff.returncode==0: os.replace(tmp,outp)
print('listo',outp)
