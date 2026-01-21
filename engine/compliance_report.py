def generate_compliance_report(violations):
    report = {
        "PASS": [],
        "FAIL": []
    }

    if not violations:
        report["PASS"].append("All rules satisfied")
    else:
        for v in violations:
            report["FAIL"].append(
                f"[{v['authority']}] {v['rule_id']} - {v['message']} ({v.get('room','')})"
            )

    return report
