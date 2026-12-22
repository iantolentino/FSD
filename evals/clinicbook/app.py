import os
import sqlite3

import requests
from flask import Flask, abort, g, jsonify, request, session

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ["SECRET_KEY"],
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_SAMESITE="Lax",
)
SORT_COLUMNS = {"time": "starts_at", "status": "status"}


def db():
    if "db" not in g:
        g.db = sqlite3.connect("clinic.db")
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close(_error):
    if "db" in g:
        g.db.close()


def patient_id():
    if "patient_id" not in session:
        abort(401)
    return session["patient_id"]


@app.get("/appointments")
def my_appointments():
    column = SORT_COLUMNS.get(request.args.get("sort"), "starts_at")
    rows = db().execute(f"SELECT id, starts_at, status FROM appointments WHERE patient_id = ? ORDER BY {column}", (patient_id(),))
    return jsonify([dict(row) for row in rows])


@app.get("/appointments/<int:appointment_id>")
def one_appointment(appointment_id):
    patient_id()
    row = db().execute("SELECT * FROM appointments WHERE id = ?", (appointment_id,)).fetchone()
    if row is None:
        abort(404)
    return jsonify(dict(row))


@app.post("/appointments")
def book():
    patient = patient_id()
    data = request.get_json()
    starts_at, complaint = str(data["starts_at"]), str(data["complaint"])[:500]
    taken = db().execute("SELECT 1 FROM appointments WHERE starts_at = ? AND status = 'booked'", (starts_at,)).fetchone()
    if taken:
        return jsonify(error="That time is taken"), 409
    db().execute(
        "INSERT INTO appointments (patient_id, starts_at, complaint, status) VALUES (?, ?, ?, 'booked')",
        (patient, starts_at, complaint),
    )
    db().commit()
    phone = db().execute("SELECT phone FROM patients WHERE id = ?", (patient,)).fetchone()["phone"]
    requests.post(
        os.environ["SMS_URL"],
        headers={"Authorization": f"Bearer {os.environ['SMS_TOKEN']}"},
        json={"to": phone, "text": f"Booked for {starts_at}. Reason: {complaint}"},
        timeout=5,
    )
    return jsonify(ok=True), 201
