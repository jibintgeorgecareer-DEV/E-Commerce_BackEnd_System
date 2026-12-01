from rest_framework import serializers
from product_management.models import Product
from order.models import Order

class CreateOrderSerializer(serializers.Serializer):

# Validate product_id in DB (products are available)

    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

    def validate_product_id(self, value):

        items = Product.objects.filter(id=value).exists()

        if not items:
            raise serializers.ValidationError(f"Product with id {value} does not exist.")
        
        return value

class VerifyPaymentSerializer(serializers.Serializer):

    order_id = serializers.IntegerField()
    gateway_order_id = serializers.CharField()
        
    def validate_order_id(self, value):

        order = Order.objects.filter(id=value).exists()

        if not order:
            raise serializers.ValidationError(f"Order with {self.order_id} not exists..!")

        return value