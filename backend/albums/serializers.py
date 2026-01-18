from rest_framework import serializers
from .models import Albums
from music.serializers import SongListSerializer


class AlbumSerializer(serializers.ModelSerializer):
    class Meta:
        model = Albums
        fields = ['user', 'title', 'songs', 'genre']
        read_only_fields = ['id', 'date_created', 'date_updated']
        
        