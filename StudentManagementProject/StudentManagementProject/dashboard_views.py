from django.http import JsonResponse



from departments.models import Department



from students.models import Student





def dashboard_summary(request):



    data = {



        "total_departments":

        Department.objects.count(),



        "total_students":

        Student.objects.count(),



        "active_students":

        Student.objects.filter(

            student_status="Active"

        ).count(),



        "inactive_students":

        Student.objects.filter(

            student_status="Inactive"

        ).count(),



        "graduated_students":

        Student.objects.filter(

            student_status="Graduated"

        ).count()

    }



    return JsonResponse(data)
