-- database: :memory:
 
PRAGMA foreign_keys = ON;
 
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
 
from __future__ import annotations
import sqlite3
from pathlib import Path
from typing import Optional, Iterable
 
DB_PATH = Path('db/healthtrack.db')
SCHEMA = Path('schema.sql')
SEED = Path('data/seed.sql')
 
 
def connect(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    # Enforce foreign keys in SQLite
    conn.execute('PRAGMA foreign_keys = ON;')
    return conn
 
 
def init_db(force: bool = False) -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with connect(DB_PATH) as conn:
        if force:
            conn.executescript('''
                DROP TABLE IF EXISTS vitals;
                DROP TABLE IF EXISTS appointments;
                DROP TABLE IF EXISTS clinicians;
                DROP TABLE IF EXISTS patients;
            ''')
        conn.executescript(SCHEMA.read_text())
        # Seed only if empty
        cur = conn.execute('SELECT COUNT(*) AS c FROM clinicians;')
        if cur.fetchone()['c'] == 0:
            conn.executescript(SEED.read_text())
        conn.commit()
 
 
# ----------------- CRUD helpers -----------------
 
def create_patient(conn: sqlite3.Connection, nhs_number: str, first: str, last: str, dob: str, phone: Optional[str] = None) -> int:
    cur = conn.execute(
        '''INSERT INTO patients (nhs_number, first_name, last_name, dob, phone)
           VALUES (?, ?, ?, ?, ?)''',
        (nhs_number, first, last, dob, phone)
    )
    conn.commit()
    return cur.lastrowid
 
 
def schedule_appointment(conn: sqlite3.Connection, patient_id: int, clinician_id: int, appt_datetime: str, reason: str) -> int:
    cur = conn.execute(
        '''INSERT INTO appointments (patient_id, clinician_id, appt_datetime, reason)
           VALUES (?, ?, ?, ?)''',
        (patient_id, clinician_id, appt_datetime, reason)
    )
    conn.commit()
    return cur.lastrowid
 
 
def record_vitals(conn: sqlite3.Connection, patient_id: int, recorded_at: str, systolic: int, diastolic: int, hr: int, temp: float, notes: str = '') -> int:
    cur = conn.execute(
        '''INSERT INTO vitals (patient_id, recorded_at, systolic_bp, diastolic_bp, heart_rate, temperature, notes)
           VALUES (?, ?, ?, ?, ?, ?, ?)''',
        (patient_id, recorded_at, systolic, diastolic, hr, temp, notes)
    )
    conn.commit()
    return cur.lastrowid
 
 
def list_todays_appointments(conn: sqlite3.Connection, date_iso: str) -> Iterable[sqlite3.Row]:
    # date_iso: 'YYYY-MM-DD'
    cur = conn.execute(
        '''SELECT a.id, a.appt_datetime, a.status,
                  p.first_name || ' ' || p.last_name AS patient,
                  c.first_name || ' ' || c.last_name AS clinician
           FROM appointments a
           JOIN patients p   ON p.id = a.patient_id
           JOIN clinicians c ON c.id = a.clinician_id
           WHERE date(a.appt_datetime) = ?
           ORDER BY a.appt_datetime;''',
        (date_iso,)
    )
    return cur.fetchall()
 
 
def mark_appointment_status(conn: sqlite3.Connection, appt_id: int, status: str) -> None:
    if status not in {"Scheduled","Completed","Cancelled","No-Show"}:
        raise ValueError('Invalid status')
    conn.execute('UPDATE appointments SET status=? WHERE id=?;', (status, appt_id))
    conn.commit()
 
 
def high_bp_patients(conn: sqlite3.Connection, systolic_threshold: int = 140, diastolic_threshold: int = 90) -> Iterable[sqlite3.Row]:
    # Last recorded vitals per patient and check thresholds
    cur = conn.execute(
        '''WITH latest AS (
               SELECT v.*
               FROM vitals v
               JOIN (
                 SELECT patient_id, MAX(recorded_at) AS max_t
                 FROM vitals GROUP BY patient_id
               ) m ON m.patient_id = v.patient_id AND m.max_t = v.recorded_at
           )
           SELECT p.id AS patient_id,
                  p.first_name || ' ' || p.last_name AS patient,
                  l.systolic_bp, l.diastolic_bp, l.recorded_at
           FROM latest l
           JOIN patients p ON p.id = l.patient_id
           WHERE l.systolic_bp >= ? OR l.diastolic_bp >= ?
           ORDER BY l.systolic_bp DESC, l.diastolic_bp DESC;''',
        (systolic_threshold, diastolic_threshold)
    )
    return cur.fetchall()
 
 
# ----------------- Simple CLI -----------------
 
def menu() -> None:
    print("\nHealthTrack Mini — Menu")
    print("1 List today's appointments")
    print("2 Add a patient")
    print("3 Schedule an appointment")
    print("4 Record vitals")
    print("5 Mark appointment status")
    print("6 Show high-BP patients")
    print("0 Exit")
 
 
def main():
    init_db()
    with connect(DB_PATH) as conn:
        while True:
            menu()
            choice = input('Choose: ').strip()
            if choice == '1':
                date_iso = input("Date (YYYY-MM-DD): ").strip()
                rows = list_todays_appointments(conn, date_iso)
                print(f"\nAppointments on {date_iso}:")
                for r in rows:
                    print(f"  #{r['id']} {r['appt_datetime']} — {r['patient']} with {r['clinician']} [{r['status']}]")
            elif choice == '2':
                nhs = input('NHS number: ').strip()
                first = input('First name: ').strip()
                last = input('Last name: ').strip()
                dob = input('DOB (YYYY-MM-DD): ').strip()
                phone = input('Phone (optional): ').strip() or None
                pid = create_patient(conn, nhs, first, last, dob, phone)
                print(f"Created patient id={pid}")
            elif choice == '3':
                pid = int(input('Patient ID: ').strip())
                cid = int(input('Clinician ID: ').strip())
                when = input('DateTime (YYYY-MM-DD HH:MM): ').strip()
                reason = input('Reason: ').strip()
                aid = schedule_appointment(conn, pid, cid, when, reason)
                print(f"Scheduled appointment id={aid}")
            elif choice == '4':
                pid = int(input('Patient ID: ').strip())
                rec_at = input('Recorded at (YYYY-MM-DD HH:MM): ').strip()
                sys = int(input('Systolic BP: ').strip())
                dia = int(input('Diastolic BP: ').strip())
                hr = int(input('Heart rate: ').strip())
                temp = float(input('Temperature (°C): ').strip())
                notes = input('Notes: ').strip()
                vid = record_vitals(conn, pid, rec_at, sys, dia, hr, temp, notes)
                print(f"Recorded vitals id={vid}")
            elif choice == '5':
                aid = int(input('Appointment ID: ').strip())
                status = input("Status (Scheduled/Completed/Cancelled/No-Show): ").strip()
                mark_appointment_status(conn, aid, status)
                print('Updated.')
            elif choice == '6':
                sys_t = int(input('Systolic threshold (e.g., 140): ').strip())
                dia_t = int(input('Diastolic threshold (e.g., 90): ').strip())
                rows = high_bp_patients(conn, sys_t, dia_t)
                print("\nHigh-BP patients (latest readings):")
                for r in rows:
                    print(f"  {r['patient']} — {r['systolic_bp']}/{r['diastolic_bp']} mmHg at {r['recorded_at']}")
            elif choice == '0':
                break
            else:
                print('Invalid choice')
 
 
if __name__ == '__main__':
    main()
 
 