from django.contrib import admin
from .models import Orcamento
from django.utils.html import format_html

@admin.register(Orcamento)
class OrcamentoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'servico', 'data_evento', 'status_colorido', 'criado_em')
    list_filter = ('status', 'data_evento')
    search_fields = ('cliente__username', 'cliente__email')
    readonly_fields = ('criado_em',)

    # Sistema de Cores para Status
    from django.utils.html import format_html
    def status_colorido(self, obj):
        cores = {
            'PENDENTE': 'orange',
            'ANALISE': 'blue',
            'APROVADO': 'green',
            'RECUSADO': 'red',
        }
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            cores.get(obj.status, 'black'),
            obj.get_status_display()
        )
    status_colorido.short_description = 'Status'