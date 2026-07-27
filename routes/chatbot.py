from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required
from services.gemini_service import ask_gemini

chatbot_bp = Blueprint("chatbot", __name__)

@chatbot_bp.route("/chatbot")
@login_required
def chatbot():
    return render_template("chatbot.html")


@chatbot_bp.route("/chat", methods=["POST"])
@login_required
def chat():
    data = request.get_json()

    message = data.get("message", "")

    reply = ask_gemini(message)

    return jsonify({
        "reply": reply
    })