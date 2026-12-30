
import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Churn Intelligence | GenAI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
);

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F5F7FB;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: #F9FAFB;
}

.main-title {
    font-size: 30px;
    font-weight: 800;
    color: #172033;
    margin-bottom: 0;
}

.subtitle {
    color: #718096;
    font-size: 14px;
    margin-bottom: 25px;
}

.kpi-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E8ECF3;
    box-shadow: 0 3px 12px rgba(20, 40, 80, 0.04);
}

.kpi-label {
    color: #718096;
    font-size: 13px;
    font-weight: 600;
}

.kpi-value {
    color: #172033;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

.section-title {
    color: #172033;
    font-size: 20px;
    font-weight: 700;
    margin-top: 15px;
}

.info-card {
    background: white;
    border: 1px solid #E8ECF3;
    padding: 18px;
    border-radius: 12px;
}

div.stButton > button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 42px;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E8ECF3;
    padding: 16px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

REQUIRED_COLUMNS = [
    "customer_id",
    "tenure_months",
    "monthly_charges",
    "total_charges",
    "contract_type",
    "internet_service",
    "tech_support",
    "complaints_last_90d",
    "usage_drop_pct",
    "late_payments_last_6m",
    "satisfaction_score"
]


# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------

@st.cache_data
def load_data(file_path):

    return pd.read_csv(file_path)


def prepare_data(data):

    data = data.copy()

    # Remove any historical target column.
    if "churn" in data.columns:
        data = data.drop(columns=["churn"])

    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in data.columns
    ]

    if missing:
        st.error(f"Missing columns: {missing}")
        st.stop()

    data = data[REQUIRED_COLUMNS]

    return data


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("## 🧠 ChurnAI")

    st.caption("MULTI-AGENT INTELLIGENCE")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Customer Explorer",
            "AI Analysis",
            "Reports"
        ]
    )

    st.divider()

    st.markdown("### Data Source")

    uploaded_file = st.file_uploader(
        "Upload customer CSV",
        type=["csv"]
    )

    st.caption(
        "Upload customer attributes without a churn label."
    )

    st.divider()

    st.markdown("### AI Configuration")

    st.success("Groq API integration")

    st.caption("Powered by LangGraph + Pydantic")


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

try:

    if uploaded_file is not None:

        df = prepare_data(
            pd.read_csv(uploaded_file)
        )

    else:

        file_path = Path("data/customers.csv")

        if not file_path.exists():

            st.error(
                "Dataset not found. Run data_generator.py first."
            )
            st.stop()

        df = prepare_data(
            load_data(str(file_path))
        )

except Exception as error:

    st.error(f"Data loading failed: {error}")
    st.stop()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">Customer Churn Intelligence</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered customer risk assessment and retention analytics'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# FILTERS
# --------------------------------------------------

with st.expander("🔎 Dashboard Filters", expanded=False):

    f1, f2, f3 = st.columns(3)

    with f1:

        contract_filter = st.multiselect(
            "Contract Type",
            options=sorted(df["contract_type"].dropna().unique()),
            default=sorted(df["contract_type"].dropna().unique())
        )

    with f2:

        satisfaction_filter = st.slider(
            "Satisfaction Score",
            min_value=1,
            max_value=10,
            value=(1, 10)
        )

    with f3:

        tenure_filter = st.slider(
            "Tenure (months)",
            min_value=int(df["tenure_months"].min()),
            max_value=int(df["tenure_months"].max()),
            value=(
                int(df["tenure_months"].min()),
                int(df["tenure_months"].max())
            )
        )


filtered_df = df[
    df["contract_type"].isin(contract_filter)
    & df["satisfaction_score"].between(
        satisfaction_filter[0],
        satisfaction_filter[1]
    )
    & df["tenure_months"].between(
        tenure_filter[0],
        tenure_filter[1]
    )
].copy()


# --------------------------------------------------
# OVERVIEW PAGE
# --------------------------------------------------

