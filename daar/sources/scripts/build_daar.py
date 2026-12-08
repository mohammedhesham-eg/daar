from pathlib import Path
import json, shutil, html, math, csv
from PIL import Image, ImageDraw, ImageFont
R=Path(__file__).resolve().parents[2]; R.mkdir(exist_ok=True)
for x in ['posts','identity','sources','documents','video','qa','fonts']: (R/x).mkdir(exist_ok=True)
C={'cream':'#F5F1E8','blue':'#204DC5','ink':'#17243B','apricot':'#F3A574','pale':'#DCE5FA','white':'#FFFFFF','line':'#A4B6D9'}
for n in ['Regular','Bold']:
 shutil.copy('/usr/share/fonts/truetype/noto/NotoSansArabic-'+n+'.ttf',R/'fonts')
shutil.copy('/usr/share/doc/fonts-noto-core/copyright',R/'fonts'/'FONT-LICENSE.txt')
posts=[
 ('قبل الجهاز،','بصّ على يومك.','قرار يبدأ بيك','ابدأ بروتينك','room','التعارف','مش كل بيت محتاج نفس الاختيار. اكتب أكتر حاجة بتعملها في يومك، وخليها أول سؤال قبل ما تختار.','احفظها لوقت المقارنة'),
 ('الركن ده','قدّه إيه؟','المقاس قبل الإعجاب','قيس مكانك الأول','measure','توعية','قبل ما تتحمس للشكل، دوّن عرض المكان وعمقه وارتفاعه. راجع فراغات التهوية في دليل الموديل نفسه، مش بالتخمين.','جهّز ورقة المقاسات'),
 ('الغسيل عندك','عامل إزاي؟','السؤال قبل الموديل','ابدأ بعادتك','washer','حوار','أيام ثابتة ولا كل يوم شوية؟ عدد أفراد البيت وروتين الغسيل أسئلة للمقارنة، مش سبب نختارلك سعة من غير بيانات.','اكتب روتينك'),
 ('مش كل مطبخ','شبه التاني.','مساحتك ليها كلمة','رتّب أولوياتك','kitchen','أسلوب حياة','ارسم أماكن الأبواب والممرات والتوصيلات. خلي المقارنة ماشية مع مساحة مطبخك، وراجع متطلبات تركيب كل موديل مع المختص.','ارسم الركن بتاعك'),
 ('اللون عجبك؟','كمّل الأسئلة.','الشكل بداية، مش قرار','الشكل جزء من الصورة','fridge','مقارنة','حلو إن الشكل يعجبك. الأهم تكمل: المقاس، الاستخدام، السعر الموثق، وشروط الخدمة المكتوبة للموديل المعروض.','احفظ قائمة الأسئلة'),
 ('القرار الكبير','يبدأ بورقة.','اكتبها قبل ما تقارن','ورقة اختيارك','list','أداة','قسّم ورقة لأربع خانات: استخدامك، مساحتك، ميزانيتك، والأسئلة الناقصة. قارن بيانات موثقة، وسيب المجهول واضح.','جرّب الأربع خانات'),
 ('فيه سؤال؟','ما تسيبوش.','اسأل قبل القرار','السؤال في وقته','advisor','ثقة','اسأل عن رقم الموديل وتفاصيل الضمان والتركيب والاسترجاع في مستند رسمي. مفيش إجابة مؤكدة؟ سجّل السؤال بدل الافتراض.','اكتب السؤال الناقص'),
 ('مش لازم الكل','يختار زي بعض.','بيتك له إيقاعه','اختيارك مش سباق','pair','تموضع','اللي مناسب لبيت صاحبك مش بالضرورة مناسب ليك. ابدأ من احتياجك، وبعدها قارن البدائل المتاحة وقت الشراء.','شاركها مع شريك القرار'),
 ('باب بيتك','جزء من الحسبة.','المقاس مش جوّه بس','فكّر في مسار الدخول','door','توعية','راجع عرض الأبواب والسلم والمصعد ومسار إدخال الجهاز مع جهة التوريد قبل أي التزام. دي قائمة تحضير، مش وعد توصيل.','راجع مسار الدخول'),
 ('رقم الموديل','مش تفصيلة.','خلّي المقارنة دقيقة','نفس الاسم مش كفاية','model','تدقيق','دوّن رقم الموديل كاملًا من المصدر. أي معلومة عن استهلاك أو سعة أو خدمة لازم تخص نفس الموديل، مش عيلة منتجات شبهه.','دوّن رقم الموديل'),
 ('قارن بهدوء.','قرّر على بيّنة.','أربع خانات، صورة أوضح','مش أكتر كلام','compare','مقارنة','اعمل عمود لكل بديل: المقاس، الاستخدام، التكلفة الموثقة، والشروط. أي خانة ناقصة تفضل ناقصة لحد ما تتأكد.','ارجع لورقة المقارنة'),
 ('اختيار على','مقاس يومك.','دار للأجهزة المنزلية','ابدأ من بيتك','hero','ختام','من أول مقاس لآخر سؤال، خلي احتياج بيتك هو البداية. دار: اختيار على مقاس يومك.','احفظ دليل الاختيار')]
