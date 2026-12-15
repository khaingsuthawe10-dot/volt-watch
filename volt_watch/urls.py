from django.contrib import admin
from django.urls import path
from monitor import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.dashboard, name="dashboard"),
    path("api/ingest/", views.ingest_data, name="ingest"),
    path("api/data/", views.get_latest_data, name="data"),
]
