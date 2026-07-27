from database.collections import shelters_col, hospitals_col, reports_col


def get_all_map_points():
    shelters = list(shelters_col.find({}))
    hospitals = list(hospitals_col.find({}))
    reports = list(reports_col.find({}))
    for s in shelters: s["_id"] = str(s["_id"])
    for h in hospitals: h["_id"] = str(h["_id"])
    for r in reports: r["_id"] = str(r["_id"])
    return {"shelters": shelters, "hospitals": hospitals, "reports": reports}