from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = "STUDENT", "Student"
        TEACHER = "TEACHER", "Teacher"
        BASIC = "BASIC", "Basic User"

    role = models.CharField(max_length=10, choices=Role.choices)
    phone_number = models.CharField(max_length=20, blank=True)
    profile_picture = models.ImageField(upload_to="profile_pics/", blank=True, null=True)

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="student_profile")
    grade_level = models.CharField(max_length=50)
    school_name = models.CharField(max_length=150, blank=True)
    subjects_of_interest = models.CharField(max_length=255, help_text="Comma-separated, e.g. Math, Physics, English")
    date_of_birth = models.DateField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"Student: {self.user.get_full_name() or self.user.username}"


class TeacherProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="teacher_profile")
    qualification = models.CharField(max_length=150)
    subjects_taught = models.CharField(max_length=255, help_text="Comma-separated, e.g. Math, Physics")
    years_of_experience = models.PositiveIntegerField(default=0)
    department = models.CharField(max_length=100, blank=True)
    address = models.CharField(max_length=255, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"Teacher: {self.user.get_full_name() or self.user.username}"