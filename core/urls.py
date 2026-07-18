from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("teachers/", views.teacher_directory, name="teacher_directory"),
    path("teachers/<int:pk>/", views.teacher_detail, name="teacher_detail"),
    path("students/", views.student_directory, name="student_directory"),
    path("students/<int:pk>/", views.student_detail, name="student_detail"),
]