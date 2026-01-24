from django.shortcuts import render

from .permissions import IsAuthorOrReadonly
from .models import Author
from .serializers import AuthorSerializer, UserCreateSerializer, UserListSerializer
from rest_framework import viewsets
from rest_framework import permissions
from django.contrib.auth.models import User


class AuthorView(viewsets.ModelViewSet):
    serializer_class = AuthorSerializer
    queryset = Author.objects.all()

    def get_queryset(self):
        return Author.objects.filter(user=self.request.user)

    def get_permissions(self):
        permissions_clases = [IsAuthorOrReadonly]
        if self.action in permissions.SAFE_METHODS:
            permissions_clases = [permissions.AllowAny]
        elif self.action in ["update", "partial_update", "destroy"]:
            permissions_clases = IsAuthorOrReadonly
        return permissions_clases




class UserViewset(viewsets.ModelViewSet):
    serializer_class = UserListSerializer
    queryset = User.objects.all()
    
    def get_serializer_class(self):
        if self.action == 'list':
            serializer_class = UserListSerializer
        elif self.action == 'create': 
            serializer_class = UserCreateSerializer
        return serializer_class

    def get_permissions(self):
        permissions_clases = [permissions.AllowAny()]
        if self.action in permissions.SAFE_METHODS:
            permissions_clases = [permissions.AllowAny()]
        elif self.action in ['create']:
            permissions_clases = [permissions.AllowAny()]
        elif self.action in ["update", "partial_update", "destroy"]:
            permissions_clases = [IsAuthorOrReadonly()]
        return permissions_clases
