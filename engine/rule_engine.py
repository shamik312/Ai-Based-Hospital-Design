"""
Compliance Scorecard Engine
---------------------------
Evaluates hospital layouts against NBC, AERB, and NABH rules.
Outputs explainable Pass/Fail/Warn violations.
"""

from models.rule import Rule


def run_compliance_scorecard(rooms, rules):
    """
    Main compliance engine.
    Inputs:
        rooms : list[Room]
        rules : list[Rule]
    Output:
        violations : list[dict]
    """

    violations = []

    for rule in rules:

        # =====================================================
        # 1. PROHIBITED ADJACENCY (AERB / NABH)
        # =====================================================
        if rule.condition_type == "PROHIBITED_ADJACENT":
            for room in rooms:
                if room.room_type == rule.subject or room.zone == rule.subject:
                    for adj in room.adjacent_rooms:
                        if (
                            adj.room_type == rule.condition_value
                            or adj.zone == rule.condition_value
                        ):
                            violations.append({
                                "rule_id": rule.rule_id,
                                "authority": rule.source,
                                "severity": "FAIL",
                                "room": room.name,
                                "adjacent": adj.name,
                                "message": rule.reason
                            })

        # =====================================================
        # 2. REQUIRED ADJACENCY (AERB / NABH)
        # =====================================================
        elif rule.condition_type == "REQUIRED_ADJACENT":
            for room in rooms:
                if room.room_type == rule.subject:
                    found = False
                    for adj in room.adjacent_rooms:
                        if adj.room_type == rule.condition_value:
                            found = True
                            break
                    if not found:
                        violations.append({
                            "rule_id": rule.rule_id,
                            "authority": rule.source,
                            "severity": "FAIL",
                            "room": room.name,
                            "message": rule.reason
                        })

        # =====================================================
        # 3. MINIMUM AREA (NBC / NABH)
        # =====================================================
        elif rule.condition_type == "MIN_AREA":
            for room in rooms:
                if room.room_type == rule.subject:
                    if float(room.area) < float(rule.condition_value):
                        violations.append({
                            "rule_id": rule.rule_id,
                            "authority": rule.source,
                            "severity": "FAIL",
                            "room": room.name,
                            "message": f"{rule.reason} (Required ≥ {rule.condition_value} sqm)"
                        })

        # =====================================================
        # 4. ZONING VIOLATION (NABH)
        # =====================================================
        elif rule.condition_type == "PROHIBITED_ZONE":
            for room in rooms:
                if room.zone == rule.subject:
                    for adj in room.adjacent_rooms:
                        if adj.zone == rule.condition_value:
                            violations.append({
                                "rule_id": rule.rule_id,
                                "authority": rule.source,
                                "severity": "FAIL",
                                "room": room.name,
                                "adjacent": adj.name,
                                "message": rule.reason
                            })

    return violations
