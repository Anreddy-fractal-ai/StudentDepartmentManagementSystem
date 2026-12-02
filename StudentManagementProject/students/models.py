from django.db import models
from departments.models import Department
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


def validate_percentage(value):
    if value < 0 or value > 100:
        raise ValidationError(
            "Percentage must be between 0 and 100"
        )


def validate_admission_date(value):
    if value > timezone.now().date():
        raise ValidationError(
            "Admission date cannot be future date"
        )


class Student(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
        ('Graduated', 'Graduated'),
    ]

    roll_number = models.CharField(
        max_length=20,
        unique=True
    )

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    phone_number = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^[0-9]{10}$'
            )
        ]
    )

    date_of_birth = models.DateField()

    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES
    )

    address = models.TextField()

    admission_date = models.DateField(
        validators=[validate_admission_date]
    )

    course_name = models.CharField(
        max_length=100
    )

    percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[validate_percentage]
    )

    student_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Active'
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name='students'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"