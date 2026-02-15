from django.db import models
from django.utils import timezone

class Student(models.Model):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("inactive", "Inactive"),
    ]

    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    register_number = models.CharField(max_length=50, unique=True)
    course = models.CharField(max_length=120)
    batch = models.CharField(max_length=50)
    department = models.CharField(max_length=120)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")
    created_at = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        ordering = ["-created_at", "name"]

    def __str__(self):
        return f"{self.name} ({self.register_number})"


class Category(models.Model):
    name = models.CharField(max_length=80, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


def proof_upload_path(instance, filename):
    # media/proofs/<regno>/<filename>
    reg = instance.student.register_number if instance.student_id else "unknown"
    return f"proofs/{reg}/{filename}"


class Achievement(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="achievements")
    title = models.CharField(max_length=150)
    description = models.TextField()
    proof = models.FileField(upload_to=proof_upload_path, blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="achievements")
    date = models.DateField()
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return f"{self.title} - {self.student.register_number}"
