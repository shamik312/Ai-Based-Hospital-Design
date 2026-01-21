import csv
from models.rule import Rule

def load_rules_from_csv(path):
    rules = []

    with open(path, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            rules.append(
                Rule(
                    rule_id=row.get("rule_id"),
                    source=row.get("source"),
                    category=row.get("category"),
                    subject=row.get("room_type")
                            or row.get("zone_or_room")
                            or row.get("element"),
                    condition_type=row.get("condition_type"),
                    condition_value=row.get("condition_value"),
                    unit=row.get("unit"),
                    reason=row.get("reason")
                )
            )
    return rules
