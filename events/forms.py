from django import forms
from .models import Event
import datetime


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = "__all__"

    def clean_date(self):
        date = self.cleaned_data["date"]
        if date.year < 1993:
            raise forms.ValidationError("UFC events did not exist before 1993.")
        return date
