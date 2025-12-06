from django.contrib import admin
from library.models import Author, Book, AuthorProfile, Genre

"""
admin panel of django is a built in  features
where we can perform add, edit or delete we can handle models(tables) data
we can customize user roles and permissions
even we can customize how the datas should visualized

"""


# basic customizations
class BookAdmin(admin.ModelAdmin):

    def offered_price(self, obj):
        if obj.price > 400:
            return obj.price - 50
        else:
            return obj.price - 20

    # segregating the details of a table
    fieldsets = (
        ("Book Info", {"fields": ("title", "price")}),
        ("published_details", {"fields": ("author", "rating", "review")}),
    )
    # read_only fields
    readonly_fields = ("title", "author")

    list_display = (
        "title",
        "price",
        "author",
        "rating",
        "offered_price",
    )  # columns to show in the list view
    list_filter = ("title", "author")  # adds filter on the right side bar
    search_fields = ("title",)  # add search bar find data easily
    ordering = ("price",)  # default order form


"""
Inline models -- we cans hsow related models inside another models admin page
for ex: show all books inside author view
"""


class BookInline(admin.TabularInline):  # or Stacked Inline for Vertical
    model = Book
    extra = 1  # how many blank forms to show


class AuthorAdmin(admin.ModelAdmin):
    inlines = [BookInline]
    list_display = ("id", "name")


# Designing the admin panel branding
admin.site.site_header = "Library management"
admin.site.site_title = "Library admin"
admin.site.index_title = "Welcome to Library Dashboard"

admin.site.register(Author, AuthorAdmin)
admin.site.register(Book, BookAdmin)
admin.site.register(AuthorProfile)
admin.site.register(Genre)
