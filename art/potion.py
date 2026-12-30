import draw as D, draw2 as D2, kitty, math, random
from PIL import Image, ImageDraw, ImageChops, ImageFilter
H,O=D.H,D.O
G=[('#d95f78','#8b2f4c','#f49aa8'),('#8d6cda','#4a3190','#c0a8f8'),('#3fa3bb','#1c5d75','#96e4ee'),('#e39a32','#8a4d12','#ffdf8a')]
W,HT=44,48
def sh(m,dx,dy):
    r=Image.new('L',m.size);r.paste(m,(dx,dy));return r
def ell(d,cx,cy,rx,ry):d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=255)
# 모양: 몸통을 그리고 (목 왼쪽, 목 오른쪽, 목 위 y, 액체 높이, 무늬 중심)을 돌려준다
def s_round(d): ell(d,22,32,15,14);d.rectangle((18,10,26,24),fill=255);return 18,26,10,25,(22,34)
def s_cone(d): d.polygon([(18,18),(26,18),(38,42),(35,46),(9,46),(6,42)],fill=255);d.rectangle((18,10,26,20),fill=255);return 18,26,10,27,(22,37)
def s_eye(d): ell(d,22,32,18,13);d.rectangle((17,12,27,22),fill=255);return 17,27,12,24,(22,33)
def s_square(d): d.rounded_rectangle((8,19,36,46),4,fill=255);d.rectangle((17,10,27,20),fill=255);return 17,27,10,25,(22,35)
def s_vial(d): d.rounded_rectangle((12,14,32,46),5,fill=255);d.rectangle((16,9,28,16),fill=255);return 16,28,9,19,(22,32)
def s_bell(d): ell(d,22,29,14,12);d.rounded_rectangle((7,30,37,46),4,fill=255);d.rectangle((18,10,26,20),fill=255);return 18,26,10,23,(22,34)
def s_hour(d): d.polygon([(9,12),(35,12),(35,17),(25,28),(25,31),(35,41),(35,46),(9,46),(9,41),(19,31),(19,28),(9,17)],fill=255);return 14,30,11,18,(22,40)
def s_orb(d): ell(d,22,30,16,16);d.rectangle((18,8,26,16),fill=255);return 18,26,8,21,(22,31)
def s_heart(d): ell(d,14,25,9,9);ell(d,30,25,9,9);d.polygon([(5,28),(39,28),(23,46),(21,46)],fill=255);d.rectangle((18,10,26,26),fill=255);return 18,26,10,22,(22,31)
def s_gourd(d): ell(d,22,22,9,8);ell(d,22,36,16,10);d.rectangle((18,8,26,18),fill=255);return 18,26,8,20,(22,37)
def s_hex(d): d.polygon([(14,18),(30,18),(38,32),(30,46),(14,46),(6,32)],fill=255);d.rectangle((17,10,27,20),fill=255);return 17,27,10,24,(22,33)
def s_tear(d): ell(d,22,34,13,12);d.polygon([(19,12),(25,12),(34,30),(10,30)],fill=255);d.rectangle((18,10,26,18),fill=255);return 18,26,10,27,(22,35)
def s_long(d): d.rounded_rectangle((10,26,34,46),7,fill=255);d.rectangle((17,10,27,28),fill=255);return 17,27,10,24,(22,36)
def s_dome(d): d.pieslice((5,14,39,48),180,360,fill=255);d.rounded_rectangle((5,30,39,46),3,fill=255);d.rectangle((17,9,27,18),fill=255);return 17,27,9,24,(22,35)
def s_jar(d): d.rounded_rectangle((6,17,38,46),7,fill=255);d.rectangle((12,11,32,20),fill=255);return 12,32,11,23,(22,34)
def s_moon(d): ell(d,22,31,17,15);d.rectangle((18,8,26,20),fill=255);d.polygon([(5,40),(39,40),(34,46),(10,46)],fill=255);return 18,26,8,24,(22,33)
def s_twin(d): ell(d,14,34,10,12);ell(d,30,34,10,12);d.rectangle((14,22,30,46),fill=255);d.rectangle((17,10,27,26),fill=255);return 17,27,10,26,(22,35)
def s_urn(d): d.polygon([(11,17),(33,17),(39,27),(29,46),(15,46),(5,27)],fill=255);d.rectangle((16,9,28,20),fill=255);return 16,28,9,22,(22,31)
SH=[s_round,s_cone,s_eye,s_square,s_vial,s_bell,s_hour,s_orb,s_heart,s_gourd,s_hex,s_tear,s_long,s_dome,s_bell,s_hex,s_orb,s_round,s_vial,s_dome,
    s_jar,s_long,s_gourd,s_tear,s_moon,s_urn,s_square,s_twin,s_hex,s_dome,s_bell,s_urn,s_moon,s_jar,s_cone,s_square,s_dome,s_bell,s_twin,s_urn]
