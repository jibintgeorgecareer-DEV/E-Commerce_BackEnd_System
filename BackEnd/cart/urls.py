from django.urls import path
from . import views 

urlpatterns = [
    path('add-to-cart/', views.AddCartToCartView.as_view(), name='ADD_TO_CART'),

    path('delete-cart-item/<int:item_id>', views.DeleteCartView.as_view(), name='DELETE_CART_ITEM'),

    path('order-cart/', views.OrderCartItemView.as_view(), name='ORDER_CART'),

    path('list-cart/', views.ListCartView.as_view(), name='LIST_CART'),

]
