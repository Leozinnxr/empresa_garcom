from django.shortcuts import render
from django.views.generic import TemplateView
from servicos.models import Servico
from portfolio.models import Evento

class HomeView(TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['servicos'] = Servico.objects.filter(ativo=True)[:3]
        context['eventos'] = Evento.objects.all()[:6]
        return context