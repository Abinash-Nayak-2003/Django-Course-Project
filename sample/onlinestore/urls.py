from django.urls import path, include
from onlinestore.views import (
    productdata,
    Product_bulk_create,
    ProductView,
    RatingViewset,
    ImageViewset,
    ProductViewset,
)
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register("rating", RatingViewset)
router.register("image", ImageViewset)
router.register("product", ProductViewset)


urlpatterns = [
    path("pro/", productdata, name="pro"),
    path("bulk_create/", Product_bulk_create, name="bulk_create"),
    path("products/<int:pk>/", ProductView.as_view(), name="product_detail"),
    path("", include(router.urls)),
]
