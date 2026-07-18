from django import forms
from .models import TeacherReview

class TeacherReviewForm(forms.ModelForm):
    class Meta:
        model = TeacherReview
        fields = ['rating']
        widgets = {
            'rating': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
        }
