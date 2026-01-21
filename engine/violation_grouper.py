def group_violations(violations):
    """
    Groups violations by (authority + rule_code + message)
    """

    grouped = {}

    for v in violations:
        key = (
            v.get("authority"),
            v.get("rule"),
            v.get("message")
        )

        if key not in grouped:
            grouped[key] = {
                "authority": v.get("authority"),
                "rule": v.get("rule"),
                "message": v.get("message"),
                "rooms": []
            }

        room = v.get("room")
        if room:
            grouped[key]["rooms"].append(room)

    # Convert to list
    result = []
    for g in grouped.values():
        result.append({
            "authority": g["authority"],
            "rule": g["rule"],
            "message": g["message"],
            "count": len(g["rooms"]),
            "rooms": g["rooms"]
        })

    return result
