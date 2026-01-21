"""
Auto-Correct Recommendation Engine
----------------------------------
Suggests logical design fixes for detected compliance violations.
"""

def suggest_corrections(violations):
    suggestions = []

    for v in violations:

        # Extract message safely
        if isinstance(v, dict):
            message = v.get("message", "")
        else:
            message = str(v)

        message_lower = message.lower()

        # AERB – MRI vibration / radiation safety
        if "mri" in message_lower and "lift" in message_lower:
            suggestions.append({
                "issue": message,
                "suggestion": (
                    "Relocate MRI room away from Lift Core or "
                    "introduce a buffer zone (e.g., Store / Corridor) "
                    "to mitigate vibration and radiation risk."
                )
            })

        # NABH – Patient flow
        elif "patient flow" in message_lower or "smooth" in message_lower:
            suggestions.append({
                "issue": message,
                "suggestion": (
                    "Ensure OPD rooms have direct adjacency to the Waiting Area "
                    "to improve patient circulation efficiency."
                )
            })

        # NBC – Corridor width
        elif "corridor" in message_lower:
            suggestions.append({
                "issue": message,
                "suggestion": (
                    "Increase corridor width to meet NBC fire exit "
                    "and evacuation requirements."
                )
            })

        # Fallback
        else:
            suggestions.append({
                "issue": message,
                "suggestion": (
                    "Review layout and adjust room placement to "
                    "satisfy applicable regulations."
                )
            })

    return suggestions
