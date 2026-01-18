from django.urls import path, include
from rest_framework.routers import DefaultRouter
from music.views import SongViewSet
from author.views import AuthorView
from playlist.views import PlaylistViewSet

# Create router
router = DefaultRouter()

# Register ViewSets
router.register(r'songs', SongViewSet, basename='song')
router.register(r'playlists', PlaylistViewSet, basename='playlist')

urlpatterns = [
    # Router URLs for ViewSets
    path('', include(router.urls)),
    
    # Manual path for APIView/GenericView
]