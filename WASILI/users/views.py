from rest_framework import viewsets, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .serializers import UserSerializer, OTPRequestSerializer, OTPVerifySerializer
from django.contrib.auth import get_user_model
from .otp_utils import send_otp_to_phone
from .models import OTPCode
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()

class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def request_otp(request):
    serializer = OTPRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    phone = serializer.validated_data['phone']
    otp = send_otp_to_phone(phone)
    return Response({'status':'otp_sent', 'otp_id': str(otp.id)})

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def verify_otp(request):
    serializer = OTPVerifySerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    phone = serializer.validated_data['phone']
    code = serializer.validated_data['code']
    # Find active OTP
    try:
        otp = OTPCode.objects.filter(phone=phone).order_by('-created_at').first()
        if not otp or not otp.is_valid() or otp.code != code:
            return Response({'detail':'Invalid or expired code'}, status=status.HTTP_401_UNAUTHORIZED)
    except OTPCode.DoesNotExist:
        return Response({'detail':'Invalid code'}, status=status.HTTP_401_UNAUTHORIZED)

    # Get or create user with this phone
    user, created = User.objects.get_or_create(username=phone, defaults={'phone':phone})
    # Issue token
    refresh = RefreshToken.for_user(user)
    return Response({
        'access_token': str(refresh.access_token),
        'refresh_token': str(refresh),
        'expires_in': int(refresh.access_token.lifetime.total_seconds())
    })