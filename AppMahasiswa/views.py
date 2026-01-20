from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.

from django.contrib.auth import logout
from django.shortcuts import redirect


from dosen.models import Dosen
from mahasiswa.models import Mahasiswa
from matakuliah.models import MataKuliah

def index(request):
    jumlah_dosen = Dosen.objects.count()
    jumlah_mahasiswa = Mahasiswa.objects.count()
    jumlah_mk = MataKuliah.objects.count()
    semua_matakuliah = MataKuliah.objects.select_related('dosen').all()
    return render(request, "dashboard.html", {
        "jumlah_dosen": jumlah_dosen,
        "jumlah_mahasiswa": jumlah_mahasiswa,
        "jumlah_mk": jumlah_mk,
        "semua_matakuliah": semua_matakuliah,
    })

def logout_view(request):
    logout(request)
    return redirect("index")
