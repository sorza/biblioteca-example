from django.urls import path
from biblioteca.views import index

urlpatterns = [
    path('', index, name="index"),
]