GR=[0,3,1,1,2,0,3,2,0,3,0,0,1,1,1,2,2,2,3,3]+[0]*5+[1]*5+[2]*5+[3]*5
M=['''
...ww.....
..wwwww...
.wwwwwwww.
wwwwwwwwww
.wwwwwwww.
..........
..ww..ww..
.ww..ww...''','''
....w....
...ww....
...www...
.w.wwww..
.wwwwwww.
wwwllwwww
wwllllwww
.wllllww.
..wllww..''','''
....wwwww....
..wwwwwwwww..
.wwwwkkkwwww.
wwwwkklkkwwww
.wwwwkkkwwww.
..wwwwwwwww..
....wwwww....''','''
..wwww..
.ww..ww.
.ww..ww.
wwwwwwww
wwwkkwww
wwwkkwww
wwwwwwww
.wwwwww.''','''
.wwwwwwll.
wwwkkwwlll
wkkkkkklll
wkkkkkkkl.
wkllllkkw.
wkkkkkkkw.
wklllkkkw.
wkkkkkkkw.
wkkllllkw.
wkkkkkkkw.
wwwwkwwww.
.wwwwwww..''','''
...wwww...
..wwwwww..
.wwwwwwww.
.wkkwwkkw.
.wkkwwkkw.
.wwwwwwww.
.wwwkkwww.
.wwwwwwww.
.wwwwwwww.
.w.ww.ww..''','','''
......www......
....wwwwwww....
...wwwwwwwww...
...wwwwwwwww.ll
..wwwwwwwwwwlll
..wwwwwwkkkll..
..wwwkkklllk...
.lkkklllkkww...
lllllkkwwww....
ll..wwwwwww....
......www......''','''
...wwww..
..www....
.www.....
.www.....
.www....w
.wwww..ww
..wwwwww.
...wwww..''','''
.wwwwwwwww.
wwwwwwwwwww
wwkwwkwwkww
wwwwwwwwwww
.wwwwwwwww.
...www.....
...ww......
...w.......''','''
.wwww.wwww.
wwwwwwwwwww
wkkkwwwkkkw
wwwwwwwwwww
wkkkwwwkkkw
wwwwwwwwwww
wkkwwwwwkkw
wwwwwwwwwww
.wwww.wwww.''','''
.......ww
.....wwww
...wwwkww
..wwwkwww
.wwwkwww.
.wwkwwww.
.wkwwww..
.kwww....
k........''','''
....wwww.
...wwww..
..wwww...
.wwwwwww.
wwwwwww..
...www...
..www....
..ww.....
.w.......''','''
wwwwwwwwwww..
wkkkkkkkkkw..
wkllkkkkkkwww
wkllkkkkkkwww
wkllkkkkkkwww
wkkkkkkkkkw..
wwwwwwwwwww..''','''
....l....
....l....
...ww....
...ww....
.wwwwwww.
.wkwkwkw.
wwwwwwwww
wwwwwwwww
wkkwkkwkw
wwwwwwwww''','''
....wwww....
...ww..ww...
.wwwwwwwwww.
wwwkwwwwkwww
wwwkwwwwkwww
wwwkwwwwkwww
wwwkwwwwkwww
.wwwwwwwwww.''','''
..wwwww..
.wwkkkww.
.wk...ww.
......ww.
....www..
...www...
...ww....
.........
...ww....
...ww....''','''
...l..l....
..l..l.....
...l..l....
.wwwwwwwww.
wwwwwwwwwww
wkkkkkkkkkw
.wwwwwwwww.
..wwwwwww..
...wwwww...''','''
.......ww
......www
.....wwkw
....wwkw.
...wwkw..
..wwkw...
..wkw....
.lww.....
.ll......''','''
.wwwwwwwww.
wwwwwwwwwww
wwwkwwwkwww
wwkkwwkkwww
wkkkwkkkwww
wwkkwwkkwww
wwwkwwwkwww
.wwwwwwwww.
.....www...
......ww...''',
# 여기부터 2026-12-30에 더한 20종
'''
.w.......w.
.ww.....ww.
.wwwwwwwww.
wwwwwwwwwww
wwkwwwwwkww
wwkwwwwwkww
wwwwwkwwwww
.wwwkwkwww.
..wwwwwww..''','''
...w...w...
....w.w....
wwwwwwwwwww
wkkkkkkkkww
wkllkkkkkkw
wklkkkkkkww
wkkkkkkkkkw
wkkkkkkkkww
wwwwwwwwwww
..ww...ww..''','''
wwwwwwwww
wkkkkkkkw
wkkkllkkw
wkkkllkkw
wkwkkkkww
wwwwkwwww
wkkkkkkkw
wwwwwwwww
wwwwwwwww
wwwwwwwww''','''
....w....
...www...
...www...
..wwwww..
.wwwwwww.
wwwwwwwww
wlwwwwwww
wllwwwwww
.wllwwww.
..wwwww..''','''
.....w.....
...wwwww...
.wwwwwwwww.
wwwwwwwwwww
wwkwwkwwkww
w....w....w
.....w.....
.....w.....
...w.w.....
...www.....''','''
...wwwww...
..wwwwwww..
.wwwwkwwww.
wwwwkkkkwww
wwwkwkwwwww
wwwwkkkwwww
wwwwwkwkwww
wwwkkkkwwww
.wwwwkwwww.
..wwwwwww..''','''
wwwwwwwwwww
wkkkkwkkkkw
wkllkwwwwww
wkllkwkkkkw
wkkkkwwwwww
wwwwwwwwwww
wkkkkkkkkkw
wwwwwwwwwww
wkkkkkkkwww
wwwwwwwwwww''','''
..wwwwww..
.ww....ww.
ww..ww..ww
w..wwww..w
w.ww..w..w
w.w..ww..w
w.wwww..ww
w......ww.
ww....ww..
.wwwwww...''','''
.wwwwwwww.
wwwwwwwwww
wwkkwwkkww
wwkkwwkkww
wwwwwwwwww
wwwwwwwwww
wwwkkkkwww
wwkwwwwkww
wwwwwwwwww
.wwwwwwww.''','''
..wwwww....
.ww...ww...
ww.l...ww..
w.l.....w..
w.......w..
ww.....ww..
.ww...www..
..wwwwwwww.
.......wwww
........www''','''
....wwwwwww
....wwwwwww
....w.....w
....w.....w
....w.....w
.wwww..wwww
wwwww.wwwww
wwwww.wwwww
.www...www.''','''
wwwwwwwwwww
wkkkkkkkkkw
wkllkkkkkkw
wkllkkwkkkw
wkkkkwwwkkw
wkkwwwwwwkw
wkwwwwwwwww
wwwwwwwwwww
wwwwwwwwwww''','''
...........ww
....wwwww.www
...wwwwwwwwl.
..wwwwwwwwl..
..wwkwwwllw..
..wwwwllwww..
..wllllwwkw..
.lllwwwwww...
www.wwwww....
ww...........''','''
..ww...ww..
.wwww.wwww.
.wwwwwwwww.
..wwwwwww..
....www....
.....w.....
.wwwwwwwww.
..wwwwwww..
..wwwwwww..
...wwwww...''','''
w.w.www.w.w
wwwwwwwwwww
wwwwwwwwwww
.wwwwwwwww.
..wwwwwww..
..wwkkkww..
..wkkkkkw..
..wkkkkkw..
.wwkkkkkww.
wwwwwwwwwww''','''
...wwwww...
...w...w...
wwwwwwwwwww
wwwwwwwwwww
.kkkkkkkkk.
.wwwwwwwww.
.wwwkkkwww.
.wwwwwwwww.
.wwwwwwwww.
.wwwwwwwww.''','''
...ww......
...www.....
...wkww....
...wwkww...
wwwwwwkwwww
wwwwwwwwwww
wwwwwwwwwww
kkkkkkkkkkk
wwwwwwwwwww''','''
.........w.
......www.w
..wwwwwww.w
wwwwwwwww.w
wwwwwwwww.w
wwwwwwwww.w
..wwwwwww.w
..ww..www.w
..ww.....w.
..ww.......''','''
.....www...
....wwwww..
...wwkkwww.
...wwkkwww.
..wwwwwwww.
.wwwwwwww..
wwwwwwww...
ww.www.....
.l.ww......
ll..w......''','''
..w.....w..
.ww.www.ww.
..wwwwwww..
.wwwwkwwww.
.wwwwkwwww.
.wwwwkkkww.
.wwwwwwwww.
.wwwwwwwww.
..wwwwwww..
.ww.....ww.''']
def bottle(i,cork=True):
    base,dark,light=map(H,G[GR[i]]);m=Image.new('L',(W,HT));x0,x1,top,lv,(cx,cy)=SH[i](ImageDraw.Draw(m))
    im=Image.new('RGBA',(W,HT));out=m
    for v in((1,0),(-1,0),(0,1),(0,-1)):out=ImageChops.lighter(out,sh(m,*v))
    im.paste(H(O),mask=out);mix=lambda a,b,t:tuple(round(a[k]*(1-t)+b[k]*t) for k in range(3))+(255,)
    im.paste(mix(H('#2b2850'),light,.32),mask=m)                                   # 빈 유리
    rim=ImageChops.subtract(m,sh(m,2,0));im.paste(mix(H('#2b2850'),light,.7),mask=rim)
    liq=m.copy();ImageDraw.Draw(liq).rectangle((0,0,W,lv-1),fill=0)
    if i==6:                                                                       # 모래시계: 위아래 모래
        ld=ImageDraw.Draw(liq);ld.rectangle((0,18,W,36),fill=0);t=Image.new('L',m.size);td=ImageDraw.Draw(t);td.rectangle((9,19,35,28),fill=255);td.rectangle((22,28,22,40),fill=255);td.polygon([(22,35),(9,43),(9,46),(35,46),(35,43)],fill=255);liq=ImageChops.multiply(t,m)
    im.paste(base,mask=liq)
    im.paste(dark,mask=ImageChops.subtract(liq,sh(liq,-3,-3)))
    im.paste(mix(base,light,.55),mask=ImageChops.multiply(ImageChops.subtract(liq,sh(liq,3,0)),sh(liq,0,2)))
    im.paste(light,mask=ImageChops.subtract(liq,sh(liq,0,2)) if i!=6 else ImageChops.subtract(liq,sh(liq,0,1)))
    d=ImageDraw.Draw(im);px=im.load()
    if i!=6:
        # 반짝임과 거품
        rnd=random.Random(i+3)
        for _ in range(26):
            x,y=rnd.randrange(8,36),rnd.randrange(lv+3,45)
            if liq.getpixel((x,y)) and liq.getpixel((max(0,x-2),y)) and liq.getpixel((min(W-1,x+2),y)):px[x,y]=light if rnd.random()<.5 else dark
        rows=M[i].strip('\n').split('\n');w=max(map(len,rows));ox,oy=cx-w//2,cy-len(rows)//2
        pal={'w':H('#fff4dc'),'k':dark,'l':light if i!=1 else H('#ff8a5c')}
        for y,r in enumerate(rows):
            for x,c in enumerate(r):
                if c!='.':
                    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
                        X,Y=ox+x+a,oy+y+b;yy,xx=y+b,x+a
                        if not(0<=yy<len(rows) and 0<=xx<len(rows[yy]) and rows[yy][xx]!='.'):px[X,Y]=dark
        for y,r in enumerate(rows):
            for x,c in enumerate(r):
                if c!='.':px[ox+x,oy+y]=pal[c]
    # 유리 하이라이트
    ys=[y for y in range(top+10,42) if m.getpixel((cx,y))]
    for y in range(24,31):
        xs=[x for x in range(W) if m.getpixel((x,y))]
        if xs and i!=6:px[xs[0]+3,y]=H('#ffffff')
    if i!=6:
        xs=[x for x in range(W) if m.getpixel((x,33))];px[xs[0]+3,33]=H('#ffffff')
    # 목 테두리, 코르크 / 모래시계 뚜껑
    if i==6:
        for y in(8,44):d.rectangle((6,y,38,y+3),fill=H('#a8694a'),outline=H(O));d.line((7,y+1,37,y+1),fill=H('#d9986a'))
        for x in(7,36):d.rectangle((x,12,x+1,43),fill=H('#8a5240'))
    else:
        if cork:d.rectangle((x0+1,top-6,x1-1,top),fill=H('#b9794f'),outline=H(O));d.line((x0+2,top-5,x1-2,top-5),fill=H('#e0a878'));px[x0+4,top-3]=px[x1-3,top-2]=H('#8a5240')
        d.rectangle((x0-2,top,x1+2,top+3),fill=mix(H('#2b2850'),light,.6),outline=H(O));d.line((x0-1,top+1,x1,top+1),fill=light)
        if i in(0,3,5,9,11,14,17,19,22,25,27,31,34,37):                                                         # 목에 묶은 끈
            c=H(G[(GR[i]+3)%4][0]);d.rectangle((x0,top+6,x1,top+7),fill=c);d.line((x1,top+8,x1+2,top+11),fill=c);d.line((x1-2,top+8,x1-1,top+12),fill=c)
    return im
