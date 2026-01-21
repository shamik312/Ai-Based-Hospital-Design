class Room:
    """
    Represents a single physical hospital room.
    Used across space planning, compliance, and adjacency logic.
    """

    def __init__(self, name, area, zone, room_type=None):
        self.name = name                    # e.g. "MRI Room 1"
        self.room_type = room_type or name.split(" ")[0]  
        self.area = float(area)                    # Area in sqm
        self.zone = zone                    # Clean / Public / Sterile

        # Adjacency relationships
        self.adjacent_rooms = []

        # Rule constraints (for compliance reporting)
        self.required_adjacency = []
        self.prohibited_adjacency = []

    # ---------------- ADJACENCY ----------------

    def add_adjacent(self, room):
        if room not in self.adjacent_rooms:
            self.adjacent_rooms.append(room)

        if self not in room.adjacent_rooms:
            room.adjacent_rooms.append(self)

    def add_required_adjacency(self, room_type):
        if room_type not in self.required_adjacency:
            self.required_adjacency.append(room_type)

    def add_prohibited_adjacency(self, room_type):
        if room_type not in self.prohibited_adjacency:
            self.prohibited_adjacency.append(room_type)

    # ---------------- OUTPUT ----------------

    def to_dict(self):
        return {
            "name": self.name,
            "type": self.room_type,
            "area_sqm": self.area,
            "zone": self.zone,
            "adjacent_rooms": [r.name for r in self.adjacent_rooms],
            "required_adjacency": self.required_adjacency,
            "prohibited_adjacency": self.prohibited_adjacency
        }

    def __repr__(self):
        return (
            f"Room(name={self.name}, "
            f"type={self.room_type}, "
            f"area={self.area}, "
            f"zone={self.zone})"
        )
