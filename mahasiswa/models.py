from django.db import models


class Mahasiswa(models.Model):
    nama = models.CharField(max_length=100)
    npm = models.CharField(max_length=20)
    email = models.EmailField()
    nohp = models.CharField(max_length=15)
    alamat = models.TextField()
    jurusan = models.CharField(max_length=50)
    foto = models.ImageField(upload_to='foto_mahasiswa/', blank=True, null=True)

    class Meta:
        verbose_name = "Mahasiswa"
        verbose_name_plural = "Mahasiswa"

    def __str__(self):
        return f"{self.nama} ({self.npm})"
