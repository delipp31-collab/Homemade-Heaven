import streamlit as st
from images import IMAGES

st.set_page_config(page_title="Homemade Heaven | Chocolates", page_icon="🍫", layout="wide")

# Make the website fill the whole screen
st.markdown("""
<style>
 header[data-testid="stHeader"], footer {display:none}
 .block-container, [data-testid="stMainBlockContainer"] {padding:0 !important; max-width:100% !important}
 [data-testid="stVerticalBlock"] {gap:0}
 iframe {height:100vh !important; height:100dvh !important; width:100% !important; display:block}
</style>
""", unsafe_allow_html=True)

# Website design (prices, phone number and text can be edited here)
PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Homemade Heaven chocolates</title>
<meta name="claude:search" content="Shop page for Homemade Heaven handmade chocolates. Pick dark, milk or white chocolate packs, build an order and send it on WhatsApp.">
<link href="https://fonts.googleapis.com/css2?family=Lobster+Two:wght@700&family=Nunito:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{--cocoa:#2b1409;--milk:#8a4f2a;--white:#fbecc9;--ribbon:#b5122e;--gold:#eab54a;--pista:#cfe3a8}
*{box-sizing:border-box;margin:0}html{scroll-behavior:smooth}
body{background:var(--white);color:var(--cocoa);font:16px/1.5 Nunito,system-ui,sans-serif;padding-bottom:96px}
h1,h2,h3{font-family:'Lobster Two',Georgia,cursive;line-height:1.1}h2{font-size:2.1rem;margin-bottom:8px}
.wrap{max-width:960px;margin:auto;padding:44px 18px}
a,button,input{font:inherit}button{cursor:pointer}:focus-visible{outline:3px solid var(--ribbon);outline-offset:2px}
.btn{display:inline-block;border:0;border-radius:999px;padding:12px 22px;font-weight:800;text-decoration:none;background:var(--ribbon);color:#fff}
.add{border:2px solid var(--cocoa);background:#fff8e6;color:var(--cocoa);border-radius:10px;padding:8px 14px;font-weight:800;min-width:92px}
.add.on{background:var(--cocoa);color:var(--white)}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
.poster{display:block;width:100%;max-width:420px;margin:0 auto 14px;padding:8px;background:#fff;border:0;border-radius:6px;box-shadow:0 10px 24px #0005;transform:rotate(-2deg);transition:transform .25s}
.poster.r{transform:rotate(2deg)}.poster:hover{transform:none}.poster img{display:block;width:100%}
.float{position:absolute;width:92px;height:92px;border-radius:50%;border:3px solid var(--gold);animation:bob 5s ease-in-out infinite}
@keyframes bob{50%{translate:0 12px}}@media(max-width:700px){.float{display:none}}
#zoom{position:fixed;inset:0;margin:auto;border:0;background:none;padding:0;max-width:96vw;max-height:94vh}#zoom::backdrop{background:#000d}#zoom img{display:block;max-width:96vw;max-height:94vh}
</style></head><body>

<style>
header{background:var(--cocoa);color:var(--white);text-align:center;position:relative;padding:28px 18px 34px}
header img{width:190px;height:190px;border-radius:50%;border:4px solid var(--gold)}
header h1{font-size:clamp(3rem,12vw,5.6rem);color:var(--gold);margin:10px 0 4px}
header p{font-size:1.15rem;margin-bottom:20px}
header .btn+.btn{background:transparent;border:2px solid var(--gold);margin-top:8px}
.drip{display:block;width:100%;height:56px;fill:var(--cocoa);margin-bottom:-20px}
</style>
<header><img class="float" style="left:8%;top:60px" src="__dark__" alt=""><img class="float" style="right:8%;top:130px;animation-delay:-2s" src="__milk__" alt=""><img class="float" style="left:16%;top:250px;animation-delay:-3.5s" src="__white__" alt=""><img src="__logo__" alt="Homemade Heaven logo: two little chefs with a basket of chocolates">
<h1>Homemade Heaven</h1><p>Handmade chocolates, made with love. Shipping available.</p>
<a class="btn" href="#menu">Choose chocolates</a> <a class="btn" href="#gifts">Plan return gifts</a></header>
<svg class="drip" viewBox="0 0 600 56" preserveAspectRatio="none" aria-hidden="true"><path d="M0 0H600V10C580 10 578 40 562 40S548 10 520 10 500 56 482 56 468 12 430 12 410 30 394 30 380 8 340 8 322 48 304 48 290 12 250 12 232 34 216 34 200 8 160 8 146 52 128 52 112 14 80 14 62 38 46 38 30 10 0 10Z"/></svg>

<style>
#menu .tabs{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:18px 0}
.tab{border:0;background:none;font-weight:800;color:var(--cocoa);padding:6px}
.tab img{display:block;width:100%;max-width:180px;aspect-ratio:1;border-radius:50%;margin:0 auto 6px;border:5px solid transparent;transition:border-color .2s,transform .2s}
.tab[aria-selected=true] img{border-color:var(--ribbon);transform:scale(1.04)}
.bar{border-radius:18px;padding:14px;background:var(--cocoa);transition:background .3s}
.bar h3{color:#fff;font-size:1.7rem;margin:2px 6px 10px}
.squares{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}
.sq{background:#fff8e6;border-radius:10px;padding:14px 10px;text-align:center;box-shadow:inset 0 -4px 0 #e5cf9d}
.sq b{display:block;font-size:1.7rem}.sq span{display:block;font-weight:600;margin-bottom:8px}
@media(min-width:700px){.squares{grid-template-columns:repeat(4,1fr)}}
.tri{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;background:var(--gold);border-radius:14px;padding:16px;margin-top:14px}
.tri h3{font-size:1.6rem}
</style>
<section class="wrap" id="menu"><h2>Pick your chocolate</h2><p>Every price here is for a 250 g pack.</p>
<div class="tabs" role="tablist">
<button class="tab" role="tab" data-k="Dark" aria-selected="true"><img src="__dark__" alt="">Dark<br><small>Rich &amp; bold</small></button>
<button class="tab" role="tab" data-k="Milk" aria-selected="false"><img src="__milk__" alt="">Milk<br><small>Smooth &amp; creamy</small></button>
<button class="tab" role="tab" data-k="White" aria-selected="false"><img src="__white__" alt="">White<br><small>Sweet &amp; silky</small></button></div>
<div class="bar" id="bar"><h3 id="barName">Dark chocolates</h3><div class="squares" id="squares"></div></div>
<div class="tri"><div><h3>Tri-Choco Nuts, ₹249</h3><p>Cashew, almond and pista in dark, milk and white. 250 g.</p></div><button class="add" data-id="Tri-Choco Nuts 250 g" data-p="249">Add</button></div>
<div style="margin-top:32px"><button class="poster " aria-label="Enlarge Full price list poster"><img src="__prices__" alt="Full price list poster"></button><p style="text-align:center">Tap the price card to see it full size.</p></div></section>

<style>
.offers{background:var(--ribbon);color:#fff}
.tags{display:grid;gap:18px;margin-top:18px}@media(min-width:700px){.tags{grid-template-columns:1fr 1fr}}
.tag{background:#fff8e6;color:var(--cocoa);border-radius:16px;padding:18px;border-top:10px solid var(--gold)}
.row{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:10px 0;border-bottom:1px dashed #c9a96a}
.row b{margin-left:auto;font-size:1.25rem}
</style>
<section class="offers"><div class="wrap"><h2>Offers running now</h2>
<div class="tags">
<div class="tag" id="xmas"><button class="poster " aria-label="Enlarge Christmas and New Year offer poster"><img src="__xmas__" alt="Christmas and New Year offer poster"></button><h3>Christmas &amp; New Year</h3><p>1 kg packs</p>
<div class="row">Dark <b>₹580</b><button class="add" data-id="New Year offer: Dark 1 kg" data-p="580">Add</button></div>
<div class="row">Milk <b>₹600</b><button class="add" data-id="New Year offer: Milk 1 kg" data-p="600">Add</button></div>
<div class="row">White <b>₹620</b><button class="add" data-id="New Year offer: White 1 kg" data-p="620">Add</button></div></div>
<div class="tag"><button class="poster r" aria-label="Enlarge Free water bottle offer poster"><img src="__bottle__" alt="Free water bottle offer poster"></button><h3>Free 500 ml water bottle</h3><p>With each of these ¼ kg packs</p>
<div class="row">Dark <b>₹209</b><button class="add" data-id="Bottle offer: Dark 250 g" data-p="209">Add</button></div>
<div class="row">Milk <b>₹214</b><button class="add" data-id="Bottle offer: Milk 250 g" data-p="214">Add</button></div>
<div class="row">White <b>₹219</b><button class="add" data-id="Bottle offer: White 250 g" data-p="219">Add</button></div></div>
</div></div></section>

<style>
#gifts{display:grid;gap:22px}@media(min-width:700px){#gifts{grid-template-columns:1fr 1fr}}
.box{border-radius:18px;padding:22px;background:var(--pista)}.box.g{background:var(--gold)}
.box ul{padding-left:20px;margin:10px 0 16px}
.count{display:flex;gap:10px;align-items:center;margin-bottom:14px;flex-wrap:wrap}
.count input{width:100px;padding:8px;border-radius:10px;border:2px solid var(--cocoa)}
</style>
<section class="wrap" id="gifts">
<div class="box"><button class="poster " aria-label="Enlarge Birthday return gift combos poster"><img src="__birthday__" alt="Birthday return gift combos poster"></button><h2>Birthday return gifts</h2><p>Each combo has:</p><ul><li>Homemade chocolate</li><li>A small toy</li><li>Stationery items</li><li>Attractive gift packaging</li></ul>
<label class="count">How many children? <input id="kids" type="number" min="1" value="20" inputmode="numeric"></label>
<a class="btn" id="combo" target="_blank" rel="noopener">Ask for photos and price</a></div>
<div class="box g"><h2>Custom gift boxes</h2><p>Mix all three chocolates in one ribbon-wrapped box. Tell us the occasion and we will send the price.</p><br>
<a class="btn" target="_blank" rel="noopener" href="https://wa.me/917823970261?text=Hi%20Homemade%20Heaven!%20I%20would%20like%20the%20price%20of%20a%20custom%20gift%20box.">Ask for a gift box price</a></div></section>

<style>
footer{background:var(--cocoa);color:var(--white);text-align:center;padding:36px 18px}footer a{color:var(--gold)}
#dock{position:fixed;left:10px;right:10px;bottom:10px;max-width:640px;margin:auto;background:#fff;border:2px solid var(--cocoa);border-radius:20px;box-shadow:0 8px 28px #0006;padding:12px 14px;max-height:80vh;overflow:auto}
#dockHead{display:flex;justify-content:space-between;align-items:center;gap:10px}
#toggle{background:none;border:0;font-weight:800;text-align:left;color:var(--cocoa)}
#sheet{display:none}#dock.open #sheet{display:block}
.line{display:flex;align-items:center;gap:8px;padding:8px 0;border-bottom:1px solid #eee}.line span{flex:1}
.line button{width:34px;height:34px;border-radius:50%;border:2px solid var(--cocoa);background:#fff;color:var(--cocoa);font-weight:800}
#sheet input{width:100%;padding:10px;margin-top:8px;border:2px solid #c9a96a;border-radius:10px}
#send{background:#0f7a3a;white-space:nowrap}
#dock{bottom:56px}#send{padding:11px 16px}#toggle{border:2px solid var(--cocoa);border-radius:999px;padding:9px 12px;white-space:nowrap}
#sum{display:flex;justify-content:space-between;align-items:center;padding:12px 0;font-size:1.2rem}
#clear{background:none;border:0;color:var(--ribbon);text-decoration:underline;font-size:1rem}
[hidden]{display:none!important}
.step{display:inline-flex;align-items:center;justify-content:center;gap:4px;background:var(--cocoa);color:var(--white);border-radius:10px;padding:5px}
.step button{width:32px;height:32px;padding:0;flex:none;border:0;border-radius:8px;background:#fff8e6;color:var(--cocoa);font-weight:800}
.step b{min-width:26px;text-align:center;font-size:1rem!important;margin:0!important;display:inline-block!important}
.row .step{margin-left:0}
</style>
<footer><h2>Make every moment sweeter</h2>
<p>WhatsApp <a href="https://wa.me/917823970261" target="_blank" rel="noopener">7823970261</a><br>
Instagram <a href="https://instagram.com/homemadeheaven_0129" target="_blank" rel="noopener">@homemadeheaven_0129</a><br>
Email <a href="mailto:healthychocos.home@gmail.com">healthychocos.home@gmail.com</a></p></footer>

<div id="dock"><div id="dockHead"><button id="toggle" aria-expanded="false">🛒 View cart (0)</button><a class="btn" id="send" target="_blank" rel="noopener">Chat with us</a></div>
<div id="sheet"><h3>Your cart</h3><div id="lines"></div><div id="sum"><b id="total"></b><button id="clear">Clear cart</button></div><input id="name" placeholder="Your name (optional)"><input id="city" placeholder="Delivery city or gift note (optional)"><p><small>Shipping is extra where applicable.</small></p></div></div>

<dialog id="zoom"><img alt="Poster, tap to close"></dialog>
<script>
const $=i=>document.getElementById(i),WA='https://wa.me/917823970261?text=';
const prices={Dark:[149,159,169,179],Milk:[154,164,174,184],White:[159,169,179,189]},nuts=['Plain','Cashew','Almond','Pista'],bg={Dark:'#2b1409',Milk:'#8a4f2a',White:'#b98f4e'};
let cart={},kind='Dark';try{localStorage.removeItem('hhCart')}catch(e){}
function squares(){$('squares').innerHTML=nuts.map((n,i)=>`<div class="sq"><span>${n}</span><b>₹${prices[kind][i]}</b><button class="add" data-id="${kind} ${n} 250 g" data-p="${prices[kind][i]}">Add</button></div>`).join('');$('barName').textContent=kind+' chocolates';$('bar').style.background=bg[kind]}
function draw(){
 const ids=Object.keys(cart);let total=0,n=0;
 $('lines').innerHTML=ids.map(id=>{const c=cart[id];total+=c.p*c.q;n+=c.q;return `<div class="line"><span>${id}<br><b>₹${c.p*c.q}</b></span><button data-d="-1" data-k="${id}" aria-label="One less">−</button>${c.q}<button data-d="1" data-k="${id}" aria-label="One more">+</button></div>`}).join('')||'<p>Your cart is empty. Tap Add on any chocolate.</p>';
 $('toggle').textContent=$('dock').classList.contains('open')?'✕ Close cart':`🛒 View cart (${n})`;
 $('total').textContent=`Total: ₹${total}`;$('clear').hidden=!n;
 let m='Hi Homemade Heaven! ';
 if(n){m+="I'd like to order:\n"+ids.map(id=>`- ${id} x${cart[id].q} = ₹${cart[id].p*cart[id].q}`).join('\n')+`\nTotal: ₹${total}`;if($('name').value)m+='\nName: '+$('name').value;if($('city').value)m+='\nCity/Note: '+$('city').value}
 $('send').href=WA+encodeURIComponent(m);$('send').textContent=n?'Order now':'Chat with us';
 document.querySelectorAll('.add').forEach(b=>{const id=b.dataset.id,c=cart[id];let s=b.nextElementSibling;
  if(!s||!s.classList.contains('step')){s=document.createElement('span');s.className='step';b.after(s)}
  b.hidden=!!c;s.hidden=!c;
  s.innerHTML=c?`<button data-d="-1" data-k="${id}" aria-label="One less">−</button><b>${c.q}</b><button data-d="1" data-k="${id}" aria-label="One more">+</button>`:''});
 $('combo').href=WA+encodeURIComponent(`Hi Homemade Heaven! Please share photos and price for birthday return gift combos for ${$('kids').value||'some'} children.`);
}
document.addEventListener('click',e=>{const z=$('zoom');if(z.open){z.close();return}
 const a=e.target.closest('a[href^="#"]');if(a){e.preventDefault();document.querySelector(a.getAttribute('href')).scrollIntoView();return}
 const b=e.target.closest('button');if(!b)return;
 if(b.classList.contains('poster')){z.querySelector('img').src=b.querySelector('img').src;z.showModal();return}
 if(b.classList.contains('add')){const id=b.dataset.id;cart[id]=cart[id]||{p:+b.dataset.p,q:0};cart[id].q++}
 else if(b.dataset.d){const c=cart[b.dataset.k];c.q+=+b.dataset.d;if(c.q<1)delete cart[b.dataset.k]}
 else if(b.classList.contains('tab')){kind=b.dataset.k;document.querySelectorAll('.tab').forEach(t=>t.setAttribute('aria-selected',t===b));squares()}
 else if(b.id==='clear')cart={};
 else if(b.id==='toggle')b.setAttribute('aria-expanded',$('dock').classList.toggle('open'));
 draw()});
['name','city','kids'].forEach(i=>$(i).addEventListener('input',draw));
squares();draw();
</script></body></html>"""

for name, data in IMAGES.items():
    PAGE = PAGE.replace(f"__{name}__", data)

st.iframe(PAGE, height=800)
