from lib import *
F={}
def fig(k,h,cap,w=560):
    def d(f): F[k]=(svg(w,h,f()).replace(f'viewBox="0 0 {w} {h}"',f'viewBox="-3 -3 {w+6} {h+6}"'),cap); return f
    return d
@fig("chain",250,"The same payment, twice. Every party in between adds a charge.")
def _():
    o=R(0,0,560,118,CORl,r=14)+R(0,130,560,118,LEAFl,r=14)
    o+=T(16,18,"Many middlemen",14,700,COR,"start")+T(16,148,"One shared ledger",14,700,LEAF,"start")
    o+=person(48,102,.85,SKY)+person(512,102,.85,LEAF,"#8A5638",kind=1)
    for i,l in enumerate(["Your bank","Card firm","Clearing","Their bank"]):
        x=138+i*95; o+=bank(x,84,.62)+T(x,98,l,12)+coin(x+29,40,7)+T(x+29,24,"+ fee",11,600,COR)
    for i in range(5): o+=A([(72 if i==0 else 112+ (i-1)*95+54,72),(108+i*95 if i<4 else 488,72)],COR,2.2)
    o+=person(48,234,.85,SKY)+person(512,234,.85,LEAF,"#8A5638",kind=1)
    o+=B(180,166,95,52,"Debit",SAFl,SAF,14,700)+B(285,166,95,52,"Credit",SAFl,SAF,14,700)+A([(76,192),(174,192)],LEAF)+A([(386,192),(484,192)],LEAF)+T(280,233,"Two lines, almost no cost",12)
    return o
@fig("rings",392,"The five layers. Requests go inward, one layer at a time. Only the core writes.")
def _():
    cx,cy=196,196; o=""
    for r,f in((190,PLUM),(154,SKY),(118,LEAF),(82,COR),(46,SAF)): o+=C(cx,cy,r,f,WHITE,3)
    for r,l in((172,"Apps"),(136,"Connections"),(100,"Products"),(64,"Customers")): o+=T(cx,cy-r,l,13,700,WHITE)
    o+=T(cx,cy,"Ledger\ncore",14,800)
    o+=P(f"M{cx-9} {cy+46}V{cy+190}H{cx+9}V{cy+46}Z",WHITE,"none")+A([(cx,cy+186),(cx,cy+50)],INK,2.6)
    info=[(PLUM,"5. Apps","Phones, shops, branches,\npartner companies"),(SKY,"4. Connections","Cards, other banks,\nexchange operators"),(LEAF,"3. Products","Savings, loans, invoices,\nspending limits"),(COR,"2. Customers","Links accounts to\ncustomer IDs"),(SAF,"1. Core","Accounts, balances,\nentries")]
    for i,(c,h,t) in enumerate(info):
        y=8+i*77; o+=R(408,y,6,62,c,r=3)+T(424,y+10,h,14,700,INK,"start")+T(424,y+41,t,12,400,INK,"start")
    return o
