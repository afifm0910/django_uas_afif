from django import forms
from .models import MataKuliah

class MataKuliahForm(forms.ModelForm):
    class Meta:
        model = MataKuliah
        fields = ["nama", "kode", "sks", "dosen"]
        labels = {
            "nama": "Nama Mata Kuliah",
            "kode": "Kode",
            "sks": "SKS",
            "dosen": "Dosen Pengampu",
        }
