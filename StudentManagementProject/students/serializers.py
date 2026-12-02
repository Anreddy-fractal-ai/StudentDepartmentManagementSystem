from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):

    department_name = serializers.CharField(
        source='department.department_name',
        read_only=True
    )

    class Meta:
        model = Student
        fields = '__all__'
