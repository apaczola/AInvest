import streamlit as st
from google.genai.errors import ServerError
from modules.sidebar import render_sidebar
from modules.prompts import PHASE_2_COMPLETE_MARKER, build_system_instruction
from modules.ai_service import generate_ai_response
from modules.exports import markdown_to_pdf

st.set_page_config(page_title="AInvest Investment Assistant", page_icon="🤖")
st.title("AInvest")

DISCOVERY_KEYWORDS = [
    ("debt", "credit", "loan", "emergency fund", "savings buffer"),
    ("income", "salary", "monthly", "cash flow", "expenses", "rent"),
    ("invest", "lump sum", "capital", "contribution", "regularly"),
    ("goal", "retirement", "house", "home", "wealth", "financial security", "financial freedom", "passive income"),
    ("faith", "religion", "ethical", "esg", "exclude", "values", "halal", "tobacco", "gambling"),
    ("year", "years", "time horizon", "long term", "short term", "need the money"),
    ("stock", "stocks", "bond", "bonds", "etf", "fund", "crypto", "knowledge", "beginner", "experienced"),
    ("investment", "real estate", "insurance", "pension", "brokerage", "retirement account", "life insurance"),
    ("country", "based in", "broker", "bank account", "platform", "15%", "20%", "risk"),
]

def update_discovery_progress(answer: str) -> None:
    """Marks checklist areas as completed when an answer mentions a matching topic."""
    if "discovery_completed" not in st.session_state:
        st.session_state.discovery_completed = [False] * len(DISCOVERY_KEYWORDS)

    normalized_answer = answer.lower()
    for index, keywords in enumerate(DISCOVERY_KEYWORDS):
        if any(keyword in normalized_answer for keyword in keywords):
            st.session_state.discovery_completed[index] = True

if "discovery_completed" not in st.session_state:
    st.session_state.discovery_completed = [False] * len(DISCOVERY_KEYWORDS)

# --- SIDEBAR: Model & User Profile ---
user_data = render_sidebar(st.session_state.discovery_completed)

with st.sidebar:
    st.divider()
    if st.button("🔄 Start New Discovery Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.discovery_completed = [False] * len(DISCOVERY_KEYWORDS)
        st.session_state.phase2_summary = None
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
                "To start: **What would you like to achieve with your investments?** (like financial security or wealth growth or retirement)"
            )
        }
    ]

if "phase2_summary" not in st.session_state:
    st.session_state.phase2_summary = None

# --- DISPLAY CHAT HISTORY ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- CHAT INPUT ---
if prompt := st.chat_input("Type your answer here..."):
    # 1. Add and display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    update_discovery_progress(prompt)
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
                phase2_complete = PHASE_2_COMPLETE_MARKER in answer
                answer = answer.replace(PHASE_2_COMPLETE_MARKER, "").strip()
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
                if phase2_complete:
                    st.session_state.phase2_summary = answer
            except ServerError:
                st.error("⚠️ Google servers are currently overloaded for this model. Please try again or switch models in the sidebar.")

if st.session_state.phase2_summary:
    export_markdown = (
        "# AInvest - Personalized Summary & Educational Allocation Plan\n\n"
        f"{st.session_state.phase2_summary}"
    )
    markdown_column, pdf_column = st.columns(2)
    with markdown_column:
        st.download_button(
            "Download Markdown",
            data=export_markdown,
            file_name="ainvest-summary-and-plan.md",
            mime="text/markdown",
            use_container_width=True,
        )
    with pdf_column:
        st.download_button(
            "Download PDF",
            data=markdown_to_pdf(export_markdown),
            file_name="ainvest-summary-and-plan.pdf",
            mime="application/pdf",
            use_container_width=True,
        )