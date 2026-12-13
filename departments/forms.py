import re

from django import forms

from .models import Department


class DepartmentForm(forms.ModelForm):
    """One form used for BOTH adding and editing a department.
    Django builds the fields from the Department model; we add extra checks below."""

    class Meta:
        model = Department
        # ID and the two dates are filled in automatically, so they are not on the form
        fields = ["name", "description", "contact_email", "contact_phone"]
        labels = {
            "name": "Department name",
            "description": "Description",
            "contact_email": "Contact email",
            "contact_phone": "Contact phone",
        }
        help_texts = {
            "description": "Optional. A short summary of what the department does.",
            "contact_phone": "Digits only, may start with + (e.g. +2348012345678 or 08012345678).",
        }
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "e.g. Computer Science"}),
            "description": forms.Textarea(attrs={"rows": 4}),
            "contact_email": forms.EmailInput(attrs={"placeholder": "e.g. cs@school.edu.ng"}),
            "contact_phone": forms.TextInput(attrs={"placeholder": "e.g. 08012345678", "inputmode": "tel"}),
        }

    def clean_name(self):
        """Stop duplicate names, even if the capital letters differ ("science" vs "Science")."""
        name = self.cleaned_data["name"].strip()
        duplicates = Department.objects.filter(name__iexact=name)
        if self.instance.pk:  # when editing, don't compare the department with itself
            duplicates = duplicates.exclude(pk=self.instance.pk)
        if duplicates.exists():
            raise forms.ValidationError("A department with this name already exists.")
        return name

    def clean_contact_phone(self):
        """Allow an optional + at the start, then 7 to 15 digits. Spaces and dashes are removed."""
        phone = self.cleaned_data["contact_phone"].strip()
        phone = phone.replace(" ", "").replace("-", "")
        if not re.fullmatch(r"\+?\d{7,15}", phone):
            raise forms.ValidationError("Enter a valid phone number: 7 to 15 digits, optionally starting with +.")
        return phone
