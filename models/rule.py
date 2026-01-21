class Rule:
    """
    Represents a single regulatory rule from NBC, AERB, or NABH.
    Rules are data-driven and evaluated by the rule engine.
    """

    def __init__(
        self,
        rule_id,
        source,
        category,
        subject,
        condition_type,
        condition_value,
        unit,
        reason
    ):
        self.rule_id = rule_id                  # e.g., "AERB-01"
        self.source = source                    # NBC / AERB / NABH
        self.category = category                # FireSafety / Radiology / Zoning
        self.subject = subject                  # Room type / Zone / Element
        self.condition_type = condition_type    # MIN_WIDTH, PROHIBITED_ADJACENT
        self.condition_value = condition_value  # numeric / string / boolean
        self.unit = unit                        # m, sqm, boolean, None
        self.reason = reason                    # human-readable explanation

    def to_dict(self):
        """
        Converts rule object to dictionary (for reporting/debugging).
        """
        return {
            "rule_id": self.rule_id,
            "source": self.source,
            "category": self.category,
            "subject": self.subject,
            "condition_type": self.condition_type,
            "condition_value": self.condition_value,
            "unit": self.unit,
            "reason": self.reason
        }

    def __repr__(self):
        return f"Rule({self.rule_id}, {self.source}, {self.condition_type})"
