from django.db import models

class Evento(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    imagem = models.ImageField(upload_to='portfolio/')
    data_evento = models.DateField()
    tipo_evento = models.CharField(max_length=100) # Ex: Casamento, Corporativo

    class Meta:
        ordering = ['-data_evento']

    def __str__(self):
        return self.titulo
