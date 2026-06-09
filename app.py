import os
import time
import streamlit as st
from dotenv import load_dotenv
from google import genai

# =========================================================
# CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="VerseFlow AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key is missing. Add GEMINI_API_KEY to your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)

# =========================================================
# LANGUAGE THEMES
# Each language changes the entire visual identity of the app.
# =========================================================
THEMES = {
    "English": {
        "theme_name": "Moonlit Ink",
        "glyph": "Aa",
        "badge": "MOONLIT POETRY STUDIO",
        "hero_title": "Where thoughts become verses.",
        "hero_text": "Shape a quiet thought, a vivid memory or a passing emotion into poetry with a refined moonlit atmosphere.",
        "sample": "A lighthouse waiting through a silent midnight storm",
        "bg1": "#f8f7ff",
        "bg2": "#eef2ff",
        "bg3": "#fdf4ff",
        "primary": "#4338ca",
        "secondary": "#7c3aed",
        "accent": "#f59e0b",
        "soft": "#ede9fe",
        "soft2": "#fef3c7",
        "ink": "#1e1b4b",
        "muted": "#6b7280",
        "hero1": "#111827",
        "hero2": "#312e81",
        "hero3": "#6d28d9",
        "sidebar1": "#111827",
        "sidebar2": "#312e81",
        "glow": "rgba(124, 58, 237, 0.28)",
        "pattern": "rgba(245, 158, 11, 0.16)",
    },
    "Tamil": {
        "theme_name": "Sangam Gold",
        "glyph": "அ",
        "badge": "சங்க இலக்கிய உணர்வு",
        "hero_title": "எண்ணங்கள் கவிதையாக மலரட்டும்.",
        "hero_text": "ஒரு நினைவு, உணர்வு அல்லது கனவை எழுதுங்கள். சங்க இலக்கியத்தின் வெப்பமும் பொற்கொலையும் கொண்ட கவிதையை உருவாக்குங்கள்.",
        "sample": "மழைக்குப் பிறகு மண்வாசனை வீசும் கிராமத்து மாலை",
        "bg1": "#fffaf0",
        "bg2": "#fff1e6",
        "bg3": "#fef3c7",
        "primary": "#9f1239",
        "secondary": "#c2410c",
        "accent": "#d97706",
        "soft": "#ffe4e6",
        "soft2": "#fef3c7",
        "ink": "#4c0519",
        "muted": "#7c5c55",
        "hero1": "#4c0519",
        "hero2": "#9f1239",
        "hero3": "#c2410c",
        "sidebar1": "#3f0d1f",
        "sidebar2": "#7f1d1d",
        "glow": "rgba(194, 65, 12, 0.26)",
        "pattern": "rgba(217, 119, 6, 0.22)",
    },
    "Tanglish": {
        "theme_name": "Neon Chennai",
        "glyph": "Ta",
        "badge": "CHENNAI VIBE VERSE LAB",
        "hero_title": "Feel-ah verse-ah maathalaam.",
        "hero_text": "Un thought, memory or vibe-a type pannunga. Modern Chennai energy-oda stylish Tanglish poem ready aagum.",
        "sample": "Night ride in Chennai after a light rain",
        "bg1": "#f5f3ff",
        "bg2": "#ecfeff",
        "bg3": "#fff1f2",
        "primary": "#7c3aed",
        "secondary": "#0891b2",
        "accent": "#fb7185",
        "soft": "#ede9fe",
        "soft2": "#cffafe",
        "ink": "#2e1065",
        "muted": "#64748b",
        "hero1": "#1e1b4b",
        "hero2": "#6d28d9",
        "hero3": "#0891b2",
        "sidebar1": "#1e1b4b",
        "sidebar2": "#0e7490",
        "glow": "rgba(124, 58, 237, 0.30)",
        "pattern": "rgba(251, 113, 133, 0.22)",
    },
    "Hindi": {
        "theme_name": "Gulmohar Dawn",
        "glyph": "क",
        "badge": "गुलमोहर कविता कक्ष",
        "hero_title": "ख़यालों को कविता में ढालिए.",
        "hero_text": "एक भावना, स्मृति या सपना लिखिए। गुलमोहर की गर्माहट और सुबह की रोशनी जैसी कविता तैयार कीजिए.",
        "sample": "बारिश के बाद खिलती हुई सुबह और पुरानी यादें",
        "bg1": "#fff7ed",
        "bg2": "#fff1f2",
        "bg3": "#fefce8",
        "primary": "#c2410c",
        "secondary": "#e11d48",
        "accent": "#f59e0b",
        "soft": "#ffedd5",
        "soft2": "#ffe4e6",
        "ink": "#7c2d12",
        "muted": "#7c6259",
        "hero1": "#7c2d12",
        "hero2": "#c2410c",
        "hero3": "#e11d48",
        "sidebar1": "#7c2d12",
        "sidebar2": "#9f1239",
        "glow": "rgba(225, 29, 72, 0.24)",
        "pattern": "rgba(245, 158, 11, 0.22)",
    },
    "Malayalam": {
        "theme_name": "Monsoon Emerald",
        "glyph": "മ",
        "badge": "മൺസൂൺ കവിതാ മുറി",
        "hero_title": "മഴ പോലെ കവിത പെയ്യട്ടെ.",
        "hero_text": "ഒരു ഓർമ്മ, വികാരം അല്ലെങ്കിൽ സ്വപ്നം എഴുതൂ. മഴയുടെ ശാന്തതയും പച്ചപ്പിന്റെ സൗന്ദര്യവും നിറഞ്ഞ കവിത സൃഷ്ടിക്കൂ.",
        "sample": "മഴത്തുള്ളികൾ വീഴുന്ന പച്ചപ്പുള്ള നാട്ടുവഴി",
        "bg1": "#f0fdf4",
        "bg2": "#ecfeff",
        "bg3": "#f7fee7",
        "primary": "#047857",
        "secondary": "#0f766e",
        "accent": "#84cc16",
        "soft": "#d1fae5",
        "soft2": "#ccfbf1",
        "ink": "#064e3b",
        "muted": "#58756b",
        "hero1": "#052e16",
        "hero2": "#065f46",
        "hero3": "#0f766e",
        "sidebar1": "#052e16",
        "sidebar2": "#065f46",
        "glow": "rgba(15, 118, 110, 0.26)",
        "pattern": "rgba(132, 204, 22, 0.22)",
    },
    "Telugu": {
        "theme_name": "Kuchipudi Dusk",
        "glyph": "త",
        "badge": "తెలుగు కవితా వేదిక",
        "hero_title": "భావాలు పద్యాలుగా విరియాలి.",
        "hero_text": "ఒక జ్ఞాపకం, భావం లేదా కలను రాయండి. సంధ్యాకాంతి మరియు కళాత్మక అందంతో కూడిన కవితను సృష్టించండి.",
        "sample": "సాయంత్రపు వెలుతురులో నిశ్శబ్దంగా ప్రవహించే నది",
        "bg1": "#fff7ed",
        "bg2": "#faf5ff",
        "bg3": "#fdf2f8",
        "primary": "#b45309",
        "secondary": "#7e22ce",
        "accent": "#e11d48",
        "soft": "#ffedd5",
        "soft2": "#f3e8ff",
        "ink": "#581c87",
        "muted": "#76616f",
        "hero1": "#431407",
        "hero2": "#7e22ce",
        "hero3": "#be123c",
        "sidebar1": "#431407",
        "sidebar2": "#701a75",
        "glow": "rgba(126, 34, 206, 0.25)",
        "pattern": "rgba(225, 29, 72, 0.20)",
    },
}

