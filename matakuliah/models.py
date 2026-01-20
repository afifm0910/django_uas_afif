from django.db import models
from dosen.models import Dosen

class MataKuliah(models.Model):
    nama = models.CharField(max_length=100)
    kode = models.CharField(max_length=20)
    sks = models.PositiveIntegerField()
    dosen = models.ForeignKey(Dosen, on_delete=models.CASCADE, related_name='matakuliah')

    class Meta:
        verbose_name = "Mata Kuliah"
        verbose_name_plural = "Mata Kuliah"

    def __str__(self):
        return f"{self.nama} ({self.kode})"
