# تولید دیاگرام Swimlane (خروجی SVG)
import html
FONT="DejaVu Sans, Vazirmatn, Tahoma, sans-serif"
LW=285; W=4*LW; HEAD=60; RH=100; TOP=HEAD+105
lanes={"U":(3*LW+LW/2,"کاربر","#dbeafe","#2563eb"),"P":(2*LW+LW/2,"گوشی اصلی","#dcfce7","#16a34a"),"S":(LW+LW/2,"سرور واتس‌اپ","#ffedd5","#ea580c"),"C":(LW/2,"دستگاه همراه","#ede9fe","#7c3aed")}
nodes=[("U",0,["بخش دستگاه‌های متصل را","باز و اتصال دستگاه را می‌زند"],"a"),
("C",1,["کد QR نمایش","می‌دهد"],"a"),
("U",2,["قفل گوشی را باز و","QR را اسکن می‌کند"],"a"),
("P",3,["همراه را تأیید و بسته‌ی","پیام‌های اخیر را رمز می‌کند"],"a"),
("S",4,["بسته‌ی رمزشده را به","دستگاه همراه می‌رساند"],"a"),
("C",5,["بسته را رمزگشایی و","گفتگوها را نشان می‌دهد"],"a"),
("S",6,["گوشی اصلی ظرف","۱۴ روز وارد شده؟"],"d"),
("C",7,["متصل می‌ماند و مستقل","پیام دریافت می‌کند"],"a"),
("S",8,["همه‌ی دستگاه‌های همراه را","خودکار خارج می‌کند"],"a")]
H=TOP+9*RH+90
NW,NH=250,60; DW,DH=240,96
def cx(l): return lanes[l][0]
def cy(r): return TOP+r*RH+(34 if r>=7 else 0)
o=[]; a=o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">')
a('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M1 1L9 5L1 9z" fill="#334155"/></marker></defs>')
a(f'<rect width="{W}" height="{H}" fill="white"/>')
for l,(x,name,fill,st) in lanes.items():
    x0=x-LW/2
    a(f'<rect x="{x0}" y="10" width="{LW}" height="{H-20}" fill="{fill}" fill-opacity="0.25" stroke="{st}" stroke-width="2"/>')
    a(f'<rect x="{x0}" y="10" width="{LW}" height="{HEAD}" fill="{fill}" stroke="{st}" stroke-width="2"/>')
    a(f'<text x="{x}" y="{10+HEAD/2+8}" text-anchor="middle" font-size="22" font-weight="bold" fill="#0f172a">{name}</text>')
# شروع
sx,sy=cx("U"),TOP-58
a(f'<circle cx="{sx}" cy="{sy}" r="11" fill="#0f172a"/>')
a(f'<line x1="{sx}" y1="{sy+11}" x2="{sx}" y2="{cy(0)-NH/2}" stroke="#334155" stroke-width="2" marker-end="url(#ar)"/>')
def box(l,r):
    return (cx(l)-NW/2,cy(r)-NH/2,NW,NH)
def line(pts,label=None,lp=None):
    d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    a(f'<path d="{d}" fill="none" stroke="#334155" stroke-width="2" marker-end="url(#ar)"/>')
    if label:
        x,y=lp
        a(f'<rect x="{x-30}" y="{y-14}" width="60" height="22" rx="4" fill="white"/><text x="{x}" y="{y+3}" text-anchor="middle" font-size="15" fill="#0f172a">{label}</text>')
pos={i:(n[0],n[1]) for i,n in enumerate(nodes)}
for i,(l,r,lines,t) in enumerate(nodes):
    x,y=cx(l),cy(r); st=lanes[l][3]; fill=lanes[l][2]
    if t=="a":
        a(f'<rect x="{x-NW/2}" y="{y-NH/2}" width="{NW}" height="{NH}" rx="16" fill="{fill}" stroke="{st}" stroke-width="2"/>')
    else:
        a(f'<polygon points="{x},{y-DH/2} {x+DW/2},{y} {x},{y+DH/2} {x-DW/2},{y}" fill="#fef9c3" stroke="#ca8a04" stroke-width="2"/>')
    n=len(lines)
    for k,tx in enumerate(lines):
        a(f'<text x="{x}" y="{y+6+(k-(n-1)/2)*22}" text-anchor="middle" font-size="16" fill="#0f172a">{html.escape(tx)}</text>')
def top(i):  l,r=pos[i]; return (cx(l), cy(r)-(DH/2 if nodes[i][3]=="d" else NH/2))
def bot(i):  l,r=pos[i]; return (cx(l), cy(r)+(DH/2 if nodes[i][3]=="d" else NH/2))
def side(i,d):
    l,r=pos[i]; w=(DW if nodes[i][3]=="d" else NW)/2
    return (cx(l)+d*w, cy(r))
def hv(i,j):   # از کنار i افقی تا مرکز j و سپس پایین تا بالای j
    d=-1 if cx(pos[j][0])<cx(pos[i][0]) else 1
    s=side(i,d); t=top(j); line([s,(t[0],s[1]),t])
for i,j in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6)]:
    if pos[i][0]==pos[j][0]: line([bot(i),top(j)])
    else: hv(i,j)
# شرط‌ها: بله -> همراه متصل می‌ماند ، خیر -> خروج خودکار
sd=side(6,-1); t=top(7)
line([sd,(t[0],sd[1]),t],"بله",(cx("S")-DW/2-26,sd[1]-14))
line([bot(6),top(8)],"خیر",(cx("S")+28,cy(6)+DH/2+16))
def endc(x,y):
    a(f'<circle cx="{x}" cy="{y}" r="13" fill="white" stroke="#0f172a" stroke-width="3"/><circle cx="{x}" cy="{y}" r="8" fill="#0f172a"/>')
    a(f'<line x1="{x}" y1="{y-35}" x2="{x}" y2="{y-13}" stroke="#334155" stroke-width="2" marker-end="url(#ar)"/>')
endc(cx("C"),cy(7)+NH/2+48); endc(cx("S"),cy(8)+NH/2+48)
a('</svg>')
open('04-swimlane.svg','w',encoding='utf8').write("\n".join(o))
