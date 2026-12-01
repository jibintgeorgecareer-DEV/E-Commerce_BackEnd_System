import random

def razorpay_order_id():

    random_number = random.randint(199999, 999999)
    gateway_id = 'razorpay_gateway_ORDER_ID' + str(random_number)

    return gateway_id

def razorpay_payment_id():

    random_number = random.randint(100, 999)
    payment_id = 'razorpay_gateway_PAYMENT_ID' + str(random_number)

    return payment_id


def razorpay_signature():

    num = random.randint(10, 100)
    random_number = random.randbytes(num)
    signature = 'razorpay_signature__' + str(random_number)

    return signature


