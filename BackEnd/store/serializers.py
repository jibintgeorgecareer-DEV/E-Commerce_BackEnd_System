from rest_framework import serializers
from product_management.models import Product

class AllProductsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = ['id','name','description','price','category']

class SearchProductSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)  # validation rules
    name = serializers.CharField(max_length=100)
    description = serializers.CharField(allow_blank=True, required=False)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    stock = serializers.IntegerField()

class DetailedProductSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)  # validation rules
    name = serializers.CharField(max_length=100)
    description = serializers.CharField(allow_blank=True, required=False)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    stock = serializers.IntegerField()

class CategorySearchSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)  # validation rules
    name = serializers.CharField(max_length=100)
    description = serializers.CharField(allow_blank=True, required=False)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    stock = serializers.IntegerField()


class PriceSearchSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)  # validation rules
    name = serializers.CharField(max_length=100)
    description = serializers.CharField(allow_blank=True, required=False)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    stock = serializers.IntegerField()