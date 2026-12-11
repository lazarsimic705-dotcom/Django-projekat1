from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed
from django.shortcuts import render

products = {

    "Mac Air 2025": {
        "price": 2000,
        "description": "This is macbook air 2025",
    },
    "Mac Pro 2025": {
        "price": 3500,
        "description": "This is macbook pro 2025",
    },
    "iPhone 16": {
        "price": 1200,
        "description": "This is iphone 16",
    },
    "iPad Air 2025": {
        "price": 900,
        "description": "This is ipad air 2025",
    },
    "Apple Watch Series 10": {
        "price": 450,
        "description": "This is apple watch series 10",
    },
    "AirPods Pro 2": {
        "price": 250,
        "description": "This is airpods pro 2",
    }
}

def home(request):

    context = {
        "products": products
    }

    return render(request, 'index.html', context)

def about(request):
    return HttpResponse("An error happened while serving this page.", status = 404)

def product(request, name):

    product = products.get(name)
    if not product:
        return HttpResponseNotFound("Proizvod koji trazite nije pronadjen")

    context = {
        "product": product,
    }

    return render(request,'product.html', context)

def user(request, userid):
    return HttpResponse(f"This is user {userid}")

def create_product(request):
    return render(request, 'product_create.html')

def save_product(request):

    if request.method != "POST":
        return HttpResponseNotAllowed('This method is not allowed.')


    title = request.POST.get('title')
    price = request.POST.get('price')
    description = request.POST.get('description')

    if not title or not price or not description:
        return HttpResponse("Title is required", status=400)

    return HttpResponse(f"This is a {title}, {price}, {description}", status=201)