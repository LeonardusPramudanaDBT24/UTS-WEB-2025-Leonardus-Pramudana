from django.contrib import admin
from .models import Student, InternshipConfirmation
from .models import Student, InternshipConfirmation, ProgressReport
from .models import FinalReport
from .models import JobPost
from .models import SupervisorEvaluation
from .models import JobApplication

admin.site.register(Student)
admin.site.register(InternshipConfirmation)

@admin.register(ProgressReport)
class ProgressReportAdmin(admin.ModelAdmin):
    list_display = ('student', 'month', 'submitted_at')
    list_filter = ('month',)
    search_fields = ('student__user__username', 'student__user__email')

@admin.register(FinalReport)
class FinalReportAdmin(admin.ModelAdmin):
    list_display = ('student', 'submitted_at')

@admin.register(JobPost)
class JobPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'posted_at')
    search_fields = ('title', 'company')

@admin.register(SupervisorEvaluation)
class SupervisorEvaluationAdmin(admin.ModelAdmin):
    list_display = ('student', 'supervisor_name', 'score', 'submitted_at')
    search_fields = ('student__user__username', 'supervisor_name')

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ("student", "job", "applied_at")
    list_filter = ("job",)
    search_fields = ("student__name", "job__title", "job__company")

class JobApplicationInline(admin.TabularInline):
    model = JobApplication
    extra = 0
    readonly_fields = ("student", "cover_letter", "applied_at")

