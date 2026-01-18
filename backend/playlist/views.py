from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import SAFE_METHODS, AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from .serializers import PlaylistSerializer
from .models import Playlist

class PlaylistViewSet(viewsets.ModelViewSet):
    serializer_class = PlaylistSerializer
    lookup_field = 'slug'
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            user = self.request.user
            return Playlist.objects.filter(user=user).all()
        else:
            return Playlist.objects.filter(is_public=True).all()

    
    def get_permissions(self):
        
        permission_classes = [IsAuthenticatedOrReadOnly]
        if self.action in SAFE_METHODS:
            permission_classes = [AllowAny]
        elif self.action in ['create',]:
            permission_classes = [IsAuthenticated]
        elif self.action in [ 'update', 'delete', 'partial_update', 'destroy']:
            permission_classes = IsAuthenticatedOrReadOnly
        return [permission() for permission in permission_classes]
        
    