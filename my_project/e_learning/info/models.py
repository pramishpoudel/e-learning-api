from django.db import models
from django.contrib.auth.models import AbstractUser                                                                                                                                 
from django.core.exceptions import ValidationError
class UserInfo(AbstractUser):
    phone_number = models.CharField(
        max_length=15,
        unique=True,
        blank=True,
        null=True
    )

    address = models.CharField(
        max_length=255,
        blank=True,
        null=True   # IMPORTANT FIX
    )

    role = models.CharField(
        max_length=20,
        choices=[
            ("student", "Student"),
            ("instructor", "Instructor"),
            ("admin", "Admin"),
        ]
    )

    REQUIRED_FIELDS = ['email']

    def clean(self):
        super().clean()

        # Only enforce for normal users (NOT admin/superuser)
        if self.role != "admin":
            if not self.phone_number:
                raise ValidationError({
                    "phone_number": "Phone number is required for non-admin users."
                })