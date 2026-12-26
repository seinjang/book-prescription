import brew as B, potion as P, draw as D, draw2 as D2, random, math
from PIL import Image, ImageDraw
H,O=D.H,D.O
def new(f):
    im=Image.new('RGBA',(16,16));d=ImageDraw.Draw(im);f(d,lambda a,c:d.rectangle(a,fill=H(c)),lambda p,c:d.point(p,fill=H(c)));return im
def feather(d,R,p):
    d.polygon([(13,1),(14,5),(9,11),(4,13),(3,10),(7,4)],fill=H('#96e4ee'));d.polygon([(14,5),(9,11),(4,13),(8,8)],fill=H('#46a5bb'));d.line((13,2,1,15),fill=H('#fff4dc'));p([(6,5),(5,7),(11,9)],'#2f2553')
def crystal(d,R,p):
    d.polygon([(8,0),(12,5),(12,11),(8,15),(4,11),(4,5)],fill=H('#8d6cda'));d.polygon([(8,0),(8,15),(4,11),(4,5)],fill=H('#c0a8f8'));d.line((4,5,12,5),fill=H('#e9dcff'));p([(6,8),(6,9)],'#ffffff')
def clover(d,R,p):
    for x,y in((2,1),(9,1),(2,7),(9,7)):d.ellipse((x,y,x+5,y+5),fill=H('#6fbf5f'));p([(x+1,y+1),(x+2,y+1)],'#c4f0a8')
    R((7,5,8,8),'#4e8a4a');d.line((8,9,11,15),fill=H('#4e8a4a'));p([(4,4),(11,4),(4,9),(11,9)],'#4e8a4a')
def snow(d,R,p):
    c=H('#d8f6fa');d.line((8,0,8,15),fill=c);d.line((1,8,15,8),fill=c);d.line((3,3,13,13),fill=c);d.line((13,3,3,13),fill=c);p([(6,1),(10,1),(6,15),(10,15),(1,6),(1,10),(15,6),(15,10)],'#96e4ee');R((7,7,9,9),'#ffffff')
def honey(d,R,p):
    R((3,4,12,14),'#e39a32');R((3,4,4,14),'#ffdf8a');R((11,5,12,14),'#b06a1c');R((2,1,13,3),'#a8694a');R((3,1,12,1),'#d9986a');R((5,7,10,11),'#fff4dc');p([(7,8),(8,8),(6,9),(9,9),(7,10),(8,10)],'#e39a32');R((13,4,13,8),'#ffdf8a')
def cookie(d,R,p):
    d.ellipse((1,1,14,14),fill=H('#d9986a'));d.arc((1,1,14,14),20,110,fill=H('#94604a'));d.ellipse((11,-1,17,5),fill=(0,0,0,0))
    for x,y in((4,4),(8,6),(4,9),(10,10),(7,12)):R((x,y,x+1,y+1),'#5c3431')
    p([(3,3),(6,2),(2,6)],'#f8d0a0')
def fish(d,R,p):
    d.polygon([(0,3),(5,7),(0,12)],fill=H('#46a5bb'));d.ellipse((3,3,15,12),fill=H('#96d9e4'));d.arc((3,3,15,12),20,160,fill=H('#46a5bb'));p([(12,6)],O);p([(9,6),(9,7),(8,8),(9,9)],'#46a5bb');p([(6,5),(7,4),(8,4)],'#ffffff')
def cloud(d,R,p):
    d.ellipse((0,7,7,13),fill=H('#ffffff'));d.ellipse((3,2,11,11),fill=H('#ffffff'));d.ellipse((8,6,15,13),fill=H('#ffffff'));R((4,10,12,13),'#ffffff');R((3,13,12,13),'#c0a8f8');p([(2,12),(13,12),(6,11),(7,11),(12,10)],'#d9c9ff')
def paw(d,R,p):
    for x,y in((1,5),(4,1),(9,1),(12,5)):d.ellipse((x,y,x+3,y+4),fill=H('#f49aa8'))
    d.ellipse((3,7,12,15),fill=H('#f49aa8'));d.arc((3,7,12,15),20,160,fill=H('#d95f78'));p([(5,9),(6,8)],'#ffd6dc')
