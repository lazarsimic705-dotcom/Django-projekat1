from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed
from django.shortcuts import render
from ..models import Product
from django.contrib.auth.decorators import login_required



def product(request, name):
    try:
        product = Product.objects.get(title=name)
    except Product.DoesNotExist:
        return HttpResponseNotFound("Proizvod koji trazite nije pronadjen")

    return render(request,'product.html', context={'product':product})
@login_required
def create_product(request):
    return render(request, 'product_create.html')
@login_required
def save_product(request):

    if request.method != "POST":
        return HttpResponseNotAllowed('This method is not allowed.')

    title = request.POST.get("title")
    price = request.POST.get("price")
    description = request.POST.get("description")

    if not title or not price or not description:
        return HttpResponse("All fields are required", status=400)

    product = Product(title=title, price=price, description=description)
    product.save()

    return HttpResponse(f'This is a {title}, {price}, {description}', status=201)