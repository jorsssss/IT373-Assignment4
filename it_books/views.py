from django.shortcuts import render
from .models import Book, Category

def index(request):
    books = Book.objects.all()
    categories = Category.objects.all()
    return render(request, 'it_books/index.html', {'books': books, 'categories': categories})
