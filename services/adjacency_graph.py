def build_adjacency_graph(rooms, violations):
    nodes = []
    edges = []

    # ----------------------------------
    # Collect violation pairs (symmetric)
    # ----------------------------------
    violation_pairs = set()
    for v in violations:
        if "room" in v and "adjacent" in v:
            a = v["room"]
            b = v["adjacent"]
            violation_pairs.add((a, b))
            violation_pairs.add((b, a))  # make symmetric

    # ----------------------------------
    # Collect nodes
    # ----------------------------------
    for room in rooms:
        if room.name not in nodes:
            nodes.append(room.name)

    # ----------------------------------
    # Build edges (NO duplicates)
    # ----------------------------------
    drawn_pairs = set()

    for room in rooms:
        for adj in room.adjacent_rooms:
            pair = tuple(sorted([room.name, adj.name]))

            # prevent duplicate A-B and B-A
            if pair in drawn_pairs:
                continue
            drawn_pairs.add(pair)

            color = "red" if (
                (room.name, adj.name) in violation_pairs
            ) else "green"

            edges.append({
                "from": room.name,
                "to": adj.name,
                "color": color
            })

    return nodes, edges