STYLE_OPTIONS = [
    "Emotional",
    "Inspirational",
    "Romantic",
    "Nature-inspired",
    "Peaceful",
    "Motivational",
    "Nostalgic",
    "Funny",
]

# =========================================================
# SESSION STATE
# =========================================================
if "generated_poem" not in st.session_state:
    st.session_state.generated_poem = ""

if "topic" not in st.session_state:
    st.session_state.topic = ""

def clear_generated_poem() -> None:
    st.session_state.generated_poem = ""

def reset_app() -> None:
    st.session_state.topic = ""
    st.session_state.generated_poem = ""

# =========================================================
# SIDEBAR LANGUAGE SELECTOR
# Streamlit reruns the app when this widget changes.
# =========================================================
language = st.sidebar.selectbox(
    "Choose your language theme",
    options=list(THEMES.keys()),
    index=0,
    key="language",
    on_change=clear_generated_poem,
)

theme = THEMES[language]

# =========================================================
# DYNAMIC CSS
# =========================================================
st.html(
    f"""
    <style>
    :root {{
        --bg-1: {theme["bg1"]};
        --bg-2: {theme["bg2"]};
        --bg-3: {theme["bg3"]};
        --primary: {theme["primary"]};
        --secondary: {theme["secondary"]};
        --accent: {theme["accent"]};
        --soft: {theme["soft"]};
        --soft-2: {theme["soft2"]};
        --ink: {theme["ink"]};
        --muted: {theme["muted"]};
        --hero-1: {theme["hero1"]};
        --hero-2: {theme["hero2"]};
        --hero-3: {theme["hero3"]};
        --sidebar-1: {theme["sidebar1"]};
        --sidebar-2: {theme["sidebar2"]};
        --glow: {theme["glow"]};
        --pattern: {theme["pattern"]};
    }}

    @keyframes aurora {{
        0% {{ background-position: 0% 50%; }}
        50% {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}

    @keyframes rise {{
        from {{ opacity: 0; transform: translateY(24px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}

    @keyframes driftOne {{
        0%, 100% {{ transform: translate(0, 0) rotate(0deg); }}
        50% {{ transform: translate(28px, -30px) rotate(12deg); }}
    }}

    @keyframes driftTwo {{
        0%, 100% {{ transform: translate(0, 0) rotate(0deg); }}
        50% {{ transform: translate(-24px, 26px) rotate(-10deg); }}
    }}

    @keyframes pulseGlow {{
        0%, 100% {{ box-shadow: 0 12px 30px var(--glow); }}
        50% {{ box-shadow: 0 18px 44px var(--glow); }}
    }}

    @keyframes shimmer {{
        0% {{ transform: translateX(-150%); }}
        100% {{ transform: translateX(230%); }}
    }}

    @keyframes breathe {{
        0%, 100% {{ transform: scale(1); opacity: 0.72; }}
        50% {{ transform: scale(1.08); opacity: 1; }}
    }}

    html, body, [class*="css"] {{
        font-family: "Segoe UI", Arial, sans-serif;
    }}

    .stApp {{
        background:
            radial-gradient(circle at 8% 12%, var(--soft), transparent 24%),
            radial-gradient(circle at 92% 12%, var(--soft-2), transparent 26%),
            radial-gradient(circle at 82% 90%, var(--soft), transparent 28%),
            linear-gradient(130deg, var(--bg-1), var(--bg-2), var(--bg-3));
        background-size: 240% 240%;
        animation: aurora 16s ease infinite;
        color: var(--ink);
    }}

    .block-container {{
        max-width: 1220px;
        padding-top: 1.8rem;
        padding-bottom: 3rem;
    }}

    .ambient-orb {{
        position: fixed;
        border-radius: 50%;
        pointer-events: none;
        z-index: 0;
        filter: blur(2px);
    }}

    .orb-one {{
        width: 190px;
        height: 190px;
        top: 10%;
        right: 7%;
        background: var(--pattern);
        animation: driftOne 9s ease-in-out infinite;
    }}

    .orb-two {{
        width: 150px;
        height: 150px;
        bottom: 8%;
        left: 5%;
        background: var(--pattern);
        animation: driftTwo 11s ease-in-out infinite;
    }}

    .orb-three {{
        width: 90px;
        height: 90px;
        top: 48%;
        left: 8%;
        background: var(--pattern);
        animation: breathe 7s ease-in-out infinite;
    }}

    .floating-glyph {{
        position: fixed;
        right: 8.5%;
        bottom: 7%;
        z-index: 0;
        color: var(--primary);
        opacity: 0.09;
        font-size: 150px;
        font-weight: 900;
        pointer-events: none;
        animation: driftTwo 13s ease-in-out infinite;
    }}

    .hero {{
        position: relative;
        overflow: hidden;
        min-height: 265px;
        padding: 42px 44px;
        margin-bottom: 24px;
        border-radius: 30px;
        background: linear-gradient(120deg, var(--hero-1), var(--hero-2), var(--hero-3));
        background-size: 240% 240%;
        color: white;
        box-shadow: 0 22px 52px rgba(15, 23, 42, 0.20);
        animation: aurora 10s ease infinite, rise 0.75s ease both;
    }}

    .hero::before {{
        content: "";
        position: absolute;
        width: 270px;
        height: 270px;
        top: -105px;
        right: -75px;
        border-radius: 50%;
        background: rgba(255,255,255,0.12);
    }}

    .hero::after {{
        content: "";
        position: absolute;
        width: 150px;
        height: 150px;
        right: 160px;
        bottom: -72px;
        border-radius: 50%;
        background: rgba(255,255,255,0.08);
    }}

    .hero-badge {{
        position: relative;
        z-index: 2;
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 7px 13px;
        margin-bottom: 18px;
        border: 1px solid rgba(255,255,255,0.22);
        border-radius: 999px;
        background: rgba(255,255,255,0.13);
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1px;
    }}

    .hero-title {{
        position: relative;
        z-index: 2;
        max-width: 790px;
        margin: 0 0 12px;
        color: white;
        font-family: Georgia, "Times New Roman", serif;
        font-size: 53px;
        line-height: 1.08;
        letter-spacing: -1.1px;
    }}

    .hero-text {{
        position: relative;
        z-index: 2;
        max-width: 710px;
        margin: 0;
        color: rgba(255,255,255,0.86);
        font-size: 17px;
        line-height: 1.75;
    }}

    .hero-glyph {{
        position: absolute;
        right: 48px;
        bottom: 17px;
        z-index: 1;
        color: rgba(255,255,255,0.15);
        font-family: Georgia, serif;
        font-size: 132px;
        font-weight: 900;
        line-height: 1;
        animation: breathe 6s ease-in-out infinite;
    }}

    .theme-ribbon {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 18px;
        padding: 14px 17px;
        margin-bottom: 18px;
        border: 1px solid rgba(148,163,184,0.18);
        border-radius: 16px;
        background: rgba(255,255,255,0.68);
        box-shadow: 0 8px 22px rgba(15,23,42,0.05);
        backdrop-filter: blur(16px);
        animation: rise 0.85s ease both;
    }}

    .theme-ribbon strong {{
        color: var(--primary);
    }}

    .theme-chip {{
        padding: 6px 11px;
        border-radius: 999px;
        background: var(--soft);
        color: var(--primary);
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 0.5px;
    }}

    h1, h2, h3, p, label {{
        color: var(--ink);
    }}

    h2 {{
        font-weight: 800 !important;
        letter-spacing: -0.5px !important;
    }}

    .section-copy {{
        margin-top: -8px;
        margin-bottom: 16px;
        color: var(--muted);
        font-size: 15px;
    }}

    div[data-testid="stVerticalBlockBorderWrapper"] {{
        padding: 7px;
        border: 1px solid rgba(148,163,184,0.22);
        border-radius: 23px;
        background: rgba(255,255,255,0.72);
        box-shadow: 0 14px 38px rgba(15,23,42,0.07);
        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        animation: rise 0.9s ease both;
    }}

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {{
        transform: translateY(-3px);
        box-shadow: 0 19px 48px rgba(15,23,42,0.11);
    }}

    label {{
        font-weight: 750 !important;
    }}

    textarea {{
        border: 1px solid rgba(148,163,184,0.36) !important;
        border-radius: 15px !important;
        background: rgba(255,255,255,0.94) !important;
        color: var(--ink) !important;
        font-size: 15px !important;
        line-height: 1.65 !important;
        transition: 0.25s ease !important;
    }}

    textarea:focus {{
        border-color: var(--primary) !important;
        box-shadow: 0 0 0 4px var(--glow) !important;
    }}

    div[data-baseweb="select"] > div {{
        border-color: rgba(148,163,184,0.36) !important;
        border-radius: 13px !important;
        background: rgba(255,255,255,0.94) !important;
        transition: 0.25s ease !important;
    }}

    div[data-baseweb="select"] > div:hover {{
        border-color: var(--primary) !important;
    }}

    div[data-testid="stSlider"] div[role="slider"] {{
        border-color: var(--primary) !important;
        background: var(--primary) !important;
    }}

    .preference-box {{
        padding: 15px 18px;
        margin: 10px 0 16px;
        border: 1px solid rgba(148,163,184,0.20);
        border-left: 5px solid var(--primary);
        border-radius: 15px;
        background: linear-gradient(135deg, rgba(255,255,255,0.93), var(--soft));
        color: var(--ink);
        font-size: 14px;
        line-height: 1.7;
        animation: rise 0.9s ease both;
    }}

    div.stButton > button {{
        position: relative;
        overflow: hidden;
        width: 100%;
        min-height: 52px;
        border: none;
        border-radius: 14px;
        background: linear-gradient(90deg, var(--primary), var(--secondary), var(--primary));
        background-size: 220% 220%;
        color: white;
        font-size: 16px;
        font-weight: 800;
        animation: aurora 5s ease infinite, pulseGlow 3s ease-in-out infinite;
        transition: transform 0.25s ease, box-shadow 0.25s ease;
    }}

    div.stButton > button:hover {{
        color: white;
        transform: translateY(-3px) scale(1.01);
    }}

    div.stButton > button::after {{
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 42%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.44), transparent);
        transform: translateX(-150%);
        animation: shimmer 3.6s ease-in-out infinite;
    }}

    div.stDownloadButton > button {{
        width: 100%;
        min-height: 48px;
        border: 1px solid var(--primary);
        border-radius: 13px;
        background: rgba(255,255,255,0.90);
        color: var(--primary);
        font-weight: 800;
        transition: 0.25s ease;
    }}

    div.stDownloadButton > button:hover {{
        border-color: var(--primary);
        background: var(--primary);
        color: white;
        transform: translateY(-2px);
    }}

    .mini-card {{
        padding: 17px 15px;
        border: 1px solid rgba(148,163,184,0.22);
        border-radius: 16px;
        background: rgba(255,255,255,0.74);
        box-shadow: 0 8px 20px rgba(15,23,42,0.04);
        text-align: center;
        backdrop-filter: blur(12px);
        transition: transform 0.25s ease, box-shadow 0.25s ease;
        animation: rise 1s ease both;
    }}

    .mini-card:hover {{
        transform: translateY(-5px);
        box-shadow: 0 13px 28px rgba(15,23,42,0.09);
    }}

    .mini-card-label {{
        color: var(--muted);
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 0.9px;
        text-transform: uppercase;
    }}

    .mini-card-value {{
        margin-top: 7px;
        color: var(--primary);
        font-size: 18px;
        font-weight: 850;
    }}

    .output-heading {{
        margin-top: 26px;
        margin-bottom: 11px;
        animation: rise 0.7s ease both;
    }}

    .output-heading h2 {{
        margin-bottom: 4px;
    }}

    .output-heading p {{
        margin: 0;
        color: var(--muted);
        font-size: 14px;
    }}

    section[data-testid="stSidebar"] {{
        background:
            radial-gradient(circle at top left, var(--pattern), transparent 32%),
            linear-gradient(180deg, var(--sidebar-1), var(--sidebar-2));
    }}

    section[data-testid="stSidebar"] * {{
        color: rgba(255,255,255,0.95);
    }}

    section[data-testid="stSidebar"] div[data-testid="stAlert"] {{
        border: 1px solid rgba(255,255,255,0.18);
        border-radius: 14px;
        background: rgba(255,255,255,0.10);
    }}

    .sidebar-intro {{
        margin: -6px 0 22px;
        color: rgba(255,255,255,0.74);
        font-size: 13px;
        line-height: 1.6;
    }}

    .sidebar-step {{
        padding: 10px 12px;
        margin-bottom: 9px;
        border: 1px solid rgba(255,255,255,0.13);
        border-radius: 12px;
        background: rgba(255,255,255,0.08);
        font-size: 14px;
        transition: transform 0.25s ease, background 0.25s ease;
    }}

    .sidebar-step:hover {{
        transform: translateX(5px);
        background: rgba(255,255,255,0.14);
    }}

    .footer {{
        margin-top: 34px;
        color: var(--muted);
        font-size: 13px;
        text-align: center;
    }}

    .footer strong {{
        color: var(--primary);
    }}

    @media (max-width: 800px) {{
        .hero {{
            min-height: 250px;
            padding: 34px 27px;
        }}

        .hero-title {{
            max-width: 92%;
            font-size: 39px;
        }}

        .hero-text {{
            max-width: 92%;
            font-size: 15px;
        }}

        .hero-glyph {{
            right: 20px;
            bottom: 10px;
            font-size: 92px;
        }}

        .theme-ribbon {{
            display: block;
        }}

        .theme-chip {{
            display: inline-block;
            margin-top: 9px;
        }}
    }}
    </style>

    <div class="ambient-orb orb-one"></div>
    <div class="ambient-orb orb-two"></div>
    <div class="ambient-orb orb-three"></div>
    <div class="floating-glyph">{theme["glyph"]}</div>
    """
)

