from django.core.validators import MinLengthValidator
from django.db import models

from staff.models import Curator


class Artifact(models.Model):
    title = models.CharField(
        max_length = 150,
        validators = [MinLengthValidator(2)],
        help_text = "Short descriptive title of the artifact.",
    )

    description = models.TextField(
        blank = True,
        help_text = "Optional longer description of the artifact.",
    )

    origin =models.CharField(
        max_length = 120,
        blank = True,
        help_text = "Place or culture of origin (e.g., Ancient Greece).",
    )

    year_estimated = models.IntegerField(
        null = True,
        blank = True,
        help_text = "Approximate year of creation (can be negative for BC).",
    )

    curator = models.ForeignKey(
        Curator,
        on_delete = models.PROTECT,
        related_name = "artifacts",
        help_text = "Responsible curator for this artifact."
    )

    is_on_display = models.BooleanField(
        default = True,
        help_text = "Whether the artifact is currently available for exhibits.",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('title',)
        indexes = [
            models.Index(fields = ('title',)),
        ]

    def __str__(self):
        return self.title

    def short_description(self):
        if self.description:
            return self.description[:50] + "..." if len(self.description) > 50 else self.description
        return "-"






