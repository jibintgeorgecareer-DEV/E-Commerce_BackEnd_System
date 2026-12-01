from django.urls import path
from . import views

urlpatterns = [
    path('api-all-products/', views.AllProductsView.as_view(), name='API_ALL_PRODUCTS'),

    path('api-search/<str:keyword>', views.SearchProductView.as_view(), name='API_SEARCH'),

    path('', views.DetailedProductView.as_view(), name='API_PRODUCT_DETAIL'),

    path('api-category-search/', views.CategorySearchView.as_view(), name='API_CATEGORY_SEARCH'),

    path('api-price-search/', views.PriceSearchView.as_view(), name='API_PRICE_SEARCH'),
    
]
