%%writefile app.py
import streamlit as st
import pandas as pd
from google import genai
from prompt_engine import generate_prompt

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Retail Intelligence Copilot",
    page_icon="🛍️",
    layout="wide"
)


st.markdown("""
<div style="background:#142B49;padding:25px 30px;
border-radius:12px;margin-bottom:20px;">
    <h1 style="color:white;margin:0;">
        🛍️ Retail Intelligence Copilot
    </h1>
    <p style="color:#B9D5E5;margin:8px 0 0 0;">
        AI-Powered Retail Analytics & Prompt Engineering Assistant
    </p>
</div>
""", unsafe_allow_html=True)


st.write(
    "Explore different prompt engineering techniques "
    "using illustrative retail business scenarios."
)

# SIDEBAR NAVIGATION
with st.sidebar:
    st.title("🛍️ Retail Copilot")
    st.caption("AI-Powered Retail Analytics")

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

# MODE SELECTION
mode = st.radio(
    "Choose Application Mode",
    ["Demo Mode", "Gemini AI Mode"],
    horizontal=True
)

api_key = ""

if mode == "Gemini AI Mode":
    api_key = st.text_input(
        "Enter your Gemini API Key",
        type="password"
    ).strip()

# RETAIL SAMPLE DATA
data = {
    "Product": [
        "Laptop", "Headphones", "Keyboard",
        "Mouse", "Monitor"
    ],
    "Units Sold": [25, 60, 40, 75, 15],
    "Stock": [5, 10, 3, 20, 2]
}

df = pd.DataFrame(data)

# RETAIL DASHBOARD
st.divider()

st.markdown(
    "<h2 style='color:#142B49;'>📊 Retail Data Dashboard</h2>",
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "📈 Total Units Sold",
        f"{int(df['Units Sold'].sum()):,}"
    )

with col2:
    st.metric(
        "📦 Total Available Stock",
        f"{int(df['Stock'].sum()):,}"
    )

with col3:
    st.metric(
        "🛒 Total Products",
        f"{len(df)}"
    )

# SALES GRAPH
st.subheader("📈 Product Sales Analysis")

st.bar_chart(
    df.set_index("Product")["Units Sold"],
    x_label="Product",
    y_label="Units Sold"
)

# INVENTORY TABLE
st.subheader("📦 Inventory Management")

inventory = df.copy()

inventory["Stock Status"] = inventory["Stock"].apply(
    lambda x: "Low Stock" if x <= 5 else "Available"
)

st.dataframe(
    inventory.style
    .map(
        lambda x: "background-color: #FCE8E6; color: #B42318; font-weight: bold"
        if x == "Low Stock"
        else "background-color: #E4F3ED; color: #16794B; font-weight: bold",
        subset=["Stock Status"]
    ),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Low-stock products are highlighted by their stock status."
)

# SMART BUSINESS INSIGHTS
st.divider()
st.markdown(
    "<h2 style='color:#142B49;'>💡 Smart Business Insights</h2>",
    unsafe_allow_html=True
)
# Calculate business metrics
total_sales = df["Units Sold"].sum()
total_stock = df["Stock"].sum()

best_seller = df.loc[df["Units Sold"].idxmax()]
lowest_stock = df.loc[df["Stock"].idxmin()]

average_sales = df["Units Sold"].mean()
stock_ratio = (total_stock / total_sales) * 100 if total_sales else 0

# Display insight cards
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

# Automatic business observations
st.subheader("📌 Key Business Observations")

low_stock_products = df[df["Stock"] <= 5]

st.success(
    f'{best_seller["Product"]} is the top-selling product '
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
        f'Consider reviewing its replenishment priority.'
    )

st.caption(
    "Insights are automatically calculated from the illustrative sample dataset."
)


# INTERACTIVE PRODUCT ANALYSIS
st.divider()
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
    df["Product"].tolist(),
    key="product_analysis"
)

product_data = df[df["Product"] == selected_product].iloc[0]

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

st.subheader("📌 Product Insights")

st.write(
    f"**{selected_product}** has sold "
    f"**{product_data['Units Sold']} units** "
    f"and currently has **{product_data['Stock']} units** "
    f"in stock."
)

if product_data["Stock"] <= 5:
    st.warning(
        "Inventory attention required: consider reviewing "
        "the replenishment priority for this product."
    )
else:
    st.success(
        "Current stock is above the low-stock threshold."
    )



# PROMPT TECHNIQUES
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

# RETAIL TASKS
tasks = [
    "Sales Analysis",
    "Customer Feedback Analysis",
    "Inventory Management",
    "Product Recommendation",
    "Business Insights"
]

st.divider()
st.markdown(
    "<h2 style='color:#142B49;'>🤖 AI Prompt Engineering Assistant</h2>",
    unsafe_allow_html=True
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



def get_response(technique, task, user_input):
    """Return a demo sample or a live Gemini response."""
    if mode == "Demo Mode":
        return demo_technique_response(technique, task, user_input)

    if not api_key:
        raise ValueError("Please enter your Gemini API key.")

    prompt = generate_prompt(
        technique,
        f"Retail task: {task}\\n\\n{user_input}"
    )

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response. Please try again.")

    return response.text

# GENERATE AI RESPONSE
if st.button("🚀 Generate AI Response", use_container_width=True):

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
                    "Demo Mode: This is a predefined sample response, "
                    "not a live AI-generated answer."
                )

            st.subheader("📋 AI Generated Response")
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



# PROMPT COMPARISON
st.divider()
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

if st.button("Compare Prompts", use_container_width=True):

    if not user_input.strip():
        st.warning("Please enter retail information.")

    elif technique1 == technique2:
        st.warning("Please select two different techniques.")

    elif mode == "Gemini AI Mode" and not api_key:
        st.warning("Please enter your Gemini API key.")

    else:
        try:
            with st.spinner("Comparing prompt techniques..."):

                if mode == "Demo Mode":
                    response1 = demo_technique_response(
                        technique1, task, user_input
                    )

                    response2 = demo_technique_response(
                        technique2, task, user_input
                    )

                    st.info(
                        "Demo Mode: These are illustrative technique "
                        "examples, not live AI-generated responses."
                    )

                else:
                    response1 = get_response(
                        technique1, task, user_input
                    )

                    response2 = get_response(
                        technique2, task, user_input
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

            # COMPARISON TABLE
            comparison = pd.DataFrame({
                "Prompt Technique": [technique1, technique2],
                "Response Word Count": [words1, words2]
            })

            st.divider()
            st.subheader("📊 Comparison Summary")

            st.dataframe(
                comparison,
                use_container_width=True,
                hide_index=True
            )

            # DYNAMIC GRAPH
            st.subheader("📈 Response Word Count Comparison")

            st.bar_chart(
                comparison.set_index("Prompt Technique"),
                y="Response Word Count",
                y_label="Number of Words"
            )

            st.caption(
                "Word counts are calculated from the two displayed "
                "responses. Response length does not indicate accuracy."
            )

        except Exception as e:
            st.error(f"Comparison failed: {e}")



st.divider()

st.caption(
    "Retail Intelligence Copilot | Prompt Engineering Mini Project"
)
