from django import forms
from library.models import Book


"""
in Django forms are python classes which will allow us to  create, retrive, validate html forms safely

forms.Form  CustormForm not linked any django model
forms.ModelForm   directly linked to a model
"""


class AuthorForm(forms.Form):
    authorname = forms.CharField(max_length=100)
    publishing_page = forms.URLField()
    number_of_books = forms.IntegerField()
    city = forms.CharField(max_length=100)


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = "__all__"