if page == "Overview":

    st.markdown("### Portfolio Overview")

    if filtered_df.empty:

        st.warning("No customers match the selected filters.")

    else:

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Total Customers",
            f"{len(filtered_df):,}"
        )

        c2.metric(
            "Avg. Monthly Charges",
            f"₹{filtered_df['monthly_charges'].mean():,.0f}"
        )

        c3.metric(
            "Avg. Satisfaction",
            f"{filtered_df['satisfaction_score'].mean():.1f}/10"
        )

        c4.metric(
            "Avg. Complaints",
            f"{filtered_df['complaints_last_90d'].mean():.1f}"
        )

        st.markdown("### Customer Analytics")

        col1, col2 = st.columns(2)

        with col1:

            fig = px.histogram(
                filtered_df,
                x="tenure_months",
                nbins=20,
                title="Customer Tenure Distribution"
            )

            fig.update_layout(
                height=350,
                template="plotly_white"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            fig = px.histogram(
                filtered_df,
                x="satisfaction_score",
                nbins=10,
                title="Customer Satisfaction"
            )

            fig.update_layout(
                height=350,
                template="plotly_white"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        col3, col4 = st.columns(2)

        with col3:

            fig = px.pie(
                filtered_df,
                names="contract_type",
                title="Contract Distribution",
                hole=0.55
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col4:

            fig = px.scatter(
                filtered_df,
                x="monthly_charges",
                y="satisfaction_score",
                color="contract_type",
                hover_data=["customer_id"],
                title="Charges vs Satisfaction"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


# --------------------------------------------------
# CUSTOMER EXPLORER
# --------------------------------------------------

elif page == "Customer Explorer":

    st.markdown("### Customer Explorer")

    search = st.text_input(
        "Search Customer ID",
        placeholder="Example: CUST0001"
    )

    customer_view = filtered_df.copy()

    if search:

        customer_view = customer_view[
            customer_view["customer_id"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.dataframe(
        customer_view,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Showing {len(customer_view)} customers"
    )


# --------------------------------------------------
# AI ANALYSIS
# --------------------------------------------------

elif page == "AI Analysis":

    st.markdown("### Multi-Agent Customer Analysis")

    if filtered_df.empty:

        st.warning("No customers available for analysis.")

    else:

        customer_ids = filtered_df[
            "customer_id"
        ].astype(str).tolist()

        selected_id = st.selectbox(
            "Select Customer",
            customer_ids
        )

        customer_row = filtered_df[
            filtered_df["customer_id"].astype(str)
            == selected_id
        ].iloc[0]

        customer = customer_row.to_dict()

        st.markdown("#### Customer Profile")

        a, b, c, d = st.columns(4)

        a.metric("Tenure", f"{customer['tenure_months']} months")
        b.metric("Monthly Charges", f"₹{customer['monthly_charges']}")
        c.metric("Complaints", customer["complaints_last_90d"])
        d.metric("Satisfaction", f"{customer['satisfaction_score']}/10")

        with st.expander("View complete customer details"):

            st.json(customer)

        st.divider()

        st.markdown("#### AI Agent Workflow")

        st.write(
            "Four specialised agents will analyse this customer."
        )

        agents = [
            "Churn Risk Assessment",
            "Early Warning Detection",
            "Retention Strategy",
            "Supervisor Executive Report"
        ]

        for index, agent in enumerate(agents, 1):

            st.write(f"**Agent {index}:** {agent}")

        run_analysis = st.button(
            "🚀 Run Multi-Agent Analysis",
            type="primary",
            use_container_width=True
        )

        if run_analysis:

            # Lazy import avoids loading LangGraph
            # until analysis is actually requested.

            try:

                from agents import analyse_customer

                with st.status(
                    "Running multi-agent analysis...",
                    expanded=True
                ) as status:

                    st.write("Agent 1: Assessing churn risk")

                    st.write("Agent 2: Detecting warning signals")

                    st.write("Agent 3: Creating retention strategy")

                    st.write("Agent 4: Preparing executive report")

                    result = analyse_customer(customer)

                    status.update(
                        label="Analysis completed!",
                        state="complete",
                        expanded=False
                    )

                st.session_state["analysis_result"] = result
                st.session_state["analysis_customer"] = selected_id

            except Exception as error:

                st.error(f"Analysis failed: {error}")


        # DISPLAY EXISTING ANALYSIS

        if (
            "analysis_result" in st.session_state
            and st.session_state.get("analysis_customer") == selected_id
        ):

            result = st.session_state["analysis_result"]

            assessment = result["assessment"]
            warning = result["early_warning"]
            retention = result["retention_plan"]
            report = result["final_report"]

            st.divider()

            st.markdown("### Churn Risk Assessment")

            score = assessment["risk_score"]

            color = (
                "#EF4444" if score >= 70
                else "#F59E0B" if score >= 40
                else "#10B981"
            )

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=score,
                    title={"text": "Estimated Risk Score"},
                    gauge={
                        "axis": {"range": [0, 100]},
                        "bar": {"color": color},
                        "steps": [
                            {"range": [0, 40], "color": "#D1FAE5"},
                            {"range": [40, 70], "color": "#FEF3C7"},
                            {"range": [70, 100], "color": "#FEE2E2"}
                        ]
                    }
                )
            )

            fig.update_layout(
                height=300,
                margin=dict(l=25, r=25, t=60, b=20)
            )

            col1, col2 = st.columns([1, 2])

            with col1:

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            with col2:

                st.metric(
                    "Risk Level",
                    assessment["risk_level"]
                )

                st.write("**Reasoning**")
                st.write(assessment["reasoning"])

                st.write("**Key Risk Factors**")

                for factor in assessment["key_risk_factors"]:
                    st.write(f"⚠️ {factor}")

                st.write("**Positive Factors**")

                for factor in assessment["positive_factors"]:
                    st.write(f"✅ {factor}")


            st.divider()

            tab1, tab2, tab3 = st.tabs([
                "Early Warnings",
                "Retention Strategy",
                "Executive Report"
            ])

            with tab1:

                st.metric(
                    "Warning Status",
                    warning["warning_status"]
                )

                st.write(warning["explanation"])

                for signal in warning["warning_signals"]:
                    st.warning(signal)


            with tab2:

                st.metric(
                    "Retention Priority",
                    retention["priority"]
                )

                st.write("**Recommended Actions**")

                for action in retention["recommended_actions"]:
                    st.write(f"🎯 {action}")

                st.info(retention["customer_message"])

                st.write(
                    retention["expected_business_impact"]
                )


            with tab3:

                st.markdown("#### Executive Summary")

                st.write(report["executive_summary"])

                for recommendation in report["final_recommendations"]:
                    st.write(f"• {recommendation}")

                report_json = json.dumps(
                    result,
                    indent=4,
                    default=str
                )

                st.download_button(
                    "⬇ Download Analysis Report",
                    data=report_json,
                    file_name=f"{selected_id}_report.json",
                    mime="application/json"
                )

            st.caption(
                "Risk scores are LLM-generated assessments, "
                "not calibrated churn probabilities."
            )


# --------------------------------------------------
# REPORTS
# --------------------------------------------------

elif page == "Reports":

    st.markdown("### Analysis Reports")

    if "analysis_result" not in st.session_state:

        st.info(
            "Run a customer analysis first to generate a report."
        )

    else:

        result = st.session_state["analysis_result"]

        st.success(
            "Latest analysis available for customer: "
            + st.session_state["analysis_customer"]
        )

        st.json(result)

        st.download_button(
            "Download JSON Report",
            data=json.dumps(result, indent=4, default=str),
            file_name="customer_churn_analysis.json",
            mime="application/json"
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "GenAI Customer Churn Intelligence | "
    "Powered by Groq, LangGraph, Pydantic and Streamlit"
)
