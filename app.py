from flask import Flask, render_template, request, send_file
import matplotlib.pyplot as plt
import os
import uuid

# ================= IMPORTS =================

from services.demand_planner import calculate_room_demand
from services.space_program_report import generate_space_program_table
from services.adjacency_graph import build_adjacency_graph

from engine.rule_engine import run_compliance_scorecard
from engine.violation_grouper import group_violations

from models.room import Room
from utils.csv_loader import load_rules_from_csv
from utils.pdf_report import generate_pdf_report

# ===========================================

app = Flask(__name__)

# ===========================================
# MAIN UI ROUTE
# ===========================================

@app.route("/", methods=["GET", "POST"])
def index():

    space_table = []
    compliance_report = {"FAIL": [], "PASS": []}
    adjacency_nodes = []
    adjacency_edges = []
    patient_volume = None

    if request.method == "POST":
        patient_volume = int(request.form["patient_volume"])

        # ---------- STEP 1: DEMAND PLANNING ----------
        demand = calculate_room_demand(patient_volume)
        rooms = []

        for d in demand:
            for i in range(d["count"]):
                rooms.append(
                    Room(
                        name=f"{d['name']} Room {i + 1}",
                        area=float(d["unit_area"]),
                        zone=d["zone"],
                        room_type=d["name"]
                    )
                )

        # ---------- STEP 2: BASIC ADJACENCIES ----------
        lift = Room(
            name="Lift Core",
            area=10.0,
            zone="Public",
            room_type="Lift"
        )
        rooms.append(lift)

        for r in rooms:
            if r.room_type == "MRI":
                r.add_adjacent(lift)

        waiting_room = next((r for r in rooms if r.room_type == "Waiting"), None)
        if waiting_room:
            for r in rooms:
                if r.room_type == "OPD":
                    r.add_adjacent(waiting_room)

        # ---------- STEP 3: SPACE PROGRAM ----------
        space_table = generate_space_program_table(rooms)

        REQUIRED_ADJACENCY_MAP = {
            "OPD": "Must be adjacent to Waiting",
            "Waiting": "Must be adjacent to OPD",
            "MRI": "Must NOT be adjacent to Lift",
            "Control Room": "Must be adjacent to MRI",
            "Lift": "No clinical adjacency"
        }

        for row in space_table:
            row["required_adjacency"] = REQUIRED_ADJACENCY_MAP.get(
                row["room_type"], "—"
            )

        # ---------- STEP 4: LOAD RULES ----------
        rules = []
        rules.extend(load_rules_from_csv("data/aerb_rules.csv"))
        rules.extend(load_rules_from_csv("data/nabh_rules.csv"))
        rules.extend(load_rules_from_csv("data/nbc_rules.csv"))

        # ---------- STEP 5: COMPLIANCE ----------
        violations = run_compliance_scorecard(rooms, rules)
        grouped_violations = group_violations(violations)

        compliance_report = {
            "FAIL": grouped_violations,
            "PASS": []
        }

        # ---------- STEP 6: ADJACENCY GRAPH (UI) ----------
        adjacency_nodes, adjacency_edges = build_adjacency_graph(
            rooms, violations
        )

    return render_template(
        "index.html",
        patient_volume=patient_volume,
        space_table=space_table,
        compliance_report=compliance_report,
        adjacency_nodes=adjacency_nodes,
        adjacency_edges=adjacency_edges
    )

# ===========================================
# PDF EXPORT (NO DIAGRAM)
# ===========================================

