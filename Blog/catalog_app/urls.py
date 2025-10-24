from .views import render_catalog
from django.urls import path

urlpatterns = [
    path(
        route= 'catalog/',
        view= render_catalog,
        name= 'catalog'
    )
]