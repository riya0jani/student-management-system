from django.urls import path
from . import views

urlpatterns = [
    path("dbt/", views.dbt_home, name="dbt_home"),
    path("dbt/mysql/students/", views.mysql_students, name="dbt_mysql_students"),
    path("dbt/mongo/students/", views.mongo_students, name="dbt_mongo_students"),
]
