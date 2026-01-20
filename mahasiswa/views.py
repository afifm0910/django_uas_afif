
from django.shortcuts import render, get_object_or_404, redirect
from .forms import MahasiswaForm
from .models import Mahasiswa
from django.contrib.auth.decorators import login_required
from django.conf import settings
import os

@login_required(login_url='/admin/login/')
def detail_mahasiswa(request, pk):
    mahasiswa = get_object_or_404(Mahasiswa, pk=pk)
    foto_url = mahasiswa.foto.url if mahasiswa.foto else settings.STATIC_URL + 'anon-icon.svg'
    return render(request, "mahasiswa/detail.html", {"mahasiswa": mahasiswa, "foto_url": foto_url})

@login_required(login_url='/admin/login/')
def input_mahasiswa(request):
    pesan = ""
    if request.method == "POST":
        form = MahasiswaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            pesan = "Data berhasil tersimpan"
            form = MahasiswaForm()  # reset form setelah submit
    else:
        form = MahasiswaForm()
    semua_mahasiswa = Mahasiswa.objects.all()
    return render(
        request,
        "mahasiswa/input.html",
        {"form": form, "pesan": pesan, "semua_mahasiswa": semua_mahasiswa},
    )

@login_required(login_url='/admin/login/')
def edit_mahasiswa(request, pk):
    mahasiswa = get_object_or_404(Mahasiswa, pk=pk)
    if request.method == "POST":
        form = MahasiswaForm(request.POST, instance=mahasiswa)
        if form.is_valid():
            form.save()
            return redirect("mahasiswa:input_mahasiswa")
    else:
        form = MahasiswaForm(instance=mahasiswa)
    return render(request, "mahasiswa/edit.html", {"form": form})

@login_required(login_url='/admin/login/')
def delete_mahasiswa(request, pk):
    mahasiswa = get_object_or_404(Mahasiswa, pk=pk)
    mahasiswa.delete()
    return redirect("mahasiswa:input_mahasiswa")

@login_required(login_url='/admin/login/')
def edit_foto_mahasiswa(request, pk):
    mahasiswa = get_object_or_404(Mahasiswa, pk=pk)
    if request.method == "POST":
        form = MahasiswaForm(request.POST, request.FILES, instance=mahasiswa)
        if form.is_valid():
            # Delete old photo if new one is uploaded
            if 'foto' in request.FILES and mahasiswa.foto:
                if os.path.exists(mahasiswa.foto.path):
                    os.remove(mahasiswa.foto.path)
            form.save()
            return redirect("mahasiswa:detail_mahasiswa", pk=pk)
    else:
        form = MahasiswaForm(instance=mahasiswa)
    foto_url = mahasiswa.foto.url if mahasiswa.foto else settings.STATIC_URL + 'anon-icon.svg'
    return render(request, "mahasiswa/edit_foto.html", {"form": form, "mahasiswa": mahasiswa, "foto_url": foto_url})
