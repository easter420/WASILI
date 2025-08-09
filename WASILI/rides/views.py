from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Trip
from .serializers import TripSerializer
from django.contrib.auth import get_user_model
from math import radians, cos, sin, asin, sqrt

User = get_user_model()

def haversine(lat1, lon1, lat2, lon2):
    # returns distance in meters
    lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))
    km = 6371 * c
    return km * 1000

class TripViewSet(viewsets.ModelViewSet):
    queryset = Trip.objects.all().order_by('-created_at')
    serializer_class = TripSerializer
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        # set rider
        data['rider'] = request.user.id
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        trip = serializer.save()

        # perform naive matching: find nearest available driver with location
        pickup_lat = trip.pickup_lat
        pickup_lng = trip.pickup_lng
        drivers = User.objects.filter(is_driver=True, is_available=True, current_lat__isnull=False, current_lng__isnull=False)
        best = None
        best_dist = None
        for d in drivers:
            dist = haversine(pickup_lat, pickup_lng, d.current_lat, d.current_lng)
            if best is None or dist < best_dist:
                best = d
                best_dist = dist
        if best and best_dist <= 5000:  # 5km max dispatch radius
            trip.driver = best
            trip.status = 'offered'
            trip.save()
            # In production: push socket event to driver. Here we just mark driver unavailable.
            best.is_available = False
            best.save()
            return Response(self.get_serializer(trip).data, status=status.HTTP_201_CREATED)
        else:
            # no driver found; leave trip requested
            return Response(self.get_serializer(trip).data, status=status.HTTP_201_CREATED)