import pathlib
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).resolve().parent
A=(r/'assets').as_uri()
html=f'''<meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#f3ecdc;color:#0f3b3a;font-family:'DM Sans',sans-serif;position:relative;overflow:hidden}}
.a{{position:absolute}}
.logo{{top:40px;width:250px;height:96px;background:#fff;border-radius:14px;display:flex;align-items:center;justify-content:center;border:2px solid #0f3b3a}}
.logo img{{max-width:215px;max-height:76px}}
.big{{left:40px;top:150px;font:400 330px/1 'Archivo Black';color:#e8553d;letter-spacing:-10px}}
.mm{{left:480px;top:330px;font:400 120px/1 'Archivo Black';color:#0f3b3a}}
.q{{left:48px;top:490px;font:400 58px/1.1 'Archivo Black';width:980px}}
.q b{{font-weight:400;background:#0f3b3a;color:#f3ecdc;padding:0 14px}}
.ph{{left:44px;top:660px;width:520px;height:450px;background:#0f3b3a;border-radius:26px;overflow:hidden;display:flex;align-items:center;justify-content:center}}
.ph img{{width:520px;}}
.sp{{left:600px;width:436px;border-bottom:3px solid #0f3b3a;padding-bottom:12px}}
.sp b{{font:400 52px 'Archivo Black';color:#e8553d;display:block}}
.sp span{{font-size:27px;font-weight:500}}
.foot{{left:0;bottom:0;width:1080px;height:150px;background:#0f3b3a;color:#f3ecdc;padding:26px 44px}}
.foot .t{{font:400 36px 'Archivo Black';color:#ffd9a0}}
.foot .c{{font-size:27px;margin-top:10px;font-weight:500}}
</style>
<div class="a logo" style="left:44px"><img src="{A}/beka.png"></div>
<div class="a logo" style="right:44px"><img src="{A}/arya.png"></div>
<div class="a big">29</div><div class="a mm">mm</div>
<div class="a q">Karakter yüksekliği bu kadar<br>olunca <b>net okunur.</b></div>
<div class="a ph"><img src="{A}/ba324g.png"></div>
<div class="a sp" style="top:672px"><b>5 hane</b><span>LCD gösterge</span></div>
<div class="a sp" style="top:810px"><b>31 segment</b><span>bar grafik</span></div>
<div class="a sp" style="top:948px"><b>IP66</b><span>muhafaza · 4–20 mA döngü beslemeli</span></div>
<div class="a" style="left:48px;top:1126px;font-size:27px;font-weight:700">BEKA BA324G · Kendinden emniyetli saha göstergesi</div>
<div class="a foot"><div class="t">Uygulamanız için ARYA AUTOMATION</div><div class="c">aryaautomation.com &nbsp;·&nbsp; info@aryaautomation.com &nbsp;·&nbsp; +90 552 207 53 54</div></div>
'''
o=r/'ba324g.html'; o.write_text(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350}); pg.goto(o.as_uri()); pg.wait_for_timeout(500)
    pg.screenshot(path=str(r/'o.png')); b.close()
from PIL import Image
Image.open(r/'o.png').convert('RGB').save(r.parent/'tr/tr-ba324g-2026-12-18.jpg',quality=92)
