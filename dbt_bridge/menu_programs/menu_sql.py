import sys
print("STARTED")
print("PYTHON:", sys.version)

import pymysql

try:
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="123456789",
        database="dbt_student_db",
        port=3306
    )
    print("✅ CONNECTED TO MYSQL!")
except Exception as e:
    print("❌ CONNECT FAILED:", repr(e))
    input("Press Enter to exit...")
    raise

cursor = conn.cursor()

while True:
    print("\n===== STUDENT MENU (MySQL) =====")
    print("1. View Students")
    print("2. Add Student")
    print("3. Update Student Status")
    print("4. Delete Student")
    print("5. Exit")
    choice = input("Enter choice: ").strip()

    if choice == "1":
        cursor.execute("SELECT id, name, register_number, department, status FROM students")
        rows = cursor.fetchall()
        print("\n--- Students ---")
        for r in rows:
            print(r)

    elif choice == "2":
        name = input("Name: ")
        email = input("Email: ")
        reg = input("Register number: ")
        course = input("Course: ")
        batch = input("Batch: ")
        dept = input("Department: ")
        status = input("Status (Active/Inactive) [Active]: ").strip() or "Active"

        cursor.execute(
            "INSERT INTO students(name,email,register_number,course,batch,department,status) VALUES(%s,%s,%s,%s,%s,%s,%s)",
            (name, email, reg, course, batch, dept, status)
        )
        conn.commit()
        print("✅ Student added!")

    elif choice == "3":
        sid = input("Student ID: ").strip()
        new_status = input("New status (Active/Inactive): ").strip()
        cursor.execute("UPDATE students SET status=%s WHERE id=%s", (new_status, sid))
        conn.commit()
        print("✅ Status updated!")

    elif choice == "4":
        sid = input("Student ID to delete: ").strip()
        cursor.execute("DELETE FROM students WHERE id=%s", (sid,))
        conn.commit()
        print("✅ Student deleted!")

    elif choice == "5":
        break
    else:
        print("Invalid choice")

conn.close()
print("Program Ended")
input("Press Enter to close...")
