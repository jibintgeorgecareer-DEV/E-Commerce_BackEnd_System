from django.shortcuts import render, get_object_or_404

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from product_management.models import Product
from .models import Cart, CartItem
from order.models import Order, OrderItem
from order import razorpay
# Create your views here.

# I am building Cart feature in Class based view (CBV) & without serializers.py

class AddCartToCartView(APIView):

    def post(self, request):

        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity')

        if not product_id or quantity < 1:
            return Response(
                {"Message": "Provide valid product_id and quantity (1 or more)."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        product = get_object_or_404(Product, id=product_id)

        if product.stock < quantity:
            return Response(
                {"Message": f"Only {product.stock} left!"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Fetch existing cart or create a new one if this is the user's first item
        cart, _ = Cart.objects.get_or_create(user=request.user)

        cartitem, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            quantity=quantity,
        )

        if not created:
            new_qty = cartitem.quantity + quantity
            if product.stock < new_qty:
                return Response(
                    {"Message": f"Only {product.stock} left!"},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            cartitem.quantity = new_qty
            cartitem.save()

        return Response(
            {
                "Message": "Added to cart",
                "cart_item_id": cartitem.id,
                "product": product.name,
                "quantity": cartitem.quantity,
            },
            status=status.HTTP_200_OK,
        )

class DeleteCartView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, item_id):

        try:
            cartitem = CartItem.objects.get(id=item_id)
            cart = Cart.objects.get(user=request.user)

        except (Cart.DoesNotExist, CartItem.DoesNotExist):
            return Response(
                {"Message": "Cart item not found!"},
                status=status.HTTP_404_NOT_FOUND,
            )
        
        cartitem.delete()

        return Response(
            {"Message": f"Cart item {item_id} deleted"},
            status=status.HTTP_200_OK,
        )


class OrderCartItemView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        cart = Cart.objects.filter(user=request.user).first()

        if not cart:
            return Response(
                {"Message": "Cart is empty!"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        cart_items = cart.items.all()

        if not cart_items.exists():
            return Response(
                {"Message": "No items in cart to order!"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        total_amount = 0

        for item in cart_items:
            if item.product.stock < item.quantity:
                return Response(
                    {"Message": f"Only {item.product.stock} stocks left for {item.product.name}!"},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            total_amount += item.product.price * item.quantity

        gateway_id = razorpay.razorpay_order_id()

        order = Order.objects.create(
            user=request.user,
            total_amt=total_amount,
            status="PENDING",
            gateway_order_id=gateway_id,
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price,
            )
            item.product.stock -= item.quantity
            item.product.save()

        # Clear cart after creating the order
        cart_items.delete()

        return Response(
            {
                "Message": "Order created from cart items",
                "order_id": order.id,
                "total_amount": order.total_amt,
                "Razorpay gateway ID": order.gateway_order_id,
                "status": order.status,
            },
            status=status.HTTP_201_CREATED,
        )


from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Cart, CartItem


class ListCartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            cart = Cart.objects.get(user=request.user)
        except Cart.DoesNotExist:
            return Response(
                {
                    "items": [],
                    "total_amount": 0,
                },
                status=status.HTTP_200_OK,
            )

        cart_items = CartItem.objects.filter(cart=cart)

        items_list = []
        total_amount = 0

        for item in cart_items:
            item_total = item.product.price * item.quantity
            total_amount += item_total

            items_list.append(
                {
                    "cart_item_id": item.id,
                    "product_id": item.product.id,
                    "product_name": item.product.name,
                    "price": item.product.price,
                    "quantity": item.quantity,
                    "item_total": item_total,
                }
            )

        return Response(
            {
                "cart_id": cart.id,
                "items": items_list,
                "total_amount": total_amount,
            },
            status=status.HTTP_200_OK,
        )

        