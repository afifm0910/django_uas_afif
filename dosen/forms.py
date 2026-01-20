from django import forms
from .models import Dosen

class DosenForm(forms.ModelForm):
    class Meta:
        model = Dosen
        fields = ["nama", "nip", "email", "nohp", "alamat", "prodi", "foto"]
        widgets = {
            "alamat": forms.Textarea(attrs={"rows": 3}),
        }
        labels = {
            "nama": "Nama",
            "nip": "NIP",
            "email": "Email",
            "nohp": "No HP",
            "alamat": "Alamat",
            "prodi": "Prodi",
            "foto": "Foto Profil",
        }
