from .views import render_home
from django.urls import path

urlpatterns = [
    path(
        route= 'home/',
        view= render_home,
        name = 'home'
    )
]