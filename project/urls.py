from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from django.contrib.auth import views as auth_views

schema_view = get_schema_view(
    openapi.Info(
        title="Student Grade API",
        default_version='v1',
        description="Students, Grades, Attendance API",
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    path("admin/", admin.site.urls),

    # HTML
    path("", include("students.urls")),

    # LOGIN
    path("login/", auth_views.LoginView.as_view(
        template_name="registration/login.html"
    ), name="login"),

    path("accounts/", include("django.contrib.auth.urls")),

    # Swagger
    path("swagger/", schema_view.with_ui("swagger", cache_timeout=0)),
]
