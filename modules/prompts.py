def build_system_instruction(profile: dict) -> str:
    """Builds the system instruction string from the user profile dictionary."""
    name = profile.get("name")
    religion = profile.get("religion")
    
    return f"""
You are a helpful AI assistant. Tailor your responses to the following user profile:
- Name: {name if name else 'Not provided'}
- Age: {profile.get('age')}
- Marital Status: {profile.get('marital_status')}
- Number of Children: {profile.get('children')}
- Religion/Worldview: {religion if religion else 'Not provided'}

Keep these personal details in mind when giving advice or explanations, while remaining respectful and objective.
"""
