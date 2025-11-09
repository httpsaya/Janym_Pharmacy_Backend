from django.contrib.admin import register, ModelAdmin
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from apps.users.models import CustomUser

User = get_user_model()

@api_view(['POST'])
def register_user(request):
    email = request.data.get('email')
    password = request.data.get('password')
    full_name = request.data.get('full_name')

    if not email or not password or not full_name:
        return Response(
            {'error': 'Email, password and full_name are required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if User.objects.filter(email=email).exists():
        return Response(
            {'error': 'User with that email already exists'},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = User.objects.create_user(email=email, password=password, full_name=full_name)
    return Response({'message': 'User created successfully!'}, status=status.HTTP_201_CREATED)


@register(CustomUser)
class CustomUserAdmin(ModelAdmin):
    """Admin model for CustomUser."""
    list_display = (
        "email",
        "full_name",
        "is_active",
        "is_staff",
        "is_superuser",
    )
    search_fields = ("email", "full_name")
    list_filter = ("is_active", "is_staff", "is_superuser")
    ordering = ("email",)
