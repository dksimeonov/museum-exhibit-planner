from django.contrib import admin
from .models import Exhibit, ExhibitItem


class ExhibitItemInline(admin.TabularInline):
    model = ExhibitItem
    extra = 1
    autocomplete_fields = ("artifact",)


@admin.register(Exhibit)
class ExhibitAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "start_date", "end_date", "created_at")
    list_filter = ("status",)
    search_fields = ("title", "theme")
    ordering = ("-created_at",)
    filter_horizontal = ("curators",)
    inlines = (ExhibitItemInline,)


@admin.register(ExhibitItem)
class ExhibitItemAdmin(admin.ModelAdmin):
    list_display = ("exhibit", "artifact", "display_order", "item_status", "added_at")
    list_filter = ("item_status",)
    ordering = ("exhibit", "display_order")
