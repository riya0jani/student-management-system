import os
import pymysql
from pymongo import MongoClient

def mysql_conn():
    return pymysql.connect(
        host=os.getenv("DBT_MYSQL_HOST", "localhost"),
        user=os.getenv("DBT_MYSQL_USER", "root"),
        password=os.getenv("DBT_MYSQL_PASSWORD", ""),
        database=os.getenv("DBT_MYSQL_DATABASE", "dbt_student_db"),
        port=int(os.getenv("DBT_MYSQL_PORT", "3306")),
        cursorclass=pymysql.cursors.DictCursor,
    )

def mongo_collection():
    uri = os.getenv("DBT_MONGO_URI", "mongodb://localhost:27017/")
    db_name = os.getenv("DBT_MONGO_DB", "dbt_student_mongo")
    coll_name = os.getenv("DBT_MONGO_COLLECTION", "students")
    client = MongoClient(uri)
    return client[db_name][coll_name]
