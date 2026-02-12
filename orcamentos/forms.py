from django import forms
from .models import Orcamento

class OrcamentoForm(forms.ModelForm):
    class Meta:
        model = Orcamento
        fields = ['servico', 'data_evento', 'numero_convidados', 'mensagem']
        widgets = {
            'servico': forms.Select(attrs={'class': 'form-select'}),
            # Usando datetime-local para melhor UX e compatibilidade com o Model DateTimeField
            'data_evento': forms.DateTimeInput(
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control',
                    'placeholder': 'Selecione a data e hora'
                },
                format='%Y-%m-%dT%H:%M' # Formato necessário para o input HTML5 ler o valor
            ),
            'numero_convidados': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
            'mensagem': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Descreva detalhes especiais para seu evento...'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Remove labels automáticas para usar labels customizadas no HTML se preferir, ou estiliza-las
        for field in self.fields:
            self.fields[field].label = '' # Limpando label para usar placeholders ou labels manuais