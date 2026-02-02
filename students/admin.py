from django.contrib import admin
from .models import (
    Student,
    Teacher,
    Group,
    Category,
    Grade
)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'student_id', 'group', 'category')
    list_filter = ('group', 'category')
    search_fields = ('name', 'student_id')


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('full_name',)
    search_fields = ('full_name',)


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = (
        'student',
        'teacher',
        'sabak',
        'dz',
        'joktoo',
        'created_at'
    )
    list_filter = ('teacher', 'joktoo', 'created_at')
    search_fields = ('student__name',)