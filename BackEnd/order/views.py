from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from product_management.models import Product

from . import razorpay  # Razorpay mock functions to generate gateway id & signature
from .models import Order, OrderItem, Payment
from .serializers import CreateOrderSerializer, VerifyPaymentSerializer


class CreateOrderView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        input_items = request.data.get("items")

        if not input_items:
            return Response(
                {
                    "Message": (
                        "Item List Required! "
                        "Example: [{'product_id': 1, 'quantity': 2}]"
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer = CreateOrderSerializer(data=input_items, many=True)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        total_amount = 0
        products_map = {}

        for item in serializer.validated_data:
            try:
                product = Product.objects.get(id=item["product_id"])
            except Product.DoesNotExist:
                return Response(
                    {"Message": f"Product with id {item['product_id']} not found!"},
                    status=status.HTTP_404_NOT_FOUND,
                )

            if product.stock < item["quantity"]:
                return Response(
                    {"Message": f"Only {product.stock} stocks left!"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            products_map[item["product_id"]] = product
            total_amount += product.price * item["quantity"]

        gateway_id = razorpay.create_order()

        order = Order.objects.create(
            user=request.user,
            total_amt=total_amount,
            status="PENDING",
            gateway_order_id=gateway_id,
        )

        for item in serializer.validated_data:
            product = products_map[item["product_id"]]

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item["quantity"],
                price=product.price,
            )

            product.stock -= item["quantity"]
            product.save()

        return Response(
            {
                "message": "Order created successfully",
                "order_id": order.id,
                "total_amount": order.total_amt,
                "Razorpay gateway ID": order.gateway_order_id,
                "status": order.status,
            },
            status=status.HTTP_201_CREATED,
        )


class VerifyPaymentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = VerifyPaymentSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        validated_data = serializer.validated_data

        order = Order.objects.filter(id=validated_data["order_id"], user=request.user).first()

        if order is None:
            return Response(
                {"Message": "Order not found!"},
                status=status.HTTP_404_NOT_FOUND,
            )

        if order.status == "PAID":
            return Response(
                {"Message": "This order is already paid"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if order.gateway_order_id != validated_data["gateway_order_id"]:
            return Response(
                {"Message": "Invalid Razorpay ID!"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        payment_id, signature = razorpay.pay(order.gateway_order_id, success=True)

        # Verification of PAYMENT happens here
        if not razorpay.verify(order.gateway_order_id, payment_id, signature):
            order.status = "FAILED"
            order.save()
            return Response(
                {
                    "Message": "Payment verification failed",
                    "Order Status": order.status,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        payment = Payment.objects.create(
            order=order,
            gateway_payment_id=payment_id,
            gateway_signature=signature,
            amount=order.total_amt,
        )

        order.status = "PAID"
        order.save()

        return Response(
            {
                "Message": "Payment verified & Order placed",
                "Payment ID": payment.id,
                "Order ID": order.id,
                "Payment Gateway ID": payment.gateway_payment_id,
                "Gateway Signature": payment.gateway_signature,
                "Amount Paid": payment.amount,
                "Order Status": order.status,
            },
            status=status.HTTP_201_CREATED,
        )