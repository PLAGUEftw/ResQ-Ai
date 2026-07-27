from flask import Blueprint, render_template, jsonify
from flask_login import login_required
from database.collections import reports_col
from collections import Counter

analytics_bp = Blueprint("analytics", __name__)


@analytics_bp.route("/analytics")
@login_required
def index():
    return render_template("analytics.html")


@analytics_bp.route("/api/analytics-data")
@login_required
def analytics_data():
    reports = list(reports_col.find({}))
    type_counts = Counter(r.get("disaster_type", "Other") for r in reports)
    severity_counts = Counter(r.get("severity", "Low") for r in reports)
    status_counts = Counter(r.get("status", "Pending") for r in reports)
    monthly = Counter(r.get("date", "")[:7] for r in reports if r.get("date"))

    return jsonify({
        "by_type": type_counts, "by_severity": severity_counts,
        "by_status": status_counts, "by_month": dict(sorted(monthly.items())),
        "total": len(reports)
    })