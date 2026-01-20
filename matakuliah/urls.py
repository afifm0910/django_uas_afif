from django.urls import path
from . import views

app_name = "matakuliah"

urlpatterns = [
    path("input/", views.input_matakuliah, name="input_matakuliah"),
    path("edit/<int:pk>/", views.edit_matakuliah, name="edit_matakuliah"),
    path("delete/<int:pk>/", views.delete_matakuliah, name="delete_matakuliah"),
]
