"""
Quantum Proof System Scanner — Post-Quantum Cryptography Vulnerability Detection
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import random
import time

from utils import (
    set_page_config, inject_theme, render_sidebar, render_header,
    render_metrics_strip, render_footer, init_session_state,
    feature_disabled, get_secret,
)

set_page_config("Quantum Scanner — PQC Vulnerability Analysis", "🔐")
inject_theme()
init_session_state()
render_sidebar(active_page="QuantumScanner")

render_header(
    title="Quantum Proof System Scanner",
    subtitle="Cryptographic exposure analysis and post-quantum vulnerability detection across infrastructure assets.",
    icon="🔐",
    badge_text="SCANNER ACTIVE",
    badge_color="#8b5cf6",
)

render_metrics_strip([
    {"label": "Assets Scanned",   "value": "1,247",  "color": "#8b5cf6", "icon": "🔍"},
    {"label": "Vulnerable",       "value": "318",    "color": "#ef4444", "icon": "⚠️"},
    {"label": "PQC-Ready",        "value": "612",    "color": "#10b981", "icon": "✅"},
    {"label": "Exposure Score",   "value": "67/100", "color": "#f59e0b", "icon": "📊"},
])

st.markdown("<br/>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(
    ["🔍 Asset Inventory", "📊 Exposure Dashboard", "🛡️ NIST PQC Migration", "⚡ Live Scan"]
)

ALGORITHMS = {
    "RSA-2048":    {"quantum_risk": "CRITICAL", "key_size": 2048, "nist_status": "Deprecated",   "pqc_alt": "Kyber-1024",  "pqc_category": "KEM"},
    "RSA-4096":    {"quantum_risk": "HIGH",     "key_size": 4096, "nist_status": "Deprecated",   "pqc_alt": "Kyber-1024",  "pqc_category": "KEM"},
    "ECDSA-P256":  {"quantum_risk": "HIGH",     "key_size": 256,  "nist_status": "Deprecated",   "pqc_alt": "Dilithium-3", "pqc_category": "Signature"},
    "ECDSA-P384":  {"quantum_risk": "HIGH",     "key_size": 384,  "nist_status": "Deprecated",   "pqc_alt": "Dilithium-5", "pqc_category": "Signature"},
    "DSA-2048":    {"quantum_risk": "CRITICAL", "key_size": 2048, "nist_status": "Deprecated",   "pqc_alt": "Falcon-512",  "pqc_category": "Signature"},
    "AES-128":     {"quantum_risk": "MEDIUM",   "key_size": 128,  "nist_status": "Use AES-256",  "pqc_alt": "AES-256",     "pqc_category": "Symmetric"},
    "AES-256":     {"quantum_risk": "LOW",      "key_size": 256,  "nist_status": "Approved",     "pqc_alt": "AES-256",     "pqc_category": "Symmetric"},
    "SHA-256":     {"quantum_risk": "MEDIUM",   "key_size": 256,  "nist_status": "Use SHA-384+", "pqc_alt": "SHA-512",     "pqc_category": "Hash"},
    "SHA-512":     {"quantum_risk": "LOW",      "key_size": 512,  "nist_status": "Approved",     "pqc_alt": "SHA-512",     "pqc_category": "Hash"},
    "Kyber-768":   {"quantum_risk": "LOW",      "key_size": 768,  "nist_status": "FIPS-203",     "pqc_alt": "PQC native",  "pqc_category": "KEM"},
    "Dilithium-3": {"quantum_risk": "LOW",      "key_size": 2528, "nist_status": "FIPS-204",     "pqc_alt": "PQC native",  "pqc_category": "Signature"},
    "Falcon-512":  {"quantum_risk": "LOW",      "key_size": 897,  "nist_status": "FIPS-206",     "pqc_alt": "PQC native",  "pqc_category": "Signature"},
    "3DES":        {"quantum_risk": "CRITICAL", "key_size": 112,  "nist_status": "End-of-Life",  "pqc_alt": "AES-256",     "pqc_category": "Symmetric"},
}

RISK_CLR = {"CRITICAL": "#dc2626", "HIGH": "#ef4444", "MEDIUM": "#f59e0b", "LOW": "#10b981"}
SYSTEMS   = ["Payment Gateway","Core Banking","Identity Service","API Gateway","KYC Service","Data Lake","Reporting","VPN"]
ATYPES    = ["TLS Certificate","JWT Signing","Database Encryption","API Auth","File Signing","PKI Root"]


@st.cache_data(ttl=600)
def gen_assets(n=150, seed=7):
    random.seed(seed); np.random.seed(seed)
    algos = list(ALGORITHMS.keys())
    rows = []
    for i in range(n):
        algo = random.choice(algos)
        info = ALGORITHMS[algo]
        rows.append({
            "Asset ID":     f"ASSET-{i+1:04d}",
            "System":       random.choice(SYSTEMS),
            "Asset Type":   random.choice(ATYPES),
            "Algorithm":    algo,
            "Key Size":     info["key_size"],
            "Quantum Risk": info["quantum_risk"],
            "NIST Status":  info["nist_status"],
            "PQC Alt":      info["pqc_alt"],
            "PQC Category": info["pqc_category"],
            "Age (Days)":   random.randint(30, 1800),
            "Expiry":       (datetime.utcnow() + pd.Timedelta(days=random.randint(10,730))).strftime("%Y-%m-%d"),
        })
    return pd.DataFrame(rows)


# ── Tab 1: Asset Inventory ──
with tab1:
    st.markdown("#### 🔍 Cryptographic Asset Inventory")
    df = gen_assets()
    c1, c2, c3 = st.columns(3)
    with c1: risk_f  = st.multiselect("Risk", ["CRITICAL","HIGH","MEDIUM","LOW"], default=["CRITICAL","HIGH"], key="qr")
    with c2: cat_f   = st.multiselect("Category", df["PQC Category"].unique().tolist(), key="qc")
    with c3: sys_f   = st.multiselect("System", df["System"].unique().tolist(), key="qs")
    fd = df.copy()
    if risk_f: fd = fd[fd["Quantum Risk"].isin(risk_f)]
    if cat_f:  fd = fd[fd["PQC Category"].isin(cat_f)]
    if sys_f:  fd = fd[fd["System"].isin(sys_f)]
    st.markdown(f"<div style='font-size:13px;color:#94a3b8;margin-bottom:10px;'>Showing <b style='color:#8b5cf6;'>{len(fd)}</b> / {len(df)} assets</div>", unsafe_allow_html=True)
    st.dataframe(fd, use_container_width=True, hide_index=True)


# ── Tab 2: Exposure Dashboard ──
with tab2:
    st.markdown("#### 📊 Post-Quantum Exposure Dashboard")
    df2 = gen_assets()
    counts = df2.groupby(["PQC Category","Quantum Risk"]).size().reset_index(name="count")
    fig_sun = px.sunburst(counts, path=["PQC Category","Quantum Risk"], values="count",
                          color="Quantum Risk", color_discrete_map=RISK_CLR, title="Exposure by Category & Risk")
    fig_sun.update_layout(paper_bgcolor="#0d1117", font=dict(color="#94a3b8",family="Inter"),
                          title_font_color="#f1f5f9", height=420, margin=dict(t=50,l=0,r=0,b=0))

    rl = ["CRITICAL","HIGH","MEDIUM","LOW"]
    rc = df2["Quantum Risk"].value_counts().reindex(rl, fill_value=0).reset_index()
    rc.columns = ["Risk Level","Count"]
    fig_bar = px.bar(rc, x="Risk Level", y="Count", color="Risk Level",
                     color_discrete_map=RISK_CLR, title="Asset Count by Risk")
    fig_bar.update_layout(paper_bgcolor="#0d1117", plot_bgcolor="#111827",
                          font=dict(color="#94a3b8",family="Inter"), title_font_color="#f1f5f9",
                          xaxis=dict(gridcolor="#1e2d40"), yaxis=dict(gridcolor="#1e2d40"),
                          showlegend=False, height=380)

    col_a, col_b = st.columns(2)
    with col_a: st.plotly_chart(fig_sun, use_container_width=True)
    with col_b: st.plotly_chart(fig_bar, use_container_width=True)

    sys_sum = df2.groupby("System").apply(lambda g: pd.Series({
        "Total": len(g),
        "Critical": (g["Quantum Risk"]=="CRITICAL").sum(),
        "High": (g["Quantum Risk"]=="HIGH").sum(),
        "PQC Ready": (g["Quantum Risk"]=="LOW").sum(),
    })).reset_index()
    sys_sum["Exposure %"] = ((sys_sum["Critical"]*2+sys_sum["High"])/(sys_sum["Total"]*2)*100).round(1).astype(str)+"%"
    st.markdown("#### 🏛️ System-Level Summary"); st.dataframe(sys_sum, use_container_width=True, hide_index=True)

    heat = df2.groupby(["Algorithm","System"]).size().unstack(fill_value=0)
    fig_h = px.imshow(heat, color_continuous_scale="Blues", title="Algorithm × System Heatmap", aspect="auto")
    fig_h.update_layout(paper_bgcolor="#0d1117", font=dict(color="#94a3b8",family="Inter"),
                        title_font_color="#f1f5f9", height=400)
    st.plotly_chart(fig_h, use_container_width=True)


# ── Tab 3: NIST PQC Migration ──
with tab3:
    st.markdown("#### 🛡️ NIST PQC Migration Roadmap")
    for s in [
        {"std":"FIPS 203 — ML-KEM (Kyber)","purpose":"Key Encapsulation","replaces":"RSA, ECDH",
         "variants":"Kyber-512 · Kyber-768 · Kyber-1024","status":"✅ Finalized 2024","color":"#10b981","pri":"HIGH"},
        {"std":"FIPS 204 — ML-DSA (Dilithium)","purpose":"Digital Signature","replaces":"RSA-PSS, ECDSA",
         "variants":"Dilithium-2 · Dilithium-3 · Dilithium-5","status":"✅ Finalized 2024","color":"#00d4ff","pri":"HIGH"},
        {"std":"FIPS 205 — SLH-DSA (SPHINCS+)","purpose":"Hash-Based Signature","replaces":"ECDSA (fallback)",
         "variants":"SPHINCS+-128f · SPHINCS+-256s","status":"✅ Finalized 2024","color":"#8b5cf6","pri":"MEDIUM"},
        {"std":"FIPS 206 — FN-DSA (Falcon)","purpose":"Lattice Signature","replaces":"ECDSA (compact)",
         "variants":"Falcon-512 · Falcon-1024","status":"🕐 Draft 2024","color":"#f59e0b","pri":"MEDIUM"},
    ]:
        st.markdown(f"""
        <div style="background:#111827;border:1px solid #1e2d40;border-left:4px solid {s['color']};
             border-radius:12px;padding:20px 26px;margin-bottom:12px;">
            <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:8px;">
                <div>
                    <div style="font-size:16px;font-weight:700;color:#f1f5f9;margin-bottom:4px;">{s['std']}</div>
                    <div style="font-size:13px;color:#94a3b8;margin-bottom:6px;">
                        <b style="color:{s['color']};">Purpose:</b> {s['purpose']} &nbsp;·&nbsp;
                        <b style="color:{s['color']};">Replaces:</b> {s['replaces']}
                    </div>
                    <div style="font-size:11px;color:#64748b;font-family:'JetBrains Mono',monospace;">{s['variants']}</div>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:11px;font-weight:700;color:{s['color']};border:1px solid {s['color']};
                         border-radius:20px;padding:4px 12px;display:inline-block;">{s['pri']} PRIORITY</div>
                    <div style="font-size:11px;color:#64748b;margin-top:6px;">{s['status']}</div>
                </div>
            </div>
        </div>""", unsafe_allow_html=True)

    df3 = gen_assets()
    mg = df3.groupby("System").apply(lambda g: pd.Series({
        "PQC Migrated": (g["Quantum Risk"]=="LOW").sum(),
        "Total": len(g)
    })).reset_index()
    mg["Progress %"] = (mg["PQC Migrated"]/mg["Total"]*100).round(1)
    fig_p = px.bar(mg, y="System", x="Progress %", orientation="h", color="Progress %",
                   color_continuous_scale=["#ef4444","#f59e0b","#10b981"], range_color=[0,100],
                   title="PQC Migration Progress (%)")
    fig_p.update_layout(paper_bgcolor="#0d1117", plot_bgcolor="#111827",
                        font=dict(color="#94a3b8",family="Inter"), title_font_color="#f1f5f9",
                        xaxis=dict(gridcolor="#1e2d40"), yaxis=dict(gridcolor="#1e2d40"), height=380)
    st.plotly_chart(fig_p, use_container_width=True)


# ── Tab 4: Live Scan ──
with tab4:
    st.markdown("#### ⚡ Live Cryptographic Asset Scan")

    if not get_secret("gemini.api_key"):
        feature_disabled("AI-Powered Scan Recommendation (Gemini)")
        st.markdown("<br/>", unsafe_allow_html=True)

    target = st.text_input("Target System / Hostname", "payment-gateway.internal", key="q_target")
    if st.button("🔍 Run Quantum Vulnerability Scan", key="q_scan_btn", use_container_width=True):
        prog = st.progress(0, text="Initializing...")
        for i, txt in enumerate(["Resolving assets...","Classifying algorithms...","Mapping NIST PQC...","Computing score...","Generating report..."]):
            time.sleep(0.35); prog.progress((i+1)*20, text=txt)
        prog.empty()

        if not isinstance(st.session_state.pqc_scan_results, dict):
            st.session_state.pqc_scan_results = {}

        st.session_state.pqc_scan_results[target] = {
            "ts": datetime.utcnow().isoformat()[:19],
            "exposure_score": random.randint(45, 95),
            "critical": random.randint(2, 12),
            "high": random.randint(5, 20),
            "total": random.randint(30, 80),
        }
        r = st.session_state.pqc_scan_results[target]
        st.success(f"✅ Scan complete for `{target}`")
        ecols = st.columns(4)
        for ec, (lab, val, col) in zip(ecols, [
            ("Exposure Score", f"{r['exposure_score']}/100", "#f59e0b"),
            ("Critical Issues", str(r["critical"]), "#dc2626"),
            ("High Issues", str(r["high"]), "#ef4444"),
            ("Assets Scanned", str(r["total"]), "#8b5cf6"),
        ]):
            ec.markdown(f"""<div style="background:#111827;border:1px solid #1e2d40;border-top:2px solid {col};
                border-radius:10px;padding:14px;text-align:center;">
                <div style="font-size:20px;font-weight:800;color:{col};font-family:'JetBrains Mono',monospace;">{val}</div>
                <div style="font-size:10px;color:#64748b;text-transform:uppercase;letter-spacing:1px;margin-top:4px;">{lab}</div>
            </div>""", unsafe_allow_html=True)

    if isinstance(st.session_state.pqc_scan_results, dict) and st.session_state.pqc_scan_results:
        st.markdown("#### 📋 Session Scan History")
        rows = [{"System": k, **v} for k, v in st.session_state.pqc_scan_results.items()]
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

render_footer()
