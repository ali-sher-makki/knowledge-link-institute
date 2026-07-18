from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from .forms import (
    StudentRegistrationForm, TeacherRegistrationForm, BasicUserRegistrationForm,
    StyledAuthenticationForm,
    UserBasicEditForm, StudentProfileEditForm, TeacherProfileEditForm,
)


def register_choice(request):
    return render(request, "accounts/register_choice.html")


def register_student(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("core:dashboard")
    else:
        form = StudentRegistrationForm()
    return render(request, "accounts/register_student.html", {"form": form})


def register_teacher(request):
    if request.method == "POST":
        form = TeacherRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("core:dashboard")
    else:
        form = TeacherRegistrationForm()
    return render(request, "accounts/register_teacher.html", {"form": form})


def register_basic(request):
    if request.method == "POST":
        form = BasicUserRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("core:dashboard")
    else:
        form = BasicUserRegistrationForm()
    return render(request, "accounts/register_basic.html", {"form": form})


class InstituteLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = StyledAuthenticationForm


@login_required
def edit_profile(request):
    profile_form = None

    if request.user.role == "STUDENT":
        profile_form = StudentProfileEditForm(instance=request.user.student_profile)
    elif request.user.role == "TEACHER":
        profile_form = TeacherProfileEditForm(instance=request.user.teacher_profile)

    user_form = UserBasicEditForm(instance=request.user)

    if request.method == "POST":
        user_form = UserBasicEditForm(request.POST, request.FILES, instance=request.user)
        if request.user.role == "STUDENT":
            profile_form = StudentProfileEditForm(request.POST, instance=request.user.student_profile)
        elif request.user.role == "TEACHER":
            profile_form = TeacherProfileEditForm(request.POST, instance=request.user.teacher_profile)

        if user_form.is_valid() and (profile_form is None or profile_form.is_valid()):
            user_form.save()
            if profile_form is not None:
                profile_form.save()
            return redirect("core:dashboard")

    return render(request, "accounts/edit_profile.html", {
        "user_form": user_form,
        "profile_form": profile_form,
    })