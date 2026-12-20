
import streamlit as st
import pandas as pd
from google import genai
from prompt_engine import generate_prompt

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Retail Intelligence Copilot",
    page_icon="🛍️",
    layout="wide"
)

# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F4F7FA;
    color: #263445;
}

section[data-testid="stSidebar"] {
    background-color: #142B49;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

h1, h2, h3 {
    color: #142B49;
}

div[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #DCE4EC;
    padding: 18px;
    border-radius: 12px;
}

.stButton > button {
    background-color: #16A6A1;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #128782;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.title("🛍️ Retail Copilot")
    st.caption("AI-Powered Retail Analytics")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Product Analysis",
            "Prompt Assistant",
            "Prompt Comparison"
        ]
    )

    st.divider()

    st.subheader("Application Mode")

    mode = st.radio(
        "Select Mode",
        ["Demo Mode", "Gemini AI Mode"]
    )

    api_key = ""

    if mode == "Gemini AI Mode":
        api_key = st.text_input(
            "Gemini API Key",
            type="password"
        ).strip()

    st.divider()

    st.caption("Retail Intelligence Copilot")
    st.caption("Academic Mini Project")

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div style="
background:#142B49;
padding:25px 30px;
border-radius:12px;
margin-bottom:20px;
">
<h1 style="color:white;margin:0;">
🛍️ Retail Intelligence Copilot
</h1>
<p style="color:#B9D5E5;margin:8px 0 0 0;">
AI-Powered Retail Analytics & Prompt Engineering Assistant
</p>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Explore retail analytics and prompt engineering "
    "using an illustrative sample dataset."
)

# ==========================================
# SAMPLE RETAIL DATA
# ==========================================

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

# ==========================================
# COMMON BUSINESS METRICS
# ==========================================

total_sales = df["Units Sold"].sum()
total_stock = df["Stock"].sum()

best_seller = df.loc[df["Units Sold"].idxmax()]
lowest_stock = df.loc[df["Stock"].idxmin()]

average_sales = df["Units Sold"].mean()

stock_ratio = (
    total_stock / total_sales
) * 100 if total_sales else 0

low_stock_products = df[df["Stock"] <= 5]

# ==========================================
# PROMPT TECHNIQUES
# ==========================================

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

# ==========================================
# DEMO RESPONSE FUNCTION
# ==========================================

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

# ==========================================
# GEMINI RESPONSE FUNCTION
# ==========================================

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

# ==========================================
# PAGE 1: RETAIL DASHBOARD
# ==========================================

if page == "Dashboard":

    st.markdown(
        "<h2 style='color:#142B49;'>📊 Retail Data Dashboard</h2>",
        unsafe_allow_html=True
    )

    st.write("Overview of retail sales and inventory performance.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📈 Total Units Sold", f"{total_sales:,}")

    with col2:
        st.metric("📦 Available Stock", f"{total_stock:,}")

    with col3:
        st.metric("🛒 Total Products", len(df))

    st.divider()

    # SALES CHART

    st.subheader("📈 Product Sales Analysis")

    st.bar_chart(
        df,
        x="Product",
        y="Units Sold",
        x_label="Product",
        y_label="Units Sold"
    )

    # STOCK CHART

    st.subheader("📦 Stock Availability Analysis")

    st.bar_chart(
        df,
        x="Product",
        y="Stock",
        x_label="Product",
        y_label="Available Stock"
    )

    st.divider()

    # INVENTORY TABLE

    st.subheader("📋 Inventory Management")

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
        "Products with stock of 5 units or less are classified as Low Stock."
    )

    st.divider()

    # BUSINESS INSIGHTS

    st.markdown(
        "<h2 style='color:#142B49;'>💡 Smart Business Insights</h2>",
        unsafe_allow_html=True
    )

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
            f"{average_sales:.1f}"
        )

    with col4:
        st.metric(
            "📦 Stock-to-Sales Ratio",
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
        "Insights are automatically calculated from the illustrative sample dataset."
    )

# ==========================================
# PAGE 2: PRODUCT ANALYSIS
# ==========================================

elif page == "Product Analysis":

    st.markdown(
        "<h2 style='color:#142B49;'>🔎 Interactive Product Analysis</h2>",
        unsafe_allow_html=True
    )

    st.write(
        "Select a product to explore its sales performance "
        "and current inventory."
    )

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

    st.divider()

    st.subheader("📊 Product Sales and Stock")

    product_chart = pd.DataFrame({
        "Category": ["Units Sold", "Available Stock"],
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

    st.subheader("📌 Product Insights")

    st.write(
        f"**{selected_product}** has sold "
        f"**{product_data['Units Sold']} units** "
        f"and currently has **{product_data['Stock']} units** in stock."
    )

    if product_data["Stock"] <= 5:

        st.warning(
            "Inventory attention required: review the replenishment priority."
        )

    else:

        st.success(
            "Current stock is above the low-stock threshold."
        )

# ==========================================
# PAGE 3: PROMPT ASSISTANT
# ==========================================

elif page == "Prompt Assistant":

    st.markdown(
        "<h2 style='color:#142B49;'>🤖 AI Prompt Engineering Assistant</h2>",
        unsafe_allow_html=True
    )

    st.write(
        "Explore different prompt engineering techniques "
        "using retail business scenarios."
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
                        "sample, not a live AI-generated answer."
                    )

                st.subheader("📋 AI Generated Response")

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

# ==========================================
# PAGE 4: PROMPT COMPARISON
# ==========================================

elif page == "Prompt Comparison":

    st.markdown(
        "<h2 style='color:#142B49;'>🔍 Prompt Comparison</h2>",
        unsafe_allow_html=True
    )

    st.write(
        "Compare how different prompt engineering techniques "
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

    comparison_task = st.selectbox(
        "Select Retail Task",
        tasks,
        key="comparison_task"
    )

    comparison_input = st.text_area(
        "Retail Information for Comparison",
        value="""Laptop: 25 sold, 5 stock
Headphones: 60 sold, 10 stock
Keyboard: 40 sold, 3 stock
Mouse: 75 sold, 20 stock
Monitor: 15 sold, 2 stock""",
        height=150,
        key="comparison_input"
    )

    if st.button(
        "Compare Prompts",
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
                        "Demo Mode: These are illustrative technique "
                        "examples, not live AI-generated responses."
                    )

                # DISPLAY RESPONSES

                col1, col2 = st.columns(2)

                with col1:

                    st.subheader(technique1)

                    st.write(response1)

                with col2:

                    st.subheader(technique2)

                    st.write(response2)

                # WORD COUNT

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

                st.subheader("📈 Response Word Count Comparison")

                st.bar_chart(
                    comparison,
                    x="Prompt Technique",
                    y="Response Word Count",
                    x_label="Prompt Technique",
                    y_label="Number of Words"
                )

                st.caption(
                    "Word counts are calculated from the displayed responses. "
                    "Response length does not indicate accuracy."
                )

            except Exception as e:

                st.error(f"Comparison failed: {e}")

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Retail Intelligence Copilot | AI-Powered Retail Analytics "
    "& Prompt Engineering Assistant | Academic Mini Project"
)
