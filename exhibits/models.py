from django.core.validators import MinLengthValidator
from django.db import models

from artifacts.models import Artifact
from staff.models import Curator

class Exhibit(models.Model):
    STATUS_DRAFT = "draft"
    STATUS_OPEN = "open"
    STATUS_CLOSED = "closed"

    STATUS_CHOICES = (
        (STATUS_DRAFT, "Draft"),
        (STATUS_OPEN, "Open"),
        (STATUS_CLOSED, "Closed"),
    )

    title = models.CharField(
        max_length = 120,
        validators = [MinLengthValidator(3)],
        help_text = "Exhibit title (e.g., 'Echoes of the Bronze Age').",
    )

    theme = models.CharField(
        max_length = 80,
        blank = True,
        help_text = "Optional theme keyword (e.g., 'mythology', 'trade', 'ritual').",
    )

    description = models.TextField(
        blank = True,
        help_text = "Short public description of the exhibit.",
    )

    status = models.CharField(
        max_length = 10,
        choices = STATUS_CHOICES,
        default = STATUS_DRAFT,
    )

    start_date = models.DateField(
        null = True,
        blank = True,
        help_text = "Optional planned start date.",
    )

    end_date = models.DateField(
        null = True,
        blank = True,
        help_text = "Optional planned end date.",
    )

    curators = models.ManyToManyField(
        Curator,
        related_name = "exhibits",
        blank = True,
        help_text = "Curators responsible for this exhibit.",
    )

    artifacts = models.ManyToManyField(
        Artifact,
        through = "ExhibitItem",
        related_name = "exhibits",
        blank = True,
    )

    created_at = models.DateTimeField(auto_now_add = True)

    class Meta:
        ordering = ("-created_at", "title")

    def __str__(self):
        return self.title

    def is_active_today(self):
        if self.status != self.STATUS_OPEN:
            return False

        if not self.start_date and not self.end_date:
            return True
        from datetime import date
        today = date.today()
        if self.start_date and today < self.start_date:
            return False
        if self.end_date and today > self.end_date:
            return False
        return True


class ExhibitItem(models.Model):
    ITEM_PLANNED = "planned"
    ITEM_INSTALLED = "installed"
    ITEM_RETURNED = "returned"

    ITEM_STATUS_CHOICES = (
        (ITEM_PLANNED, "Planned"),
        (ITEM_INSTALLED, "Installed"),
        (ITEM_RETURNED, "Returned"),
    )

    exhibit = models.ForeignKey(
        Exhibit,
        on_delete = models.CASCADE,
        related_name = "items",
    )

    artifact = models.ForeignKey(
        Artifact,
        on_delete = models.PROTECT,
        related_name = "exhibit_items",
    )

    label_text = models.CharField(
        max_length = 180,
        blank = True,
        help_text = "Short label shown next to the artifact (optional).",
    )

    display_order = models.IntegerField(
        default = 1,
        help_text = "Order in the exhibit path (1, 2, 3...).",
    )

    item_status = models.CharField(
        max_length = 10,
        choices = ITEM_STATUS_CHOICES,
        default = ITEM_PLANNED,
    )

    added_at = models.DateTimeField(auto_now_add = True)

    class Meta:
        ordering = ("display_order", "id")
        constraints = [
            models.UniqueConstraint(
                fields = ("exhibit", "artifact"),
                name = "unique_artifact_per_exhibit"
            )
        ]

    def __str__(self):
        return f"{self.exhibit.title} -> {self.artifact.title}"




