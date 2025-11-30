from django.urls import path
from .views import JobCreateView, ResumeUploadView, ScreeningResultView

urlpatterns = [
    path("", JobCreateView.as_view(), name="job-create"),
    path("job/<int:job_id>/upload/", ResumeUploadView.as_view(), name="resume-upload"),
    path("job/<int:job_id>/results/", ScreeningResultView.as_view(), name="results"),
]
