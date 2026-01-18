from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .serializers import SongListSerializer, SongCreateSerializer
from rest_framework import status
from .permissions import IsAuthorOrViewOnly
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny, IsAuthenticated, SAFE_METHODS
from .models import Song


class SongViewSet(ModelViewSet):
    serializer_class = SongListSerializer
    queryset = Song.objects.all()
    lookup_field = 'title'
    
    def get_permissions(self):
        
        permission_classes = [IsAuthenticatedOrReadOnly]
        if self.action in SAFE_METHODS:
            permission_classes = [AllowAny]
        if self.action in ['create',]:
            permission_classes = [IsAuthenticated]
        elif self.action in [ 'update', 'delete', 'partial_update', 'destroy']:
            permission_classes = IsAuthorOrViewOnly
        return [permission() for permission in permission_classes]
            
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

