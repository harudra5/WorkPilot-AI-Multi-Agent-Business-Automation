
import re
from datetime import datetime

import requests
import streamlit as st
import pandas as pd
import plotly.express as px


API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="WorkPilot AI | Business Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# SESSION STATE
# =====================================================

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "run_count" not in st.session_state:
    st.session_state.run_count = 0

if "last_run_time" not in st.session_state:
    st.session_state.last_run_time = "Not started"


# =====================================================
# CSS
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f1f5f9;
    color: #172554;
}

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #dbe3ef;
}

.main .block-container {
    padding-top: 2rem;
    max-width: 1450px;
}

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #14213d;
    margin-bottom: 4px;
}

.subtitle {
    color: #64748b;
    font-size: 14px;
    margin-bottom: 25px;
}

.section-title {
    font-size: 20px;
    font-weight: 700;
    color: #14213d;
    margin: 20px 0 15px 0;
}

.metric-card {
    background: white;
    border: 1px solid #dbe3ef;
    border-radius: 14px;
    padding: 19px;
    min-height: 115px;
    box-shadow: 0 2px 8px rgba(15,23,42,.04);
}

.metric-label {
    color: #64748b;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
}

.metric-value {
    color: #14213d;
    font-size: 25px;
    font-weight: 800;
    margin-top: 10px;
}

.agent-card, .report-box, .insight-card {
    background: white;
    border: 1px solid #dbe3ef;
    border-radius: 12px;
    padding: 17px;
    margin-bottom: 10px;
    box-shadow: 0 2px 8px rgba(15,23,42,.04);
}

.agent-name {
    font-size: 16px;
    font-weight: 700;
    color: #14213d;
}

.agent-desc {
    color: #64748b;
    font-size: 12px;
    margin-top: 5px;
}

.stTextArea textarea {
    background: white !important;
    color: #172554 !important;
    border: 1px solid #cbd5e1 !important;
}

.stButton > button {
    background: #2563eb;
    color: white !important;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    padding: 10px 20px;
}

.stButton > button:hover {
    background: #1d4ed8;
}

[data-testid="stExpander"] {
    background: white;
    border: 1px solid #dbe3ef;
    border-radius: 10px;
}

