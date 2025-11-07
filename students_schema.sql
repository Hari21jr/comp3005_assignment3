-- Schema for COMP3005 assignment
-- Creates public.students with identity PK, constraints per spec.

CREATE TABLE IF NOT EXISTS public.students (
  student_id      INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  first_name      TEXT NOT NULL,
  last_name       TEXT NOT NULL,
  email           TEXT NOT NULL UNIQUE,
  enrollment_date DATE
);
