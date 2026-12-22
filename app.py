
import os
from flask import Flask, render_template, request, redirect, url_for, flash, session
from dotenv import load_dotenv
from bson.objectid import ObjectId

load_dotenv()

from config.db import db, records
from routes.patient_routes import patient_bp, login_required
from routes.doctor_routes import doctor_bp
from routes.appointment_routes import appointment_bp
from routes.reminder_routes import reminder_bp

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("FLASK_SECRET_KEY is missing from .env")

app.register_blueprint(patient_bp)
app.register_blueprint(doctor_bp)
app.register_blueprint(appointment_bp)
app.register_blueprint(reminder_bp)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
@login_required
def dashboard():
    patient_id = session["patient_id"]

    return render_template(
        "dashboard.html",
        patient_name=session["patient_name"],
        total_patients=db.patients.count_documents({}),
        total_doctors=db.doctors.count_documents({}),
        total_appointments=db.appointments.count_documents(
            {"patient_id": patient_id}
        ),
        total_reminders=db.reminders.count_documents(
            {"patient_id": patient_id}
        )
    )


@app.route("/records", methods=["GET", "POST"])
@login_required
def manage_records():
    if request.method == "POST":
        records.insert_one({
            "patient_id": session["patient_id"],
            "title": request.form.get("title"),
            "description": request.form.get("description"),
            "date": request.form.get("date")
        })
        flash("Medical record added.")
        return redirect(url_for("manage_records"))

    record_list = list(
        records.find({"patient_id": session["patient_id"]})
    )
    return render_template("records.html", records=record_list)


@app.route("/edit-record/<record_id>", methods=["GET", "POST"])
@login_required
def edit_record(record_id):
    try:
        record = records.find_one({
            "_id": ObjectId(record_id),
            "patient_id": session["patient_id"]
        })
    except Exception:
        record = None

    if not record:
        flash("Record not found.")
        return redirect(url_for("manage_records"))

    if request.method == "POST":
        records.update_one(
            {"_id": record["_id"], "patient_id": session["patient_id"]},
            {"$set": {
                "title": request.form.get("title"),
                "description": request.form.get("description"),
                "date": request.form.get("date")
            }}
        )
        flash("Record updated.")
        return redirect(url_for("manage_records"))

    return render_template("edit_record.html", record=record)


if __name__ == "__main__":
    app.run(debug=True)
