"""
URL configuration for coop_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from coop import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from django.urls import path


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('internship/confirm/', views.internship_confirmation, name='internship_confirmation'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('register/', views.register, name='register'),
    path('reports/progress/', views.progress_report, name='progress_report'),
    path('reports/final/', views.final_report, name='final_report'),
    path('jobs/', views.job_posts, name='job_posts'),  # ✅ keep only one
    path('evaluation/', views.supervisor_evaluation, name='supervisor_evaluation'),
    path("password_reset/", 
        auth_views.PasswordResetView.as_view(template_name="coop/password_reset.html"), 
        name="password_reset"),
    path("jobs/<int:job_id>/apply/", views.apply_job, name="apply_job"),
    path("internship_status/", views.internship_status, name="internship_status"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("evaluation-status/", views.evaluation_status, name="evaluation_status"),
    path("progress-status/", views.progress_status, name="progress_status"),
    path("final-report-status/", views.final_report_status, name="final_report_status"),
    path("evaluation-export/", views.evaluation_export, name="evaluation_export"),
    path("certificate/", views.certificate_view, name="certificate"),
    path("send-internship-reminders/", views.send_internship_reminders, name="send_internship_reminders"),
    path("send-evaluation-requests/", views.send_evaluation_requests, name="send_evaluation_requests"),
    path("evaluate-student/<int:student_id>/", views.evaluate_student, name="evaluate_student"),
    path("jobs/create/", views.job_post_create, name="job_post_create"),
    
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

