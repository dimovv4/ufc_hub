from django import forms
from .models import Fight, FightParticipation
from fighters.models import Fighter


class FightForm(forms.ModelForm):
    red_fighter = forms.ModelChoiceField(
        queryset=Fighter.objects.all(),
        label="Red Corner Fighter",
    )
    blue_fighter = forms.ModelChoiceField(
        queryset=Fighter.objects.all(),
        label="Blue Corner Fighter",
    )
    event_name = forms.CharField(
        label="Event (read-only)",
        required=False,
        disabled=True,
    )
    winner = forms.ChoiceField(
        choices=[("Red", "Red Corner"), ("Blue", "Blue Corner")],
        label="Winner",
    )

    class Meta:
        model = Fight
        fields = [
            "event", "weight_class", "is_title_fight",
            "method", "round_ended", "time_ended", "result_summary",
        ]

    def clean(self):
        cleaned = super().clean()
        red = cleaned.get("red_fighter")
        blue = cleaned.get("blue_fighter")
        if red == blue:
            raise forms.ValidationError("Red and Blue fighters must be different.")
        return cleaned

    def save(self, commit=True):
        fight = super().save(commit=commit)
        red = self.cleaned_data["red_fighter"]
        blue = self.cleaned_data["blue_fighter"]

        FightParticipation.objects.filter(fight=fight).delete()

        winner = self.cleaned_data["winner"]

        FightParticipation.objects.create(
            fight=fight, fighter=red, corner="Red", is_winner=(winner == "Red")
        )
        FightParticipation.objects.create(
            fight=fight, fighter=blue, corner="Blue", is_winner=(winner == "Blue")
        )
        return fight
