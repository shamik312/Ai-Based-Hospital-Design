AI-Based Hospital Design System 

Designing hospitals is complex. It’s not just about rooms, but patient flow, safety regulations, and intelligent spatial relationships.  
This project is an early-stage AI-assisted system that helps architects and planners make data-driven hospital layout decisions.

Instead of static templates, the system dynamically generates hospital space programs, checks regulatory compliance, and visualizes room adjacencies — all based on patient volume.



What Problem Does This Solve?

Traditional hospital planning:
- Relies heavily on manual calculations
- Uses static area standards
- Detects compliance issues very late
- Lacks early-stage visual validation

This system addresses those gaps by:
- Automatically scaling layouts based on patient demand
- Flagging compliance risks early (AERB, NABH, NBC)
- Visually explaining adjacency logic using bubble diagrams
- Generating structured, exportable reports



What This System Does?

1️. Intelligent Demand Planning
- Takes **patient volume** as input
- Dynamically calculates:
  - Number of rooms
  - Unit areas
  - Total space requirements
- Avoids fixed templates and scales logically

2️. Intelligent Space Program
- Generates a structured table with:
  - Room type
  - Count
  - Unit area
  - Total area
  - Zone (Clean / Public / Sterile)
  - Required adjacency constraints

3️. Regulatory Compliance Engine
- Evaluates layouts against:
  - AERB(radiology safety)
  - NABH (patient flow & clinical logic)
  - NBC (basic building constraints)
- Groups violations into a readable **Red Pen Report**
- Clearly lists affected rooms and rules violated

 4️. Adjacency Bubble Diagram (Visual Intelligence)
- Automatically builds a bubble diagram showing:
  - Allowed adjacencies (green)
  - Prohibited adjacencies (red dashed)
- Helps visually validate planning logic
- Makes complex rules understandable at a glance

 5. Exportable Outputs
- PDF Report (space program + compliance summary)
- PNG Bubble Diagram** (for presentations & reviews)



Tech Stack:

- Backend: Python, Flask  
- Logic Engine: Rule-based reasoning  
- Visualization: SVG (UI), Matplotlib (PNG export)  
- Reports: ReportLab (PDF generation)  
- Frontend: HTML, CSS, JavaScript
- Architecture: Modular, service-oriented design  
