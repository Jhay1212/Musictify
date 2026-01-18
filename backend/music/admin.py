from django.contrib import admin
from .models import Song

@admin.register(Song)
class SongModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'date_created', 'author', 'title', 'cover_art',]
# Register your models here.
