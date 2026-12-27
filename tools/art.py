"""Build the bilingual editorial artwork. Requires Pillow and Noto Sans CJK.
The unmodified session recordings and reports are evidence, not illustrations.
"""
from pathlib import Path
from math import sin, pi
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / 'assets'
INK, PAPER, JADE, LIME, RED = '#102c30', '#faf6ec', '#086350', '#ccf67d', '#ff7952'
STONE = '#c6ded4'


def sheet(height, color=PAPER, width=1280):
    global image, draw
    image = Image.new('RGB', (width, height), color)
    draw = ImageDraw.Draw(image)


def text(x, y, label, size=32, color=INK, align='lm'):
    font = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', size, index=2)
    bounds = draw.textbbox((x, y), label, font=font, anchor=align)
    assert bounds[0] >= 0 and bounds[2] <= image.width and bounds[3] <= image.height, label
    draw.text((x, y), label, fill=color, font=font, anchor=align)


def panel(x, y, w, h, color, radius=22):
    draw.rounded_rectangle((x, y, x+w, y+h), radius, color)


def loom(x, y, w, colors):
    # Fold three ribbons into a W. Alternate the foreground at each crossing.
    for i, color in enumerate(colors):
        for j in range(14):
            line = []
            for k in range(301):
                u = k / 300
                v = .29 + .215*sin(4*pi*u - pi/2 + (i-1)*.62 + j*.018)
                line.append((x+w*u, y+w*(v + j*.006)))
            draw.line(line, color, max(2, round(w*.004)))


def save(key):
    image.save(OUT / f'{key}-{lang}.png', optimize=True)


def tr(en, zh):
    return zh if lang == 'zh' else en


def covers():
    for dark in (True, False):
        bg, fg, accent = (INK, PAPER, LIME) if dark else (PAPER, INK, JADE)
        for mobile in (True, False):
            sheet(1080 if mobile else 500, bg)
            text(52, 100, 'Workloom', 128 if mobile else 90, fg)
            text(60, 255, tr('Lead your AI team.', '带一支 AI 团队。'), 72 if mobile else 52, fg)
            text(60, 345, tr('Decide what ships.', '由你决定何时发布。'), 72 if mobile else 52, accent)
            loom(90 if mobile else 655, 402 if mobile else 52, 1100 if mobile else 565,
                 [accent, RED, STONE if dark else INK])
            save(('mobile' if mobile else 'cover') + ('-dark' if dark else '-light'))


def delegation():
    sheet(412, INK)
    for i, label in enumerate(tr(['Build', 'Review'], ['开发实现', '独立复核'])):
        y = 108+196*i
        points = [(275, 206), (395, 206), (490, y), (790, y), (885, 206), (990, 206)]
        draw.line(points, LIME if not i else RED, 7)
        panel(485, y-47, 310, 94, LIME if not i else RED)
        text(640, y, label, 37, INK, 'mm')
    for x, title, sub in [(162, tr('Lead','主 Agent'), tr('Assign','分工')),
                          (1118, tr('You','你'), tr('Accept?','是否验收？'))]:
        draw.ellipse((x-120,86,x+120,326), PAPER)
        text(x,185,title,39,INK,'mm')
        text(x,239,sub,27,JADE,'mm')
    save('handoff')


def roles():
    sheet(374, STONE)
    for i, (label, detail) in enumerate([
        (tr('Requirements','需求分析'), tr('Clarify scope','澄清范围')),
        (tr('Reviewer','搜索复核'), tr('Check results','核对结果'))]):
        x = 46+i*365
        panel(x,38,340,294,PAPER)
        draw.ellipse((x+27,67,x+83,123), JADE if i else STONE)
        if i:
            draw.line([(x+39,94),(x+51,106),(x+72,80)],LIME,6)
        text(x+25,193,label,35)
        text(x+25,259,detail,27,JADE)
    text(808,127,tr('Saved crew: 2','保存的小组：2 人'),38)
    text(808,213,tr('This task: 1','本次任务：1 人'),38,JADE)
    save('roles')


def boundaries():
    sheet(378, PAPER)
    panel(38,36,510,306,INK)
    panel(732,36,510,306,JADE)
    for x, title, detail in [(78,tr('Device','本机'),tr('Files and local history','文件与本地历史')),
                             (770,tr('Provider','服务方'),tr('Request and context','请求与相关上下文'))]:
        text(x,125,title,48,LIME)
        text(x,230,detail,30,PAPER)
    draw.line((520,189,744,189),RED,8)
    draw.polygon([(717,165),(759,189),(717,213)],RED)
    save('access')


def design():
    sheet(410, INK)
    for i in range(3):
        x = 45 + 410*i
        panel(x,42,370,270,LIME if i==2 else STONE)
        panel(x+23,68,324,36,INK)
        for j in range(i+1):
            panel(x+24+j*(320//(i+1)),124,306//(i+1),156,JADE,8)
        text(x,356,['A','B','C'][i]+('   /   '+tr('Approved','已定稿') if i==2 else ''),30,PAPER)
    save('iteration')
    sheet(445)
    for i, title in enumerate(tr(['Plan','Design','Build','Remember'],['需求规划','设计画布','研发验收','项目记忆'])):
        x = 40+304*i
        panel(x,45,284,352,[INK,JADE,STONE,LIME][i])
        color = PAPER if i<2 else INK
        text(x+24,330,title,36,color)
        if i==0:
            for j in range(3):
                draw.line((x+36,110+50*j,x+225-30*j,110+50*j),color,12)
        elif i==1:
            for j in range(2):
                panel(x+36+110*j,95,92,147,color,9)
        elif i==2:
            draw.line([(x+36,166),(x+110,230),(x+231,97)],INK,24)
        else:
            for j in range(3):
                draw.ellipse((x+42+30*j,100,x+172+30*j,230),outline=INK,width=7)
    save('vision')


def exercise():
    frames = []
    headings = tr(['Select Design','Page one passes','A history book?','Reject the filter'],
                  ['选择设计类','第一页符合要求','混入一本历史书？','筛选未通过验收'])
    for i, heading in enumerate(headings):
        sheet(514,INK)
        text(52,72,'ATLAS   /   '+tr('PRACTICE','练习'),25,LIME)
        text(52,201,heading,44,PAPER)
        text(52,290,tr('Subject: Design','所选分类：设计'),30,STONE)
        for j in range(4):
            panel(52+j*71,430,59,8,RED if j==i else JADE,4)
        for j, name in enumerate(['Form','Type','Grid'] if i<2 else ['Ink','River Kings','Space']):
            x = 555+226*j
            bad = name=='River Kings'
            panel(x,65,208,375,RED if bad else [STONE,LIME,PAPER][j],10)
            draw.line((x+14,66,x+14,439),INK,3)
            text(x+26,123,name,28)
            text(x+26,380,'History' if bad else 'Design',27)
            for k in range(j+1):
                draw.ellipse((x+40+k*19,185,x+140+k*19,285),outline=INK,width=5)
        frames.append(image)
    save('finding')
    frames[0].save(OUT/f'review-{lang}.gif', save_all=True, append_images=frames[1:],
                   duration=[1800,2000,2400,3200], loop=0)


if __name__ == '__main__':
    sheet(512, INK, 512)
    loom(40,105,432,[LIME,RED,PAPER])
    image.save(OUT/'mark.png')
    for lang in ('en','zh'):
        covers()
        delegation()
        roles()
        boundaries()
        design()
        exercise()
