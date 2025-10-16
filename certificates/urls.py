from django.urls import path
from . import views

urlpatterns = [
    path("", views.render_valid_certificate, name="certificate"),
]
