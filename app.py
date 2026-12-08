import streamlit as st
from google.genai.errors import ServerError
from modules.sidebar import render_sidebar
from modules.prompts import build_system_instruction
from modules.ai_service import generate_ai_response

st.set_page_config(page_title="AInvest Investment Assistant", page_icon="🤖")
st.title("AInvest")

# --- SIDEBAR: Model & User Profile ---
user_data = render_sidebar()

with st.sidebar:
    st.divider()
    if st.button("🔄 Start New Discovery Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# --- BUILD SYSTEM INSTRUCTION ---
user_context = build_system_instruction(user_data)

# --- INITIALIZE CHAT HISTORY ---
if "messages" not in st.session_state or len(st.session_state.messages) == 0:
    greeting_name = f" {user_data['name']}" if user_data.get("name") else ""
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                f"Hello{greeting_name}! 👋 I'm AInvest. Before I suggest any investment options, "
                "I'd like to ask you a few quick questions to understand your financial foundation.\n\n"
                "To start: **Do you currently have any debt** (like credit cards or personal loans), "
                "and **do you have emergency savings** set aside for unexpected expenses?"
            )
        }
    ]

# --- DISPLAY CHAT HISTORY ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- CHAT INPUT ---
if prompt := st.chat_input("Type your answer here..."):
    # 1. Add and display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Generate and display AI response
    with st.chat_message("assistant"):
        with st.spinner("In progress..."):
            try:
                answer = generate_ai_response(
                    chat_history=st.session_state.messages,
                    model=user_data["selected_model"],
                    system_instruction=user_context
                )
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except ServerError:
                st.error("⚠️ Google servers are currently overloaded for this model. Please try again or switch models in the sidebar.")