def generate_response(user_input, analysis, age_group, category):
    category_names = {
        "attention": "Attention",
        "emotion": "Emotion",
        "learning": "Learning",
        "motivation": "Motivation",
        "general": "General Development"
    }

    category_label = category_names.get(category, "General Development")

    return f"""
Category:
{category_label}

Age Group:
{age_group}

Cognitive Insight:
{analysis['stage']}

Possible Cause:
{analysis['cause']}

Recommended Strategy:
{analysis['strategy']}

Scenario Summary:
The concern described was: "{user_input}"

AI Interpretation:
This behavior can often be understood through the child’s developmental stage, emotional state, and learning environment. A supportive response should stay calm, structured, and matched to the child’s current capacity.
"""