@app.route("/export-pdf", methods=["POST"])
def export_pdf():

    patient_volume = int(request.form["patient_volume"])

    demand = calculate_room_demand(patient_volume)
    rooms = []

    for d in demand:
        for i in range(d["count"]):
            rooms.append(
                Room(
                    name=f"{d['name']} Room {i + 1}",
                    area=float(d["unit_area"]),
                    zone=d["zone"],
                    room_type=d["name"]
                )
            )

    lift = Room(
        name="Lift Core",
        area=10.0,
        zone="Public",
        room_type="Lift"
    )
    rooms.append(lift)

    for r in rooms:
        if r.room_type == "MRI":
            r.add_adjacent(lift)

    waiting_room = next((r for r in rooms if r.room_type == "Waiting"), None)
    if waiting_room:
        for r in rooms:
            if r.room_type == "OPD":
                r.add_adjacent(waiting_room)

    space_table = generate_space_program_table(rooms)

    REQUIRED_ADJACENCY_MAP = {
        "OPD": "Must be adjacent to Waiting",
        "Waiting": "Must be adjacent to OPD",
        "MRI": "Must NOT be adjacent to Lift",
        "Control Room": "Must be adjacent to MRI",
        "Lift": "No clinical adjacency"
    }

    for row in space_table:
        row["required_adjacency"] = REQUIRED_ADJACENCY_MAP.get(
            row["room_type"], "—"
        )

    rules = []
    rules.extend(load_rules_from_csv("data/aerb_rules.csv"))
    rules.extend(load_rules_from_csv("data/nabh_rules.csv"))
    rules.extend(load_rules_from_csv("data/nbc_rules.csv"))

    violations = run_compliance_scorecard(rooms, rules)
    grouped_violations = group_violations(violations)

    compliance_report = {
        "FAIL": grouped_violations,
        "PASS": []
    }

    file_path = "hospital_design_report.pdf"

    generate_pdf_report(
        file_path=file_path,
        patient_volume=patient_volume,
        space_table=space_table,
        compliance_report=compliance_report
    )

    return send_file(file_path, as_attachment=True)

# ===========================================
# ADJACENCY DIAGRAM EXPORT (PNG)
# ===========================================

@app.route("/export-diagram", methods=["POST"])
def export_diagram():

    patient_volume = int(request.form["patient_volume"])

    demand = calculate_room_demand(patient_volume)
    rooms = []

    for d in demand:
        for i in range(d["count"]):
            rooms.append(
                Room(
                    name=f"{d['name']} Room {i + 1}",
                    area=float(d["unit_area"]),
                    zone=d["zone"],
                    room_type=d["name"]
                )
            )

    lift = Room(
        name="Lift Core",
        area=10.0,
        zone="Public",
        room_type="Lift"
    )
    rooms.append(lift)

    for r in rooms:
        if r.room_type == "MRI":
            r.add_adjacent(lift)

    waiting_room = next((r for r in rooms if r.room_type == "Waiting"), None)
    if waiting_room:
        for r in rooms:
            if r.room_type == "OPD":
                r.add_adjacent(waiting_room)

    rules = []
    rules.extend(load_rules_from_csv("data/aerb_rules.csv"))
    rules.extend(load_rules_from_csv("data/nabh_rules.csv"))
    rules.extend(load_rules_from_csv("data/nbc_rules.csv"))

    violations = run_compliance_scorecard(rooms, rules)
    nodes, edges = build_adjacency_graph(rooms, violations)

    fig, ax = plt.subplots(figsize=(14, 7))
    ax.axis("off")

    positions = {n: (i % 5, -(i // 5)) for i, n in enumerate(nodes)}

    for e in edges:
        x1, y1 = positions[e["from"]]
        x2, y2 = positions[e["to"]]
        ax.plot(
            [x1, x2], [y1, y2],
            color=e["color"],
            linestyle="--" if e["color"] == "red" else "-",
            linewidth=2
        )

    for n, (x, y) in positions.items():
        ax.scatter(x, y, s=900)
        ax.text(x, y, n, ha="center", va="center", fontsize=8)

    os.makedirs("exports", exist_ok=True)
    filename = f"exports/adjacency_{uuid.uuid4().hex}.png"
    plt.savefig(filename, dpi=200, bbox_inches="tight")
    plt.close()

    return send_file(filename, as_attachment=True)

# ===========================================
# MAIN
# ===========================================

if __name__ == "__main__":
    app.run(debug=True)
