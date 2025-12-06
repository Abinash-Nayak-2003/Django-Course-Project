from django.db import models

"""
creating the book and author tables having foriegn key

"""


class Author(models.Model):
    # if we enable FK with related_name = "books" -- author.books.all() -- will return the list of books for the author
    name = models.CharField(max_length=70, unique=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=45, help_text="enter the name of the book")
    rating = models.FloatField(null=True)
    review = models.TextField(default="excellent book")
    price = models.IntegerField(default=500)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def offer(self):
        discount = self.price / 10
        return self.price - discount

    @classmethod
    def total_counts(cls):
        return cls.objects.count()

    @staticmethod
    def is_valid_title(title):
        return len(title) > 0

    def save(self, *args, **kwargs):
        self.price = self.price + 100
        super().save(*args, **kwargs)

    class Meta:  # configures model level options
        ordering = ["createdAt"]  # oldest to new
        # ordering = ["-createdAt"] # newset to oldest
        # defining in what name this table should appear in out admin panel
        verbose_name = "Library Book"
        db_table = "library_books"
        unique_together = ("title", "author")


class AuthorProfile(models.Model):
    author = models.OneToOneField(
        Author, on_delete=models.CASCADE, related_name="profile"
    )
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30, null=True)
    website = models.URLField(null=True)
    city = models.CharField(max_length=80, null=True)

    def __str__(self):
        return self.first_name


class Genre(models.Model):
    name = models.CharField(max_length=80)
    book = models.ManyToManyField(Book, related_name="Genres")

    def __self__(self):
        return self.name
