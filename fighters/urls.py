from django.urls import path
from . import views

app_name = "fighters"

urlpatterns = [
    path("", views.FighterListView.as_view(), name="fighter_list"),
    path("<int:pk>/", views.FighterDetailView.as_view(), name="fighter_detail"),
    path("create/", views.FighterCreateView.as_view(), name="fighter_create"),
    path("<int:pk>/edit/", views.FighterUpdateView.as_view(), name="fighter_update"),
    path("<int:pk>/delete/", views.FighterDeleteView.as_view(), name="fighter_delete"),
]