json.dump(posts,open(R/'sources'/'posts.json','w'),ensure_ascii=False,indent=2)
def txt(s,x,y,size=50,fill=None,weight=400,anchor='start'):
 return f'<text x="{x}" y="{y}" fill="{fill or C["ink"]}" font-family="Noto Sans Arabic" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" direction="rtl">{html.escape(s)}</text>'
def rect(x,y,w,h,fill,rx=0,stroke='none',sw=4):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x,y,a,b,c,sw=5): return f'<path d="M{x},{y} L{a},{b}" stroke="{c}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>'
def circ(x,y,r,fill,stroke='none',sw=4):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def fridge(x=0,y=0,s=1):
 z=rect(0,0,240,460,C['white'],22,C['ink'])+rect(15,15,210,147,C['pale'],13)+line(0,180,240,180,C['ink'])+rect(195,50,10,70,C['blue'],5)+rect(195,210,10,110,C['blue'],5)+rect(25,460,25,18,C['ink'])+rect(190,460,25,18,C['ink'])
 return f'<g transform="translate({x} {y}) scale({s})">{z}</g>'
def washer(x=0,y=0,s=1):
 z=rect(0,0,300,350,C['white'],24,C['ink'])+line(0,68,300,68,C['ink'])+rect(30,25,85,15,C['pale'],4)+circ(246,34,15,C['apricot'])+circ(150,208,106,C['blue'])+circ(150,208,82,C['pale'])+f'<path d="M80 215 Q150 270 225 185" fill="none" stroke="{C["blue"]}" stroke-width="15" stroke-linecap="round"/>'
 return f'<g transform="translate({x} {y}) scale({s})">{z}</g>'
def advisor(x=0,y=0,s=1,pose=0):
 z=circ(140,75,51,C['apricot'])+f'<path d="M88 64 Q85 3 145 14 Q204 14 190 79 L178 47 Q142 68 104 45 Z" fill="{C["ink"]}"/>'+circ(124,77,3,C['ink'])+circ(160,77,3,C['ink'])+f'<path d="M130 99 Q143 108 156 99" stroke="{C["ink"]}" fill="none" stroke-width="3"/>'+rect(72,137,140,175,C['blue'],36)+rect(92,306,40,120,C['ink'],14)+rect(154,306,40,120,C['ink'],14)+line(82,169,28,240,C['apricot'],25)+line(200,174,257,120 if pose%2 else 232,C['apricot'],25)
 if pose==2:z+=rect(10,200,120,85,C['cream'],8,C['ink'])
 if pose==3:z+=line(212,202,280,200,C['apricot'],22)
 return f'<g transform="translate({x} {y}) scale({s})">{z}</g>'
def room():
 return rect(90,610,900,515,C['pale'],170)+line(80,1090,1000,1090,C['ink'],4)+rect(135,695,170,230,C['cream'],80)+line(220,800,220,1090,C['ink'],5)+line(220,890,165,845,C['ink'],5)+rect(710,655,180,210,C['cream'],70)+line(800,655,800,865,C['line'],3)+line(710,760,890,760,C['line'],3)
def visual(kind):
 z=room()
 if kind in ['room','hero']:z+=fridge(550,660,.8)+washer(300,850,.65)+advisor(115,835,.6,3)
 elif kind in ['washer','pair']:z+=washer(390,720,1.05)+advisor(100,790,.75,1)
 elif kind in ['fridge','measure','model']:z+=fridge(430,630,1)+advisor(110,790,.7,3)
 elif kind=='advisor':z+=advisor(355,650,1)+rect(660,700,220,110,C['white'],40)+txt('اسأل',825,775,40,C['blue'],700)
 elif kind=='kitchen':z+=rect(250,840,580,250,C['white'],12,C['ink'])+line(250,910,830,910,C['ink'])+line(450,910,450,1090,C['ink'])+fridge(680,640,.68)+rect(285,795,125,45,C['blue'],8)
 elif kind=='door':z+=rect(370,620,300,470,C['blue'],8)+rect(400,650,240,440,C['cream'])+fridge(470,760,.65)+line(250,1050,370,1050,C['apricot'],12)
 elif kind in ['list','compare']:
  for i in range(2):
   z+=rect(250+i*305,665,275,380,C['white'],25,C['ink'])
   for j in range(4):z+=circ(290+i*305,735+j*75,10,C['apricot'])+line(325+i*305,735+j*75,475+i*305,735+j*75,C['line'],7)
 if kind=='measure':z+=line(400,1130,700,1130,C['blue'],10)+line(400,1100,400,1150,C['blue'])+line(700,1100,700,1150,C['blue'])
 if kind=='model':z+=rect(705,935,220,100,C['cream'],14,C['ink'])+txt('رقم الموديل',900,999,26,C['blue'],700)
 return z
