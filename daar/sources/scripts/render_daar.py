from pathlib import Path
import subprocess
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[2]
for p in list((R/'posts').glob('*.html'))+list((R/'identity').glob('*.html')):
 size='1080,1350' if 'post' in p.name else ('400,400' if 'logo' in p.name else '600,600')
 q=subprocess.run(['google-chrome-stable','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--allow-file-access-from-files','--window-size='+size,'--screenshot='+str(p.with_suffix('.png')),'file://'+str(p)],capture_output=True,text=True)
 if q.returncode:print(q.stderr[-400:])
paths=sorted((R/'posts').glob('*.png'));out=Image.new('RGB',(1080,4*480),'#dddddd')
for i,p in enumerate(paths):
 im=Image.open(p);im.thumbnail((350,440));out.paste(im,((i%3)*360,(i//3)*480));ImageDraw.Draw(out).text(((i%3)*360+10,(i//3)*480+445),p.stem,fill='black')
out.save(R/'qa/posts-contact.jpg')
