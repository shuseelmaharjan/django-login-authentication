from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from users.serializers import CustomLoginSerializer
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from django.conf import settings
from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken


class CustomLoginView(APIView):
    def post(self, request):
        serializer = CustomLoginSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data

            # Pop user object so it's not in response
            user_obj = data.pop('user_obj', None)
            # Ensure user_obj is a Django User instance if needed elsewhere
            if user_obj is not None and not hasattr(user_obj, 'is_authenticated'):
                from django.contrib.auth import get_user_model
                User = get_user_model()
                user_obj = User.objects.get(pk=user_obj.pk)
            response = Response(data, status=status.HTTP_200_OK)

            # Set refresh token in HttpOnly cookie (1 week)
            response.set_cookie(
                key='refreshToken',
                value=data['refresh'],
                httponly=True,
                secure=settings.COOKIE_SECURE,  # Now dependent on .env!
                samesite='Lax',
                max_age=7*24*60*60,
            )
            # Remove refresh from body
            data.pop('refresh', None)
            response.data = {
                "success": True,
                "message": "Login successful",
                "data": data
            }
            return response
        else:
            return Response({'detail': serializer.errors['non_field_errors'][0]}, status=status.HTTP_401_UNAUTHORIZED)
        

class LogoutView(APIView):
    def post(self, request):
        refresh_token = request.COOKIES.get('refreshToken')
        if not refresh_token:
            return Response({'detail': 'No refresh token.'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
            response = Response({'success': 'true', 'message': 'Logged out successfully.'}, status=status.HTTP_200_OK)
            response.delete_cookie('refreshToken')
            return response
        except TokenError:
            return Response({'success': 'false', 'message': 'Invalid or expired refresh token.'}, status=status.HTTP_400_BAD_REQUEST)


class RefreshTokenView(APIView):
    """
    API endpoint to refresh access token using refresh token from cookie or request body
    """
    def post(self, request):
        # Try to get refresh token from cookie first, then from request body
        refresh_token = request.COOKIES.get('refreshToken') or request.data.get('refreshToken')
        
        if not refresh_token:
            return Response({
                'success': False,
                'message': 'No refresh token provided. Please provide refresh token in cookie or request body.'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Validate and decode refresh token
            token = RefreshToken(refresh_token)
            
            # Get new access token
            new_access_token = str(token.access_token)
            
            # Optional: Get user info for the response
            user = token.payload.get('user_id')
            if user:
                from users.models import Users
                user_obj = Users.objects.get(id=user)
                user_data = {
                    'role': user_obj.role,
                    'username': user_obj.username,
                    'first_name': user_obj.first_name,
                    'middle_name': user_obj.middle_name,
                    'last_name': user_obj.last_name,
                    'email': user_obj.email,
                }
            else:
                user_data = {}
            
            return Response({
                'success': True,
                'message': 'Token refreshed successfully',
                'data': {
                    'accessToken': new_access_token,
                    **user_data
                }
            }, status=status.HTTP_200_OK)
            
        except TokenError as e:
            return Response({
                'success': False,
                'message': 'Invalid or expired refresh token.'
            }, status=status.HTTP_401_UNAUTHORIZED)
        except Users.DoesNotExist:
            return Response({
                'success': False,
                'message': 'User not found.'
            }, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({
                'success': False,
                'message': 'An error occurred while refreshing token.'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)