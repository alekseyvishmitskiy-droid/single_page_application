from django.db import models


class Record(models.Model):
    date = models.DateField(verbose_name="Дата")
    name = models.CharField(max_length=255, verbose_name="Название")
    quantity = models.IntegerField(verbose_name="Количество")
    distance = models.FloatField(verbose_name="Расстояние")

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f"{self.name} ({self.date})"
