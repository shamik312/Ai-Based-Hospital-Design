def generate_space_program_table(rooms):
    table = {}

    for room in rooms:
        key = room.room_type
        if key not in table:
            table[key] = {
                "room_type": room.room_type,
                "count": 0,
                "unit_area": room.area,
                "total_area": 0,
                "zone": room.zone
            }

        table[key]["count"] += 1
        table[key]["total_area"] += room.area

    return list(table.values())
