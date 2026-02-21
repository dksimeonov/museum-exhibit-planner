from django.contrib import admin
from .models import Artifact


@admin.register(Artifact)
class ArtifactAdmin(admin.ModelAdmin):
    list_display = ("title", "curator", "origin", "year_estimated", "is_on_display", "created_at")
    list_filter = ("is_on_display", "origin")
    search_fields = ("title", "origin", "curator__full_name")
    ordering = ("title",)

