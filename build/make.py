#!/usr/bin/env python3
"""Generate varied Persian Instagram posters (1080x1350) with Playwright.
Usage: python3 build/make.py [id ...]   -> writes queue/<file>.jpg"""
import sys, os, io, base64
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(ROOT, 'assets')

def b64(n):
    return 'data:image/png;base64,' + base64.b64encode(open(os.path.join(A, n), 'rb').read()).decode()

LOGO = {k: b64(k + '.png') for k in ('hansford', 'beka', 'arya')}

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px}
body{font-family:'Inter','DejaVu Sans',sans-serif;direction:rtl;position:relative;overflow:hidden;font-weight:700}
.logos{position:absolute;top:44px;left:48px;right:48px;display:flex;justify-content:space-between;direction:ltr;z-index:5}
.logo{background:#fff;border-radius:22px;height:96px;padding:6px 14px;display:flex;align-items:center;box-shadow:0 8px 26px rgba(0,0,0,.18)}
.logo img{height:80px}
.foot{position:absolute;left:0;right:0;bottom:0;height:120px;display:flex;align-items:center;justify-content:space-around;direction:ltr;font-size:27px;font-weight:700;z-index:5}
.abs{position:absolute}
.tag{display:inline-block;padding:10px 26px;border-radius:40px;font-size:27px}
.c{text-align:center}
svg{display:block}
"""

def page(body, bg, foot_bg='#0b2a6b', foot_fg='#fff', extra=''):
    return f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><style>{CSS}
body{{background:{bg}}}.foot{{background:{foot_bg};color:{foot_fg}}}{extra}</style></head><body>{body}
<div class="foot"><span>+90 552 207 53 54</span><span>info@aryaautomation.com</span><span>aryaautomation.com</span></div></body></html>"""

def logos(brand, dark=False):
    return f'<div class="logos"><div class="logo"><img src="{LOGO[brand]}"></div><div class="logo"><img src="{LOGO["arya"]}"></div></div>'

P = {}
CAP = {}
FILE = {}
DATE = {}

TAIL = ("\n\nبرای مشاوره و استعلام قیمت با آریا اتوماسیون (ARYA AUTOMATION) تماس بگیرید.\n"
        "📧 info@aryaautomation.com\n🌐 aryaautomation.com\n📞 +90 552 207 53 54\n\n")
BASE = "#آریا_اتوماسیون #اتوماسیون_صنعتی #ابزار_دقیق "

# ---------------------------------------------------------------- 1) 12-09 cable : dark hero number
def p_cable():
    svg = """<svg width="984" height="330" viewBox="0 0 984 330">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#3fb0ff"/><stop offset="1" stop-color="#7b5cff"/></linearGradient></defs>
<g fill="none" stroke-linecap="round">
<path d="M170 165 C 330 165, 330 60, 480 60 S 650 270, 810 165" stroke="#0e1f4d" stroke-width="40"/>
<path d="M170 165 C 330 165, 330 60, 480 60 S 650 270, 810 165" stroke="url(#g)" stroke-width="26"/>
<path d="M170 165 C 330 165, 330 60, 480 60 S 650 270, 810 165" stroke="#fff" stroke-opacity=".35" stroke-width="5" stroke-dasharray="2 26"/></g>
<g><rect x="30" y="105" width="150" height="120" rx="18" fill="#c9d4e6"/><rect x="30" y="105" width="150" height="120" rx="18" fill="none" stroke="#fff" stroke-width="3"/>
<rect x="66" y="132" width="78" height="66" rx="8" fill="#8a9bb8"/><circle cx="105" cy="165" r="18" fill="#0e1f4d"/>
<rect x="810" y="105" width="150" height="120" rx="18" fill="#c9d4e6"/><rect x="838" y="132" width="94" height="66" rx="8" fill="#8a9bb8"/>
<circle cx="860" cy="165" r="9" fill="#0e1f4d"/><circle cx="910" cy="165" r="9" fill="#0e1f4d"/></g>
<g fill="#5cc8ff" opacity=".9"><path d="M480 258 q-16 26 0 40 q16 -14 0 -40z"/><path d="M420 280 q-12 20 0 30 q12 -10 0 -30z"/><path d="M545 276 q-12 20 0 30 q12 -10 0 -30z"/></g></svg>"""
    chips = ''.join(f'<span class="tag" style="background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.28);color:#dbe9ff;margin:0 7px">{t}</span>' for t in ('PUR', 'HFFR', 'FEP', 'NEMA 6P'))
    body = f"""{logos('hansford')}
<div class="abs c" style="top:190px;left:0;right:0;color:#7fc4ff;font-size:34px;letter-spacing:1px">کابل · کانکتور · جعبه‌ی اتصال</div>
<div class="abs c" style="top:226px;left:0;right:0;font-size:270px;line-height:1;font-weight:900;background:linear-gradient(180deg,#fff,#6fb8ff);-webkit-background-clip:text;color:transparent;direction:ltr">IP68</div>
<div class="abs c" style="top:520px;left:60px;right:60px;color:#fff;font-size:52px;line-height:1.5">اتصالی که زیر آب هم<br><span style="color:#5cc8ff">سیگنال را گم نمی‌کند</span></div>
<div class="abs" style="top:720px;left:48px">{svg}</div>
<div class="abs c" style="top:1040px;left:0;right:0;direction:ltr">{chips}</div>
<div class="abs c" style="top:1135px;left:60px;right:60px;color:#9fb4d8;font-size:28px;line-height:1.6;font-weight:400">کانکتور فشاری جداشونده + جعبه‌ی اتصال استیل یا GRP</div>"""
    return page(body, 'radial-gradient(circle at 50% 22%,#173a8a 0,#0a1a45 55%,#060f2b 100%)', foot_bg='#04091d')
P['cable'] = p_cable
FILE['cable'] = 'n01.jpg'; DATE['cable'] = '2026-12-09'
CAP['cable'] = ("💧 IP68 یعنی چه؟ یعنی کابل شما از باران، شستشو با فشار و غوطه‌وری نمی‌ترسد.\n\n"
    "کابل‌های هنسفورد (Hansford) با درجه‌ی حفاظت IP68 / NEMA 6P، غلاف PUR، HFFR یا FEP، کانکتور فشاریِ جداشونده و جعبه‌ی اتصال استیل یا GRP؛ "
    "اتصال مطمئن در محیط سخت و محافظت از دستگاه اگر کابل گیر کند. 🔌" + TAIL + BASE + "#هنسفورد #پایش_ارتعاش #کابل_صنعتی #Hansford #IP68")

# ---------------------------------------------------------------- 2) 12-10 vibration switch module : flow diagram
def p_switch():
    def node(x, y, w, h, title, sub, color):
        return (f'<div class="abs c" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{color};border-radius:28px;'
                f'color:#fff;display:flex;flex-direction:column;justify-content:center;box-shadow:0 14px 34px rgba(11,42,107,.25)">'
                f'<div style="font-size:36px">{title}</div><div style="font-size:23px;font-weight:400;opacity:.9;margin-top:6px;direction:ltr">{sub}</div></div>')
    arrow = lambda x, y: f'<svg class="abs" style="left:{x}px;top:{y}px" width="60" height="50" viewBox="0 0 60 50"><path d="M30 0 V34 M12 22 L30 42 L48 22" fill="none" stroke="#1683e4" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    body = f"""{logos('hansford')}
<div class="abs" style="top:190px;right:48px;left:48px;color:#1683e4;font-size:30px">Hansford · HS-429</div>
<div class="abs" style="top:236px;right:48px;left:48px;color:#0b2a6b;font-size:68px;line-height:1.35">قبل از اینکه پمپ<br>خراب شود، <span style="color:#e03b2f">آلارم می‌دهد</span></div>
{node(150,520,780,130,'پمپ / فن','ماشین دوار','#52657f')}
{arrow(510,654)}
{node(150,712,780,130,'سنسور ارتعاش','AC · 4–20 mA','#1683e4')}
{arrow(510,846)}
{node(150,904,780,130,'ماژول ریل DIN','HS-429 · 4–20 mA','#0b2a6b')}
{arrow(510,1038)}
<div class="abs c" style="left:150px;top:1096px;width:780px;height:110px;border-radius:28px;background:#fff;border:4px solid #e03b2f;color:#e03b2f;display:flex;align-items:center;justify-content:center;font-size:36px">🚨 تریپ + آلارم با تأخیر قابل تنظیم</div>"""
    return page(body, 'linear-gradient(180deg,#eef5ff,#dbe9fb)')
P['switch'] = p_switch
FILE['switch'] = 'n02.jpg'; DATE['switch'] = '2026-12-10'
CAP['switch'] = ("🚨 یک پمپ بی‌حفاظ، فقط یک افزایش ناگهانی ارتعاش با خرابی فاصله دارد.\n\n"
    "ماژول‌های ریل DIN هنسفورد کنار سنسورهای AC و 4–20 mA کار می‌کنند: مدل HS-429 با خروجی 4–20 mA، تریپ و آلارم با تأخیر قابل تنظیم. "
    "تقویت‌کننده‌ی شارژ هم برای سنسورهای دما بالا موجود است.\n\n"
    "💬 کدام ماشین کارخانه‌ی شما بیشتر به حفاظت نیاز دارد؟ زیر همین پست بنویسید." + TAIL + BASE + "#هنسفورد #پایش_ارتعاش #ویبره #Hansford")

# ---------------------------------------------------------------- 3) 12-11 handheld : checklist
def p_handheld():
    items = [('⚙️', 'سرعت ارتعاش', 'مطابق ISO 2954'), ('🔩', 'وضعیت یاتاقان', 'ارزیابی سریع در محل'), ('🌡️', 'دما', 'همزمان با ارتعاش'), ('⚠️', 'خطای سنسور / کابل', 'نشانگر روی صفحه')]
    rows = ''.join(f"""<div style="display:flex;align-items:center;background:#fff;border-radius:30px;padding:22px 34px;margin-bottom:22px;box-shadow:0 10px 30px rgba(0,0,0,.18)">
<div style="width:92px;height:92px;border-radius:50%;background:#e6f1ff;font-size:46px;display:flex;align-items:center;justify-content:center;margin-left:30px">{e}</div>
<div style="flex:1"><div style="font-size:42px;color:#0b2a6b">{t}</div><div style="font-size:26px;color:#5b6b86;font-weight:400;margin-top:4px">{s}</div></div>
<div style="font-size:52px;color:#1fb36b">✔</div></div>""" for e, t, s in items)
    body = f"""{logos('hansford')}
<div class="abs c" style="top:190px;left:0;right:0;color:#9fd0ff;font-size:32px;direction:ltr">HS-620 · HS-630</div>
<div class="abs c" style="top:240px;left:40px;right:40px;color:#fff;font-size:70px;line-height:1.35">ویبره‌متر دستی<br><span style="color:#ffd54a">۴ پاسخ در یک اندازه‌گیری</span></div>
<div class="abs" style="top:470px;left:60px;right:60px">{rows}</div>
<div class="abs c" style="top:1180px;left:0;right:0;color:#cfe4ff;font-size:26px;font-weight:400">کیت کامل با سنسور، مگنت یا اسپایک و باتری قابل شارژ</div>"""
    return page(body, 'linear-gradient(160deg,#1683e4,#0b2a6b)', foot_bg='#071a45')
P['handheld'] = p_handheld
FILE['handheld'] = 'n03.jpg'; DATE['handheld'] = '2026-12-11'
CAP['handheld'] = ("بازرس فنی اگر فقط یک ابزار در جیب داشته باشد، بهتر است ویبره‌متر دستی باشد. 🔍\n\n"
    "HS-620 و HS-630 هنسفورد در یک اندازه‌گیری این‌ها را نشان می‌دهند:\n✔ سرعت ارتعاش (مطابق ISO 2954)\n✔ وضعیت یاتاقان\n✔ دما\n✔ خطای سنسور یا کابل\n\n"
    "کیت کامل با سنسور، مگنت یا اسپایک، قفل نمایش و باتری قابل شارژ." + TAIL + BASE + "#هنسفورد #پایش_ارتعاش #ویبره #Hansford")

# ---------------------------------------------------------------- 4) 12-12 tester/simulator : bold question
def p_tester():
    body = f"""{logos('hansford')}
<div class="abs c" style="top:200px;left:0;right:0;font-size:330px;line-height:1;color:#0b2a6b;font-weight:900;opacity:.95">؟</div>
<div class="abs c" style="top:560px;left:50px;right:50px;font-size:78px;line-height:1.35;color:#0b2a6b">مطمئنید آلارم ارتعاش‌تان<br><span style="background:#ffd54a;padding:0 18px;border-radius:14px">واقعاً کار می‌کند؟</span></div>
<div class="abs" style="top:830px;left:60px;right:60px;display:flex;gap:28px;direction:rtl">
<div style="flex:1;background:#0b2a6b;color:#fff;border-radius:32px;padding:34px 28px" class="c"><div style="font-size:44px;color:#ffd54a;direction:ltr">HS-660</div><div style="font-size:31px;line-height:1.6;margin-top:12px;font-weight:400">تست سلامت شتاب‌سنج</div></div>
<div style="flex:1;background:#1683e4;color:#fff;border-radius:32px;padding:34px 28px" class="c"><div style="font-size:44px;color:#fff;direction:ltr">HS-661</div><div style="font-size:31px;line-height:1.6;margin-top:12px;font-weight:400">شبیه‌ساز سیگنال سرعت ارتعاش</div></div></div>
<div class="abs c" style="top:1100px;left:60px;right:60px;font-size:31px;color:#33415c;line-height:1.6;font-weight:400">خطای پایش ممکن است ناپیدا بماند؛<br>زنجیره‌ی اندازه‌گیری را <b>قبل از خرابی</b> راستی‌آزمایی کنید.</div>"""
    return page(body, 'linear-gradient(180deg,#fff7dc,#ffe9a8)', foot_bg='#0b2a6b')
P['tester'] = p_tester
FILE['tester'] = 'n04.jpg'; DATE['tester'] = '2026-12-12'
CAP['tester'] = ("❓ آخرین بار کِی مطمئن شدید آلارم ارتعاش‌تان واقعاً کار می‌کند؟\n\n"
    "اگر شتاب‌سنج یا مدار آلارم از کار افتاده باشد، هیچ هشداری نمی‌گیرید و متوجه هم نمی‌شوید.\n\n"
    "🔹 HS-660: بررسی عملکرد شتاب‌سنج\n🔹 HS-661: شبیه‌سازی سیگنال سرعت ارتعاش برای راستی‌آزمایی مدار آلارم\n\n"
    "نتیجه: اطمینان از درستی کل زنجیره‌ی اندازه‌گیری و آلارم، پیش از وقوع خرابی." + TAIL + BASE + "#هنسفورد #پایش_ارتعاش #ویبره #Hansford")

# ---------------------------------------------------------------- 5) 12-13 mounting : 3 steps
def p_mount():
    steps = [('۱', 'سطح را صاف و عمود کنید', 'کیت سطح‌تراش HS-AA031', '¼-28 UNF · M6 · M8'), ('۲', 'سنسور را محکم ببندید', 'رزوه‌ی مناسب سنسور', 'نصب تکرارپذیر'), ('۳', 'کانکتور را درست کریمپ کنید', 'کیت HS-AA122', 'برای کانکتورهای MS')]
    rows = ''
    for i, (n, t, s, x) in enumerate(steps):
        rows += f"""<div style="display:flex;align-items:center;margin-bottom:46px;position:relative">
<div style="width:130px;height:130px;border-radius:50%;background:#1683e4;color:#fff;font-size:72px;display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 0 0 12px rgba(22,131,228,.18)">{n}</div>
<div style="margin-right:36px;flex:1;background:#fff;border-radius:28px;padding:24px 32px;box-shadow:0 10px 28px rgba(11,42,107,.12)">
<div style="font-size:42px;color:#0b2a6b">{t}</div><div style="font-size:28px;color:#1683e4;margin-top:6px;direction:ltr;text-align:right">{s}</div><div style="font-size:25px;color:#6b7a96;font-weight:400;margin-top:4px;direction:ltr;text-align:right">{x}</div></div></div>"""
    body = f"""{logos('hansford')}
<div class="abs" style="top:190px;right:48px;left:48px;color:#0b2a6b;font-size:72px;line-height:1.3">بهترین سنسور هم<br><span style="color:#e03b2f">با نصب بد</span> دروغ می‌گوید</div>
<div class="abs" style="top:420px;right:60px;left:60px;color:#52617f;font-size:32px;font-weight:400">سه قدم تا داده‌ی قابل‌اعتماد</div>
<div class="abs" style="top:500px;right:60px;left:60px">{rows}</div>"""
    return page(body, 'linear-gradient(180deg,#f4f8ff,#e1ecfb)')
P['mount'] = p_mount
FILE['mount'] = 'n05.jpg'; DATE['mount'] = '2026-12-13'
CAP['mount'] = ("نصب نامناسب سنسور، حتی با بهترین سنسور هم خطای اندازه‌گیری می‌سازد. 🛠️\n\n"
    "سه قدم تا داده‌ی قابل‌اعتماد:\n۱) صاف و عمود کردن سطح نصب با کیت سطح‌تراش HS-AA031 (¼-28 UNF، M6، M8)\n۲) بستن محکم سنسور روی سطح\n۳) کریمپ درست کانکتورهای MS با کیت HS-AA122\n\n"
    "نتیجه: نصب دقیق و تکرارپذیر و داده‌ی قابل‌اعتمادتر از همان سنسور." + TAIL + BASE + "#هنسفورد #پایش_ارتعاش #ویبره #Hansford")

# ---------------------------------------------------------------- 6) 12-14 stud vs magnet : versus
def p_stud():
    def col(title, code, lines, bg, fg, icon):
        li = ''.join(f'<div style="font-size:32px;margin-top:22px;line-height:1.5;font-weight:400">• {l}</div>' for l in lines)
        return f"""<div style="flex:1;background:{bg};color:{fg};border-radius:40px;padding:44px 30px;box-shadow:0 16px 38px rgba(0,0,0,.25)">
<div class="c" style="font-size:110px">{icon}</div><div class="c" style="font-size:52px;margin-top:6px">{title}</div><div class="c" style="font-size:34px;opacity:.8;direction:ltr;margin-top:4px">{code}</div><div style="margin-top:18px">{li}</div></div>"""
    body = f"""{logos('hansford')}
<div class="abs c" style="top:195px;left:0;right:0;font-size:76px;color:#fff;line-height:1.3">استاد <span style="color:#ffd54a">یا</span> مگنت؟</div>
<div class="abs c" style="top:320px;left:0;right:0;font-size:32px;color:#b9d3ff;font-weight:400">انتخاب روش اتصال سنسور به ماشین</div>
<div class="abs" style="top:410px;left:48px;right:48px;display:flex;gap:26px;direction:rtl;height:620px">
{col('استاد', 'HS-AS', ['اتصال ثابت و مطمئن', 'مناسب پایش دائمی', 'خانواده‌ی آداپتورهای گریس'], '#ffffff', '#0b2a6b', '🔩')}
{col('مگنت', 'HS-AM', ['قدرت کشش بالا', 'مناسب جمع‌آوری داده‌ی قابل‌حمل', 'روش مقرون‌به‌صرفه'], '#ffd54a', '#0b2a6b', '🧲')}</div>
<div class="abs c" style="top:1075px;left:50px;right:50px;font-size:34px;color:#fff;line-height:1.7;font-weight:400">اتصال ضعیف = دقت پایین سیگنال.<br>روش درست را متناسب با کارتان انتخاب کنید.</div>"""
    return page(body, 'linear-gradient(160deg,#0b2a6b,#1a56c4)', foot_bg='#06163d')
P['stud'] = p_stud
FILE['stud'] = 'n06.jpg'; DATE['stud'] = '2026-12-14'
CAP['stud'] = ("🧲 استاد یا مگنت؟\n\n🔩 استادهای HS-AS و آداپتورهای گریس: اتصال ثابت و مطمئن سنسور به سطح نصب\n🧲 مگنت‌های HS-AM با قدرت کشش بالا: روش مقرون‌به‌صرفه برای جمع‌آوری داده‌ی قابل‌حمل\n\n"
    "اتصال ضعیف، دقت سیگنال را پایین می‌آورد و جمع‌آوری داده را کند می‌کند؛ روش درست را متناسب با کارتان انتخاب کنید.\n\n"
    "شما بیشتر کدام را استفاده می‌کنید؟ 👇" + TAIL + BASE + "#هنسفورد #پایش_ارتعاش #ویبره #Hansford")

# ---------------------------------------------------------------- 7) 12-15 high temp : thermometer
def p_hot():
    mark = ''.join(f'<line x1="150" x2="{190 if i%2==0 else 175}" y1="{40+i*52}" y2="{40+i*52}" stroke="#ffd7b5" stroke-width="5"/>' for i in range(10))
    therm = f"""<svg width="260" height="640" viewBox="0 0 260 640"><rect x="60" y="10" width="86" height="500" rx="43" fill="#fff" opacity=".95"/>
<rect x="84" y="70" width="38" height="450" rx="19" fill="#ff4b2b"/><circle cx="103" cy="545" r="70" fill="#fff"/><circle cx="103" cy="545" r="52" fill="#ff4b2b"/>{mark}</svg>"""
    body = f"""{logos('hansford')}
<div class="abs" style="top:200px;right:70px;color:#ffe3c4;font-size:34px">پایش ارتعاش در ماشین‌های داغ</div>
<div class="abs" style="top:250px;right:60px;direction:ltr;font-size:250px;line-height:1;color:#fff;font-weight:900;text-align:right">250°C</div>
<div class="abs" style="top:540px;right:70px;color:#fff;font-size:58px;line-height:1.45;width:600px">سنسور شما<br>دمای ماشین را<br><span style="color:#ffe27a">تحمل می‌کند؟</span></div>
<div class="abs" style="top:520px;left:60px;transform:scale(.85);transform-origin:top left">{therm}</div>
<div class="abs" style="top:1070px;left:60px;right:60px;background:rgba(0,0,0,.28);border:2px solid rgba(255,255,255,.4);border-radius:30px;padding:26px 34px;color:#fff;font-size:31px;line-height:1.65;font-weight:400"><div>خانواده‌ی HS-105 با تقویت‌کننده‌ی شارژ خارجی</div><div style="direction:ltr;text-align:right">up to 250°C (480°F) · ATEX · IECEx</div></div>"""
    return page(body, 'linear-gradient(170deg,#ff7a18,#c8260f 70%,#7a0f06)', foot_bg='#3a0905')
P['hot'] = p_hot
FILE['hot'] = 'n07.jpg'; DATE['hot'] = '2026-12-15'
CAP['hot'] = ("🔥 دمای ماشین بالاست و سنسور معمولی تاب نمی‌آورد؟\n\n"
    "سنسورهای دما بالای هنسفورد (خانواده‌ی HS-105) با تقویت‌کننده‌ی شارژ خارجی تا 250°C (480°F) کار می‌کنند و گواهی ATEX و IECEx دارند؛ "
    "پایش ارتعاش حتی در داغ‌ترین ماشین‌ها." + TAIL + BASE + "#هنسفورد #پایش_ارتعاش #ویبره #دمای_بالا #ATEX #IECEx #Hansford")

# ---------------------------------------------------------------- 8) 12-16 BEKA loop powered : zone map
def p_zone():
    def z(n, c, label, sub):
        return f"""<div style="flex:1;background:{c};color:#fff;border-radius:26px;padding:26px 8px;text-align:center;box-shadow:0 10px 24px rgba(0,0,0,.25)">
<div style="font-size:30px;opacity:.85">Zone</div><div style="font-size:84px;line-height:1.05;direction:ltr">{n}</div><div style="font-size:24px;font-weight:400;margin-top:4px">{sub}</div></div>"""
    gas = ''.join(z(n, c, '', s) for n, c, s in (('0', '#c0261b', 'گاز'), ('1', '#e0561f', 'گاز'), ('2', '#e8a21d', 'گاز')))
    dust = ''.join(z(n, c, '', s) for n, c, s in (('20', '#c0261b', 'گرد'), ('21', '#e0561f', 'گرد'), ('22', '#e8a21d', 'گرد')))
    dial = """<svg width="250" height="190" viewBox="0 0 250 190" direction="ltr" style="direction:ltr"><rect x="8" y="8" width="234" height="174" rx="22" fill="#12295f" stroke="#7fc4ff" stroke-width="5"/>
<rect x="30" y="32" width="190" height="86" rx="10" fill="#cfe6d0"/><text x="125" y="96" text-anchor="middle" font-family="Inter" font-weight="800" font-size="62" fill="#1a2b1c">12.5</text>
<text x="125" y="152" text-anchor="middle" font-family="Inter" font-size="26" fill="#9fd0ff">4–20 mA</text></svg>"""
    body = f"""{logos('beka')}
<div class="abs" style="top:190px;right:48px;left:48px;color:#7fc4ff;font-size:30px;direction:ltr;text-align:right">BEKA · Loop-powered indicator</div>
<div class="abs" style="top:236px;right:48px;left:260px;color:#fff;font-size:62px;line-height:1.35">نشانگر بدون تغذیه‌ی جدا،<br>حتی در <span style="color:#ffd54a">Zone 0</span></div>
<div class="abs" style="top:222px;left:48px">{dial}</div>
<div class="abs" style="top:520px;right:48px;color:#9fb8e6;font-size:28px;font-weight:400">ایمن ذاتی (Intrinsically safe)</div>
<div class="abs" style="top:565px;left:48px;right:48px;display:flex;gap:18px;direction:ltr">{gas}</div>
<div class="abs" style="top:805px;left:48px;right:48px;display:flex;gap:18px;direction:ltr">{dust}</div>
<div class="abs" style="top:1050px;left:48px;right:48px;background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.28);border-radius:26px;padding:24px 30px;color:#fff;font-size:30px;line-height:1.7;font-weight:400"><div>ایمن ذاتی: <span style="direction:ltr;unicode-bidi:isolate">Zone 0, 1, 20, 21</span> · نوع n: <span style="direction:ltr;unicode-bidi:isolate">Zone 2, 22</span></div><div>مدل میدانی و پنلی · نور پس‌زمینه، آلارم و چراغ اختیاری</div></div>"""
    return page(body, 'linear-gradient(170deg,#0d2a6e,#071540)', foot_bg='#040c27')
P['zone'] = p_zone
FILE['zone'] = 'n08.jpg'; DATE['zone'] = '2026-12-16'
CAP['zone'] = ("نقشه‌ی مناطق خطرناک را می‌شناسید؟ 🗺️\n\nنشانگرهای لوپ‌پاورد 4–20 mA بکا (BEKA) بدون تغذیه‌ی جداگانه، مقدار فرایند را در محل نشان می‌دهند:\n"
    "• ایمن ذاتی برای Zone 0, 1, 20, 21\n• Type n برای Zone 2, 22\n\nنمایشگر بزرگ و خوانا، مدل میدانی و پنلی، نور پس‌زمینه‌ی اختیاری و آلارم و چراغ اختیاری." + TAIL + BASE + "#بکا #نمایشگر_صنعتی #ایمن_ذاتی #مناطق_خطرناک #BEKA")

# ---------------------------------------------------------------- 9) 12-17 fieldbus : field vs control room
def p_bus():
    svg = """<svg width="984" height="360" viewBox="0 0 984 360">
<g stroke="#1683e4" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="2 18"><path d="M200 180 H790"/></g>
<g><rect x="20" y="70" width="190" height="220" rx="24" fill="#0b2a6b"/><rect x="48" y="100" width="134" height="80" rx="10" fill="#cfe6d0"/><circle cx="115" cy="230" r="14" fill="#7fc4ff"/>
<text x="115" y="318" text-anchor="middle" font-family="Inter" font-size="26" font-weight="700" fill="#0b2a6b">Field</text>
<rect x="774" y="70" width="190" height="220" rx="24" fill="#52657f"/><rect x="800" y="100" width="138" height="100" rx="8" fill="#1d2a44"/><path d="M815 175 l30 -40 l28 24 l40 -50" stroke="#5cf0a8" stroke-width="7" fill="none"/>
<rect x="800" y="222" width="138" height="18" rx="9" fill="#8697b3"/>
<text x="869" y="318" text-anchor="middle" font-family="Inter" font-size="26" font-weight="700" fill="#52657f">Control room</text></g>
<g><rect x="320" y="120" width="344" height="120" rx="60" fill="#e6f1ff" stroke="#1683e4" stroke-width="5"/><text x="492" y="196" text-anchor="middle" font-family="Inter" font-size="46" font-weight="800" fill="#0b2a6b">FIELDBUS</text></g></svg>"""
    body = f"""{logos('beka')}
<div class="abs" style="top:195px;right:48px;left:48px;color:#1683e4;font-size:30px;direction:ltr;text-align:right">BEKA · Fieldbus indicators</div>
<div class="abs" style="top:245px;right:48px;left:48px;color:#0b2a6b;font-size:70px;line-height:1.35">داده‌ی شبکه را<br><span style="color:#e03b2f">همان‌جا ببینید</span></div>
<div class="abs" style="top:520px;left:48px">{svg}</div>
<div class="abs c" style="top:930px;left:60px;right:60px;font-size:38px;line-height:1.75;color:#33415c;font-weight:400">برای دیدن متغیرهای شبکه‌ی فیلدباس در منطقه‌ی خطرناک،<br>لازم نیست تا اتاق کنترل بروید.</div>
<div class="abs c" style="top:1130px;left:160px;right:160px;background:#0b2a6b;color:#fff;border-radius:50px;padding:16px 10px;font-size:32px">نمایشگر مخصوص مناطق خطرناک</div>"""
    return page(body, 'linear-gradient(180deg,#f5f9ff,#dfeafb)')
P['bus'] = p_bus
FILE['bus'] = 'n09.jpg'; DATE['bus'] = '2026-12-17'
CAP['bus'] = ("🔷 چرا برای دیدن یک عدد باید تا اتاق کنترل رفت؟\n\nنمایشگرها و نشانگرهای فیلدباس بکا (BEKA) مقادیر شبکه را همان‌جا که دستگاه نصب است نشان می‌دهند؛ مخصوص مناطق خطرناک." + TAIL + BASE + "#بکا #فیلدباس #نمایشگر_صنعتی #مناطق_خطرناک #BEKA")

# ---------------------------------------------------------------- 10) 12-18 temp transmitter : signal chain
def p_temp():
    def box(y, emoji, title, sub, bg, fg):
        return f"""<div class="abs" style="left:90px;right:90px;top:{y}px;height:150px;background:{bg};color:{fg};border-radius:34px;display:flex;align-items:center;padding:0 40px;box-shadow:0 14px 34px rgba(0,0,0,.28)">
<div style="font-size:70px;margin-left:32px">{emoji}</div><div><div style="font-size:44px">{title}</div><div style="font-size:26px;font-weight:400;opacity:.85;margin-top:4px">{sub}</div></div></div>"""
    arr = lambda y: f'<svg class="abs" style="left:510px;top:{y}px" width="60" height="60" viewBox="0 0 60 60"><path d="M30 4 V44 M12 28 L30 50 L48 28" fill="none" stroke="#ffd54a" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    body = f"""{logos('beka')}
<div class="abs c" style="top:200px;left:0;right:0;font-size:32px;color:#7fc4ff;direction:ltr">BEKA · Temperature transmitters</div>
<div class="abs c" style="top:250px;left:40px;right:40px;font-size:68px;line-height:1.35;color:#fff">دما در منطقه‌ی خطرناک؟<br><span style="color:#ffd54a">مسیر ایمن سیگنال</span></div>
{box(520,'🌡️','سنسور دما','در منطقه‌ی خطرناک','#fff','#0b2a6b')}
{arr(675)}
{box(745,'📟','ترانسمیتر دمای BEKA','گواهی‌شده برای مناطق خطرناک','#1683e4','#fff')}
{arr(900)}
{box(970,'🖥️','سیستم کنترل','دریافت سیگنال دما','#52657f','#fff')}"""
    return page(body, 'linear-gradient(170deg,#12286a,#050e2c)', foot_bg='#030818')
P['temp'] = p_temp
FILE['temp'] = 'n10.jpg'; DATE['temp'] = '2026-12-18'
CAP['temp'] = ("🌡️ دمای فرایند در منطقه‌ی خطرناک چطور به سیستم کنترل می‌رسد؟\n\nبا ترانسمیتر دمای بکا (BEKA): سنسور دما ← ترانسمیتر گواهی‌شده برای مناطق خطرناک ← سیگنال دما به سیستم کنترل. پایش دما در محل خطرناک با تجهیزات گواهی‌شده." + TAIL + BASE + "#بکا #ترانسمیتر_دما #ایمن_ذاتی #مناطق_خطرناک #BEKA")

# ---------------------------------------------------------------- 11) 12-19 tachometer : dial
def p_tacho():
    import math
    cx, cy, r = 400, 400, 330
    ticks = ''
    for i in range(0, 41):
        a = math.radians(150 + i * 6)  # 150..390 deg
        big = i % 5 == 0
        r1 = r - (44 if big else 24)
        ticks += f'<line x1="{cx+r1*math.cos(a):.1f}" y1="{cy+r1*math.sin(a):.1f}" x2="{cx+r*math.cos(a):.1f}" y2="{cy+r*math.sin(a):.1f}" stroke="{"#ffd54a" if i>=34 else "#fff"}" stroke-width="{8 if big else 4}" stroke-linecap="round"/>'
    na = math.radians(150 + 28 * 6)
    nx, ny = cx + (r - 70) * math.cos(na), cy + (r - 70) * math.sin(na)
    svg = f"""<svg width="800" height="780" viewBox="0 0 800 780"><circle cx="{cx}" cy="{cy}" r="{r+34}" fill="#0c1f55" stroke="#1683e4" stroke-width="10"/>
{ticks}<line x1="{cx}" y1="{cy}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="#ff4b2b" stroke-width="14" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="30" fill="#fff"/>
<text x="{cx}" y="{cy+190}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="92" fill="#fff">RPM</text></svg>"""
    body = f"""{logos('beka')}
<div class="abs" style="top:195px;right:48px;left:48px;color:#7fc4ff;font-size:30px;direction:ltr;text-align:right">BEKA · Tachometer displays</div>
<div class="abs" style="top:245px;right:48px;left:48px;color:#fff;font-size:70px;line-height:1.35">سرعت محور را<br><span style="color:#ffd54a">لحظه‌ای ببینید</span></div>
<div class="abs" style="top:440px;left:140px;transform:scale(.8);transform-origin:top left;margin-left:60px;transform-origin:top left">{svg}</div>
<div class="abs c" style="top:1105px;left:60px;right:60px;color:#cfe0ff;font-size:30px;line-height:1.7;font-weight:400">نمایشگر تاکومتر گواهی‌شده برای مناطق خطرناک<br>پایش سرعت تجهیزات دوار، همان‌جا که نصب شده‌اند</div>"""
    return page(body, 'radial-gradient(circle at 50% 55%,#1a4cb8,#081a4d 60%,#040b25)', foot_bg='#030818')
P['tacho'] = p_tacho
FILE['tacho'] = 'n11.jpg'; DATE['tacho'] = '2026-12-19'
CAP['tacho'] = ("⏱️ سرعت چرخش تجهیزات دوار را همان‌جا که نصب شده‌اند ببینید.\n\nنمایشگرهای تاکومتر بکا (BEKA) با گواهی مناطق خطرناک، سرعت محور و ماشین‌آلات دوار را در محل نشان می‌دهند." + TAIL + BASE + "#بکا #تاکومتر #نمایشگر_صنعتی #مناطق_خطرناک #BEKA")

ORDER = ['cable', 'switch', 'handheld', 'tester', 'mount', 'stud', 'hot', 'zone', 'bus', 'temp', 'tacho']

def render(keys, outdir):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=1)
        for k in keys:
            html = P[k]()
            open(os.path.join(ROOT, f'{k}.html'), 'w').write(html)
            pg.set_content(html)
            pg.wait_for_timeout(300)
            png = pg.screenshot(type='png')
            Image.open(io.BytesIO(png)).convert('RGB').save(os.path.join(outdir, FILE[k]), quality=93)
        b.close()

if __name__ == '__main__':
    keys = sys.argv[1:] or ORDER
    render(keys, os.path.join(ROOT, '..', 'queue'))
