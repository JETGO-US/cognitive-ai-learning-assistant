def analyze_behavior(input_text, age_group, category):
    input_text = input_text.lower()

    if category == "attention":
        return {
            "stage": f"Attention Development ({age_group})",
            "cause": "Sustained attention is still developing, and the task may be too long or not engaging enough.",
            "strategy": "Break tasks into shorter chunks, use visual cues, and alternate active and quiet learning moments."
        }

    elif category == "emotion":
        return {
            "stage": f"Emotional Regulation Development ({age_group})",
            "cause": "Impulse control and emotional regulation are still maturing, especially under stress or fatigue.",
            "strategy": "Use calm co-regulation, name emotions clearly, and create predictable routines."
        }

    elif category == "learning":
        return {
            "stage": f"Learning & Cognitive Processing ({age_group})",
            "cause": "The child may need more repetition, sensory support, or a different presentation style.",
            "strategy": "Use hands-on learning, simplify instructions, and connect lessons to the child’s interests."
        }

    elif category == "motivation":
        return {
            "stage": f"Motivation & Reward Processing ({age_group})",
            "cause": "Motivation may be reduced when the child does not see meaning, success, or enjoyment in the task.",
            "strategy": "Use positive reinforcement, build quick wins, and link the activity to something meaningful to the child."
        }

    else:
        return {
            "stage": f"General Development ({age_group})",
            "cause": "The behavior may reflect a mix of developmental, emotional, and environmental factors.",
            "strategy": "Observe patterns over time and make small, consistent adjustments to the environment and expectations."
        }