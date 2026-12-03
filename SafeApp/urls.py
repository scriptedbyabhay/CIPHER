from django.urls import path
from SafeApp import views

urlpatterns = [
    path('', views.index, name="index"),
    path('signin/', views.login, name="signin"),
    path('signup/', views.register, name="register"),
    path('signout/', views.signout, name="index"),
    path('homepage/', views.homepage, name="homepage"),
]
