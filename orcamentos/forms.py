from django import forms
from django.utils import timezone
from .models import Orcamento


class OrcamentoForm(forms.ModelForm):
    class Meta:
        model = Orcamento
        fields = ['servico', 'data_evento', 'numero_convidados', 'mensagem']
        widgets = {
            'data_evento': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'mensagem': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Descreva detalhes do seu evento...'
            }),
            'numero_convidados': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),
            'servico': forms.Select(attrs={
                'class': 'form-select'
            }),
        }

    def clean_data_evento(self):
        data = self.cleaned_data.get('data_evento')
        if data and data < timezone.now().date():
            raise forms.ValidationError("A data do evento não pode ser no passado.")
        return data

    def clean_numero_convidados(self):
        convidados = self.cleaned_data.get('numero_convidados')
        if convidados and convidados <= 0:
            raise forms.ValidationError("O número de convidados deve ser maior que zero.")
        return convidados