for i,p in enumerate(posts,1):
 a,b,kicker,cta,kind,*_=p
 bg=C['cream']; fg=C['ink']
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350">'+rect(0,0,1080,1350,bg)
 s+=txt('دار',970,120,76,C['blue'],700)+f'<text x="80" y="100" font-family="sans-serif" font-size="22" letter-spacing="5" fill="{C["blue"]}">DAAR / {i:02}</text>'
 s+=txt(kicker,970,225,29,C['blue'],700)+txt(a,970,360,75,fg,700)+txt(b,970,470,75,fg,700)+visual(kind)
 s+=line(80,1190,1000,1190,C['line'],2)+txt(cta,970,1265,33,C['blue'],700)
 s+='</svg>'; (R/'posts'/f'daar-post-{i:02}.svg').write_text(s)
for name,content in [('primary',txt('دار',370,180,150,C['blue'],700)+'<text x="65" y="260" font-family="sans-serif" font-size="40" letter-spacing="12" fill="#204DC5">DAAR</text>'),('icon',f'<path d="M80 200 L200 80 L320 200 V330 H80Z" fill="none" stroke="{C["blue"]}" stroke-width="20"/>'+circ(200,250,45,C['apricot']))]:
 (R/'identity'/f'daar-logo-{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 400 400">{content}</svg>')
for j in range(4):
 (R/'identity'/f'omar-pose-{j+1}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600">{rect(0,0,600,600,C["cream"])}{advisor(100,80,1.4,j)}</svg>')
# Captions and calendar, all 30 items authored separately.
cap='دار / DAAR\nحملة تصورية، الرسوم لا تمثل موديلات معروضة للبيع. لا نشر فعلي.\n\n'
for i,p in enumerate(posts,1):cap+=f'{i:02} | {p[0]} {p[1]}\n{p[6]}\n{p[7]}\n\n'
(R/'posts'/'captions-ar.txt').write_text(cap)
extra=[('ليه هتشتري؟','سؤال'),('عدّ مرات الاستخدام','تمرين'),('قيس العرض والعمق','قائمة'),('قيس الارتفاع','قائمة'),('راجع مكان الفيشة','سؤال للمختص'),('مين بيشاركك القرار؟','حوار'),('حدّد ميزانية مبدئية','تمرين'),('افصل الضروري عن الإضافي','تمرين'),('اكتب رقم الموديل كامل','تدقيق'),('المعلومة منين؟','توعية'),('اقرأ شروط التركيب','توعية'),('اسأل عن مستند الضمان','توعية'),('قارن التكلفة الموثقة','مقارنة'),('راجع شروط الاسترجاع','توعية'),('صوّر مقاسات الركن','تحضير'),('راجع مسار إدخال الجهاز','تحضير'),('سيب الناقص واضح','تذكير'),('ورقة قرارك جاهزة؟','ختام')]
cal=[]
for d in range(1,31):
 if d<=12: title=posts[d-1][0]+' '+posts[d-1][1]; typ=posts[d-1][5]; asset=f'daar-post-{d:02}.svg';cta=posts[d-1][7]
 else:title,typ=extra[d-13];asset='نص مقترح، بلا تصميم مستقل';cta='احفظ دليل الاختيار'
 cal.append([d,title,typ,asset,cta,'مخطط، غير منشور'])
with open(R/'posts'/'calendar-30-days.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['اليوم','الفكرة','النوع','الأصل','الدعوة','الحالة']);w.writerows(cal)
json.dump(cal,open(R/'sources'/'calendar.json','w'),ensure_ascii=False,indent=2)
# Individual render wrappers for accurate Arabic text shaping in Chrome.
for p in list((R/'posts').glob('*.svg'))+list((R/'identity').glob('*.svg')):
 w,h=(1080,1350) if 'post' in p.name else ((400,400) if 'logo' in p.name else (600,600))
 (p.with_suffix('.html')).write_text(f'<html><meta charset="utf-8"><style>@font-face{{font-family:"Noto Sans Arabic";src:url("../fonts/NotoSansArabic-Regular.ttf")}}@font-face{{font-family:"Noto Sans Arabic";src:url("../fonts/NotoSansArabic-Bold.ttf");font-weight:700}}html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden}}</style>{p.read_text()}</html>')
print('Assets authored:',len(posts),'posts;',len(cal),'calendar days')
