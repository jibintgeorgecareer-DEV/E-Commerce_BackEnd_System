from django.urls import path
from . import views 

urlpatterns = [
    path('api-add_product/', views.AddProductView.as_view(), name='API_ADD_PRODUCT'),

    path('api-all_products/', views.ListProductView.as_view(), name='API_ALL_PRODUCTS'),

    path('api-update_product/<int:pk>', views.UpdateProductView.as_view(), name='API_UPDATE_PRODUCT'),

    path('api-delete_product/<int:pk>', views.DeleteProductView.as_view(), name='API_DELETE_PRODUCT'),

    path('api-product_orders/', views.ProductOrdersView.as_view(), name='API_PRODUCT_ORDERS'),
]
