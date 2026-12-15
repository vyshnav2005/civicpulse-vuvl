from django import forms

from .models import Issue


class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = ["title", "description", "category", "location", "reporter_name", "reporter_email", "photo"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "What needs attention?"}),
            "description": forms.Textarea(attrs={"rows": 5, "placeholder": "Describe the issue, nearby landmarks, and urgency."}),
            "location": forms.TextInput(attrs={"placeholder": "Street address or nearest landmark"}),
            "reporter_name": forms.TextInput(attrs={"placeholder": "Optional"}),
            "reporter_email": forms.EmailInput(attrs={"placeholder": "Optional"}),
        }
