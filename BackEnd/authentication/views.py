from django.shortcuts import render
from django.contrib.auth.hashers import check_password
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status

from .serializers import RegisterSerializer, LoginSerializer, ProfileSerializer
from .models import CustomUser

# Create your views here.

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():   # validated_data in serializer.py called
            user = serializer.save()

            refresh = RefreshToken.for_user(user)  # After access expires, we can generate access token
                                                   # using refresh token. without log in
            return Response({
                "message":"User Registered Successfully"
            }, status=status.HTTP_201_CREATED)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class LoginView(APIView):

    permission_classes = [AllowAny]
    
    def post(self, request):

        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():

            username = serializer.validated_data['username']
            password = serializer._validated_data['password']

            try:
                user = CustomUser.objects.get(username=username)

            except CustomUser.DoesNotExist:
                return Response({
                    "error":"User not exists!"
                }, status=status.HTTP_401_UNAUTHORIZED)

            if check_password(password, user.password):

                refresh = RefreshToken.for_user(user)   

                return Response({
                    "message":"Login Success!",
                    "refresh":str(refresh),               # After access expires, we can generate access token
                    "access":str(refresh.access_token)    # access token proves user is authenticated
                }, status=status.HTTP_200_OK)

            return Response({
                "error": "Invalid username or password"
            }, status=status.HTTP_401_UNAUTHORIZED)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class ProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = request.user

        serializer = ProfileSerializer(user)

        return Response(serializer.data)