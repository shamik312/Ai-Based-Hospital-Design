"""
AI-BASED HOSPITAL DESIGN – PHASE 1
Integrated Runner

Implements:
1. Intelligent Space Program
2. Compliance Scorecard (Red Pen Report)
3. Adjacency Bubble Diagram (Logic)
"""

# ================= IMPORTS =================
from services.demand_planner import generate_space_program
from services.space_program_report import generate_space_program_table
from services.adjacency_graph import build_adjacency_graph

from engine.rule_engine import run_compliance_scorecard
from engine.compliance_report import generate_compliance_report

from models.room import Room
from utils.csv_loader import load_rules_from_csv


# ================= INPUTS =================
PATIENT_VOLUME = 120
SITE_AREA = 500  # reserved for future use

print("\n======================================")
print(" AI-BASED HOSPITAL DESIGN – PHASE 1")
print("======================================\n")


# ==========================================================
# PART 1: INTELLIGENT SPACE PROGRAM
# ==========================================================
print(">>> Generating Intelligent Space Program...\n")

rooms = generate_space_program(PATIENT_VOLUME)

space_table = generate_space_program_table(rooms)

print("SPACE PROGRAM TABLE")
print("-" * 65)
print(f"{'Room Type':15} {'Count':5} {'Unit Area':10} {'Total Area':10} {'Zone':10}")
print("-" * 65)

for row in space_table:
    print(
        f"{row['room_type']:15} "
        f"{row['count']:<5} "
        f"{row['unit_area']:<10} "
        f"{row['total_area']:<10} "
        f"{row['zone']:<10}"
    )

print("\n")


# ==========================================================
# DEFINE ROOM ADJACENCIES
# ==========================================================
print(">>> Defining room adjacencies...\n")

# Add Lift Core (to intentionally trigger AERB violation)
lift = Room("Lift Core", "Lift", 10, "Public")
rooms.append(lift)

# AERB violation: MRI must not be adjacent to Lift
for room in rooms:
    if room.room_type == "MRI":
        room.add_adjacent(lift)

# NABH compliance fix: OPD must be adjacent to Waiting Area
waiting_room = None
for room in rooms:
    if room.room_type == "Waiting":
        waiting_room = room
        break

for room in rooms:
    if room.room_type == "OPD" and waiting_room:
        room.add_adjacent(waiting_room)


# ==========================================================
# PART 2: COMPLIANCE SCORECARD
# ==========================================================
print(">>> Running Compliance Scorecard...\n")

rules = []
rules += load_rules_from_csv("data/aerb_rules.csv")
rules += load_rules_from_csv("data/nabh_rules.csv")
rules += load_rules_from_csv("data/nbc_rules.csv")

violations = run_compliance_scorecard(rooms, rules)

compliance_report = generate_compliance_report(violations)

print("COMPLIANCE SCORECARD (RED PEN REPORT)")
print("-" * 65)

if compliance_report["FAIL"]:
    for item in compliance_report["FAIL"]:
        print("❌", item)
else:
    for item in compliance_report["PASS"]:
        print("✅", item)

print("\n")


# ==========================================================
# PART 3: ADJACENCY BUBBLE DIAGRAM (LOGIC)
# ==========================================================
print(">>> Building Adjacency Bubble Diagram (Logic)...\n")

nodes, edges = build_adjacency_graph(rooms, violations)

print("NODES (ROOMS)")
print(nodes)

print("\nEDGES (ADJACENCIES)")
for edge in edges:
    status = "🔴 PROHIBITED" if edge["color"] == "red" else "🟢 ALLOWED"
    print(f"{edge['from']}  <-->  {edge['to']}   {status}")

print("\n======================================")
print(" PHASE 1 EXECUTION COMPLETE")
print("======================================\n")
from geometry.dxf_generator import export_floor_plan

export_floor_plan(rooms)
print("DXF floor plan generated: floor_plan.dxf")
