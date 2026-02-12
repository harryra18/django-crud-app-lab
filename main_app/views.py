from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Book

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

class BookList(ListView):
    model = Book
    template_name = 'books/index.html'

class BookDetail(DetailView):
    model = Book
    template_name = 'books/detail.html'

class BookCreate(CreateView):
    model = Book
    fields = ['title', 'author', 'bought_date', 'rating','cover_url']
    template_name = 'books/book_form.html'

class BookUpdate(UpdateView):
    model = Book
    fields = ['title', 'author', 'bought_date', 'rating']
    template_name = 'books/book_form.html'

class BookDelete(DeleteView):
    model = Book
    success_url = reverse_lazy('books_index')
    template_name = 'books/book_confirm_delete.html'
