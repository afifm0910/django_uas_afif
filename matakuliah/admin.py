from django.contrib import admin
from .models import MataKuliah

@admin.register(MataKuliah)
class MataKuliahAdmin(admin.ModelAdmin):
    list_display = ("nama", "kode", "sks", "dosen")
