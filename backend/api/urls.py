from django.urls import path, include
from rest_framework.routers import DefaultRouter
from music.views import SongViewSet
from author.views import AuthorView, UserViewset
from playlist.views import PlaylistViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


# Create router
router = DefaultRouter()

# Register ViewSets
router.register(r'songs', SongViewSet, basename='song')
router.register(r'playlists', PlaylistViewSet, basename='playlist')
router.register(r'users', UserViewset, basename="users")

urlpatterns = [
    # Router URLs for ViewSets
    path('', include(router.urls)),
    path('login/', TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path('token/refresh', TokenRefreshView.as_view(), name='token_refresh')
    # Manual path for APIView/GenericView
]