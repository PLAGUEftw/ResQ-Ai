from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from functools import wraps
from database.collections import users_col, reports_col, shelters_col, hospitals_col
from bson.objectid import ObjectId
from database.mongo import USING_MEMORY_DB

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def admin_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != "admin":
            flash("Admin access required.", "danger")
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return wrapper


@admin_bp.route("/dashboard")
@login_required
@admin_required
def dashboard():
    stats = {
        "total_users": users_col.count_documents({}),
        "total_reports": reports_col.count_documents({}),
        "pending_reports": reports_col.count_documents({"status": "Pending"}),
        "total_shelters": shelters_col.count_documents({}),
    }
    return render_template("admin/dashboard.html", stats=stats)


@admin_bp.route("/reports")
@login_required
@admin_required
def reports():
    all_reports = list(reports_col.find({}))
    return render_template("admin/reports.html", reports=all_reports)


@admin_bp.route("/reports/verify/<report_id>")
@login_required
@admin_required
def verify_report(report_id):
    query = {"_id": report_id if USING_MEMORY_DB else ObjectId(report_id)}
    reports_col.update_one(query, {"$set": {"status": "Verified"}})
    flash("Report verified successfully.", "success")
    return redirect(url_for("admin.reports"))


@admin_bp.route("/users")
@login_required
@admin_required
def users():
    all_users = list(users_col.find({}))
    return render_template("admin/users.html", users=all_users)


@admin_bp.route("/shelters")
@login_required
@admin_required
def shelters():
    all_shelters = list(shelters_col.find({}))
    return render_template("admin/shelters.html", shelters=all_shelters)