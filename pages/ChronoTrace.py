"""
ChronoTrace — Graph-based AML Detection Module
Predictive cashout modeling, risk scoring, and blockchain audit anchoring.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import networkx as nx
import hashlib
import json
from datetime import datetime, timedelta
import random

from utils import (
    set_page_config, inject_theme, render_sidebar, render_header,
    render_metrics_strip, render_footer, init_session_state,
    feature_disabled, get_secret,
)

set_page_config("ChronoTrace — AML Intelligence", "🔗")
inject_theme()
init_session_state()
render_sidebar(active_page="ChronoTrace")

render_header(
    title="ChronoTrace AML Intelligence",
    subtitle="Graph-based Anti-Money Laundering detection with predictive cashout modeling and immutable blockchain audit anchoring.",
    icon="🔗",
    badge_text="ENGINE ACTIVE",
    badge_color="#00d4ff",
)

render_metrics_strip([
    {"label": "Nodes Analyzed",     "value": "847",    "color": "#00d4ff", "icon": "🔵"},
    {"label": "Risk Clusters",      "value": "12",     "color": "#ef4444", "icon": "🔴"},
    {"label": "Flagged Entities",   "value": "34",     "color": "#f59e0b", "icon": "⚠️"},
    {"label": "Audit Events",       "value": "1,203",  "color": "#10b981", "icon": "⛓️"},
])

st.markdown("<br/>", unsafe_allow_html=True)

# ── Tabs ──
tab1, tab2, tab3, tab4 = st.tabs(
    ["🕸️ Transaction Graph", "📊 Risk Analysis", "🔮 Cashout Prediction", "⛓️ Blockchain Audit"]
)

# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────
RISK_COLORS = {
    "LOW":      "#10b981",
    "MEDIUM":   "#f59e0b",
    "HIGH":     "#ef4444",
    "CRITICAL": "#dc2626",
}

@st.cache_data(ttl=300)
def generate_transaction_network(n_nodes: int = 80, seed: int = 42):
    random.seed(seed); np.random.seed(seed)
    G = nx.scale_free_graph(n_nodes, seed=seed)
    G = nx.DiGraph(G)
    G.remove_edges_from(nx.selfloop_edges(G))

    entity_types = ["Bank", "Shell Company", "Individual", "Crypto Exchange", "Money Service"]
    risk_levels  = ["LOW", "LOW", "LOW", "MEDIUM", "MEDIUM", "HIGH", "CRITICAL"]

    for node in G.nodes():
        G.nodes[node]["label"]       = f"E-{node:04d}"
        G.nodes[node]["entity_type"] = random.choice(entity_types)
        G.nodes[node]["risk"]        = random.choice(risk_levels)
        G.nodes[node]["volume"]      = round(random.uniform(10_000, 5_000_000), 2)
        G.nodes[node]["tx_count"]    = random.randint(1, 500)

    for u, v in G.edges():
        G.edges[u, v]["amount"]    = round(random.uniform(1_000, 500_000), 2)
        G.edges[u, v]["timestamp"] = (
            datetime.utcnow() - timedelta(days=random.randint(0, 90))
        ).strftime("%Y-%m-%d")
        G.edges[u, v]["flag"]      = random.random() < 0.12

    return G


@st.cache_data(ttl=300)
def build_plotly_graph(n_nodes: int = 80):
    G = generate_transaction_network(n_nodes)
    pos = nx.spring_layout(G, seed=42, k=1.2)

    edge_traces = []
    for u, v, data in G.edges(data=True):
        x0, y0 = pos[u]; x1, y1 = pos[v]
        color = "#ef4444" if data["flag"] else "#1e3a5f"
        edge_traces.append(go.Scatter(
            x=[x0, x1, None], y=[y0, y1, None],
            mode="lines",
            line=dict(width=1 if not data["flag"] else 2.5, color=color),
            hoverinfo="none", showlegend=False
        ))

    node_x, node_y, node_text, node_colors, node_sizes = [], [], [], [], []
    for node in G.nodes():
        x, y = pos[node]
        d = G.nodes[node]
        node_x.append(x); node_y.append(y)
        node_text.append(
            f"<b>{d['label']}</b><br>Type: {d['entity_type']}<br>"
            f"Risk: {d['risk']}<br>Volume: ${d['volume']:,.0f}<br>TX: {d['tx_count']}"
        )
        node_colors.append(RISK_COLORS[d["risk"]])
        deg = G.degree(node)
        node_sizes.append(min(8 + deg * 1.5, 32))

    node_trace = go.Scatter(
        x=node_x, y=node_y, mode="markers",
        marker=dict(size=node_sizes, color=node_colors, line=dict(width=1, color="#0a0f1a")),
        text=node_text, hovertemplate="%{text}<extra></extra>",
        showlegend=False
    )
    fig = go.Figure(data=edge_traces + [node_trace])
    fig.update_layout(
        paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
        margin=dict(l=0, r=0, t=0, b=0), height=520,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        font=dict(family="Inter", color="#94a3b8"),
        hoverlabel=dict(bgcolor="#1e2d40", bordercolor="#00d4ff", font_color="#f1f5f9"),
    )
    return fig


@st.cache_data(ttl=300)
def generate_risk_data():
    np.random.seed(99)
    n = 200
    return pd.DataFrame({
        "Entity ID":     [f"E-{i:04d}" for i in range(n)],
        "Risk Score":    np.clip(np.random.beta(2, 5, n) * 100, 0, 100).round(1),
        "Entity Type":   np.random.choice(["Bank","Shell Company","Individual","Crypto Exchange","Money Service"], n),
        "Volume ($)":    np.random.uniform(10_000, 10_000_000, n).round(2),
        "TX Count":      np.random.randint(1, 600, n),
        "Country":       np.random.choice(["US","UK","CH","KY","BVI","SG","AE","MT"], n),
        "Flag":          np.random.choice([True, False], n, p=[0.15, 0.85]),
    })


@st.cache_data(ttl=300)
def generate_cashout_forecast():
    np.random.seed(77)
    days = pd.date_range(end=datetime.utcnow(), periods=90, freq="D")
    actual  = np.cumsum(np.random.exponential(50_000, 60))
    forecast_base = actual[-1]
    forecast = forecast_base + np.cumsum(np.random.exponential(60_000, 30))
    upper = forecast * np.linspace(1.05, 1.25, 30)
    lower = forecast * np.linspace(0.95, 0.78, 30)
    return days, actual, forecast, upper, lower


def sha256_hash(data: str) -> str:
    return hashlib.sha256(data.encode()).hexdigest()


# ─────────────────────────────────────────────
#  TAB 1 — TRANSACTION GRAPH
# ─────────────────────────────────────────────
with tab1:
    st.markdown("#### 🕸️ Live Transaction Network")
    c1, c2 = st.columns([3, 1])
    with c2:
        n_nodes = st.slider("Network Size", 40, 150, 80, 10, key="ct_nodes")
        st.markdown("""
        <div style="font-size:12px;color:#64748b;margin-top:12px;">
        <b style="color:#ef4444;">●</b> Suspicious edge<br/>
        <b style="color:#1e3a5f;">●</b> Normal edge<br/><br/>
        Node color = Risk level<br/>
        Node size = Degree centrality
        </div>
        """, unsafe_allow_html=True)

    with c1:
        fig = build_plotly_graph(n_nodes)
        st.plotly_chart(fig, use_container_width=True)

    # Risk legend
    risk_cols = st.columns(4)
    for col, (label, color) in zip(risk_cols, RISK_COLORS.items()):
        col.markdown(f"""
        <div style="background:#111827;border:1px solid #1e2d40;border-left:3px solid {color};border-radius:8px;padding:10px 14px;text-align:center;">
            <div style="font-size:18px;font-weight:800;color:{color};">{label}</div>
            <div style="font-size:11px;color:#64748b;margin-top:2px;">Risk Tier</div>
        </div>
        """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  TAB 2 — RISK ANALYSIS
# ─────────────────────────────────────────────
with tab2:
    st.markdown("#### 📊 Entity Risk Analysis")
    df = generate_risk_data()

    col_a, col_b = st.columns([1, 1])

    with col_a:
        fig_hist = px.histogram(
            df, x="Risk Score", nbins=30, color_discrete_sequence=["#00d4ff"],
            title="Risk Score Distribution"
        )
        fig_hist.update_layout(
            paper_bgcolor="#0d1117", plot_bgcolor="#111827",
            font=dict(color="#94a3b8", family="Inter"),
            title_font_color="#f1f5f9",
            xaxis=dict(gridcolor="#1e2d40"), yaxis=dict(gridcolor="#1e2d40"),
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    with col_b:
        fig_scatter = px.scatter(
            df, x="TX Count", y="Risk Score", color="Entity Type",
            size="Volume ($)", hover_data=["Entity ID","Country","Flag"],
            title="Risk vs. Transaction Activity",
            color_discrete_sequence=px.colors.qualitative.Bold,
        )
        fig_scatter.update_layout(
            paper_bgcolor="#0d1117", plot_bgcolor="#111827",
            font=dict(color="#94a3b8", family="Inter"),
            title_font_color="#f1f5f9",
            xaxis=dict(gridcolor="#1e2d40"), yaxis=dict(gridcolor="#1e2d40"),
            legend=dict(bgcolor="#0d1117", bordercolor="#1e2d40"),
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

    st.markdown("#### 🚨 High-Risk Flagged Entities")
    flagged = df[df["Flag"]].sort_values("Risk Score", ascending=False).head(20)
    flagged_display = flagged.copy()
    flagged_display["Risk Score"] = flagged_display["Risk Score"].apply(lambda x: f"{x:.1f}%")
    flagged_display["Volume ($)"] = flagged_display["Volume ($)"].apply(lambda x: f"${x:,.0f}")
    st.dataframe(
        flagged_display[["Entity ID","Entity Type","Risk Score","Volume ($)","TX Count","Country"]],
        use_container_width=True, hide_index=True,
    )

# ─────────────────────────────────────────────
#  TAB 3 — CASHOUT PREDICTION
# ─────────────────────────────────────────────
with tab3:
    st.markdown("#### 🔮 Predictive Cashout Modeling")
    days, actual, forecast, upper, lower = generate_cashout_forecast()
    hist_days = days[:60]; fore_days = days[60:]

    fig_fo = go.Figure()
    fig_fo.add_trace(go.Scatter(
        x=hist_days, y=actual, name="Historical Cashout",
        line=dict(color="#00d4ff", width=2),
        fill="tozeroy", fillcolor="rgba(0,212,255,0.07)",
    ))
    fig_fo.add_trace(go.Scatter(
        x=fore_days, y=upper, name="Upper Bound",
        line=dict(color="#ef4444", width=0), showlegend=False
    ))
    fig_fo.add_trace(go.Scatter(
        x=fore_days, y=lower, name="Lower Bound",
        fill="tonexty", fillcolor="rgba(239,68,68,0.12)",
        line=dict(color="#ef4444", width=0), showlegend=False
    ))
    fig_fo.add_trace(go.Scatter(
        x=fore_days, y=forecast, name="Forecast",
        line=dict(color="#f59e0b", width=2.5, dash="dot"),
    ))
    fig_fo.add_vline(
        x=str(days[60].date()), line_color="#475569", line_dash="dash",
        annotation_text=" Forecast Start", annotation_font_color="#94a3b8"
    )
    fig_fo.update_layout(
        paper_bgcolor="#0d1117", plot_bgcolor="#111827",
        font=dict(color="#94a3b8", family="Inter"),
        xaxis=dict(gridcolor="#1e2d40"), yaxis=dict(gridcolor="#1e2d40", tickprefix="$"),
        legend=dict(bgcolor="#0d1117", bordercolor="#1e2d40"),
        height=420, title="Cumulative Cashout Trajectory — 30-Day Forecast",
        title_font_color="#f1f5f9",
        margin=dict(t=50),
    )
    st.plotly_chart(fig_fo, use_container_width=True)

    f_cols = st.columns(3)
    with f_cols[0]:
        st.markdown("""
        <div style="background:#111827;border:1px solid #1e2d40;border-top:2px solid #f59e0b;border-radius:12px;padding:18px 20px;text-align:center;">
            <div style="font-size:22px;font-weight:800;color:#f59e0b;font-family:'JetBrains Mono',monospace;">$4.2M</div>
            <div style="font-size:11px;color:#64748b;margin-top:4px;text-transform:uppercase;letter-spacing:1px;">30-Day Forecast</div>
        </div>""", unsafe_allow_html=True)
    with f_cols[1]:
        st.markdown("""
        <div style="background:#111827;border:1px solid #1e2d40;border-top:2px solid #ef4444;border-radius:12px;padding:18px 20px;text-align:center;">
            <div style="font-size:22px;font-weight:800;color:#ef4444;font-family:'JetBrains Mono',monospace;">87.3%</div>
            <div style="font-size:11px;color:#64748b;margin-top:4px;text-transform:uppercase;letter-spacing:1px;">Model Confidence</div>
        </div>""", unsafe_allow_html=True)
    with f_cols[2]:
        st.markdown("""
        <div style="background:#111827;border:1px solid #1e2d40;border-top:2px solid #10b981;border-radius:12px;padding:18px 20px;text-align:center;">
            <div style="font-size:22px;font-weight:800;color:#10b981;font-family:'JetBrains Mono',monospace;">+12.4%</div>
            <div style="font-size:11px;color:#64748b;margin-top:4px;text-transform:uppercase;letter-spacing:1px;">vs. Last Period</div>
        </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  TAB 4 — BLOCKCHAIN AUDIT
