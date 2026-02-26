from django import forms
from .models import Fighter


class FighterForm(forms.ModelForm):
    class Meta:
        model = Fighter
        fields = [
            "first_name", "last_name", "nickname", "country", "stance",
            "height_cm", "reach_cm", "wins", "losses", "draws", "weight_class",
        ]
        labels = {
            "first_name": "First Name",
            "last_name": "Last Name",
        }
        help_texts = {
            "reach_cm": "Reach should be realistic compared to height.",
        }
        widgets = {
            "nickname": forms.TextInput(attrs={"placeholder": "The Notorious"}),
        }

    def clean(self):
        cleaned = super().clean()
        height = cleaned.get("height_cm")
        reach = cleaned.get("reach_cm")
        if height and reach and reach > height + 30:
            raise forms.ValidationError("Reach is unrealistically high for this height.")
        return cleaned
