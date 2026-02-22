from django.core.validators import MinLengthValidator
from django.db import models


class Curator(models.Model):
    full_name = models.CharField(
        max_length=120,
        validators=[MinLengthValidator(2)],
        help_text="Enter the curator's full name (e.g., John Doe).",
    )

    email = models.EmailField(
        unique=True,
        null=True,
        blank=True,
        help_text="Optional. Useful for contact and uniqueness checks.",
    )

    speciality = models.CharField(
        max_length=80,
        blank=True,
        help_text="Optional (e.g., Ancient Egypt, Medieval Europe).",
    )

    is_external = models.BooleanField(
        default=False,
        help_text="Mark external guest curators.",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("full_name",)

    def __str__(self):
        return self.full_name

    @property
    def display_email(self):
        return self.email

    @property
    def display_speciality(self):
        return self.speciality or "-"