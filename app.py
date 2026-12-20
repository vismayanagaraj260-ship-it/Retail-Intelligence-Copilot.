
import streamlit as st
import pandas as pd
from google import genai
from prompt_engine import generate_prompt

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Retail Intelligence Copilot",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# PROFESSIONAL UI DESIGN
# ==================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F4F7FA;
    color: #243449;
}

section[data-testid="stSidebar"] {
    background-color: #142B49;
    border-right: 1px solid #243F5F;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 12px;
}

section[data-testid="stSidebar"] label {
    padding: 8px 10px;
    border-radius: 8px;
}

.main-header {
    background: #142B49;
    padding: 30px;
    border-radius: 16px;
    margin-bottom: 25px;
    border: 1px solid #294765;
}

.main-header h1 {
    color: #FFFFFF !important;
    font-size: 30px;
    font-weight: 800;
    margin: 0;
}

.main-header p {
    color: #C4D8E9;
    margin-top: 9px;
    font-size: 14px;
}

.section-label {
    color: #16A6A1;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 5px;
}

.section-title {
    color: #142B49;
    font-size: 25px;
    font-weight: 800;
    margin-bottom: 5px;
}

.section-description {
    color: #66788A;
    font-size: 14px;
    margin-bottom: 22px;
}

.metric-card {
    background: #FFFFFF;
    border: 1px solid #DFE7EF;
    border-radius: 14px;
    padding: 20px;
    min-height: 130px;
    box-shadow: 0 3px 12px rgba(20,43,73,0.04);
}

.metric-title {
    color: #718096;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #142B49;
    font-size: 27px;
    font-weight: 800;
    margin-top: 12px;
}

.metric-note {
    color: #16A6A1;
    font-size: 12px;
    margin-top: 5px;
}

.info-card {
    background: #FFFFFF;
    border: 1px solid #DFE7EF;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}

div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DFE7EF;
    border-radius: 12px;
    padding: 16px;
}

div[data-testid="stMetricLabel"] {
    color: #718096;
}

.stButton > button {
    background: #16A6A1;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 18px;
    font-weight: 700;
}

.stButton > button:hover {
    background: #128782;
    color: white;
    border: none;
}

div[data-baseweb="select"] > div {
    border-radius: 9px;
}

.stTextArea textarea {
    border-radius: 10px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #DFE7EF;
    border-radius: 12px;
}

hr {
    border-color: #E1E8EF;
}

