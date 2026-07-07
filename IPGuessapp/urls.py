from django.urls import path
from . import views

urlpatterns = [
    path('', views.guessFormView, name='guess_url'),
    path('show/', views.showView, name='show_url'),
]