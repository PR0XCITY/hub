"""
ChronoTrace Intelligence Suite — Shared Design System & Utilities
Consistent dark fintech theme, reusable layout components, sidebar navigation.
"""

import streamlit as st
from datetime import datetime


# ─────────────────────────────────────────────
#  THEME — Injected CSS
# ─────────────────────────────────────────────
DARK_THEME_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;600&display=swap');

/* ── Root tokens ── */
:root {
    --bg-primary:    #07080d;
    --bg-secondary:  #0d1117;
    --bg-card:       #111827;
    --bg-card-hover: #1a2332;
    --border:        #1e2d40;
    --border-bright: #2a3f5a;
    --accent-cyan:   #00d4ff;
    --accent-blue:   #3b82f6;
    --accent-purple: #8b5cf6;
    --accent-green:  #10b981;
    --accent-amber:  #f59e0b;
    --accent-red:    #ef4444;
    --text-primary:  #f1f5f9;
    --text-secondary:#94a3b8;
    --text-muted:    #475569;
    --glow-cyan:     0 0 20px rgba(0, 212, 255, 0.25);
    --glow-blue:     0 0 20px rgba(59, 130, 246, 0.25);
    --glow-purple:   0 0 20px rgba(139, 92, 246, 0.25);
}

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
    background-color: var(--bg-primary) !important;
    color: var(--text-primary) !important;
}