.footer {
    text-align: center;
    color: #8291A2;
    font-size: 12px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:12px 0 20px 0;">
        <h2 style="color:white;margin-bottom:4px;">
            🛍️ Retail Copilot
        </h2>
        <p style="color:#B9D5E5;font-size:12px;">
            INTELLIGENT RETAIL ANALYTICS
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### NAVIGATION")

    page = st.radio(
        "Choose a section",
        [
            "Dashboard",
            "Product Analysis",
            "Prompt Assistant",
            "Prompt Comparison"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### APPLICATION MODE")

    mode = st.radio(
        "Choose mode",
        ["Demo Mode", "Gemini AI Mode"],
        label_visibility="collapsed"
    )

    api_key = ""

    if mode == "Gemini AI Mode":

        api_key = st.text_input(
            "Gemini API Key",
            type="password"
        ).strip()

    st.divider()

    st.caption("ACADEMIC MINI PROJECT")
    st.caption("Retail Intelligence Copilot")


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="main-header">
    <h1>🛍️ Retail Intelligence Copilot</h1>
    <p>
        AI-Powered Retail Analytics & Prompt Engineering Assistant
    </p>
</div>
""", unsafe_allow_html=True)


# ==================================================
# SAMPLE DATASET
# ==================================================

data = {
    "Product": [
        "Laptop",
        "Headphones",
        "Keyboard",
        "Mouse",
        "Monitor"
    ],
    "Units Sold": [25, 60, 40, 75, 15],
    "Stock": [5, 10, 3, 20, 2]
}

df = pd.DataFrame(data)


# ==================================================
# BUSINESS METRICS
# ==================================================

total_sales = int(df["Units Sold"].sum())
total_stock = int(df["Stock"].sum())
total_products = len(df)

best_seller = df.loc[df["Units Sold"].idxmax()]
lowest_stock = df.loc[df["Stock"].idxmin()]

average_sales = df["Units Sold"].mean()

stock_ratio = (
    total_stock / total_sales * 100
    if total_sales else 0
)

low_stock_products = df[df["Stock"] <= 5]


# ==================================================
# PROMPT TECHNIQUES
# ==================================================

techniques = [
    "Zero-Shot",
    "One-Shot",
    "Few-Shot",
    "Role-Based",
    "Persona",
    "Contextual",
    "Instruction-Based",
    "Chain-of-Thought",
    "Comparative",
    "Constraint-Based",
    "Structured Output",
    "Negative",
    "Prompt Chaining",
    "Iterative",
    "Template-Based"
]

tasks = [
    "Sales Analysis",
    "Customer Feedback Analysis",
    "Inventory Management",
    "Product Recommendation",
    "Business Insights"
]


# ==================================================
# DEMO RESPONSE FUNCTION
# ==================================================

def demo_technique_response(technique, task, user_input):

    examples = {

        "Zero-Shot":
            f"Task: {task}. Analyze the retail information and identify business trends, findings and recommendations.",

        "One-Shot":
            f"Example: A product with high sales needs sufficient stock. Apply this example to {task} and suggest a business action.",

        "Few-Shot":
            f"Examples: High sales indicate demand. Low stock indicates replenishment needs. Apply these examples to {task}.",

        "Role-Based":
            f"As a retail business analyst, examine {task}. Identify sales patterns and inventory concerns.",

        "Persona":
            f"As an experienced retail consultant, analyze {task} and suggest practical improvements.",

        "Contextual":
            f"Context: A retail store wants to improve sales and inventory planning. Analyze {task} using this context.",

        "Instruction-Based":
            f"Analyze {task}. Identify important data, list three findings and provide two recommendations.",

        "Chain-of-Thought":
            f"Analyze {task} by identifying relevant factors, summarizing findings and explaining your recommendations.",

        "Comparative":
            f"Compare the important factors in {task}. Identify differences and the most important business priority.",

        "Constraint-Based":
            f"Analyze {task} using simple language. Give exactly three findings and two recommendations.",

        "Structured Output":
            f"Present the analysis of {task} using Overview, Key Findings, Business Risks and Recommendations.",

        "Negative":
            f"Analyze {task}. Avoid unsupported assumptions, irrelevant information and repetitive statements.",

        "Prompt Chaining":
            f"Step 1: Identify important information for {task}. Step 2: Interpret findings. Step 3: Suggest improvements.",

        "Iterative":
            f"Provide an initial analysis of {task}. Identify additional information that could improve the analysis.",

        "Template-Based":
            f"Retail Task: {task}\nObjective: Analyze the supplied information.\nFindings: Identify patterns.\nAction: Suggest improvements."
    }

    return (
        f"Technique: {technique}\n\n"
        f"{examples[technique]}\n\n"
        f"Retail Information:\n{user_input}"
    )


# ==================================================
# GEMINI RESPONSE FUNCTION
# ==================================================

def get_response(technique, task, user_input):

    if mode == "Demo Mode":

        return demo_technique_response(
            technique,
            task,
            user_input
        )

    if not api_key:

        raise ValueError("Please enter your Gemini API key.")

    prompt = generate_prompt(
        technique,
        f"Retail Task: {task}\n\n{user_input}"
    )

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    if not response.text:

        raise ValueError("Gemini returned an empty response.")

    return response.text


# ==================================================
# PAGE 1: DASHBOARD
# ==================================================

if page == "Dashboard":

    st.markdown("""
    <div class="section-label">OVERVIEW</div>
    <div class="section-title">📊 Retail Dashboard</div>
    <div class="section-description">
        Monitor sales performance, inventory and business insights.
    </div>
    """, unsafe_allow_html=True)

    # KPI CARDS

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">📈 TOTAL UNITS SOLD</div>
            <div class="metric-value">{total_sales:,}</div>
            <div class="metric-note">Across all products</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">📦 AVAILABLE STOCK</div>
            <div class="metric-value">{total_stock:,}</div>
            <div class="metric-note">Current inventory units</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">🛒 TOTAL PRODUCTS</div>
            <div class="metric-value">{total_products}</div>
            <div class="metric-note">Products tracked</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    # CHARTS

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 📈 Product Sales")

        st.bar_chart(
            df,
            x="Product",
            y="Units Sold",
            x_label="Product",
            y_label="Units Sold"
        )

    with col2:

        st.markdown("### 📦 Stock Availability")

        st.bar_chart(
            df,
            x="Product",
            y="Stock",
            x_label="Product",
            y_label="Available Stock"
        )

    st.divider()

    # INVENTORY

    st.markdown("### 📋 Inventory Management")

    inventory = df.copy()

    inventory["Stock Status"] = inventory["Stock"].apply(
        lambda x: "Low Stock" if x <= 5 else "Available"
    )

    st.dataframe(
        inventory,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Low-stock products are identified using a threshold of 5 units."
    )

    st.divider()

    # BUSINESS INSIGHTS

    st.markdown("""
    <div class="section-label">ANALYTICS</div>
    <div class="section-title">💡 Smart Business Insights</div>
    <div class="section-description">
        Automatically calculated observations from the sample dataset.
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "🏆 Best Seller",
            best_seller["Product"],
            f'{best_seller["Units Sold"]} units sold'
        )

    with col2:

        st.metric(
            "⚠️ Lowest Stock",
            lowest_stock["Product"],
            f'{lowest_stock["Stock"]} units left'
        )

    with col3:

        st.metric(
            "📊 Average Sales",
            f"{average_sales:.1f} units"
        )

    with col4:

        st.metric(
            "📦 Stock-to-Sales",
            f"{stock_ratio:.1f}%"
        )

    st.subheader("📌 Key Business Observations")

    st.success(
        f'{best_seller["Product"]} is the best-selling product '
        f'with {best_seller["Units Sold"]} units sold.'
    )

    st.warning(
        f'{lowest_stock["Product"]} has the lowest available stock '
        f'with only {lowest_stock["Stock"]} units.'
    )

    if not low_stock_products.empty:

        priority_product = low_stock_products.loc[
            low_stock_products["Units Sold"].idxmax()
        ]

        st.info(
            f'{priority_product["Product"]} has low stock and '
            f'{priority_product["Units Sold"]} units sold. '
            "Review its replenishment priority."
        )

    st.caption(
        "All metrics and observations are based on illustrative sample data."
    )


# ==================================================
# PAGE 2: PRODUCT ANALYSIS
# ==================================================

elif page == "Product Analysis":

    st.markdown("""
    <div class="section-label">PRODUCT INTELLIGENCE</div>
    <div class="section-title">🔎 Product Analysis</div>
    <div class="section-description">
        Explore individual product sales and inventory performance.
    </div>
    """, unsafe_allow_html=True)

    selected_product = st.selectbox(
        "Choose a Product",
        df["Product"].tolist()
    )

    product_data = df[
        df["Product"] == selected_product
    ].iloc[0]

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "📈 Units Sold",
            int(product_data["Units Sold"])
        )

    with col2:

        st.metric(
            "📦 Available Stock",
            int(product_data["Stock"])
        )

    with col3:

        st.metric(
            "📋 Stock Status",
            "Low Stock" if product_data["Stock"] <= 5
            else "Available"
        )

    st.divider()

    st.subheader("📊 Product Performance")

    product_chart = pd.DataFrame({
        "Category": [
            "Units Sold",
            "Available Stock"
        ],
        "Quantity": [
            int(product_data["Units Sold"]),
            int(product_data["Stock"])
        ]
    })

    st.bar_chart(
        product_chart,
        x="Category",
        y="Quantity"
    )

    st.divider()

    st.subheader("📌 Product Insights")

    st.markdown(f"""
    <div class="info-card">
        <h3 style="color:#142B49;">{selected_product}</h3>
        <p>Units sold: <b>{int(product_data["Units Sold"])}</b></p>
        <p>Available stock: <b>{int(product_data["Stock"])}</b></p>
    </div>
    """, unsafe_allow_html=True)

    if product_data["Stock"] <= 5:

        st.warning(
            "Inventory attention required: review the replenishment priority."
        )

    else:

        st.success(
            "Current stock is above the low-stock threshold."
        )


# ==================================================
# PAGE 3: PROMPT ASSISTANT
# ==================================================

elif page == "Prompt Assistant":

    st.markdown("""
    <div class="section-label">ARTIFICIAL INTELLIGENCE</div>
    <div class="section-title">🤖 Prompt Engineering Assistant</div>
    <div class="section-description">
        Generate retail-focused prompts using different techniques.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        technique = st.selectbox(
            "Select Prompt Technique",
            techniques
        )

    with col2:

        task = st.selectbox(
            "Select Retail Task",
            tasks
        )

    default_data = """Product       Units Sold    Stock
Laptop        25            5
Headphones    60            10
Keyboard      40            3
Mouse         75            20
Monitor       15            2
"""

    user_input = st.text_area(
        "Enter Retail Data or Your Question",
        value=default_data,
        height=180
    )

    if st.button(
        "🚀 Generate AI Response",
        use_container_width=True
    ):

        if not user_input.strip():

            st.warning("Please enter retail information.")

        elif mode == "Gemini AI Mode" and not api_key:

            st.warning("Please enter your Gemini API key.")

        else:

            try:

                with st.spinner("Generating response..."):

                    result = get_response(
                        technique,
                        task,
                        user_input
                    )

                st.success("Response generated successfully!")

                if mode == "Demo Mode":

                    st.info(
                        "Demo Mode: This is a predefined illustrative "
                        "sample, not a live AI-generated response."
                    )

                st.markdown("### 📋 Generated Response")

                st.markdown(result)

                prompt = generate_prompt(
                    technique,
                    f"Retail Task: {task}\n\n{user_input}"
                )

                with st.expander("View Generated Prompt"):

                    st.code(prompt)

                with st.expander("View Selected Technique"):

                    st.write(technique)

            except Exception as e:

                st.error(f"Something went wrong: {e}")


# ==================================================
# PAGE 4: PROMPT COMPARISON
# ==================================================

elif page == "Prompt Comparison":

    st.markdown("""
    <div class="section-label">TECHNIQUE EVALUATION</div>
    <div class="section-title">🔍 Prompt Comparison</div>
    <div class="section-description">
        Compare outputs generated using different prompt techniques.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        technique1 = st.selectbox(
            "First Technique",
            techniques,
            key="technique1"
        )

    with col2:

        technique2 = st.selectbox(
            "Second Technique",
            techniques,
            index=2,
            key="technique2"
        )

    comparison_task = st.selectbox(
        "Select Retail Task",
        tasks,
        key="comparison_task"
    )

    comparison_input = st.text_area(
        "Retail Information",
        value="""Laptop: 25 sold, 5 stock
Headphones: 60 sold, 10 stock
Keyboard: 40 sold, 3 stock
Mouse: 75 sold, 20 stock
Monitor: 15 sold, 2 stock""",
        height=150,
        key="comparison_input"
    )

    if st.button(
        "Compare Prompt Techniques",
        use_container_width=True
    ):

        if not comparison_input.strip():

            st.warning("Please enter retail information.")

        elif technique1 == technique2:

            st.warning("Please select two different techniques.")

        elif mode == "Gemini AI Mode" and not api_key:

            st.warning("Please enter your Gemini API key.")

        else:

            try:

                with st.spinner("Comparing prompt techniques..."):

                    response1 = get_response(
                        technique1,
                        comparison_task,
                        comparison_input
                    )

                    response2 = get_response(
                        technique2,
                        comparison_task,
                        comparison_input
                    )

                if mode == "Demo Mode":

                    st.info(
                        "Demo Mode: These are illustrative examples, "
                        "not live AI-generated responses."
                    )

                st.divider()

                col1, col2 = st.columns(2)

                with col1:

                    st.subheader(technique1)
                    st.write(response1)

                with col2:

                    st.subheader(technique2)
                    st.write(response2)

                words1 = len(response1.split())
                words2 = len(response2.split())

                comparison = pd.DataFrame({
                    "Prompt Technique": [
                        technique1,
                        technique2
                    ],
                    "Response Word Count": [
                        words1,
                        words2
                    ]
                })

                st.divider()

                st.subheader("📊 Comparison Summary")

                st.dataframe(
                    comparison,
                    use_container_width=True,
                    hide_index=True
                )

                st.subheader("📈 Word Count Comparison")

                st.bar_chart(
                    comparison,
                    x="Prompt Technique",
                    y="Response Word Count",
                    x_label="Prompt Technique",
                    y_label="Number of Words"
                )

                st.caption(
                    "Word count measures response length, not response accuracy or quality."
                )

            except Exception as e:

                st.error(f"Comparison failed: {e}")


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown("""
<div class="footer">
    <b>Retail Intelligence Copilot</b><br>
    AI-Powered Retail Analytics & Prompt Engineering Assistant<br>
    Academic Mini Project | Illustrative Sample Dataset
</div>
""", unsafe_allow_html=True)
