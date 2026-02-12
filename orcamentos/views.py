from django.views.generic import CreateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Orcamento
from .forms import OrcamentoForm # Criar forms.py simples com ModelForm

class SolicitarOrcamentoView(LoginRequiredMixin, CreateView):
    model = Orcamento
    form_class = OrcamentoForm    # <--- Use form_class em vez de fields
    template_name = 'orcamentos/solicitar.html'
    success_url = reverse_lazy('dashboard_cliente')

    def form_valid(self, form):
        form.instance.cliente = self.request.user
        return super().form_valid(form)

class DashboardClienteView(LoginRequiredMixin, ListView):
    model = Orcamento
    template_name = 'orcamentos/dashboard.html'
    context_object_name = 'orcamentos'

    def get_queryset(self):
      return Orcamento.objects.filter(cliente=self.request.user).order_by('-criado_em')