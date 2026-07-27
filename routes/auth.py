from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
from database.collections import users_col
from models.user import User
from utils.validators import is_valid_email

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        password = request.form.get("password", "")

        if not name or not is_valid_email(email) or len(password) < 6:
            flash("Please fill valid details. Password must be at least 6 characters.", "danger")
            return redirect(url_for("auth.register"))

        if users_col.find_one({"email": email}):
            flash("An account with this email already exists.", "warning")
            return redirect(url_for("auth.register"))

        users_col.insert_one({
            "name": name, "email": email, "phone": phone,
            "password": generate_password_hash(password), "role": "citizen"
        })
        flash("Registration successful! Please login.", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        doc = users_col.find_one({"email": email})

        if doc and check_password_hash(doc["password"], password):

            user = User(doc)

            login_user(user, remember=True)

            print("=" * 50)
            print("LOGIN SUCCESS")
            print("User ID:", user.get_id())
            print("Authenticated:", user.is_authenticated)
            print("=" * 50)

            flash(f"Welcome back, {doc['name']}!", "success")

            if doc.get("role") == "admin":
                return redirect(url_for("admin.dashboard"))

            return redirect(url_for("dashboard.index"))

        flash("Invalid email or password.", "danger")
        return redirect(url_for("auth.login"))

    return render_template("login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("main.index"))