def music(d,R,p):
    c='#c0a8f8';R((5,2,6,12),c);R((13,1,14,10),c);d.polygon([(5,2),(14,0),(14,3),(5,5)],fill=H(c));d.ellipse((1,10,6,14),fill=H('#8d6cda'));d.ellipse((9,8,14,12),fill=H('#8d6cda'));p([(2,11),(10,9)],'#e9dcff')
def petal(d,R,p):
    for a in range(5):
        x,y=8+4*math.sin(a*1.257),8-4*math.cos(a*1.257);d.ellipse((x-3,y-3,x+3,y+3),fill=H('#f49aa8'));p([(round(x)-1,round(y)-1)],'#ffd6dc')
    R((7,7,9,9),'#f6c453')
def mush(d,R,p):
    R((6,8,10,14),'#fff0cf');R((9,9,10,14),'#d9b98a');d.pieslice((1,1,15,16),180,360,fill=H('#d95f78'));R((1,8,15,9),'#8b2f4c')
    for x,y in((4,4),(9,3),(11,6),(6,6)):R((x,y,x+1,y+1),'#ffffff')
# 이름, 솥 색(0 온기 1 지혜 2 모험 3 용기 4 초록), 사서의 반응
ING=[('별가루','star',3,'반짝반짝, 좋은 재료다냥'),('고양이 털','fur',3,'잠깐, 그거 내 털이다냥!'),('달빛','moonl',1,'은은하게 우러난다냥'),('책갈피','mark',2,'읽던 데는 기억하고 있냥?'),
('불씨','fire',3,'앗 뜨거, 조심하라냥!'),('낡은 열쇠','key',1,'뭐가 열릴지 궁금하다냥'),('돛단배','ship',2,'어디로 떠나는 거냥?'),('따뜻한 차','tea',0,'향이 좋다냥, 한 모금만...'),('등대 불빛','light',1,'길 잃을 일은 없겠다냥'),('망원경','scope',2,'먼 데까지 보인다냥'),
('깃털',feather,2,'에, 에취! 간지럽다냥'),('수정 조각',crystal,1,'오, 귀한 걸 넣었다냥'),('네잎클로버',clover,4,'행운 네 장 추가다냥'),('눈송이',snow,2,'앗 차가워! 금방 녹았다냥'),('꿀 한 단지',honey,3,'꿀은 못 참는다냥'),('쿠키',cookie,3,'반쪽은 내가 먹었다냥'),
('생선',fish,2,'그건 내 간식이다냥...'),('구름 한 스푼',cloud,1,'폭신폭신해진다냥'),('발자국',paw,0,'누가 솥을 밟았냥?'),('노래 한 소절',music,1,'꼬리가 들썩인다냥'),('꽃잎',petal,0,'봄 냄새가 난다냥'),('버섯',mush,0,'숲 냄새가 난다냥')]
def icons():return [(n,D.icon(i) if isinstance(i,str) else new(i),c,s) for n,i,c,s in ING]
def hat(im,dx,dy):
    d=ImageDraw.Draw(im);X=lambda q:[(x+dx,y+dy) for x,y in q]
    d.polygon(X([(18,19),(40,19),(37,16),(21,16)]),fill=H('#5a3aa8'),outline=H(O));d.polygon(X([(22,16),(36,16),(32,7),(36,3),(30,3),(26,8)]),fill=H('#5a3aa8'),outline=H(O))
    for y,a,b in((15,23,35),(14,23,34)):d.line(X([(a,y),(b,y)]),fill=H('#f6c453'))
    d.line(X([(27,9),(25,13)]),fill=H('#8d6cda'))
