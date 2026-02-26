from django.shortcuts import render
from fighters.models import Fighter
from events.models import Event
from fights.models import Fight

def home(request):
    top_fighters = Fighter.objects.order_by("-wins")[:4]
    upcoming_events = Event.objects.order_by("date")[:4]
    recent_fights = Fight.objects.order_by("-id")[:4]
    return render(request, "core/templates/core/home.html", {
        "top_fighters": top_fighters,
        "upcoming_events": upcoming_events,
        "recent_fights": recent_fights,
    })

def about(request):
    return render(request, "core/templates/core/about.html")
