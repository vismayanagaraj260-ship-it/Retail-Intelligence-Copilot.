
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

st.title("🛍️ Retail Intelligence Copilot")
st.subheader("AI-Powered Prompt Engineering Assistant")

st.write(
    "Explore different prompt engineering techniques "
    "using real-world retail business scenarios."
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
st.header("📊 Retail Data Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Units Sold", int(df["Units Sold"].sum()))

with col2:
    st.metric("Total Available Stock", int(df["Stock"].sum()))

with col3:
    st.metric("Products", len(df))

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

st.dataframe(inventory, use_container_width=True)

st.caption(
    "Low-stock products are highlighted by their stock status."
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
st.header("🤖 AI Prompt Engineering Assistant")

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

# DEMO RESPONSES
def demo_response(task):
    responses = {
        "Sales Analysis": """
### Sales Analysis

- Total units sold: 215
- Best-selling product: Mouse (75 units)
- Second best-selling product: Headphones (60 units)
- Lowest sales: Monitor (15 units)

**Business Insight:** Maintain sufficient stock for products
with high customer demand.
""",

        "Inventory Management": """
### Inventory Analysis

- Keyboard has only 3 units remaining.
- Monitor has only 2 units remaining.
- Laptop has 5 units remaining.

**Business Insight:** Keyboard and Monitor require immediate
stock monitoring and possible replenishment.
""",

        "Customer Feedback Analysis": """
### Customer Feedback Analysis

- Identify positive and negative feedback.
- Group repeated customer complaints.
- Identify areas for product improvement.

**Business Insight:** Customer feedback can help improve
product quality and customer satisfaction.
""",

        "Product Recommendation": """
### Product Recommendations

- Mouse has the highest sales.
- Headphones are also popular.
- Consider product availability before recommending items.

**Business Insight:** Recommend popular products while
considering customer demand and stock.
""",

        "Business Insights": """
### Business Insights

- Mouse is the top-selling product.
- Keyboard and Monitor have low stock.
- Sales and inventory should be monitored together.

**Business Insight:** Use sales trends and stock levels
to support better business decisions.
"""
    }

    return responses[task]


def get_response(technique, task, user_input):
    if mode == "Demo Mode":
        return demo_response(task)

    prompt = generate_prompt(
        technique,
        f"Retail task: {task}\n\n{user_input}"
    )

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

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
st.header("🔍 Prompt Comparison")

st.write(
    "Compare two prompt engineering techniques "
    "using the same retail information."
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

                response1 = get_response(
                    technique1, task, user_input
                )

                response2 = get_response(
                    technique2, task, user_input
                )

            if mode == "Demo Mode":
                st.info(
                    "Demo comparison: These are illustrative sample "
                    "responses, not live technique comparisons."
                )

            col1, col2 = st.columns(2)

            with col1:
                st.subheader(technique1)
                st.markdown(response1)

            with col2:
                st.subheader(technique2)
                st.markdown(response2)

            # COMPARISON TABLE
            words1 = len(response1.split())
            words2 = len(response2.split())

            comparison = pd.DataFrame({
                "Technique": [technique1, technique2],
                "Response Words": [words1, words2]
            })

            st.subheader("📊 Comparison Summary")
            st.dataframe(
                comparison,
                use_container_width=True,
                hide_index=True
            )

            # WORD COUNT GRAPH
            st.subheader("📈 Response Length Comparison")

            st.bar_chart(
                comparison.set_index("Technique"),
                x_label="Prompt Technique",
                y_label="Number of Words"
            )

            st.caption(
                "This graph compares response length, "
                "not response accuracy or quality."
            )

            with st.expander("View Generated Prompts"):
                st.write("First Technique")
                st.code(
                    generate_prompt(
                        technique1,
                        f"Retail task: {task}\n\n{user_input}"
                    )
                )

                st.write("Second Technique")
                st.code(
                    generate_prompt(
                        technique2,
                        f"Retail task: {task}\n\n{user_input}"
                    )
                )

        except Exception as e:
            st.error(f"Comparison failed: {e}")


st.divider()

st.caption(
    "Retail Intelligence Copilot | Prompt Engineering Mini Project"
)
