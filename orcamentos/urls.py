from django.urls import path
from .views import SolicitarOrcamentoView, DashboardClienteView, OrcamentoDeleteView

urlpatterns = [
    path('solicitar/', SolicitarOrcamentoView.as_view(), name='solicitar_orcamento'),
    path('dashboard/', DashboardClienteView.as_view(), name='dashboard_cliente'),
    path('dashboard/<int:pk>/excluir/', OrcamentoDeleteView.as_view(), name='orcamento_excluir'),
]