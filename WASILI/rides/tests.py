from django.test import TestCase
from rest_framework.test import APIClient
from users.models import User
from .models import Trip

class MatchingTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        # create rider and driver
        self.rider = User.objects.create_user(username='rider1', password='pass', phone='+254700000002')
        self.driver = User.objects.create_user(username='driver1', password='pass', phone='+254700000003', is_driver=True, is_available=True, current_lat=-1.2921, current_lng=36.8219)

    def test_trip_creation_and_matching(self):
        # obtain token for rider via OTP helper (or set credentials)
        self.client.force_authenticate(user=self.rider)
        payload = {
            'pickup': {'lat': -1.2921, 'lng': 36.8219},
            'destination': {'lat': -1.295, 'lng': 36.822}
        }
        resp = self.client.post('/api/v1/rides/', payload, format='json')
        self.assertEqual(resp.status_code, 201)
        trip = Trip.objects.first()
        self.assertIsNotNone(trip)
        # driver should be assigned (offered)
        self.assertIsNotNone(trip.driver)