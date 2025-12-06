from django.urls import path
from library.views import BookListView, BookDetailView, author_details, book_details


urlpatterns = [
    path("books/", BookListView.as_view(), name="book-list"),
    path("books/<int:pk>/", BookDetailView.as_view(), name="book-detail"),
    path("author/", author_details, name="author"),
    path("book/", book_details, name="book"),
]
