from rest_framework import serializers
from . models import Product
from order.models import Order, OrderItem


class AddProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = ['name','description','price','stock','category']

    def create(self, validated_data):

        user = self.context['user']
            
        product = Product.objects.create(
                user=user, name=validated_data['name'],
                description=validated_data['description'],
                price=validated_data['price'],
                stock=validated_data['stock'],
                category=validated_data['category']
                )

        return product

class ListProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = ['id','name','description','price','stock','category']

class UpdateProductSerializer(serializers.Serializer):
     
        name = serializers.CharField(max_length=100)
        description = serializers.CharField()
        price = serializers.DecimalField(max_digits=10, decimal_places=2)
        stock = serializers.IntegerField()
        category = serializers.CharField(max_length=50)

        def update(self, instance, validated_data):

            if "name" in validated_data:
                 instance.name = validated_data["name"]

            if "description" in validated_data:
                 instance.description = validated_data["description"]

            if "price" in validated_data:
                 instance.price = validated_data["price"]

            if "stock" in validated_data:
                 instance.stock = validated_data["stock"]

            if "category" in validated_data:
                 instance.category = validated_data["category"]

            instance.save()
            return instance

class ProductOrdersSerializer(serializers.ModelSerializer):
     name = serializers.CharField(source='product.name', read_only=True)
     description = serializers.CharField(source='product.description', read_only=True)

     class Meta:
          model = OrderItem
          fields = ['product','quantity','price','name','description']


