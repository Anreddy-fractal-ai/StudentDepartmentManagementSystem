from django.db import models
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


def validate_established_date(value):
    if value > timezone.now().date():
        raise ValidationError(
            "Established date cannot be future date."
        )


class Department(models.Model):

    department_name = models.CharField(
        max_length=100,
        unique=True
    )

    department_code = models.CharField(
        max_length=20,
        unique=True
    )

    description = models.TextField()

    hod_name = models.CharField(
        max_length=100
    )

    email = models.EmailField(
        unique=True
    )

    contact_number = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^[0-9]{10}$',
                message='Enter valid 10 digit phone number'
            )
        ]
    )

    established_date = models.DateField(
        validators=[validate_established_date]
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.department_name