import pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
r=pathlib.Path(__file__).resolve().parent
A=(r/'assets').as_uri()
wave="M0,215 L60,208 L100,220 L135,205 L165,212 L185,75 L205,214 L260,206 L320,213 L370,195 L420,165 L470,118 L520,82 L580,68 L650,74 L720,62 L800,70 L880,60 L952,66"
html=f'''<meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#24272b;color:#f4f1ea;font-family:'DM Sans',sans-serif;position:relative;overflow:hidden}}
.a{{position:absolute}}
.logo{{top:44px;width:250px;height:100px;background:#fff;border-radius:14px;display:flex;align-items:center;justify-content:center}}
.logo img{{max-width:220px;max-height:80px}}
h1{{left:60px;top:180px;font:400 76px/1.08 'Archivo Black'}}
h1 b{{font-weight:400;color:#ffb21c}}
.sub{{left:60px;top:366px;font-size:29px;color:#c9c6bf}}
.card{{left:40px;top:430px;width:1000px;height:420px;background:#f4f1ea;border-radius:24px;color:#24272b}}
.foot{{left:0;bottom:0;width:1080px;height:100px;background:#ffb21c;color:#1b1d20;display:flex;justify-content:space-around;align-items:center;font-weight:700;font-size:28px}}
.f{{top:1070px;width:314px;height:146px;border:3px solid #5a5f66;border-radius:18px;padding:24px 22px}}
.f b{{display:block;font:400 33px 'Archivo Black';color:#ffb21c;margin-bottom:10px}}
.f span{{font-size:23px;line-height:1.25;display:block}}
</style>
<div class="a logo" style="left:44px"><img src="{A}/hansford.png"></div>
<div class="a logo" style="right:44px"><img src="{A}/arya.png"></div>
<h1 class="a">Her sıçrama<br><b>trip sebebi mi?</b></h1>
<div class="a sub">Hansford HS-429 · DIN ray titreşim modülü</div>
<div class="a card">
<svg width="1000" height="420" viewBox="0 0 1000 420" font-family="DM Sans" font-weight="700">
<rect x="24" y="64" width="952" height="74" fill="#f6cdc6"/><rect x="24" y="138" width="952" height="60" fill="#fbe6b4"/><rect x="24" y="198" width="952" height="92" fill="#d5ead3"/>
<line x1="24" x2="976" y1="138" y2="138" stroke="#c43522" stroke-width="4" stroke-dasharray="12 8"/>
<line x1="24" x2="976" y1="198" y2="198" stroke="#c98a00" stroke-width="4" stroke-dasharray="12 8"/>
<text x="962" y="128" text-anchor="end" font-size="21" fill="#a52a1a">TRİP SEVİYESİ</text>
<text x="962" y="188" text-anchor="end" font-size="21" fill="#8a5f00">ALARM SEVİYESİ</text>
<text x="28" y="42" font-size="27">Ayarlanabilir gecikme neye yarar?</text>
<path transform="translate(24,0)" d="{wave}" fill="none" stroke="#24272b" stroke-width="7" stroke-linejoin="round"/>
<rect x="494" y="64" width="150" height="226" fill="none" stroke="#24272b" stroke-width="3" stroke-dasharray="5 7"/>
<text x="548" y="322" text-anchor="middle" font-size="23">gecikme süresi</text>
<circle cx="209" cy="75" r="17" fill="#fff" stroke="#24272b" stroke-width="5"/>
<circle cx="644" cy="96" r="0"/><circle cx="644" cy="72" r="17" fill="#c43522" stroke="#fff" stroke-width="4"/>
<line x1="209" y1="95" x2="209" y2="338" stroke="#24272b" stroke-width="2"/>
<line x1="644" y1="292" x2="644" y2="338" stroke="#c43522" stroke-width="3"/>
<text x="209" y="366" text-anchor="middle" font-size="24">Anlık sıçrama</text>
<text x="209" y="394" text-anchor="middle" font-size="21" font-weight="400">gecikme dolmadan söner</text>
<text x="710" y="366" text-anchor="middle" font-size="24" fill="#a52a1a">Kalıcı yükselme</text>
<text x="710" y="394" text-anchor="middle" font-size="21" font-weight="400">süre dolar, çıkış devreye girer</text>
<text x="962" y="42" text-anchor="end" font-size="18" font-weight="400" fill="#6b6b6b">Temsili grafik</text>
</svg></div>
<svg class="a" style="left:40px;top:878px" width="1000" height="166" viewBox="0 0 1000 166" font-family="DM Sans" font-weight="700" text-anchor="middle">
<rect x="0" y="30" width="260" height="106" rx="16" fill="#3a3f45"/><text x="130" y="77" font-size="27" fill="#fff">Titreşim sensörü</text><text x="130" y="111" font-size="22" fill="#ffb21c">AC veya 4–20 mA</text>
<path d="M272 83 H340 M326 70 L342 83 L326 96" stroke="#ffb21c" stroke-width="6" fill="none"/>
<rect x="352" y="72" width="296" height="24" fill="#8c9298"/>
<rect x="400" y="4" width="200" height="158" rx="10" fill="#e9e6df"/>
<g fill="#6d737a"><circle cx="430" cy="20" r="7"/><circle cx="465" cy="20" r="7"/><circle cx="500" cy="20" r="7"/><circle cx="430" cy="146" r="7"/><circle cx="465" cy="146" r="7"/><circle cx="500" cy="146" r="7"/></g>
<text x="500" y="82" font-size="34" fill="#24272b" font-family="Archivo Black" font-weight="400">HS-429</text>
<circle cx="452" cy="111" r="9" fill="#e9a100"/><text x="488" y="118" font-size="17" fill="#24272b">alarm</text><circle cx="535" cy="111" r="9" fill="#c43522"/><text x="563" y="118" font-size="17" fill="#24272b">trip</text>
<path d="M660 83 H728 M714 70 L730 83 L714 96" stroke="#ffb21c" stroke-width="6" fill="none"/>
<rect x="740" y="30" width="260" height="106" rx="16" fill="#3a3f45"/><text x="870" y="77" font-size="27" fill="#fff">Kontrol sistemi</text><text x="870" y="111" font-size="22" fill="#ffb21c">4–20 mA çıkış</text>
</svg>
<div class="a f" style="left:40px"><b>4–20 mA</b><span>kontrol sistemine<br>analog çıkış</span></div>
<div class="a f" style="left:383px"><b>Trip + Alarm</b><span>ayarlanabilir<br>gecikmeli</span></div>
<div class="a f" style="left:726px"><b>DIN ray</b><span>AC ve 4–20 mA<br>sensörlerle çalışır</span></div>
<div class="a foot"><span>aryaautomation.com</span><span>info@aryaautomation.com</span><span>+90 552 207 53 54</span></div>'''
(r/'din429.html').write_text(html)
out=r.parent/'tr/tr-hs429-2026-12-17.jpg'
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
    pg.goto((r/'din429.html').as_uri());pg.evaluate('document.fonts.ready');pg.wait_for_timeout(500)
    pg.screenshot(path=str(out),type='jpeg',quality=92);b.close()
