
from django.db import models

class Servico(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco_base = models.DecimalField(max_digits=10, decimal_places=2)
    ativo = models.BooleanField(default=True)
    imagem_capa = models.ImageField(upload_to='servicos/', blank=True, null=True)

    def __str__(self):
        return self.nome
