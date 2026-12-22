
from flask import Blueprint, request, redirect, url_for, render_template
from config.db import doctors

doctor_bp = Blueprint("doctor", __name__)

@doctor_bp.route("/doctors", methods=["GET", "POST"])
def manage_doctors():

    if request.method == "POST":
        doctor_data = {
            "name": request.form.get("name"),
            "specialization": request.form.get("specialization"),
            "email": request.form.get("email"),
            "phone": request.form.get("phone"),
            "availability": request.form.get("availability")
        }

        doctors.insert_one(doctor_data)
        return redirect(url_for("doctor.manage_doctors"))

    doctor_list = list(doctors.find())

    return render_template(
        "doctors.html",
        doctors=doctor_list
    )
