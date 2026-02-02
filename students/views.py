from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from rest_framework.viewsets import ModelViewSet

from .models import Student, Teacher, Group, Category, Grade
from .serializers import (
    StudentSerializer,
    TeacherSerializer,
    GroupSerializer,
    CategorySerializer,
    GradeSerializer
)

# ================= API (SWAGGER ҮЧҮН) =================
class GroupViewSet(ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer

class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class TeacherViewSet(ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class GradeViewSet(ModelViewSet):
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer


# ================= HTML =================
def grades_view(request):
    """
    127.0.0.1:8000 → журнал ачылат (общий)
    Кирүү → мугалим тандайт → login → анан ошол мугалимдин группалары + студенттери
    """

    # жалпы мугалимдер list (модалда чыгат)
    teachers = Teacher.objects.all()

    teacher_id = request.GET.get("teacher")
    group_id = request.GET.get("group")

    # Эгер мугалим тандалды, бирок login жок → login'ге жиберебиз
    if teacher_id and not request.user.is_authenticated:
        next_url = f"/?teacher={teacher_id}"
        return redirect(f"/login/?next={next_url}")

    grades = Grade.objects.select_related("student", "teacher", "student__group")

    # логин болгондо мугалимдин гана маалыматтары
    selected_teacher = None
    teacher_groups = Group.objects.none()

    if request.user.is_authenticated:
        # мугалим тандалган болсо ошол мугалим
        if teacher_id:
            selected_teacher = get_object_or_404(Teacher, id=teacher_id)
        else:
            # эгер query жок болсо → user мугалим болсо автоматтык ошол
            if hasattr(request.user, "teacher_profile"):
                selected_teacher = request.user.teacher_profile

        if selected_teacher:
            # мугалимдин баалары гана
            grades = grades.filter(teacher=selected_teacher)

            # мугалимге тиешелүү группалар (Grade аркылуу табабыз)
            teacher_groups = Group.objects.filter(
                student__grade__teacher=selected_teacher
            ).distinct()

            # группа тандалса → ошол группанын студенттери гана
            if group_id:
                grades = grades.filter(student__group_id=group_id)

    return render(request, "students/grades.html", {
        "grades": grades,
        "teachers": teachers,
        "selected_teacher": selected_teacher,
        "teacher_groups": teacher_groups,
        "selected_group_id": group_id
    })


@login_required
def student_detail(request, student_id):
    """
    Студентти басса → бардык баалары датасы менен ачылат
    """
    student = get_object_or_404(Student, id=student_id)

    teacher = None
    if hasattr(request.user, "teacher_profile"):
        teacher = request.user.teacher_profile

    # мугалим болсо → ошол мугалимдин гана баалары
    grades = Grade.objects.filter(student=student).select_related("teacher").order_by("-created_at")
    if teacher:
        grades = grades.filter(teacher=teacher)

    return render(request, "students/student_detail.html", {
        "student": student,
        "grades": grades
    })


@require_POST
@login_required
def update_grade_ajax(request):
    """
    AJAX менен бааларды өзгөртүү (refresh жок)
    """
    grade_id = request.POST.get("grade_id")
    field = request.POST.get("field")
    value = request.POST.get("value")

    grade = get_object_or_404(Grade, id=grade_id)

    # мугалим өзүнүн гана баасын өзгөртөт
    if hasattr(request.user, "teacher_profile"):
        teacher = request.user.teacher_profile
        if grade.teacher != teacher:
            return JsonResponse({"status": "error", "message": "Сизге уруксат жок!"}, status=403)

    # кайсы field өзгөрөт
    if field in ["dz", "sabak"]:
        setattr(grade, field, int(value))
    elif field == "joktoo":
        grade.joktoo = True if value == "true" else False
    else:
        return JsonResponse({"status": "error", "message": "Туура эмес field"}, status=400)

    grade.save()
    return JsonResponse({"status": "ok"})
