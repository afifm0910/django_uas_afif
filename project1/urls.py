"""
URL configuration for project1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from AppMahasiswa import views

from AppMahasiswa.views_about_contact import about, contact
from AppMahasiswa.views import logout_view

urlpatterns = [
    path("admin/", admin.site.urls),
    path("mahasiswa/", include("mahasiswa.urls")),
    path("dosen/", include("dosen.urls")),
    path("matakuliah/", include("matakuliah.urls")),
    path("about/", about, name="about"),
    path("contact/", contact, name="contact"),
    path("", views.index, name="index"),
    path("logout/", logout_view, name="logout"),
]

# Media files serving (development only)
from django.conf import settings
from django.conf.urls.static import static
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
