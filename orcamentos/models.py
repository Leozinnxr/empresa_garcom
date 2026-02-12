from django.db import models
from django.conf import settings
from servicos.models import Servico
import urllib.parse

class Orcamento(models.Model):
    STATUS_CHOICES = (
        ('PENDENTE', 'Pendente'),
        ('ANALISE', 'Em Análise'),
        ('APROVADO', 'Aprovado'),
        ('RECUSADO', 'Recusado'),
    )

    cliente = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    servico = models.ForeignKey(Servico, on_delete=models.SET_NULL, null=True)
    data_evento = models.DateField()
    numero_convidados = models.PositiveIntegerField()
    mensagem = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDENTE')
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Orçamento #{self.id} - {self.cliente.username}"

    # Lógica do WhatsApp Dinâmico
    def get_whatsapp_link(self):
        numero_whatsapp = "5511999999999" # Número da Empresa
        texto = (
            f"Olá! Gostaria de falar sobre o orçamento #{self.id}.\n"
            f"Evento: {self.servico.nome}\n"
            f"Data: {self.data_evento}\n"
            f"Convidados: {self.numero_convidados}"
        )
        texto_encoded = urllib.parse.quote(texto)
        return f"https://wa.me/{numero_whatsapp}?text={texto_encoded}"