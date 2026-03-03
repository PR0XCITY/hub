"""
ChronoTrace Intelligence Suite — Portal (Entry Point)
Executive launch dashboard with system cards, metrics strip, and architecture overview.
Run: streamlit run portal.py
"""

import streamlit as st
from datetime import datetime
from utils import (
    set_page_config,
    inject_theme,
    render_sidebar,
    render_header,
    render_metrics_strip,
    render_footer,
    init_session_state,
)

# ── Page config must be FIRST ──
set_page_config("ChronoTrace Suite — Portal", "⚡")
inject_theme()
init_session_state()

# ── Hide sidebar completely ──
st.markdown("""
<style>
[data-testid="stSidebar"],
[data-testid="collapsedControl"],
button[kind="header"] { display: none !important; }
.css-1544g2n { padding: 0 !important; }
</style>
""", unsafe_allow_html=True)

# ── Header ──
render_header(
    title="ChronoTrace Intelligence Suite",
    subtitle="Predictive Financial Crime & Post-Quantum Risk Platform",
    icon="⚡",
    badge_text="SYSTEM ACTIVE",
    badge_color="#10b981",
)

# ── Executive Metrics Strip ──
render_metrics_strip([
    {"label": "Systems Online", "value": "3 / 3",  "color": "#10b981", "icon": "🟢"},
    {"label": "Detection Engine", "value": "Active", "color": "#00d4ff", "icon": "🔍"},
    {"label": "PQC Scanner",    "value": "Active", "color": "#8b5cf6", "icon": "🔐"},
    {"label": "Blockchain Anchor","value": "Ready", "color": "#f59e0b", "icon": "⛓️"},
])

st.markdown("<br/>", unsafe_allow_html=True)

