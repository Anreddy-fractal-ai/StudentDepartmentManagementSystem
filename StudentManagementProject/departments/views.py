from rest_framework import viewsets
from .models import Department
from .serializers import DepartmentSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from students.models import Student

from students.serializers import StudentSerializer

from rest_framework.decorators import api_view

from rest_framework.response import Response
class DepartmentViewSet(viewsets.ModelViewSet):

    queryset = Department.objects.all()

    serializer_class = DepartmentSerializer

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter
    ]

    search_fields = [
        'department_name',
        'department_code',
        'hod_name'
    ]

@api_view(['GET'])
def department_students(request, pk):

    students = Student.objects.filter(
        department_id=pk
    )

    serializer = StudentSerializer(
        students,
        many=True
    )

    return Response(serializer.data)