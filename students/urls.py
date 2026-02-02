from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    grades_view,
    student_detail,
    update_grade_ajax,
    GroupViewSet,
    CategoryViewSet,
    TeacherViewSet,
    StudentViewSet,
    GradeViewSet,
)

router = DefaultRouter()
router.register('groups', GroupViewSet)
router.register('categories', CategoryViewSet)
router.register('teachers', TeacherViewSet)
router.register('students', StudentViewSet)
router.register('grades', GradeViewSet)

urlpatterns = [
    # HTML
    path("", grades_view, name="grades"),
    path("student/<int:student_id>/", student_detail, name="student_detail"),
    path("update-grade/", update_grade_ajax, name="update_grade_ajax"),

    # API
    path("api/", include(router.urls)),
]
