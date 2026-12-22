
from flask import Blueprint, request, redirect, url_for, render_template
from config.db import reminders

reminder_bp = Blueprint("reminder", __name__)

@reminder_bp.route("/reminders", methods=["GET", "POST"])
def manage_reminders():

    if request.method == "POST":
        reminder_data = {
            "patient_name": request.form.get("patient_name"),
            "medicine_name": request.form.get("medicine_name"),
            "dosage": request.form.get("dosage"),
            "time": request.form.get("time"),
            "start_date": request.form.get("start_date")
        }

        reminders.insert_one(reminder_data)

        return redirect(url_for("reminder.manage_reminders"))

    reminder_list = list(reminders.find())

    return render_template(
        "reminders.html",
        reminders=reminder_list
    )
