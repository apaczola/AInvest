import streamlit as st

DISCOVERY_AREAS = [
    "Financial Foundation",
    "Income & Cash Flow",
    "Investable Capital",
    "Investment Goals",
    "Values & Preferences",
    "Time Horizon",
    "Financial Knowledge",
    "Existing Investments",
    "Accounts & Risk Comfort",
]


def render_discovery_progress(completed: list[bool] | None = None) -> None:
    """Renders the discovery checklist and overall completion progress."""
    completed = completed or [False] * len(DISCOVERY_AREAS)
    completed_count = sum(bool(value) for value in completed)
    total = len(DISCOVERY_AREAS)

    st.divider()
    st.header("🧭 Discovery Progress")
    st.caption(f"{completed_count} of {total} areas completed")
    st.progress(completed_count / total)

    for index, area in enumerate(DISCOVERY_AREAS):
        is_complete = bool(completed[index]) if index < len(completed) else False
        icon = "✅" if is_complete else "⬜"
        status = "Completed" if is_complete else "Pending"
        st.markdown(f"{icon} **{index + 1}. {area}**")
        st.caption(status)


def render_sidebar(discovery_completed: list[bool] | None = None) -> dict:
    """Renders the sidebar UI and returns the model selection and user profile."""
    with st.sidebar:
        st.header("⚙️ Settings")
        selected_model = st.selectbox(
            "Select Model:",
            ["gemini-3.5-flash-lite", "gemini-3.8-flash"]
        )
        
        st.divider()
        st.header("👤 User Profile")
        st.caption("Provide basic info for personalized AI responses.")
        
        name = st.text_input("Name", placeholder="e.g. John Doe")
        age = st.number_input("Age", min_value=18, max_value=120, value=30, step=1)
        tax_residency = st.text_input("Country", placeholder="e.g. New Zealand")
        marital_status = st.selectbox(
            "Marital Status",
            ["Prefer not to say", "Single", "Married", "In a relationship", "Divorced", "Widowed"]
        )
        children = st.number_input("Number of Children", min_value=0, max_value=20, value=0, step=1)
        religion = st.text_input("Religion / Worldview (optional)", placeholder="e.g. Christian, Secular, etc.")
        render_discovery_progress(discovery_completed)

    return {
        "selected_model": selected_model,
        "name": name,
        "age": age,
        "marital_status": marital_status,
        "children": children,
        "religion": religion,
        "taxResidency": tax_residency,
    }
