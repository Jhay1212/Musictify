from django.db import models
import uuid
from author.models import Author
from django.core.validators import FileExtensionValidator
from django.utils.text import slugify
import os


def upload_image_to(instance, filename):
    ext = filename.split(".")[-1].lower()

    safe_author = (
        slugify(instance.author.user.username)
        if hasattr(instance.author.user, "username")
        else str(instance.author.user)
    )
    
    safe_title = slugify(instance.title)
    
    unique_filename = f"{uuid.uuid4().hex}.{ext}"
    return os.path.join('songs', safe_author, safe_title, unique_filename)



def upload_song_to(instance, filename):
    return f"{instance.author}/{instance.title}/{filename}"


allowed_picture = ["png", "jpg", "jpeg", "gif"]
allowed_song_type = ["wav", "ogg", "mp3", "aac", "m4a", ".wma"]


class Song(models.Model):
    id = models.UUIDField(
        default=uuid.uuid4, primary_key=True, unique=True, editable=False
    )
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="songs")
    title = models.CharField(max_length=256)
    slug = models.SlugField(blank=True, null=True)
    cover_art = models.ImageField(
        upload_to=upload_image_to,
        blank=True,
        default="blank-cover.png",
        validators=[FileExtensionValidator(allowed_extensions=allowed_picture)],
    )
    song = models.FileField(
        upload_to=upload_image_to,
        validators=[FileExtensionValidator(allowed_extensions=allowed_song_type)],
    )
    date_created = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        return super(*args, **kwargs).save()


    def __str__(self):
        return f"{self.author}: {self.title}".title()