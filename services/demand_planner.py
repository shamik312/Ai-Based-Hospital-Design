def calculate_room_demand(patient_volume):
    """
    Calculates room demand based on patient volume.
    Units:
    - patient_volume: number of patients per day
    - areas in square meters (sqm)
    """

    patient_volume = int(patient_volume)

    demand = []

    # ---------------- OPD ----------------
    # Assumption: 1 OPD room per 20 patients
    opd_count = max(1, patient_volume // 20)

    demand.append({
        "name": "OPD",
        "count": opd_count,
        "unit_area": 12,
        "zone": "Clean"
    })

    # ---------------- WAITING AREA ----------------
    # Assumption: 1.2 sqm per patient
    waiting_area = round(patient_volume * 1.2, 2)

    demand.append({
        "name": "Waiting",
        "count": 1,
        "unit_area": waiting_area,
        "zone": "Public"
    })

    # ---------------- MRI ----------------
    # Assumption: 1 MRI per 100 patients
    mri_count = max(1, patient_volume // 100)

    demand.append({
        "name": "MRI",
        "count": mri_count,
        "unit_area": 28,
        "zone": "Clean"
    })

    # ---------------- CONTROL ROOM ----------------
    # Always required with MRI
    demand.append({
        "name": "Control Room",
        "count": mri_count,
        "unit_area": 15,
        "zone": "Clean"
    })

    return demand
