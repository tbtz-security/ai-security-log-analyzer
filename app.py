"""
app.py
======

Streamlit dashboard for the AI Security Log Analyzer.

Run with:
    streamlit run app.py
"""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from ai import AIConfig, explain_event, generate_executive_summary, rule_based_fallback_summary
from analyzer import SEVERITY_ORDER, analyze_log
from report import build_stats, generate_markdown_report, save_report

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("app")

st.set_page_config(
    page_title="AI Security Log Analyzer",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

SEVERITY_COLORS = {
    "Critical": "#e74c3c",
    "High": "#e67e22",
    "Medium": "#f1c40f",
    "Low": "#2ecc71",
    "Info": "#95a5a6",
}

# --------------------------------------------------------------------------- #
# Custom styling
# --------------------------------------------------------------------------- #

st.markdown(
    """
    <style>
    .metric-card {
        background: rgba(127,127,127,0.08);
        border-radius: 12px;
        padding: 1rem 1.2rem;
        border: 1px solid rgba(127,127,127,0.2);
    }
    .stApp header {background: transparent;}
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------- #
# Session state
# --------------------------------------------------------------------------- #

if "result" not in st.session_state:
    st.session_state.result = None
if "report_md" not in st.session_state:
    st.session_state.report_md = None
if "df" not in st.session_state:
    st.session_state.df = None

# --------------------------------------------------------------------------- #
# Sidebar
# --------------------------------------------------------------------------- #

with st.sidebar:
    st.title("🛡️ AI Security Log Analyzer")
    st.caption("Upload → Detect → Explain → Report")

    st.markdown("### 1. Upload Log")
    uploaded_file = st.file_uploader("Linux auth.log file", type=["log", "txt"])

    use_sample = st.checkbox("Use bundled sample log instead", value=uploaded_file is None)

    st.markdown("### 2. AI Model")
    provider = st.selectbox("Provider", ["ollama", "openai"], index=0)
    if provider == "ollama":
        model_name = st.text_input("Ollama model", value="llama3")
    else:
        model_name = st.text_input("OpenAI model", value="gpt-4o-mini")

    enable_ai = st.checkbox("Generate AI explanations (slower)", value=False)

    st.markdown("### 3. Generate Report")
    run_button = st.button("🚀 Analyze Log", use_container_width=True, type="primary")

    if st.session_state.report_md:
        st.markdown("### 4. Download Report")
        st.download_button(
            "⬇️ Download report.md",
            data=st.session_state.report_md,
            file_name="report.md",
            mime="text/markdown",
            use_container_width=True,
        )
        if st.session_state.df is not None:
            st.download_button(
                "⬇️ Download events.csv",
                data=st.session_state.df.to_csv(index=False),
                file_name="events.csv",
                mime="text/csv",
                use_container_width=True,
            )

# --------------------------------------------------------------------------- #
# Header
# --------------------------------------------------------------------------- #

st.title("AI Security Log Analyzer")
st.caption(
    "Upload a Linux authentication log to automatically detect suspicious "
    "activity, map it to MITRE ATT&CK, and generate a SOC incident report."
)

# --------------------------------------------------------------------------- #
# Run analysis
# --------------------------------------------------------------------------- #

if run_button:
    log_content = None
    source_name = "auth.log"

    if uploaded_file is not None and not use_sample:
        log_content = uploaded_file.read().decode("utf-8", errors="ignore")
        source_name = uploaded_file.name
    else:
        sample_path = Path(__file__).parent / "sample_logs" / "auth.log"
        if sample_path.exists():
            log_content = sample_path.read_text(encoding="utf-8", errors="ignore")
            source_name = "sample_logs/auth.log"
        else:
            st.error("No log uploaded and sample log not found.")

    if log_content:
        with st.spinner("Parsing log and detecting events..."):
            result = analyze_log(log_content)
            st.session_state.result = result
            df = pd.DataFrame([e.to_dict() for e in result.events])
            st.session_state.df = df

        stats = build_stats(result)

        if enable_ai:
            with st.spinner(f"Generating AI executive summary via {provider}..."):
                cfg = AIConfig(provider=provider)
                if provider == "ollama":
                    cfg.ollama_model = model_name
                else:
                    cfg.openai_model = model_name
                exec_summary = generate_executive_summary(stats, cfg)
        else:
            exec_summary = rule_based_fallback_summary(stats)

        with st.spinner("Building incident report..."):
            report_md = generate_markdown_report(result, exec_summary, source_name)
            save_report(report_md)
            st.session_state.report_md = report_md

        st.success(
            f"Analysis complete — {stats['total_events']} events detected "
            f"from {stats['total_lines']} log lines."
        )

# --------------------------------------------------------------------------- #
# Results display
# --------------------------------------------------------------------------- #

result = st.session_state.result
df = st.session_state.df

if result is not None and df is not None and not df.empty:
    stats = build_stats(result)

    # Metric cards
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Events", stats["total_events"])
    c2.metric("🔴 Critical", stats["critical"])
    c3.metric("🟠 High", stats["high"])
    c4.metric("🟡 Medium", stats["medium"])
    c5.metric("🟢 Low", stats["low"])

    st.divider()

    tab_overview, tab_events, tab_report = st.tabs(["📊 Overview", "🔎 Events", "📄 Report"])

    with tab_overview:
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Severity Breakdown")
            sev_counts = result.counts_by_severity
            sev_df = pd.DataFrame(
                {"Severity": list(sev_counts.keys()), "Count": list(sev_counts.values())}
            )
            fig = px.bar(
                sev_df,
                x="Severity",
                y="Count",
                color="Severity",
                color_discrete_map=SEVERITY_COLORS,
                category_orders={"Severity": list(SEVERITY_ORDER.keys())},
            )
            fig.update_layout(showlegend=False, height=350)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.subheader("Attack Type Distribution")
            breakdown = result.attack_type_breakdown
            type_df = pd.DataFrame(
                {"Attack Type": list(breakdown.keys()), "Count": list(breakdown.values())}
            )
            fig2 = px.pie(type_df, names="Attack Type", values="Count", hole=0.4)
            fig2.update_layout(height=350)
            st.plotly_chart(fig2, use_container_width=True)

        col3, col4 = st.columns(2)
        with col3:
            st.subheader("Top Attacking IPs")
            top_ips = result.top_attacking_ips()
            if top_ips:
                ip_df = pd.DataFrame(top_ips, columns=["IP Address", "Events"])
                st.dataframe(ip_df, use_container_width=True, hide_index=True)
            else:
                st.info("No IP addresses detected.")

        with col4:
            st.subheader("Most Targeted Users")
            top_users = result.most_targeted_users()
            if top_users:
                user_df = pd.DataFrame(top_users, columns=["Username", "Events"])
                st.dataframe(user_df, use_container_width=True, hide_index=True)
            else:
                st.info("No usernames detected.")

    with tab_events:
        st.subheader("Detected Security Events")

        col_a, col_b = st.columns([2, 1])
        with col_a:
            search_term = st.text_input("🔍 Search (IP, username, attack type)...")
        with col_b:
            severity_filter = st.multiselect(
                "Filter by severity",
                options=list(SEVERITY_ORDER.keys()),
                default=list(SEVERITY_ORDER.keys()),
            )

        filtered_df = df[df["Severity"].isin(severity_filter)]
        if search_term:
            mask = filtered_df.apply(
                lambda row: search_term.lower() in " ".join(row.astype(str)).lower(), axis=1
            )
            filtered_df = filtered_df[mask]

        st.dataframe(filtered_df, use_container_width=True, hide_index=True, height=400)
        st.caption(f"Showing {len(filtered_df)} of {len(df)} events")

        st.subheader("Incident Details")
        for idx, row in filtered_df.head(25).iterrows():
            with st.expander(
                f"{row['Severity']} — {row['Attack Type']} — {row['IP Address']} — {row['Timestamp']}"
            ):
                st.write(f"**Username:** {row['Username']}")
                st.write(f"**MITRE Technique:** {row['MITRE Technique']}")
                st.write(f"**Recommendation:** {row['Recommendation']}")
                if enable_ai and st.button("🤖 Generate AI Explanation", key=f"ai_{idx}"):
                    with st.spinner("Asking AI model..."):
                        cfg = AIConfig(provider=provider)
                        if provider == "ollama":
                            cfg.ollama_model = model_name
                        else:
                            cfg.openai_model = model_name
                        explanation = explain_event(row.to_dict(), cfg)
                        st.markdown(explanation)
        if len(filtered_df) > 25:
            st.caption("Showing first 25 incidents. Use search/filters to narrow results.")

    with tab_report:
        st.subheader("SOC Incident Report Preview")
        if st.session_state.report_md:
            st.markdown(st.session_state.report_md)
        else:
            st.info("Run analysis to generate the report.")

else:
    st.info("👈 Upload a log file (or use the bundled sample) and click **Analyze Log** to begin.")
    st.markdown(
        """
        **What this tool detects:**
        - Failed / accepted password attempts
        - Invalid user probing
        - Root logins
        - Sudo privilege escalation
        - SSH brute-force sequences (auto-escalated from repeated failures)
        - MITRE ATT&CK technique mapping for every event
        """
    )