.stApp {
    background: linear-gradient(135deg, #07080d 0%, #0a0f1a 50%, #07080d 100%) !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0b0f1a 0%, #0d1117 100%) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] .stButton button {
    width: 100% !important;
    text-align: left !important;
    background: transparent !important;
    border: 1px solid transparent !important;
    color: var(--text-secondary) !important;
    padding: 10px 14px !important;
    border-radius: 8px !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    transition: all 0.2s ease !important;
    margin-bottom: 4px !important;
}
[data-testid="stSidebar"] .stButton button:hover {
    background: rgba(0, 212, 255, 0.08) !important;
    border-color: rgba(0, 212, 255, 0.3) !important;
    color: var(--accent-cyan) !important;
}

/* ── Main buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #1a2d4a 0%, #0f1f35 100%) !important;
    color: var(--accent-cyan) !important;
    border: 1px solid rgba(0, 212, 255, 0.4) !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    padding: 10px 24px !important;
    transition: all 0.25s ease !important;
    letter-spacing: 0.3px;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #22385c 0%, #1a2d4a 100%) !important;
    border-color: var(--accent-cyan) !important;
    box-shadow: var(--glow-cyan) !important;
    transform: translateY(-1px) !important;
}

/* ── Metrics ── */
[data-testid="stMetric"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 16px !important;
}
[data-testid="stMetricLabel"] { color: var(--text-secondary) !important; font-size: 12px !important; }
[data-testid="stMetricValue"] { color: var(--accent-cyan) !important; font-size: 22px !important; font-weight: 700 !important; }

/* ── Divider ── */
hr { border-color: var(--border) !important; }

/* ── Expander ── */
.streamlit-expanderHeader {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
}

/* ── Tables ── */
[data-testid="stTable"] { background: var(--bg-card) !important; border-color: var(--border) !important; }

/* ── Input fields ── */
.stTextInput input, .stNumberInput input, .stSelectbox select, .stSlider {
    background: var(--bg-secondary) !important;
    border-color: var(--border) !important;
    color: var(--text-primary) !important;
    border-radius: 8px !important;
}

/* ── Hide Streamlit branding ── */
#MainMenu, footer, header { visibility: hidden !important; }
.stDeployButton { display: none !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; background: var(--bg-primary); }
::-webkit-scrollbar-thumb { background: #1e2d40; border-radius: 10px; }

/* ── Animations ── */
@keyframes pulse-glow {
    0%, 100% { box-shadow: 0 0 8px rgba(0,212,255,0.3); }
    50% { box-shadow: 0 0 20px rgba(0,212,255,0.6); }
}
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
}
.fade-in { animation: fadeInUp 0.4s ease forwards; }
</style>
"""


# ─────────────────────────────────────────────
#  PAGE CONFIG HELPER
# ─────────────────────────────────────────────
def set_page_config(title: str = "ChronoTrace Intelligence Suite", icon: str = "⚡"):
    try:
        st.set_page_config(
            page_title=title,
            page_icon=icon,
            layout="wide",
            initial_sidebar_state="collapsed",
        )
    except Exception:
        pass  # Already set


# ─────────────────────────────────────────────
#  INJECT THEME
# ─────────────────────────────────────────────
def inject_theme():
    st.markdown(DARK_THEME_CSS, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  SIDEBAR NAVIGATION
# ─────────────────────────────────────────────
def render_sidebar(active_page: str = "Home"):
    with st.sidebar:
        st.markdown("""
        <div style="padding: 20px 0 10px 0;">
            <div style="font-family:'JetBrains Mono',monospace; font-size:11px; color:#00d4ff; letter-spacing:2px; text-transform:uppercase; margin-bottom:6px;">
                ⚡ ChronoTrace Suite
            </div>
            <div style="font-size:11px; color:#475569;">Intelligence Platform v2.0</div>
        </div>
        """, unsafe_allow_html=True)

        st.divider()

        nav_items = [
            ("🏠", "Home", "portal"),
            ("🔍", "ChronoTrace", "pages/ChronoTrace"),
            ("🔐", "Quantum Scanner", "pages/QuantumScanner"),
            ("🤖", "ML Engine", "pages/MLEngine"),
        ]

        for icon, label, page_path in nav_items:
            is_active = label.lower().replace(" ", "") == active_page.lower().replace(" ", "")
            btn_style = "active-nav" if is_active else ""

            if is_active:
                st.markdown(f"""
                <div style="
                    background: linear-gradient(90deg, rgba(0,212,255,0.12) 0%, transparent 100%);
                    border-left: 3px solid #00d4ff;
                    border-radius: 0 8px 8px 0;
                    padding: 10px 14px;
                    margin-bottom: 4px;
                    color: #00d4ff;
                    font-size: 14px;
                    font-weight: 600;
                ">
                    {icon} {label}
                </div>
                """, unsafe_allow_html=True)
            else:
                if st.button(f"{icon} {label}", key=f"nav_{label}", use_container_width=True):
                    if page_path == "portal":
                        st.switch_page("portal.py")
                    else:
                        st.switch_page(f"{page_path}.py")

        st.divider()

        # System status panel
        st.markdown("""
        <div style="padding: 12px; background: rgba(16,185,129,0.08); border: 1px solid rgba(16,185,129,0.25); border-radius: 10px; margin-top: 8px;">
            <div style="font-size:11px; font-weight:700; color:#10b981; text-transform:uppercase; letter-spacing:1px; margin-bottom:10px;">
                ● SYSTEM STATUS
            </div>
            <div style="font-size:12px; color:#94a3b8; line-height:2;">
                🟢 Detection Engine<br/>
                🟢 PQC Scanner<br/>
                🟢 ML Classification<br/>
                🟡 Blockchain Anchor
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br/>", unsafe_allow_html=True)
        now = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
        st.markdown(f"""
        <div style="font-size:10px; color:#334155; text-align:center; font-family:'JetBrains Mono',monospace;">
            {now}
        </div>
        """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  PAGE HEADER
# ─────────────────────────────────────────────
def render_header(
    title: str,
    subtitle: str,
    icon: str = "⚡",
    badge_text: str = "ACTIVE",
    badge_color: str = "#10b981"
):
    now_str = datetime.utcnow().strftime("%Y-%m-%d  %H:%M:%S UTC")
    html = (
        '<div class="fade-in" style="'
        'background:linear-gradient(135deg,#0d1117 0%,#111827 100%);'
        'border:1px solid #1e2d40;border-radius:16px;'
        'padding:36px 40px;margin-bottom:28px;position:relative;overflow:hidden;">'
        '<div style="position:absolute;top:0;right:0;width:300px;height:300px;'
        'background:radial-gradient(circle at 80% 20%,rgba(0,212,255,0.06) 0%,transparent 60%);'
        'pointer-events:none;"></div>'
        '<div style="display:flex;align-items:flex-start;justify-content:space-between;flex-wrap:wrap;gap:16px;">'
        '<div>'
        f'<div style="font-size:13px;color:#00d4ff;font-weight:600;letter-spacing:3px;'
        f'text-transform:uppercase;margin-bottom:8px;font-family:\'JetBrains Mono\',monospace;">'
        f'{icon} CHRONOTRACE INTELLIGENCE SUITE</div>'
        f'<h1 style="font-size:clamp(26px,4vw,42px);font-weight:900;'
        'background:linear-gradient(135deg,#f1f5f9 0%,#00d4ff 100%);'
        '-webkit-background-clip:text;-webkit-text-fill-color:transparent;'
        f'background-clip:text;margin:0 0 10px 0;line-height:1.1;">{title}</h1>'
        f'<div style="font-size:15px;color:#94a3b8;font-weight:400;max-width:600px;line-height:1.5;">'
        f'{subtitle}</div>'
        '</div>'
        '<div style="text-align:right;flex-shrink:0;">'
        f'<div style="display:inline-flex;align-items:center;gap:8px;'
        'background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.35);'
        f'border-radius:20px;padding:7px 18px;font-size:12px;font-weight:700;color:{badge_color};'
        'text-transform:uppercase;letter-spacing:2px;'
        'animation:pulse-glow 2.5s ease-in-out infinite;margin-bottom:10px;">'
        f'<span style="width:7px;height:7px;border-radius:50%;background:{badge_color};display:inline-block;"></span>'
        f' {badge_text}</div>'
        f'<div style="font-size:11px;color:#475569;font-family:\'JetBrains Mono\',monospace;display:block;margin-top:6px;">'
        f'{now_str}</div>'
        '</div>'
        '</div>'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  METRICS STRIP
# ─────────────────────────────────────────────
def render_metrics_strip(metrics: list[dict]):
    """
    metrics: list of dicts with keys: label, value, color (optional), icon (optional)
    """
    cols = st.columns(len(metrics))
    for col, m in zip(cols, metrics):
        color = m.get("color", "#00d4ff")
        icon = m.get("icon", "◈")
        with col:
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, #111827 0%, #0d1117 100%);
                border: 1px solid #1e2d40;
                border-top: 2px solid {color};
                border-radius: 12px;
                padding: 18px 20px;
                text-align: center;
                transition: all 0.25s ease;
            ">
                <div style="font-size:22px; margin-bottom:6px;">{icon}</div>
                <div style="font-size:20px; font-weight:800; color:{color}; font-family:'JetBrains Mono',monospace;">
                    {m['value']}
                </div>
                <div style="font-size:11px; color:#64748b; text-transform:uppercase; letter-spacing:1.2px; margin-top:5px; font-weight:500;">
                    {m['label']}
                </div>
            </div>
            """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  FEATURE DISABLED BANNER
# ─────────────────────────────────────────────
def feature_disabled(feature_name: str = "This Feature"):
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, rgba(245,158,11,0.08), rgba(245,158,11,0.04));
        border: 1px solid rgba(245,158,11,0.3);
        border-left: 4px solid #f59e0b;
        border-radius: 12px;
        padding: 20px 24px;
        display:flex;
        align-items:center;
        gap: 16px;
    ">
        <div style="font-size:28px;">⚠️</div>
        <div>
            <div style="font-size:15px; font-weight:700; color:#f59e0b; margin-bottom:4px;">
                Feature Disabled – Missing Configuration
            </div>
            <div style="font-size:13px; color:#94a3b8;">
                <strong>{feature_name}</strong> requires secrets configuration (API key / RPC endpoint / private key).
                Add the required values to <code style="background:#1e2d40;padding:2px 6px;border-radius:4px;">.streamlit/secrets.toml</code>
                or Streamlit Cloud's <em>Secrets</em> panel.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────
def render_footer():
    st.markdown("<br/><br/>", unsafe_allow_html=True)
    st.markdown("""
    <hr style="border-color:#1e2d40; margin:0 0 20px 0;"/>
    <div style="text-align:center; padding:10px 0 30px 0;">
        <div style="font-size:12px; color:#334155; font-family:'JetBrains Mono',monospace; letter-spacing:1px;">
            ⚡ ChronoTrace Intelligence Suite &nbsp;|&nbsp; Predictive Financial Crime & Post-Quantum Risk Platform
        </div>
        <div style="font-size:11px; color:#1e293b; margin-top:5px;">
            Confidential &amp; Proprietary · For Institutional Use Only
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  SAFE SECRET FETCH
# ─────────────────────────────────────────────
def get_secret(key_path: str, default=None):
    """Safely retrieve a nested secret. key_path like 'gemini.api_key'"""
    try:
        keys = key_path.split(".")
        obj = st.secrets
        for k in keys:
            obj = obj[k]
        return obj
    except Exception:
        return default


# ─────────────────────────────────────────────
#  SESSION STATE INIT
# ─────────────────────────────────────────────
def init_session_state():
    defaults = {
        "chronotrace_results": None,
        "pqc_scan_results": None,
        "ml_predictions": None,
        "ml_model_trained": False,
        "selected_network_nodes": 50,
        "risk_threshold": 0.65,
        "scan_history": [],
        "page_visits": 0,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val
