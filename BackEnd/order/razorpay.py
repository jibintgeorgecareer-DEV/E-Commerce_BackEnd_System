"""
Mock Razorpay
  1. a bill number         -> create_order()
  2. a receipt + stamp     -> pay()
  3. a check of the stamp  -> verify()
"""
import hashlib
import secrets

# Secret known only to the (Razorpay) and the shop (our server)
SECRET_KEY = "mock_razorpay_secret"


def create_order():
    return "order_" + secrets.token_hex(6)


def make_signature(order_id, payment_id):
    text = order_id + "|" + payment_id + "|" + SECRET_KEY
    return hashlib.sha256(text.encode()).hexdigest()


def pay(order_id, success=True):
    payment_id = "pay_" + secrets.token_hex(6)
    signature = make_signature(order_id, payment_id)

    if not success:
        signature = "fake_" + signature   # simulate a failed / tampered payment

    return payment_id, signature


def verify(order_id, payment_id, signature):
    return make_signature(order_id, payment_id) == signature