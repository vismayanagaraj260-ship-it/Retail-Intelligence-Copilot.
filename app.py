
import streamlit as st
from google import genai
from prompt_engine import generate_prompt

# Page configuration
st.set_page_config(
    page_title="Retail Intelligence Copilot",
    page_icon="🛍️",
    layout="wide"
)

# Application heading
st.title("🛍️ Retail Intelligence Copilot")
st.subheader("AI-Powered Prompt Engineering Assistant")

st.write(
    "Explore different prompt engineering techniques "
    "using real-world retail business scenarios."
)

st.divider()

# API key
api_key = st.text_input(
    "Enter your Gemini API Key",
    type="password"
).strip()

# Prompt engineering techniques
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

# User input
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

# Sample input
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

# Generate response
if st.button("🚀 Generate AI Response", use_container_width=True):

    if not api_key:
        st.warning("Please enter your Gemini API key.")

    elif not user_input.strip():
        st.warning("Please enter retail information.")

    else:
        try:
            client = genai.Client(api_key=api_key)

            prompt = generate_prompt(
                technique,
                f"Retail task: {task}\n\n{user_input}"
            )

            with st.spinner("AI is analyzing your request..."):

                response = client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=prompt
                )

            st.success("Analysis completed!")

            st.subheader("📊 AI Generated Response")
            st.write(response.text)

            with st.expander("View Generated Prompt"):
                st.code(prompt)

            with st.expander("View Selected Technique"):
                st.write(technique)

        except Exception as e:
            st.error(f"Something went wrong: {e}")
  # Prompt Comparison Feature

st.divider()

st.header("🔍 Prompt Comparison")

st.write(
    "Compare how different prompt engineering techniques "
    "generate responses for the same retail data."
)

col1, col2 = st.columns(2)

with col1:
    technique1 = st.selectbox(
        "Select First Technique",
        techniques,
        key="technique1"
    )

with col2:
    technique2 = st.selectbox(
        "Select Second Technique",
        techniques,
        index=2,
        key="technique2"
    )

if st.button("Compare Prompts", use_container_width=True):

    if not api_key:
        st.warning("Please enter your Gemini API key.")

    elif not user_input.strip():
        st.warning("Please enter retail data.")

    elif technique1 == technique2:
        st.warning("Please select two different techniques.")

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
                    model="gemini-2.5-flash-lite",
                    contents=prompt1
                )

                response2 = client.models.generate_content(
                    model="gemini-2.5-flash-lite",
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
