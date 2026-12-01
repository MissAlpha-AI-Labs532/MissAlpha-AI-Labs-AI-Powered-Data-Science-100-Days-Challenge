PRAGMA foreign_keys=ON;
CREATE TABLE patients(patient_id TEXT PRIMARY KEY,age INTEGER,gender TEXT,city TEXT);
CREATE TABLE doctors(doctor_id TEXT PRIMARY KEY,specialty TEXT,shift_hours_per_day INTEGER);
CREATE TABLE admissions(admission_id TEXT PRIMARY KEY,patient_id TEXT,doctor_id TEXT,arrival_ts TEXT,consultation_ts TEXT,discharge_ts TEXT,bed_id TEXT,admission_type TEXT,FOREIGN KEY(patient_id) REFERENCES patients(patient_id),FOREIGN KEY(doctor_id) REFERENCES doctors(doctor_id));
