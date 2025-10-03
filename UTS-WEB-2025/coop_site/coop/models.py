from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('N', 'Rather not say'),
    ]
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    NIM = models.CharField(max_length=20)
    major = models.CharField(max_length=100)
    year = models.IntegerField()
    WhatsApp = models.CharField(max_length=20, blank=True)
    Proof_of_counselling_with_mentor = models.FileField(upload_to='counselling_with_mentor/', blank=True, null=True)
    Proof_of_SPTJM = models.FileField(upload_to='SPTJM/', blank=True, null=True)
    CV = models.FileField(upload_to='cv/', blank=True, null=True)
    portfolio = models.FileField(upload_to='portfolio/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} ({self.NIM})"

class Company(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    field = models.CharField(max_length=100)
    supervisor_name = models.CharField(max_length=100)
    supervisor_email = models.EmailField()

    def __str__(self):
        return self.name

class InternshipConfirmation(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    period = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    company_name = models.CharField(max_length=200)
    company_address = models.TextField()
    business_field = models.CharField(max_length=100)
    supervisor_name = models.CharField(max_length=100)
    supervisor_email = models.EmailField()
    supervisor_contact = models.CharField(max_length=20, blank=True, null=True)
    acceptance_letter = models.FileField(upload_to='acceptance_letters/')
    reminder_sent_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.student.user.username} - {self.company_name}"

class ProgressReport(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    month = models.CharField(max_length=20)
    company_profile = models.TextField()
    jobdesk = models.TextField()
    work_environment = models.TextField()
    learned_from_uni = models.TextField()
    missing_in_uni = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.user.username} - {self.month}"

class FinalReport(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    report_file = models.FileField(upload_to='final_reports/')
    reflection = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Final Report - {self.student.user.username}"

from django.db import models

class JobPost(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    description = models.TextField()

    company_profile = models.TextField(blank=True, null=True) 
    jobdesk = models.TextField(blank=True, null=True)   
    work_environment = models.TextField(blank=True, null=True)
    useful_from_university = models.TextField(blank=True, null=True) 
    useful_for_company = models.TextField(blank=True, null=True)     
    
    posted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} at {self.company}"


class SupervisorEvaluation(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    supervisor_name = models.CharField(max_length=200)
    comments = models.TextField(blank=True)
    score = models.IntegerField(null=True, blank=True)
    submitted = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)
    request_sent_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"Evaluation for {self.student.user.username}"

class JobApplication(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("accepted", "Accepted"),
        ("rejected", "Rejected"),
    ]
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    job = models.ForeignKey(JobPost, on_delete=models.CASCADE)
    cover_letter = models.TextField(blank=True)
    applied_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")

    def __str__(self):
        return f"{self.student.user.username} applied to {self.job.title} ({self.status})"

def convert_score_to_grade(score):
    if score is None:
        return "-"
    if score >= 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 55:
        return "C"
    elif score >= 40:
        return "D"
    else:
        return "E"
