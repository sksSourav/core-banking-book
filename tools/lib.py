import math
INK="#16324A";SAF="#F6A821";COR="#EE5D4A";LEAF="#2FA36B";SKY="#3AA7D8";PLUM="#7B4FA6";WHITE="#FFFFFF"
SAFl="#FEEFCF";CORl="#FCDDD7";LEAFl="#D5F0E1";SKYl="#D6EEF8";PLUMl="#E8DDF3";GRY="#E8EDF1";MID="#6A7F90"
def esc(s): return s.replace("&","&amp;").replace("<","&lt;")
def T(x,y,s,size=13,w=500,fill=INK,a="middle",lh=1.22):
    L=s.split("\n"); y0=y-(len(L)-1)*size*lh/2
    return "".join(f'<text x="{x:.1f}" y="{y0+i*size*lh+size*.35:.1f}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{esc(l)}</text>' for i,l in enumerate(L))
def R(x,y,w,h,f=WHITE,s="none",r=10,sw=2,ex=""): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" {ex}/>'
def C(x,y,r,f=WHITE,s="none",sw=2,ex=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" stroke="{s}" stroke-width="{sw}" {ex}/>'
def P(d,f="none",s="none",sw=2,ex=""): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {ex}/>'
def G(x,y,s,c,rot=0): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s})">{c}</g>'
def B(x,y,w,h,label,f=WHITE,s=INK,size=13,tw=500,tc=INK,r=10): return R(x,y,w,h,f,s,r)+T(x+w/2,y+h/2,label,size,tw,tc)
def A(pts,c=INK,sw=2.4,dash="",head=True):
    d="M"+" L".join(f"{x:.1f} {y:.1f}" for x,y in pts)
    (x1,y1),(x2,y2)=pts[-2],pts[-1]; an=math.atan2(y2-y1,x2-x1); h=8
    o=P(d,"none",c,sw,f'stroke-dasharray="{dash}"' if dash else "")
    if head:
        q=[(x2,y2)]+[(x2-h*1.25*math.cos(an+k),y2-h*1.25*math.sin(an+k)) for k in(.45,-.45)]
        o+=P("M"+" L".join(f"{x:.1f} {y:.1f}" for x,y in q)+"Z",c,c,1.5)
    return o
def N(x,y,n,f=INK): return C(x,y,11,f)+T(x,y,str(n),13,700,WHITE)
def svg(w,h,c,cls="fig"): return f'<svg class="{cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{c}</svg>'
# --- characters; origin = bottom centre unless noted
def coin(x,y,r=12): return C(x,y,r,SAF,"#C97F0A",r*.14)+C(x,y,r*.66,"#FFC95A")+P(f"M{x-r*.28} {y+r*.02}h{r*.56}M{x} {y-r*.28}v{r*.56}","none","#C97F0A",r*.17)
def person(x,y,s=1,shirt=SKY,skin="#C98A5E",hair="#2B1D16",kind=0):
    c=P("M-9 0V-26H9V0H2V-18H-2V0Z","#2C4A63")
    if kind==1: c=P("M-15 0L-7 -44H7L15 0Z",shirt)
    c+=P("M-13 -24V-48Q-13 -58 0 -58Q13 -58 13 -48V-24Z",shirt)
    c+=P("M-12 -50L-19 -30M12 -50L19 -30","none",shirt,6.5)+C(-19.5,-28,3.4,skin)+C(19.5,-28,3.4,skin)
    c+=R(-3.5,-63,7,8,skin,r=2)+C(0,-71,10.5,skin)
    if kind==0: c+=P("M-11 -72Q-11 -84 0 -84Q11 -84 11 -72Q5 -78 -11 -72Z",hair)
    elif kind==1: c+=P("M-11.5 -60Q-14 -85 0 -85Q14 -85 11.5 -60L8 -62Q11 -75 2 -78Q-8 -78 -8 -62Z",hair)
    elif kind==2: c+=P("M-12 -73Q-12 -86 0 -86Q12 -86 12 -73Z",COR)+C(0,-86,3,SAF)
    c+=C(-3.6,-70,1.2,INK)+C(3.6,-70,1.2,INK)+P("M-3 -66Q0 -63.5 3 -66","none",INK,1.2)
    return G(x,y,s,c)
