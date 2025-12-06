from rest_framework.decorators import api_view
from onlinestore.models import Product, ProductReview, ProductImage
from onlinestore.serializers import (
    ProductSerializer,
    ProductImageSerializer,
    ProductReviewSerializer,
)
from rest_framework.response import Response
from rest_framework.status import (
    HTTP_200_OK,
    HTTP_201_CREATED,
    HTTP_500_INTERNAL_SERVER_ERROR,
    HTTP_400_BAD_REQUEST,
)
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from rest_framework.viewsets import ModelViewSet


@api_view(["GET", "POST"])
def productdata(request):
    print("user name ", request.user.email)
    if request.method == "GET":
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=HTTP_200_OK)
    elif request.method == "POST":
        print("received  payload ", request.data)
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTP_201_CREATED)
        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)


# bulk create data
@api_view(["GET", "POST"])
def Product_bulk_create(request):
    """
      this requires a list of json
      [ { "category": 1,  "name": "Electric Toothbrush",  "description": "Rechargeable toothbrush with soft bristles and 2-minute timer.",
    "price": 2500,  "discount": 10,  "stock": 30},{  "category": 1,  "name": "Electric microvewave oven",
    "description": "elective coffe make  with 2-minute timer.",  "price": 250000,
    "discount": 10,  "stock": 30}

      ]
    """
    if isinstance(request.data, list):
        serializer = ProductSerializer(data=request.data, many=True)
    else:
        return Response(
            {"error": "expecting the list of objects as response"},
            status=HTTP_400_BAD_REQUEST,
        )
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=HTTP_201_CREATED)
    else:
        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)


class ProductView(APIView):
    def get(self, request, pk=None):
        if pk:
            product = get_object_or_404(Product, pk=pk)
            serializer = ProductSerializer(product)
            return Response(serializer.data, status=HTTP_200_OK)
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=HTTP_200_OK)

    def put(self, request, pk):
        if pk:
            product = get_object_or_404(Product, pk=pk)
            serializer = ProductSerializer(product, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=HTTP_201_CREATED)
            return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        if pk:
            product = get_object_or_404(Product, pk=pk)
            serializer = ProductSerializer(product, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=HTTP_201_CREATED)
            return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        product.delete()
        return Response({"message": "deleted successfully"}, status=HTTP_200_OK)


"""
A viewset is shortcut class that automatically gives you all the common api operations
such as list, create, retrive, update, delete -- for a model
"""


class RatingViewset(ModelViewSet):
    queryset = ProductReview.objects.all()
    serializer_class = ProductReviewSerializer


class ImageViewset(ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer


class ProductViewset(ModelViewSet):
    queryset = Product.objects.all().prefetch_related("images", "reviews")
    serializer_class = ProductSerializer
