import pathlib
from playwright.sync_api import sync_playwright
r=pathlib.Path('/home/claude/arya-media1/build');A=(r/'assets').as_uri()
html=f'''<meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#f2e8d5;color:#1f2a24;font-family:'DM Sans',sans-serif;position:relative;overflow:hidden}}
.a{{position:absolute}}
.logo{{top:40px;width:250px;height:100px;background:#fff;border-radius:14px;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 0 #d9ccb2}}
.logo img{{max-width:220px;max-height:80px}}
.kick{{left:48px;top:176px;font:400 30px 'Archivo Black';letter-spacing:2px;color:#b5472a}}
h1{{left:48px;top:222px;font:400 86px/1.02 'Archivo Black';letter-spacing:-1px}}
.box{{left:48px;width:984px;border-radius:26px;padding:34px 40px 36px}}
.tag{{display:inline-block;font:400 28px 'Archivo Black';padding:6px 20px;border-radius:10px;margin-bottom:16px;letter-spacing:1px}}
.m{{top:470px;background:#c8532f;color:#fff;transform:rotate(-1.2deg);height:240px}}
.m .tag{{background:#fff;color:#c8532f}}
.m p{{font:400 50px/1.12 'Archivo Black'}}
.m p s{{text-decoration-thickness:6px}}
.g{{top:740px;background:#17402f;color:#f2e8d5;height:220px}}
.g .tag{{background:#f2c14e;color:#17402f}}
.g p{{font:400 44px/1.14 'Archivo Black'}}
.g p b{{color:#f2c14e;font-weight:400}}
.c{{top:1000px;width:312px;height:150px;border:4px solid #1f2a24;border-radius:20px;padding:20px 22px;background:#fff8ea}}
.c b{{display:block;font:400 36px 'Archivo Black';color:#b5472a;margin-bottom:8px}}
.c span{{font-size:25px;line-height:1.2;font-weight:500;display:block}}
.foot{{left:0;bottom:0;width:1080px;height:110px;background:#1f2a24;color:#f2e8d5;display:flex;justify-content:space-around;align-items:center;font-weight:700;font-size:27px}}
</style>
<div class="a logo" style="left:44px"><img src="{A}/hansford.png"></div>
<div class="a logo" style="right:44px"><img src="{A}/arya.png"></div>
<div class="a kick">HANSFORD HS-429 · DIN RAY MODÜL</div>
<h1 class="a">Efsane mi,<br>gerçek mi?</h1>
<div class="a box m"><span class="tag">EFSANE</span><p>“Her titreşim sıçraması makineyi durdurmalı.”</p></div>
<div class="a box g"><span class="tag">GERÇEK</span><p>Trip ve alarm için <b>gecikme süresini</b> siz ayarlarsınız.</p></div>
<div class="a c" style="left:48px"><b>4–20 mA</b><span>çıkış</span></div>
<div class="a c" style="left:384px"><b>AC · 4–20 mA</b><span>sensörlerle kullanım</span></div>
<div class="a c" style="left:720px"><b>DIN ray</b><span>montaj</span></div>
<div class="a foot"><span>aryaautomation.com</span><span>info@aryaautomation.com</span><span>+90 552 207 53 54</span></div>'''
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
    (r/'mf429.html').write_text(html);pg.goto((r/'mf429.html').as_uri());pg.wait_for_timeout(500)
    pg.screenshot(path='/home/claude/arya-media1/tr/tr-hs429-2026-12-29.jpg',type='jpeg',quality=92);b.close()