def server(x,y,s=1,f=INK,lights=(LEAF,SAF),crack=False):
    c=R(-20,-58,40,58,f,r=5)
    for i in range(3): c+=R(-15,-52+i*17,30,12,"#FFFFFF22",r=3)+C(-9,-46+i*17,2.4,lights[i%len(lights)])+P(f"M0 {-46+i*17}h10","none","#FFFFFF88",2)
    return G(x,y,s,c)
def phone(x,y,s=1,f=INK,scr=SKYl): return G(x,y,s,R(-13,-46,26,46,f,r=5)+R(-10,-41,20,33,scr,r=2)+C(0,-4,1.8,WHITE))
def lock(x,y,s=1,f=SAF): return G(x,y,s,P("M-8 -18V-27Q-8 -36 0 -36Q8 -36 8 -27V-18","none",INK,4)+R(-13,-20,26,20,f,INK,4)+C(0,-11,3,INK)+P("M0 -10v5","none",INK,2.4))
def key(x,y,s=1,f=SAF,rot=0): return G(x,y,s,C(0,0,8,"none",f,4.5)+P("M8 0H30M23 0V7M29 0V8","none",f,4.5),rot)
def house(x,y,s=1,w="#FFE3B8",roof=COR,door=INK): return G(x,y,s,R(-24,-34,48,34,w,r=1)+P("M-31 -32L0 -60L31 -32Z",roof,roof,3)+R(-6,-20,12,20,door,r=2)+R(-19,-26,9,9,SKYl,INK,1,1.4)+R(11,-26,9,9,SKYl,INK,1,1.4))
def shop(x,y,s=1,c1=COR):
    c=R(-30,-46,60,46,"#FFF3DC",r=2)+R(-24,-24,24,16,SKYl,INK,2,1.5)+R(8,-26,14,26,INK,r=2)
    for i in range(6): c+=P(f"M{-34+i*11.4} -50h11.4v10q-5.7 7 -11.4 0Z",c1 if i%2==0 else "#FFE9D2")
    return G(x,y,s,c)
def bank(x,y,s=1,f="#CBD5DD",d="#8FA1B0"):
    c=P("M-40 -48L0 -72L40 -48Z",d)+R(-38,-48,76,7,f,r=0)+R(-40,-6,80,6,d,r=0)
    for i in range(4): c+=R(-32+i*18,-41,9,35,f,r=1)
    return G(x,y,s,c)
def tree(x,y,s=1,f=LEAF): return G(x,y,s,P("M-3.5 0L-2.5 -30H2.5L3.5 0Z","#8A5A3B")+C(-10,-38,13,f)+C(10,-38,13,f)+C(0,-51,15,f)+C(-4,-54,5,"#FFFFFF33"))
def pine(x,y,s=1,f="#1F8257"): return G(x,y,s,R(-2.5,-8,5,8,"#8A5A3B",r=0)+P("M-14 -8L0 -34L14 -8Z M-11 -22L0 -46L11 -22Z M-8 -36L0 -57L8 -36Z",f))
def bird(x,y,s=1,f=SKY,flip=1): return G(x,y,s,f'<g transform="scale({flip} 1)">'+P("M-22 2Q-10 -12 8 -8Q14 -16 20 -10L27 -7L20 -5Q18 8 2 9Q-10 10 -22 2Z",f)+P("M-6 -5Q-12 -26 -24 -26Q-18 -10 4 -1Z","#FFFFFF66")+C(17,-9,1.6,INK)+P("M21 -10L28 -7L21 -5Z",SAF)+'</g>')
def elephant(x,y,s=1,f="#8E9FC0",flip=1):
    c=P("M-34 0V-34Q-34 -58 -6 -58H8Q26 -58 28 -38V0H15V-18H-16V0Z",f)
    c+=C(30,-46,19,f)+P("M44 -44Q53 -34 48 -14Q46 -4 54 -5","none",f,9)+P("M20 -58Q2 -62 6 -40Q12 -26 24 -34Z","#7687AD")+C(36,-50,2,INK)+P("M40 -33Q48 -28 52 -33","none",WHITE,3.4)+P("M-34 -40Q-42 -34 -40 -22","none",f,3)
    return G(x,y,s,f'<g transform="scale({flip} 1)">{c}</g>')