# =========================================================
# SIDEBAR CONTENT
# Required classroom components:
# st.title, st.sidebar.markdown, st.sidebar.info, st.sidebar.write
# =========================================================
with st.sidebar:
    st.title("✦ VerseFlow AI")

    st.markdown(
        f"""
        <div class="sidebar-intro">
            Current visual identity: <b>{theme["theme_name"]}</b><br>
            Change the language above to transform the complete interface.
        </div>

        <div class="sidebar-step">01&nbsp;&nbsp; Choose a language theme</div>
        <div class="sidebar-step">02&nbsp;&nbsp; Describe your poetic idea</div>
        <div class="sidebar-step">03&nbsp;&nbsp; Adjust the writing controls</div>
        <div class="sidebar-step">04&nbsp;&nbsp; Generate and download</div>
        """,
        unsafe_allow_html=True,
    )

    st.info(
        f'Prompt idea: “{theme["sample"]}”'
    )

    st.write("Built with Streamlit and Gemini API")

# =========================================================
# HERO AREA
# =========================================================
st.html(
    f"""
    <section class="hero">
        <div class="hero-badge">✦ {theme["badge"]}</div>
        <h1 class="hero-title">{theme["hero_title"]}</h1>
        <p class="hero-text">{theme["hero_text"]}</p>
        <div class="hero-glyph">{theme["glyph"]}</div>
    </section>

    <div class="theme-ribbon">
        <div>
            Active theme: <strong>{theme["theme_name"]}</strong>
            &nbsp;·&nbsp; Language: <strong>{language}</strong>
        </div>
        <div class="theme-chip">LIVE THEME SWITCHING</div>
    </div>
    """
)

