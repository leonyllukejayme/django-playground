from django.urls import path

from . import views

urlpatterns = [
    # Define your book-related URL patterns here
    path('', views.BookListView.as_view(), name='index'),
    path('<int:pk>', views.BookDetailView.as_view(), name='book_detail'),
    path('<int:id>/reviews',views.reviews, name='reviews'),
    path('<str:author>',views.author, name='author_books'),
]
