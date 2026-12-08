import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ServerError

# Load environment variables
load_dotenv()
client = genai.Client()

st.title("🤖 AInvest AI Assistant")

# --- SIDEBAR: Model & User Profile ---
with st.sidebar:
    st.header("⚙️ Settings")
    selected_model = st.selectbox(
        "Select Model:",
        ["gemini-3.8-flash", "gemini-2.5-flash", "gemini-2.5-flash-lite"]
    )
    
    st.divider()
    st.header("👤 User Profile")
    st.caption("Provide basic info for personalized AI responses.")
    
    name = st.text_input("Name", placeholder="e.g. John Doe")
    age = st.number_input("Age", min_value=18, max_value=120, value=30, step=1)
    marital_status = st.selectbox(
        "Marital Status",
        ["Prefer not to say", "Single", "Married", "In a relationship", "Divorced", "Widowed"]
    )
    children = st.number_input("Number of Children", min_value=0, max_value=20, value=0, step=1)
    religion = st.text_input("Religion / Worldview (optional)", placeholder="e.g. Christian, Secular, etc.")

# --- BUILD SYSTEM INSTRUCTION ---
user_context = f"""
You are a helpful AI assistant. Tailor your responses to the following user profile:
- Name: {name if name else 'Not provided'}
- Age: {age}
- Marital Status: {marital_status}
- Number of Children: {children}
- Religion/Worldview: {religion if religion else 'Not provided'}

Keep these personal details in mind when giving advice or explanations, while remaining respectful and objective.
"""

# --- MAIN INTERFACE ---
st.write("Ask your question below:")
prompt = st.text_area("Your Prompt:", placeholder="e.g. Suggest a long-term financial or life plan suitable for my situation...")

if st.button("Submit", type="primary"):
    if not prompt.strip():
        st.warning("Please enter a prompt first!")
    else:
        with st.spinner("Gemini is thinking..."):
            try:
                response = client.models.generate_content(
                    model=selected_model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=user_context,
                    )
                )
                st.subheader("Response:")
                st.write(response.text)
            except ServerError:
                st.error("⚠️ Google servers are currently overloaded for this model. Please try again in a few seconds or switch models in the sidebar.")
