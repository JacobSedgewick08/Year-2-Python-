-- database: /path/to/database.db
 
import sqlite3

conn = sqlite.connect(("database.db"))
cursor = conn.cursor()
cursor.excecute("PRAGMA foreign_keys = ON;")
cursor.executescript(open(scheme.sql).read())
conn.commit
conn.close
 
CREATE TABLE IF NOT EXISTS patients (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  nhs_number    TEXT UNIQUE NOT NULL,
  first_name    TEXT NOT NULL,
  last_name     TEXT NOT NULL,
  dob           TEXT NOT NULL, -- ISO date: YYYY-MM-DD
  phone         TEXT,
  created_at    TEXT DEFAULT (datetime('now'))
);
 
CREATE TABLE IF NOT EXISTS clinicians (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  staff_code    TEXT UNIQUE NOT NULL,
  first_name    TEXT NOT NULL,
  last_name     TEXT NOT NULL,
  role          TEXT NOT NULL CHECK (role IN ('GP','Nurse','Physician Associate','HCA'))
);
 
CREATE TABLE IF NOT EXISTS appointments (
  id             INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_id     INTEGER NOT NULL,
  clinician_id   INTEGER NOT NULL,
  appt_datetime  TEXT NOT NULL,   -- ISO datetime: YYYY-MM-DD HH:MM
  reason         TEXT,
  status         TEXT NOT NULL DEFAULT 'Scheduled' CHECK (status IN ('Scheduled','Completed','Cancelled','No-Show')),
  FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
  FOREIGN KEY (clinician_id) REFERENCES clinicians(id) ON DELETE RESTRICT
);
 
CREATE TABLE IF NOT EXISTS vitals (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  patient_id   INTEGER NOT NULL,
  recorded_at  TEXT NOT NULL,  -- ISO datetime
  systolic_bp  INTEGER,        -- mmHg
  diastolic_bp INTEGER,        -- mmHg
  heart_rate   INTEGER,        -- bpm
  temperature  REAL,           -- °C
  notes        TEXT,
  FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE
);

-- Helpful indexes
CREATE INDEX IF NOT EXISTS idx_appt_dt ON appointments(appt_datetime);
CREATE INDEX IF NOT EXISTS idx_vitals_patient_time ON vitals(patient_id, recorded_at DESC);
 
-- Clinicians
INSERT INTO clinicians (staff_code, first_name, last_name, role) VALUES
 ('GP001','Sonia','Ahmed','GP'),
 ('NUR101','Jacob','Wong','Nurse'),
 ('PA210','Amira','Singh','Physician Associate');
 
-- Patients
INSERT INTO patients (nhs_number, first_name, last_name, dob, phone) VALUES
 ('9990001111','Lucas','Bentley','2006-02-14','07111 222333'),
 ('9990002222','Maya','Owens','1998-07-09','07222 333444'),
 ('9990003333','Ethan','Price','1974-11-30','07333 444555');
 
-- Appointments (YYYY-MM-DD HH:MM)
INSERT INTO appointments (patient_id, clinician_id, appt_datetime, reason, status) VALUES
 (1, 1, '2025-10-10 09:00', 'Annual check-up', 'Scheduled'),
 (2, 2, '2025-10-10 09:30', 'Follow-up bloods', 'Scheduled'),
 (3, 1, '2025-10-11 11:00', 'Hypertension review', 'Scheduled');
 
-- Vitals
INSERT INTO vitals (patient_id, recorded_at, systolic_bp, diastolic_bp, heart_rate, temperature, notes) VALUES
 (1, '2025-10-01 10:00', 118, 75, 72, 36.7, 'Routine'),
 (2, '2025-10-01 10:15', 132, 86, 80, 36.9, 'Slightly elevated BP'),
 (3, '2025-10-01 10:30', 158, 102, 78, 37.0, 'Consider medication review'); 
 
