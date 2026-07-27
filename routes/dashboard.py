from flask import Blueprint, render_template
from flask_login import login_required
from database.collections import reports_col, alerts_col

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
@login_required
def index():
    total_reports = reports_col.count_documents({})
    verified = reports_col.count_documents({"status": "Verified"})
    pending = reports_col.count_documents({"status": "Pending"})
    recent_reports = list(reports_col.find({}))[:5]
    alerts = list(alerts_col.find({}))[:5]
    return render_template("dashboard.html", total_reports=total_reports, verified=verified,
                            pending=pending, recent_reports=recent_reports, alerts=alerts)