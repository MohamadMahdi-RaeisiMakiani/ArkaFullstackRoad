from django.urls import path
from .views import home,welcome,goodbye

urlpatterns = [
    path('', home),
    path('welcomepage/', welcome),
    path('goodbyepage/', goodbye),
]