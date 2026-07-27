from werkzeug.security import generate_password_hash
from database.collections import users_col, shelters_col, hospitals_col, reports_col


def seed_data():
    if users_col.count_documents({"email": "admin@resqai.com"}) == 0:
        users_col.insert_one({
            "name": "System Admin", "email": "admin@resqai.com",
            "password": generate_password_hash("Admin@123"),
            "phone": "9999999999", "role": "admin"
        })

    if shelters_col.count_documents({}) == 0:
        shelters_col.insert_one({"name": "Mumbai Central Relief Shelter", "address": "Mumbai Central, Mumbai",
                                  "lat": 18.9690, "lng": 72.8205, "capacity": 500, "contact": "022-12345678", "type": "shelter"})
        shelters_col.insert_one({"name": "Andheri Community Shelter", "address": "Andheri East, Mumbai",
                                  "lat": 19.1136, "lng": 72.8697, "capacity": 350, "contact": "022-87654321", "type": "shelter"})
        shelters_col.insert_one({"name": "Bandra Fire Station", "address": "Bandra West, Mumbai",
                                  "lat": 19.0596, "lng": 72.8295, "capacity": 0, "contact": "101", "type": "fire_station"})
        shelters_col.insert_one({"name": "Dadar Police Station", "address": "Dadar, Mumbai",
                                  "lat": 19.0178, "lng": 72.8478, "capacity": 0, "contact": "100", "type": "police_station"})

    if hospitals_col.count_documents({}) == 0:
        hospitals_col.insert_one({"name": "KEM Hospital", "address": "Parel, Mumbai", "lat": 19.0018, "lng": 72.8420, "contact": "022-24107000"})
        hospitals_col.insert_one({"name": "Lilavati Hospital", "address": "Bandra West, Mumbai", "lat": 19.0509, "lng": 72.8295, "contact": "022-26751000"})
        hospitals_col.insert_one({"name": "Sion Hospital", "address": "Sion, Mumbai", "lat": 19.0430, "lng": 72.8619, "contact": "022-24076381"})

    if reports_col.count_documents({}) == 0:
        reports_col.insert_one({
            "user_id": "demo", "user_name": "Demo Citizen", "disaster_type": "Flood",
            "description": "Heavy waterlogging near Hindmata, roads submerged.",
            "image": None, "lat": 19.0000, "lng": 72.8400,
            "severity": "High", "status": "Verified", "date": "2026-07-20"
        })
        reports_col.insert_one({
            "user_id": "demo", "user_name": "Demo Citizen", "disaster_type": "Fire",
            "description": "Small fire reported in a residential building in Kurla.",
            "image": None, "lat": 19.0728, "lng": 72.8826,
            "severity": "Medium", "status": "Pending", "date": "2026-07-23"
        })