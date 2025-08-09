import random
from .models import OTPCode
from django.utils import timezone

def generate_code():
    return f"{random.randint(100000, 999999)}"

def send_otp_to_phone(phone):
    code = generate_code()
    otp = OTPCode.objects.create(phone=phone, code=code, expires_at=timezone.now())
    # For demo purposes we print the code to console / logs.
    print(f"[WASILI-OTP] Sending OTP {code} to {phone}")
    return otp