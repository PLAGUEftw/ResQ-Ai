from flask import Blueprint, render_template, jsonify
from flask_login import login_required
from services.maps_service import get_all_map_points

map_bp = Blueprint("map", __name__)


@map_bp.route("/map")
@login_required
def index():
    return render_template("map.html")


@map_bp.route("/api/map-data")
@login_required
def map_data():
    return jsonify(get_all_map_points())