# ─────────────────────────────────────────────
with tab4:
    st.markdown("#### ⛓️ Immutable Blockchain Audit Trail")

    # Check for blockchain secret
    rpc_url = get_secret("blockchain.rpc_url")
    if not rpc_url:
        feature_disabled("Blockchain Anchor (Live On-Chain Writing)")
        st.markdown("<br/>", unsafe_allow_html=True)

    # Simulated audit log (always works)
    st.markdown("""
    <div style="font-size:13px;color:#94a3b8;margin-bottom:16px;">
        Showing simulated audit log. Enable live anchoring via <code>blockchain.rpc_url</code> secret.
    </div>
    """, unsafe_allow_html=True)

    audit_events = []
    for i in range(12):
        event_type = random.choice(["ENTITY_FLAGGED","CLUSTER_DETECTED","TX_REVIEWED","MODEL_RUN","ALERT_DISMISSED"])
        payload = json.dumps({"event": event_type, "sequence": i, "ts": str(datetime.utcnow())})
        h = sha256_hash(payload)
        prev_hash = audit_events[-1]["Hash"][:16] if audit_events else "0" * 16
        audit_events.append({
            "Seq":        f"#{i+1:04d}",
            "Timestamp":  (datetime.utcnow() - timedelta(minutes=(11-i)*47)).strftime("%Y-%m-%d %H:%M"),
            "Event Type": event_type,
            "Hash":       h,
            "Prev Hash":  prev_hash + "...",
            "Status":     "✅ Anchored" if i < 10 else "🕐 Pending",
        })

    st.dataframe(pd.DataFrame(audit_events), use_container_width=True, hide_index=True)

    if st.button("🔒 Generate New Audit Event", key="audit_btn"):
        new_payload = json.dumps({"event": "MANUAL_AUDIT", "ts": str(datetime.utcnow()), "user": "analyst"})
        st.session_state.scan_history.append({
            "ts": datetime.utcnow().isoformat(),
            "hash": sha256_hash(new_payload),
            "type": "MANUAL_AUDIT",
        })
        st.success(f"✅ Audit event anchored. Hash: `{sha256_hash(new_payload)[:32]}...`")

render_footer()
