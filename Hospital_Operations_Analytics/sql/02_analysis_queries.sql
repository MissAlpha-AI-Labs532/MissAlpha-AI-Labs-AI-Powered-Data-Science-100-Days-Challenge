-- 1. Waiting time by admission
SELECT admission_id,patient_id,doctor_id,(julianday(consultation_ts)-julianday(arrival_ts))*1440 AS waiting_minutes FROM admissions;
-- 2. Average waiting time by admission type
SELECT admission_type,ROUND(AVG((julianday(consultation_ts)-julianday(arrival_ts))*1440),2) avg_wait_minutes FROM admissions GROUP BY admission_type;
-- 3. Occupied beds at a selected snapshot (adjust timestamp)
SELECT COUNT(DISTINCT bed_id) occupied_beds FROM admissions WHERE arrival_ts<='2026-10-30 12:00:00' AND discharge_ts>'2026-10-30 12:00:00';
-- 4. Daily occupancy percentage (180-bed capacity)
WITH RECURSIVE days(d) AS (SELECT date('2026-10-01') UNION ALL SELECT date(d,'+1 day') FROM days WHERE d<date('2026-10-30')),
census AS (SELECT d,COUNT(DISTINCT bed_id) occupied FROM days LEFT JOIN admissions ON date(arrival_ts)<=d AND date(discharge_ts)>d GROUP BY d)
SELECT d,occupied,ROUND(occupied*100.0/180,2) occupancy_pct FROM census ORDER BY d;
