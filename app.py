

%%writefile app.py
import streamlit as st
from google import genai
from prompt_engine import generate_prompt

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

techniques = [
    "Zero-Shot", "One-Shot", "Few-Shot",
    "Role-Based", "Persona", "Contextual",
    "Instruction-Based", "Chain-of-Thought",
    "Comparative", "Constraint-Based",
    "Structured Output", "Negative",
    "Prompt Chaining", "Iterative",
    "Template-Based"
]

col1, col2 = st.columns(2)

with col1:
    technique = st.selectbox(
        "Select Prompt Engineering Technique",
        techniques
    )

with col2:
    task = st.selectbox(
        "Select Retail Task",
        [
            "Sales Analysis",
            "Customer Feedback Analysis",
            "Inventory Management",
            "Product Recommendation",
            "Business Insights"
        ]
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

# SAMPLE DEMO RESPONSES
def demo_response(task):
    responses = {
        "Sales Analysis": """
        **Sales Analysis – Sample Demonstration**

        - Total units sold: 215
        - Best-selling product: Mouse (75 units)
        - Second best-selling product: Headphones (60 units)
        - Lowest sales: Monitor (15 units)

        **Business Insight:** Focus on maintaining sufficient stock
        for high-demand products.
        """,

        "Inventory Management": """
        **Inventory Analysis – Sample Demonstration**

        - Keyboard: Only 3 units in stock.
        - Monitor: Only 2 units in stock.
        - Laptop: 5 units in stock.

        **Business Insight:** Keyboard and Monitor need urgent
        stock monitoring and possible replenishment.
        """,

        "Customer Feedback Analysis": """
        **Customer Feedback – Sample Demonstration**

        - Identify repeated customer complaints.
        - Group feedback into positive and negative categories.
        - Identify common product improvement areas.

        **Business Insight:** Use customer feedback to improve
        product quality and customer satisfaction.
        """,

        "Product Recommendation": """
        **Product Recommendation – Sample Demonstration**

        - Recommend popular products based on sales.
        - Mouse and Headphones show strong demand.
        - Consider customer preferences and product availability.

        **Business Insight:** Promote popular products while
        monitoring available stock.
        """,

        "Business Insights": """
        **Business Insights – Sample Demonstration**

        - Mouse has the highest sales.
        - Keyboard and Monitor have low stock.
        - Demand and inventory should be monitored together.

        **Business Insight:** Use sales trends and stock levels
        to support better business decisions.
        """
    }

    return responses.get(task, "Sample retail analysis.")

# GENERATE RESPONSE
if st.button("🚀 Generate AI Response", use_container_width=True):

    if not user_input.strip():
        st.warning("Please enter retail information.")

    elif mode == "Demo Mode":
        st.success("Demo response generated!")
        st.info(
            "This is a predefined sample response, "
            "not a live Gemini AI response."
        )
        st.subheader("📊 Demonstration Result")
        st.markdown(demo_response(task))

        prompt = generate_prompt(
            technique,
            f"Retail task: {task}\n\n{user_input}"
        )

        with st.expander("View Generated Prompt"):
            st.code(prompt)

        with st.expander("View Selected Technique"):
            st.write(technique)

    elif not api_key:
        st.warning("Please enter your Gemini API key.")

    else:
        try:
            client = genai.Client(api_key=api_key)

            prompt = generate_prompt(
                technique,
                f"Retail task: {task}\n\n{user_input}"
            )

            with st.spinner("AI is analyzing your request..."):
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

            st.success("Analysis completed!")
            st.subheader("📊 AI Generated Response")
            st.write(response.text)

            with st.expander("View Generated Prompt"):
                st.code(prompt)

        except Exception as e:
            st.error(f"Something went wrong: {e}")

# PROMPT COMPARISON
st.divider()
st.header("🔍 Prompt Comparison")

st.write(
    "Compare two prompt engineering techniques "
    "using the same retail data."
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
        st.warning("Please enter retail data.")

    elif technique1 == technique2:
        st.warning("Select two different techniques.")

    elif mode == "Demo Mode":
        st.info(
            "Demo comparison uses illustrative sample responses, "
            "not live AI-generated comparisons."
        )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader(technique1)
            st.markdown(demo_response(task))

        with col2:
            st.subheader(technique2)
            st.markdown(demo_response(task))

        st.caption(
            "For a real comparison of technique outputs, "
            "use Gemini AI Mode."
        )

    elif not api_key:
        st.warning("Please enter your Gemini API key.")

    else:
        try:
            client = genai.Client(api_key=api_key)

            prompt1 = generate_prompt(
                technique1,
                f"Retail task: {task}\n\n{user_input}"
            )

            prompt2 = generate_prompt(
                technique2,
                f"Retail task: {task}\n\n{user_input}"
            )

            with st.spinner("Comparing prompt techniques..."):
                response1 = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt1
                )

                response2 = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt2
                )

            col1, col2 = st.columns(2)

            with col1:
                st.subheader(technique1)
                st.write(response1.text)

            with col2:
                st.subheader(technique2)
                st.write(response2.text)

        except Exception as e:
            st.error(f"Comparison failed: {e}")

st.divider()
st.caption(
    "Retail Intelligence Copilot | Prompt Engineering Mini Project"
)
