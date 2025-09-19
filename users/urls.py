from django.urls import path
from .views import *

urlpatterns = [
    path('v1/login/', CustomLoginView.as_view(), name='custom_login'),
    path('v1/logout/', LogoutView.as_view(), name='logout'),
    path('v1/refresh-token/', RefreshTokenView.as_view(), name='refresh_token'),
]