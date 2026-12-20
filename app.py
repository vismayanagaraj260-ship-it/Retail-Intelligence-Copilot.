
import streamlit as st
import pandas as pd
from google import genai
from prompt_engine import generate_prompt

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Retail Intelligence Copilot",
    page_icon="🛍️",
    layout="wide"
)

# --------------------------------------------------
# PROFESSIONAL NAVY + TEAL THEME
# --------------------------------------------------

st.markdown("""
<style>

/* Main page */
.stApp {
    background-color: #F4F7FA;
    color: #172B45;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #142B49;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #FFFFFF !important;
}

/* Headings */
h1, h2, h3 {
    color: #142B49 !important;
}

/* Main title */
.main-header {
    background-color: #142B49;
    padding: 25px 30px;
    border-radius: 12px;
    margin-bottom: 20px;
}

.main-header h1 {
    color: #FFFFFF !important;
    margin: 0;
    font-size: 34px;
}

.main-header p {
    color: #D5E2EF;
    margin: 8px 0 0 0;
    font-size: 16px;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE5EE;
    border-radius: 12px;
    padding: 18px;
    box-shadow: 0 2px 7px rgba(20,43,73,0.05);
}

[data-testid="stMetricLabel"] {
    color: #52677E !important;
}

[data-testid="stMetricValue"] {
    color: #142B49 !important;
}

/* Buttons */
.stButton > button {
    background-color: #16A6A1;
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    padding: 10px 18px;
}

.stButton > button:hover {
    background-color: #118783;
    color: #FFFFFF;
}

/* Inputs */
.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 8px;
}

/* Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #DCE5EE;
    border-radius: 10px;
}

/* Information boxes */
.stAlert {
    border-radius: 9px;
}

/* Footer */
.footer {
    text-align: center;
    color: #65788D;
    font-size: 13px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:15px 5px 25px;">
        <div style="font-size:42px;">🛍️</div>
        <h2 style="color:white !important;font-size:22px;">
            Retail Intelligence Copilot
        </h2>
        <p style="color:#B9CCDE !important;font-size:12px;">
            AI-Powered Retail Analytics
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Application Mode")

    mode = st.radio(
        "Choose Mode",
        ["Demo Mode", "Gemini AI Mode"],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Navigation")

    st.markdown("""
    <div style="line-height:2.4;color:white;">
        🏠 Home<br>
        📊 Retail Dashboard<br>
        💡 Business Insights<br>
        🔎 Product Analysis<br>
        🤖 Prompt Engineering<br>
        📈 Prompt Comparison
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <div style="background:#203D60;padding:15px;border-radius:10px;
    text-align:center;">
        <h3 style="color:white !important;">Smarter Prompts.</h3>
        <p style="color:#D5E2EF !important;">
        Smarter Business.
        </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# API KEY
# --------------------------------------------------

api_key = ""

if mode == "Gemini AI Mode":

    st.sidebar.markdown("### Gemini API")

    api_key = st.sidebar.text_input(
        "Enter Gemini API Key",
        type="password"
    ).strip()


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown("""
<div class="main-header">
    <h1>🛍️ Retail Intelligence Copilot</h1>
    <p>
    AI-Powered Retail Analytics & Prompt Engineering Assistant
    </p>
</div>
""", unsafe_allow_html=True)

st.write(
    "Explore retail business data, understand business performance "
    "and experiment with different prompt engineering techniques."
)

if mode == "Demo Mode":
    st.info("You are currently using Demo Mode with illustrative sample data.")
else:
    st.success("Gemini AI Mode selected. Enter your API key in the sidebar.")


# --------------------------------------------------
# RETAIL SAMPLE DATA
# --------------------------------------------------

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

total_sales = int(df["Units Sold"].sum())
total_stock = int(df["Stock"].sum())
total_products = len(df)

best_seller = df.loc[df["Units Sold"].idxmax()]
lowest_stock = df.loc[df["Stock"].idxmin()]

average_sales = df["Units Sold"].mean()

stock_ratio = (
    total_stock / total_sales * 100
    if total_sales > 0 else 0
)


# --------------------------------------------------
# RETAIL DASHBOARD
# --------------------------------------------------

st.divider()

st.markdown(
    "<h2>📊 Retail Data Dashboard</h2>",
    unsafe_allow_html=True
)

st.caption("Overview of product sales and inventory performance.")

# KPI CARDS

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "📈 Total Units Sold",
        f"{total_sales:,}"
    )

with col2:
    st.metric(
        "📦 Total Available Stock",
        f"{total_stock:,}"
    )

with col3:
    st.metric(
        "🛒 Total Products",
        total_products
    )


# --------------------------------------------------
# SALES AND STOCK GRAPHS
# --------------------------------------------------

st.markdown("### Product Performance")

chart1, chart2 = st.columns(2)

with chart1:
    st.markdown("#### 📈 Units Sold by Product")
    st.bar_chart(
        df,
        x="Product",
        y="Units Sold",
        x_label="Product",
        y_label="Units Sold"
    )

