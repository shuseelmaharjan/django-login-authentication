from rest_framework import serializers
from django.contrib.auth import authenticate
from users.models import Users
from rest_framework_simplejwt.tokens import RefreshToken

class CustomLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')
        user = None

        # Try to get user by username or email
        try:
            user = Users.objects.get(username=username)
        except Users.DoesNotExist:
            try:
                user = Users.objects.get(email=username)
            except Users.DoesNotExist:
                raise serializers.ValidationError("Invalid credentials.")

        # Check password
        if not user.check_password(password):
            raise serializers.ValidationError("Invalid credentials.")

        # Check is_active
        if not user.is_active:
            raise serializers.ValidationError(
                "You don't have privileges to access this system or please contact the administration department."
            )

        # Role and Status logic
        allowed_roles = ['ADMIN', 'ENGINEER']
        if user.role in allowed_roles:
            pass  # Allow admin/engineer
        else:
            if user.status != 'Enrolled':
                raise serializers.ValidationError("Your status does not allow access. Please contact administration.")
        
        # Passed checks, create tokens
        refresh = RefreshToken.for_user(user)
        access_token = str(refresh.access_token)

        # Set access token expiry (3 hours)
        refresh.access_token.set_exp(lifetime=refresh.access_token.lifetime)  # lifetime from settings

        # Return info
        return {
            'refresh': str(refresh),
            'accessToken': access_token,
            'role': user.role,
            'username': user.username,
            'first_name': user.first_name,
            'middle_name': user.middle_name,
            'last_name': user.last_name,
            'email': user.email,
        }