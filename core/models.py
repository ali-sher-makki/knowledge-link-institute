from django.db import models
from accounts.models import TeacherProfile, StudentProfile
from django.core.validators import MinValueValidator, MaxValueValidator

class TeacherReview(models.Model):
    teacher = models.ForeignKey(TeacherProfile, on_delete=models.CASCADE, related_name="reviews")
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name="reviews_given")
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Rating from 1 to 5"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('teacher', 'student')
        ordering = ['-created_at']

    def __str__(self):
        return f"Review by {self.student.user.get_full_name()} for {self.teacher.user.get_full_name()} ({self.rating}/5)"
