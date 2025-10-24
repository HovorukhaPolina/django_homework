from django.shortcuts import render

# Create your views here.
def render_catalog(request):
    return render(request, 'catalog_app/catalog.html')