with chart2:
    st.markdown("#### 📦 Stock Availability by Product")
    st.bar_chart(
        df,
        x="Product",
        y="Stock",
        x_label="Product",
        y_label="Available Stock"
    )


# --------------------------------------------------
# INVENTORY MANAGEMENT
# --------------------------------------------------

st.markdown("### 📦 Inventory Management")

inventory = df.copy()

inventory["Stock Status"] = inventory["Stock"].apply(
    lambda x: "Low Stock" if x <= 5 else "Available"
)

st.dataframe(
    inventory.style.map(
        lambda x:
        "background-color: #FCE8E6; color: #B42318; font-weight: bold"
        if x == "Low Stock"
        else "background-color: #E4F3ED; color: #16794B; font-weight: bold",
        subset=["Stock Status"]
    ),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Products with 5 or fewer available units are classified as Low Stock."
)


# --------------------------------------------------
# SMART BUSINESS INSIGHTS
# --------------------------------------------------

st.divider()

st.markdown(
    "<h2>💡 Smart Business Insights</h2>",
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🏆 Best-Selling Product",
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
        "📦 Stock-to-Sales Ratio",
        f"{stock_ratio:.1f}%"
    )


st.markdown("### 📌 Key Business Observations")

low_stock_products = df[df["Stock"] <= 5]

st.success(
    f'{best_seller["Product"]} is the best-selling product '
    f'with {best_seller["Units Sold"]} units sold.'
)

st.warning(
    f'{lowest_stock["Product"]} has the lowest available stock '
    f'with only {lowest_stock["Stock"]} units.'
)

if not low_stock_products.empty:

    st.info(
        "Products requiring inventory attention: "
        + ", ".join(low_stock_products["Product"].tolist())
    )

st.write(
    "The business can review inventory levels and consider "
    "replenishment priorities for products with low stock."
)

st.caption(
    "Business insights are automatically calculated using the illustrative sample dataset."
)


# --------------------------------------------------
# INTERACTIVE PRODUCT ANALYSIS
# --------------------------------------------------

st.divider()

st.markdown(
    "<h2>🔎 Interactive Product Analysis</h2>",
    unsafe_allow_html=True
)

st.write(
    "Select a product to explore its sales performance "
    "and current inventory."
)

selected_product = st.selectbox(
    "Choose a Product",
    df["Product"].tolist(),
    key="product_analysis"
)

product_data = df[
    df["Product"] == selected_product
].iloc[0]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Units Sold",
        int(product_data["Units Sold"])
    )

with col2:
    st.metric(
        "Available Stock",
        int(product_data["Stock"])
    )

with col3:
    st.metric(
        "Stock Status",
        "Low Stock" if product_data["Stock"] <= 5
        else "Available"
    )

st.markdown("### 📌 Product Insights")

st.write(
    f"**{selected_product}** has sold "
    f"**{product_data['Units Sold']} units** "
    f"and currently has **{product_data['Stock']} units** in stock."
)

if product_data["Stock"] <= 5:

    st.warning(
        "Inventory attention required. Consider reviewing "
        "the replenishment priority for this product."
    )

else:

    st.success(
        "Current stock is above the low-stock threshold."
    )


# --------------------------------------------------
# PROMPT ENGINEERING TECHNIQUES
# --------------------------------------------------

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


# --------------------------------------------------
# DEMO RESPONSE FUNCTION
# --------------------------------------------------

def demo_technique_response(technique, task, user_input):

    examples = {

        "Zero-Shot":
            f"Task: {task}. Analyze the retail information and identify the main business trends, important findings and recommended actions.",

        "One-Shot":
            f"Example: A product with high sales needs sufficient stock. Now analyze this retail task: {task}. Identify the main finding and suggest one business action.",

        "Few-Shot":
            f"Examples: High sales indicate demand. Low stock indicates replenishment needs. Low sales may require promotion. Apply these examples to {task} and provide findings and recommendations.",

        "Role-Based":
            f"As a retail business analyst, examine {task}. Identify sales patterns, inventory concerns and practical business recommendations.",

        "Persona":
            f"As an experienced retail consultant, provide a business-focused analysis of {task}. Explain the findings in simple language and suggest improvements.",

        "Contextual":
            f"Context: A retail store wants to improve customer satisfaction, sales and inventory planning. Analyze {task} using this business context and recommend suitable actions.",

        "Instruction-Based":
            f"Analyze {task}. First identify the important data, then list three findings, and finally provide two actionable business recommendations.",

        "Chain-of-Thought":
            f"Analyze {task} by identifying the relevant factors, summarizing the key findings and giving a concise explanation for your recommendations.",

        "Comparative":
            f"Compare the important retail factors in {task}. Identify differences, advantages, disadvantages and the most important business priority.",

        "Constraint-Based":
            f"Analyze {task} using simple language. Give exactly three key findings and two practical recommendations. Keep the response concise.",

        "Structured Output":
            f"Present the analysis of {task} using the headings: Overview, Key Findings, Business Risks and Recommendations.",

        "Negative":
            f"Analyze {task}. Avoid unsupported assumptions, irrelevant information and repetitive statements. Focus only on useful retail findings.",

        "Prompt Chaining":
            f"Step 1: Identify important retail information for {task}. Step 2: Interpret the findings. Step 3: Suggest business improvements.",

        "Iterative":
            f"First provide an initial analysis of {task}. Then identify what additional information would improve the analysis and suggest a refined recommendation.",

        "Template-Based":
            f"Retail Task: {task}\nObjective: Analyze the supplied information.\nFindings: Identify important patterns.\nAction: Suggest business improvements."
    }

    return (
        f"Technique: {technique}\n\n"
        f"{examples[technique]}\n\n"
        f"Retail Information:\n{user_input}"
    )


