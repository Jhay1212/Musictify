from rest_framework import serializers
from .models import Song



class TimeStampSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    
class SongListSerializer(TimeStampSerializer):
    author = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = Song
        fields = [
            'title',
            'song',
            'cover_art',
            'author',
            'date_created'
        ]
        
    def get_song_details(self, obj):
        return f"{obj.author.fullname}: {obj.title}" 
       
       
class SongDetailSerializer(TimeStampSerializer):
    author = serializers.StringRelatedField()
    class Meta:
        model = Song
        fields = ['id', 'author', 'title', 'cover_art', 'song', 'date_created', 'date_updated']
        read_only_fields = ['id', 'date_created', 'date_updated']


class SongCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Song