from django.db import models
from django.contrib.auth.models import User
import uuid
from django.utils.text import slugify


def upload_to(instance, filename):
    return f"{instance.username}/profile/{filename}"


class Author(models.Model):
    id = models.UUIDField(
        default=uuid.uuid4, primary_key=True, unique=True, editable=False
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="author")
    slug = models.SlugField(blank=True, null=True)
    profile_pic = models.ImageField(default="default-profile.png", upload_to=upload_to)
    username = models.CharField(max_length=256, unique=True)
    bio = models.CharField(max_length=256)
    birth_date = models.DateField(blank=True, null=True)
    date_created = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.username)
        return super(*args, **kwargs).save()

    def __str__(self):
        return self.username


# Create your models here.
