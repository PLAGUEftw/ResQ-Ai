from flask import Blueprint, render_template, request
from flask_login import login_required
from services.weather_service import get_weather

weather_bp = Blueprint("weather", __name__)

@weather_bp.route("/weather", methods=["GET", "POST"])
@login_required
def index():
    city = request.args.get("city", "Mumbai")
    data = get_weather(city)
    return render_template("weather.html", weather=data, city=city)