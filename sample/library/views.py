from django.views.generic import ListView, DetailView
from library.models import Book, Author, AuthorProfile
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from library.forms import AuthorForm, BookForm
from django.http import HttpResponse


class BookListView(ListView):
    model = Book
    template_name = "library/book_list.html"
    context_object_name = "books"


class BookDetailView(DetailView):
    model = Book
    template_name = "library/book_detail.html"
    context_object_name = "book"


@csrf_exempt
def author_details(request):
    if request.method == "POST":
        form = AuthorForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data["authorname"]
            book_count = form.cleaned_data["number_of_books"]
            page = form.cleaned_data["publishing_page"]
            city = form.cleaned_data["city"]

            print(
                f"""
                  the author name is  {name},
                  number of books he published   {book_count},
                  website where you can see them {page}
                  """
            )
            instance = Author.objects.create(name=name)
            AuthorProfile.objects.create(
                author=instance, first_name=name, website=page, city=city
            )
            return HttpResponse("<h1> data inserted successfully </h1>")
    else:
        form = AuthorForm()

    return render(request, "author.html", {"form": form})


@csrf_exempt
def book_details(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()  # automatically the data will be inserted into the DB
            return redirect("book-list")
        else:
            form = BookForm()
            return render(request, "book.html", {"form": form})
    else:
        form = BookForm()
    return render(request, "book.html", {"form": form})
