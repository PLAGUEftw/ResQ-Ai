from flask import Blueprint, render_template
from flask_login import login_required
from database.collections import shelters_col, hospitals_col

shelter_bp = Blueprint("shelter", __name__)


@shelter_bp.route("/shelters")
@login_required
def index():
    shelters = list(shelters_col.find({}))
    hospitals = list(hospitals_col.find({}))
    return render_template("shelters.html", shelters=shelters, hospitals=hospitals)