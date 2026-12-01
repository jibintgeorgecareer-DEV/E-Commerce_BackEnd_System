from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated

from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from . models import Product
from order.models import OrderItem, Order
from .serializers import AddProductSerializer, ListProductSerializer, UpdateProductSerializer
from .serializers import ProductOrdersSerializer
# Create your views here.


class AddProductView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        
        if request.user.role != 'VENDOR':
            return Response(
                {
                    'error':'Only Vendors can add products!'
                },
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = AddProductSerializer(data=request.data, context={'user':request.user})

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    "message": "Product Created",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )
        
        return Response(
            {
                "error": "Cannot Add Product",
                "details": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

class ListProductView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != 'VENDOR':
            return Response(
                {
                 'Message':'You are not a VENDOR, Only VENDOR can access!'
                },
                status=status.HTTP_403_FORBIDDEN
            )

        product = Product.objects.filter(user=request.user)

        if not product.exists():
            
            return Response({
                "Message":"You have no products, Add Some!"
            }, status=status.HTTP_204_NO_CONTENT)                                               

        serializer = ListProductSerializer(product, many=True)

        return Response(serializer.data)

class UpdateProductView(APIView):

    def patch(self, request, pk):

        product = Product.objects.filter(id=pk, user=request.user).first()

        serializer = UpdateProductSerializer(product, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DeleteProductView(APIView):

    def delete(self, request, pk):

        product = Product.objects.filter(user=request.user, id=pk).first()

        if not product:
            return Response(
                {
                    "Error":"Product Not Found!"
                }, status=status.HTTP_404_NOT_FOUND
            )

        product.delete()
        return Response(
            {
                "Message":"Product Deleted!"
            },status=status.HTTP_204_NO_CONTENT
        )


class ProductOrdersView(APIView):     # Order needs to be shipped

    def get(self, request):

        if request.user.role != 'VENDOR':
            return Response(
                {
                    "Message":"Only Vendor can view Products Orders"
                },
                status=status.HTTP_403_FORBIDDEN
            )

        vendor_orderitems = OrderItem.objects.filter(product__user=request.user)

        if not vendor_orderitems.exists():
            return Response(
                {
                    "Message":"No Products has ordered!"
                }, status=status.HTTP_204_NO_CONTENT
            )

        serializer = ProductOrdersSerializer(vendor_orderitems, many=True)

        return Response(serializer.data)



