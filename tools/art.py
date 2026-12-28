from lib import *
import random,math
W,H=680,960
def full(bg,c): return f'<svg class="full" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">{R(-20,-20,W+40,H+40,bg,r=0)}{c}</svg>'
def around(cx,cy,r,ang,c,s=1):  # ang 0 = top, clockwise
    a=math.radians(ang); return G(cx+r*math.sin(a),cy-r*math.cos(a),s,c,ang)
def stars(n,seed,y2=500,f=WHITE):
    q=random.Random(seed); return "".join(C(q.uniform(0,W),q.uniform(0,y2),q.uniform(.8,2.4),f,ex=f'opacity="{q.uniform(.4,1):.2f}"') for _ in range(n))
def hill(y,a,f,ph=0,k=1.0): 
    pts=[(x,y-a*math.sin(x/W*math.pi*2*k+ph)) for x in range(-20,W+41,20)]
    return P(f"M-20 {H+20}L"+" L".join(f"{x} {yy:.1f}" for x,yy in pts)+f"L{W+20} {H+20}Z",f)
_q=random.Random(5)
STARS=[(x,y,_q.uniform(.8,2.3),round(_q.uniform(.4,1),2)) for x,y in ((_q.uniform(0,W),_q.uniform(0,H)) for _ in range(130)) if y>232 or x>560]
def cover():
    cx,cy=340,612; o="".join(C(x,y,z,WHITE,ex=f'opacity="{q}"') for x,y,z,q in STARS)
    o+=C(cx,cy,330,"#1F4563")
    for r,f in((250,PLUM),(206,SKY),(162,LEAF),(118,COR),(74,SAF)): o+=C(cx,cy,r,f)
    o+=C(cx,cy,74,SAF,"#FFD37A",5)+T(cx,cy-13,"+",56,700,INK)+P(f"M{cx-24} {cy+32}h48","none",INK,7)
    for r,n,f in((96,14,"#FFFFFF55"),(140,20,"#FFFFFF44"),(184,28,"#FFFFFF44"),(228,36,"#FFFFFF33")):
        for i in range(n):
            a=2*math.pi*i/n; o+=C(cx+r*math.cos(a),cy+r*math.sin(a),3.2,f)
    R0=248
    it=[(0,person(-14,0,1,SAF,kind=1)+person(18,0,1,SKY,"#8A5638")),(27,tree(0,0,1.25)),(52,elephant(0,0,1.05)),(80,house(0,0,1.15)),(103,pine(0,0,1.2)),(124,person(0,0,.95,COR,"#E0A878",kind=2)),(146,shop(0,0,1.05,LEAF)),(171,tree(0,0,1.2,"#46B87D")),(193,person(0,0,.9,LEAF,"#8A5638",kind=1)+person(28,0,.62,SAF)),(218,house(0,0,1.1,"#DDEBFA",PLUM)),(243,pine(0,0,1.25)),(262,pine(0,0,.95,"#2FA36B")),(285,shop(0,0,1.05)),(311,person(0,0,1,PLUM,"#C98A5E")),(333,tree(0,0,1.2))]
    for a,c in it: o+=around(cx,cy,R0,a,c)
    for a,r in((11,368),(-11,368),(31,362),(-31,362)):
        t=math.radians(a); o+=coin(cx+r*math.sin(t),cy-r*math.cos(t),15)
    o+=bird(70,330,1.3,SKY)+bird(612,320,1.1,COR,-1)
    o+=T(46,76,"CORE BANKING",62,800,WHITE,"start")+T(48,146,"Zero-cost credit & debit",33,600,SAF,"start")+T(48,198,"Almost zero. At scale. Immutable.",21,400,WHITE,"start")+T(48,246,"Sourav Sahu",26,700,WHITE,"start")
    return full(INK,o)
