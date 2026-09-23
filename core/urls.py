from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("designs/", views.design_list, name="designs"),
    path("plots/", views.plot_list, name="plots"),
    path("cart/", views.cart_view, name="cart"),
    path("contact/", views.contact, name="contact"),
    path("register/", views.register, name="register"),
]
