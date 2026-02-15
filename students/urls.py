from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    path("students/", views.StudentListView.as_view(), name="student_list"),
    path("students/add/", views.StudentCreateView.as_view(), name="student_add"),
    path("students/<int:pk>/", views.StudentDetailView.as_view(), name="student_detail"),
    path("students/<int:pk>/edit/", views.StudentUpdateView.as_view(), name="student_edit"),
    path("students/<int:pk>/delete/", views.StudentDeleteView.as_view(), name="student_delete"),

    path("achievements/add/", views.AchievementCreateView.as_view(), name="achievement_add"),
    path("students/<int:student_id>/achievements/add/", views.achievement_add_for_student, name="achievement_add_for_student"),
    path("achievements/<int:pk>/edit/", views.AchievementUpdateView.as_view(), name="achievement_edit"),
    path("achievements/<int:pk>/delete/", views.AchievementDeleteView.as_view(), name="achievement_delete"),
    path("achievements/<int:pk>/status/", views.update_achievement_status, name="achievement_status"),
]
