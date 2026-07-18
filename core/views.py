from django.contrib.auth.decorators import login_required
from django.db.models import Q, Avg
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from accounts.models import TeacherProfile, StudentProfile
from .models import TeacherReview
from .forms import TeacherReviewForm


def home(request):
    featured_teachers = TeacherProfile.objects.select_related("user").annotate(avg_rating=Avg('reviews__rating')).order_by("-id")[:6]
    return render(request, "home.html", {"featured_teachers": featured_teachers})


def about(request):
    return render(request, "core/about.html")


@login_required
def dashboard(request):
    return render(request, "core/dashboard.html")


@login_required
def teacher_directory(request):
    teachers = TeacherProfile.objects.select_related("user").annotate(avg_rating=Avg('reviews__rating')).order_by("user__first_name")
    query = request.GET.get("q", "").strip()
    if query:
        teachers = teachers.filter(
            Q(subjects_taught__icontains=query)
            | Q(qualification__icontains=query)
            | Q(user__first_name__icontains=query)
            | Q(user__last_name__icontains=query)
        )
    return render(request, "core/teacher_directory.html", {"teachers": teachers, "query": query})


@login_required
def teacher_detail(request, pk):
    teacher = get_object_or_404(TeacherProfile.objects.annotate(avg_rating=Avg('reviews__rating')), pk=pk)
    reviews = teacher.reviews.select_related('student__user').all()
    
    user_review = None
    if request.user.role == 'STUDENT':
        user_review = TeacherReview.objects.filter(teacher=teacher, student=request.user.student_profile).first()
        
    if request.method == 'POST' and request.user.role == 'STUDENT':
        form = TeacherReviewForm(request.POST, instance=user_review)
        if form.is_valid():
            review = form.save(commit=False)
            review.teacher = teacher
            review.student = request.user.student_profile
            review.save()
            messages.success(request, "Your review has been saved successfully.")
            return redirect('core:teacher_detail', pk=teacher.pk)
    else:
        form = TeacherReviewForm(instance=user_review) if request.user.role == 'STUDENT' else None

    return render(request, "core/teacher_detail.html", {
        "teacher": teacher, 
        "reviews": reviews, 
        "form": form,
        "user_review": user_review
    })


@login_required
def student_directory(request):
    students = StudentProfile.objects.select_related("user").all().order_by("user__first_name")
    query = request.GET.get("q", "").strip()
    if query:
        students = students.filter(
            Q(subjects_of_interest__icontains=query)
            | Q(grade_level__icontains=query)
            | Q(user__first_name__icontains=query)
            | Q(user__last_name__icontains=query)
        )
    return render(request, "core/student_directory.html", {"students": students, "query": query})


@login_required
def student_detail(request, pk):
    student = get_object_or_404(StudentProfile, pk=pk)
    return render(request, "core/student_detail.html", {"student": student})