def p1():
    o=C(560,330,70,SAF)+cloud(120,330,1.5)+cloud(430,270,1.1)+hill(560,26,"#F9B7AD",0)+hill(650,20,"#F58F81",2)
    o+=P("M-20 960C120 900 60 800 250 780S620 760 560 660S330 620 420 560L445 560C390 625 640 600 660 680S420 850 330 870S250 930 240 960Z",INK)
    o+=P("M110 960C200 880 130 840 280 822S600 760 605 672S390 622 432 562","none",SAF,3.5,'stroke-dasharray="14 12"')
    def gate(x,y,s,l): return G(x,y,s,R(-38,-70,34,70,WHITE,INK,3,2.5)+R(-32,-60,22,18,SKYl,INK,2,2)+T(-21,-24,l,17,800,COR)+R(-6,-46,96,9,WHITE,INK,2,2)+"".join(R(-2+i*24,-44.5,12,6,COR,r=0) for i in range(4)))
    o+=bank(432,566,.8)+gate(300,622,.62,"fee")+gate(560,712,.8,"fee")+gate(350,850,1,"fee")+gate(106,925,1.15,"fee")
    o+=G(222,806,1.5,coin(0,-14,16)+P("M-7 2v10M7 2v10","none",INK,3)+C(-5,-17,1.7,INK)+C(5,-17,1.7,INK)+P("M-5 -8Q0 -12 5 -8","none",INK,2))
    o+=G(512,684,.8,coin(0,-10,14))+pine(60,700,1.5)+pine(100,722,1.1,LEAF)+tree(616,900,1.7)+tree(560,930,1.2,"#46B87D")
    return full(CORl,o)
def p2():
    cx,cy=340,610; o=hill(700,18,"#F9C767",1)
    o+=tree(90,700,2.1)+pine(600,705,2)+pine(640,712,1.4,LEAF)
    q=random.Random(4)
    def ring(r,f,sw,st):
        pts=[]
        for i in range(73):
            a=2*math.pi*i/72; k=r*(1+.022*math.sin(3*a+1)+.015*math.sin(5*a+r/60)); pts.append((cx+k*math.cos(a),cy+k*math.sin(a)))
        return P("M"+" L".join(f"{x:.1f} {y:.1f}" for x,y in pts)+"Z",f,st,sw)
    o+=ring(256,"#8A5A3B",0,"none")+ring(236,"#F3C98B",0,"none")
    for i,r in enumerate(range(222,30,-19)): o+=ring(r,"none" if i%2 else "#EDBB77",3,"#C08A4C")
    o+=C(cx,cy,24,COR)+T(cx,cy,"1",22,800,WHITE)
    o+=P("M140 838L196 790","none",INK,5)+C(208,778,24,"#FFFFFFAA",INK,5)
    for i in range(1,11):
        a=-.9+i*.34; r=30+i*18.6; o+=C(cx+r*math.cos(a),cy+r*math.sin(a),13,INK)+T(cx+r*math.cos(a),cy+r*math.sin(a),str(i+1),13,700,WHITE)
    o+=G(520,440,1,P("M0 0C-6 -40 4 -60 0 -92","none",LEAF,7)+P("M0 -60C-40 -62 -48 -92 -46 -104C-14 -104 0 -84 0 -60Z",LEAF)+P("M0 -84C30 -88 42 -112 40 -128C10 -126 -2 -106 0 -84Z","#46B87D"))
    o+=person(110,905,1.8,SKY,kind=1)+bird(560,330,1.5,COR,-1)
    return full(SAFl,o)
