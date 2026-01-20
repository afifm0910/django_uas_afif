from django.db import models

class Dosen(models.Model):
    nama = models.CharField(max_length=100)
    nip = models.CharField(max_length=20)
    email = models.EmailField()
    nohp = models.CharField(max_length=15)
    alamat = models.TextField()
    prodi = models.CharField(max_length=50)
    foto = models.ImageField(upload_to='foto_dosen/', blank=True, null=True)

    class Meta:
        verbose_name = "Dosen"
        verbose_name_plural = "Dosen"

    def __str__(self):
        return f"{self.nama} ({self.nip})"
