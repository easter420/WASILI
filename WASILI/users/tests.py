from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from .models import User, OTPCode

class OTPFlowTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_request_and_verify_otp(self):
        resp = self.client.post('/api/v1/users/otp/request/', {'phone': '+254700000001'}, format='json')
        self.assertEqual(resp.status_code, 200)
        otp_id = resp.data.get('otp_id')
        self.assertTrue(otp_id)

        # fetch the OTP from DB (since send_otp prints code)
        otp = OTPCode.objects.filter(phone='+254700000001').order_by('-created_at').first()
        self.assertIsNotNone(otp)
        verify = self.client.post('/api/v1/users/otp/verify/', {'phone': '+254700000001', 'code': otp.code}, format='json')
        self.assertEqual(verify.status_code, 200)
        self.assertIn('access_token', verify.data)