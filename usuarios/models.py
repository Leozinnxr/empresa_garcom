from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    TIPO_CHOICES = (
        ('CLIENTE', 'Cliente'),
        ('ADMIN', 'Administrador'),
    )
    # Override email field to make it unique and required
    # EmailField already includes format validation via Django's EmailValidator
    email = models.EmailField(
        verbose_name='email address',
        unique=True,
        blank=False,
        help_text='Required. Enter a valid email address.'
    )
    telefone = models.CharField(max_length=20, blank=True, null=True)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES, default='CLIENTE')

    def __str__(self):
        return self.username