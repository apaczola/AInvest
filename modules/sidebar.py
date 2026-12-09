import streamlit as st

def render_sidebar() -> dict:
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

    return {
        "selected_model": selected_model,
        "name": name,
        "age": age,
        "marital_status": marital_status,
        "children": children,
        "religion": religion,
        "taxResidency": tax_residency,
    }
