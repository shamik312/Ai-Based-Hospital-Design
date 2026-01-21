"""
Phase 2A: Generative Floor Plan (DXF)
------------------------------------
Converts abstract room data into simple 2D geometry
exportable to AutoCAD-compatible DXF format.
"""

import ezdxf
import math


def export_floor_plan(rooms, filename="floor_plan.dxf"):
    """
    Generates a simple 2D floor plan using rectangles for rooms.
    Each room's area is respected.
    """

    doc = ezdxf.new(setup=True)
    msp = doc.modelspace()

    x_offset = 0
    y_offset = 0
    spacing = 2  # meters between rooms

    for room in rooms:
        area = room.area

        # Convert area to rectangle
        width = round(math.sqrt(area), 2)
        height = round(area / width, 2)

        # Draw room rectangle
        msp.add_lwpolyline([
            (x_offset, y_offset),
            (x_offset + width, y_offset),
            (x_offset + width, y_offset + height),
            (x_offset, y_offset + height),
            (x_offset, y_offset)
        ])

        # Add room name text (CORRECT METHOD)
        text = msp.add_text(
            room.name,
            dxfattribs={"height": 0.5}
        )
        text.dxf.insert = (x_offset + 0.3, y_offset + height / 2)

        # Move cursor
        x_offset += width + spacing

    doc.saveas(filename)
