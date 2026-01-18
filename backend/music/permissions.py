from rest_framework import permissions
from .models import Song

class IsAuthorOrViewOnly(permissions.BasePermission):
    def has_obj_permission(self, request, view, obj):
        if self.request.user == obj.author.user:
            return True
        return super().has_permission(request, view)
    
    
