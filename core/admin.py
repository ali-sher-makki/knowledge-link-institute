from django.contrib import admin
from .models import TeacherReview

@admin.register(TeacherReview)
class TeacherReviewAdmin(admin.ModelAdmin):
    list_display = ('teacher', 'student', 'rating', 'created_at')
    list_filter = ('rating', 'teacher')
    search_fields = ('teacher__user__first_name', 'student__user__first_name')