@fig("bytes",372,"One ledger line, byte by byte. Each square is one byte, 16 to a row and 256 in total.")
def _():
    fs=[(16,"Transaction number",SKY),(16,"Account number",LEAF),(16,"Corresponding account","#79C79E"),(16,"Related transaction","#9AD3EA"),(8,"Position in the chain",PLUM),(8,"Time",'#B08FD0'),(8,"Amount",SAF),(8,"Balance after",'#FFC95A'),(8,"Reserved fee share",'#E08A00'),(4,"Transaction code",COR),(4,"Fee table version",'#F58F81'),(4,"Direction, safety, version",'#B93A2A'),(44,"Reserved, all zeros",'#DCE4EA'),(32,"Hash of the note",'#5F7C94'),(32,"Hash of line before",'#355673'),(32,"Hash of this line",INK)]
    o="";n=0;s=20.5
    for ln,l,c in fs:
        for k in range(ln): o+=R(34+(n%16)*s,16+(n//16)*s,s-2,s-2,c,r=3); n+=1
    for r in range(16): o+=T(26,16+r*s+9,str(r*16),10.5,400,MID,"end")
    assert n==256
    for i,(ln,l,c) in enumerate(fs):
        y=22+i*21.3; o+=R(378,y-6.5,13,13,c,r=3)+T(398,y,l,12,500,INK,"start")+T(558,y,str(ln),12,700,MID,"end")
    o+=T(34,358,"Bytes 0 to 223 are hashed. The result fills the last two rows.",12,500,INK,"start")
    return o
@fig("hash",226,"Every line holds the hash of the line before. Change one, and all later hashes are wrong.")
def _():
    o=""
    for row,(y,bad) in enumerate(((8,0),(122,1))):
        for i in range(4):
            x=4+i*142; br=bad and i>=1
            o+=R(x,y,118,82,CORl if br else SAFl,COR if br else SAF,10)
            am=["+100","−25","+40","−10"][i]
            if bad and i==1: am="−5"
            o+=T(x+59,y+16,f"Line {i+1}",13,700)+T(x+59,y+37,am,15,700,COR if bad and i==1 else INK)
            h=["a91f","6c02","e7d4","13b8"][i]
            if br: h=["","f55e","08aa","c471"][i]
            o+=R(x+10,y+53,98,20,WHITE,r=5)+T(x+59,y+63,"hash "+h,12,600,COR if br else INK)
            if i<3:
                o+=A([(x+119,y+41),(x+140,y+41)],COR if bad and i>=1 else INK)
    o+=cross(146+118,122,10)
    o+=T(280,103,"Someone edits line 2 later",13,700,COR)+T(280,217,"The new hashes do not match the ones the witnesses keep",12)
    return o
@fig("engine",300,"The fast path. One worker decides, groups share the cost, and copies confirm.")
def _():
    o=T(62,14,"Payments arrive",13,700)
    for i in range(5): o+=B(12+(i%2)*8,30+i*32,96,26,f"payment {i+1}",SKYl,SKY,12)
    o+=A([(122,105),(152,105)])+B(156,60,104,90,"One worker\ndecides, in\norder",SAF,INK,13,700)
    o+=A([(262,105),(290,105)])+R(294,46,112,118,SAFl,SAF)+T(350,62,"One group",13,700)
    for i in range(12): o+=R(306+(i%4)*23,76+(i//4)*20,19,16,SAF,r=3)
    o+=T(350,148,"+ previous hash",12)
    o+=A([(408,105),(436,105)])
    for i in range(3): o+=server(462+i*36,132,.8)
    o+=T(498,150,"Saved on enough copies",12)+check(498,66,13)
    o+=R(0,212,560,82,GRY,r=12)+T(16,230,"Right after, at the same time",13,700,INK,"start")
    for i,(l,c) in enumerate((("Balances\nupdated",SAFl),("Account hash\nchains",PLUMl),("Statements\nand search",SKYl),("Fingerprint\nto witnesses",LEAFl))): o+=B(14+i*135,244,126,42,l,c,"none",12)
    return o+A([(350,166),(350,208)],INK,2.2,"5 5")
@fig("merkle",268,"From many accounts to one fingerprint. A small change anywhere changes the top.")
def _():
    o="";xs=[45+i*67 for i in range(8)]
    lv=[[(x,214) for x in xs]]; y=160
    while len(lv[-1])>1:
        a=lv[-1]; lv.append([((a[i][0]+a[i+1][0])/2,y) for i in range(0,len(a),2)]); y-=54
    hot={(0,5),(1,2),(2,1),(3,0)}
    for l in range(3):
        for i,(x,yy) in enumerate(lv[l]):
            px,py=lv[l+1][i//2]; o+=P(f"M{x} {yy-12}L{px} {py+13}","none",COR if (l,i) in hot else "#AAB8C4",3 if (l,i) in hot else 2)
    for l,ns in enumerate(lv):
        for i,(x,yy) in enumerate(ns):
            h=(l,i) in hot
            if l==0: o+=B(x-29,yy-12,58,26,f"acct {i+1}",COR if h else SAFl,COR if h else SAF,12,600,WHITE if h else INK,6)
            elif l<3: o+=C(x,yy,13,COR if h else PLUMl,COR if h else PLUM)+T(x,yy,"#",13,700,WHITE if h else PLUM)
    x,yy=lv[3][0]; o+=B(x-72,yy-20,144,34,"Shard fingerprint",COR,COR,13,700,WHITE)
    o+=T(280,250,"If account 6 changes, the red path changes, and the top shows it",12)
    o+=light(520,66,.6)+T(460,50,"Witnesses\nsign this",12,600,PLUM)
    return o
@fig("link",206,"Two ledgers, one mark. The core shows that something changed, but not for whom.")
def _():
    o=R(0,0,560,86,CORl,r=12)+T(14,16,"Customer ledger",13,700,COR,"start")+R(0,118,560,86,SAFl,r=12)+T(14,190,"Ledger core",13,700,"#A86800","start")
    for i in range(3):
        x=140+i*140; o+=B(x,24,124,46,["Account opened\ncustomer 7F…","Group joined\ncustomer A2…","New guardian\ncustomer 5C…"][i],WHITE,COR,12)+B(x,130,124,44,["Mark 5100","Mark 5110","Mark 5120"][i]+"\nhash only, no name",WHITE,SAF,12)+A([(x+62,72),(x+62,127)],PLUM,2.4,"5 4")
    return o
@fig("owners",190,"Four kinds of owner, one rule: each account belongs to one customer ID.")
def _():
    o=""
    for i,(l,s,f) in enumerate((("Person","acts alone",SKYl),("Organisation","people it chooses",SAFl),("Group","any member, or all",PLUMl),("Protected being","a guardian acts",LEAFl))):
        x=i*142; o+=R(x,0,134,188,f,r=14)+T(x+67,144,l,14,700)+T(x+67,165,s,12)
    o+=person(67,122,1.1,SKY,kind=1)+shop(209,122,1.2)+person(328,122,.95,PLUM,"#E0A878")+person(374,122,.95,COR,"#8A5638",kind=1)
    o+=elephant(478,104,.74)+P("M428 116q9 -7 18 0t18 0t18 0t18 0t18 0t18 0","none",SKY,4)+tree(540,102,.62)
    return o
@fig("fee",250,"Near payments pay 4 more, so far ones never cost more than the maximum. All values are millionths.")
def _():
    o=""; b=206; sc=.35
    o+=P(f"M20 {b}H545","none",INK,2)
    y=b-100*sc
    o+=P(f"M20 {y}H545","none",COR,2,'stroke-dasharray="6 5"')+T(24,y-11,"Public maximum: 100",12,700,COR,"start")
    for x,cost,fee,l in((90,10,14,"Near payment"),(340,500,100,"Far payment")):
        o+=R(x+90-20,b-cost*sc,56,cost*sc,"#B9C6D0",r=2)+R(x+136,b-fee*sc,56,fee*sc,SAF,r=2)
        o+=T(x+98,b-cost*sc-10 ,str(cost),13,700,MID)+T(x+164,b-fee*sc-(10 if fee<100 else 12),str(fee),14,800)
        o+=T(x+130,b+17,l,13,700)
    o+=R(28,14,13,13,"#B9C6D0",r=3)+T(48,20,"Real cost",12,500,INK,"start")+R(120,14,13,13,SAF,r=3)+T(140,20,"Fee",12,500,INK,"start")
    o+=T(280,242,"1,000 near payments and 10 far ones: costs and fees are both 15,000",12)
    return o
@fig("t1",238,"Fees one day later. The core only keeps money aside. Two separate servers calculate the exact fee.")
def _():
    o=R(0,0,268,150,SKYl,r=12)+R(292,0,268,150,PLUMl,r=12)+T(14,17,"Today",14,700,"#1E7CA6","start")+T(306,17,"The next day",14,700,PLUM,"start")
    o+=B(14,36,112,44,"Payment\nfinished",WHITE,SKY,12)+A([(128,58),(146,58)])+B(149,36,106,44,"Highest fee\nkept aside",SAFl,SAF,12)
    o+=T(134,112,"You see the exact fee\nbefore you pay",12)
    o+=P("M280 -2V172","none",INK,2.4,'stroke-dasharray="3 5"')+C(280,75,17,INK)+lock(280,85,.52)+T(280,186,"Midnight UTC:\nday is closed",12,700)
    o+=server(326,102,.85,PLUM)+server(326,150-2,.0)+server(374,102,.85,PLUM)+T(350,126,"Two fee servers\nmust agree",12)+A([(400,75),(424,75)])+B(428,42,118,64,"One fee line\nper account, rest\ngiven back",SAFl,SAF,12)
    o+=T(487,128,"Core checks the limit",12)
    o+=T(280,222,"If the fee servers fail, payments go on and fees come later",12)
    return o
@fig("flow",392,"The payment flow. Your next payment waits only for step 1.")
def _():
    L=[(70,"Payer",SKY),(210,"Payer's shard",SAF),(350,"Receiver's shard",SAF),(490,"Receiver",LEAF)]; o=""
    for x,l,c in L: o+=R(x-58,0,116,30,c,r=8)+T(x,15,l,13,700,WHITE if c!=SAF else INK)+P(f"M{x} 32V386","none","#B9C6D0",2,'stroke-dasharray="3 5"')
    def m(y,a,b,l,c=INK): 
        d=1 if b>a else -1; return A([(a+4*d,y),(b-4*d,y)],c)+R((a+b)/2-len(l)*3.4-4,y-20,len(l)*6.8+8,15,WHITE,r=3)+T((a+b)/2,y-12,l,12)
    o+=m(62,70,210,"signed request")
    o+=B(150,72,120,48,"1. Hold\namount + fee",SAFl,SAF,12,600)
    o+=R(16,76,112,40,SKYl,r=8)+T(72,96,"Next payment\nmay start now",12,700,"#1E7CA6")
    o+=m(146,210,350,"can you receive?")+B(290,156,120,48,"2. Check\naccount is open",SAFl,SAF,12,600)+m(226,350,210,"yes")
    o+=B(150,238,120,56,"3. Decide\nno way back",COR,COR,12,700,WHITE)+m(318,210,70,"paid",LEAF)+m(318,210,350,"final")
    o+=B(150,332,120,46,"4. Debit",SAFl,SAF,12,600)+B(290,332,120,46,"4. Credit",SAFl,SAF,12,600)+m(368,410,490,"money",LEAF)
    return o
@fig("states",178,"The life of a payment. After “final” there is no way back.")
def _():
    o=B(0,30,104,44,"Asked",SKYl,SKY,13,700)+B(152,30,104,44,"Held",SAFl,SAF,13,700)+B(304,30,104,44,"Final",COR,COR,13,700,WHITE)+B(456,30,104,44,"Finished",LEAFl,LEAF,13,700)
    for x in(106,258,410): o+=A([(x,52),(x+42,52)])
    o+=B(0,126,104,40,"Refused",GRY,MID,13,600)+B(152,126,104,40,"Money free",GRY,MID,13,600)
    o+=A([(52,76),(52,122)],MID)+A([(204,76),(204,122)],MID)
    o+=T(62,99,"not enough\nmoney",12,400,INK,"start")+T(214,99,"account closed, too late,\nor frozen",12,400,INK,"start")
    o+=P("M480 28Q508 -8 536 28","none",LEAF,2.4)+P("M536 28l-10 -3l8 -8Z",LEAF)+T(508,92,"tries until done",12)
    return o
@fig("cost",196,"The cost of running the ledger for one year, at 10,000 payments per second.")
def _():
    o="";x=0;W=560/10.575
    for v,c in((10,PLUM),(.2,SKY),(.235,LEAF),(.14,SAF)): o+=R(x,34,v*W,56,c,r=0);x+=v*W
    o+=T(266,62,"Staff: €10,000,000 (95%)",16,700,WHITE)+T(546,18,"Machines: €575,000",13,700,INK,"end")
    for i in range(10): o+=person(26+i*52,158,.66,[SKY,COR,SAF,LEAF][i%4],["#C98A5E","#8A5638","#E0A878"][i%3],kind=i%3)
    o+=server(546,158,.66)
    o+=T(280,180,"The ledger is almost free. The people who look after it are not.",13)
    return o
@fig("shards",268,"Growing by splitting. The zone map says where each account lives. Very large receivers are spread out.")
def _():
    o=B(6,96,96,54,"Zone map",SKYl,SKY,14,700)+T(54,166,"where does each\naccount live?",12)
    o+=R(156,6,170,112,SAFl,SAF)+T(241,24,"Shard A is full",13,700)+R(156,146,170,112,SAFl,SAF)+T(241,164,"Shard B",13,700)
    for j,y in enumerate((40,180)):
        for i in range(12 if j==0 else 5): o+=C(178+(i%6)*25,y+16+(i//6)*26,8.5,[SKY,COR,LEAF,PLUM][i%4])
    o+=A([(104,112),(152,66)])+A([(104,136),(152,196)])
    o+=B(376,14,84,40,"Shard A1",SAFl,SAF,13,700)+B(476,14,84,40,"Shard A2",SAFl,SAF,13,700)+A([(328,52),(372,36)],COR)+T(468,74,"split in two",12,700,COR)
    o+=shop(468,166,.95,LEAF)+T(468,110,"One public number",12,700)
    for i in range(3): o+=B(376+i*63,204,58,30,f"part {i+1}",LEAFl,LEAF,12,600)+A([(468,170),(405+i*63,201)],LEAF,2)
    o+=T(468,250,"Smaller accounts on three shards",12)
    return o
@fig("copies",282,"Seven live copies. Three copies in the country make a payment final. Global also waits for one abroad.")
def _():
    o=P("M20 60Q60 6 170 14Q300 0 344 60Q384 130 338 206Q260 262 140 240Q20 236 10 150Q0 100 20 60Z",LEAFl,LEAF,2.4)+P("M434 40Q500 6 548 60Q566 130 540 190Q490 236 440 196Q410 120 434 40Z",SKYl,SKY,2.4)
    o+=T(180,34,"Inside the country",14,700,"#1C7A4E")+T(490,40,"Abroad",14,700,"#1E7CA6")
    for x,y,n,l in((62,190,2,"Site 1"),(200,108,1,"Site 2"),(262,200,2,"Site 3")):
        for i in range(n): o+=server(x+i*42,y,.86,COR if l=="Site 2" else INK)
        o+=T(x+(n-1)*21,y+13,l,12,600)
    o+=T(152,82,"Leader",12,700,COR)
    for x,y in((62,138),(104,138)): o+=A([(186,112 if x>70 else 106),(x+6,y-4)],COR,2)
    for x,y in((262,148),(304,148)): o+=A([(220,100),(x-4,y-2)],COR,2)
    for y in(112,172): o+=server(490,y,.86)+lock(520,y,.55)
    o+=A([(222,76),(466,86)],SKY,2.2,"6 5")+A([(222,84),(466,144)],SKY,2.2,"6 5")
    o+=T(490,190,"encrypted",12,600)
    o+=check(24,266,9)+T(40,266,"Standard: 3 copies at home",12,600,INK,"start")+check(268,266,9)+T(284,266,"Global: 3 at home + 1 abroad",12,600,INK,"start")
    return o
@fig("open",286,"Two kinds of server. Approved servers decide. Anyone's server can do paid work on encrypted data.")
def _():
    o=C(280,128,78,SAFl,SAF)+T(280,72,"Core servers",13,700)
    for i in range(3): o+=server(242+i*38,146,.85)
    o+=T(280,170,"decide payments",12)
    import math
    for i,(x,y,l) in enumerate(((66,92,"Home"),(66,214,"School"),(186,250,"Library"),(374,250,"Farm"),(494,214,"Shop"),(494,92,"Office"))):
        o+=house(x-14,y,.8,["#FFE3B8","#DDEBFA","#E8DDF3"][i%3],[COR,SKY,PLUM,LEAF,SAF,COR][i])+server(x+30,y,.62,LEAF)+T(x+4,y+13,l,12)
        dx,dy=280-x,128-(y-20);d=math.hypot(dx,dy); o+=A([(x+dx*.27,y-20+dy*.27),(280-dx/d*84,128-dy/d*84)],LEAF,2.2,"5 5")
    o+=R(188,2,184,34,LEAF,r=9)+T(280,19,"Earns a part of the fee, daily",12,700,WHITE)
    return o
@fig("audit",222,"Two auditors, one program. The same data must give the same answer.")
def _():
    o=R(0,60,118,92,SAFl,SAF)+T(59,78,"Closed day",13,700)
    for i in range(8): o+=R(14+(i%4)*24,94+(i//4)*24,19,19,SAF,r=3)
    for y,c in((44,PLUM),(168,SKY)):
        o+=person(196,y+36,.78,c,kind=int(y>99))+B(226,y-22,118,44,"Open program\n7 checks",WHITE,c,12,600)+A([(346,y),(388,y)],c)+B(392,y-18,62,36,"Yes",LEAFl,LEAF,14,700)
    o+=A([(120,92),(168,58)])+A([(120,122),(168,154)])
    o+=A([(456,46),(494,84)],LEAF)+A([(456,166),(494,128)],LEAF)+check(512,106,22)+T(526,152,"Signed,\npublished",12,700)
    o+=T(423,106,"must match",12,700,COR)
    return o
@fig("recover",176,"A new key takes time on purpose, so a thief can be stopped.")
def _():
    o=P("M50 62H510","none","#B9C6D0",5)
    for i,(h,t,c) in enumerate((("Ask","in person, or\n3 of 5 people",SKY),("Block","old key can't\npay any more",COR),("Warn","every contact\naddress",SAF),("Wait","for example\n48 hours",PLUM),("New key","written in\nthe ledger",LEAF))):
        x=56+i*112; o+=C(x,62,30,c)+T(x,112,h,14,700)+T(x,142,t,12)
    o+=person(56,84,.5,WHITE)+lock(168,79,.95,WHITE)+P("M280 44l17 30h-34Z",WHITE)+T(280,66,"!",16,800)+clock(392,62,17)+key(493,62,.85,WHITE)
    o+=T(280,14,"Money can still come in, and your living allowance stays free",12)
    return o
@fig("freeze",290,"Two ways to freeze an account. Both leave a trace and end by themselves.")
def _():
    o=R(0,0,270,206,PLUMl,r=14)+R(290,0,270,206,CORl,r=14)
    o+=T(135,20,"Court freeze",15,700,PLUM)+T(425,20,"Emergency freeze",15,700,COR)
    o+=scale_(80,92,1)+bank(190,92,.75)+T(80,110,"Court",12,600)+T(190,110,"Operator",12,600)+key(66,132,.85,SAF)+key(176,132,.85,SAF)
    o+=T(135,162,"Both must sign",13,700)+T(135,184,"At most 30 days, then sign again",12)
    o+=bank(425,92,.75)+T(425,110,"Operator alone",12,600)+key(411,132,.85,SAF)+T(425,162,"Theft or fraud only",13,700)+T(425,184,"At most 72 hours, once in 90 days",12)
    o+=R(0,222,560,66,LEAFl,r=14)
    for i,l in enumerate(("Living allowance\nstays free","Money can\nstill come in","Always written\nin the ledger","You can\nobject")): o+=check(20+i*140,255,9)+T(35+i*140,255,l,12,600,INK,"start")
    return o
@fig("move",228,"Moving an account. The number and the chain stay the same; only the place changes.")
def _():
    o=R(0,20,190,150,SKYl,r=14)+R(370,20,190,150,LEAFl,r=14)+T(95,38,"Old zone",14,700,"#1E7CA6")+T(465,38,"New zone",14,700,"#1C7A4E")
    o+=B(14,56,162,30,"Move started",WHITE,SKY,12,600)+N(14,56,1,SKY)+B(14,98,162,30,"Running payments end",WHITE,SKY,12,600)+N(14,98,2,SKY)
    o+=house(280,74,.8)+A([(196,90),(364,90)],INK,2.6)+T(280,108,"balance and\nlast hash",12)+N(208,74,3)
    o+=B(384,98,162,30,"Move finished",WHITE,LEAF,12,600)+N(384,98,5,LEAF)
    o+=B(204,142,152,34,"Zone map changes",COR,COR,13,700,WHITE)+N(204,142,4,INK)
    for i in range(6): o+=R(30+i*88,196,60,24,SAFl,SAF,6)+T(60+i*88,208,"line",12)+(A([(91+i*88,208),(116+i*88,208)],INK,2) if i<5 else "")
    return o
@fig("exchange",352,"Two currencies, one secret. The numbers show the order.")
def _():
    o=R(0,38,180,274,SKYl,r=14)+R(380,38,180,274,LEAFl,r=14)+T(90,16,"Euro system",14,700,"#1E7CA6")+T(470,16,"Rupee system",14,700,"#1C7A4E")
    o+=person(90,132,.95,SKY,"#E0A878",kind=1)+T(90,146,"Anna",13,700)+person(470,132,.95,LEAF,"#8A5638")+T(470,146,"Ravi",13,700)
    o+=person(280,214,1.05,PLUM)+T(280,230,"Exchange operator",13,700)
    o+=B(20,206,140,42,"Euros on hold\n60 seconds",SAFl,SAF,12,600)+lock(160,212,.62)+B(400,206,140,42,"Rupees on hold\n30 seconds",SAFl,SAF,12,600)+lock(400,212,.62)
    o+=A([(256,150),(130,92)],PLUM)+N(190,108,1,PLUM)+T(212,84,"price",12,700,PLUM)
    o+=A([(436,76),(124,60)],LEAF,2.2,"6 5")+N(310,52,2,LEAF)+T(316,30+1,"lock (hash of the secret)",12,700,"#1C7A4E")
    o+=A([(90,156),(90,202)],SKY)+N(66,178,3,SKY)+A([(310,196),(396,220)],PLUM)+N(346,190,4,PLUM)
    o+=A([(470,202),(470,156)],LEAF)+N(496,178,5,LEAF)+A([(164,226),(250,200)],SKY)+N(212,232,6,SKY)
    o+=T(90,280,"6. Same secret\nopens the euros",12,600)+T(470,280,"5. Secret opens\nthe rupees",12,600)+T(280,332,"If nobody uses the secret in time, both holds end and nobody loses",12)
    return o
@fig("money",236,"Where money comes from. A loan only moves it.")
def _():
    o=R(0,0,560,108,SAFl,r=14)+R(0,122,560,112,SKYl,r=14)+T(14,18,"New money",14,700,"#A86800","start")+T(14,140,"A loan",14,700,"#1E7CA6","start")
    o+=scale_(64,88,1)+T(140,64,"Independent\ngroup, two keys",12,600)+A([(196,64),(222,64)])+B(226,40,124,48,"Money\naccount",SAF,INK,13,700)
    for i in range(5): o+=person(400+i*36,94,.62,[SKY,COR,LEAF,PLUM,SAF][i],["#C98A5E","#8A5638","#E0A878"][i%3],kind=i%3)
    o+=A([(352,64),(380,64)])+T(472,28,"everyone, equally",12,700)
    o+=person(110,222,.8,PLUM)+T(166,192,"Lender",13,700,INK,"start")+A([(228,192),(336,192)],SKY)+coin(270,174,10)+coin(294,174,10)+person(384,222,.8,COR,kind=1)+T(418,192,"Borrower",13,700,INK,"start")+T(282,216,"existing money only",12)
    return o
@fig("invoice",276,"From invoice to tax. Everyone can calculate it again with the public tables.")
def _():
    o=shop(50,74,.95)+T(50,90,"Seller",12,600)+doc(152,72,1.1)+T(152,90,"Invoice",12,600)+person(262,78,.8,SKY)+T(262,92,"Buyer",12,600)
    o+=A([(88,50),(126,50)])+A([(176,50),(236,50)])+A([(290,50),(338,50)])+B(342,26,100,48,"Payment\n+ hash",SAFl,SAF,12,600)+A([(444,50),(472,50)])+check(496,50,17)+T(496,84,"marked paid",12,600)
    o+=R(0,112,560,162,GRY,r=14)+T(14,130,"At the end of the quarter",13,700,INK,"start")
    o+=B(14,150,128,52,"Sales, purchases,\nsalaries",WHITE,SKY,12,600)+B(14,212,128,48,"Stock, wear,\nunpaid debts",WHITE,MID,12,600)
    o+=A([(144,176),(172,192)])+A([(144,236),(172,216)])+B(176,176,104,58,"Profit\nbefore tax",LEAF,LEAF,14,700,WHITE)+A([(282,205),(306,205)])
    o+=server(330,220,.7,PLUM)+server(364,220,.7,PLUM)+T(347,238,"two servers\nmust agree",12)+A([(386,205),(410,205)])+B(414,176,132,58,"Tax taken, above the\nliving allowance",SAFl,SAF,12,600)
    o+=T(480,252,"Tax office: totals only",12)
    return o
@fig("profit",236,"The example quarter: from sales to profit before tax.")
def _():
    o="";b=196;sc=1.62;x=8
    data=[("Sales",0,100,SKY,"100,000"),("Purchases",60,40,COR,"−40,000"),("Salaries",35,25,COR,"−25,000"),("Wear",30,5,COR,"−5,000"),("Stock",30,3,LEAF,"+3,000"),("Profit",0,33,SAF,"33,000")]
    lv=[100,60,35,30,33]
    for i,(l,lo,h,c,t) in enumerate(data):
        X=x+i*93; o+=R(X,b-(lo+h)*sc,72,h*sc,c,r=2)+T(X+36,b-(lo+h)*sc-11,t,13,700)+T(X+36,b+17,l,13,600)
        if i<5: o+=P(f"M{X+72} {b-lv[i]*sc}h21","none",MID,1.6,'stroke-dasharray="3 3"')
    return o+P(f"M0 {b}H560","none",INK,2)
@fig("start",196,"Four steps, and you can go back at each one.")
def _():
    o=""
    for i,(h,t,c) in enumerate((("Shadow","copies payments,\nmoves no money",MID),("Volunteers","small group,\nlow limits",SKY),("Open to all","anyone can open\nan account",LEAF),("Moving over","one signed\nfirst line",SAF))):
        x=i*142; hh=44+i*22; o+=R(x,150-hh,134,hh,c,r=8)+T(x+67,150-hh+20,h,14,700,WHITE if c!=SAF else INK)+T(x+67,174,t,12)
    o+=person(60,104,.6,"#C5D0D9",kind=0)+person(190,82,.6,SKY)+person(222,82,.6,COR,kind=1)
    for j in range(4): o+=person(300+j*27,60,.52,[SKY,COR,PLUM,SAF][j],["#C98A5E","#8A5638"][j%2],kind=j%3)
    return o+house(470,38,.6)+shop(522,38,.56)
@fig("rules",174,"The harder a rule is to change, the deeper it sits.")
def _():
    o=""
    for i,(h,t,c) in enumerate((("Emergency","at once, checked within days",COR),("Normal","independent check",SKY),("Slow","90 days' notice and two keys",PLUM),("Permanent","never changes: ten rules",INK))):
        w=335+i*75; o+=R(280-w/2,i*44,w,39,c,r=8)+T(280-w/2+16,i*44+19.5,h,15,700,WHITE,"start")+T(280+w/2-16,i*44+19.5,t,13,500,WHITE,"end")
    return o
@fig("map",884,"The whole system on one page.",w=560)
def _():
    o=R(0,0,560,92,PLUMl,r=14)+T(14,17,"5. Apps",14,700,PLUM,"start")
    for i,(d,l) in enumerate(((phone(0,0,.9),"Phone"),(shop(0,0,.72),"Shop"),(person(0,0,.52,COR,kind=1),"Branch"),(bank(0,0,.6),"Partner"))): o+=G(120+i*118,66,1,d)+T(120+i*118,79,l,12)
    o+=R(0,112,560,74,SKYl,r=14)+T(14,129,"4. Connections",14,700,"#1E7CA6","start")
    for i,l in enumerate(("Cards","Other banks","Exchange operators")): o+=B(124+i*144,132,134,38,l,WHITE,SKY,12,600)
    o+=R(0,206,560,74,LEAFl,r=14)+T(14,223,"3. Products",14,700,"#1C7A4E","start")
    for i,l in enumerate(("Savings, loans","Invoices, taxes","Spending limits")): o+=B(124+i*144,226,134,38,l,WHITE,LEAF,12,600)
    o+=R(0,300,560,74,CORl,r=14)+T(14,317,"2. Customers",14,700,COR,"start")
    for i,l in enumerate(("Customer ledger","Groups, guardians","Lost keys")): o+=B(124+i*144,320,134,38,l,WHITE,COR,12,600)
    for y in(94,188,282,376): o+=A([(62,y),(62,y+17)],INK,2.6)
    o+=T(76,394-9,"signed requests only, one layer at a time",12,600,INK,"start")
    o+=R(0,396,560,214,SAFl,SAF,14,2.6)+T(14,414,"1. Core",15,800,INK,"start")
    o+=B(20,434,130,48,"Queue per payer",WHITE,SAF,12,600)+A([(152,458),(174,458)])+B(178,434,120,48,"One worker\nper shard",SAF,INK,12,700)+A([(300,458),(322,458)])+B(326,434,214,48,"Ledger files, hash chains",WHITE,SAF,12,600)
    for i in range(7): o+=server(60+i*73,556,.82,INK if i<5 else SKY)
    o+=T(206,574,"five copies at home, at least three sites",12)+T(462,574,"two abroad, encrypted",12)+T(280,596,"Zone map: where each account lives",12,600)+A([(432,484),(432,506)],INK,2.2,"4 4")
    bx=[("Fee and tax servers","work on yesterday,\ntake fees once a day",PLUM),("Witnesses","seven, five must\nsign fingerprints",COR),("Auditors","check every line,\nevery day",LEAF),("Open servers","keep old, encrypted\nhistory and earn",SKY)]
    for i,(h,t,c) in enumerate(bx):
        x=i*142; o+=R(x,650,134,148,WHITE,c,12,2.4)+T(x+67,746,h,13,700)+T(x+67,775,t,12)+A([(x+67,614),(x+67,646)],c,2.4,"5 4")
    o+=server(50,730,.82,PLUM)+server(86,730,.82,PLUM)+light(209,732,.78)+person(351,731,.8,LEAF)+check(376,680,10)+house(476,730,.72)+server(516,730,.6,LEAF)
    o+=R(0,812,560,70,"#DDF3F1",TEAL,14,2.4)+robot(44,874,.72)+T(84,834,"AI layer",14,800,INK,"start")+T(84,858,"reads copies, never writes",12,600,INK,"start")
    for i,l in enumerate(("Audit help","Four logs","Code bugs")): o+=B(262+i*98,829,90,36,l,WHITE,TEAL,12,600)
    return o
def panels(items,h=170,bg=(CORl,SKYl,SAFl,PLUMl,LEAFl)):
    n=len(items);w=(560-(n-1)*8)/n;o=""
    for i,(ic,t,s) in enumerate(items): o+=R(i*(w+8),0,w,h,bg[i%5],r=12)+G(i*(w+8)+w/2,86,1,ic)+T(i*(w+8)+w/2,107,t,13,700)+T(i*(w+8)+w/2,137,s,12)
    return o
@fig("zero",214,"The target at large scale: a fee below one hundredth of a cent, which is 100 millionths of a currency unit.")
def _():
    o=C(110,106,98,SAF,"#C97F0A",6)+T(110,92,"1 cent",30,800)+T(110,124,"10,000 millionths",13,600)
    o+=A([(222,106),(262,106)])+T(242,86,"÷ 100",13,700)
    for i in range(100): o+=R(278+(i%10)*18,18+(i//10)*18,15.5,15.5,COR if i==44 else SAFl,COR if i==44 else SAF,3,1.2)
    o+=A([(480,96),(366,96)],COR,2.2)+T(520,84,"The fee\nstays below\nthis one\nsquare",13,700,COR)
    return o
@fig("doors",196,"An app can break or be replaced. The balances behind it stay correct.")
def _():
    o=R(0,0,560,196,GRY,r=14)
    o+=phone(70,92,1.35,"#8FA1B0","#F3D3CE")+P("M58 40l14 16l-8 10l14 18","none",COR,3)+cross(94,34,12)+T(70,112,"Old app breaks",13,700,COR)
    o+=phone(70,176,.95)+check(92,140,10)+T(150,154,"New app\nconnects",13,700,LEAF)
    o+=A([(110,62),(206,62)],COR,2.4,"6 5")+cross(158,62,10)+A([(192,154),(224,154)],LEAF)
    o+=B(230,24,96,150,"Request\nis checked:\nsigned,\nallowed,\nenough\nmoney",WHITE,SKY,13,600)+A([(328,99),(372,99)],LEAF)
    o+=C(462,98,84,SAFl,SAF,4)+lock(462,78,1.1)+T(462,102,"Ledger core",14,800)+T(462,130,"Balance: 250\nbefore and after",12)
    return o
@fig("credit",196,"One loan, three normal payments. The contract is in the products layer.")
def _():
    o=R(0,0,560,196,SKYl,r=14)+person(66,150,1.3,PLUM)+T(66,170,"Lender",13,700)+person(494,150,1.3,COR,"#8A5638",kind=1)+T(494,170,"Borrower",13,700)
    for y,l,c,d,n in((44,"Loan paid out",PLUM,1,3),(100,"Repayment",LEAF,-1,2),(152,"Interest, calculated when needed",SAF,-1,1)):
        a,b=(112,448) if d>0 else(448,112); o+=A([(a,y),(b,y)],c if c!=SAF else "#C97F0A",3)+T(280,y-22,l,13,700)
        for i in range(n): o+=coin(280+(i-(n-1)/2)*26,y,10)
    return o
@fig("tests",348,"Six ways to find mistakes before real money depends on the system.")
def _():
    pf=B(-30,-62,60,54,"∑",WHITE,PLUM,30,700,PLUM,8)+check(28,-60,11)
    di=G(0,-34,1,R(-22,-22,44,44,WHITE,INK,8,2.4)+"".join(C(x,y,4,COR) for x,y in((-11,-11),(11,11),(0,0),(11,-11),(-11,11))),14)
    pl=server(-12,0,1,"#8FA1B0",("#5E7182","#5E7182"))+P("M12 -14q18 0 18 -18","none",INK,3)+R(24,-46,12,14,COR,INK,2,2)+P("M27 -46v-7M33 -46v-7","none",INK,2.4)
    rp=R(-34,-52,28,42,SAFl,SAF,5)+R(6,-52,28,42,SAFl,SAF,5)+T(0,-31,"=",20,800)+T(-20,-31,"250",11,700)+T(20,-31,"250",11,700)
    tr=P("M-16 -62H16V-44Q16 -26 0 -26Q-16 -26 -16 -44Z",SAF,"#C97F0A",2)+P("M-16 -56q-14 0 -10 12q4 8 13 8M16 -56q14 0 10 12q-4 8 -13 8","none","#C97F0A",3)+R(-3,-27,6,14,"#C97F0A",r=0)+R(-14,-13,28,9,INK,r=2)
    a=[(pf,"Proof","checked by\nmathematics"),(di,"Random tests","millions of\nattempts"),(pl,"Breaking things","pull the plug\non purpose")]
    b=[(rp,"Play it again","same result\nevery time"),(robot(0,4,1),"AI bug hunt","must show a\nfailing test"),(tr,"Reward","for anyone who\nfinds a mistake")]
    return panels(a,bg=(PLUMl,CORl,GRY))+G(0,178,1,panels(b,bg=(SAFl,"#DDF3F1",LEAFl)))

def chip(x,y,s=1): return G(x,y,s,R(-16,-32,32,32,INK,r=4)+R(-9,-25,18,18,SAF,r=2)+"".join(P(f"M-21 {-26+k*10}h5M16 {-26+k*10}h5","none",INK,3) for k in range(3)))
def gear(x,y,s=1): return G(x,y-16,s,"".join(G(0,0,1,R(-4,-19,8,10,INK,r=1),k*45) for k in range(8))+C(0,0,13,INK)+C(0,0,5.5,WHITE))
def disk(x,y,s=1): return G(x,y,s,"".join(P(f"M-17 {-30+k*11}v8q17 9 34 0v-8Z",LEAF)+f'<ellipse cx="0" cy="{-30+k*11}" rx="17" ry="5" fill="#7BCBA0"/>' for k in (2,1,0)))
@fig("logs",262,"Four logs on every server. One payment can be followed through all of them.")
def _():
    o=""
    rows=[("4","Application and interface","Requests, answers, refusals, speed",PLUM,PLUMl,phone(0,0,.8)),("3","Database","Payments saved, copies, hash checks",LEAF,LEAFl,disk(0,0,.95)),("2","Operating system (OS)","Programs, logins, clock, updates",SKY,SKYl,gear(0,0,.85)),("1","Kernel","Disk, memory, network card",COR,CORl,chip(0,0,.95))]
    for i,(n,h,t,c,l,ic) in enumerate(rows):
        y=i*66; o+=R(0,y,560,58,l,c,12,2.2)+N(26,y+29,n,c)+G(66,y+47,1,ic)+T(98,y+20,h,14,700,INK,"start")+T(98,y+40,t,12,500,INK,"start")
        for k in range(5): o+=R(392+k*32,y+20,22,18,SAF if k==2 else WHITE,c,4,1.8)+(P(f"M{415+k*32} {y+29}h8","none",c,2) if k<4 else "")
    for i in range(3): o+=A([(467,i*66+40),(467,i*66+84)],"#C97F0A",2.6)
    return o
@fig("ailayer",324,"The AI layer. It reads copies and writes reports. It has no way into the ledger core.")
def _():
    o=""
    for i,(l,c,f) in enumerate((("Copy of the ledger,\nwithout names",SAF,SAFl),("The four logs",SKY,SKYl),("The code",PLUM,PLUMl))):
        y=6+i*74; o+=B(0,y,148,56,l,f,c,13,600)+A([(150,y+28),(194,y+28)],MID,2.4)
    o+=T(172,10+0,"",12)
    o+=R(198,6,164,204,"#DDF3F1",TEAL,14,2.6)+T(280,24,"AI layer",16,800)+robot(280,138,1.1)+T(280,174,"no key\nno internet\ncan't write",12,600)
    o+=A([(364,34),(396,34)],TEAL)
    for i,(l,c,f) in enumerate((("Report with proof",TEAL,WHITE),("A normal program\nchecks the proof",LEAF,LEAFl),("A person decides",COR,CORl))):
        y=6+i*74; o+=B(400,y,160,56,l,f,c,13,700)
        if i<2: o+=A([(480,y+58),(480,y+72)],INK,2.2)
    o+=R(0,262,560,60,SAFl,SAF,14,2.6)+lock(40,310,.95)+T(66,292,"Ledger core",16,800,INK,"start")+T(540,292,"Only the core writes",13,600,INK,"end")
    o+=A([(280,212),(280,258)],COR,2.6,"5 5")+cross(280,235,12)+T(302,236,"no way in",12,700,COR,"start")
    return o
@fig("aitrace",300,"Four small problems, one cause. The times and the server are an example.")
def _():
    o="";r=[("Kernel","10:00:01","Disk is slow",COR,CORl),("OS","10:00:03","Database program restarted",SKY,SKYl),("Database","10:00:05","Copy 4 is behind",LEAF,LEAFl),("Application","10:00:08","Payments are slower",PLUM,PLUMl)]
    for i,(l,t,m,c,f) in enumerate(r):
        y=i*50; x=112+i*38; o+=T(0,y+20,l,13,700,c if c!=SKY else "#1E7CA6","start")+P(f"M96 {y+20}H560","none","#D5DEE5",2)+R(x,y+2,262,36,f,c,9,2)+T(x+12,y+20,t,12,700,INK,"start")+T(x+76,y+20,m,13,600,INK,"start")
        if i<3: o+=A([(x+20,y+39),(x+48,y+51)],INK,2.2)
    o+=R(0,216,560,82,"#DDF3F1",TEAL,14,2.4)+robot(50,288,.92)+T(98,240,"AI report: one cause, the disk of server 4",15,800,INK,"start")+T(98,272,"Proof: four log lines. Suggestion: change the disk.\nA person decides.",12,500,INK,"start")
    return o
@fig("aicode",236,"From new code to running code. AI looks for bugs, tests prove them, and people decide.")
def _():
    o=G(44,96,1.3,doc(0,0,c1=PLUM))+T(44,112,"New code",13,700)+A([(72,66),(100,46)])+A([(72,78),(100,118)])
    o+=R(104,4,110,74,"#DDF3F1",TEAL,12)+robot(128,70,.7)+T(187,41,"AI\nmaker A",12,700)+R(104,88,110,74,PLUMl,PLUM,12)+robot(128,154,.7,PLUM)+T(187,125,"AI\nmaker B",12,700)
    o+=A([(216,46),(246,70)])+A([(216,118),(246,92)])+B(250,50,98,62,"Does a test\nfail?",SAFl,SAF,13,700)
    o+=A([(350,81),(382,81)],LEAF)+T(366,68,"no",12,700,LEAF)
    o+=person(410,112,.78,SKY)+person(442,112,.78,COR,"#8A5638",kind=1)+T(426,128,"Two people\napprove",12,700)+A([(464,81),(494,81)],LEAF)+server(526,112,.95,LEAF)+T(526,128,"It runs",12,700)
    o+=A([(299,114),(299,192)],COR)+T(309,150,"yes",12,700,COR,"start")+B(214,196,170,36,"Bug: repair and try again",CORl,COR,12,700)+A([(212,214),(44,214),(44,130)],COR,2.4,"6 5")
    return o

@fig("corestore",330,"The four parts of the core database. Only the ledger and its proof are the truth.")
def _():
    o=R(0,0,560,152,SAFl,SAF,14,2.6)+T(16,18,"The truth, kept forever",14,800,INK,"start")
    o+=R(0,178,560,152,GRY,r=14)+T(282,196,"Helpers, can be built again",14,800)
    for i in range(4):
        x=24+i*68; last=i==3
        o+=R(x,40,58,66,WHITE,SAF if not last else COR,6,2.4)+"".join(P(f"M{x+9} {54+k*9}h40","none","#FFC95A" if not last or k<3 else "#FFFFFF",4) for k in range(5))
        if not last: o+=lock(x+44,106,.55)
    o+=T(160,124,"Ledger files, sealed at 1 GB",13,700)+T(160,141,"new lines go into the last one",12)
    o+=doc(400,104,1.35)+key(436,66,.9,COR,90)+T(424,124,"Proof",13,700)+T(424,141,"the signature of every order",12)
    o+=A([(140,154),(140,212)],INK,2.4,"5 4")+A([(424,154),(424,212)],INK,2.4,"5 4")
    o+=server(110,276,.95)+T(172,232,"in memory",12,500,INK,"start")+A([(140,250),(184,250)],LEAF)+R(192,240,34,30,WHITE,LEAF,5,2.2)+T(209,255,"copy",11,600)
    o+=T(160,296,"Accounts",13,700)+T(160,313,"snapshot every five minutes",12)
    for i,l in enumerate(("0193…","0194…","0195…")): o+=B(346+i*54,226,48,42,l,WHITE,SKY,11,600)
    o+=T(424,296,"Number index",13,700)+T(424,313,"finds every old number",12)
    return o
@fig("savefirst",300,"Save first, then send. The same number is sent again, and the payment happens once.")
def _():
    o=R(0,0,236,300,SKYl,r=14)+T(118,20,"App",15,800)+R(340,0,220,300,SAFl,SAF,14,2.4)+T(450,20,"Core",15,800)
    o+=phone(40,92,1.1)+B(84,40,138,50,"1. Save the order\nnumber 0195…",WHITE,SKY,12,600)
    o+=A([(226,118),(286,118)],INK,2.4,"6 5",False)+cross(296,118,11)+T(288,94,"2. Send",13,700)+T(118,118,"No answer comes",12)
    o+=B(84,144,138,50,"3. Send it again\nsame number",WHITE,SKY,12,600)+A([(226,169),(346,169)],LEAF,2.8)
    o+=B(354,144,192,50,"Is the number new?\nPay it. If not: no new payment",WHITE,SAF,12,600)
    o+=A([(450,196),(450,222)],LEAF)+B(354,226,192,50,"4. Give the receipt",WHITE,LEAF,13,700)+A([(350,251),(228,251)],LEAF,2.8)
    o+=B(84,226,138,50,"Paid, once",LEAFl,LEAF,14,700)+check(84,226,11)
    return o
