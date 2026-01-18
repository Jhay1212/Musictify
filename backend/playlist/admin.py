from django.contrib import admin
from .models import Playlist

@admin.register(Playlist)
class PlaylistAdminModel(admin.ModelAdmin):
    list_display = ['id', 'user', 'is_public', 'date_created', 'date_updated']
# Register your models here.
