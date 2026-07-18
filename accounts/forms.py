from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User, StudentProfile, TeacherProfile


class BootstrapFormMixin:
    def style_fields(self):
        for field in self.fields.values():
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = (existing + " form-control").strip()


class StyledAuthenticationForm(BootstrapFormMixin, AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.style_fields()


class StudentRegistrationForm(BootstrapFormMixin, UserCreationForm):
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=20, required=False)
    profile_picture = forms.ImageField(required=False)

    grade_level = forms.CharField(max_length=50, required=True, help_text="e.g. Grade 10, BS Semester 4")
    school_name = forms.CharField(max_length=150, required=False)
    subjects_of_interest = forms.CharField(
        max_length=255, required=True,
        help_text="Comma-separated, e.g. Math, Physics, English"
    )
    date_of_birth = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    address = forms.CharField(max_length=255, required=False)
    bio = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}), required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "first_name", "last_name", "email", "phone_number", "profile_picture")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.style_fields()

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.STUDENT
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.email = self.cleaned_data["email"]
        user.phone_number = self.cleaned_data.get("phone_number", "")
        if self.cleaned_data.get("profile_picture"):
            user.profile_picture = self.cleaned_data["profile_picture"]
        if commit:
            user.save()
            StudentProfile.objects.create(
                user=user,
                grade_level=self.cleaned_data["grade_level"],
                school_name=self.cleaned_data.get("school_name", ""),
                subjects_of_interest=self.cleaned_data["subjects_of_interest"],
                date_of_birth=self.cleaned_data.get("date_of_birth"),
                address=self.cleaned_data.get("address", ""),
                bio=self.cleaned_data.get("bio", ""),
            )
        return user


class TeacherRegistrationForm(BootstrapFormMixin, UserCreationForm):
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=20, required=False)
    profile_picture = forms.ImageField(required=False)

    qualification = forms.CharField(max_length=150, required=True, help_text="e.g. MPhil Biochemistry")
    subjects_taught = forms.CharField(
        max_length=255, required=True,
        help_text="Comma-separated, e.g. Biochemistry, Microbiology"
    )
    years_of_experience = forms.IntegerField(required=True, min_value=0)
    department = forms.CharField(max_length=100, required=False)
    address = forms.CharField(max_length=255, required=False)
    bio = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}), required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "first_name", "last_name", "email", "phone_number", "profile_picture")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.style_fields()

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.TEACHER
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.email = self.cleaned_data["email"]
        user.phone_number = self.cleaned_data.get("phone_number", "")
        if self.cleaned_data.get("profile_picture"):
            user.profile_picture = self.cleaned_data["profile_picture"]
        if commit:
            user.save()
            TeacherProfile.objects.create(
                user=user,
                qualification=self.cleaned_data["qualification"],
                subjects_taught=self.cleaned_data["subjects_taught"],
                years_of_experience=self.cleaned_data["years_of_experience"],
                department=self.cleaned_data.get("department", ""),
                address=self.cleaned_data.get("address", ""),
                bio=self.cleaned_data.get("bio", ""),
            )
        return user


class BasicUserRegistrationForm(BootstrapFormMixin, UserCreationForm):
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=20, required=False)
    profile_picture = forms.ImageField(required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "first_name", "last_name", "email", "phone_number", "profile_picture")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.style_fields()

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.Role.BASIC
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.email = self.cleaned_data["email"]
        user.phone_number = self.cleaned_data.get("phone_number", "")
        if self.cleaned_data.get("profile_picture"):
            user.profile_picture = self.cleaned_data["profile_picture"]
        if commit:
            user.save()
        return user

class UserBasicEditForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = User
        fields = ("first_name", "last_name", "email", "phone_number", "profile_picture")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.style_fields()


class StudentProfileEditForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ("grade_level", "school_name", "subjects_of_interest", "date_of_birth", "address", "bio")
        widgets = {
            "date_of_birth": forms.DateInput(attrs={"type": "date"}),
            "bio": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.style_fields()


class TeacherProfileEditForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = TeacherProfile
        fields = ("qualification", "subjects_taught", "years_of_experience", "department", "address", "bio")
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.style_fields()