# =========================================================
# FORM AREA
# Required classroom components:
# st.header, st.text_area, st.slider, st.selectbox,
# st.write, st.button, st.spinner, st.markdown
# =========================================================
st.header("Create your poem")

st.markdown(
    '<div class="section-copy">Fine-tune the mood, structure and length before generating your poem.</div>',
    unsafe_allow_html=True,
)

with st.container(border=True):
    topic = st.text_area(
        "What should the poem be about?",
        placeholder=f'Example: {theme["sample"]}',
        height=145,
        key="topic",
    )

    left_column, right_column = st.columns(2, gap="large")

    with left_column:
        word_limit = st.slider(
            "Approximate word count",
            min_value=50,
            max_value=220,
            value=100,
            step=10,
        )

        poem_style = st.selectbox(
            "Poem style",
            options=STYLE_OPTIONS,
            index=0,
        )

    with right_column:
        stanza_count = st.selectbox(
            "Number of stanzas",
            options=[1, 2, 3, 4],
            index=2,
        )

        creativity = st.selectbox(
            "Creative intensity",
            options=["Balanced", "Gentle", "Highly poetic"],
            index=0,
        )

    # Required: st.write
    st.write("")

    st.html(
        f"""
        <div class="preference-box">
            ✦ Your poem will be written in <b>{language}</b> using the
            <b>{theme["theme_name"]}</b> visual theme. It will contain approximately
            <b>{word_limit} words</b>, use <b>{stanza_count} stanza(s)</b>,
            follow an <b>{poem_style.lower()}</b> style and apply a
            <b>{creativity.lower()}</b> creative intensity.
        </div>
        """
    )

    generate_button = st.button(
        "✦ Generate My Poem",
        width="stretch",
    )

