from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    DepartmentViewSet,
    department_students
)

router = DefaultRouter()

router.register(
    '',
    DepartmentViewSet
)

urlpatterns = router.urls + [

    path(
        '<int:pk>/students/',
        department_students,
        name='department-students'
    ),
]