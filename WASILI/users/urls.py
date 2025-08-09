from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, request_otp, verify_otp
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = DefaultRouter()
router.register(r'', UserViewSet, basename='users')

urlpatterns = [
    path('', include(router.urls)),
    path('otp/request/', request_otp, name='otp_request'),
    path('otp/verify/', verify_otp, name='otp_verify'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]