def glow(im,x,y,r,c,a):
    g=Image.new('RGBA',im.size)
    for k,t in((1,.35),(.72,.7),(.45,1)):
        q=Image.new('RGBA',im.size);ImageDraw.Draw(q).ellipse((x-r*k,y-r*k,x+r*k,y+r*k),fill=H(c)[:3]+(int(a*t),));g=Image.alpha_composite(g,q)
    im.alpha_composite(g)
def candle(im,x,y,h):
    glow(im,x+2,y-h-3,15,'#ffb84d',60);d=ImageDraw.Draw(im)
    d.rectangle((x,y-h,x+4,y),fill=H('#fff0cf'),outline=H(O));d.line((x+3,y-h+1,x+3,y-1),fill=H('#d9b98a'));d.line((x+1,y-h+1,x+1,y-h+3),fill=H('#ffffff'))
    for a,b,c in((2,-1,O),(2,-2,'#ff8a3c'),(1,-3,'#ff8a3c'),(3,-3,'#ff8a3c'),(2,-3,'#fff3b0'),(2,-4,'#ffd35c'),(2,-5,'#ff8a3c')):im.putpixel((x+a,y-h+b),H(c))
def web(d,x,y,s,r):
    c=H('#7d6f9e')
    for a in(0,.4,.8,1.2,1.57):d.line((x,y,x+s*r*math.cos(a),y+r*math.sin(a)),fill=c)
    for q in(.4,.75):
        p=[(x+s*r*q*math.cos(a),y+r*q*math.sin(a)) for a in(0,.4,.8,1.2,1.57)];d.line(p,fill=c)
