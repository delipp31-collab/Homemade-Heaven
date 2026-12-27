import streamlit as st
from urllib.parse import quote

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Homemade Heaven | Artisanal Chocolates",
    page_icon="🍫",
    layout="wide",
)

WHATSAPP_NUMBER = "917823970261"
DISPLAY_PHONE = "7823970261"
INSTAGRAM_HANDLE = "homemadeheaven_0129"
EMAIL = "healthychocos.home@gmail.com"

def wa_link(message: str) -> str:
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(message)}"

# ---------------- CUSTOM STYLING ----------------
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #1b0f0a 0%, #2a160d 50%, #1b0f0a 100%);
        color: #fff6e9;
    }
    .hero {
        background: radial-gradient(circle at top, #5c2d16 0%, #261209 75%);
        border: 2px solid #d4af37;
        border-radius: 20px;
        padding: 40px 25px;
        text-align: center;
        margin-bottom: 24px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.45);
    }
    .hero h1 {
        color: #ffd76a;
        font-size: 3rem;
        margin-bottom: 6px;
        font-family: Georgia, serif;
    }
    .hero p {
        color: #f5e1c8;
        font-size: 1.15rem;
        margin: 4px 0;
    }
    .badge {
        display: inline-block;
        background: #b71c1c;
        color: #fff;
        padding: 6px 14px;
        border-radius: 999px;
        font-weight: 700;
        font-size: 0.9rem;
        margin: 8px 6px 0 6px;
    }
    .badge-gold {
        background: #d4af37;
        color: #1b0f0a;
    }
    .card {
        background: rgba(255, 246, 233, 0.06);
        border: 1px solid rgba(212, 175, 55, 0.45);
        border-radius: 16px;
        padding: 20px;
        margin-bottom: 16px;
        height: 100%;
    }
    .card h3 {
        color: #ffd76a;
        margin-top: 0;
    }
    .price-big {
        font-size: 2rem;
        font-weight: 800;
        color: #ffcf56;
        margin: 8px 0;
    }
    .section-title {
        color: #ffd76a;
        font-family: Georgia, serif;
        border-bottom: 2px solid rgba(212, 175, 55, 0.4);
        padding-bottom: 6px;
        margin: 28px 0 16px 0;
    }
    .cta-btn {
        display: inline-block;
        background: #25D366;
        color: #0b2214 !important;
        text-decoration: none;
        font-weight: 700;
        padding: 12px 22px;
        border-radius: 10px;
        margin-top: 10px;
    }
    .ig-btn {
        display: inline-block;
        background: linear-gradient(45deg, #f09433, #dc2743, #bc1888);
        color: #fff !important;
        text-decoration: none;
        font-weight: 700;
        padding: 12px 22px;
        border-radius: 10px;
        margin-top: 10px;
    }
    .small-note {
        color: #e6cbb0;
        font-size: 0.92rem;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HERO ----------------
st.markdown(f"""
<div class="hero">
    <h1>🍫 Homemade Heaven</h1>
    <p><em>Made With Love · Make Every Celebration Sweeter</em></p>
    <div>
        <span class="badge">🚚 Shipping Available</span>
        <span class="badge badge-gold">🎁 FREE 500 ML Water Bottle Offer</span>
        <span class="badge">🎄 Christmas &amp; New Year 1 KG Offer</span>
    </div>
    <br>
    <a class="cta-btn" href="{wa_link('Hi Homemade Heaven! I would like to place a chocolate order.')}" target="_blank">
        💬 Order on WhatsApp ({DISPLAY_PHONE})
    </a>
    &nbsp;&nbsp;
    <a class="ig-btn" href="https://instagram.com/{INSTAGRAM_HANDLE}" target="_blank">
        📸 @{INSTAGRAM_HANDLE}
    </a>
</div>
""", unsafe_allow_html=True)

# ---------------- SPECIAL OFFERS ----------------
st.markdown("<h2 class='section-title'>✨ Special Offers</h2>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="card">
        <h3>🎁 Sweet Celebration Offer (1/4 KG)</h3>
        <p class="small-note">Includes a <strong>FREE 500 ML Water Bottle</strong> with every pack!</p>
        <ul>
            <li><strong>Dark Chocolate (1/4 kg):</strong> ₹209</li>
            <li><strong>Milk Chocolate (1/4 kg):</strong> ₹214</li>
            <li><strong>White Chocolate (1/4 kg):</strong> ₹219</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h3>🎄 Christmas &amp; New Year Offer (1 KG)</h3>
        <p class="small-note">All prices below are for <strong>1 kg</strong> packs.</p>
        <ul>
            <li><strong>Dark Chocolate (1 kg):</strong> ₹580</li>
            <li><strong>Milk Chocolate (1 kg):</strong> ₹600</li>
            <li><strong>White Chocolate (1 kg):</strong> ₹620</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# ---------------- FULL PRICE LIST ----------------
st.markdown("<h2 class='section-title'>📋 Regular Chocolate Price List (250 g)</h2>", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="card">
        <h3>Dark Chocolates</h3>
        <p class="small-note"><em>RICH &amp; BOLD</em></p>
        <ul>
            <li>Plain Chocolate — <strong>₹149</strong> / 250 g</li>
            <li>Cashew Chocolate — <strong>₹159</strong> / 250 g</li>
            <li>Almond Chocolate — <strong>₹169</strong> / 250 g</li>
            <li>Pista Chocolate — <strong>₹179</strong> / 250 g</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="card">
        <h3>Milk Chocolates</h3>
        <p class="small-note"><em>SMOOTH &amp; CREAMY</em></p>
        <ul>
            <li>Plain Chocolate — <strong>₹154</strong> / 250 g</li>
            <li>Cashew Chocolate — <strong>₹164</strong> / 250 g</li>
            <li>Almond Chocolate — <strong>₹174</strong> / 250 g</li>
            <li>Pista Chocolate — <strong>₹184</strong> / 250 g</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="card">
        <h3>White Chocolates</h3>
        <p class="small-note"><em>SWEET &amp; SILKY</em></p>
        <ul>
            <li>Plain Chocolate — <strong>₹159</strong> / 250 g</li>
            <li>Cashew Chocolate — <strong>₹169</strong> / 250 g</li>
            <li>Almond Chocolate — <strong>₹179</strong> / 250 g</li>
            <li>Pista Chocolate — <strong>₹189</strong> / 250 g</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

s1, s2 = st.columns(2)
with s1:
    st.markdown("""
    <div class="card">
        <h3>🥜 Tri-Choco Nuts</h3>
        <p class="small-note">Cashew · Almond · Pista | Dark · Milk · White</p>
        <div class="price-big">₹249 <span style="font-size:1rem;">/ 250 g</span></div>
    </div>
    """, unsafe_allow_html=True)

with s2:
    st.markdown(f"""
    <div class="card">
        <h3>🎀 Custom Gift Boxes</h3>
        <p class="small-note">Mix all 3 chocolates · Ribbon wrapped</p>
        <div class="price-big">Ask for Price</div>
        <a class="cta-btn" href="{wa_link('Hi! I would like price details for Custom Gift Boxes.')}" target="_blank">
            Ask on WhatsApp
        </a>
    </div>
    """, unsafe_allow_html=True)

# ---------------- BIRTHDAY RETURN GIFT COMBOS ----------------
st.markdown("<h2 class='section-title'>🎉 Birthday Return Gift Combos</h2>", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <h3>Let's make little celebrations sweeter!</h3>
    <p><strong>Our Combo Includes:</strong></p>
    <ul>
        <li>🍫 Homemade Chocolate</li>
        <li>🚗 Small Toy</li>
        <li>✏️ Stationery Items</li>
        <li>🎁 Attractive Gift Packaging</li>
    </ul>
    <p class="small-note">
        ✅ Attractive &amp; Affordable &nbsp;|&nbsp;
        ✅ Perfect for Return Gifts &nbsp;|&nbsp;
        ✅ Make Your Events Memorable &nbsp;|&nbsp;
        🚚 Shipping Available
    </p>
    <a class="cta-btn" href="{wa_link('Hi Homemade Heaven! Can you share product photos and price details for Birthday Return Gift Combos?')}" target="_blank">
        📩 Get Combo Photos &amp; Price Details
    </a>
</div>
""", unsafe_allow_html=True)

# ---------------- INTERACTIVE ORDER BUILDER ----------------
st.markdown("<h2 class='section-title'>🛒 Quick Order Builder</h2>", unsafe_allow_html=True)

CATALOG = {
    "Offer (1/4 kg + FREE Bottle) - Dark Chocolate": 209,
    "Offer (1/4 kg + FREE Bottle) - Milk Chocolate": 214,
    "Offer (1/4 kg + FREE Bottle) - White Chocolate": 219,
    "Xmas/New Year (1 kg) - Dark Chocolate": 580,
    "Xmas/New Year (1 kg) - Milk Chocolate": 600,
    "Xmas/New Year (1 kg) - White Chocolate": 620,
    "Dark - Plain (250 g)": 149,
    "Dark - Cashew (250 g)": 159,
    "Dark - Almond (250 g)": 169,
    "Dark - Pista (250 g)": 179,
    "Milk - Plain (250 g)": 154,
    "Milk - Cashew (250 g)": 164,
    "Milk - Almond (250 g)": 174,
    "Milk - Pista (250 g)": 184,
    "White - Plain (250 g)": 159,
    "White - Cashew (250 g)": 169,
    "White - Almond (250 g)": 179,
    "White - Pista (250 g)": 189,
    "Tri-Choco Nuts (250 g)": 249,
}

with st.container():
    selected = st.multiselect(
        "Choose your chocolates:",
        options=list(CATALOG.keys()),
        placeholder="Select one or more items...",
    )

    order_lines = []
    total = 0

    if selected:
        for item in selected:
            qty = st.number_input(
                f"Quantity — {item} (₹{CATALOG[item]} each)",
                min_value=1,
                max_value=50,
                value=1,
                key=item,
            )
            subtotal = CATALOG[item] * qty
            total += subtotal
            order_lines.append(f"- {item} x{qty} = ₹{subtotal}")

        cust_name = st.text_input("Your Name (optional)")
        cust_note = st.text_input("Delivery City / Gift Note (optional)")

        msg_parts = ["Hi Homemade Heaven! I'd like to order:"] + order_lines + [f"\nTotal: ₹{total}"]
        if cust_name:
            msg_parts.append(f"Name: {cust_name}")
        if cust_note:
            msg_parts.append(f"Note/City: {cust_note}")

        order_msg = "\n".join(msg_parts)

        st.success(f"**Estimated Total: ₹{total}** (plus shipping if applicable)")
        st.markdown(
            f'<a class="cta-btn" href="{wa_link(order_msg)}" target="_blank">✅ Send Order on WhatsApp</a>',
            unsafe_allow_html=True,
        )

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(f"""
<div style="text-align:center; color:#e6cbb0;">
    <strong>Homemade Heaven</strong> · Made With Love<br>
    📞 WhatsApp: <a href="{wa_link('Hi Homemade Heaven!')}" style="color:#ffd76a;">{DISPLAY_PHONE}</a> &nbsp;|&nbsp;
    📸 Instagram: <a href="https://instagram.com/{INSTAGRAM_HANDLE}" style="color:#ffd76a;">@{INSTAGRAM_HANDLE}</a> &nbsp;|&nbsp;
    ✉️ Email: <a href="mailto:{EMAIL}" style="color:#ffd76a;">{EMAIL}</a>
</div>
""", unsafe_allow_html=True)
