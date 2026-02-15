from django.core.exceptions import ValidationError
from django.db import models
from django.conf import settings
from servicos.models import Servico
import urllib.parse
from django.utils import timezone

class Orcamento(models.Model):
    STATUS_CHOICES = (
        ('PENDENTE', 'Pendente'),
        ('ANALISE', 'Em Análise'),
        ('APROVADO', 'Aprovado'),
        ('RECUSADO', 'Recusado'),
    )

    cliente = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    servico = models.ForeignKey(Servico, on_delete=models.SET_NULL, null=True)
    data_evento = models.DateTimeField(editable=True)
    numero_convidados = models.PositiveIntegerField()
    mensagem = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDENTE')
    criado_em = models.DateTimeField(auto_now_add=True)

    def clean(self):
        today = timezone.now()

        if self.data_evento < today:
            raise ValidationError({
                'data_evento': 'A data do evento deve ser maior que a data atual',
            })

    def __str__(self):
        return f"Orçamento #{self.id} - {self.cliente.username}"


    # Lógica do WhatsApp Dinâmico
    def get_whatsapp_link(self):
        numero_whatsapp = "5551997509055"

        # Formata a data para dia/mês/ano às Hora:Minuto
        data_formatada = self.data_evento.strftime('%d/%m/%Y às %H:%M')

        # Tratamento seguro caso o serviço tenha sido excluído (seja None)
        nome_servico = self.servico.nome if self.servico else "Serviço Removido"

        texto = (
            f"Olá! Gostaria de falar sobre o orçamento #{self.id}.\n"
            f"Evento: {nome_servico}\n"
            f"Data: {data_formatada}\n"  # <--- Usa a data formatada
            f"Convidados: {self.numero_convidados}"
        )
        texto_encoded = urllib.parse.quote(texto)
        return f"https://wa.me/{numero_whatsapp}?text={texto_encoded}"