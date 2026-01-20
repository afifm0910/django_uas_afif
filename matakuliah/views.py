from django.shortcuts import render, get_object_or_404, redirect
from .models import MataKuliah
from .forms import MataKuliahForm
from django.contrib.auth.decorators import login_required

@login_required(login_url='/admin/login/')
def input_matakuliah(request):
    pesan = ""
    if request.method == "POST":
        form = MataKuliahForm(request.POST)
        if form.is_valid():
            form.save()
            pesan = "Data berhasil tersimpan"
            form = MataKuliahForm()
    else:
        form = MataKuliahForm()
    semua_matakuliah = MataKuliah.objects.select_related('dosen').all()
    return render(request, "matakuliah/input.html", {"form": form, "pesan": pesan, "semua_matakuliah": semua_matakuliah})

@login_required(login_url='/admin/login/')
def edit_matakuliah(request, pk):
    matakuliah = get_object_or_404(MataKuliah, pk=pk)
    if request.method == "POST":
        form = MataKuliahForm(request.POST, instance=matakuliah)
        if form.is_valid():
            form.save()
            return redirect("matakuliah:input_matakuliah")
    else:
        form = MataKuliahForm(instance=matakuliah)
    return render(request, "matakuliah/edit.html", {"form": form})

@login_required(login_url='/admin/login/')
def delete_matakuliah(request, pk):
    matakuliah = get_object_or_404(MataKuliah, pk=pk)
    matakuliah.delete()
    return redirect("matakuliah:input_matakuliah")
