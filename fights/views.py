from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView
from .models import Fight
from .forms import FightForm


class FightListView(ListView):
    model = Fight
    template_name = "fights/fight_list.html"
    context_object_name = "fights"
    ordering = ["-id"]


class FightDetailView(DetailView):
    model = Fight
    template_name = "fights/fight_detail.html"
    context_object_name = "fight"


class FightCreateView(CreateView):
    model = Fight
    form_class = FightForm
    template_name = "fights/fight_form.html"
    success_url = reverse_lazy("fights:fight_list")
