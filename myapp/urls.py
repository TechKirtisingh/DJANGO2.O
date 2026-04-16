from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="first_page"), # "home/" isliye nahi likha kyunki hum chahte hain ke jab user website ke home page pe jaye to home function call ho jaye
    path("about/", views.about, name="about_page"),
]