import streamlit as st
import streamlit.components.v1 as components
import base64

st.set_page_config(page_title="Eluonilus | Green Energy. Circular Solutions.",
                    page_icon="🌿", layout="wide")

# ---------------------------------------------------------------------------
# FORMSUBMIT TARGET — replace with the real inbox that should receive leads
# ---------------------------------------------------------------------------
FORMSUBMIT_EMAIL = "info@eluonilus.org"

# ---------------------------------------------------------------------------
# PAGE ROUTER — session_state is authoritative; query params just seed it
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# PAGE ROUTER — session_state controls navigation
# ---------------------------------------------------------------------------

VALID_PAGES = {
    "home",
    "solutions",
    "industries",
    "projects",
    "insights",
    "about",
    "contact"
}

if "page" not in st.session_state:
    st.session_state.page = "home"

PAGE = st.session_state.page if st.session_state.page in VALID_PAGES else "home"

# ---------------------------------------------------------------------------
# LOAD HERO BACKGROUND SVG AS BASE64 (so it embeds with zero external hosting)
# ---------------------------------------------------------------------------
HERO_SVG = """<svg viewBox="0 0 1430 460" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#eaf4fb"/>
      <stop offset="55%" stop-color="#eef8ee"/>
      <stop offset="100%" stop-color="#eafbe9"/>
    </linearGradient>
    <linearGradient id="hill1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#8fd18a"/>
      <stop offset="100%" stop-color="#5fb662"/>
    </linearGradient>
    <linearGradient id="hill2" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6fc06e"/>
      <stop offset="100%" stop-color="#3f9d4c"/>
    </linearGradient>
    <linearGradient id="panel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#274b7a"/>
      <stop offset="100%" stop-color="#1a3358"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="1430" height="460" fill="url(#sky)"/>
  <g opacity="0.35" fill="#a9c6dd">
    <rect x="600" y="150" width="40" height="180"/>
    <rect x="650" y="110" width="55" height="220"/>
    <rect x="715" y="170" width="35" height="160"/>
    <rect x="760" y="130" width="45" height="200"/>
    <rect x="815" y="180" width="30" height="150"/>
    <rect x="855" y="100" width="50" height="230"/>
  </g>
  <path d="M0,300 Q200,240 400,290 T800,270 T1200,300 T1430,280 L1430,460 L0,460 Z" fill="#cfe6ef" opacity="0.5"/>
  <path d="M0,330 Q250,260 550,310 T1000,300 T1430,320 L1430,460 L0,460 Z" fill="url(#hill1)"/>
  <path d="M0,380 Q300,320 650,360 T1150,350 T1430,370 L1430,460 L0,460 Z" fill="url(#hill2)"/>
  <g>
    <circle cx="620" cy="300" r="34" fill="#3f9d4c"/>
    <circle cx="655" cy="315" r="26" fill="#4fae5a"/>
    <rect x="616" y="325" width="8" height="20" fill="#5b3a20"/>
    <circle cx="580" cy="330" r="24" fill="#2e8b45"/>
    <rect x="577" y="345" width="6" height="16" fill="#5b3a20"/>
  </g>
  <g stroke="#eef3f0" stroke-width="4" fill="none">
    <line x1="1010" y1="150" x2="1000" y2="330"/>
    <g transform="translate(1010,150) rotate(20)">
      <line x1="0" y1="0" x2="0" y2="-70"/>
      <line x1="0" y1="0" x2="60" y2="20"/>
      <line x1="0" y1="0" x2="-55" y2="35"/>
    </g>
    <circle cx="1010" cy="150" r="5" fill="#eef3f0" stroke="none"/>
    <line x1="1110" y1="120" x2="1098" y2="330"/>
    <g transform="translate(1110,120) rotate(-15)">
      <line x1="0" y1="0" x2="0" y2="-75"/>
      <line x1="0" y1="0" x2="65" y2="22"/>
      <line x1="0" y1="0" x2="-60" y2="38"/>
    </g>
    <circle cx="1110" cy="120" r="5" fill="#eef3f0" stroke="none"/>
  </g>
  <g transform="translate(700,240) rotate(-8) scale(1.15)">
    <rect x="0" y="0" width="260" height="130" rx="4" fill="url(#panel)" stroke="#0f2340" stroke-width="3"/>
    <g stroke="#3a5f8f" stroke-width="2">
      <line x1="0" y1="26" x2="260" y2="26"/>
      <line x1="0" y1="52" x2="260" y2="52"/>
      <line x1="0" y1="78" x2="260" y2="78"/>
      <line x1="0" y1="104" x2="260" y2="104"/>
      <line x1="52" y1="0" x2="52" y2="130"/>
      <line x1="104" y1="0" x2="104" y2="130"/>
      <line x1="156" y1="0" x2="156" y2="130"/>
      <line x1="208" y1="0" x2="208" y2="130"/>
    </g>
    <line x1="20" y1="130" x2="0" y2="175" stroke="#333" stroke-width="6"/>
    <line x1="240" y1="130" x2="260" y2="175" stroke="#333" stroke-width="6"/>
  </g>
  <g transform="translate(1010,275)">
    <rect x="0" y="0" width="150" height="95" rx="6" fill="#f4f6f8" stroke="#c9d3da" stroke-width="3"/>
    <rect x="10" y="12" width="55" height="70" rx="3" fill="#e3e8ec"/>
    <rect x="85" y="12" width="55" height="70" rx="3" fill="#e3e8ec"/>
    <path d="M112 25 L100 55 L112 55 L100 82 L128 48 L114 48 Z" fill="#3aa15d"/>
  </g>
  <g transform="translate(1290,190)">
    <circle cx="0" cy="0" r="95" fill="white" opacity="0.6"/>
    <path d="M -70 -25 A 78 78 0 0 1 25 -70" stroke="#3aa15d" stroke-width="16" fill="none" stroke-linecap="round"/>
    <path d="M 30 -68 A 78 78 0 0 1 68 35" stroke="#1f8fd6" stroke-width="16" fill="none" stroke-linecap="round"/>
    <path d="M 62 45 A 78 78 0 0 1 -60 68" stroke="#f6941e" stroke-width="16" fill="none" stroke-linecap="round"/>
    <path d="M22 -78 l16 10 l-8 16 z" fill="#3aa15d"/>
    <path d="M78 30 l4 18 l-18 -2 z" fill="#1f8fd6"/>
    <path d="M-66 62 l-16 -8 l14 -12 z" fill="#f6941e"/>
    <path d="M-10 -20 Q0 -45 20 -50 Q10 -25 -10 -20 Z" fill="#2e8b45"/>
    <path d="M10 -20 Q30 -30 35 -8 Q15 -5 10 -20 Z" fill="#3aa15d"/>
    <rect x="-3" y="-20" width="6" height="35" fill="#2e8b45"/>
  </g>
  <g fill="#4fae5a" opacity="0.85">
    <ellipse cx="1250" cy="400" rx="18" ry="8" transform="rotate(-20 1250 400)"/>
    <ellipse cx="1290" cy="415" rx="22" ry="9" transform="rotate(10 1290 415)"/>
    <ellipse cx="1340" cy="395" rx="16" ry="7" transform="rotate(-30 1340 395)"/>
  </g>
  <g fill="white" opacity="0.7">
    <circle cx="900" cy="90" r="3"/>
    <circle cx="960" cy="60" r="2"/>
    <circle cx="1180" cy="70" r="2.5"/>
    <circle cx="1370" cy="110" r="2"/>
  </g>
</svg>
"""
svg_base64 = base64.b64encode(HERO_SVG.encode("utf-8")).decode("utf-8")
hero_bg_url = f"data:image/svg+xml;base64,{svg_base64}"

