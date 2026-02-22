from django import forms
from .models import Exhibit


class ExhibitCreateForm(forms.ModelForm):
    class Meta:
        model = Exhibit

        fields = ("title", "theme", "description", "status", "start_date", "end_date", "curators")

        labels = {
            "title": "Title",
            "theme": "Theme keyword",
            "description": "Description",
            "status": "Status",
            "start_date": "Start date",
            "end_date": "End date",
            "curators": "Responsible curators",
        }

        help_texts = {
            "theme": "Example: mythology, trade, ritual (optional).",
        }

        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "e.g., Echoes of the Bronze Age"}),
            "theme": forms.TextInput(attrs={"placeholder": "e.g., ritual"}),
            "description": forms.Textarea(attrs={"rows": 4, "placeholder": "Short public description"}),
        }

        error_messages = {
            "title": {"required": "Please enter a title for the exhibit."},
        }

    def clean(self):
        cleaned = super().clean()
        start = cleaned.get("start_date")
        end = cleaned.get("end_date")

        if start and end and start > end:
            self.add_error("end_date", "End date cannot be before start date.")
        return cleaned


class ExhibitEditForm(ExhibitCreateForm):
        """ Same fields, separate class for clarity in views."""
        pass


class ExhibitDeleteForm(forms.ModelForm):
    class Meta:
        model = Exhibit
        fields = ("title", "status", "start_date", "end_date")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.disabled = True