def p3():
    o=C(120,320,54,SAF)+cloud(520,310,1.6)+cloud(300,360,1)+hill(560,22,"#9AD9B8",.5)+hill(640,24,"#6CC596",2.4)
    o+=P("M-20 800C160 740 300 850 460 790S640 740 720 770V870C600 830 520 880 420 880S160 830 -20 900Z",SKY)+P("M40 830q14 -8 28 0t28 0M300 846q14 -8 28 0t28 0M540 806q14 -8 28 0t28 0","none","#FFFFFFAA",4)
    hs=[(90,590,1.5,"#FFE3B8",COR),(200,570,1.4,"#DDEBFA",PLUM),(420,580,1.5,"#FCDDD7",SKY),(530,565,1.3,"#FFE3B8",LEAF)]
    for x,y,s,w,r in hs: o+=house(x,y,s,w,r)
    o+=shop(310,600,1.45,COR)+tree(610,590,1.7,"#1F8257")+pine(30,600,1.5)
    P_=[(110,736,1.45,SAF,"#8A5638",1),(180,744,1.5,COR,"#E0A878",0),(222,744,.95,SKY,"#E0A878",1),(330,752,1.5,PLUM,"#C98A5E",2),(400,748,1.45,SKY,"#8A5638",0)]
    for x,y,s,c,k,kd in P_: o+=person(x,y,s,c,k,kind=kd)
    o+=elephant(560,742,1.5)+fish(200,850,1.3)+fish(470,836,1.1,SAF)+bird(270,470,1.4,PLUM)+bird(430,440,1.1,COR,-1)
    for x,y in((60,930),(200,922),(350,936),(500,920),(640,934)): o+=P(f"M{x} {y+20}V{y-6}","none","#1F8257",4)+C(x,y-14,10,SAF)+C(x,y-14,4,COR)
    return full(LEAFl,o)
def p4():
    o=C(340,360,64,WHITE)+cloud(130,300,1.4)+cloud(560,330,1.7)
    o+=P("M-20 620C80 590 170 600 190 680L230 980H-20Z",LEAF)+P("M700 600C600 580 510 600 490 680L450 980H700Z","#46B87D")
    o+=P("M170 800Q190 790 210 800T250 800T290 800T330 800T370 800T410 800T450 800T490 800T530 800V980H170Z",SKY)
    o+=P("M-20 640C80 600 160 610 186 690L226 980H-20Z",LEAF)+P("M700 620C600 590 520 606 494 690L454 980H700Z","#46B87D")
    o+=P("M150 672Q340 540 530 672L530 694Q340 566 150 694Z",INK)
    for i in range(9): 
        x=172+i*42; t=(x-150)/380; y=672-2*t*(1-t)*132; o+=P(f"M{x} {y}V{y-30}","none",INK,4)
    o+=P("M150 640Q340 508 530 640","none",INK,5)
    for i in range(5):
        x=220+i*60; t=(x-150)/380; y=672-2*t*(1-t)*132-17; o+=coin(x,y,17)+P(f"M{x-6} {y+16}l-3 8M{x+6} {y+16}l4 7","none",INK,3)
    o+=person(80,640,1.8,COR,"#E0A878",kind=1)+person(604,628,1.8,PLUM,"#8A5638")
    for x,y in((270,850),(400,880),(330,930)): o+=P(f"M{x} {y}q14 -8 28 0t28 0","none","#FFFFFFBB",4)
    o+=G(340,836,1.5,P("M-30 -8H30L20 10H-20Z",COR)+P("M0 -8V-52L26 -14H0","#FFFFFF",INK,2)+coin(-14,-20,9))+tree(120,760,1.6,"#1F8257")+pine(570,770,1.8)+pine(620,790,1.3,"#1F8257")+fish(300,900,1.1)
    return full(SKYl,o)
