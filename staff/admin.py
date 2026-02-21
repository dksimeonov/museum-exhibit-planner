from django.contrib import admin
from .models import Curator


@admin.register(Curator)
class CuratorAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "speciality", "is_external", "created_at")
    list_filter = ("is_external",)
    search_fields = ("full_name", "email", "speciality")
    ordering = ("full_name",)
