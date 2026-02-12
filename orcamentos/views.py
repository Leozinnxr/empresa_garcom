from django.views.generic import CreateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin # Import necessário
from django.urls import reverse_lazy
from .models import Orcamento
from .forms import OrcamentoForm

class SolicitarOrcamentoView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Orcamento
    form_class = OrcamentoForm
    template_name = 'orcamentos/solicitar.html'
    success_url = reverse_lazy('dashboard_cliente')
    success_message = "Sua solicitação de orçamento foi enviada com sucesso! Em breve entraremos em contato."

    def form_valid(self, form):
        form.instance.cliente = self.request.user
        return super().form_valid(form)

class DashboardClienteView(LoginRequiredMixin, ListView):
    model = Orcamento
    template_name = 'orcamentos/dashboard.html'
    context_object_name = 'orcamentos'

    def get_queryset(self):
        # Otimização com select_related para evitar queries N+1 no template
        return Orcamento.objects.filter(cliente=self.request.user).select_related('servico').order_by('-criado_em')