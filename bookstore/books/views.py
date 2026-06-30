from django.shortcuts import render, get_object_or_404, redirect

# from django.http import Http404

from django.views.generic import ListView, DetailView

from books.models import Book, Review

import json

from django.contrib.auth.mixins import LoginRequiredMixin


# Generic class-based view for listing books
class BookListView(LoginRequiredMixin ,ListView):
    # model = Book
    # template_name = 'books/book_list.html'
    context_object_name = 'books'

    def get_queryset(self):
        return Book.objects.all()



class BookDetailView(LoginRequiredMixin, DetailView):
    model = Book
    # context_object_name = 'book'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['reviews'] = context['book'].reviews.order_by('-created_at')
        context['authors'] = context['book'].authors.all()
        return context
        # book_id = self.kwargs['pk']
        # reviews = Review.objects.filter(book_id=book_id).order_by('-created_at')
        # context['reviews'] = reviews
        # return context



# Create your views here.


# open_data = open('books/books.json', 'r')

# data = json.load(open_data)
# data = Book.objects.all()

# def index(request):
#     # context = {'message': 'Welcome to the Bookstore!', 'book_list': data}
#     context = {'book_list': data}   
#     return render(request, 'books/index.html', context)

# def book_detail(request, book_id):
#     # book = next((book for book in data if book['id'] == book_id), None)
#     # try:
#     #     book = Book.objects.get(pk=book_id)
#     #     context = {'book': book }
#     # except Book.DoesNotExist:
#     #     raise Http404(f"Book with ID {book_id} not found")
#     # return render(request, 'books/show.html', context)
#     book = get_object_or_404(Book, pk=book_id)
#     reviews = Review.objects.filter(book_id=book_id).order_by('-created_at')
#     context = {'book': book, 'reviews': reviews}
#     return render(request, 'books/show.html', context)

def author(request, author):
    books = Book.objects.filter(authors__name=author)
    context = {'books': books}
    return render(request, 'books/book_list.html', context)

def reviews(request,id):
    body = request.POST['review']
    review = Review(body=body, book_id=id)
    review.save()
    return redirect('index')