# ── Section label ──
st.markdown("""
<div style="font-size:11px; color:#00d4ff; font-weight:700; letter-spacing:3px; text-transform:uppercase; margin-bottom:20px; font-family:'JetBrains Mono',monospace;">
    ▶ INTELLIGENCE MODULES
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SYSTEM CARDS
# ─────────────────────────────────────────────
CARD_CSS = """
<style>
.module-card {{
    background: linear-gradient(135deg, {bg1} 0%, {bg2} 100%);
    border: 1px solid {border};
    border-top: 3px solid {accent};
    border-radius: 16px;
    padding: 32px 28px;
    height: 100%;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}}
.module-card:hover {{
    transform: translateY(-4px);
    box-shadow: {glow};
}}
.module-card::before {{
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 150px; height: 150px;
    border-radius: 50%;
    background: radial-gradient(circle, {glow_bg} 0%, transparent 70%);
    pointer-events: none;
}}
.card-badge {{
    display: inline-block;
    background: {badge_bg};
    border: 1px solid {badge_border};
    border-radius: 20px;
    padding: 4px 12px;
    font-size: 10px;
    font-weight: 700;
    color: {accent};
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 16px;
    font-family: 'JetBrains Mono', monospace;
}}
.card-icon {{
    font-size: 38px;
    margin-bottom: 14px;
    display: block;
}}
.card-title {{
    font-size: 22px;
    font-weight: 800;
    color: {accent};
    margin-bottom: 12px;
    line-height: 1.2;
}}
.card-desc {{
    font-size: 14px;
    color: #94a3b8;
    line-height: 1.6;
    margin-bottom: 20px;
}}
.card-tags {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
}}
.tag {{
    background: rgba(255,255,255,0.05);
    border: 1px solid {border};
    border-radius: 6px;
    padding: 3px 9px;
    font-size: 10px;
    color: #64748b;
    font-family: 'JetBrains Mono', monospace;
}}
</style>
"""

cards = [
    {
        "key":    "chronotrace",
        "icon":   "🔗",
        "badge":  "AML INTELLIGENCE",
        "title":  "ChronoTrace",
        "desc":   "Graph-based AML detection with predictive cashout modeling and immutable blockchain audit anchoring.",
        "tags":   ["Graph Neural Nets", "AML Detection", "Blockchain Anchor", "Risk Scoring"],
        "btn":    "Launch ChronoTrace →",
        "url":    "https://chronotrace.streamlit.app",   # external deployment
        "page":   None,
        "accent": "#00d4ff",
        "bg1":    "#0a1628",
        "bg2":    "#0d1a2e",
        "border": "#1a3050",
        "glow":   "0 8px 32px rgba(0,212,255,0.15)",
        "glow_bg":"rgba(0,212,255,0.08)",
        "badge_bg":"rgba(0,212,255,0.1)",
        "badge_border":"rgba(0,212,255,0.3)",
    },
    {
        "key":    "quantum",
        "icon":   "🔐",
        "badge":  "POST-QUANTUM",
        "title":  "Quantum Proof System Scanner",
        "desc":   "Cryptographic exposure analysis and post-quantum vulnerability detection across your infrastructure.",
        "tags":   ["RSA/ECC Analysis", "NIST PQC", "Kyber/Dilithium", "Exposure Score"],
        "btn":    "Launch Quantum Scanner →",
        "url":    "https://qpss.vercel.app/",             # external deployment
        "page":   None,
        "accent": "#8b5cf6",
        "bg1":    "#130f23",
        "bg2":    "#180d2e",
        "border": "#2a1f4a",
        "glow":   "0 8px 32px rgba(139,92,246,0.15)",
        "glow_bg":"rgba(139,92,246,0.08)",
        "badge_bg":"rgba(139,92,246,0.1)",
        "badge_border":"rgba(139,92,246,0.3)",
    },
    {
        "key":    "ml",
        "icon":   "🤖",
        "badge":  "ML FRAUD DETECTION",
        "title":  "ML Transaction Safety Engine",
        "desc":   "Supervised ML model classifying transaction-level fraud probability in real time with full explainability.",
        "tags":   ["Random Forest", "XGBoost", "SHAP Values", "Real-time Scoring"],
        "btn":    "Launch ML Engine →",
        "url":    "https://ml-prediction0.streamlit.app/",  # external deployment
        "page":   None,
        "accent": "#10b981",
        "bg1":    "#091a15",
        "bg2":    "#0b1e19",
        "border": "#14382a",
        "glow":   "0 8px 32px rgba(16,185,129,0.15)",
        "glow_bg":"rgba(16,185,129,0.08)",
        "badge_bg":"rgba(16,185,129,0.1)",
        "badge_border":"rgba(16,185,129,0.3)",
    },
]

# Inject card CSS
for c in cards:
    st.markdown(CARD_CSS.format(**{k: v for k, v in c.items()}), unsafe_allow_html=True)

cols = st.columns(3, gap="large")
for col, card in zip(cols, cards):
    with col:
        tags_html = "".join(f'<span class="tag">{t}</span>' for t in card["tags"])
        # Show a small "hosted on" badge for external cards
        host_badge = ""
        if card["url"]:
            domain = card["url"].replace("https://","").replace("http://","").split("/")[0]
            host_badge = (
                f'<div style="font-size:10px;color:#475569;font-family:\'JetBrains Mono\',monospace;'
                f'margin-top:12px;">🔗 {domain}</div>'
            )
        st.markdown(
            f'<div class="module-card">'
            f'<div class="card-badge">{card["badge"]}</div>'
            f'<span class="card-icon">{card["icon"]}</span>'
            f'<div class="card-title">{card["title"]}</div>'
            f'<div class="card-desc">{card["desc"]}</div>'
            f'<div class="card-tags">{tags_html}</div>'
            f'{host_badge}'
            f'</div>',
            unsafe_allow_html=True,
        )

        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        if card["url"]:
            # External deployment — open in new tab
            st.link_button(card["btn"], card["url"], use_container_width=True)
        else:
            # Internal page navigation
            if st.button(card["btn"], key=f"btn_{card['key']}", use_container_width=True):
                st.switch_page(card["page"])

st.markdown("<br/>", unsafe_allow_html=True)
st.divider()

# ─────────────────────────────────────────────
#  PLATFORM ARCHITECTURE SECTION
# ─────────────────────────────────────────────
st.markdown("""
<div style="font-size:11px; color:#00d4ff; font-weight:700; letter-spacing:3px; text-transform:uppercase; margin:28px 0 20px 0; font-family:'JetBrains Mono',monospace;">
    ▶ PLATFORM ARCHITECTURE
