# تولید دیاگرام یوزکیس به صورت SVG (قابل ویرایش و رسم مجدد)
import base64, html
FONT = "DejaVu Sans, Vazirmatn, Tahoma, sans-serif"
W, H = 1180, 750
BX0, BX1 = 170, 1010            # مرز سیستم
bands = [
  ("فاز اول: پیام‌رسانی پایه", "#eff6ff", "#93c5fd", "#dbeafe", "#2563eb", [
     ["ثبت‌نام با شماره","موبایل و کد تأیید"], ["ارسال و دریافت","پیام متنی"], ["مشاهده وضعیت","پیام (تیک‌ها)"],
     ["ایجاد و مدیریت","گروه"], ["ارسال عکس،","ویدیو و سند"]]),
  ("فاز دوم: امنیت، چنددستگاهی و مقیاس", "#f0fdf4", "#86efac", "#dcfce7", "#16a34a", [
     ["پیام‌رسانی","کسب‌وکار (API)"], ["تماس صوتی","و تصویری"], ["اتصال دستگاه‌های","همراه (تا ۴)"],
     ["پشتیبان‌گیری","رمزنگاری‌شده"], ["تأیید کلید","امنیتی (QR)"]]),
  ("فاز سوم: به‌روزرسانی‌های ۲۰۲۶", "#fff7ed", "#fdba74", "#ffedd5", "#ea580c", [
     ["تماس مهمان","از مرورگر"], ["نام‌کاربری و","کلید نام‌کاربری"], ["رمز دومرحله‌ای","و Passkey"],
     ["هشدار کلاهبرداری","(Scam Alert)"], ["پیام زمان‌بندی‌شده","و کنترل والدین"]]),
]
colw = (BX1-BX0-40)/5
bandh = 215
top = 95
out = []
a = out.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">')
a('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1 1L9 5L1 9" fill="none" stroke="#475569" stroke-width="1.6"/></marker></defs>')
a(f'<rect width="{W}" height="{H}" fill="white"/>')
a(f'<rect x="{BX0}" y="30" width="{BX1-BX0}" height="{top+3*bandh-30-5}" rx="18" fill="#fafafa" stroke="#334155" stroke-width="2.5"/>')
a(f'<text x="{(BX0+BX1)/2}" y="64" text-anchor="middle" font-size="24" font-weight="bold" fill="#0f172a">سیستم واتس‌اپ</text>')

def actor(cx, cy, label):
    a(f'<g stroke="#334155" stroke-width="3" fill="none" stroke-linecap="round">'
      f'<circle cx="{cx}" cy="{cy-34}" r="13" fill="#e0e7ff"/><line x1="{cx}" y1="{cy-21}" x2="{cx}" y2="{cy+14}"/>'
      f'<line x1="{cx-22}" y1="{cy-8}" x2="{cx+22}" y2="{cy-8}"/><line x1="{cx}" y1="{cy+14}" x2="{cx-18}" y2="{cy+44}"/>'
      f'<line x1="{cx}" y1="{cy+14}" x2="{cx+18}" y2="{cy+44}"/></g>')
    a(f'<text x="{cx}" y="{cy+70}" text-anchor="middle" font-size="18" fill="#0f172a">{html.escape(label)}</text>')

pos = {}
for bi,(title,bg,bd,fill,stroke,items) in enumerate(bands):
    y0 = top + bi*bandh
    a(f'<rect x="{BX0+14}" y="{y0}" width="{BX1-BX0-28}" height="{bandh-22}" rx="14" fill="{bg}" stroke="{bd}" stroke-width="2"/>')
    a(f'<text x="{BX1-30}" y="{y0+28}" text-anchor="end" font-size="17" font-weight="bold" fill="{stroke}">{title}</text>')
    cy = y0 + 112
    for i,lines in enumerate(items):
        cx = BX0 + 20 + colw*(i+0.5)
        pos[(bi,i)] = (cx,cy)
        a(f'<ellipse cx="{cx}" cy="{cy}" rx="{colw/2-8}" ry="44" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        n=len(lines)
        for k,t in enumerate(lines):
            ty = cy + 6 + (k-(n-1)/2)*22
            a(f'<text x="{cx}" y="{ty}" text-anchor="middle" font-size="15" fill="#0f172a">{html.escape(t)}</text>')

# کاربر: به لبه سمت راست هر فاز وصل می‌شود (ارتباط با همه موارد آن فاز)
ux, uy = 1105, top + 1.5*bandh - 30
actor(ux, uy, "کاربر")
for bi in range(3):
    y = top + bi*bandh + 112
    a(f'<line x1="{ux-24}" y1="{uy-8}" x2="{BX1-14}" y2="{y}" stroke="#475569" stroke-width="2"/>')
# بازیگران ثانویه
ext = [(0,0,"سرویس پیامک"),(1,0,"کسب‌وکار"),(2,0,"کاربر مهمان")]
for bi,i,label in ext:
    cx,cy = pos[(bi,i)]
    actor(80, cy-4, label)
    a(f'<line x1="104" y1="{cy-12}" x2="{cx-colw/2+8}" y2="{cy}" stroke="#475569" stroke-width="2"/>')

def rel(p,q,label,dx=0,dy=0):
    (x1,y1),(x2,y2)=pos[p],pos[q]
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#475569" stroke-width="1.8" stroke-dasharray="7 5" marker-end="url(#ar)" />')
    mx,my=(x1+x2)/2+dx,(y1+y2)/2+dy
    a(f'<rect x="{mx-34}" y="{my-12}" width="68" height="20" rx="4" fill="#fafafa"/>')
    a(f'<text x="{mx}" y="{my+3}" text-anchor="middle" font-size="13" fill="#334155">{label}</text>')

# روابط include / extend (از UC به UC دیگر؛ مختصات برای پرهیز از تداخل با بیضی‌ها تنظیم شده)
def trim(p,q):
    (x1,y1),(x2,y2)=pos[p],pos[q]
    import math
    L=math.hypot(x2-x1,y2-y1); ux_,uy_=(x2-x1)/L,(y2-y1)/L
    return (x1+ux_*48,y1+uy_*46),(x2-ux_*52,y2-uy_*48)
def rel2(p,q,label,t=0.5,dx=0,dy=0):
    (x1,y1),(x2,y2)=trim(p,q)
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#475569" stroke-width="1.8" stroke-dasharray="7 5" marker-end="url(#ar)"/>')
    mx,my=x1+(x2-x1)*t+dx,y1+(y2-y1)*t+dy
    a(f'<rect x="{mx-36}" y="{my-12}" width="72" height="20" rx="4" fill="#fafafa"/>')
    a(f'<text x="{mx}" y="{my+3}" text-anchor="middle" font-size="13" fill="#334155">{label}</text>')
rel2((0,1),(0,2),"«include»",0.5,0,-52)
a('</svg>')
open('01-usecase.svg','w',encoding='utf8').write("\n".join(out))
