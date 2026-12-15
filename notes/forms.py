from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["title", "content"]

    def clean_content(self):
        value = self.cleaned_data["content"]
        count = len(value)
        if len(value) > 250:
            raise forms.ValidationError("250 Character limit reached!")
        return value
