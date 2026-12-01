from django.shortcuts import render
from django.http import HttpResponse

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from product_management.models import Product
from . serializers import AllProductsSerializer, SearchProductSerializer, DetailedProductSerializer
from . serializers import CategorySearchSerializer, PriceSearchSerializer
# Create your views here.

class AllProductsView(APIView):

    permission_classes = [IsAuthenticated]


    def get(self, request):

        products = Product.objects.all()

        if not products:
            return Response(
                {
                    "Message":"No Products Available!"
                },
                status=status.HTTP_200_OK
            )

        serializer = AllProductsSerializer(products, many=True)

        return Response(
            {
                "Message":"All Products",
                "Data":serializer.data
            },
            status=status.HTTP_200_OK
        )


class SearchProductView(APIView):

    permission_classes = [IsAuthenticated]


    def get(self, request, keyword):

        items = Product.objects.filter(name__icontains=keyword)

        if not items:
            return Response(
                {
                    "Message":f"No Products named {keyword}"
                }, status=status.HTTP_200_OK
            )

        serializer = SearchProductSerializer(items, many=True)

        return Response(
            {
                "Message":f"Result for {keyword}",
                "Data":serializer.data
            }, status=status.HTTP_302_FOUND
        )


class DetailedProductView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        try:
            item = Product.objects.get(id=pk)

        except Product.DoesNotExist:

            return Response(
                {
                    "Message":"Product Not Found!"
                }, status=status.HTTP_404_NOT_FOUND
            )

        serializer = DetailedProductSerializer(item)

        return Response(
            {
                "Product":serializer.data
            }, status=status.HTTP_200_OK
        )


class CategorySearchView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        input_category = request.query_params.get("category") # Get POSTMAN params | URL ?price=

        if not input_category:
            return Response(
                {"Message":"Please Enter category:"},
                   status=status.HTTP_200_OK
                )

        items = Product.objects.filter(category__icontains=input_category)

        if not items:
            return Response(
                {"Message":"No Products Available!"},
                status=status.HTTP_200_OK
            )

        serializer = CategorySearchSerializer(items, many=True)

        return Response(
            {
                "Products": serializer.data
            },
            status=status.HTTP_200_OK
        ) 


class PriceSearchView(APIView):

     permission_classes =  [IsAuthenticated]

     def get(self, request):

        price = request.query_params.get("price") # Get POSTMAN params | URL ?price=

        items = Product.objects.filter(price__lt=price)

        if not items:
            return Response(
            {
                "Message":f"No products available less than {price}"
            },
            status=status.HTTP_200_OK
            )

        serializer = PriceSearchSerializer(items, many=True)

        return Response(
            {
                "Message":f"Products less than Rs.{price}",
                "Products":serializer.data
            },
            status=status.HTTP_200_OK
        )

