from django.urls import path

from reports.views import ApiRootView, ReportListView, UploadReportView

urlpatterns = [
    path("", ApiRootView.as_view(), name="api-root"),
    path("upload-report/", UploadReportView.as_view(), name="upload-report"),
    path("reports/", ReportListView.as_view(), name="report-list"),
]
