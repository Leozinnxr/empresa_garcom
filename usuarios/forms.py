from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'telefone') # Campos que aparecem no cadastro
    
    def clean_email(self):
        """
        Validate email format and uniqueness.
        Django's EmailField widget already validates format,
        but we add explicit uniqueness check here for better error messages.
        """
        email = self.cleaned_data.get('email')
        
        if not email:
            raise ValidationError('Este campo é obrigatório.')
        
        # Check if email already exists in database
        if CustomUser.objects.filter(email__iexact=email).exists():
            raise ValidationError(
                'Este e-mail já está cadastrado. Por favor, use outro e-mail ou faça login.'
            )
        
        return email.lower()  # Normalize email to lowercase for consistency