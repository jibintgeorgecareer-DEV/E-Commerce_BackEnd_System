from django.urls import path
from . import views 
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('api-register/', views.RegisterView.as_view(), name='API_REGISTER'),

    path('api/token/refresh/', TokenRefreshView.as_view()),

    path('api-login/', views.LoginView.as_view(), name='API_LOGIN'),

    path('api-profile/', views.ProfileView.as_view(), name='API_PROFILE'),

]
