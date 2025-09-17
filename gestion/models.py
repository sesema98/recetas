from django.db import models

class Entidad2(models.Model):  # se puede cambiar (Director, Doctor, etc.)
    nombre = models.CharField(max_length=120, verbose_name="Nombre")
    categoria = models.CharField(max_length=120, blank=True, verbose_name="Categoria")

    def __str__(self):
        return self.nombre

class Entidad1(models.Model):  # se puede cambiar (Película, Paciente, etc.)
    nombre = models.CharField(max_length=150, verbose_name="Nombre")
    ingredientes = models.CharField(max_length=100, verbose_name="Ingredientes")
    tiempo = models.CharField(max_length=100, verbose_name="Tiempo")

    relacionado = models.ForeignKey(
        Entidad2,
        on_delete=models.CASCADE,
        related_name="entidad1s",
        verbose_name="Relacionado con"
    )

    def __str__(self):
        return self.campo1
