from django.shortcuts import render
from .models import Book

# Create your views here.

# Barcha kitoblar
def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})

# Bitta kitob (DETAIL)
def book_detail(request, id):
    book = Book.objects.get(id=id)
    return render(request, 'book_detail.html', {'book': book})