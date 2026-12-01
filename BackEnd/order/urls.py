from django.urls import path
from . import views 

urlpatterns = [
    path('create-order/', views.CreateOrderView.as_view(), name='API_CREATE_ORDER'),

    path('pay/', views.VerifyPaymentView.as_view(), name='VERIFY_PAYMENT'),
]
