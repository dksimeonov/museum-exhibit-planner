from django import forms

from .models import Artifact


class ArtifactCreateForm(forms.ModelForm):
    class Meta:
        model = Artifact

        fields = ("title", "description", "origin", "year_estimated", "curator", "is_on_display")
        labels = {
            "title": "Title",
            "description": "Description",
            "origin": "Origin / Culture",
            "year_estimated": "Estimated year",
            "curator": "Responsible curator",
            "is_on_display": "Available for exhibit",
        }

        help_texts = {
            "year_estimated": "Use negative numbers for BC (e.g., -450).",
        }

        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "e.g., Bronze Age Dagger"}),
            "origin": forms.TextInput(attrs={"placeholder": "e.g., Thrace, Ancient Greece"}),
            "year_estimated": forms.NumberInput(attrs={"placeholder": "e.g., -450"}),
        }

        error_messages = {
            "title": {
                "required": "Please enter a title for the artifact",
            }
        }

    def clean_year_estimated(self):
        year = self.cleaned_data.get("year_estimated")
        if year is None:
            return year

        if year < -5000 or year > 2026:
            raise forms.ValidationError("Please enter a realistic year between -5000 and 2026.")
        return year

class ArtifactEditForm(ArtifactCreateForm):
    pass


class ArtifactDeleteForm(forms.ModelForm):
    class Meta:
        model = Artifact
        fields = ("title", "curator", "is_on_display")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.disabled = True

    def save(self, commit=True):
        if commit:
            self.instance.delete()
        return self.instance



