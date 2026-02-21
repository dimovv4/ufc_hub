from django.urls import path
from . import views

app_name = "fights"

urlpatterns = [
    path("", views.FightListView.as_view(), name="fight_list"),
    path("<int:pk>/", views.FightDetailView.as_view(), name="fight_detail"),
    path("create/", views.FightCreateView.as_view(), name="fight_create"),
]
