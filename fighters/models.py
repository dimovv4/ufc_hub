from django.db import models

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class WeightClass(models.Model):
    name = models.CharField(max_length=50)
    limit_kg = models.IntegerField()

    def __str__(self):
        return f"{self.name} ({self.limit_kg} kg)"

class Fighter(TimeStampedModel):
    STANCE_CHOICES = [
        ("Orthodox", "Orthodox"),
        ("Southpaw", "Southpaw"),
        ("Switch", "Switch"),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    nickname = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=50)
    stance = models.CharField(max_length=20, choices=STANCE_CHOICES)
    height_cm = models.IntegerField()
    reach_cm = models.IntegerField()
    wins = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)
    draws = models.IntegerField(default=0)
    weight_class = models.ForeignKey(WeightClass, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def record(self):
        return f"{self.wins}-{self.losses}-{self.draws}"
