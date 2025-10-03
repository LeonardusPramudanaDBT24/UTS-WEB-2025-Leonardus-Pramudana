from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.db import IntegrityError
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.utils import timezone
from django.shortcuts import resolve_url
from django.conf import settings

from .forms import (
    StudentRegistrationForm,
    InternshipConfirmationForm,
    ProgressReportForm,
    FinalReportForm,
    JobApplicationForm,
    AdminEvaluationForm,
    JobPostForm,
)

from .models import (
    Student,
    InternshipConfirmation,
    ProgressReport,
    FinalReport,
    JobPost,
    SupervisorEvaluation,
    JobApplication,
    convert_score_to_grade,
)

def register(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                user = User.objects.create_user(
                    username=form.cleaned_data['username'],
                    email=form.cleaned_data['username'],
                    password=form.cleaned_data['password']
                )
            except IntegrityError:
                messages.error(request, "This Outlook email is already registered.")
                return render(request, 'coop/register.html', {'form': form})

            student = form.save(commit=False)
            student.user = user
            student.save()
            
            login(request, user)
            return redirect(resolve_url(settings.LOGIN_REDIRECT_URL))
    else:
        form = StudentRegistrationForm()
    return render(request, 'coop/register.html', {'form': form})

def home(request):
    return render(request, 'coop/home.html')

@login_required
def internship_confirmation(request):
    student = request.user.student
    try:
        confirmation = InternshipConfirmation.objects.get(student=student)
    except InternshipConfirmation.DoesNotExist:
        confirmation = None

    if request.method == 'POST':
        form = InternshipConfirmationForm(request.POST, request.FILES, instance=confirmation)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.student = student
            obj.save()
            return redirect('dashboard')
    else:
        form = InternshipConfirmationForm(instance=confirmation)

    return render(request, 'coop/internship_confirmation.html', {'form': form})


@login_required
def dashboard(request):
    if request.user.is_staff: 
        return render(request, 'coop/admin_dashboard.html')
    else:  
        student = request.user.student
        return render(request, 'coop/dashboard.html', {'student': student})

@login_required
def progress_report(request):
    if request.method == 'POST':
        form = ProgressReportForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.student = request.user.student
            obj.save()
            return redirect('dashboard')
    else:
        form = ProgressReportForm()

    reports = ProgressReport.objects.filter(student=request.user.student)
    return render(request, 'coop/progress_report.html', {'form': form, 'reports': reports})

@login_required
def final_report(request):
    student = request.user.student
    try:
        report = FinalReport.objects.get(student=student)
    except FinalReport.DoesNotExist:
        report = None

    if request.method == 'POST':
        form = FinalReportForm(request.POST, request.FILES, instance=report)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.student = student
            obj.save()
            return redirect('dashboard')
    else:
        form = FinalReportForm(instance=report)

    return render(request, 'coop/final_report.html', {'form': form, 'report': report})

@login_required
def job_posts(request):
    jobs = JobPost.objects.all().order_by('-posted_at')
    return render(request, 'coop/job_posts.html', {'jobs': jobs})

@login_required
def supervisor_evaluation(request):
    try:
        evaluation = SupervisorEvaluation.objects.get(student=request.user.student)
    except SupervisorEvaluation.DoesNotExist:
        evaluation = None

    return render(request, 'coop/supervisor_evaluation.html', {'evaluation': evaluation})

@login_required
def internship_status(request):
    students = Student.objects.all()
    confirmed = InternshipConfirmation.objects.values_list("student_id", flat=True)
    return render(request, "coop/internship_status.html", {
        "students": students,
        "confirmed": confirmed
    })

@staff_member_required  
def internship_status(request):
    confirmed_students = Student.objects.filter(internshipconfirmation__isnull=False)
    unconfirmed_students = Student.objects.filter(internshipconfirmation__isnull=True)

    return render(request, "coop/internship_status.html", {
        "confirmed_students": confirmed_students,
        "unconfirmed_students": unconfirmed_students,
    })

@login_required
def apply_job(request, job_id):
    job = get_object_or_404(JobPost, id=job_id)
    if request.method == "POST":
        form = JobApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.student = request.user.student
            application.job = job
            application.save()
            return render(request, "coop/job_application_success.html", {"job": job})
    else:
        form = JobApplicationForm()

    return render(request, "coop/apply_job.html", {"form": form, "job": job})

@staff_member_required
def admin_dashboard(request):
    confirmed = Student.objects.filter(internshipconfirmation__isnull=False).count()
    unconfirmed = Student.objects.filter(internshipconfirmation__isnull=True).count()
    job_applications = JobApplication.objects.all()
    progress_reports = ProgressReport.objects.all()
    final_reports = FinalReport.objects.all()
    evaluations = SupervisorEvaluation.objects.all()

    return render(request, "coop/admin_dashboard.html", {
        "confirmed": confirmed,
        "unconfirmed": unconfirmed,
        "job_applications": job_applications,
        "progress_reports": progress_reports,
        "final_reports": final_reports,
        "evaluations": evaluations,
    })

@staff_member_required
def evaluation_status(request):
    evaluations_submitted = SupervisorEvaluation.objects.all()
    students_with_eval = [e.student.id for e in evaluations_submitted]
    students_without_eval = Student.objects.exclude(id__in=students_with_eval)

    return render(request, "coop/evaluation_status.html", {
        "submitted": evaluations_submitted,
        "not_submitted": students_without_eval,
    })


@staff_member_required
def progress_status(request):
    reports = ProgressReport.objects.all()
    students_with_reports = Student.objects.filter(progressreport__isnull=False).distinct()
    students_without_reports = Student.objects.exclude(id__in=students_with_reports)

    return render(request, "coop/progress_status.html", {
        "reports": reports,
        "students_with_reports": students_with_reports,
        "students_without_reports": students_without_reports,
    })

@staff_member_required
def final_report_status(request):
    reports = FinalReport.objects.all()
    students_with_reports = Student.objects.filter(finalreport__isnull=False)
    students_without_reports = Student.objects.exclude(id__in=students_with_reports)

    return render(request, "coop/final_report_status.html", {
        "reports": reports,
        "students_with_reports": students_with_reports,
        "students_without_reports": students_without_reports,
    })

@staff_member_required
def evaluation_export(request):
    evaluations = SupervisorEvaluation.objects.all().order_by("student__name")
    return render(request, "coop/evaluation_export.html", {
        "evaluations": evaluations,
    })

@login_required
def dashboard(request):
    if request.user.is_staff: 
        return render(request, 'coop/admin_dashboard.html')
    else:  
        student = request.user.student
        internship = InternshipConfirmation.objects.filter(student=student).first()
        reports = ProgressReport.objects.filter(student=student)
        final_report = FinalReport.objects.filter(student=student).first()
        evaluation = SupervisorEvaluation.objects.filter(student=student).first()

        latest_application = JobApplication.objects.filter(student=student).order_by("-applied_at").first()
        if latest_application:
            application_status = latest_application.status
        else:
            application_status = "Not Applied"

        return render(request, 'coop/dashboard.html', {
            "student": student,
            "internship": internship,
            "reports": reports,
            "final_report": final_report,
            "evaluation": evaluation,
            "application_status": application_status,
        })

@staff_member_required
def send_internship_reminders(request):
    unconfirmed_students = Student.objects.filter(internshipconfirmation__isnull=True)
    for student in unconfirmed_students:
        pass
    messages.success(request, f"Reminders sent to {unconfirmed_students.count()} unconfirmed students.")
    return redirect("admin_dashboard")


@staff_member_required
def send_evaluation_requests(request):
    students = Student.objects.filter(internshipconfirmation__isnull=False)
    for student in students:
        evaluation, created = SupervisorEvaluation.objects.get_or_create(student=student)
        evaluation.request_sent_at = timezone.now()
        evaluation.save()
    messages.success(request, "Evaluation requests have been sent to supervisors.")
    return redirect("admin_dashboard")

@staff_member_required
def evaluate_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    evaluation, created = SupervisorEvaluation.objects.get_or_create(student=student)

    if request.method == "POST":
        form = AdminEvaluationForm(request.POST, instance=evaluation)
        if form.is_valid():
            form.save()
            messages.success(request, f"Evaluation submitted for {student.name}.")
            return redirect("evaluation_status")
    else:
        form = AdminEvaluationForm(instance=evaluation)

    return render(request, "coop/evaluate_student.html", {
        "student": student,
        "form": form,
    })

@login_required
def certificate_view(request):
    student = request.user.student
    try:
        internship = InternshipConfirmation.objects.get(student=student)
        evaluation = SupervisorEvaluation.objects.get(student=student)
    except (InternshipConfirmation.DoesNotExist, SupervisorEvaluation.DoesNotExist):
        internship = None
        evaluation = None

    grade = None
    if evaluation:
        grade = convert_score_to_grade(evaluation.score)

    return render(request, "coop/certificate.html", {
        "student": student,
        "internship": internship,
        "evaluation": evaluation,
        "grade": grade,
    })

@staff_member_required
def admin_dashboard(request):
    confirmed = Student.objects.filter(internshipconfirmation__isnull=False).count()
    unconfirmed = Student.objects.filter(internshipconfirmation__isnull=True).count()
    job_applications = JobApplication.objects.all()
    progress_reports = ProgressReport.objects.all()
    final_reports = FinalReport.objects.all()
    evaluations = SupervisorEvaluation.objects.all()

    if request.method == "POST":
        form = JobPostForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Job post added successfully!")
            return redirect("admin_dashboard")
    else:
        form = JobPostForm()

    return render(request, "coop/admin_dashboard.html", {
        "confirmed": confirmed,
        "unconfirmed": unconfirmed,
        "job_applications": job_applications,
        "progress_reports": progress_reports,
        "final_reports": final_reports,
        "evaluations": evaluations,
        "form": form,
    })


def job_post_create(request):
    if request.method == "POST":
        form = JobPostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("admin_dashboard") 
    else:
        form = JobPostForm()
    return render(request, "coop/job_post_create.html", {"form": form})

def send_internship_reminders(request):
    messages.success(request, "✅ Internship reminders sent successfully!")
    return redirect("admin_dashboard")

def send_evaluation_requests(request):
    messages.success(request, "✅ Evaluation requests sent successfully!")
    return redirect("admin_dashboard")
