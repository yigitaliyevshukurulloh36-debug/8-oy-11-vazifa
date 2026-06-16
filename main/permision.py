# from rest_framework.permissions import BasePermission, SAFE_METHODS

# class  MyAuthenticated(BasePermission):
#     def has_permission(self, request, view):
#         if request.method in SAFE_METHODS:
#             return True
#         return request.user.is_authenticated
    
# class CommentAuthorPermission(BasePermission):
#     def has_object_permission(self, request, view, obj):
#         if request.method in SAFE_METHODS:
#             return True
        
#         if request.method == 'DELETE':
#             return obj.user == request.user or request.user.is_superuser
        
#         return obj.user == request.user

from rest_framework.permissions import BasePermission, SAFE_METHODS

class MyAuthneticatedPermission(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_authenticated
    

class CommentAuthorPermission(BasePermission):    
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        if request.method == 'DELETE':
            return obj.user == request.user or request.user.is_superuser
        return obj.user == request.user