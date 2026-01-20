from django.urls import path
from . import views

app_name = "dosen"

urlpatterns = [
    path("input/", views.input_dosen, name="input_dosen"),
    path("edit/<int:pk>/", views.edit_dosen, name="edit_dosen"),
    path("delete/<int:pk>/", views.delete_dosen, name="delete_dosen"),
    path("detail/<int:pk>/", views.detail_dosen, name="detail_dosen"),
    path("edit-foto/<int:pk>/", views.edit_foto_dosen, name="edit_foto_dosen"),
]
