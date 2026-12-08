from PIL import Image,ImageDraw,ImageFont,features
from pathlib import Path
import math,subprocess,json
R=Path(__file__).resolve().parents[2];V=R/'video';W,H=1080,1920
C={'cream':'#F5F1E8','blue':'#204DC5','ink':'#17243B','apricot':'#F3A574','pale':'#DCE5FA','white':'#FFFFFF','line':'#A4B6D9'}
font=lambda n,b=False:ImageFont.truetype(str(R/'fonts'/('NotoSansArabic-Bold.ttf' if b else 'NotoSansArabic-Regular.ttf')),n)
def label(im,t,y,size=68,color=None):
 d=ImageDraw.Draw(im);d.text((970,y),t,font=font(size,True),fill=color or C['ink'],direction='rtl',anchor='ra')
def rr(d,box,color,r=20,outline=None,width=4):d.rounded_rectangle(box,r,fill=color,outline=outline,width=width)
def fridge(size=(300,580)):
 im=Image.new('RGBA',(300,580));d=ImageDraw.Draw(im);rr(d,(5,5,295,560),C['white'],25,C['ink']);rr(d,(22,22,278,190),C['pale'],15);d.line((6,215,294,215),fill=C['ink'],width=4);rr(d,(240,60,252,150),C['blue'],6);rr(d,(240,255,252,395),C['blue'],6);rr(d,(30,560,65,580),C['ink'],3);rr(d,(235,560,270,580),C['ink'],3);return im.resize(size,Image.Resampling.LANCZOS)
def washer(angle=0):
 im=Image.new('RGBA',(420,480));d=ImageDraw.Draw(im);rr(d,(5,5,415,470),C['white'],30,C['ink']);d.line((5,95,415,95),fill=C['ink'],width=4);rr(d,(35,40,170,60),C['pale'],5);d.ellipse((330,30,370,70),fill=C['apricot']);d.ellipse((65,145,355,435),fill=C['blue']);d.ellipse((90,170,330,410),fill=C['pale']);
 for j in range(3):
  a=angle+j*2*math.pi/3;cx=210+75*math.cos(a);cy=290+75*math.sin(a);d.ellipse((cx-22,cy-22,cx+22,cy+22),fill=C['blue'])
 return im
char=Image.open(R/'identity/omar-pose-4.png').convert('RGBA');# Remove flat cream background without touching matching off-white board, pose 4 has no board.
px=char.load();bg=tuple(int(C['cream'][i:i+2],16) for i in (1,3,5))
for y in range(char.height):
 for x in range(char.width):
  if px[x,y][:3]==bg:px[x,y]=(0,0,0,0)
char=char.crop((75,65,550,600));char=char.resize((380,428),Image.Resampling.LANCZOS)
def card():
 im=Image.new('RGBA',(350,480));d=ImageDraw.Draw(im);rr(d,(4,4,346,476),C['white'],25,C['ink'])
 for j,t in enumerate(['استخدامك','مساحتك','ميزانيتك','أسئلتك']):
  d.ellipse((285,76+j*95,303,94+j*95),fill=C['apricot']);d.text((265,55+j*95),t,font=font(29),fill=C['ink'],direction='rtl',anchor='ra')
 return im
