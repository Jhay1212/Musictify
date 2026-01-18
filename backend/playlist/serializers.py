from rest_framework import serializers
from .models import Playlist

class PlaylistSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    class Meta:
        model = Playlist
        fields = ['user', 'title', 'songs', 'is_public']
        read_only_fields = ['id', 'date_created', 'date_updated']