from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.home, name="home"),

    path("bbs/", include("bbs.urls")),
    path("accounts/", include("accounts.urls")),

    path("contact/", include("contact.urls")),
]
