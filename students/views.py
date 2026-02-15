from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Student, Achievement, Category
from .forms import StudentForm, AchievementForm


@login_required
def dashboard(request):
    total_students = Student.objects.count()
    active_students = Student.objects.filter(status="active").count()
    total_achievements = Achievement.objects.count()
    pending = Achievement.objects.filter(status="pending").count()

    recent_students = Student.objects.all()[:5]
    recent_achievements = Achievement.objects.select_related("student", "category")[:7]

    # Quick stats by category
    by_category = (Category.objects
                   .annotate(total=Count("achievements"))
                   .order_by("-total", "name")[:6])

    return render(request, "students/dashboard.html", {
        "total_students": total_students,
        "active_students": active_students,
        "total_achievements": total_achievements,
        "pending": pending,
        "recent_students": recent_students,
        "recent_achievements": recent_achievements,
        "by_category": by_category,
    })


class StudentListView(LoginRequiredMixin, ListView):
    model = Student
    template_name = "students/student_list.html"
    context_object_name = "students"
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get("q", "").strip()
        status = self.request.GET.get("status", "").strip()
        if q:
            qs = qs.filter(
                Q(name__icontains=q) |
                Q(email__icontains=q) |
                Q(register_number__icontains=q) |
                Q(course__icontains=q) |
                Q(batch__icontains=q) |
                Q(department__icontains=q)
            )
        if status in ("active", "inactive"):
            qs = qs.filter(status=status)
        return qs


class StudentDetailView(LoginRequiredMixin, DetailView):
    model = Student
    template_name = "students/student_detail.html"
    context_object_name = "student"


class StudentCreateView(LoginRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_url = reverse_lazy("student_list")

    def form_valid(self, form):
        messages.success(self.request, "Student added successfully.")
        return super().form_valid(form)


class StudentUpdateView(LoginRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"

    def get_success_url(self):
        return reverse_lazy("student_detail", kwargs={"pk": self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, "Student updated successfully.")
        return super().form_valid(form)


class StudentDeleteView(LoginRequiredMixin, DeleteView):
    model = Student
    template_name = "students/confirm_delete.html"
    success_url = reverse_lazy("student_list")

    def delete(self, request, *args, **kwargs):
        messages.warning(self.request, "Student deleted.")
        return super().delete(request, *args, **kwargs)


class AchievementCreateView(LoginRequiredMixin, CreateView):
    model = Achievement
    form_class = AchievementForm
    template_name = "students/achievement_form.html"
    success_url = reverse_lazy("student_list")

    def form_valid(self, form):
        messages.success(self.request, "Achievement added successfully.")
        return super().form_valid(form)


@login_required
def achievement_add_for_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    if request.method == "POST":
        form = AchievementForm(request.POST, request.FILES, student_locked=True)
        if form.is_valid():
            ach = form.save(commit=False)
            ach.student = student
            ach.save()
            messages.success(request, "Achievement added for the student.")
            return redirect("student_detail", pk=student.pk)
    else:
        form = AchievementForm(student_locked=True, initial={"student": student})

    return render(request, "students/achievement_form.html", {
        "form": form,
        "student_locked": True,
        "student": student,
    })


class AchievementUpdateView(LoginRequiredMixin, UpdateView):
    model = Achievement
    form_class = AchievementForm
    template_name = "students/achievement_form.html"

    def get_success_url(self):
        return reverse_lazy("student_detail", kwargs={"pk": self.object.student_id})

    def form_valid(self, form):
        messages.success(self.request, "Achievement updated successfully.")
        return super().form_valid(form)


class AchievementDeleteView(LoginRequiredMixin, DeleteView):
    model = Achievement
    template_name = "students/confirm_delete.html"

    def get_success_url(self):
        return reverse_lazy("student_detail", kwargs={"pk": self.object.student_id})

    def delete(self, request, *args, **kwargs):
        messages.warning(self.request, "Achievement deleted.")
        return super().delete(request, *args, **kwargs)


@login_required
def update_achievement_status(request, pk):
    # In a real system, you might restrict to staff/faculty users.
    achievement = get_object_or_404(Achievement, pk=pk)
    if request.method != "POST":
        return HttpResponseForbidden("POST required")

    new_status = request.POST.get("status")
    if new_status not in ("approved", "rejected", "pending"):
        messages.error(request, "Invalid status.")
        return redirect("student_detail", pk=achievement.student_id)

    achievement.status = new_status
    achievement.save(update_fields=["status"])
    messages.info(request, f"Achievement status updated to {achievement.get_status_display()}.")
    return redirect("student_detail", pk=achievement.student_id)
