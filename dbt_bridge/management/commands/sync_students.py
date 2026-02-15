from django.core.management.base import BaseCommand
from students.models import Student
from dbt_bridge.db import mysql_conn, mongo_collection

class Command(BaseCommand):
    help = "Sync Django Student records into DBT MySQL and MongoDB students collections/tables."

    def handle(self, *args, **options):
        students = list(Student.objects.all())
        self.stdout.write(f"Found {len(students)} students in Django DB.")

        # MySQL upsert
        try:
            conn = mysql_conn()
            with conn.cursor() as cur:
                # Ensure table exists (simple schema)
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS students (
                      id INT AUTO_INCREMENT PRIMARY KEY,
                      name VARCHAR(150) NOT NULL,
                      email VARCHAR(254) NOT NULL,
                      register_number VARCHAR(50) NOT NULL UNIQUE,
                      course VARCHAR(120) NOT NULL,
                      batch VARCHAR(50) NOT NULL,
                      department VARCHAR(120) NOT NULL,
                      status VARCHAR(20) NOT NULL
                    )
                """)
                for s in students:
                    cur.execute("""
                        INSERT INTO students (name,email,register_number,course,batch,department,status)
                        VALUES (%s,%s,%s,%s,%s,%s,%s)
                        ON DUPLICATE KEY UPDATE
                            name=VALUES(name),
                            email=VALUES(email),
                            course=VALUES(course),
                            batch=VALUES(batch),
                            department=VALUES(department),
                            status=VALUES(status)
                    """, (s.name, s.email, s.register_number, s.course, s.batch, s.department, s.get_status_display()))
            conn.commit()
            conn.close()
            self.stdout.write(self.style.SUCCESS("✅ Synced to MySQL successfully."))
        except Exception as e:
            self.stderr.write(self.style.ERROR(f"❌ MySQL sync failed: {e!r}"))

        # Mongo upsert
        try:
            coll = mongo_collection()
            for s in students:
                coll.update_one(
                    {"register_number": s.register_number},
                    {"$set": {
                        "name": s.name,
                        "email": s.email,
                        "register_number": s.register_number,
                        "course": s.course,
                        "batch": s.batch,
                        "department": s.department,
                        "status": s.get_status_display(),
                    }},
                    upsert=True
                )
            self.stdout.write(self.style.SUCCESS("✅ Synced to MongoDB successfully."))
        except Exception as e:
            self.stderr.write(self.style.ERROR(f"❌ Mongo sync failed: {e!r}"))
