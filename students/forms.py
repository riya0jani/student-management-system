from django import forms
from .models import Student, Achievement

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "email", "register_number", "course", "batch", "department", "status"]
        widgets = {
            "status": forms.Select(attrs={"class": "form-select"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name != "status":
                field.widget.attrs.update({"class": "form-control"})
        self.fields["email"].widget.attrs.update({"placeholder": "name@example.com"})


class AchievementForm(forms.ModelForm):
    class Meta:
        model = Achievement
        fields = ["student", "title", "description", "proof", "category", "date", "status"]
        widgets = {
            "student": forms.Select(attrs={"class": "form-select"}),
            "category": forms.Select(attrs={"class": "form-select"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "description": forms.Textarea(attrs={"rows": 4, "class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        student_locked = kwargs.pop("student_locked", False)
        super().__init__(*args, **kwargs)
        self.fields["title"].widget.attrs.update({"class": "form-control"})
        if student_locked:
            self.fields["student"].disabled = True
