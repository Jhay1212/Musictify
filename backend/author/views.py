from django.shortcuts import render

from .permissions import IsAuthorOrReadonly
from .models import Author
from .serializers import AuthorSerializer
from rest_framework import viewsets
from rest_framework import permissions


class AuthorView(viewsets.ModelViewSet):
    serializer_class = AuthorSerializer
    queryset = Author.objects.all()

    def get_queryset(self):
        return Author.objects.filter(user=self.request.user)
    
    def get_permissions(self):
        if self.action in permissions.SAFE_METHODS:
            permissions_clases = [permissions.AllowAny]
        elif self.action in ['update', 'partial_update', 'destroy']:
            permissions_clases = IsAuthorOrReadonly
# Create your views here.
