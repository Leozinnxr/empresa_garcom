from django.urls import path
from .views import SolicitarOrcamentoView, DashboardClienteView

urlpatterns = [
    path('solicitar/', SolicitarOrcamentoView.as_view(), name='solicitar_orcamento'),
    path('dashboard/', DashboardClienteView.as_view(), name='dashboard_cliente'),
]