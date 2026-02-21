from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Fighter
from .forms import FighterForm


class FighterListView(ListView):
    model = Fighter
    template_name = "fighters/fighter_list.html"
    context_object_name = "fighters"


class FighterDetailView(DetailView):
    model = Fighter
    template_name = "fighters/fighter_detail.html"
    context_object_name = "fighter"


class FighterCreateView(CreateView):
    model = Fighter
    form_class = FighterForm
    template_name = "fighters/fighter_form.html"
    success_url = reverse_lazy("fighters:fighter_list")


class FighterUpdateView(UpdateView):
    model = Fighter
    form_class = FighterForm
    template_name = "fighters/fighter_form.html"
    success_url = reverse_lazy("fighters:fighter_list")


class FighterDeleteView(DeleteView):
    model = Fighter
    template_name = "fighters/fighter_confirm_delete.html"
    success_url = reverse_lazy("fighters:fighter_list")
