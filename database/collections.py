from database.mongo import db

users_col = db["users"]
reports_col = db["disaster_reports"]
shelters_col = db["shelters"]
hospitals_col = db["hospitals"]
volunteers_col = db["volunteers"]
alerts_col = db["emergency_alerts"]
chat_history_col = db["ai_chat_history"]
weather_logs_col = db["weather_logs"]
notifications_col = db["notifications"]
admins_col = db["admins"]