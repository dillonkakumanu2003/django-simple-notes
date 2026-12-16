# from django import forms
# from .models import Note


# class NoteForm(forms.ModelForm):
#     class Meta:
#         model = Note
#         fields = ["title", "content"]

#     def clean_content(self):
#         value = self.cleaned_data["content"]
#         count = len(value)
#         if len(value) > 250:
#             raise forms.ValidationError("250 Character limit reached!")
#         return value

from django import forms
from .models import Note


class NoteForm(forms.ModelForm):

    class Meta:
        model = Note
        fields = ["title", "content"]

        widgets = {
            "title": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Enter note title"}
            ),
            "content": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                    "maxlength": 250,
                    "placeholder": "Write your note here...",
                }
            ),
        }
