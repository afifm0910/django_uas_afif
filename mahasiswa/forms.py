from django import forms
from .models import Mahasiswa

class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = ["nama", "npm", "email", "nohp", "alamat", "jurusan", "foto"]
        widgets = {
            "alamat": forms.Textarea(attrs={"rows": 3}),
        }
        labels = {
            "nama": "Nama",
            "npm": "NPM",
            "email": "Email",
            "nohp": "No HP",
            "alamat": "Alamat",
            "jurusan": "Jurusan",
            "foto": "Foto Profil",
        }