# --------------------------------------------------
# RESPONSE GENERATION FUNCTION
# --------------------------------------------------

def get_response(technique, task, user_input):

    if mode == "Demo Mode":

        return demo_technique_response(
            technique,
            task,
            user_input
        )

    prompt = generate_prompt(
        technique,
        f"Retail Task: {task}\n\n{user_input}"
    )

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text


# --------------------------------------------------
# AI PROMPT ENGINEERING ASSISTANT
# --------------------------------------------------

st.divider()

st.markdown(
    "<h2>🤖 AI Prompt Engineering Assistant</h2>",
    unsafe_allow_html=True
)

st.write(
    "Experiment with 15 prompt engineering techniques "
    "across different retail business scenarios."
)

col1, col2 = st.columns(2)

with col1:

    technique = st.selectbox(
        "Select Prompt Engineering Technique",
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
                    "technique example, not a live AI-generated answer."
                )

            st.markdown("### 📋 AI Generated Response")

            st.markdown(result)

            prompt = generate_prompt(
                technique,
                f"Retail task: {task}\n\n{user_input}"
            )

            with st.expander("View Generated Prompt"):

                st.code(prompt)

            with st.expander("View Selected Technique"):

                st.write(technique)

        except Exception as e:

            st.error(f"Something went wrong: {e}")


# --------------------------------------------------
# PROMPT COMPARISON
# --------------------------------------------------

st.divider()

st.markdown(
    "<h2>🔍 Prompt Comparison</h2>",
    unsafe_allow_html=True
)

st.write(
    "Compare how two different prompt engineering techniques "
    "generate responses for the same retail information."
)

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


if st.button(
    "📊 Compare Prompts",
    use_container_width=True
):

    if not user_input.strip():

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
                    task,
                    user_input
                )

                response2 = get_response(
                    technique2,
                    task,
                    user_input
                )

            if mode == "Demo Mode":

                st.info(
                    "Demo Mode: These are illustrative technique "
                    "examples, not live AI-generated responses."
                )

            # DISPLAY RESPONSES

            col1, col2 = st.columns(2)

            with col1:

                st.markdown(f"### {technique1}")

                st.write(response1)

            with col2:

                st.markdown(f"### {technique2}")

                st.write(response2)


            # WORD COUNT

            words1 = len(response1.split())

            words2 = len(response2.split())


            # COMPARISON TABLE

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

            st.markdown("### 📊 Comparison Summary")

            st.dataframe(
                comparison,
                use_container_width=True,
                hide_index=True
            )


            # COMPARISON GRAPH

            st.markdown("### 📈 Response Word Count Comparison")

            st.bar_chart(
                comparison.set_index("Prompt Technique"),
                y="Response Word Count",
                y_label="Number of Words"
            )

            st.caption(
                "Word counts are calculated from the displayed responses. "
                "Response length does not indicate accuracy or quality."
            )

        except Exception as e:

            st.error(f"Comparison failed: {e}")


# --------------------------------------------------
# ABOUT SECTION
# --------------------------------------------------

st.divider()

with st.expander("ℹ️ About Retail Intelligence Copilot"):

    st.markdown("""
    **Retail Intelligence Copilot** is an AI-powered retail
    analytics and prompt engineering mini-project.

    **Main Features**

    - Retail sales and inventory dashboard
    - Automatic business insights
    - Interactive product analysis
    - 15 prompt engineering techniques
    - Demo Mode and Gemini AI Mode
    - Prompt comparison

    **Technologies Used**

    - Python
    - Streamlit
    - Pandas
    - Google Gemini API

    **Dataset**

    This project uses illustrative sample retail data
    for demonstration and analysis.
    """)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    <hr>
    <p><b>Retail Intelligence Copilot</b></p>
    <p>AI-Powered Retail Analytics & Prompt Engineering Assistant</p>
    <p>Academic Mini Project | Python • Streamlit • Pandas • Gemini AI</p>
</div>
""", unsafe_allow_html=True)