# ---------------------------------------------------------------------------
# GLOBAL STYLES — hard-forced light theme
# ---------------------------------------------------------------------------
GLOBAL_CSS = """
<style>
    #MainMenu, footer, header {visibility: hidden;}

    :root, .stApp { color-scheme: light !important; }
    html, body, .stApp,
    [data-testid="stAppViewContainer"], [data-testid="stHeader"],
    [data-testid="stMain"], [data-testid="stMainBlockContainer"],
    [data-testid="stBottomBlockContainer"], [data-testid="stToolbar"],
    [data-testid="stDecoration"], [data-testid="stSidebar"],
    .main, .block-container {
        background-color: #ffffff !important;
        background-image: none !important;
    }
    .stApp, .stApp p, .stApp span, .stApp div, .stApp label,
    .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp li, .stApp a {
        color: #1a1a1a !important;
    }
    @media (prefers-color-scheme: dark) {
        html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
            background-color: #ffffff !important;
        }
        .stApp, .stApp p, .stApp span, .stApp div, .stApp label {
            color: #1a1a1a !important;
        }
    }

    .block-container {padding-top: 1rem; padding-bottom: 2rem; max-width: 1300px;}
    html, body, [class*="css"] { font-family: 'Segoe UI', Arial, sans-serif; }

    :root{
        --green: #3aa15d;
        --green-dark: #1f6b3a;
        --blue: #1f3a5f;
        --orange: #f6941e;
        --navy: #0c2a4d;
        --bg-soft: #eef7f0;
    }

    /* ---------- NAVBAR ---------- */
    .navbar-brand .logo {font-size:22px; font-weight:800; color:var(--green-dark) !important;}
    .navbar-brand .tagline {font-size:10px; color:#888 !important; letter-spacing:1px; margin-top:-4px;}

    div[data-testid="stButton"] button {
        background: none !important;
        border: none !important;
        box-shadow: none !important;
        color: #333 !important;
        font-weight: 600 !important;
        font-size: 15px !important;
        padding: 4px 2px !important;
        width: 100%;
    }
    div[data-testid="stButton"] button:hover {
        color: var(--green) !important;
    }
    div[data-testid="stButton"] button[kind="primary"] {
        background: none !important;
        color: var(--green) !important;
        border-bottom: 2px solid var(--green) !important;
        border-radius: 0 !important;
    }
    .navcta div[data-testid="stButton"] button {
        background: var(--orange) !important;
        color: white !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        padding: 10px 18px !important;
    }
    .navcta div[data-testid="stButton"] button:hover {
        color: white !important;
        opacity: 0.9;
    }

    /* ---------- HERO ---------- */
    .hero {
        background-image:
            linear-gradient(90deg, rgba(255,255,255,0.98) 0%, rgba(255,255,255,0.92) 25%, rgba(255,255,255,0.35) 42%, rgba(255,255,255,0) 52%),
            url("HERO_BG_URL_PLACEHOLDER");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        border-radius: 18px;
        padding: 70px 45px;
        margin-top: 15px;
        min-height: 420px;
        display: flex;
        align-items: center;
    }
    .hero-inner { max-width: 560px; }
    .hero h1 {
        font-size: 46px; font-weight: 800; line-height:1.15; color: var(--blue) !important; margin-bottom: 18px;
    }
    .hero h1 .green {color: var(--green) !important;}
    .hero p {font-size: 16px; color:#444 !important; max-width: 480px; margin-bottom: 24px;}
    .hero-contact {display:flex; gap:30px; margin-top:18px; font-size:14px; color:#333 !important;}

    .btn-green {
        background: var(--green); color:white !important; padding: 12px 22px; border-radius: 8px;
        font-weight:700; border:none; text-decoration:none; display:inline-block; margin-right:14px;
    }
    .btn-outline {
        background: white; color: var(--blue) !important; padding: 12px 22px; border-radius: 8px;
        font-weight:700; border:1.5px solid var(--blue); text-decoration:none; display:inline-block;
    }

    /* ---------- PAGE HEADER (for non-home pages) ---------- */
    .page-header {
        background: linear-gradient(120deg, #eef7f0 0%, #eaf4fb 100%);
        border-radius: 18px; padding: 46px 45px; margin-top: 15px; text-align:center;
    }
    .page-header h1 {font-size:36px; font-weight:800; color:var(--blue) !important; margin-bottom:10px;}
    .page-header p {font-size:16px; color:#444 !important; max-width:640px; margin:0 auto;}

    /* ---------- SECTION TITLES ---------- */
    .section-title {text-align:center; font-size: 30px; font-weight:800; color: var(--blue) !important; margin: 45px 0 25px 0;}
    .section-title .accent {color: var(--green) !important;}

    /* ---------- SOLUTION CARDS ---------- */
    .sol-card {
        border: 1px solid #eaeaea; border-radius: 14px; padding: 24px; height: 195px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.03); background:#ffffff;
    }
    .sol-icon {
        width:52px; height:52px; border-radius:50%; display:flex; align-items:center;
        justify-content:center; font-size:24px; color:white !important; margin-bottom:14px;
    }
    .sol-title {font-weight:800; font-size:17px; margin-bottom:8px;}
    .sol-text {font-size:13.5px; color:#555 !important; line-height:1.4;}
    .sol-link {font-size:13px; font-weight:700; text-decoration:none;}

    /* ---------- SOLUTIONS PAGE DETAIL ---------- */
    .detail-card {
        border: 1px solid #eaeaea; border-radius: 16px; padding: 30px 32px; margin-bottom: 22px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.03); background:#ffffff;
    }
    .detail-icon {
        width:60px; height:60px; border-radius:14px; display:flex; align-items:center;
        justify-content:center; font-size:28px; color:white !important; margin-bottom:16px;
    }
    .detail-title {font-weight:800; font-size:21px; margin-bottom:10px; color:var(--blue) !important;}
    .detail-text {font-size:14.5px; color:#555 !important; line-height:1.55; margin-bottom:14px;}
    .detail-list {margin:0; padding-left:20px; font-size:14px; color:#444 !important; line-height:1.9;}

    /* ---------- INDUSTRIES ---------- */
    .ind-icon {
        width:70px; height:70px; border-radius:50%; display:flex; align-items:center;
        justify-content:center; font-size:28px; margin: 0 auto 10px auto;
    }
    .ind-label {text-align:center; font-weight:700; color:#333 !important; font-size:14px;}
    .ind-card {
        border:1px solid #eaeaea; border-radius:14px; padding:22px; text-align:center;
        height:210px; box-shadow: 0 2px 6px rgba(0,0,0,0.03); background:#ffffff;
    }
    .ind-card .ind-text {font-size:13px; color:#555 !important; line-height:1.5; margin-top:6px;}

    /* ---------- WHY CHOOSE ---------- */
    .why-box {background: var(--bg-soft); border-radius: 14px; padding: 28px 30px;}
    .why-item {display:flex; gap:14px; margin-bottom:22px;}
    .why-icon {font-size:22px; margin-top:2px;}
    .why-title {font-weight:800; color: var(--green-dark) !important; font-size:15px; margin-bottom:4px;}
    .why-text {font-size:13px; color:#555 !important; line-height:1.4;}

    /* ---------- PROJECT CARDS ---------- */
    .project-card {
        border:1px solid #eaeaea; border-radius:14px; overflow:hidden; margin-bottom:24px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.03); background:#ffffff;
    }
    .project-banner {
        padding: 20px 26px; color:white !important; font-weight:800; font-size:17px;
    }
    .project-body {padding: 20px 26px;}
    .project-meta {font-size:12.5px; font-weight:700; letter-spacing:0.5px; color:#888 !important; margin-bottom:8px;}
    .project-stats {display:flex; gap:26px; margin-top:14px; flex-wrap:wrap;}
    .project-stat-num {font-size:22px; font-weight:800; color:var(--green-dark) !important;}
    .project-stat-label {font-size:12px; color:#666 !important;}

    /* ---------- INSIGHTS / BLOG CARDS ---------- */
    .insight-card {
        border:1px solid #eaeaea; border-radius:14px; padding:24px; margin-bottom:18px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.03); background:#ffffff;
    }
    .insight-tag {
        display:inline-block; background:var(--bg-soft); color:var(--green-dark) !important;
        font-size:11.5px; font-weight:700; padding:4px 10px; border-radius:20px; margin-bottom:10px;
    }
    .insight-date {font-size:12px; color:#999 !important; margin-bottom:6px;}
    .insight-title {font-weight:800; font-size:17px; margin-bottom:8px; color:var(--blue) !important;}
    .insight-excerpt {font-size:13.5px; color:#555 !important; line-height:1.5;}

    /* ---------- ABOUT PAGE ---------- */
    .about-stat {text-align:center; padding: 18px 10px;}
    .about-stat .num {font-size:32px; font-weight:800; color:var(--green-dark) !important;}
    .about-stat .label {font-size:13px; color:#666 !important; margin-top:4px;}
    .value-card {
        border:1px solid #eaeaea; border-radius:14px; padding:22px; text-align:center; height:170px;
        background:#ffffff; box-shadow: 0 2px 6px rgba(0,0,0,0.03);
    }
    .value-card .v-icon {font-size:26px; margin-bottom:10px;}
    .value-card .v-title {font-weight:800; font-size:15px; margin-bottom:6px; color:var(--blue) !important;}
    .value-card .v-text {font-size:12.5px; color:#555 !important; line-height:1.45;}

    /* ---------- CONTACT FORM ---------- */
    .contact-wrap {
        background:#ffffff; border:1px solid #eaeaea; border-radius:14px;
        padding: 34px 38px; margin-top: 10px; box-shadow: 0 2px 6px rgba(0,0,0,0.03);
    }

    /* ---------- CTA BAR ---------- */
    .cta-bar {
        background: linear-gradient(90deg, #1f6fb2 0%, #3aa15d 60%, #6cc24a 100%);
        border-radius: 14px; padding: 26px 35px; color:white;
        display:flex; justify-content:space-between; align-items:center; margin-top:30px;
        flex-wrap:wrap; gap:14px;
    }
    .cta-bar h3 {margin:0; font-size:20px; font-weight:800; color:white !important;}
    .cta-bar p {margin:2px 0 0 0; font-size:13.5px; opacity:0.95; color:white !important;}
    .cta-btn {
        background: var(--orange); color:white !important; padding:12px 24px; border-radius:8px;
        font-weight:700; text-decoration:none; white-space:nowrap;
    }

    /* ---------- FOOTER STRIP ---------- */
    .footer-strip {
        background: var(--navy); color:white; border-radius: 0 0 14px 14px;
        padding: 20px 35px; display:flex; justify-content:space-around; align-items:center;
        margin-top: -8px; font-size:14px; flex-wrap:wrap; gap:14px;
    }
    .footer-strip, .footer-strip div {color:white !important;}
    .footer-strip .col {display:flex; flex-direction:column; gap:6px;}
    .social {display:flex; gap:10px; margin-top:6px;}
    .social span {
        background: rgba(255,255,255,0.15); width:30px; height:30px; border-radius:50%;
        display:flex; align-items:center; justify-content:center; font-size:13px;
    }
</style>
"""

