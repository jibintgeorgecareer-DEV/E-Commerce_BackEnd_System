from rest_framework import serializers
from authentication.models import CustomUser


# when serializer.is_valid() calls in views.py
# Takes the incoming data.
# Checks whether the required fields exist.
# Checks field data types.
# Checks field-specific validation rules.
# Checks model-related constraints where applicable.
# Converts valid input into Python data.

class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password', 'role', 'phone']

    def create(self, validated_data):

        user = CustomUser.objects.create_user(
            username=validated_data['username'],password=validated_data['password'],
            email=validated_data['email'],role=validated_data['role'],phone=validated_data['phone']
            )
        return user
        

class LoginSerializer(serializers.Serializer):

    username = serializers.CharField()
    password = serializers.CharField(write_only=True)


class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = CustomUser
        fields = ['username','email','role']