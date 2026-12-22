
from flask import (
    Blueprint, request, redirect,
    url_for, render_template, session, flash
)
from werkzeug.security import (
    generate_password_hash, check_password_hash
)
from functools import wraps
from config.db import patients

patient_bp = Blueprint("patient", __name__)


# Check whether patient is logged in
def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "patient_id" not in session:
            return redirect(url_for("patient.login"))
        return function(*args, **kwargs)
    return wrapper


# Registration Page
@patient_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        age = request.form.get("age", "").strip()
        gender = request.form.get("gender", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not all([name, age, gender, email, phone, password]):
            flash("Please fill in all fields.")
            return render_template("register.html")

        if password != confirm_password:
            flash("Passwords do not match.")
            return render_template("register.html")

        if len(password) < 8:
            flash("Password must contain at least 8 characters.")
            return render_template("register.html")

        if patients.find_one({"email": email}):
            flash("Email already registered. Please login.")
            return render_template("register.html")

        patient_data = {
            "name": name,
            "age": age,
            "gender": gender,
            "email": email,
            "phone": phone,
            "password": generate_password_hash(password)
        }

        result = patients.insert_one(patient_data)

        session["patient_id"] = str(result.inserted_id)
        session["patient_name"] = name

        flash("Registration successful!")
        return redirect(url_for("dashboard"))

    return render_template("register.html")


# Login Page
@patient_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        patient = patients.find_one({"email": email})

        if patient and check_password_hash(
            patient.get("password", ""), password
        ):
            session["patient_id"] = str(patient["_id"])
            session["patient_name"] = patient["name"]

            flash("Login successful!")
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.")

    return render_template("login.html")


# Logout
@patient_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("patient.login"))


# Existing Patient Management
@patient_bp.route("/patients", methods=["GET", "POST"])
@login_required
def manage_patients():

    if request.method == "POST":

        patient_data = {
            "name": request.form.get("name"),
            "age": request.form.get("age"),
            "gender": request.form.get("gender"),
            "email": request.form.get("email"),
            "phone": request.form.get("phone")
        }

        patients.insert_one(patient_data)

        return redirect(url_for("patient.manage_patients"))

    patient_list = list(patients.find())

    return render_template(
        "patients.html",
        patients=patient_list
    )

