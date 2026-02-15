from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.contrib import messages
from .db import mysql_conn, mongo_collection

@login_required
def dbt_home(request):
    return render(request, "dbt_bridge/home.html")

@login_required
def mysql_students(request):
    rows = []
    stats = {}
    try:
        conn = mysql_conn()
        with conn.cursor() as cur:
            cur.execute("SELECT id, name, email, register_number, course, batch, department, status FROM students ORDER BY id DESC")
            rows = cur.fetchall()

            # Filtering + Aggregates demo (DBT requirement)
            cur.execute("SELECT department, COUNT(*) AS total FROM students GROUP BY department ORDER BY total DESC")
            stats["by_department"] = cur.fetchall()

            cur.execute("SELECT status, COUNT(*) AS total FROM students GROUP BY status")
            stats["by_status"] = cur.fetchall()
        conn.close()
    except Exception as e:
        messages.error(request, f"MySQL error: {e!r}")
    return render(request, "dbt_bridge/mysql_students.html", {"rows": rows, "stats": stats})

@login_required
def mongo_students(request):
    docs = []
    stats = {"by_department": [], "by_status": []}
    try:
        coll = mongo_collection()
        docs = list(coll.find().sort("_id", -1).limit(200))

        pipeline_dept = [{"$group": {"_id": "$department", "total": {"$sum": 1}}},
                         {"$sort": {"total": -1}}]
        stats["by_department"] = list(coll.aggregate(pipeline_dept))

        pipeline_status = [{"$group": {"_id": "$status", "total": {"$sum": 1}}},
                           {"$sort": {"total": -1}}]
        stats["by_status"] = list(coll.aggregate(pipeline_status))
    except Exception as e:
        messages.error(request, f"MongoDB error: {e!r}")
    return render(request, "dbt_bridge/mongo_students.html", {"docs": docs, "stats": stats})
