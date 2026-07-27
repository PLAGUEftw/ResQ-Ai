import os
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from database.collections import reports_col
from ai.severity_predictor import predict_severity
from utils.validators import allowed_file
from utils.helpers import today_str
from config import Config

disaster_bp = Blueprint("disaster", __name__)


@disaster_bp.route("/report", methods=["GET", "POST"])
@login_required
def report():
    if request.method == "POST":
        disaster_type = request.form.get("disaster_type")
        description = request.form.get("description", "")
        lat = float(request.form.get("lat") or 19.0760)
        lng = float(request.form.get("lng") or 72.8777)

        image_filename = None
        file = request.files.get("image")
        if file and file.filename and allowed_file(file.filename, Config.ALLOWED_EXTENSIONS):
            os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
            image_filename = secure_filename(file.filename)
            file.save(os.path.join(Config.UPLOAD_FOLDER, image_filename))

        severity, guidance = predict_severity(disaster_type, description)

        reports_col.insert_one({
            "user_id": current_user.id, "user_name": current_user.name,
            "disaster_type": disaster_type, "description": description,
            "image": image_filename, "lat": lat, "lng": lng,
            "severity": severity, "status": "Pending", "date": today_str()
        })

        flash(f"Report submitted! AI Severity: {severity}. Guidance: {guidance}", "success")
        return redirect(url_for("disaster.report"))

    return render_template("report_disaster.html")


@disaster_bp.route("/my-reports")
@login_required
def my_reports():
    reports = list(reports_col.find({"user_id": current_user.id}))
    return render_template("dashboard.html", total_reports=len(reports), verified=0, pending=0,
                            recent_reports=reports, alerts=[])