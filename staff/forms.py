from django import forms

from .models import Curator


class CuratorCreateForm(forms.ModelForm):
    class Meta:
        model = Curator
        fields = ("full_name", "email", "speciality", "is_external")
        labels = {
            "full_name": "Full Name",
            "email": "Email (optional)",
            "speciality": "Speciality",
            "is_external": "External curator",
        }

        help_texts = {
            "full_name": "Use real names to avoid duplicates.",
            "email": "If provided, it must be unique.",
            "speciality": "Example: 'Ancient Egypt', 'Medieval Art'.",
        }

        widgets = {
            "full_name": forms.TextInput(attrs = {"placeholder": "e.g., John Doe"}),
            "email": forms.EmailInput(attrs = {"placeholder": "e.g., johndoe@museum.org"}),
            "speciality": forms.TextInput(attrs = {"placeholder": "e.g., Ancient Greece"}),
        }

    def clean_full_name(self):
        name = self.cleaned_data["full_name"].strip()

        if len(name.split()) < 2:
            raise forms.ValidationError("Please enter first and last name.")
        return name


class CuratorEditForm(CuratorCreateForm):
    """ Same fields/UX, different class to keep views clean."""
    pass


class CuratorDeleteForm(forms.ModelForm):
    class Meta:
        model = Curator
        fields = ("full_name", "email", "speciality", "is_external")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.disabled = True