def fish(x,y,s=1,f=COR): return G(x,y,s,P("M-14 0Q0 -12 14 0Q0 12 -14 0Z M-12 0L-23 -8V8Z",f)+C(7,-2,1.6,INK))
def cloud(x,y,s=1,f=WHITE,o=1): return G(x,y,s,f'<g opacity="{o}">'+C(-18,-8,12,f)+C(0,-15,17,f)+C(19,-8,13,f)+R(-30,-9,62,13,f,r=6)+'</g>')
def doc(x,y,s=1,f=WHITE,c1=SKY): return G(x,y,s,P("M-15 -42H8L15 -35V0H-15Z",f,INK,2)+P("M-9 -31H3M-9 -23H9M-9 -15H9","none",c1,2.6)+C(7,-6,3.4,SAF))
def scale_(x,y,s=1): return G(x,y,s,P("M0 0V-44M-12 0H12M-22 -40H22M-22 -40L-30 -20H-14ZM22 -40L14 -20H30Z","none",INK,3)+P("M-31 -20Q-22 -10 -13 -20Z M13 -20Q22 -10 31 -20Z",SAF,INK,2)+C(0,-46,3.5,INK))
def light(x,y,s=1,f=COR,beam=0,o=.35):
    b=""
    if beam: b=P(f"M0 -76L{beam} -112V-40Z","#FFE08A")
    return G(x,y,s,f'<g opacity="{o}">{b}</g>'+P("M-13 0L-8 -66H8L13 0Z",WHITE,INK,1.6)+P("M-11.6 -18L-10.2 -36H10.2L11.6 -18Z M-9 -52L-8 -66H8L9 -52Z",f)+R(-10,-70,20,5,INK,r=1)+R(-7,-83,14,13,"#FFE08A",INK,2,1.6)+P("M-10 -83L0 -93L10 -83Z",INK))
def check(x,y,r=11): return C(x,y,r,LEAF)+P(f"M{x-r*.45} {y}l{r*.33} {r*.36}l{r*.6} {-r*.72}","none",WHITE,r*.24)
def cross(x,y,r=11): return C(x,y,r,COR)+P(f"M{x-r*.38} {y-r*.38}l{r*.76} {r*.76}M{x+r*.38} {y-r*.38}l{-r*.76} {r*.76}","none",WHITE,r*.24)
def clock(x,y,r=14): return C(x,y,r,WHITE,INK,2.4)+P(f"M{x} {y-r*.6}V{y}L{x+r*.45} {y+r*.2}","none",INK,2.2)

TEAL="#1E9C93"
def robot(x,y,s=1,f=TEAL):
    return G(x,y,s,P("M0 -76V-66","none",INK,2.6)+C(0,-78,4,SAF)+R(-19,-67,38,30,f,INK,9,2.2)+R(-14,-60,28,14,WHITE,r=6)+C(-6,-53,2.8,INK)+C(6,-53,2.8,INK)+P("M-5 -42.5Q0 -39.5 5 -42.5","none",WHITE,2)
     +R(-14,-34,28,24,f,INK,6,2.2)+C(0,-22,4.5,SAF)+P("M-7 -9V0M7 -9V0","none",INK,5)+P("M-14 -28L-24 -18","none",INK,4)+P("M14 -28L25 -34","none",INK,4)+C(33,-42,9,"#DFF3FB",INK,2.6)+P("M27 -36L23 -31","none",INK,3.4))
def oldpc(x,y,s=1): return G(x,y,s,R(-20,-44,40,32,"#CFC4AE","#6B5F4A",5,2)+R(-14,-39,28,20,"#3E4B45",r=3)+C(-5,-32,1.8,"#B7E3A8")+C(5,-32,1.8,"#B7E3A8")+P("M-5 -23.5Q0 -27.5 5 -23.5","none","#B7E3A8",1.8)+R(-9,-12,18,5,"#B0A48C",r=0)+R(-25,-7,50,8,"#CFC4AE","#6B5F4A",2,2))