st.markdown(GLOBAL_CSS.replace("HERO_BG_URL_PLACEHOLDER", hero_bg_url), unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# NAVBAR — real Streamlit buttons drive navigation (no more dead links)
# ---------------------------------------------------------------------------
logo_col, nav_col, cta_col = st.columns([1.4, 3.2, 1.4])
# ---------------------------------------------------------------------------
# NAVIGATION FUNCTION
# ---------------------------------------------------------------------------
def go_to(page_name):
    if page_name in VALID_PAGES:
        st.session_state.page = page_name
with logo_col:
    st.markdown("""
    <div class="navbar-brand">
        <div class="logo">🍃 ELUONILUS</div>
        <div class="tagline">GREEN ENERGY. CIRCULAR SOLUTIONS.</div>
    </div>
    """, unsafe_allow_html=True)


NAV_ITEMS = [
    ("home", "Home"),
    ("solutions", "Solutions"),
    ("industries", "Industries"),
    ("projects", "Projects"),
    ("insights", "Insights"),
    ("about", "About"),
]


with nav_col:
    ncols = st.columns(len(NAV_ITEMS))

    for c, (page_id, label) in zip(ncols, NAV_ITEMS):
        with c:
            if st.button(
                label,
                key=f"nav_{page_id}",
                type="primary" if PAGE == page_id else "secondary",
                use_container_width=True
            ):
                go_to(page_id)
                st.rerun()


with cta_col:
    st.markdown('<div class="navcta">', unsafe_allow_html=True)

    if st.button(
        "✉ Get in Touch",
        key="nav_contact",
        use_container_width=True
    ):
        go_to("contact")
        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# SHARED DATA
# ---------------------------------------------------------------------------
solutions = [
    {"icon": "☀️", "color": "#3aa15d", "title": "Renewable Energy",
     "text": "Solar, hybrid and storage solutions that reduce costs and power your operations.",
     "long": "We design and install solar PV arrays, hybrid solar-plus-storage systems, and "
             "grid-tied or off-grid setups sized to your actual consumption profile. Every "
             "system is engineered to cut your energy bills while giving you resilience "
             "against grid outages and price spikes.",
     "list": ["Rooftop & ground-mount solar PV design and installation",
              "Battery storage sizing for peak-shaving and backup power",
              "Hybrid systems combining solar, storage and grid or generator input",
              "Monitoring dashboards so you can track savings in real time"]},
    {"icon": "♻️", "color": "#1f8fd6", "title": "Circular Economy",
     "text": "Transform waste into value with recycling, resource recovery and smart systems.",
     "long": "We help organizations rethink waste as a resource. From materials audits to "
             "closed-loop process redesign, our circular economy work turns disposal costs "
             "into recovered value and reduces the environmental footprint of your operations.",
     "list": ["Waste stream audits and materials flow mapping",
              "Resource recovery and recycling system design",
              "Circular process redesign to reduce virgin material use",
              "Support with local and EU circular economy compliance"]},
    {"icon": "🌱", "color": "#3aa15d", "title": "Agricultural Solutions",
     "text": "Smart, energy-efficient technologies for productive and sustainable farms.",
     "long": "Farms have unique energy and resource demands. We fit renewable power, precision "
             "monitoring, and waste-to-value systems onto working farms, so producers cut input "
             "costs, reduce emissions, and often unlock new revenue from byproducts.",
     "list": ["Solar-powered irrigation, cold storage, and processing equipment",
              "Biogas and manure-to-energy systems",
              "Precision monitoring for water and energy use",
              "Grant and subsidy guidance for agri-energy upgrades"]},
    {"icon": "👥", "color": "#f6941e", "title": "Consulting",
     "text": "Strategy, audits and advisory to accelerate your green transition and impact.",
     "long": "Not every organization needs hardware first — many need a clear roadmap. Our "
             "consulting team runs energy and sustainability audits, builds business cases for "
             "green investment, and supports funding applications and reporting.",
     "list": ["Energy and sustainability audits",
              "Business case modeling and ROI analysis for green investment",
              "Grant, subsidy, and funding application support",
              "ESG and sustainability reporting assistance"]},
]

industries = [
    ("🚜", "#e8f3e6", "Agriculture",
     "Solar irrigation, cold storage, and biogas systems that lower input costs on working farms."),
    ("🏭", "#e6eef6", "Food Processing",
     "Energy audits and renewable retrofits for plants with heavy refrigeration and process loads."),
    ("🏢", "#e6eef6", "Manufacturing",
     "On-site generation and waste recovery systems that cut both energy and disposal costs."),
    ("🏬", "#e6eef6", "Commercial Buildings",
     "Rooftop solar and storage that reduce operating costs for offices, retail, and hospitality."),
    ("🏛️", "#eef0e6", "Municipalities",
     "Public building retrofits, streetlighting upgrades, and community energy programs."),
    ("🤝", "#fbeade", "NGOs & Communities",
     "Affordable clean energy and circular projects for community organizations and cooperatives."),
]

why_items = [
    ("🌿", "Sustainable Innovation", "We deliver smart, reliable and future-ready green technologies."),
    ("🛡️", "Proven Expertise", "Our team brings deep technical and industry experience."),
    ("📈", "Cost Efficiency", "We help you reduce energy costs and improve operational efficiency."),
    ("🌍", "Positive Impact", "We create lasting environmental and social value."),
]

projects = [
    {"color": "#3aa15d", "title": "Solar + Storage Retrofit — Dairy Cooperative, Harjumaa",
     "meta": "AGRICULTURE · 2025",
     "text": "Installed a 180kW rooftop solar array with battery backup for a dairy processing "
             "cooperative, cutting grid dependency during peak milking and cooling hours.",
     "stats": [("42%", "Energy cost reduction"), ("14 mo", "Payback period"), ("180kW", "System size")]},
    {"color": "#1f8fd6", "title": "Municipal Waste-to-Resource Program — Tallinn District",
     "meta": "MUNICIPALITY · 2024",
     "text": "Designed a materials recovery and composting program for a district municipality, "
             "diverting organic and packaging waste away from landfill.",
     "stats": [("63%", "Waste diverted"), ("11", "Collection points added"), ("9 mo", "Rollout time")]},
    {"color": "#f6941e", "title": "Energy Audit & Roadmap — Regional Food Processor",
     "meta": "MANUFACTURING · 2024",
     "text": "Conducted a full energy audit of a mid-size food processing facility and delivered "
             "a phased investment roadmap covering refrigeration, lighting, and solar.",
     "stats": [("3-phase", "Investment roadmap"), ("28%", "Projected savings"), ("6 wks", "Audit duration")]},
    {"color": "#3aa15d", "title": "Community Solar Cooperative — Rural NGO Partnership",
     "meta": "NGO & COMMUNITY · 2023",
     "text": "Structured and helped fund a shared solar installation serving a rural community "
             "cooperative, lowering electricity costs for member households.",
     "stats": [("60", "Member households"), ("€9.4k/yr", "Collective savings"), ("100%", "Grant-funded")]},
]

insights = [
    {"tag": "Renewable Energy", "date": "June 2026",
     "title": "Solar Payback in the Baltics: What Changed in 2026",
     "text": "A look at how equipment costs, subsidy programs, and electricity prices have shifted "
             "solar payback periods for commercial installations across Estonia and the wider Baltic region."},
    {"tag": "Circular Economy", "date": "May 2026",
     "title": "Turning Food Processing Waste Into Revenue",
     "text": "How three of our food-sector clients redesigned their waste streams into byproduct "
             "revenue, and what it took operationally to make the switch."},
    {"tag": "Policy", "date": "April 2026",
     "title": "A Practical Guide to EU Green Transition Funding",
     "text": "Breaking down the funding mechanisms most relevant to SMEs pursuing renewable energy "
             "or circular economy upgrades, and how to build a competitive application."},
    {"tag": "Agriculture", "date": "March 2026",
     "title": "Biogas on the Farm: Is It Worth It?",
     "text": "An honest look at when manure-to-energy systems make financial sense for small and "
             "mid-size farms, and when simpler solar options are the better first step."},
]

about_stats = [("60+", "Projects delivered"), ("12", "Years combined team experience"),
               ("6", "Industries served"), ("€2M+", "Client energy savings generated")]

values = [
    ("🌿", "Sustainability First", "Every recommendation we make is measured against real environmental impact, not just cost."),
    ("🔍", "Transparency", "Clear numbers, honest timelines, and no overselling — you get the real picture."),
    ("🤝", "Partnership", "We stay involved after installation, not just through the sale."),
    ("💡", "Practical Innovation", "We favor proven, maintainable technology over flashy but fragile solutions."),
]


# ---------------------------------------------------------------------------
# PAGE RENDER FUNCTIONS
# ---------------------------------------------------------------------------
def render_hero():
    st.markdown("""
    <div class="hero">
        <div class="hero-inner">
            <h1>Powering Sustainable<br>Growth Through<br><span class="green">Green Innovation</span></h1>
            <p>We help farmers and businesses harness green energy and embrace circular
            economy solutions for a cleaner, more profitable and sustainable future.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    hcol1, hcol2, hcol3 = st.columns([1, 1, 3])
    with hcol1:
        if st.button("🌱 Explore Solutions", key="hero_solutions", use_container_width=True):
            go_to("solutions")
            st.rerun()
    with hcol2:
        if st.button("✉ Contact Us", key="hero_contact", use_container_width=True):
            go_to("contact")
            st.rerun()


def render_solutions_teaser():
    st.markdown('<div class="section-title">Our <span class="accent">Solutions</span></div>', unsafe_allow_html=True)
    cols = st.columns(4)
    for i, (c, s) in enumerate(zip(cols, solutions)):
        with c:
            st.markdown(f"""
            <div class="sol-card">
                <div class="sol-icon" style="background:{s['color']};">{s['icon']}</div>
                <div class="sol-title" style="color:{s['color']};">{s['title']}</div>
                <div class="sol-text">{s['text']}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Learn More →", key=f"sol_teaser_{i}", use_container_width=True):
                go_to("solutions")
                st.rerun()


def render_industries_and_why():
    left, right = st.columns([1.3, 1])
    with left:
        st.markdown('<div class="section-title" style="font-size:24px; text-align:left;">Industries <span class="accent">We Serve</span></div>', unsafe_allow_html=True)
        icols = st.columns(6)
        for c, (icon, bg, label, _) in zip(icols, industries):
            with c:
                st.markdown(f"""
                <div class="ind-icon" style="background:{bg};">{icon}</div>
                <div class="ind-label">{label}</div>
                """, unsafe_allow_html=True)
        st.write("")
        col_a, col_b, col_c = st.columns([1, 1, 1])
        with col_b:
            if st.button("View All Industries", key="view_all_industries", use_container_width=True):
                go_to("industries")
                st.rerun()

    with right:
        st.markdown('<div class="section-title" style="font-size:24px; text-align:left;">Why Choose <span class="accent">Eluonilus?</span></div>', unsafe_allow_html=True)
        wcols = st.columns(2)
        for i, (icon, title, text) in enumerate(why_items):
            with wcols[i % 2]:
                st.markdown(f"""
                <div class="why-box" style="min-height:130px; margin-bottom:14px;">
                    <div class="why-item">
                        <div class="why-icon">{icon}</div>
                        <div>
                            <div class="why-title">{title}</div>
                            <div class="why-text">{text}</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)


def render_page_header(title_html, subtitle):
    st.markdown(f"""
    <div class="page-header">
        <h1>{title_html}</h1>
        <p>{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)


def render_cta_bar(heading, text, button_label, target_page, key):
    st.markdown(f"""
    <div class="cta-bar">
        <div>
            <h3>{heading}</h3>
            <p>{text}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    c1, c2, c3 = st.columns([3, 1, 0.2])
    with c2:
        if st.button(button_label, key=key, use_container_width=True):
            go_to(target_page)
            st.rerun()


def render_solutions_page():
    render_page_header('Our <span style="color:var(--green);">Solutions</span>',
                        "Practical, engineered green-energy and circular-economy services — built "
                        "around your actual operations, not a one-size-fits-all package.")
    st.markdown("<br>", unsafe_allow_html=True)
    for s in solutions:
        st.markdown(f"""
        <div class="detail-card">
            <div class="detail-icon" style="background:{s['color']};">{s['icon']}</div>
            <div class="detail-title">{s['title']}</div>
            <div class="detail-text">{s['long']}</div>
            <ul class="detail-list">
                {''.join(f'<li>{item}</li>' for item in s['list'])}
            </ul>
        </div>
        """, unsafe_allow_html=True)
    render_cta_bar("🌱 Not sure which solution fits?",
                    "Tell us about your operation and we'll recommend where to start.",
                    "Talk to Us →", "contact", "cta_solutions")


def render_industries_page():
    render_page_header('Industries <span style="color:var(--green);">We Serve</span>',
                        "From working farms to municipal buildings, we adapt our approach to the "
                        "energy and resource realities of each sector.")
    st.markdown("<br>", unsafe_allow_html=True)
    icols = st.columns(3)
    for i, (icon, bg, label, desc) in enumerate(industries):
        with icols[i % 3]:
            st.markdown(f"""
            <div class="ind-card">
                <div class="ind-icon" style="background:{bg}; margin-bottom:12px;">{icon}</div>
                <div class="sol-title" style="font-size:15px;">{label}</div>
                <div class="ind-text">{desc}</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<div style='margin-bottom:20px;'></div>", unsafe_allow_html=True)
    render_cta_bar("🏭 Don't see your industry listed?",
                    "We've worked across sectors — reach out and let's discuss your situation.",
                    "Get in Touch →", "contact", "cta_industries")


def render_projects_page():
    render_page_header('Our <span style="color:var(--green);">Projects</span>',
                        "A sample of recent work across agriculture, manufacturing, municipalities, "
                        "and community energy programs.")
    st.markdown("<br>", unsafe_allow_html=True)
    for p in projects:
        stats_html = "".join(
            f'<div><div class="project-stat-num">{num}</div><div class="project-stat-label">{label}</div></div>'
            for num, label in p["stats"]
        )
        st.markdown(f"""
        <div class="project-card">
            <div class="project-banner" style="background:{p['color']};">{p['title']}</div>
            <div class="project-body">
                <div class="project-meta">{p['meta']}</div>
                <div class="detail-text" style="margin-bottom:6px;">{p['text']}</div>
                <div class="project-stats">{stats_html}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    render_cta_bar("📁 Want results like these?",
                    "Let's scope a project for your site or organization.",
                    "Start a Project →", "contact", "cta_projects")


def render_insights_page():
    render_page_header('Insights & <span style="color:var(--green);">Updates</span>',
                        "Notes from our team on renewable energy, circular economy practice, and "
                        "the funding landscape shaping the green transition.")
    st.markdown("<br>", unsafe_allow_html=True)
    for post in insights:
        st.markdown(f"""
        <div class="insight-card">
            <span class="insight-tag">{post['tag']}</span>
            <div class="insight-date">{post['date']}</div>
            <div class="insight-title">{post['title']}</div>
            <div class="insight-excerpt">{post['text']}</div>
        </div>
        """, unsafe_allow_html=True)


def render_about_page():
    render_page_header('About <span style="color:var(--green);">Eluonilus</span>',
                        "We're a green-energy and circular-economy consultancy helping farms, "
                        "businesses, and public bodies build a cleaner, more resilient future.")
    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="section-title" style="font-size:22px;">Our Story</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="detail-card">
        <div class="detail-text">
        Eluonilus was founded to close a gap we kept seeing: strong climate ambitions on one
        side, and a shortage of practical, engineered follow-through on the other. Our team
        combines backgrounds in renewable energy engineering, waste systems, and sustainability
        consulting to deliver projects that are both environmentally sound and financially
        sensible for the organizations that commission them.
        <br><br>
        Today we work with farms, food processors, manufacturers, municipalities, and community
        groups across Estonia and the wider Baltic region — from single-site solar installations
        to multi-year circular economy programs.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title" style="font-size:22px;">By the Numbers</div>', unsafe_allow_html=True)
    scols = st.columns(4)
    for c, (num, label) in zip(scols, about_stats):
        with c:
            st.markdown(f"""
            <div class="about-stat">
                <div class="num">{num}</div>
                <div class="label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title" style="font-size:22px;">What We Value</div>', unsafe_allow_html=True)
    vcols = st.columns(4)
    for c, (icon, title, text) in zip(vcols, values):
        with c:
            st.markdown(f"""
            <div class="value-card">
                <div class="v-icon">{icon}</div>
                <div class="v-title">{title}</div>
                <div class="v-text">{text}</div>
            </div>
            """, unsafe_allow_html=True)

    render_cta_bar("🤝 Want to work with us?",
                    "We'd love to hear about your project or organization.",
                    "Contact Our Team →", "contact", "cta_about")


def render_contact_page():
    st.markdown('<div class="section-title">Get In <span class="accent">Touch</span></div>', unsafe_allow_html=True)

    form_col, info_col = st.columns([1.4, 1])

    with form_col:
        contact_form_html = f"""
        <div class="contact-wrap">
            <form action="https://formsubmit.co/{FORMSUBMIT_EMAIL}" method="POST"
                  style="font-family:'Segoe UI', Arial, sans-serif;">

                <input type="hidden" name="_subject" value="New enquiry from Eluonilus website">
                <input type="hidden" name="_captcha" value="false">
                <input type="hidden" name="_template" value="table">
                <input type="text" name="_honey" style="display:none">

                <div style="display:flex; gap:16px; margin-bottom:16px; flex-wrap:wrap;">
                    <div style="flex:1; min-width:220px;">
                        <label style="font-weight:700; font-size:13px; color:#1a1a1a;">Full Name</label><br>
                        <input type="text" name="name" required placeholder="Your name"
                            style="width:100%; padding:11px 12px; margin-top:6px; border:1.5px solid #ddd;
                                   border-radius:8px; font-size:14px; box-sizing:border-box;">
                    </div>
                    <div style="flex:1; min-width:220px;">
                        <label style="font-weight:700; font-size:13px; color:#1a1a1a;">Email Address</label><br>
                        <input type="email" name="email" required placeholder="you@example.com"
                            style="width:100%; padding:11px 12px; margin-top:6px; border:1.5px solid #ddd;
                                   border-radius:8px; font-size:14px; box-sizing:border-box;">
                    </div>
                </div>

                <div style="margin-bottom:16px;">
                    <label style="font-weight:700; font-size:13px; color:#1a1a1a;">Phone (optional)</label><br>
                    <input type="tel" name="phone" placeholder="+372 ..."
                        style="width:100%; padding:11px 12px; margin-top:6px; border:1.5px solid #ddd;
                               border-radius:8px; font-size:14px; box-sizing:border-box;">
                </div>

                <div style="margin-bottom:20px;">
                    <label style="font-weight:700; font-size:13px; color:#1a1a1a;">Message</label><br>
                    <textarea name="message" required rows="5" placeholder="Tell us about your project..."
                        style="width:100%; padding:11px 12px; margin-top:6px; border:1.5px solid #ddd;
                               border-radius:8px; font-size:14px; box-sizing:border-box; resize:vertical;
                               font-family:inherit;"></textarea>
                </div>

                <button type="submit"
                    style="background:#3aa15d; color:white; border:none; padding:13px 28px;
                           border-radius:8px; font-weight:700; font-size:14px; cursor:pointer;">
                    Send Message →
                </button>
            </form>
        </div>
        """
        components.html(contact_form_html, height=430, scrolling=False)

    with info_col:
        st.markdown("""
        <div class="why-box" style="height:100%;">
            <div class="why-item">
                <div class="why-icon">✉️</div>
                <div>
                    <div class="why-title">Email Us</div>
                    <div class="why-text">info@eluonilus.org</div>
                </div>
            </div>
            <div class="why-item">
                <div class="why-icon">📞</div>
                <div>
                    <div class="why-title">Call Us</div>
                    <div class="why-text">+372 5395 0810</div>
                </div>
            </div>
            <div class="why-item">
                <div class="why-icon">⏱️</div>
                <div>
                    <div class="why-title">Response Time</div>
                    <div class="why-text">We typically reply within 1–2 business days.</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)


def render_footer():
    st.markdown("""
    <div class="footer-strip">
        <div class="col">
            <div>✉️ info@eluonilus.org</div>
            <div>📞 +37253950810</div>
        </div>
        <div class="col">
            <div>Follow Us</div>
            <div class="social">
                <span>in</span><span>f</span><span>▶</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# ROUTE TO THE CORRECT PAGE
# ---------------------------------------------------------------------------
if PAGE == "home":
    render_hero()
    render_solutions_teaser()
    render_industries_and_why()
    render_contact_page()
    render_cta_bar("🌱 Ready to build a greener future?",
                   "Let's power your business with clean energy and circular solutions.",
                   "Get in Touch Today →", "contact", "cta_home")
elif PAGE == "solutions":
    render_solutions_page()
elif PAGE == "industries":
    render_industries_page()
elif PAGE == "projects":
    render_projects_page()
elif PAGE == "insights":
    render_insights_page()
elif PAGE == "about":
    render_about_page()
elif PAGE == "contact":
    render_contact_page()

render_footer()