def p5():
    o=stars(80,9,560)+C(550,330,46,"#FFE9B0")+C(568,318,40,"#46306B")
    q=random.Random(7); 
    for i in range(12):
        h=q.randint(120,260); x=-10+i*60; o+=R(x,720-h,52,h+260,"#5A3F87",r=4)
    xs=[(20,300),(118,230),(216,360),(314,440),(412,330),(510,250),(608,310)]
    for i,(x,h) in enumerate(xs):
        o+=R(x-18,860-h,84,h+140,[SKY,COR,LEAF,SAF,SKY,COR,LEAF][i],r=8)
        for k in range(int(h//44)+1):
            y=872-h+k*44; o+=R(x-8,y,64,32,"#1B1235AA",r=5)+C(x+5,y+16,4.5,[WHITE,SAF,LEAFl][k%3])+C(x+19,y+16,4.5,[SAF,WHITE,CORl][(k+i)%3])+P(f"M{x+30} {y+16}h18","none","#FFFFFF88",4)
    tops=[(x+24,860-h) for x,h in xs]
    for a,b in zip(tops,tops[1:]): o+=P(f"M{a[0]} {a[1]}Q{(a[0]+b[0])/2} {min(a[1],b[1])-70} {b[0]} {b[1]}","none",SAF,3,'stroke-dasharray="3 9"')
    for i in(0,2,4,6): o+=person(tops[i][0],tops[i][1],.85,[COR,SAF,WHITE,PLUM][i//2],["#C98A5E","#8A5638"][i//2%2],kind=i//2%3)
    o+=R(-20,872,720,120,"#2B1D47",r=0)
    for i in range(6): o+=house(60+i*112,930,.95,["#FFE3B8","#DDEBFA","#FCDDD7"][i%3],[COR,SKY,LEAF][i%3])
    return full("#46306B",o)
def p6():
    o=stars(60,2,480)+hill(690,8,"#1C5F86",0,2)
    o+=G(340,700,1,P("M-120 10Q-90 -50 0 -54Q90 -50 120 10Z",LEAF))
    o+=G(340,650,1.9,P("M-28 0V-44Q-28 -52 -20 -52H22V-6H-20Q-28 -6 -28 0Q-28 6 -20 6H22","#FFF3DC",INK,3)+P("M-14 -38H10M-14 -28H10M-14 -18H4","none",SAF,4))
    L=[(70,640,1.25,1),(180,540,.9,1),(500,540,.9,-1),(610,640,1.25,-1),(90,870,1.75,1),(590,870,1.75,-1),(340,930,1.7,0)]
    for x,y,s,d in L:
        if d: 
            ty=y-77*s; o+=P(f"M{x} {ty}L{340-d*30} 560L{340-d*10} 660Z","#FFE08A",ex='opacity=".28"')
        else: o+=P("M340 800L290 640H390Z","#FFE08A",ex='opacity=".28"')
    o+=hill(770,8,"#17506F",1.5,2.4)
    for i,(x,y,s,d) in enumerate(L[:6]):
        o+=P(f"M{x-34*s} {y+8}Q{x} {y-14*s} {x+34*s} {y+8}Z","#0E3850")+light(x,y,s,[COR,PLUM,SAF,LEAF,SKY,COR][i])
    o+=hill(900,7,"#123F59",.4,2)+P("M270 945Q340 905 410 945Z","#0B2C40")+light(340,930,1.7,SAF)
    for x,y in((200,820),(420,850),(210,910),(470,930)): o+=P(f"M{x} {y}q12 -7 24 0t24 0","none","#FFFFFF55",3.4)
    return full(INK,o)
def p7():
    o=C(120,320,50,COR)+cloud(560,420,1.8)+cloud(80,480,1.3)
    o+=P("M-20 760L110 540L200 660L330 470L460 680L560 560L720 780V980H-20Z","#C9A7DD")+P("M330 470L290 528L322 518L345 540L372 538Z M110 540L84 584L112 574L136 578Z M560 560L530 596L560 588L590 594Z",WHITE)
    o+=hill(800,24,LEAF,.8)+hill(880,18,"#1F8257",2.6)
    bal=lambda f1,f2:P("M-62 -150C-62 -230 62 -230 62 -150C62 -110 26 -88 20 -66H-20C-26 -88 -62 -110 -62 -150Z",f1)+P("M-24 -146C-24 -232 24 -232 24 -146C24 -110 12 -88 9 -66H-9C-12 -88 -24 -110 -24 -146Z",f2)+P("M-18 -66L-26 -30M18 -66L26 -30","none",INK,2.4)
    o+=G(330,560,1.35,bal(COR,SAF)+house(0,30,.95))+G(560,360,.7,bal(SKY,WHITE)+R(-24,-30,48,26,"#8A5A3B",r=4)+coin(0,-34,13))
    for x,y,f in((190,770,SKY),(500,790,SAF)): o+=P(f"M{x} {y+40}V{y-60}","none",INK,5)+P(f"M{x} {y-60}h52l-14 16l14 16h-52Z",f)
    o+=person(80,850,1.6,SAF,"#8A5638",kind=1)+person(600,846,1.6,LEAFl,"#E0A878",kind=2)+P("M200 930C300 860 420 940 520 880","none",WHITE,5,'stroke-dasharray="4 14"')+tree(150,925,1.5,"#7ED0A4")+pine(640,935,1.6,"#7ED0A4")+bird(170,430,1.2,PLUM)
    return full(PLUMl,o)
def p8():
    o="".join(P(f"M340 640L{340+900*math.cos(a)} {640-900*math.sin(a)}L{340+900*math.cos(a+.12)} {640-900*math.sin(a+.12)}Z","#FFFFFF33") for a in [i*.262+.05 for i in range(12)])
    o+=C(340,640,120,SAF)+C(340,640,96,"#FFC95A")+hill(660,16,"#F58F81",0)+hill(730,20,LEAF,2)+hill(830,16,"#1F8257",.6)
    o+=bank(110,690,1.7,"#DDE4EA","#B4C2CD")+house(520,712,1.3)+shop(610,722,1.2,PLUM)
    o+=P("M300 980C280 880 420 840 350 780S400 720 470 716","none","#FFE3B8",26)
    for x,y,s,c,k,kd in((330,900,1.55,SKY,"#8A5638",0),(376,836,1.2,COR,"#E0A878",1),(420,764,.85,PLUM,"#C98A5E",2)): o+=person(x,y,s,c,k,kind=kd)
    o+=person(140,900,1.7,SAF,"#C98A5E",kind=1)
    for i in range(5): 
        x=190+i*0; 
    for x,y,s in((210,912,1.2),(80,930,.9),(470,900,1),(540,930,1.4),(620,890,1.1)): o+=G(x,y,s,P("M0 0V-26","none","#BFE8CF",4)+P("M0 -14C-16 -14 -20 -26 -20 -30C-6 -30 0 -24 0 -14Z M0 -22C14 -22 18 -34 18 -38C6 -38 0 -30 0 -22Z","#BFE8CF"))
    o+=bird(200,430,1.4,INK)+bird(260,390,1,INK)+bird(500,420,1.2,INK,-1)
    return full("#FBC4A8",o)
def pref():
    q=svg(560,196,R(0,0,560,196,SKYl,r=14)+C(500,40,22,SAF)+P("M0 150Q140 120 280 146T560 140V182Q560 196 546 196H14Q0 196 0 182Z",LEAF)+P("M0 176Q90 162 190 176T360 176T560 172V182Q560 196 546 196H14Q0 196 0 182Z",SKY)
     +tree(40,150,1.2,"#1F8257")+person(104,156,1,COR,"#8A5638",kind=1)+person(140,158,.62,SAF,"#8A5638")+elephant(222,152,1)+person(300,158,1,PLUM)+shop(368,154,.9)+person(434,154,1,LEAF,"#E0A878",kind=2)+bird(478,92,1)+pine(522,150,1.2)+fish(260,186,.6)+fish(420,185,.6,SAF)
     +coin(120,58,11)+coin(192,40,11)+coin(270,34,11)+coin(348,44,11)+coin(414,62,11)+P("M104 72Q270 -10 432 80","none",INK,1.8,'stroke-dasharray="2 7"'))
    return q
A_={"cover":cover(),"p1":p1(),"p2":p2(),"p3":p3(),"p4":p4(),"p5":p5(),"p6":p6(),"p7":p7(),"p8":p8()}