cardim=card();fr=fridge()
lines=[('قبل الجهاز،','بصّ على يومك.','ابدأ من احتياج بيتك'),('الركن ده','قدّه إيه؟','قيس مكانك الأول'),('روتين بيتك','له كلمته.','اكتب عادتك قبل المقارنة'),('القرار الكبير','يبدأ بورقة.','استخدامك، مساحتك، ميزانيتك'),('فيه سؤال؟','ما تسيبوش.','اكتب السؤال الناقص'),('اختيار على','مقاس يومك.','احفظ دليل الاختيار')]
bases=[]
for i,(a,b,cta) in enumerate(lines):
 im=Image.new('RGB',(W,H),C['cream']);d=ImageDraw.Draw(im)
 label(im,'دار',100,94,C['blue']);d.text((90,125),f'DAAR / {i+1:02}',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',27),fill=C['blue'])
 label(im,a,340,82);label(im,b,465,82)
 rr(d,(80,800,1000,1510),C['pale'],180);d.line((70,1485,1010,1485),fill=C['ink'],width=5)
 rr(d,(770,860,925,1120),C['cream'],75);d.line((850,860,850,1120),fill=C['line'],width=3);d.line((770,995,925,995),fill=C['line'],width=3)
 d.line((90,1610,990,1610),fill=C['line'],width=2);label(im,cta,1670,38,C['blue'])
 bases.append(im)
ff=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','25','-i','-','-an','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(R/'daar-ad-30s-silent.mp4')],stdin=subprocess.PIPE,stderr=open(V/'encode.log','w'))
def ease(t):return 1-(1-min(1,max(0,t)))**3
for n in range(750):
 scene=n//125;t=(n%125)/25;q=ease(t/1.6);im=bases[scene].copy();d=ImageDraw.Draw(im)
 if scene==0:
  im.paste(fr,(570+int((1-q)*450),905),fr);im.paste(char,(100-int((1-q)*450),1055),char)
  r=int(20+15*math.sin(t*2));d.ellipse((440-r,990-r,440+r,990+r),fill=C['apricot'])
 elif scene==1:
  im.paste(fr,(390,880),fr);x2=290+int(520*q);d.line((290,1530,x2,1530),fill=C['blue'],width=13)
  for x in range(290,x2,40):d.line((x,1510,x,1550),fill=C['blue'],width=4)
  d.line((290,850,290,1480),fill=C['apricot'],width=7)
 elif scene==2:
  wa=washer(t*1.1);im.paste(wa,(375,1000),wa)
  for j in range(3):
   a=t*.7+j*2*math.pi/3;x=250+int(65*math.cos(a));y=1060+int(170*math.sin(a));d.ellipse((x-22,y-22,x+22,y+22),fill=C['apricot'])
 elif scene==3:
  im.paste(cardim,(145-int((1-q)*600),940),cardim);im.paste(cardim,(585+int((1-q)*600),940),cardim)
 elif scene==4:
  im.paste(char,(95,1060-int(15*math.sin(t))),char);im.paste(cardim,(565,950),cardim)
  r=int(50+q*24);d.ellipse((470-r,900-r,470+r,900+r),fill=C['apricot']);d.text((470,845),'؟',font=font(78,True),fill=C['ink'],anchor='ma')
 else:
  im.paste(fr.resize((225,435)),(620,1050),fr.resize((225,435)));wa=washer(t*.3).resize((295,337));im.paste(wa,(300,1150),wa);im.paste(char.resize((280,315)),(80,1170),char.resize((280,315)))
  d.line((180,900,540,720,900,900),fill=C['blue'],width=12);d.line((180,900,180,1000),fill=C['blue'],width=12);d.line((900,900,900,1000),fill=C['blue'],width=12)
 # Scene cuts are intentional, transitions established by consistent room and palette.
 ff.stdin.write(im.tobytes())
 if n%125==70:im.save(V/f'scene-{scene+1:02}.png')
ff.stdin.close();ret=ff.wait();print('encoded',ret)
film=Image.new('RGB',(1080,1280),'#dddddd')
for i in range(6):
 im=Image.open(V/f'scene-{i+1:02}.png');im.thumbnail((355,630));film.paste(im,((i%3)*360,(i//3)*640))
film.save(R/'qa/video-filmstrip.jpg')
voice='نص صوتي مقترح فقط، غير مسجل وغير موجود في الفيلم الصامت.\n\nقبل ما تختار جهاز، بصّ على يومك.\nمساحتك عاملة إزاي؟ وروتين بيتك إيه؟\nاكتب احتياجك، وقارن على بيّنة.\nوالسؤال اللي ناقص؟ ما تسيبوش.\nدار. اختيار على مقاس يومك.\n\nالهوية: مصري طبيعي، هادي وواثق. لا يُنسب لأي صوت أو أداة. يحتاج ضبط توقيت عند تسجيل حقيقي لاحقًا.\n'
(V/'voiceover-proposal-UNRECORDED.txt').write_text(voice)
json.dump([{'scene':i+1,'start':i*5,'end':(i+1)*5,'duration':5,'caption':a+' '+b,'cta':c} for i,(a,b,c) in enumerate(lines)],open(V/'timing.json','w'),ensure_ascii=False,indent=2)