# =========================================================
# LIVE SUMMARY CARDS
# =========================================================
summary_one, summary_two, summary_three, summary_four = st.columns(4)

with summary_one:
    st.html(
        f"""
        <div class="mini-card">
            <div class="mini-card-label">Theme</div>
            <div class="mini-card-value">{theme["theme_name"]}</div>
        </div>
        """
    )

with summary_two:
    st.html(
        f"""
        <div class="mini-card">
            <div class="mini-card-label">Language</div>
            <div class="mini-card-value">{language}</div>
        </div>
        """
    )

with summary_three:
    st.html(
        f"""
        <div class="mini-card">
            <div class="mini-card-label">Length</div>
            <div class="mini-card-value">{word_limit} words</div>
        </div>
        """
    )

with summary_four:
    st.html(
        f"""
        <div class="mini-card">
            <div class="mini-card-label">Mood</div>
            <div class="mini-card-value">{poem_style}</div>
        </div>
        """
    )

# =========================================================
# GEMINI GENERATION WITH RETRY + FALLBACK
# =========================================================
def generate_poem_with_retry(prompt: str) -> str:
    models = [
        "gemini-2.5-flash",
        "gemini-2.5-flash-lite",
    ]

    last_error = None
    progress = st.empty()

    for model_name in models:
        for attempt in range(3):
            try:
                progress.info(f"Creating your poem with {model_name}...")

                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                )

                poem = (response.text or "").strip()

                if poem:
                    progress.empty()
                    return poem

                raise ValueError("The model returned an empty response.")

            except Exception as error:
                last_error = error
                error_text = str(error).lower()

                temporary_error = any(
                    marker in error_text
                    for marker in [
                        "503",
                        "unavailable",
                        "high demand",
                        "429",
                        "resource_exhausted",
                        "temporarily",
                    ]
                )

                if not temporary_error:
                    progress.empty()
                    raise

                if attempt < 2:
                    delay = 2 ** (attempt + 1)
                    progress.warning(
                        f"Gemini is busy. Retrying automatically in {delay} seconds..."
                    )
                    time.sleep(delay)

    progress.empty()

    raise RuntimeError(
        "Gemini is temporarily receiving heavy traffic. "
        "Please wait for one or two minutes and try again."
    ) from last_error

