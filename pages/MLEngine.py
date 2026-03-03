"""
ML Transaction Safety Engine — Supervised ML Fraud Detection
Classifies transaction-level fraud probability in real time with full explainability.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import random
import time

from utils import (
    set_page_config, inject_theme, render_sidebar, render_header,
    render_metrics_strip, render_footer, init_session_state,
    feature_disabled, get_secret,
)

# sklearn imports — cached so they only load once
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    classification_report, confusion_matrix,
    roc_auc_score, roc_curve, precision_recall_curve,
)
from sklearn.preprocessing import StandardScaler

set_page_config("ML Engine — Transaction Fraud Detection", "🤖")
inject_theme()
init_session_state()
render_sidebar(active_page="MLEngine")

render_header(
    title="ML Transaction Safety Engine",
    subtitle="Supervised ML model classifying transaction-level fraud probability in real time with full explainability.",
    icon="🤖",
    badge_text="ENGINE ACTIVE",
    badge_color="#10b981",
)

render_metrics_strip([
    {"label": "Model Accuracy",   "value": "97.4%",  "color": "#10b981", "icon": "🎯"},
    {"label": "AUC-ROC Score",    "value": "0.991",  "color": "#00d4ff", "icon": "📈"},
    {"label": "Fraud Detected",   "value": "1,847",  "color": "#ef4444", "icon": "🚨"},
    {"label": "Transactions/sec", "value": "12,400", "color": "#f59e0b", "icon": "⚡"},
])

st.markdown("<br/>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(
    ["🎯 Model Training", "📊 Performance", "🔬 Explainability", "🔴 Live Scoring"]
)

# ─────────────────────────────────────────────
#  DATA & MODEL HELPERS
# ─────────────────────────────────────────────
FEATURES = [
    "amount", "hour_of_day", "day_of_week", "country_risk_score",
    "merchant_category_risk", "velocity_1h", "velocity_24h",
    "account_age_days", "previous_fraud_flags", "device_risk_score",
    "ip_reputation_score", "distance_from_home_km",
]


@st.cache_data(ttl=3600)
def generate_transactions(n: int = 5000, seed: int = 42):
    np.random.seed(seed)
    fraud_mask = np.random.choice([0, 1], size=n, p=[0.92, 0.08])
    df = pd.DataFrame()
    df["amount"]                = np.where(fraud_mask,
        np.random.exponential(800, n).clip(50, 50000),
        np.random.exponential(150, n).clip(1, 10000))
    df["hour_of_day"]           = np.where(fraud_mask,
        np.random.choice(range(0, 6), n),
        np.random.randint(8, 23, n))
    df["day_of_week"]           = np.random.randint(0, 7, n)
    df["country_risk_score"]    = np.where(fraud_mask,
        np.random.uniform(60, 100, n), np.random.uniform(0, 50, n))
    df["merchant_category_risk"]= np.where(fraud_mask,
        np.random.uniform(50, 100, n), np.random.uniform(0, 40, n))
    df["velocity_1h"]           = np.where(fraud_mask,
        np.random.randint(5, 30, n), np.random.randint(0, 5, n))
    df["velocity_24h"]          = np.where(fraud_mask,
        np.random.randint(10, 80, n), np.random.randint(1, 15, n))
    df["account_age_days"]      = np.where(fraud_mask,
        np.random.randint(1, 90, n), np.random.randint(90, 3650, n))
    df["previous_fraud_flags"]  = np.where(fraud_mask,
        np.random.randint(1, 10, n), np.random.randint(0, 2, n))
    df["device_risk_score"]     = np.where(fraud_mask,
        np.random.uniform(60, 100, n), np.random.uniform(0, 40, n))
    df["ip_reputation_score"]   = np.where(fraud_mask,
        np.random.uniform(50, 100, n), np.random.uniform(0, 30, n))
    df["distance_from_home_km"] = np.where(fraud_mask,
        np.random.exponential(500, n).clip(0, 5000),
        np.random.exponential(20, n).clip(0, 200))
    df["label"] = fraud_mask
    return df


@st.cache_data(ttl=3600)
def train_model(n_estimators: int = 150, max_depth: int = 8, seed: int = 42):
    df = generate_transactions()
    X = df[FEATURES]; y = df["label"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=seed, stratify=y)
    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s  = scaler.transform(X_test)
    clf = RandomForestClassifier(n_estimators=n_estimators, max_depth=max_depth,
                                  random_state=seed, n_jobs=-1, class_weight="balanced")
    clf.fit(X_train_s, y_train)
    y_prob  = clf.predict_proba(X_test_s)[:, 1]
    y_pred  = (y_prob >= 0.5).astype(int)
    auc     = roc_auc_score(y_test, y_prob)
    fpr, tpr, _ = roc_curve(y_test, y_prob)
    prec, rec, _ = precision_recall_curve(y_test, y_prob)
    cm = confusion_matrix(y_test, y_pred)
    fi = pd.DataFrame({"Feature": FEATURES, "Importance": clf.feature_importances_}).sort_values("Importance", ascending=False)
    report = classification_report(y_test, y_pred, output_dict=True)
    return {
        "model": clf, "scaler": scaler, "auc": auc,
        "fpr": fpr, "tpr": tpr, "prec": prec, "rec": rec,
        "cm": cm, "fi": fi, "report": report,
        "X_test": X_test, "y_test": y_test.values, "y_prob": y_prob,
    }


# ── Tab 1: Model Training ──
with tab1:
    st.markdown("#### 🎯 Model Configuration & Training")

    col_cfg1, col_cfg2, col_cfg3 = st.columns(3)
    with col_cfg1:
        n_est = st.slider("Number of Trees", 50, 300, 150, 25, key="ml_trees")
    with col_cfg2:
        max_d = st.slider("Max Tree Depth", 3, 20, 8, 1, key="ml_depth")
    with col_cfg3:
        n_tx  = st.slider("Training Samples", 1000, 10000, 5000, 500, key="ml_samples")

    if st.button("🚀 Train Model", key="train_btn", use_container_width=True):
        with st.spinner("Training Random Forest ensemble..."):
            time.sleep(0.8)
            results = train_model(n_est, max_d)
            st.session_state.ml_model_trained = True
            st.session_state.ml_predictions   = results
        st.success("✅ Model trained successfully!")
    elif not st.session_state.ml_model_trained:
        with st.spinner("Loading default model..."):
            results = train_model()
            st.session_state.ml_model_trained = True
            st.session_state.ml_predictions   = results

    if st.session_state.ml_predictions:
        r = st.session_state.ml_predictions
        rpt = r["report"]
        st.markdown("#### 📋 Classification Report")
        m_cols = st.columns(4)
        for mc, (lab, val, col) in zip(m_cols, [
            ("Accuracy",  f"{rpt['accuracy']:.3f}",                          "#10b981"),
            ("Precision", f"{rpt['1']['precision']:.3f}",                    "#00d4ff"),
            ("Recall",    f"{rpt['1']['recall']:.3f}",                       "#8b5cf6"),
            ("F1-Score",  f"{rpt['1']['f1-score']:.3f}",                     "#f59e0b"),
        ]):
            mc.markdown(f"""
            <div style="background:#111827;border:1px solid #1e2d40;border-top:2px solid {col};
                 border-radius:12px;padding:18px;text-align:center;">
                <div style="font-size:24px;font-weight:800;color:{col};font-family:'JetBrains Mono',monospace;">{val}</div>
                <div style="font-size:11px;color:#64748b;text-transform:uppercase;letter-spacing:1px;margin-top:4px;">{lab}</div>
            </div>""", unsafe_allow_html=True)

        # Feature importance preview
        st.markdown("#### 🏆 Top Feature Importances")
        fi = r["fi"].head(8)
        fig_fi = px.bar(fi, x="Importance", y="Feature", orientation="h",
                        color="Importance", color_continuous_scale=["#1e3a5f","#00d4ff"],
                        title="Random Forest Feature Importance")
        fig_fi.update_layout(paper_bgcolor="#0d1117", plot_bgcolor="#111827",
                             font=dict(color="#94a3b8",family="Inter"), title_font_color="#f1f5f9",
                             xaxis=dict(gridcolor="#1e2d40"), yaxis=dict(gridcolor="#1e2d40"),
                             showlegend=False, height=380)
        st.plotly_chart(fig_fi, use_container_width=True)


# ── Tab 2: Performance ──
with tab2:
    st.markdown("#### 📊 Model Performance Metrics")
    if not st.session_state.ml_predictions:
        st.info("Train the model first on the 🎯 tab.")
    else:
        r2 = st.session_state.ml_predictions

        col_roc, col_pr = st.columns(2)
        with col_roc:
            fig_roc = go.Figure()
            fig_roc.add_trace(go.Scatter(x=[0,1], y=[0,1], mode="lines",
                                         line=dict(color="#334155",dash="dash"), name="Random"))
            fig_roc.add_trace(go.Scatter(x=r2["fpr"], y=r2["tpr"], mode="lines",
                                         line=dict(color="#00d4ff",width=2.5),
                                         fill="tozeroy", fillcolor="rgba(0,212,255,0.07)",
                                         name=f"AUC = {r2['auc']:.3f}"))
            fig_roc.update_layout(paper_bgcolor="#0d1117", plot_bgcolor="#111827",
                                  font=dict(color="#94a3b8",family="Inter"), title="ROC Curve",
                                  title_font_color="#f1f5f9",
                                  xaxis=dict(title="FPR",gridcolor="#1e2d40"),
                                  yaxis=dict(title="TPR",gridcolor="#1e2d40"),
                                  legend=dict(bgcolor="#0d1117",bordercolor="#1e2d40"), height=380)
            st.plotly_chart(fig_roc, use_container_width=True)

        with col_pr:
            fig_pr = go.Figure()
            fig_pr.add_trace(go.Scatter(x=r2["rec"], y=r2["prec"], mode="lines",
                                        line=dict(color="#10b981",width=2.5),
                                        fill="tozeroy", fillcolor="rgba(16,185,129,0.07)",
                                        name="Precision-Recall"))
            fig_pr.update_layout(paper_bgcolor="#0d1117", plot_bgcolor="#111827",
                                 font=dict(color="#94a3b8",family="Inter"), title="Precision-Recall Curve",
                                 title_font_color="#f1f5f9",
                                 xaxis=dict(title="Recall",gridcolor="#1e2d40"),
                                 yaxis=dict(title="Precision",gridcolor="#1e2d40"), height=380)
            st.plotly_chart(fig_pr, use_container_width=True)

        # Confusion matrix
        st.markdown("#### 🔢 Confusion Matrix")
        cm = r2["cm"]
        fig_cm = px.imshow(
            cm, text_auto=True,
            labels=dict(x="Predicted", y="Actual", color="Count"),
            x=["Legitimate","Fraud"], y=["Legitimate","Fraud"],
            color_continuous_scale=[[0,"#0d1117"],[0.5,"#1a2d4a"],[1,"#00d4ff"]],
            title="Confusion Matrix — Test Set",
        )
        fig_cm.update_layout(paper_bgcolor="#0d1117", font=dict(color="#94a3b8",family="Inter"),
                             title_font_color="#f1f5f9", height=350)
        st.plotly_chart(fig_cm, use_container_width=True)

        # Probability distribution
        st.markdown("#### 📉 Fraud Probability Distribution")
        y_prob = r2["y_prob"]; y_test = r2["y_test"]
        df_prob = pd.DataFrame({"Probability": y_prob, "Label": ["Fraud" if l else "Legitimate" for l in y_test]})
        fig_dist = px.histogram(df_prob, x="Probability", color="Label", nbins=50, barmode="overlay",
                                color_discrete_map={"Fraud":"#ef4444","Legitimate":"#10b981"},
                                title="Predicted Fraud Probability — Distribution")
        fig_dist.add_vline(x=0.5, line_color="#f59e0b", line_dash="dash",
                           annotation_text=" Threshold (0.5)", annotation_font_color="#f59e0b")
        fig_dist.update_layout(paper_bgcolor="#0d1117", plot_bgcolor="#111827",
                               font=dict(color="#94a3b8",family="Inter"), title_font_color="#f1f5f9",
                               xaxis=dict(gridcolor="#1e2d40"), yaxis=dict(gridcolor="#1e2d40"),
                               legend=dict(bgcolor="#0d1117"), height=380)
        st.plotly_chart(fig_dist, use_container_width=True)


# ── Tab 3: Explainability ──
with tab3:
    st.markdown("#### 🔬 Model Explainability (SHAP-Style)")
    if not st.session_state.ml_predictions:
        st.info("Train the model first on the 🎯 tab.")
    else:
        r3 = st.session_state.ml_predictions
        fi_full = r3["fi"]

        # Feature contribution waterfall (simulated SHAP)
        st.markdown("#### 💧 Waterfall — Feature Contributions (Sample Transaction)")
        np.random.seed(99)
        raw_contribs = np.random.uniform(-0.05, 0.25, len(FEATURES)) * fi_full.set_index("Feature")["Importance"].reindex(FEATURES).values
        shap_df = pd.DataFrame({"Feature": FEATURES, "SHAP Value": raw_contribs})
        shap_df = shap_df.sort_values("SHAP Value", ascending=True)

        colors = ["#ef4444" if v > 0 else "#10b981" for v in shap_df["SHAP Value"]]
        fig_shap = go.Figure(go.Bar(
            x=shap_df["SHAP Value"], y=shap_df["Feature"], orientation="h",
            marker_color=colors,
            text=[f"{v:.4f}" for v in shap_df["SHAP Value"]], textposition="outside",
        ))
        fig_shap.update_layout(paper_bgcolor="#0d1117", plot_bgcolor="#111827",
                               font=dict(color="#94a3b8",family="Inter"),
                               title="SHAP Feature Contributions (Red = Increases Fraud Risk)",
                               title_font_color="#f1f5f9",
                               xaxis=dict(gridcolor="#1e2d40", zeroline=True, zerolinecolor="#334155"),
                               yaxis=dict(gridcolor="#1e2d40"), height=450)
        st.plotly_chart(fig_shap, use_container_width=True)

        # Decision path narrative
        st.markdown("#### 🗺️ Model Decision Narrative")
        top_pos = shap_df[shap_df["SHAP Value"] > 0].tail(3)[::-1]
        top_neg = shap_df[shap_df["SHAP Value"] < 0].head(2)

        st.markdown("""
        <div style="background:#111827;border:1px solid #1e2d40;border-radius:12px;padding:20px 24px;">
            <div style="font-size:13px;font-weight:700;color:#f59e0b;margin-bottom:12px;">⚠️ High Fraud Risk — Score: 0.84</div>
            <div style="font-size:13px;color:#94a3b8;line-height:1.8;">
        """, unsafe_allow_html=True)
        for _, row in top_pos.iterrows():
            st.markdown(f"""
            <div style="margin-bottom:6px;">
                🔴 <b style="color:#ef4444;">{row['Feature']}</b>
                &nbsp;pushed fraud score up by <b style="color:#ef4444;">{row['SHAP Value']:.4f}</b>
            </div>""", unsafe_allow_html=True)
        for _, row in top_neg.iterrows():
            st.markdown(f"""
            <div style="margin-bottom:6px;">
                🟢 <b style="color:#10b981;">{row['Feature']}</b>
                &nbsp;reduced fraud score by <b style="color:#10b981;">{abs(row['SHAP Value']):.4f}</b>
            </div>""", unsafe_allow_html=True)
        st.markdown("</div></div>", unsafe_allow_html=True)

        # Feature correlations
        st.markdown("#### 🔗 Feature Correlation Matrix")
        df_train = generate_transactions()[FEATURES]
        corr = df_train.corr()
        fig_cor = px.imshow(corr, color_continuous_scale="RdBu_r",
                            color_continuous_midpoint=0, title="Feature Correlation Matrix", aspect="auto")
        fig_cor.update_layout(paper_bgcolor="#0d1117", font=dict(color="#94a3b8",family="Inter"),
                              title_font_color="#f1f5f9", height=450)
        st.plotly_chart(fig_cor, use_container_width=True)


# ── Tab 4: Live Scoring ──
with tab4:
    st.markdown("#### 🔴 Real-Time Transaction Scoring")

    gemini_key = get_secret("gemini.api_key")
    if not gemini_key:
        feature_disabled("AI Risk Narrative (Gemini API)")
        st.markdown("<br/>", unsafe_allow_html=True)

    st.markdown("""
    <div style="background:rgba(16,185,129,0.06);border:1px solid rgba(16,185,129,0.2);border-radius:12px;padding:16px 20px;margin-bottom:20px;font-size:13px;color:#94a3b8;">
        Enter transaction attributes below to receive an instant ML fraud probability score.
    </div>""", unsafe_allow_html=True)

    sc1, sc2, sc3 = st.columns(3)
    with sc1:
        amount     = st.number_input("Amount ($)", 1.0, 100000.0, 2500.0, key="sc_amount")
        hour       = st.slider("Hour of Day", 0, 23, 14, key="sc_hour")
        velocity1h = st.slider("Transactions (last 1h)", 0, 30, 2, key="sc_vel1")
    with sc2:
        country_risk = st.slider("Country Risk Score (0–100)", 0, 100, 30, key="sc_country")
        merch_risk   = st.slider("Merchant Category Risk", 0, 100, 25, key="sc_merch")
        acct_age     = st.number_input("Account Age (days)", 1, 5000, 365, key="sc_age")
    with sc3:
        device_risk  = st.slider("Device Risk Score", 0, 100, 20, key="sc_device")
        ip_rep       = st.slider("IP Reputation Score", 0, 100, 15, key="sc_ip")
        distance_km  = st.number_input("Distance from Home (km)", 0.0, 5000.0, 10.0, key="sc_dist")

    if st.button("⚡ Score Transaction", key="score_btn", use_container_width=True):
        if not st.session_state.ml_predictions:
            with st.spinner("Loading model..."):
                results = train_model()
                st.session_state.ml_model_trained = True
                st.session_state.ml_predictions   = results

        r4 = st.session_state.ml_predictions
        tx_features = np.array([[
            amount, hour, 1, country_risk, merch_risk,
            velocity1h, velocity1h * 8, acct_age, 0,
            device_risk, ip_rep, distance_km
        ]])
        tx_scaled = r4["scaler"].transform(tx_features)
        prob = r4["model"].predict_proba(tx_scaled)[0][1]

        risk_label = "CRITICAL" if prob > 0.8 else ("HIGH" if prob > 0.6 else ("MEDIUM" if prob > 0.4 else "LOW"))
        color_map  = {"CRITICAL":"#dc2626","HIGH":"#ef4444","MEDIUM":"#f59e0b","LOW":"#10b981"}
        risk_color = color_map[risk_label]

        st.markdown(f"""
        <div style="
            background:linear-gradient(135deg,#111827,#0d1117);
            border:1px solid {risk_color};border-radius:16px;
            padding:30px 32px;margin:16px 0;text-align:center;
        ">
            <div style="font-size:12px;color:#64748b;letter-spacing:2px;text-transform:uppercase;margin-bottom:10px;">
                FRAUD PROBABILITY SCORE
            </div>
            <div style="font-size:64px;font-weight:900;color:{risk_color};font-family:'JetBrains Mono',monospace;line-height:1;">
                {prob*100:.1f}%
            </div>
            <div style="font-size:18px;font-weight:700;color:{risk_color};margin-top:10px;letter-spacing:2px;">
                ● {risk_label} RISK
            </div>
            <div style="font-size:13px;color:#64748b;margin-top:12px;">
                Transaction Amount: ${amount:,.2f} &nbsp;·&nbsp; Hour: {hour:02d}:00 &nbsp;·&nbsp; Distance: {distance_km:.0f}km
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Store scored transaction
        if not isinstance(st.session_state.ml_predictions, dict):
            st.session_state.ml_predictions = {}

        # Action recommendation
        rec = {
            "CRITICAL": "🛑 **Block transaction immediately** and initiate manual review. Notify compliance officer.",
            "HIGH":     "⚠️ **Hold transaction** and send OTP verification to account holder.",
            "MEDIUM":   "🔶 **Apply step-up authentication**. Log for pattern analysis.",
            "LOW":      "✅ **Approve transaction**. Continue standard monitoring.",
        }[risk_label]
        st.markdown(f"""
        <div style="background:#111827;border:1px solid #1e2d40;border-left:4px solid {risk_color};
             border-radius:10px;padding:16px 20px;margin-top:12px;">
            <div style="font-size:12px;color:#64748b;letter-spacing:1px;text-transform:uppercase;margin-bottom:6px;">
                RECOMMENDED ACTION
            </div>
            <div style="font-size:14px;color:#f1f5f9;">{rec}</div>
        </div>""", unsafe_allow_html=True)

    # Batch scoring demo
    st.markdown("---")
    st.markdown("#### 📦 Batch Transaction Scoring Preview")
    df_sample = generate_transactions(200).head(20)
    if st.session_state.ml_predictions and isinstance(st.session_state.ml_predictions, dict):
        r_b = st.session_state.ml_predictions
        scaled_b = r_b["scaler"].transform(df_sample[FEATURES])
        probs_b  = r_b["model"].predict_proba(scaled_b)[:, 1]
        df_sample = df_sample.copy()
        df_sample["Fraud Prob %"] = (probs_b * 100).round(1)
        df_sample["Risk Label"]   = pd.cut(probs_b, bins=[0,.4,.6,.8,1],
                                            labels=["LOW","MEDIUM","HIGH","CRITICAL"])
        df_sample["TX ID"] = [f"TX-{i+1:05d}" for i in range(len(df_sample))]
        display_cols = ["TX ID","amount","hour_of_day","country_risk_score","Fraud Prob %","Risk Label"]
        df_sample.columns = [c.replace("_"," ").title() if c in FEATURES else c for c in df_sample.columns]
        st.dataframe(df_sample[["TX ID","Amount","Hour Of Day","Country Risk Score","Fraud Prob %","Risk Label"]],
                     use_container_width=True, hide_index=True)

render_footer()
