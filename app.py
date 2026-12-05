import html
from urllib.parse import urlparse

import streamlit as st
from agent import run_agent

st.set_page_config(page_title="WeatherScope AI", page_icon="🌍", layout="wide")

# ---------------------------------------------------------------- STYLES
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp { font-family: 'Outfit', sans-serif; }
#MainMenu, footer, header { visibility: hidden; }

.stApp {
    background:
        radial-gradient(900px 500px at 10% -10%, rgba(99,102,241,0.35), transparent 60%),
        radial-gradient(800px 500px at 100% 0%, rgba(14,165,233,0.28), transparent 60%),
        radial-gradient(700px 500px at 50% 110%, rgba(168,85,247,0.22), transparent 60%),
        #0B1020;
}
.block-container { max-width: 1100px; padding-top: 2.5rem; padding-bottom: 3rem; }

/* Hero */
.hero { text-align: center; padding: 1.5rem 0 1.2rem 0; }
.hero-badge {
    display: inline-block; padding: 6px 16px; border-radius: 999px; font-size: 0.8rem;
    letter-spacing: 1.5px; text-transform: uppercase; color: #A5B4FC;
    background: rgba(99,102,241,0.12); border: 1px solid rgba(165,180,252,0.3);
}
.hero h1 {
    font-size: 3.4rem; font-weight: 800; margin: 0.8rem 0 0.4rem 0; line-height: 1.1;
    background: linear-gradient(90deg, #7DD3FC, #A5B4FC 50%, #F0ABFC);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.hero p { color: #94A3C4; font-size: 1.1rem; margin: 0; }

/* Search form */
[data-testid="stForm"] { border: none; padding: 0; }
.stTextInput input {
    background: rgba(255,255,255,0.06) !important; color: #fff !important;
    border: 1px solid rgba(255,255,255,0.14) !important; border-radius: 14px !important;
    padding: 0.95rem 1.1rem !important; font-size: 1.05rem !important;
}
.stTextInput input:focus { border-color: #7C9DFF !important; box-shadow: 0 0 0 3px rgba(124,157,255,0.25) !important; }
.stFormSubmitButton button {
    width: 100%; height: 3.1rem; border: none; border-radius: 14px; font-weight: 600; font-size: 1rem;
    color: white; background: linear-gradient(90deg, #6366F1, #0EA5E9);
    transition: transform .15s ease, box-shadow .15s ease;
}
.stFormSubmitButton button:hover { transform: translateY(-2px); box-shadow: 0 10px 25px rgba(99,102,241,0.45); color: white; }

/* Example chips */
.stButton button {
    border-radius: 999px; background: rgba(255,255,255,0.05); color: #CBD5F5;
    border: 1px solid rgba(255,255,255,0.12); padding: 0.25rem 1rem; font-size: 0.9rem;
    transition: all .15s ease;
}
.stButton button:hover { background: rgba(124,157,255,0.18); border-color: #7C9DFF; color: #fff; }

/* Weather hero card */
.weather-hero {
    display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;
    padding: 2rem 2.4rem; border-radius: 26px; margin-top: 1.5rem;
    background: linear-gradient(135deg, rgba(99,102,241,0.30), rgba(14,165,233,0.20));
    border: 1px solid rgba(255,255,255,0.14); box-shadow: 0 20px 60px rgba(0,0,0,0.35);
    backdrop-filter: blur(14px);
}
.wh-loc { font-size: 1rem; color: #A5B4FC; letter-spacing: 1px; text-transform: uppercase; }
.wh-city { font-size: 2.6rem; font-weight: 700; color: #fff; line-height: 1.15; }
.wh-desc { font-size: 1.25rem; color: #CBD5F5; margin-top: 0.3rem; }
.wh-feels { font-size: 0.95rem; color: #94A3C4; margin-top: 0.2rem; }
.wh-right { text-align: right; }
.wh-icon { font-size: 4.5rem; line-height: 1; }
.wh-temp { font-size: 5rem; font-weight: 800; color: #fff; line-height: 1; }

/* Metric tiles */
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 1rem; margin-top: 1rem; }
.tile {
    padding: 1.2rem 1.3rem; border-radius: 20px; background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1); transition: transform .2s ease, border-color .2s ease;
}
.tile:hover { transform: translateY(-4px); border-color: rgba(124,157,255,0.6); }
.tile-icon { font-size: 1.6rem; }
.tile-label { color: #94A3C4; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 1px; margin-top: 0.4rem; }
.tile-value { color: #fff; font-size: 1.6rem; font-weight: 600; margin-top: 0.1rem; }

/* Section titles */
.section-title { font-size: 1.35rem; font-weight: 600; color: #E8ECF8; margin: 2.2rem 0 0.8rem 0; }

/* AI summary container */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 22px; padding: 0.6rem 0.9rem;
}

/* Search result cards */
.results { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1rem; }
.result-card {
    display: block; text-decoration: none !important; padding: 1.2rem 1.3rem; border-radius: 18px;
    background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1);
    transition: transform .2s ease, border-color .2s ease;
}
.result-card:hover { transform: translateY(-4px); border-color: #7C9DFF; }
.rc-domain { font-size: 0.78rem; color: #7DD3FC; letter-spacing: 0.5px; }
.rc-title { font-size: 1.05rem; font-weight: 600; color: #fff; margin: 0.35rem 0; }
.rc-desc { font-size: 0.9rem; color: #94A3C4; line-height: 1.45; }

.footer { text-align: center; color: #64748B; font-size: 0.85rem; margin-top: 3rem; }

@media (max-width: 700px) {
    .hero h1 { font-size: 2.3rem; }
    .wh-right { text-align: left; }
    .wh-temp { font-size: 3.8rem; }
}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------- HELPERS
def weather_icon(desc: str) -> str:
    d = desc.lower()
    if "thunder" in d: return "⛈️"
    if "drizzle" in d or "rain" in d: return "🌧️"
    if "snow" in d: return "❄️"
    if any(x in d for x in ["mist", "fog", "haze", "smoke", "dust", "sand"]): return "🌫️"
    if "few clouds" in d: return "🌤️"
    if "scattered" in d: return "⛅"
    if "cloud" in d: return "☁️"
    if "clear" in d: return "☀️"
    return "🌡️"


def render_weather(w: dict):
    icon = weather_icon(w["description"])
    wind_kmh = w["wind_speed_ms"] * 3.6
    vis = f'{w["visibility_m"] / 1000:.1f} km' if w.get("visibility_m") is not None else "N/A"

    st.markdown(
        '<div class="weather-hero">'
        '<div>'
        f'<div class="wh-loc">📍 {html.escape(w["country"])}</div>'
        f'<div class="wh-city">{html.escape(w["city"])}</div>'
        f'<div class="wh-desc">{html.escape(w["description"])}</div>'
        f'<div class="wh-feels">Feels like {w["feels_like_c"]:.1f}°C</div>'
        '</div>'
        '<div class="wh-right">'
        f'<div class="wh-icon">{icon}</div>'
        f'<div class="wh-temp">{w["temperature_c"]:.0f}°C</div>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    tiles = [
        ("💧", "Humidity", f'{w["humidity_percent"]}%'),
        ("💨", "Wind", f"{wind_kmh:.1f} km/h"),
        ("🧭", "Pressure", f'{w["pressure_hpa"]} hPa'),
        ("☁️", "Cloudiness", f'{w["cloudiness_percent"]}%'),
        ("👁️", "Visibility", vis),
        ("🌡️", "Min / Max", f'{w["temp_min_c"]:.0f}° / {w["temp_max_c"]:.0f}°'),
        ("🌅", "Sunrise", w["sunrise"]),
        ("🌇", "Sunset", w["sunset"]),
    ]
    tiles_html = "".join(
        f'<div class="tile"><div class="tile-icon">{i}</div>'
        f'<div class="tile-label">{l}</div><div class="tile-value">{html.escape(str(v))}</div></div>'
        for i, l, v in tiles
    )
    st.markdown(f'<div class="tiles">{tiles_html}</div>', unsafe_allow_html=True)


def render_search(blocks: list):
    cards = ""
    for block in blocks:
        for r in block.get("results", []):
            if not r.get("url"):
                continue
            domain = urlparse(r["url"]).netloc.replace("www.", "")
            desc = (r.get("description") or r.get("content") or "")[:170]
            cards += (
                f'<a class="result-card" href="{html.escape(r["url"])}" target="_blank">'
                f'<div class="rc-domain">🔗 {html.escape(domain)}</div>'
                f'<div class="rc-title">{html.escape(r.get("title", "Untitled"))}</div>'
                f'<div class="rc-desc">{html.escape(desc)}…</div>'
                '</a>'
            )
    if cards:
        st.markdown('<div class="section-title">🔎 Web Sources</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="results">{cards}</div>', unsafe_allow_html=True)


def queue_search(q: str):
    if q and q.strip():
        st.session_state.pending = q.strip()


def queue_from_input():
    queue_search(st.session_state.get("query_input", ""))


# ---------------------------------------------------------------- HEADER
st.markdown("""
<div class="hero">
<span class="hero-badge">⚡ AI Powered · Real-time</span>
<h1>WeatherScope AI</h1>
<p>Type any country or city. Get live weather, humidity, wind and the latest web insights.</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------- SEARCH
with st.form("search_form"):
    c1, c2 = st.columns([5, 1])
    with c1:
        st.text_input("Search", key="query_input", placeholder="Try: Pakistan, Japan, Paris, Dubai...",
                      label_visibility="collapsed")
    with c2:
        st.form_submit_button("Search 🔍", on_click=queue_from_input)

examples = ["🇵🇰 Pakistan", "🇯🇵 Japan", "🇧🇷 Brazil", "🇨🇦 Canada", "🇪🇬 Egypt"]
cols = st.columns(len(examples))
for col, ex in zip(cols, examples):
    with col:
        st.button(ex, key=f"ex_{ex}", on_click=queue_search, args=(ex.split(" ", 1)[1],),
                  use_container_width=True)

# ---------------------------------------------------------------- RUN AGENT
if "result" not in st.session_state:
    st.session_state.result = None

if st.session_state.get("pending"):
    q = st.session_state.pop("pending")
    with st.spinner(f"Fetching weather and web insights for {q}..."):
        st.session_state.result = run_agent(q)

# ---------------------------------------------------------------- RESULTS
res = st.session_state.result
if res:
    for w in res["weather"]:
        render_weather(w)

    st.markdown('<div class="section-title">✨ AI Summary</div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(res["answer"])

    render_search(res["search"])

st.markdown(
    '<div class="footer">Powered by Groq · OpenWeatherMap · Nimble</div>',
    unsafe_allow_html=True,
)