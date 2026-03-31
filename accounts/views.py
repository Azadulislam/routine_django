from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.core.exceptions import ObjectDoesNotExist


def get_user_permissions(user):
    """
    Get all permissions for a user as a list of codenames.
    Format: ['app_label.codename', ...]
    """
    if user.is_superuser:
        # Superusers get all permissions
        return ['*']

    permissions = []
    for perm in user.user_permissions.all():
        permissions.append(f'{perm.content_type.app_label}.{perm.codename}')

    # Also include group permissions
    for group in user.groups.all():
        for perm in group.permissions.all():
            perm_string = f'{perm.content_type.app_label}.{perm.codename}'
            if perm_string not in permissions:
                permissions.append(perm_string)

    return permissions


@api_view(['POST'])
def login_view(request):
    """
    Login view that returns token and user info
    """
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response(
            {'error': 'Username and password are required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(username=username, password=password)

    if user is None:
        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )

    if not user.is_active:
        return Response(
            {'error': 'Account is disabled'},
            status=status.HTTP_401_UNAUTHORIZED
        )

    # Get or create token
    token, created = Token.objects.get_or_create(user=user)

    # Get user permissions
    permissions = get_user_permissions(user)

    return Response({
        'token': token.key,
        'user': {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'is_superuser': user.is_superuser,
            'is_staff': user.is_staff,
        },
        'permissions': permissions
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    """
    Logout view that deletes the user's token
    """
    try:
        request.user.auth_token.delete()
        return Response({'message': 'Successfully logged out'})
    except (AttributeError, ObjectDoesNotExist):
        return Response(
            {'error': 'Token not found'},
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def user_info_view(request):
    """
    Get current user information including permissions
    """
    user = request.user
    permissions = get_user_permissions(user)

    return Response({
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'is_superuser': user.is_superuser,
        'is_staff': user.is_staff,
        'date_joined': user.date_joined,
        'last_login': user.last_login,
        'permissions': permissions,
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def permissions_view(request):
    """
    Get current user permissions for 30-minute refresh on frontend.
    Lightweight endpoint for periodic permission sync.
    """
    permissions = get_user_permissions(request.user)
    return Response({
        'permissions': permissions,
        'is_superuser': request.user.is_superuser,
    })
