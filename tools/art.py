"""Run with Python 3, Pillow and Noto Sans CJK SC installed."""
from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
from math import pi,sin
out=Path(__file__).resolve().parents[1]/'assets'
ink='#122e35'; green='#007960'; mint='#8cf1bd'; orange='#ff734a'; paper='#f6f4eb'
def canvas(w,h,c):
 global im,d
 im=Image.new('RGB',(w,h),c);d=ImageDraw.Draw(im)
def label(x,y,t,n,c,b=True):
 f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-'+('Bold' if b else 'Regular')+'.ttc',n,index=2)
 assert x+d.textlength(t,font=f)<im.width,(t,x)
 d.text((x,y),t,c,font=f,anchor='lm')
def weave(x,y,w,a,b):
 for i in range(13):
  pts=[]
  for k in range(401):
   u=k/400
   pts.append((x+w*u,y+w*(.16*sin(4*pi*u-pi/2+i*.055)+.009*i)))
  d.line(pts,a if i<9 else b,max(2,int(w*.005)))
canvas(512,512,ink);weave(46,228,420,mint,orange);im.save(out/'mark.png')
for lang in ['en','zh']:
 def t(a,b):return b if lang=='zh' else a
 def save(name):im.save(out/(name+'-'+lang+'.png'))
 for dark in [False,True]:
  bg,fg,accent=(ink,paper,mint) if dark else (paper,ink,green)
  for small in [False,True]:
   canvas(1200,780 if small else 414,bg)
   weave(96 if small else 690,465 if small else 176,1000 if small else 458,accent,orange)
   label(55,96,'Workloom',106 if small else 83,fg)
   label(60,218,t('One developer.','一个开发者，'),64 if small else 44,fg)
   label(60,302,t('A team of AI agents.','带一支 AI 团队。'),64 if small else 44,accent)
   save(('mobile' if small else 'cover')+('-dark' if dark else '-light'))
 for key,title,steps in [
 ('vision',t('Across releases  /  Vision','跨版本协作  /  愿景'),t(['Brief','Design','Verify','Recall'],['定义需求','确认设计','交付验收','追溯决策'])),
 ('roles',t('One saved crew, one active reviewer','小组里有两个角色，本次只请复核员'),t(['Crew','Select','Reviewer','Send'],['保存小组','按需选人','只选复核员','发送任务'])),
 ('access',t('Before delegating','委派前逐项确认'),t(['Project','Branch','Provider','Access'],['项目范围','工作分支','服务提供方','本次权限'])),
 ('handoff',t('Who decides?','谁来做决定？'),t(['You: brief','Lead: split','Peer: test','You: accept'],['你定标准','主成员分工','同伴复核','你来验收'])),
 ('iteration',t('Planned design review','设计复核流程 · 规划中'),t(['Compare','Approve','Build','Try it'],['比较方案','确认定稿','开发实现','实际试用']))]:
  canvas(1200,270,ink);label(46,60,title,39,paper);weave(1010,53,134,mint,orange)
  d.line((50,145,1148,145),mint,3)
  for i,v in enumerate(steps):
   x=52+285*i;d.ellipse((x-10,135,x+10,155),orange if i==3 else mint);label(x,207,v,32,paper)
  save(key)
 frames=[]
 for i,(head,sub) in enumerate(t([('Filter by Design','Keep the subject on every page.'),('Page 1 passes','All three books match.'),('Page 2 breaks the rule','River Kings belongs to History.'),('Hold the release','The lead confirms the mismatch.')],[('只看设计类','翻页后也必须保持所选分类。'),('第一页符合要求','三本书都属于设计类。'),('第二页出现了例外','《River Kings》属于历史类。'),('暂不通过验收','主 Agent 对照要求，确认分类有误。')])):
  canvas(1200,490,ink);label(46,54,'ATLAS    /    '+t('ILLUSTRATED REVIEW','复核示意'),23,mint)
  label(44,185,head,41,paper);label(46,259,sub,26,paper,False)
  for j in range(4):d.rounded_rectangle((48+j*66,410,104+j*66,418),4,orange if j==i else '#527072')
  d.rounded_rectangle((620,35,1160,455),25,paper)
  label(655,94,'Design    /    '+t('Page ','第 ')+str(1+(i>=2))+t('',' 页'),32,ink)
  for j,v in enumerate(['Form','Type','Grid'] if i<2 else ['Ink','River Kings','Space']):
   y=190+90*j;bad=v=='River Kings'
   if bad:d.rounded_rectangle((642,y-37,1138,y+37),12,'#ffcfba')
   label(660,y,v,30,ink);label(980,y,'History' if bad else 'Design',27,'#9b3217' if bad else green)
  frames.append(im)
 save('finding')
 frames[0].save(out/('review-'+lang+'.gif'),save_all=True,append_images=frames[1:],duration=[2200,2000,3000,3200],loop=0)
