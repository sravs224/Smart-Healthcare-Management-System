
from flask import Blueprint, request, redirect, url_for, render_template
from config.db import appointments, doctors, patients

appointment_bp = Blueprint("appointment", __name__)

@appointment_bp.route("/appointments", methods=["GET", "POST"])
def manage_appointments():

    if request.method == "POST":
        appointment_data = {
            "patient_name": request.form.get("patient_name"),
            "doctor_name": request.form.get("doctor_name"),
            "date": request.form.get("date"),
            "time": request.form.get("time"),
            "reason": request.form.get("reason")
        }

        appointments.insert_one(appointment_data)

        return redirect(url_for("appointment.manage_appointments"))

    patient_list = list(patients.find())
    doctor_list = list(doctors.find())
    appointment_list = list(appointments.find())

    return render_template(
        "appointments.html",
        patients=patient_list,
        doctors=doctor_list,
        appointments=appointment_list
    )
