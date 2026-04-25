from django.urls import path
from django.urls import path
from .views import book_list, book_detail

urlpatterns = [
    path('', book_list, name='book_list'),
    path('book/<int:id>/', book_detail, name='book_detail'),
]