# =========================================================
# GENERATE POEM
# =========================================================
if generate_button:
    if not topic.strip():
        st.warning("Please enter a topic before generating your poem.")
    else:
        with st.spinner("Gemini is carefully crafting your poem..."):
            try:
                prompt = f"""
                Create a polished, original poem.

                Topic:
                {topic}

                Requirements:
                - Write the complete poem in {language}.
                - Give the poem an attractive title.
                - Write approximately {word_limit} words.
                - Divide the poem into exactly {stanza_count} stanza or stanzas.
                - Use a {poem_style} writing style.
                - Creative intensity: {creativity}.
                - Make the poem meaningful, expressive and aesthetically written.
                - Do not include explanations, notes or introductory sentences.
                - Return only the title and the poem.
                """

                st.session_state.generated_poem = generate_poem_with_retry(prompt)

                st.success("Your poem has been generated successfully.")

            except Exception as error:
                error_text = str(error).lower()

                if (
                    "heavy traffic" in error_text
                    or "503" in error_text
                    or "unavailable" in error_text
                ):
                    st.warning(
                        "Gemini is temporarily busy. Please wait for one or two "
                        "minutes and click Generate My Poem again."
                    )
                elif (
                    "api key" in error_text
                    or "unauthenticated" in error_text
                    or "permission" in error_text
                ):
                    st.error(
                        "Your Gemini API key is invalid or unavailable. "
                        "Check GEMINI_API_KEY inside your .env file."
                    )
                else:
                    st.error(
                        "The poem could not be generated. Please try again after a moment."
                    )

# =========================================================
# OUTPUT SECTION
# =========================================================
if st.session_state.generated_poem:
    st.html(
        """
        <div class="output-heading">
            <h2>Your generated poem</h2>
            <p>Read, edit, copy or download your creation.</p>
        </div>
        """
    )

    with st.container(border=True):
        st.text_area(
            "Generated poem",
            value=st.session_state.generated_poem,
            height=360,
        )

        download_column, reset_column = st.columns(2)

        with download_column:
            st.download_button(
                label="⬇ Download Poem",
                data=st.session_state.generated_poem,
                file_name=f"verseflow_{language.lower()}_poem.txt",
                mime="text/plain",
                width="stretch",
            )

        with reset_column:
            if st.button("↻ Create Another Poem", width="stretch"):
                reset_app()
                st.rerun()

# =========================================================
# FOOTER
# =========================================================
st.html(
    f"""
    <div class="footer">
        Designed with care using <strong>Streamlit</strong> and
        <strong>Gemini AI</strong> · Active theme:
        <strong>{theme["theme_name"]}</strong>
    </div>
    """
)
