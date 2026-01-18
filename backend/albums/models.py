from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User
from music.models import Song
import uuid


class Albums(models.Model):
    id = models.SlugField(primary_key=True, default=uuid.uuid4, editable=False, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="albums")
    songs = models.ForeignKey(Song, on_delete=models.CASCADE, related_name='songs')
    title = models.CharField(max_length=128)
    genre = models.CharField(max_length=128)
    date_created = models.DateTimeField(auto_now=True)
    date_updated = models.DateTimeField(auto_now_add=True)
# Create your models here.

    class Meta:

        constraints = [
            models.UniqueConstraint(fields=['title', 'songs'], name="unique_songs")
        ]