from django.urls import path
from .views import (
    dashboard,
    department_list,
    add_department,
    student_list,
    add_student,
)

urlpatterns = [

    path(
        '',
        dashboard,
        name='dashboard'
    ),

    path(
        'departments/',
        department_list,
        name='departments'
    ),

    path(
        'department/add/',
        add_department,
        name='add_department'
    ),
    path(
        'students/',
        student_list,
        name='students'
    ),
    path(
        'student/add/',
        add_student,
        name='add_student'
    ),
]