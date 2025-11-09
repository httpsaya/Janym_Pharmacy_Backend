from django.urls import path
from .admin import register_user

urlpatterns = [
    path('register/', register_user, name='register'),
]