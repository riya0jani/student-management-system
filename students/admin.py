from django.contrib import admin
from .models import Student, Achievement, Category

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("register_number", "name", "email", "course", "batch", "department", "status", "created_at")
    search_fields = ("register_number", "name", "email", "department", "course")
    list_filter = ("status", "department", "course", "batch")

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name",)

@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ("title", "student", "category", "date", "status", "created_at")
    search_fields = ("title", "student__register_number", "student__name", "category__name")
    list_filter = ("status", "category", "date")
