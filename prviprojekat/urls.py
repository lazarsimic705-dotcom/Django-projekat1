"""
URL configuration for prviprojekat project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path

# general.py
from core.views.general import home
from core.views.general import about

# user.py
from core.views.user import user

# product.py
from core.views.product import product
from core.views.product import create_product
from core.views.product import save_product

# auth_views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', home),
    path('about', about),
    path('proizvod/<str:name>', product),
    path('korisnik/<int:userid>', user),
    path('admin/proizvod/create', create_product),

    path('admin/proizvod/save', save_product),

    path('login/', auth_views.LoginView.as_view(template_name="auth/login.html", next_page="/")),
    path('logout/', auth_views.LogoutView.as_view(next_page='/')),
]
