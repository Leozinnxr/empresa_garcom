from django.views.generic import CreateView, ListView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.http import HttpResponseForbidden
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
        return Orcamento.objects.filter(cliente=self.request.user).select_related('servico').order_by('-criado_em')


class OrcamentoDeleteView(LoginRequiredMixin, View):
    """Delete a budget. Only the owner can delete. POST only."""
    http_method_names = ['post']

    def post(self, request, pk):
        orcamento = get_object_or_404(Orcamento, pk=pk)
        if orcamento.cliente_id != request.user.id:
            messages.error(request, 'Você não tem permissão para excluir este orçamento.')
            return redirect('dashboard_cliente')
        orcamento.delete()
        messages.success(request, 'Orçamento excluído com sucesso.')
        return redirect('dashboard_cliente')