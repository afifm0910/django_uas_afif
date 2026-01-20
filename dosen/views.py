
from django.shortcuts import render, get_object_or_404, redirect
from .forms import DosenForm
from .models import Dosen
from django.contrib.auth.decorators import login_required
from django.conf import settings
import os

@login_required(login_url='/admin/login/')
def detail_dosen(request, pk):
    dosen = get_object_or_404(Dosen, pk=pk)
    foto_url = dosen.foto.url if dosen.foto else settings.STATIC_URL + 'anon-icon.svg'
    return render(request, "dosen/detail.html", {"dosen": dosen, "foto_url": foto_url})

@login_required(login_url='/admin/login/')
def input_dosen(request):
    pesan = ""
    if request.method == "POST":
        form = DosenForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            pesan = "Data berhasil tersimpan"
            form = DosenForm()  # reset form setelah submit
    else:
        form = DosenForm()
    semua_dosen = Dosen.objects.all()
    return render(
        request,
        "dosen/input.html",
        {"form": form, "pesan": pesan, "semua_dosen": semua_dosen},
    )

@login_required(login_url='/admin/login/')
def edit_dosen(request, pk):
    dosen = get_object_or_404(Dosen, pk=pk)
    if request.method == "POST":
        form = DosenForm(request.POST, instance=dosen)
        if form.is_valid():
            form.save()
            return redirect("dosen:input_dosen")
    else:
        form = DosenForm(instance=dosen)
    return render(request, "dosen/edit.html", {"form": form})

@login_required(login_url='/admin/login/')
def delete_dosen(request, pk):
    dosen = get_object_or_404(Dosen, pk=pk)
    dosen.delete()
    return redirect("dosen:input_dosen")

@login_required(login_url='/admin/login/')
def edit_foto_dosen(request, pk):
    dosen = get_object_or_404(Dosen, pk=pk)
    if request.method == "POST":
        form = DosenForm(request.POST, request.FILES, instance=dosen)
        if form.is_valid():
            # Delete old photo if new one is uploaded
            if 'foto' in request.FILES and dosen.foto:
                if os.path.exists(dosen.foto.path):
                    os.remove(dosen.foto.path)
            form.save()
            return redirect("dosen:detail_dosen", pk=pk)
    else:
        form = DosenForm(instance=dosen)
    foto_url = dosen.foto.url if dosen.foto else settings.STATIC_URL + 'anon-icon.svg'
    return render(request, "dosen/edit_foto.html", {"form": form, "dosen": dosen, "foto_url": foto_url})
