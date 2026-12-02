from django.shortcuts import render


def dashboard(request):
    return render(
        request,
        'dashboard.html'
    )


def department_list(request):
    return render(
        request,
        'departments.html'
    )


def add_department(request):
    return render(
        request,
        'add_department.html'
    )


def student_list(request):
    return render(
        request,
        'students.html'
    )


def add_student(request):
    return render(
        request,
        'add_student.html'
    )
