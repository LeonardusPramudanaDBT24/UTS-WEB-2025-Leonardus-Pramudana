from django import forms
from django.contrib.auth.models import User
from .models import Student
from .models import InternshipConfirmation
from .models import ProgressReport
from .models import FinalReport
from .models import JobApplication
from .models import SupervisorEvaluation
from django import forms
from .models import JobPost

class StudentRegistrationForm(forms.ModelForm):
    username = forms.EmailField(label="Outlook Email")  # paling pake email
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Student
        fields = [
            'name', 'NIM', 'major', 'year', 'gender', 'WhatsApp',
            'Proof_of_counselling_with_mentor', 'Proof_of_SPTJM',
            'CV', 'portfolio'
        ]

def clean_username(self):
    username = self.cleaned_data['username']
    if User.objects.filter(username=username).exists():
        raise forms.ValidationError("This Outlook email is already registered.")
    return username

class InternshipConfirmationForm(forms.ModelForm):
    class Meta:
        model = InternshipConfirmation
        fields = [
            'period', 'position', 'company_name', 'company_address',
            'business_field', 'supervisor_name', 'supervisor_email',
            'supervisor_contact', 'acceptance_letter'
        ]

class ProgressReportForm(forms.ModelForm):
    class Meta:
        model = ProgressReport
        fields = [
            'month', 'company_profile', 'jobdesk',
            'work_environment', 'learned_from_uni', 'missing_in_uni'
        ]

class FinalReportForm(forms.ModelForm):
    class Meta:
        model = FinalReport
        fields = ['report_file', 'reflection']

class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ["cover_letter"] 
        widgets = {
            "cover_letter": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Why are you applying for this position?"
            })
        }

class AdminEvaluationForm(forms.ModelForm):
    class Meta:
        model = SupervisorEvaluation
        fields = ["supervisor_name", "comments", "score"]

class JobPostForm(forms.ModelForm):
    class Meta:
        model = JobPost
        fields = ["title", "company", "description"]
        exclude = ["posted_at"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4, "class": "form-control"}),
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "company": forms.TextInput(attrs={"class": "form-control"}),
            "posted_at": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

