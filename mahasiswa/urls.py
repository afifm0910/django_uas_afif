from django.urls import path
from . import views

app_name = "mahasiswa"

urlpatterns = [
    path("input/", views.input_mahasiswa, name="input_mahasiswa"),
    path("edit/<int:pk>/", views.edit_mahasiswa, name="edit_mahasiswa"),
    path("delete/<int:pk>/", views.delete_mahasiswa, name="delete_mahasiswa"),
    path("detail/<int:pk>/", views.detail_mahasiswa, name="detail_mahasiswa"),
    path("edit-foto/<int:pk>/", views.edit_foto_mahasiswa, name="edit_foto_mahasiswa"),
]