def box(w=20,h=16):
    im=Image.new('RGBA',(w,h+6));d=ImageDraw.Draw(im);m=w//2
    d.rectangle((1,10,w-2,h+5),fill=H('#f0e4ff'),outline=H(O));d.rectangle((w-5,11,w-3,h+4),fill=H('#c0a8f8'));d.rectangle((0,6,w-1,10),fill=H('#fffaff'),outline=H(O))
    d.rectangle((m-2,7,m+1,h+4),fill=H('#f6c453'));d.line((m+1,7,m+1,h+4),fill=H('#c98f2b'))
    d.ellipse((m-7,0,m-1,6),fill=H('#f6c453'),outline=H(O));d.ellipse((m,0,m+6,6),fill=H('#f6c453'),outline=H(O));d.rectangle((m-2,3,m+1,6),fill=H('#c98f2b'),outline=H(O));return im
def rider():
    im=Image.new('RGBA',(66,58));d=ImageDraw.Draw(im)
    d.line((6,36,62,32),fill=H(O),width=5);d.line((6,36,61,32),fill=H('#a8694a'),width=3);d.line((14,34,60,31),fill=H('#d9986a'))
    d.polygon([(0,30),(13,32),(13,40),(0,45),(3,38)],fill=H('#e0b060'),outline=H(O))
    for y in(34,37,40):d.line((2,y,10,36),fill=H('#a8694a'))
    d.rectangle((12,32,15,40),fill=H('#d95f78'),outline=H(O))
    d.polygon([(26,26),(40,26),(45,37),(18,38),(14,33)],fill=H('#5a3aa8'),outline=H(O));d.line((20,33,28,29),fill=H('#8d6cda'))
    for x in(34,41):d.ellipse((x,31,x+5,36),fill=H('#f3a54a'),outline=H(O))
    im.alpha_composite(D2.librarian().crop((0,0,24,17)),(22,14));hat(im,5,-3);d=ImageDraw.Draw(im)
    d.line((55,33,55,37),fill=H('#f6c453'));im.alpha_composite(box(18,14),(46,37));return im
def night():
    W,Ht=78,118;im=Image.new('RGBA',(W,Ht),H('#17203a'));d=ImageDraw.Draw(im)
    for i,c in enumerate(('#1b2547','#232c5a','#33336b','#4a3b78','#694a80')):d.rectangle((0,30+i*14,W,Ht),fill=H(c))
    r=random.Random(5)
    for _ in range(34):d.point((r.randrange(W),r.randrange(80)),fill=H(r.choice(['#ffffff','#ffe7a8','#c0a8f8'])))
    P.glow(im,56,48,32,'#ffe7a8',40);d=ImageDraw.Draw(im);d.ellipse((40,32,72,64),fill=H('#ffe7a8'));d.arc((40,32,72,64),20,120,fill=H('#f6c453'))
    for x,y,s in((47,40,3),(61,52,4),(52,56,2),(63,40,2)):d.ellipse((x,y,x+s,y+s),fill=H('#f6d582'))
    for x,h,w in((0,20,17),(15,27,16),(30,17,18),(47,24,15),(61,19,18)):
        d.rectangle((x,Ht-h,x+w,Ht),fill=H('#1d2138'),outline=H(O));d.polygon([(x-2,Ht-h),(x+w//2,Ht-h-9),(x+w+2,Ht-h)],fill=H('#35233a'),outline=H(O))
        for a in(3,w-7):
            if r.random()<.8:d.rectangle((x+a,Ht-h+5,x+a+3,Ht-h+9),fill=H('#ffd35c'));d.point((x+a+1,Ht-h+7),fill=H('#a8694a'))
    return im
if __name__=='__main__':
    n=night();n.save('gift_night.png');k=rider();k.save('gift_rider.png');box(34,26).save('gift_box.png')
    w=Image.new('RGBA',(1300,740),H('#2f2553'));q=n.copy();q.alpha_composite(k,(6,38));w.paste(q.resize((468,708),0),(0,0))
    for i,(a,im,c,s) in enumerate(icons()):w.alpha_composite(im.resize((im.width*5,im.height*5),0),(490+i%7*110,20+i//7*110))
    w.alpha_composite(Image.open('gift_box.png').resize((204,192),0),(520,500));w.save('/tmp/gp.png')