</div>
""", unsafe_allow_html=True)

layers = [
    {
        "num": "Layer 1",
        "name": "ML Transaction Classification",
        "desc": "Real-time supervised learning pipeline scoring every transaction from 0–100% fraud probability using Random Forest / Gradient Boosting ensembles.",
        "icon": "🤖",
        "color": "#10b981",
        "tags": ["Supervised ML", "Ensemble Models", "Real-time Inference", "SHAP Explainability"],
    },
    {
        "num": "Layer 2",
        "name": "Graph-Based AML Intelligence",
        "desc": "NetworkX graph topology analysis exposing hidden money laundering rings, layering patterns, smurfing, and mule account clusters.",
        "icon": "🔗",
        "color": "#00d4ff",
        "tags": ["Graph Analytics", "Community Detection", "Typology Engine", "Risk Propagation"],
    },
    {
        "num": "Layer 3",
        "name": "Quantum Risk Scanner",
        "desc": "Automated cryptographic asset inventory with NIST PQC compliance mapping. Flags RSA-2048, ECC-256 and other quantum-vulnerable algorithms.",
        "icon": "🔐",
        "color": "#8b5cf6",
        "tags": ["NIST PQC", "Kyber/Dilithium", "Crypto Agility", "CVE Mapping"],
    },
    {
        "num": "Layer 4",
        "name": "Blockchain Audit Anchoring",
        "desc": "Immutable SHA-256 audit trail anchored to distributed ledger. Every detection event, model decision, and compliance report is cryptographically signed.",
        "icon": "⛓️",
        "color": "#f59e0b",
        "tags": ["SHA-256 Hashing", "Immutable Ledger", "Compliance Reports", "Chain of Custody"],
    },
]

for i, layer in enumerate(layers):
    tags_html = " ".join(
        f'<span style="background:rgba(255,255,255,0.04);border:1px solid #1e2d40;border-radius:5px;padding:2px 9px;font-size:10px;color:#64748b;font-family:JetBrains Mono,monospace;">{t}</span>'
        for t in layer["tags"]
    )
    connector = f'<div style="width:2px;height:24px;background:linear-gradient({layer["color"]},#1e2d40);margin-left:27px;"></div>' if i < len(layers) - 1 else ""

    st.markdown(f"""
    <div style="
        display:flex;
        align-items:flex-start;
        gap:20px;
        background:linear-gradient(135deg,#111827,#0d1117);
        border:1px solid #1e2d40;
        border-left:3px solid {layer['color']};
        border-radius:12px;
        padding:22px 26px;
        margin-bottom:12px;
        transition: transform 0.2s;
    ">
        <div style="
            width:44px;height:44px;
            border-radius:10px;
            background:rgba({','.join(str(int(layer['color'][i:i+2],16)) for i in (1,3,5))},0.12);
            border:1px solid rgba({','.join(str(int(layer['color'][i:i+2],16)) for i in (1,3,5))},0.3);
            display:flex;align-items:center;justify-content:center;
            font-size:22px;flex-shrink:0;
        ">{layer['icon']}</div>
        <div style="flex:1;">
            <div style="font-size:10px;color:{layer['color']};font-weight:700;letter-spacing:2px;text-transform:uppercase;font-family:'JetBrains Mono',monospace;margin-bottom:4px;">
                {layer['num']}
            </div>
            <div style="font-size:16px;font-weight:700;color:#f1f5f9;margin-bottom:8px;">{layer['name']}</div>
            <div style="font-size:13px;color:#94a3b8;line-height:1.55;margin-bottom:12px;">{layer['desc']}</div>
            <div style="display:flex;flex-wrap:wrap;gap:6px;">{tags_html}</div>
        </div>
    </div>
    {connector}
    """, unsafe_allow_html=True)

render_footer()
