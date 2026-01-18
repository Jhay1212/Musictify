from django.contrib import admin
from .models import Author

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['user', 'username', 'profile_pic', 'bio', 'birth_date', 'date_created']
# Register your models here.
