CREATE TABLE patients (id INTEGER PRIMARY KEY, name TEXT NOT NULL, phone TEXT NOT NULL);
CREATE TABLE appointments (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER NOT NULL REFERENCES patients(id),
  starts_at TEXT NOT NULL,
  complaint TEXT NOT NULL,
  therapist_notes TEXT,
  status TEXT NOT NULL
);
CREATE INDEX appointments_patient ON appointments (patient_id, starts_at);