HEAD,ROW,SW=58,48,130
def scene(rows=2,glows=True,pose='idle',step=None):
    SHT=HEAD+ROW*rows+3
    im=Image.new('RGBA',(SW,SHT),H('#2a2148'));d=ImageDraw.Draw(im);R=lambda a,c,o=None:d.rectangle(a,fill=H(c),outline=H(o) if o else None)
    for y in range(0,HEAD,8):                                                      # 돌벽
        for x in range(-(y//8%2)*9,SW,18):R((x,y,x+17,y+7),'#30264f','#231b3d')
    glow(im,29,46,40,'#7be06a',46)
    d.line((62,0,SW,0),fill=H('#6b4338'))
    for x,c in((102,'#8d6cda'),(112,'#4e8a4a'),(122,'#d95f78')):        # 말린 약초
        d.line((x,0,x,4),fill=H('#c9a06a'));R((x-1,4,x+1,5),'#c9a06a')
        for a,b in((-3,7),(0,6),(3,7),(-2,10),(2,10),(0,12)):R((x+a-1,b,x+a,b+2),c);im.putpixel((x+a-1,b),H('#d6efb0' if c[1] in'45' else '#ffd6dc'))
    # 솥과 사서
    if step is not None:kitty.tail(im,0,0,step)
    kitty.head(im,0,0,pose);d=ImageDraw.Draw(im)
    R((14,53,17,57),'#1d2138',O);R((41,53,44,57),'#1d2138',O)
    d.ellipse((8,34,50,56),fill=H('#343a5c'),outline=H(O));d.arc((11,36,47,54),110,190,fill=H('#7079a8'));d.arc((12,36,46,53),120,180,fill=H('#535c8a'))
    d.ellipse((7,31,51,40),fill=H('#4a5280'),outline=H(O));d.ellipse((10,32,48,38),fill=H('#7be06a'),outline=H('#2e6b3a'));d.line((16,34,30,34),fill=H('#c9ffb0'));R((36,35,38,36),'#c9ffb0')
    for x,y,s in((14,30,3),(44,28,3),(48,22,2),(11,24,2),(52,15,1),(8,16,1)):d.ellipse((x-s,y-s,x+s,y+s),fill=H('#7be06a'),outline=H('#2e6b3a'));im.putpixel((x-(s>1),y-(s>1)),H('#eaffdc'))
    kitty.paws(im,0,0,pose);d=ImageDraw.Draw(im)
    # 찬장
    d.rectangle((0,HEAD,SW,SHT),fill=H('#191430'))
    for x in range(6,SW,17):d.line((x,HEAD,x,SHT),fill=H('#221a40'))
    for i in range(rows):
        y=HEAD+i*ROW
        d.rectangle((0,y,SW,y+3),fill=H('#0f0c20'))
        for c in(0,1,2) if glows else():glow(im,25+c*40,y+20,20,G[GR[i*3+c]][0],62)
        p=y+33;candle(im,(43,83)[i%2],p-1,(13,9)[i%2]);d=ImageDraw.Draw(im)
        for a in((83,43)[i%2],):                                                   # 수정
            for x,h,c in((a-1,9,'#8d6cda'),(a+2,13,'#c0a8f8'),(a+5,7,'#8d6cda')):d.polygon([(x-2,p-1),(x-2,p-h+3),(x,p-h),(x+2,p-h+3),(x+2,p-1)],fill=H(c),outline=H(O))
        d.rectangle((0,p,SW,p+4),fill=H('#7a4a3c'));d.line((0,p,SW,p),fill=H('#c48a5e'));d.line((0,p+4,SW,p+4),fill=H('#4b2b2e'));d.line((0,p+5,SW,p+5),fill=H(O))
        for x in range(9+i*7,SW,31):d.line((x,p+2,x+7,p+2),fill=H('#5c3431'))
    for x in(0,SW-5):d.rectangle((x,HEAD,x+4,SHT),fill=H('#5c3431'),outline=H(O));d.line((x+1,HEAD,x+1,SHT),fill=H('#94604a'))
    d.rectangle((0,HEAD-3,SW,HEAD+2),fill=H('#94604a'),outline=H(O));d.line((0,HEAD-2,SW,HEAD-2),fill=H('#d9986a'))
    web(d,SW-6,HEAD+3,-1,16);web(d,5,HEAD+3+ROW*(rows-1)+3,1,11)
    return im
if __name__=='__main__':
    for i in range(len(SH)):bottle(i).save(f'potion{i}.png')
    scene().save('potion_scene.png')
