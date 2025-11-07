import psycopg2
from psycopg2.extras import RealDictCursor

DB_NAME = "students_db"
DB_USER = "app_user"
DB_PASSWORD = "hari"       # change if needed
DB_HOST = "localhost"
DB_PORT = "5432"

def get_conn():
    return psycopg2.connect(
        dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD,
        host=DB_HOST, port=DB_PORT
    )

def getAllStudents():
    with get_conn() as conn, conn.cursor(cursor_factory=RealDictCursor) as cur:
        cur.execute("""
            SELECT student_id, first_name, last_name, email, enrollment_date
            FROM students
            ORDER BY student_id;
        """)
        rows = cur.fetchall()
        print("== getAllStudents() ==")
        for r in rows:
            print(dict(r))
        return rows

def addStudent(first_name, last_name, email, enrollment_date):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("""
            INSERT INTO students (first_name, last_name, email, enrollment_date)
            VALUES (%s, %s, %s, %s)
            RETURNING student_id;
        """, (first_name, last_name, email, enrollment_date))
        new_id = cur.fetchone()[0]
        conn.commit()
        print(f"== addStudent() == Inserted student_id={new_id}")
        return new_id

def updateStudentEmail(student_id, new_email):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("""
            UPDATE students
               SET email = %s
             WHERE student_id = %s;
        """, (new_email, student_id))
        conn.commit()
        print(f"== updateStudentEmail() == Updated student_id={student_id} to {new_email}")

def deleteStudent(student_id):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("DELETE FROM students WHERE student_id = %s;", (student_id,))
        conn.commit()
        print(f"== deleteStudent() == Deleted student_id={student_id}")

if __name__ == "__main__":
    print("running…")

    # 1) READ (baseline)
    getAllStudents()
    input("Enter to add")

    # 2) CREATE
    sid = addStudent("Hari", "Jeyaseelan", "hari.jeyaseelan@example.com", "2023-09-03")
    input("Enter to continue...")

    # 3) READ (after insert)
    getAllStudents()
    input("Enter to update ")

    # 4) UPDATE
    updateStudentEmail(sid, "hari.updated@example.com")
    input("Enter to continue")

    # 5) READ (after update)
    getAllStudents()
    input("Enter to delete")

    # 6) DELETE
    deleteStudent(sid)
    input("Enter to continue")

    # 7) READ (final)
    getAllStudents()
    print("test finished")
