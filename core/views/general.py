
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed
from django.shortcuts import render
from ..models import Product

def home(request):
    return render(request, 'index.html', context={
    "products": Product.objects.order_by('id')[:9]})

def about(request):
    return HttpResponse("An error happened while serving this page.", status = 404)