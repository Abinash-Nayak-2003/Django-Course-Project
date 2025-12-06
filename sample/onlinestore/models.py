from django.db import models
from accounts.models import CustomUser

# Create your models here.


class Category(models.Model):
    choices = (("Gadgets", "Electronics"), ("Fashion", "Dresses"))

    name = models.CharField(max_length=255, choices=choices, unique=True)
    description = models.TextField(
        blank=True, null=True, help_text="write something about the category"
    )
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category, on_delete=models.DO_NOTHING, related_name="products"
    )
    name = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    price = models.IntegerField(default=0)
    discount = models.IntegerField(default=0)
    stock = models.PositiveIntegerField(default=0)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def final_price(self):
        return self.price - (self.price * self.discount / 100)

    def __str__(self):
        return self.name


class ProductReview(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="reviews"
    )
    user = models.ForeignKey(
        CustomUser, on_delete=models.SET_NULL, null=True, blank=True
    )
    rating = models.PositiveSmallIntegerField(default=0)
    comment = models.TextField(blank=True)
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"review ({self.rating}) for {self.product.name}"


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="images"
    )
    image = models.FileField(upload_to="product_images/")
    alt_text = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f" image of {self.product.name}"
