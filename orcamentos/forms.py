from django import forms
from .models import Orcamento

class OrcamentoForm(forms.ModelForm):
    class Meta:
        model = Orcamento
        fields = ['servico', 'data_evento', 'numero_convidados', 'mensagem']
        widgets = {
            'data_evento': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'mensagem': forms.Textarea(attrs={'rows': 3}),
        }