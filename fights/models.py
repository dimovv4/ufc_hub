from django.db import models
from fighters.models import Fighter, WeightClass
from events.models import Event

class Fight(models.Model):
    event = models.ForeignKey(Event, related_name="fights", on_delete=models.CASCADE)
    weight_class = models.ForeignKey(WeightClass, on_delete=models.PROTECT)
    is_title_fight = models.BooleanField(default=False)
    method = models.CharField(max_length=50)
    round_ended = models.IntegerField()
    time_ended = models.CharField(max_length=10)
    result_summary = models.TextField()

    fighters = models.ManyToManyField(Fighter, through="FightParticipation")

    def __str__(self):
        return f"{self.event.name} - {self.weight_class.name}"

class FightParticipation(models.Model):
    CORNER_CHOICES = [
        ("Red", "Red"),
        ("Blue", "Blue"),
    ]

    fight = models.ForeignKey(Fight, on_delete=models.CASCADE)
    fighter = models.ForeignKey(Fighter, on_delete=models.CASCADE)
    corner = models.CharField(max_length=10, choices=CORNER_CHOICES)
    is_winner = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.fighter} in {self.fight} ({self.corner})"