hr {
    border-color: #dbe3ef;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# GENERAL HELPERS
# =====================================================

def get_result():
    return st.session_state.last_result or {}


def metric_card(label, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def format_inr(value):
    return f"₹{value:,.0f}"


def clean_number(value):
    if value is None:
        return 0

    value = str(value).replace(",", "")
    value = value.replace("₹", "").replace("%", "").strip()

    match = re.search(r"-?\d+\.?\d*", value)

    return float(match.group()) if match else 0


def run_automation(user_request):
    try:
        response = requests.post(
            f"{API_URL}/run",
            json={"user_request": user_request},
            timeout=180
        )

        response.raise_for_status()

        st.session_state.last_result = response.json()
        st.session_state.run_count += 1
        st.session_state.last_run_time = datetime.now().strftime(
            "%d %b %Y, %I:%M %p"
        )

        return True, None

    except requests.exceptions.RequestException as error:
        return False, str(error)


# =====================================================
# MARKDOWN TABLE EXTRACTION
# =====================================================

def extract_report_tables(report):
    lines = report.splitlines()
    tables = []
    current_heading = "Business Data"

    i = 0

    while i < len(lines):

        line = lines[i].strip()

        if line.startswith("#"):
            current_heading = line.lstrip("#").strip()

        if line.startswith("|") and i + 1 < len(lines):

            separator = lines[i + 1].strip()

            if re.match(r"^\|?[\s:|-]+\|?$", separator):

                headers = [
                    cell.strip()
                    for cell in line.strip("|").split("|")
                ]

                rows = []
                i += 2

                while i < len(lines) and lines[i].strip().startswith("|"):

                    values = [
                        cell.strip()
                        for cell in lines[i].strip().strip("|").split("|")
                    ]

                    if len(values) == len(headers):
                        rows.append(values)

                    i += 1

                if rows:
                    df = pd.DataFrame(rows, columns=headers)
                    tables.append({
                        "heading": current_heading,
                        "data": df
                    })

                continue

        i += 1

    return tables


# =====================================================
# TABLE DETECTION
# =====================================================

def find_column(df, keywords):

    for column in df.columns:

        normalized = column.lower().strip()

        if any(word in normalized for word in keywords):
            return column

    return None


def prepare_business_data(tables):

    product_df = None
    region_df = None

    for table in tables:

        df = table["data"]
        heading = table["heading"].lower()

        product_col = find_column(df, ["product"])
        region_col = find_column(df, ["region", "location"])
        revenue_col = find_column(
            df, ["revenue", "sales amount", "total amount", "amount"]
        )
        quantity_col = find_column(
            df, ["quantity", "units sold", "total units"]
        )

        if revenue_col:

            df = df.copy()
            df[revenue_col] = df[revenue_col].apply(clean_number)

            if quantity_col:
                df[quantity_col] = df[quantity_col].apply(clean_number)

            if product_col and revenue_col:
                product_df = {
                    "data": df,
                    "name": product_col,
                    "revenue": revenue_col,
                    "quantity": quantity_col
                }

            elif region_col and revenue_col:
                region_df = {
                    "data": df,
                    "name": region_col,
                    "revenue": revenue_col
                }

    return product_df, region_df


# =====================================================
# BUSINESS ANALYTICS DASHBOARD
# =====================================================

def render_business_analytics(report):

    tables = extract_report_tables(report)

    product_data, region_data = prepare_business_data(tables)

    if not product_data and not region_data:

        st.info(
            "No suitable product-wise or region-wise Markdown tables "
            "were found in the AI report. Ask the Sales Agent to include "
            "these tables to generate visual analytics."
        )
        return

    st.markdown(
        '<div class="section-title">📊 Business Performance Overview</div>',
        unsafe_allow_html=True
    )

    product_revenue = 0
    region_revenue = 0
    total_units = 0
    top_product = "N/A"
    top_region = "N/A"

    if product_data:

        df = product_data["data"]
        revenue_col = product_data["revenue"]
        product_col = product_data["name"]
        quantity_col = product_data["quantity"]

        product_revenue = df[revenue_col].sum()

        if quantity_col:
            total_units = df[quantity_col].sum()

        if not df.empty:
            top_product = df.loc[
                df[revenue_col].idxmax(), product_col
            ]

    if region_data:

        df = region_data["data"]
        revenue_col = region_data["revenue"]
        region_col = region_data["name"]

        region_revenue = df[revenue_col].sum()

        if not df.empty:
            top_region = df.loc[
                df[revenue_col].idxmax(), region_col
            ]

    # KPI CARDS

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        metric_card(
            "Product Revenue",
            format_inr(product_revenue) if product_data else "N/A"
        )

    with k2:
        metric_card(
            "Units Sold",
            f"{total_units:,.0f}" if product_data and product_data["quantity"] else "N/A"
        )

    with k3:
        metric_card(
            "Region Revenue",
            format_inr(region_revenue) if region_data else "N/A"
        )

    with k4:
        metric_card("Top Region", str(top_region))

    st.markdown("---")

    # PRODUCT CHARTS

    if product_data:

        st.markdown("### 🛍️ Product Performance")

        df = product_data["data"]
        name_col = product_data["name"]
        revenue_col = product_data["revenue"]

        chart1, chart2 = st.columns(2)

        with chart1:

            fig = px.bar(
                df,
                x=name_col,
                y=revenue_col,
                text_auto=".2s",
                title="Product-wise Revenue",
                labels={
                    name_col: "Product",
                    revenue_col: "Revenue (₹)"
                }
            )

            fig.update_layout(
                template="plotly_white",
                height=380
            )

            st.plotly_chart(fig, use_container_width=True)

        with chart2:

            fig = px.pie(
                df,
                names=name_col,
                values=revenue_col,
                hole=0.55,
                title="Revenue Contribution by Product"
            )

            fig.update_layout(
                template="plotly_white",
                height=380
            )

            st.plotly_chart(fig, use_container_width=True)

        st.markdown("#### Product Performance Data")
        st.dataframe(df, use_container_width=True, hide_index=True)

    # REGION CHART

    if region_data:

        st.markdown("### 🌍 Regional Performance")

        df = region_data["data"]
        name_col = region_data["name"]
        revenue_col = region_data["revenue"]

        fig = px.bar(
            df,
            x=name_col,
            y=revenue_col,
            text_auto=".2s",
            title="Region-wise Revenue",
            labels={
                name_col: "Region",
                revenue_col: "Revenue (₹)"
            }
        )

        fig.update_layout(
            template="plotly_white",
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("#### Regional Revenue Data")
        st.dataframe(df, use_container_width=True, hide_index=True)

    # BUSINESS INSIGHTS

    st.markdown("### 💡 Key Business Insights")

    insight1, insight2 = st.columns(2)

    with insight1:

        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-title">Top Performing Product</div>
                <div class="insight-value">{top_product}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with insight2:

        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-title">Top Performing Region</div>
                <div class="insight-value">{top_region}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # RECONCILIATION WARNING

    if product_data and region_data:

        if abs(product_revenue - region_revenue) > 0.01:

            difference = abs(product_revenue - region_revenue)

            st.warning(
                f"Revenue totals do not match: product-wise total is "
                f"{format_inr(product_revenue)}, while region-wise total "
                f"is {format_inr(region_revenue)}. Difference: "
                f"{format_inr(difference)}. Please verify the AI report."
            )


# =====================================================
# AGENT DISPLAY
# =====================================================

def show_agents():

    agents = get_result().get("selected_agents", [])

    descriptions = {
        "sales": "Analyzes sales and revenue performance.",
        "finance": "Provides financial analysis.",
        "customer": "Handles customer-related tasks.",
        "email": "Supports business email automation.",
        "report": "Generates consolidated reports."
    }

    if not agents:
        st.info("Run an automation to see selected agents.")
        return

    columns = st.columns(2)

    for i, agent in enumerate(agents):

        with columns[i % 2]:

            st.markdown(
                f"""
                <div class="agent-card">
                    <div class="agent-name">🤖 {agent.title()} Agent</div>
                    <div class="agent-desc">
                        {descriptions.get(agent, "Business AI agent.")}
                    </div>
                    <p style="color:green;">● Selected for execution</p>
                </div>
                """,
                unsafe_allow_html=True
            )


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.title("⚡ WorkPilot AI")
    st.caption("MULTI-AGENT BUSINESS AUTOMATION")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Run Automation",
            "Agent Workspace",
            "Business Reports",
            "System Status"
        ]
    )

    st.divider()

    st.markdown("### Architecture")
    st.caption("🧠 LangGraph Orchestration")
    st.caption("🤖 Specialized AI Agents")
    st.caption("🔌 MCP Tool Integration")
    st.caption("🛡️ Human-in-the-Loop")
    st.caption("🗄️ SQLite Database")

    st.divider()
    st.caption("WorkPilot AI v1.0.0")


# =====================================================
# PAGE DATA
# =====================================================

result = get_result()
agents = result.get("selected_agents", [])
outputs = result.get("results", {})
final_report = result.get("final_response", "")


# =====================================================
# OVERVIEW
# =====================================================

if page == "Overview":

    st.markdown(
        '<div class="main-title">Business Automation Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Monitor your AI-powered business operations.</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card("Automation Runs", st.session_state.run_count)

    with col2:
        metric_card("Agents Selected", len(agents))

    with col3:
        metric_card("Agent Outputs", len(outputs))

    with col4:
        metric_card(
            "Execution Status",
            "Completed" if result else "Waiting"
        )

    st.markdown("### AI Agent Ecosystem")
    show_agents()

    st.markdown("### Latest Execution")

    if result:

        st.success("Latest automation completed.")

        st.write("Last execution:", st.session_state.last_run_time)

        st.markdown(final_report)

    else:

        st.info("No automation yet. Go to Run Automation.")


# =====================================================
# RUN AUTOMATION
# =====================================================

elif page == "Run Automation":

    st.markdown(
        '<div class="main-title">Business Automation Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Describe a business task for your AI agents.</div>',
        unsafe_allow_html=True
    )

    user_request = st.text_area(
        "Business Request",
        placeholder=(
            "Analyze sales performance and generate a detailed "
            "business report with product-wise and region-wise revenue."
        ),
        height=140
    )

    if st.button(
        "⚡ Execute Automation",
        use_container_width=True
    ):

        if not user_request.strip():

            st.warning("Please enter a business request.")

        else:

            with st.spinner("WorkPilot AI agents are working..."):

                success, error = run_automation(user_request)

            if success:

                st.success("Automation completed successfully!")
                st.rerun()

            else:

                st.error(f"Automation failed: {error}")

    st.markdown("### Example Business Tasks")

    st.write(
        "- Analyze sales performance and generate product-wise revenue."
    )

    st.write(
        "- Analyze regional sales and identify the top-performing region."
    )

    st.write(
        "- Generate a complete sales performance report."
    )


# =====================================================
# AGENT WORKSPACE
# =====================================================

elif page == "Agent Workspace":

    st.markdown(
        '<div class="main-title">Multi-Agent Workspace</div>',
        unsafe_allow_html=True
    )

    show_agents()

    st.markdown("### Agent Execution Results")

    if outputs:

        for agent, output in outputs.items():

            with st.expander(
                f"🤖 {agent.title()} Agent Output"
            ):

                st.markdown(str(output))

    else:

        st.info("Run an automation to see agent outputs.")


# =====================================================
# BUSINESS REPORTS
# =====================================================

elif page == "Business Reports":

    st.markdown(
        '<div class="main-title">Business Intelligence Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Interactive analytics and AI-generated business insights.</div>',
        unsafe_allow_html=True
    )

    if result:

        # POWER BI STYLE ANALYTICS

        render_business_analytics(final_report)

        st.divider()

        # ORIGINAL AI REPORT

        st.markdown("### 📝 Detailed AI Business Report")

        with st.container(border=True):
            st.markdown(final_report or "No report available.")

        # INDIVIDUAL AGENT REPORTS

        st.markdown("### Individual Agent Reports")

        for agent, output in outputs.items():

            with st.expander(
                f"{agent.title()} Agent Report"
            ):

                st.markdown(str(output))

    else:

        st.info("Business reports will appear after your first automation.")


# =====================================================
# SYSTEM STATUS
# =====================================================

elif page == "System Status":

    st.markdown(
        '<div class="main-title">System Status</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Check your WorkPilot AI components.</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### FastAPI Backend")

        try:

            response = requests.get(
                f"{API_URL}/health",
                timeout=5
            )

            if response.ok:

                st.success("Backend is online")
                st.json(response.json())

            else:

                st.error(
                    f"Backend returned HTTP {response.status_code}"
                )

        except requests.exceptions.RequestException:

            st.error("Backend is offline. Start FastAPI.")

    with col2:

        st.markdown("### Application Components")

        components = [
            ("LangGraph", "Workflow orchestration"),
            ("OpenAI", "LLM integration"),
            ("MCP", "Tool communication"),
            ("SQLite", "Business database"),
            ("Streamlit", "Dashboard interface")
        ]

        for name, description in components:

            st.markdown(f"**{name}**")
            st.caption(description)
            st.divider()
