import streamlit as st
from google.genai.errors import ServerError
from modules.sidebar import render_sidebar
from modules.prompts import build_system_instruction
from modules.ai_service import generate_ai_response

st.title("🤖 AInvest AI Assistant")

# --- SIDEBAR: Model & User Profile ---
user_data = render_sidebar()

# --- BUILD SYSTEM INSTRUCTION ---
user_context = build_system_instruction(user_data)

# --- MAIN INTERFACE ---
st.write("Ask your question below:")
prompt = st.text_area(
    "Your Prompt:",
    placeholder="e.g. Suggest a long-term financial or life plan suitable for my situation..."
)

if st.button("Submit", type="primary"):
    if not prompt.strip():
        st.warning("Please enter a prompt first!")
    else:
        with st.spinner("In progress..."):
            try:
                answer = generate_ai_response(
                    prompt=prompt,
                    model=user_data["selected_model"],
                    system_instruction=user_context
                )
                st.subheader("Response:")
                st.write(answer)
            except ServerError:
                st.error("⚠️ Google servers are currently overloaded for this model. Please try again in a few seconds or switch models in the sidebar.")
