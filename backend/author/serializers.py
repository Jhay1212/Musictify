from rest_framework import serializers
from .models import Author
from django.contrib.auth.models import User
from rest_framework import validators


class AuthorSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Author
        fields = ["user", "bio", "birthdate"]
        read_only_fields = ["id"]


class UserCreateSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        validators=[validators.UniqueValidator(queryset=User.objects.all())]
    )
    email = serializers.EmailField(
        required=True,
        validators=[validators.UniqueValidator(queryset=User.objects.all())],
    )
    password = serializers.CharField(write_only=True, required=True)
    password_confirm = serializers.CharField(
        write_only=True, required=True, style={"input_type": "password"}
    )

    class Meta:
        model = User
        fields = ["username", "email", "password", "password_confirm"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        validated_data.pop("password_confirm")

        user = User.objects.create(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"],
        )
        return user
    def validate(self, attrs):
        if attrs['password'] != attrs["password_confirm"]:
            raise serializers.ValidationError({"password": "Password doesn't match!"})
        return attrs


class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email']
        read_only_fields = ['id']